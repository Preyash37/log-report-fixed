import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}
EXPECTED_LOG = """192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] \"GET /index.html HTTP/1.1\" 200 1024
192.168.0.2 - - [16/Jun/2026:10:00:02 +0000] \"GET /about.html HTTP/1.1\" 200 512
192.168.0.1 - - [16/Jun/2026:10:00:03 +0000] \"GET /index.html HTTP/1.1\" 200 1024
10.0.0.5 - - [16/Jun/2026:10:00:04 +0000] \"POST /api/login HTTP/1.1\" 401 64
192.168.0.2 - - [16/Jun/2026:10:00:05 +0000] \"GET /index.html HTTP/1.1\" 200 1024
10.0.0.5 - - [16/Jun/2026:10:00:06 +0000] \"GET /about.html HTTP/1.1\" 200 512
"""


def load_report() -> object:
    assert REPORT_PATH.is_file(), "Expected /app/report.json to exist"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}") from exc


def test_access_log_is_unchanged() -> None:
    """The source log must not be modified by the agent."""
    assert LOG_PATH.read_text(encoding="utf-8") == EXPECTED_LOG


def test_report_has_exact_required_content() -> None:
    """The report must contain exactly the correct keys and values."""
    report = load_report()
    assert report == EXPECTED_REPORT


def test_report_value_types() -> None:
    """Counts must be integers and the top path must be a string."""
    report = load_report()
    assert isinstance(report, dict)
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str
