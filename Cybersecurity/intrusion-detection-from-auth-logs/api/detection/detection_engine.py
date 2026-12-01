"""Deterministic rules over parsed authentication log entries; no host inspection."""
from __future__ import annotations
from collections import Counter
import json
from pathlib import Path
import re

FAILED_LOGIN = re.compile(r"failed password|failed login|authentication failure|invalid user", re.I)
SENSITIVE_PATH = re.compile(r"/etc/passwd|/root(?:/|\b)|/var/log|/bin/sh", re.I)


class DetectionEngine:
    def __init__(self, parsed_logs: list[dict], brute_force_threshold: int = 3):
        if brute_force_threshold < 2:
            raise ValueError("brute_force_threshold must be at least 2")
        self.logs = parsed_logs
        self.brute_force_threshold = brute_force_threshold
        self.alerts: list[dict] = []

    def detect(self) -> list[dict]:
        alerts = []
        failed_by_ip = Counter()
        for entry in self.logs:
            message = str(entry.get("message", ""))
            ip = entry.get("ip", "N/A")
            if FAILED_LOGIN.search(message):
                failed_by_ip[ip] += 1
                alerts.append({"timestamp": entry.get("timestamp", "N/A"), "ip": ip,
                               "severity": "high", "rule": "failed-login", "details": message})
            if SENSITIVE_PATH.search(message):
                alerts.append({"timestamp": entry.get("timestamp", "N/A"), "ip": ip,
                               "severity": "medium", "rule": "sensitive-path-reference", "details": message})
        for ip, count in sorted(failed_by_ip.items()):
            if ip != "N/A" and count >= self.brute_force_threshold:
                alerts.append({"timestamp": "N/A", "ip": ip, "severity": "high",
                               "rule": "repeated-failed-logins", "details": f"{count} failed-login records; threshold={self.brute_force_threshold}"})
        self.alerts = alerts
        return list(alerts)

    def save_alerts(self, filename: str | Path = "alerts.json") -> Path:
        target = Path(filename)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(self.detect(), indent=2), encoding="utf-8")
        return target
