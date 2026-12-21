"""Unit tests for scripts/summarize.py (Markdown job summary rendering)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import summarize


def _result(severity="ERROR", rule="cicd-audit-rules.privilege.write-all", path=".github/workflows/x.yml", line=3):
    return {
        "check_id": rule,
        "path": path,
        "start": {"line": line},
        "extra": {"severity": severity, "message": "write-all grants full write access."},
    }


def test_empty_results_headline():
    text = summarize.build_summary({"results": []})
    assert "no findings" in text
    assert "## Findings" not in text


def test_findings_grouped_by_severity():
    payload = {
        "results": [
            _result("ERROR"),
            _result("WARNING", rule="cicd-audit-rules.privilege.persist-credentials-unset"),
            _result("INFO", rule="cicd-audit-rules.poisoning.artifact-download-in-workflow-run"),
        ]
    }
    text = summarize.build_summary(payload)
    assert "1 error, 1 warning, 1 info finding(s)" in text
    assert "## Findings" in text
    # error findings appear before warning findings
    assert text.index("write-all") < text.index("persist-credentials-unset")
    assert text.index("persist-credentials-unset") < text.index("artifact-download-in-workflow-run")


def test_long_messages_are_truncated():
    payload = {"results": [_result()]}
    payload["results"][0]["extra"]["message"] = "x" * 500
    text = summarize.build_summary(payload)
    assert ("x" * 217 + "...") in text
    assert ("x" * 218) not in text


def test_scan_errors_mentioned():
    payload = {"results": [], "errors": [{"message": "parse error"}]}
    text = summarize.build_summary(payload)
    assert "1 scan error" in text


def test_scanned_files_counted():
    text = summarize.build_summary({"results": []}, scanned_files=7)
    assert "Scanned 7 file(s)." in text


def test_no_result_newlines_in_table_rows():
    # messages must be collapsed to single lines so the markdown stays intact
    payload = {"results": [_result()]}
    payload["results"][0]["extra"]["message"] = "line1\nline2\nline3"
    text = summarize.build_summary(payload)
    assert "line1 line2 line3" in text


def test_dot_github_paths_are_not_mangled():
    # lstrip("./") would eat the leading dot of ".github"; the prefix must be
    # removed only when it is actually "./"
    payload = {"results": [_result(path="./.github/workflows/ci.yml")]}
    text = summarize.build_summary(payload)
    assert "`/.github/workflows/ci.yml:" not in text
    assert ".github/workflows/ci.yml:3" in text
