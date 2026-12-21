#!/usr/bin/env python3
"""Render a Markdown job summary from Semgrep JSON output.

Pure functions only so rendering is unit-testable without running semgrep.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

SEVERITY_ORDER = ("ERROR", "WARNING", "INFO")


def _severity_counts(results: list[dict[str, Any]]) -> Counter:
    return Counter(r.get("extra", {}).get("severity", "INFO") for r in results)


def _headline(counts: Counter) -> str:
    if not counts:
        return "✅ **cicd-audit-rules**: no findings in the scanned workflows."
    parts = [f"{counts[s]} {s.lower()}" for s in SEVERITY_ORDER if counts.get(s)]
    return f"⚠️ **cicd-audit-rules**: {', '.join(parts)} finding(s)."


def _findings_section(results: list[dict[str, Any]]) -> str:
    if not results:
        return ""
    by_severity: dict[str, list[dict[str, Any]]] = {}
    for r in results:
        by_severity.setdefault(r.get("extra", {}).get("severity", "INFO"), []).append(r)

    lines = ["", "## Findings", ""]
    for severity in SEVERITY_ORDER:
        for r in by_severity.get(severity, []):
            rule = r.get("check_id", "unknown")
            path = r.get("path") or ""
            if path.startswith("./"):
                path = path[2:]
            line = r.get("start", {}).get("line", "?")
            message = " ".join(r.get("extra", {}).get("message", "").split())
            if len(message) > 220:
                message = message[:217] + "..."
            lines.append(
                f"- **`{rule}`** ({severity.lower()}) — `{path}:{line}` — {message}"
            )
    return "\n".join(lines)


def build_summary(semgrep_json: dict[str, Any], scanned_files: int = 0) -> str:
    """Build the Markdown summary document."""
    results = semgrep_json.get("results", [])
    counts = _severity_counts(results)
    errors = semgrep_json.get("errors", [])

    lines: list[str] = [_headline(counts), ""]
    if scanned_files:
        lines.append(f"Scanned {scanned_files} file(s).")
    if counts:
        lines += [
            "",
            "| Severity | Count |",
            "| --- | ---: |",
        ]
        for severity in SEVERITY_ORDER:
            if counts.get(severity):
                lines.append(f"| {severity.lower()} | {counts[severity]} |")

    scan_errors = len(errors)
    if scan_errors:
        lines += [
            "",
            f"> ⚠️ semgrep reported {scan_errors} scan error(s); results may be incomplete.",
        ]
    lines.append(_findings_section(results))
    lines.append("")
    lines.append("_Powered by the [cicd-audit-rules](../README.md) rules collection._")
    return "\n".join(lines)
