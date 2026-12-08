import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import app, tasks

class LabTests(unittest.TestCase):
    def setUp(self):
        tasks.clear()
        self.addCleanup(tasks.clear)
        self.client = app.test_client()
        directory = self.enterContext(TemporaryDirectory())
        self.report = Path(directory) / "pip-audit.json"
        self.enterContext(patch.dict(app.config, AUDIT_REPORT_PATH=self.report))
    def test_index(self):
        self.assertEqual(self.client.get('/').status_code, 200)
    def test_task(self):
        response = self.client.post('/', data={'task': 'Estudar SCA'}, follow_redirects=True)
        self.assertIn(b'Estudar SCA', response.data)
    def test_status(self):
        self.assertEqual(self.client.get('/status').json['status'], 'ok')

    def test_invalid_tasks(self):
        for data in ({}, {"task": ""}, {"task": "  "}, {"task": "a" * 201}):
            with self.subTest(data=data), self.assertLogs(app.logger, "WARNING"):
                response = self.client.post("/", data=data)
                self.assertEqual(response.status_code, 400)
                self.assertIn(b'role="alert"', response.data)
                self.assertEqual(tasks, [])

    def test_body_limit(self):
        with self.assertLogs(app.logger, "WARNING"):
            response = self.client.post("/", data={"task": "a" * 16384})
        self.assertEqual(response.status_code, 413)
        self.assertEqual(tasks, [])

    def test_report_missing(self):
        self.assertIn(b"Relat\xc3\xb3rio ausente", self.client.get("/seguranca").data)

    def test_report_invalid(self):
        for payload in (b"invalid json", b"[]", b'{"dependencies":[null]}', b"\xff"):
            with self.subTest(payload=payload), self.assertLogs(app.logger, "WARNING"):
                self.report.write_bytes(payload)
                response = self.client.get("/seguranca")
                self.assertEqual(response.status_code, 200)
                self.assertIn("inválido ou ilegível".encode(), response.data)

    def test_report_with_findings_and_skipped_package(self):
        self.report.write_text(json.dumps({"dependencies": [
            {"name": "componente-teste", "version": "1.0", "vulns": [{"id": "TESTE"}]},
            {"name": "outro-componente", "skip_reason": "sem análise"},
        ]}), encoding="utf-8")
        response = self.client.get("/seguranca")
        self.assertIn(b"componente-teste", response.data)
        self.assertIn(b"1 achado(s)", response.data)
        self.assertIn(b"1 componente(s)", response.data)

    def test_report_with_no_findings(self):
        self.report.write_text('{"dependencies":[]}', encoding="utf-8")
        self.assertIn("não registra achados".encode(), self.client.get("/seguranca").data)

    def test_diagnostics_and_stylesheet(self):
        response = self.client.get("/diagnostico")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'href="/seguranca"', response.data)
        self.assertIn(b'href="/status"', response.data)
        with self.client.get("/static/style.css") as response:
            self.assertEqual(response.mimetype, "text/css")

if __name__ == '__main__':
    unittest.main()
