# AppSec Lab Xmart

Laboratório educacional de segurança de aplicações em Python e Flask, com templates Jinja2 e CSS estático. Use dados fictícios em ambiente local e isolado. O servidor escuta em `127.0.0.1:5000` com o modo de depuração desativado.

| Rota | Função |
| --- | --- |
| `/` | Dashboard com resumo SCA e cadastro de tarefas de até 200 caracteres. As tarefas ficam em memória e são perdidas ao encerrar o processo. |
| `/seguranca` | Exibe os achados e componentes do relatório local do pip-audit, quando disponível. |
| `/diagnostico` | Exibe os dados de status e oferece um link para consultar o endpoint técnico. |
| `/status` | Retorna o estado básico da aplicação em JSON. Requests prepara uma requisição de exemplo em memória, sem enviá-la. |

## Execução isolada (recomendada)
Requer Docker e internet apenas para construir a imagem e baixar pacotes. Na raiz:

```sh
docker build -t appsec-lab:dashboard .
docker run --rm --network none appsec-lab:dashboard python -m unittest -v
```

Os testes exercitam a aplicação sem rede. Para explorar a interface visual, use uma VM isolada, sem acesso à internet após instalar dependências:

```sh
python -m venv .venv
```

Windows PowerShell: `.\.venv\Scripts\Activate.ps1`.
macOS/Linux: `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m unittest -v
python app.py
```

Abra http://127.0.0.1:5000 dentro da VM. Pare com Ctrl+C. Não altere o bind para 0.0.0.0. As tarefas desaparecem ao encerrar.

## Inventário e análise
`requirements.in` lista Flask e Requests como dependências diretas. `requirements.txt` fixa também as transitivas, como Jinja2 e Werkzeug (Flask) e urllib3 (Requests). Confira o ambiente efetivo com `python -m pip freeze` e `python -m pip inspect`.

Para SCA, em ambiente separado com acesso autorizado ao serviço de auditoria:

```sh
python -m pip install pip-audit
python -c "from pathlib import Path; Path('reports').mkdir(exist_ok=True)"
python -m pip_audit -r requirements.txt --format json --output reports/pip-audit.json
```

O auditor consulta bases externas. O painel só lê o JSON local e distingue arquivo ausente, arquivo inválido e relatório válido com zero achados. As contagens refletem o arquivo carregado, que pode ter sido produzido para outro ambiente ou commit. Registre a versão da ferramenta, o escopo e o commit junto das evidências locais. O diretório `reports/` é ignorado pelo Git e excluído do contexto de build.

Sonatype e XGuardian são ferramentas previstas para análises futuras. Compare os achados com o [inventário de vulnerabilidades](docs/vulnerabilidades.md).

## Git
A versão inicial está preservada na tag `baseline-v1`. Confira com `git log --oneline` e `git tag`. Para futuras correções, crie `git switch -c remediation` sem alterar a tag inicial. O repositório é local; publique somente em repositório privado autorizado.

## Documentação
- `docs/vulnerabilidades.md`: causas, riscos e correções.
- `docs/registro.md`: andamento, limitações e dúvidas.
