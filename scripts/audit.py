#!/usr/bin/env python3
"""cicd-audit-rules orchestrator.

Runs the bundled Semgrep rules collection (plus any extra configs) against
the requested paths, then emits:
  - SARIF (for GitHub code scanning / artifact upload)
  - a Markdown job summary ($GITHUB_STEP_SUMMARY when available)
  - an exit code based on the severity threshold

Exit codes:
  0 - no findings at or above the severity threshold (and no scan errors)
  1 - findings at or above the severity threshold
  2 - semgrep failed to run or the invocation was invalid
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sarif as sarif_mod  # noqa: E402
import summarize as summarize_mod  # noqa: E402

DEFAULT_RULES = Path(__file__).resolve().parent.parent / "rules"
SEVERITY_RANK = {"INFO": 0, "WARNING": 1, "ERROR": 2}


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit GitHub Actions workflows with Semgrep.")
    parser.add_argument(
        "--paths",
        default=".github/workflows",
        help="Comma-separated scan targets (default: .github/workflows)",
    )
    parser.add_argument(
        "--rules",
        default=str(DEFAULT_RULES),
        help="Bundled rules directory (default: <repo>/rules)",
    )
    parser.add_argument(
        "--extra-configs",
        default="",
        help="Comma-separated additional semgrep configs (e.g. 'p/github-actions,/path/to/rules')",
    )
    parser.add_argument(
        "--severity-threshold",
        choices=sorted(SEVERITY_RANK, key=SEVERITY_RANK.get),
        default="ERROR",
        help="Minimum severity that fails the run (default: ERROR)",
    )
    parser.add_argument(
        "--sarif-file",
        default="cicd-audit-rules.sarif",
        help="Where to write the SARIF report (default: cicd-audit-rules.sarif)",
    )
    parser.add_argument(
        "--no-sarif",
        action="store_true",
        help="Skip writing the SARIF report",
    )
    parser.add_argument(
        "--no-summary",
        action="store_true",
        help="Skip writing the Markdown summary ($GITHUB_STEP_SUMMARY)",
    )
    return parser.parse_args(argv)


def run_semgrep(rules: str, extra_configs: list[str], paths: list[str]) -> tuple[dict, int]:
    """Run semgrep and return (json payload, exit code)."""
    configs = []
    for cfg in [rules, *extra_configs]:
        cfg = cfg.strip()
        if cfg:
            configs += ["--config", cfg]
    cmd = ["semgrep", "scan", "--json", "--scan-unknown-extensions", *configs, *paths]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    except FileNotFoundError:
        print("error: semgrep not found on PATH", file=sys.stderr)
        raise SystemExit(2)
    if proc.returncode not in (0, 1):
        print(f"error: semgrep exited {proc.returncode}\n{proc.stderr[-2000:]}", file=sys.stderr)
        raise SystemExit(2)
    try:
        return json.loads(proc.stdout or "{}"), proc.returncode
    except json.JSONDecodeError as exc:
        print(f"error: could not parse semgrep output: {exc}", file=sys.stderr)
        raise SystemExit(2)


def normalize_rule_ids(semgrep_json: dict, rules_dir: str) -> dict:
    """Strip the config-path prefix semgrep adds to rule ids.

    Loading rules from a directory renames ids to '<relative-path>.<rule-id>',
    where the path prefix depends on the current working directory. Our ids
    are already unique, so recover them by suffix: everything from
    'cicd-audit-rules.' onwards. Foreign rule ids (e.g. from extra configs) are
    left untouched.
    """
    marker = "cicd-audit-rules."
    for result in semgrep_json.get("results", []):
        check_id = result.get("check_id", "")
        _, _, suffix = check_id.partition(marker)
        if suffix:
            result["check_id"] = marker + suffix
    return semgrep_json


def should_fail(results: list[dict], scan_errors: list[dict], threshold: str) -> bool:
    """Decide whether the audit fails.

    Fails when any finding meets the severity threshold, or when semgrep
    reported scan errors (an incomplete scan must not look like a clean one).
    """
    if scan_errors:
        return True
    return count_at_or_above(results, threshold) > 0


def count_at_or_above(results: list[dict], threshold: str) -> int:
    limit = SEVERITY_RANK[threshold]
    return sum(
        1
        for r in results
        if SEVERITY_RANK.get(r.get("extra", {}).get("severity", "INFO"), 0) >= limit
    )


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    paths = [p.strip() for p in args.paths.split(",") if p.strip()]
    extra_configs = [c for c in args.extra_configs.split(",") if c.strip()]
    for target in paths:
        if not Path(target).exists():
            print(f"error: scan target does not exist: {target}", file=sys.stderr)
            return 2

    semgrep_json, _rc = run_semgrep(args.rules, extra_configs, paths)
    normalize_rule_ids(semgrep_json, args.rules)
    results = semgrep_json.get("results", [])
    scanned = len(semgrep_json.get("paths", {}).get("scanned", []))

    if not args.no_sarif:
        sarif_doc = sarif_mod.build_sarif(semgrep_json)
        Path(args.sarif_file).write_text(json.dumps(sarif_doc, indent=2), encoding="utf-8")
        print(f"SARIF written to {args.sarif_file}")

    if not args.no_summary:
        summary = summarize_mod.build_summary(semgrep_json, scanned_files=scanned)
        summary_env = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary_env:
            Path(summary_env).open("a", encoding="utf-8").write(summary + "\n")
        print(summary)

    failing = count_at_or_above(results, args.severity_threshold)
    scan_errors = semgrep_json.get("errors", [])
    print(f"Findings at or above {args.severity_threshold}: {failing}")
    if scan_errors:
        print(f"Scan errors: {len(scan_errors)} (see the SARIF/summary for details)")
    return 1 if should_fail(results, scan_errors, args.severity_threshold) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
