import json
import logging
from pathlib import Path

import requests
from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
app.config["AUDIT_REPORT_PATH"] = (
    Path(__file__).resolve().parent / "reports" / "pip-audit.json"
)
MAX_TASK_LENGTH = 200
tasks = []


def load_security_summary():
    try:
        data = json.loads(app.config["AUDIT_REPORT_PATH"].read_text(encoding="utf-8-sig"))
        dependencies = data.get("dependencies") if isinstance(data, dict) else None
        if not isinstance(dependencies, list):
            raise ValueError("Estrutura de dependências inválida.")

        packages = []
        skipped = 0
        for dependency in dependencies:
            if not isinstance(dependency, dict) or not isinstance(dependency.get("name"), str):
                raise ValueError("Componente inválido.")
            if isinstance(dependency.get("skip_reason"), str) and "vulns" not in dependency:
                skipped += 1
                continue
            version = dependency.get("version")
            findings = dependency.get("vulns")
            if not isinstance(version, str) or not isinstance(findings, list):
                raise ValueError("Resultado de componente inválido.")
            if any(
                not isinstance(finding, dict) or not isinstance(finding.get("id"), str)
                for finding in findings
            ):
                raise ValueError("Achado inválido.")
            if findings:
                packages.append({
                    "name": dependency["name"],
                    "version": version,
                    "findings": len(findings),
                })

        return {
            "state": "disponível",
            "vulnerabilities": sum(package["findings"] for package in packages),
            "affected_packages": len(packages),
            "packages": packages,
            "skipped": skipped,
        }
    except FileNotFoundError:
        return {"state": "ausente"}
    except (ValueError, OSError):
        app.logger.warning("Não foi possível ler o relatório SCA local.")
        return {"state": "inválido ou ilegível"}


def render_dashboard(error=None):
    return render_template(
        "index.html",
        tasks=tasks,
        security=load_security_summary(),
        max_task_length=MAX_TASK_LENGTH,
        error=error,
    )


@app.get("/")
def index():
    return render_dashboard()


@app.post("/")
def add_task():
    task = request.form.get("task", "").strip()
    if not task:
        app.logger.warning("Cadastro rejeitado: tarefa vazia ou ausente.")
        return render_dashboard("Informe uma tarefa."), 400
    if len(task) > MAX_TASK_LENGTH:
        app.logger.warning("Cadastro rejeitado: tarefa acima do limite.")
        return render_dashboard(f"A tarefa deve ter até {MAX_TASK_LENGTH} caracteres."), 400
    tasks.append(task)
    app.logger.info("Tarefa cadastrada.")
    return redirect(url_for("index", _anchor="tarefas"))


@app.errorhandler(413)
def payload_too_large(_error):
    app.logger.warning("Cadastro rejeitado: corpo acima do limite.")
    return render_dashboard("O formulário excede o tamanho permitido."), 413


@app.get("/seguranca")
def seguranca():
    return render_template("seguranca.html", security=load_security_summary())


def status_details():
    prepared = requests.Request("GET", "http://127.0.0.1:5000/").prepare()
    return {"status": "ok", "method": prepared.method}


@app.get("/status")
def status():
    return status_details()


@app.get("/diagnostico")
def diagnostico():
    return render_template("diagnostico.html", health=status_details())


if __name__ == "__main__":
    app.logger.setLevel(logging.INFO)
    app.run(host="127.0.0.1", port=5000, debug=False)
