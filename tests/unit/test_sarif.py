"""Unit tests for scripts/sarif.py (semgrep JSON -> SARIF 2.1.0)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import pytest

import sarif


@pytest.fixture
def sample_semgrep_json():
    return {
        "version": "1.180.0",
        "errors": [],
        "paths": {"scanned": [".github/workflows/ci.yml"]},
        "results": [
            {
                "check_id": "cicd-audit-rules.privilege.write-all",
                "path": ".github/workflows/ci.yml",
                "start": {"line": 9, "col": 3, "offset": 100},
                "end": {"line": 9, "col": 25, "offset": 122},
                "extra": {
                    "severity": "ERROR",
                    "message": "permissions: write-all grants every token full write access.",
                    "fingerprint": "0xabc123",
                },
            },
            {
                "check_id": "cicd-audit-rules.pwn-request.merge-ref-checkout",
                "path": ".github/workflows/deploy.yml",
                "start": {"line": 14, "col": 1, "offset": 300},
                "end": {"line": 16, "col": 40, "offset": 420},
                "extra": {
                    "severity": "WARNING",
                    "message": "refs/pull/N/merge is a mutable ref.",
                    "fingerprint": "0xdef456",
                },
            },
            {
                "check_id": "cicd-audit-rules.poisoning.artifact-download-in-workflow-run",
                "path": ".github/workflows/deploy.yml",
                "start": {"line": 21, "col": 1, "offset": 500},
                "end": {"line": 21, "col": 30, "offset": 529},
                "extra": {
                    "severity": "INFO",
                    "message": "Artifact download in workflow_run workflow.",
                    "fingerprint": "",
                },
            },
        ],
    }


def test_build_sarif_structure(sample_semgrep_json):
    doc = sarif.build_sarif(sample_semgrep_json)
    assert doc["version"] == "2.1.0"
    assert len(doc["runs"]) == 1
    run = doc["runs"][0]
    assert run["tool"]["driver"]["name"] == sarif.DRIVER_NAME
    assert run["tool"]["driver"]["semanticVersion"] == "1.180.0"


def test_build_sarif_rules_deduplicated(sample_semgrep_json):
    doc = sarif.build_sarif(sample_semgrep_json)
    rules = doc["runs"][0]["tool"]["driver"]["rules"]
    assert len(rules) == 3
    ids = [r["id"] for r in rules]
    assert ids == sorted(ids)  # sorted by id
    write_all = next(r for r in rules if r["id"] == "cicd-audit-rules.privilege.write-all")
    assert write_all["defaultConfiguration"]["level"] == "error"
    assert "write-all" in write_all["fullDescription"]["text"]


@pytest.mark.parametrize(
    ("severity", "level"),
    [
        ("ERROR", "error"),
        ("WARNING", "warning"),
        ("INFO", "note"),
        ("UNKNOWN", "note"),  # unknown severities degrade to note
    ],
)
def test_severity_mapping(sample_semgrep_json, severity, level):
    sample_semgrep_json["results"][0]["extra"]["severity"] = severity
    doc = sarif.build_sarif(sample_semgrep_json)
    assert doc["runs"][0]["results"][0]["level"] == level


def test_result_locations_and_fingerprints(sample_semgrep_json):
    doc = sarif.build_sarif(sample_semgrep_json)
    results = doc["runs"][0]["results"]
    first = results[0]
    assert first["ruleId"] == "cicd-audit-rules.privilege.write-all"
    loc = first["locations"][0]["physicalLocation"]
    assert loc["artifactLocation"]["uri"] == ".github/workflows/ci.yml"
    assert loc["artifactLocation"]["uriBaseId"] == "%SRCROOT%"
    assert loc["region"]["startLine"] == 9
    assert loc["region"]["endLine"] == 9
    assert first["partialFingerprints"]["matchBasedId/v1"] == "0xabc123"


def test_paths_are_normalized(sample_semgrep_json):
    sample_semgrep_json["results"][0]["path"] = "./.github/workflows/ci.yml"
    doc = sarif.build_sarif(sample_semgrep_json)
    uri = doc["runs"][0]["results"][0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
    assert not uri.startswith("./")


def test_empty_results(sample_semgrep_json):
    sample_semgrep_json["results"] = []
    doc = sarif.build_sarif(sample_semgrep_json)
    assert doc["runs"][0]["results"] == []
    assert doc["runs"][0]["tool"]["driver"]["rules"] == []


def test_load_and_convert(tmp_path, sample_semgrep_json):
    src = tmp_path / "semgrep.json"
    src.write_text(json.dumps(sample_semgrep_json))
    doc = sarif.load_and_convert(str(src))
    assert len(doc["runs"][0]["results"]) == 3
