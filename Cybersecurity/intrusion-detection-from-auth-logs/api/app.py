"""Read-only HTTP facade over the local log parser and deterministic rules."""
from __future__ import annotations
import os
from pathlib import Path
from flask import Flask, jsonify, send_from_directory
from .detection.detection_engine import DetectionEngine
from .parser.log_parser import LogParser

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
LOG_FILE = Path(os.environ.get("AUTH_LOG_PATH", PROJECT_ROOT / "logs" / "auth.log"))
app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="/static")


def analyze():
    entries = LogParser(LOG_FILE).parse()
    alerts = DetectionEngine(entries).detect()
    return entries, alerts


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "log_configured": LOG_FILE.is_file()})


@app.get("/api/logs")
def get_logs():
    try:
        entries, _ = analyze()
        return jsonify(entries)
    except FileNotFoundError as exc:
        return jsonify({"error": str(exc)}), 503


@app.get("/api/alerts")
def get_alerts():
    try:
        _, alerts = analyze()
        return jsonify(alerts)
    except FileNotFoundError as exc:
        return jsonify({"error": str(exc)}), 503


@app.get("/api/summary")
def get_summary():
    try:
        entries, alerts = analyze()
        return jsonify({"log_entries": len(entries), "alerts": len(alerts),
                        "rules": sorted({item["rule"] for item in alerts})})
    except FileNotFoundError as exc:
        return jsonify({"error": str(exc)}), 503


if __name__ == "__main__":
    app.run(host=os.environ.get("APP_HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "5000")), debug=False)
