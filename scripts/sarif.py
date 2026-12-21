#!/usr/bin/env python3
"""Convert Semgrep JSON output to SARIF 2.1.0.

Pure functions only (no I/O beyond string handling) so the conversion is
unit-testable without running semgrep.
"""
from __future__ import annotations

import json
from typing import Any

# Semgrep OSS severities mapped to SARIF levels.
SEVERITY_TO_LEVEL = {
    "ERROR": "error",
    "WARNING": "warning",
    "INFO": "note",
}

DRIVER_NAME = "cicd-audit-rules"
DRIVER_URI = "https://github.com/semgrep/semgrep"


def _rule_uri(rule_id: str) -> str:
    """Registry deep-link for a rule id, best effort."""
    return f"https://semgrep.dev/r?q={rule_id}"


def _rule_from_result(result: dict[str, Any]) -> dict[str, Any]:
    extra = result.get("extra", {})
    rule_id = result.get("check_id", "unknown")
    message = extra.get("message", "")
    severity = extra.get("severity", "INFO")
    return {
        "id": rule_id,
        "name": rule_id,
        "shortDescription": {"text": rule_id},
        "fullDescription": {"text": message},
        "helpUri": _rule_uri(rule_id),
        "defaultConfiguration": {"level": SEVERITY_TO_LEVEL.get(severity, "note")},
        "properties": {"severity": severity},
    }


def build_sarif(semgrep_json: dict[str, Any]) -> dict[str, Any]:
    """Build a SARIF 2.1.0 log from a semgrep --json payload."""
    rules: dict[str, dict[str, Any]] = {}
    results: list[dict[str, Any]] = []

    for result in semgrep_json.get("results", []):
        rule_id = result.get("check_id", "unknown")
        if rule_id not in rules:
            rules[rule_id] = _rule_from_result(result)
        start = result.get("start", {})
        end = result.get("end", {})
        path = result.get("path") or ""
        if path.startswith("./"):
            path = path[2:]
        results.append(
            {
                "ruleId": rule_id,
                "level": SEVERITY_TO_LEVEL.get(
                    result.get("extra", {}).get("severity", "INFO"), "note"
                ),
                "message": {"text": result.get("extra", {}).get("message", "")},
                "locations": [
                    {
                        "physicalLocation": {
                            "artifactLocation": {"uri": path, "uriBaseId": "%SRCROOT%"},
                            "region": {
                                "startLine": start.get("line", 1),
                                "startColumn": start.get("col", 1),
                                "endLine": end.get("line", start.get("line", 1)),
                                "endColumn": end.get("col", 1),
                            },
                        }
                    }
                ],
                "partialFingerprints": {
                    "matchBasedId/v1": result.get("extra", {}).get("fingerprint", "")
                },
            }
        )

    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": DRIVER_NAME,
                        "informationUri": DRIVER_URI,
                        "semanticVersion": semgrep_json.get("version", "0.0.0"),
                        "rules": sorted(rules.values(), key=lambda r: r["id"]),
                    }
                },
                "results": results,
            }
        ],
    }


def load_and_convert(semgrep_json_path: str) -> dict[str, Any]:
    """Read a semgrep JSON file and return the SARIF document."""
    with open(semgrep_json_path, encoding="utf-8") as f:
        return build_sarif(json.load(f))
