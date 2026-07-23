"""Verifier for the log-report task."""

import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

REQUEST_RE = re.compile(r'"[A-Z]+ (\S+) HTTP/[^"]+"'  )
IP_RE = re.compile(r"^(\S+)")


def expected_report():
    total_requests = 0
    unique_ips = set()
    paths = Counter()
    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total_requests += 1
        ip_match = IP_RE.match(line)
        assert ip_match
        unique_ips.add(ip_match.group(1))
        m = REQUEST_RE.search(line)
        assert m
        paths[m.group(1)] += 1
    return {"total_requests": total_requests, "unique_ips": len(unique_ips), "top_path": paths.most_common(1)[0][0]}


def load_report():
    assert REPORT_PATH.is_file(), f"{REPORT_PATH} does not exist"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_schema():
    """Criterion 1: report exists, is valid JSON, and has exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests equals the non-empty access-log line count."""
    report = load_report()
    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Criterion 3: unique_ips equals the distinct client-IP count."""
    report = load_report()
    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested URL path."""
    report = load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == expected_report()["top_path"]
