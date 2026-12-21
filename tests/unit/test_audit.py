"""Unit tests for scripts/audit.py helpers (threshold math, arg parsing)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import pytest

import audit


def test_count_at_or_above_thresholds():
    results = [
        {"extra": {"severity": "ERROR"}},
        {"extra": {"severity": "WARNING"}},
        {"extra": {"severity": "INFO"}},
    ]
    assert audit.count_at_or_above(results, "ERROR") == 1
    assert audit.count_at_or_above(results, "WARNING") == 2
    assert audit.count_at_or_above(results, "INFO") == 3


def test_count_at_or_above_unknown_severity_counts_as_info():
    results = [{"extra": {"severity": "WEIRD"}}]
    assert audit.count_at_or_above(results, "INFO") == 1
    assert audit.count_at_or_above(results, "WARNING") == 0


def test_count_empty_results():
    assert audit.count_at_or_above([], "ERROR") == 0


def test_normalize_rule_ids_strips_any_config_prefix():
    payload = {
        "results": [
            {"check_id": "rules.cicd-audit-rules.privilege.write-all"},
            {"check_id": "workspace.rules.cicd-audit-rules.pwn-request.merge-ref-checkout"},
            {"check_id": "some.other.path.cicd-audit-rules.injection.genv-write-untrusted"},
        ]
    }
    audit.normalize_rule_ids(payload, "/any/rules")
    assert [r["check_id"] for r in payload["results"]] == [
        "cicd-audit-rules.privilege.write-all",
        "cicd-audit-rules.pwn-request.merge-ref-checkout",
        "cicd-audit-rules.injection.genv-write-untrusted",
    ]


def test_normalize_rule_ids_keeps_foreign_rules():
    payload = {"results": [{"check_id": "yaml.other-set.some-rule"}]}
    audit.normalize_rule_ids(payload, "/workspace/rules")
    assert payload["results"][0]["check_id"] == "yaml.other-set.some-rule"


def test_should_fail_on_threshold_findings():
    results = [{"extra": {"severity": "ERROR"}}]
    assert audit.should_fail(results, [], "ERROR") is True
    assert audit.should_fail([{"extra": {"severity": "INFO"}}], [], "ERROR") is False


def test_should_fail_on_scan_errors_even_without_findings():
    # an incomplete scan must never look like a clean one
    assert audit.should_fail([], [{"message": "parse error"}], "ERROR") is True
    assert audit.should_fail([], [], "ERROR") is False


def test_parse_args_defaults():
    args = audit.parse_args([])
    assert args.paths == ".github/workflows"
    assert args.severity_threshold == "ERROR"
    assert args.sarif_file == "cicd-audit-rules.sarif"
    assert not args.no_sarif
    assert not args.no_summary
    assert args.rules == str(audit.DEFAULT_RULES)


def test_parse_args_custom():
    args = audit.parse_args(
        [
            "--paths", "a,b",
            "--rules", "/tmp/rules",
            "--extra-configs", "p/github-actions,/more/rules",
            "--severity-threshold", "WARNING",
            "--sarif-file", "out.sarif",
            "--no-summary",
        ]
    )
    assert args.paths == "a,b"
    assert args.extra_configs == "p/github-actions,/more/rules"
    assert args.severity_threshold == "WARNING"
    assert args.no_summary


def test_missing_scan_target_returns_exit_2(tmp_path, capsys):
    code = audit.main(["--paths", str(tmp_path / "nope"), "--no-sarif", "--no-summary"])
    assert code == 2
