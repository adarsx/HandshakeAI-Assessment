import json
from pathlib import Path


def test_report_exists():
    """Success criteria 1: The agent must generate /app/report.json."""
    assert Path("/app/report.json").exists()


def test_report_schema():
    """Success criteria 1-3: The report contains the required fields."""
    report = json.loads(Path("/app/report.json").read_text())

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_report_values():
    """Success criteria 1-3: The report contains the correct statistics."""
    report = json.loads(Path("/app/report.json").read_text())

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"
