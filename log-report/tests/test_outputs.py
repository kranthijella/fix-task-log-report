"""Verifier for the log-report task.

Each test maps to exactly one numbered success criterion in instruction.md.
Expected values are derived from the shipped environment/access.log:
6 request lines; distinct IPs 192.168.0.1, 192.168.0.2, 10.0.0.5;
/index.html is the most frequent path (3 hits vs 2 for /about.html, 1 for /api/login).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Parse /app/report.json and return its contents (shared by the value tests)."""
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains valid JSON (a single object)."""
    assert REPORT.exists(), "no /app/report.json was produced"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in /app/access.log."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    assert _load()["top_path"] == "/index.html"
