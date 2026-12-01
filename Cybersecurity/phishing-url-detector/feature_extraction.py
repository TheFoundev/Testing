"""Deterministic lexical URL features. This module makes no DNS/WHOIS/network request."""
from __future__ import annotations
from ipaddress import ip_address
from urllib.parse import urlsplit

SUSPICIOUS_WORDS = ("login", "verify", "account", "secure", "update", "password", "confirm", "bank")

def extract_features(url: str) -> list[float]:
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string")
    raw = url.strip()
    if len(raw) > 2048:
        raise ValueError("URL exceeds the 2048 character limit")
    candidate = raw if "://" in raw else "http://" + raw
    try:
        parts = urlsplit(candidate)
        host = (parts.hostname or "").lower().rstrip(".")
        port = parts.port
    except ValueError as exc:
        raise ValueError("URL has an invalid authority or port") from exc
    if parts.scheme.lower() not in {"http", "https"} or not host:
        raise ValueError("Enter a URL with an HTTP or HTTPS scheme and a hostname")
    try:
        ip_address(host)
        is_ip = 1.0
    except ValueError:
        is_ip = 0.0
    labels = [label for label in host.split(".") if label]
    text = raw.lower()
    return [
        float(len(raw)),
        float(parts.scheme.lower() == "https"),
        float("@" in parts.netloc),
        float(raw.count("-")),
        float(host.count(".")),
        float(max(0, len(labels) - 2)),
        float(len(parts.path)),
        float(len(parts.query)),
        is_ip,
        float("xn--" in host),
        float(sum(word in text for word in SUSPICIOUS_WORDS)),
        float(port is not None and port not in {80, 443}),
    ]
