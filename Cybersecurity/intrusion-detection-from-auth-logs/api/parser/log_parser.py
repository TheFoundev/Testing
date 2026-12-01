"""Parse timestamped training and Linux-style authentication log lines."""
from __future__ import annotations
import ipaddress
import re
from pathlib import Path

_TIMESTAMPED = re.compile(r"^(?P<timestamp>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2})\s+(?P<level>[A-Za-z]+)\s+(?P<message>.*)$")
_IPV4 = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")


class LogParser:
    def __init__(self, filepath: str | Path):
        self.filepath = Path(filepath)

    def parse(self) -> list[dict[str, str]]:
        if not self.filepath.is_file():
            raise FileNotFoundError(f"Authentication log not found: {self.filepath}")
        result = []
        with self.filepath.open("r", encoding="utf-8", errors="replace") as stream:
            for raw in stream:
                line = raw.rstrip("\r\n")
                if not line.strip():
                    continue
                match = _TIMESTAMPED.match(line)
                if not match:
                    result.append({"timestamp": "N/A", "level": "RAW", "message": line, "ip": "N/A", "raw_line": line})
                    continue
                data = match.groupdict()
                addresses = []
                for candidate in _IPV4.findall(data["message"]):
                    try:
                        addresses.append(str(ipaddress.ip_address(candidate)))
                    except ValueError:
                        continue
                result.append({**data, "ip": addresses[-1] if addresses else "N/A", "raw_line": line})
        return result
