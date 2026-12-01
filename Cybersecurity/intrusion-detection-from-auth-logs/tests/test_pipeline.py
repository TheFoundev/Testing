import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

try:
    from api.app import app
except ModuleNotFoundError:
    app = None
from api.detection.detection_engine import DetectionEngine
from api.parser.log_parser import LogParser
from main import main


class ParserTests(unittest.TestCase):
    def test_extracts_valid_ip_from_linux_style_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "auth.log"
            log.write_text("2026-01-01 10:00:00 WARN Failed password from 203.0.113.9 port 22\n", encoding="utf-8")
            entry = LogParser(log).parse()[0]
        self.assertEqual(entry["ip"], "203.0.113.9")
        self.assertIn("Failed password", entry["message"])

    def test_invalid_ip_is_not_reported_as_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "auth.log"
            log.write_text("2026-01-01 10:00:00 WARN Failed login from 999.999.999.999\n", encoding="utf-8")
            self.assertEqual(LogParser(log).parse()[0]["ip"], "N/A")

    def test_missing_file_is_an_explicit_error(self):
        with self.assertRaises(FileNotFoundError):
            LogParser("does-not-exist-auth.log").parse()


class DetectionTests(unittest.TestCase):
    def test_repeated_failures_aggregate_per_source_ip(self):
        logs = [{"timestamp": str(i), "ip": "203.0.113.9", "message": "Failed password for user"} for i in range(3)]
        alerts = DetectionEngine(logs).detect()
        self.assertEqual(sum(a["rule"] == "repeated-failed-logins" for a in alerts), 1)
        self.assertEqual(sum(a["rule"] == "failed-login" for a in alerts), 3)

    @unittest.skipIf(app is None, "Install requirements.txt to run Flask endpoint tests")
    def test_api_serves_dashboard_logs_and_alerts(self):
        client = app.test_client()
        self.assertEqual(client.get("/").status_code, 200)
        logs = client.get("/api/logs")
        alerts = client.get("/api/alerts")
        self.assertEqual(logs.status_code, 200)
        self.assertEqual(alerts.status_code, 200)
        self.assertTrue(any(item["rule"] == "repeated-failed-logins" for item in alerts.get_json()))

    @unittest.skipIf(app is None, "Install requirements.txt to run Flask endpoint tests")
    def test_api_reports_missing_log_as_unavailable(self):
        with patch("api.app.LOG_FILE", Path("missing-fixture.log")):
            response = app.test_client().get("/api/alerts")
        self.assertEqual(response.status_code, 503)
        self.assertIn("error", response.get_json())

    def test_cli_writes_report_to_requested_temporary_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "report.json"
            status = main(["--log", str(Path(__file__).parents[1] / "logs" / "auth.log"), "--output", str(output)])
            self.assertEqual(status, 0)
            data = json.loads(output.read_text(encoding="utf-8"))
            self.assertTrue(data["entries"])
            self.assertTrue(data["alerts"])


if __name__ == "__main__":
    unittest.main()


