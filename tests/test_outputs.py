"""Verifier for dynamo/log-report.

Each test below maps 1:1 to a numbered success criterion in instruction.md.
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_criterion_1_report_exists_and_nonempty():
    """Criterion 1: /app/report.json exists and is non-empty."""
    assert REPORT.exists(), "/app/report.json not found"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"


def test_criterion_2_report_parses_as_json_object():
    """Criterion 2: contents parse as a JSON object (not an array or scalar)."""
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), f"report.json is not a JSON object: {type(data).__name__}"


def test_criterion_3_required_keys_present():
    """Criterion 3: object contains the keys total_requests, unique_ips, top_path."""
    data = json.loads(REPORT.read_text())
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing required key: {key}"


def test_criterion_4_total_requests_correct():
    """Criterion 4: total_requests equals the count of non-empty lines in /app/access.log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6, data["total_requests"]


def test_criterion_5_unique_ips_correct():
    """Criterion 5: unique_ips equals the number of distinct client IPs."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3, data["unique_ips"]


def test_criterion_6_top_path_correct():
    """Criterion 6: top_path is the most frequent URL path in the quoted HTTP request line."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html", data["top_path"]
