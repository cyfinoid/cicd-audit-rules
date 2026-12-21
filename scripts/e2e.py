#!/usr/bin/env python3
"""End-to-end guard for the sample corpus.

Compares the rules' actual findings on samples/bad and samples/good against
the frozen manifest samples/expected.json:
  - every bad sample must produce EXACTLY the expected rule ids
  - every good sample must produce NO findings
  - every file present under samples/ must be listed in the manifest

This catches both directions of a regression: rules that stop firing and
rules that start crying wolf.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLES = REPO_ROOT / "samples"
MANIFEST = SAMPLES / "expected.json"


def run_scan(rules_dir: Path) -> dict[str, set[str]]:
    """Scan the samples tree and return {relative path: {rule id: count}}."""
    cmd = [
        "semgrep", "scan", "--json", "--config", str(rules_dir), str(SAMPLES),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode not in (0, 1):
        raise SystemExit(f"semgrep failed: {proc.stderr[-500:]}")
    payload = json.loads(proc.stdout or "{}")
    found: dict[str, dict[str, int]] = defaultdict(dict)

    def norm_id(check_id: str) -> str:
        # a directory config prefixes rule ids with the config path relative
        # to the cwd ("rules.github." etc); recover the collection id by suffix
        marker = "cicd-audit-rules."
        _, _, suffix = check_id.partition(marker)
        return marker + suffix if suffix else check_id

    scanned = payload.get("paths", {}).get("scanned", [])
    for p in scanned:
        rel = Path(p).relative_to(SAMPLES).as_posix()
        found.setdefault(rel, {})
    for r in payload.get("results", []):
        rel = Path(r["path"]).relative_to(SAMPLES).as_posix()
        rule_id = norm_id(r["check_id"])
        found[rel][rule_id] = found[rel].get(rule_id, 0) + 1
    return found


def compare(
    manifest: dict[str, dict[str, int]], found: dict[str, dict[str, int]]
) -> list[str]:
    """Pure manifest-vs-findings comparison (no filesystem access).

    The manifest maps file -> {rule id: expected occurrence count}; both
    presence and count must match exactly.
    """
    problems: list[str] = []
    expected_files = set(manifest)
    actual_files = set(found)

    for path in sorted(expected_files | actual_files):
        expected: dict[str, int] = manifest.get(path, {})
        actual: dict[str, int] = found.get(path, {})
        if not expected and actual:
            problems.append(
                f"GOOD sample {path} produced findings: {sorted(actual)}"
            )
        elif expected and not actual:
            problems.append(
                f"BAD sample {path} produced NO findings; expected {sorted(expected)}"
            )
        else:
            missing = sorted(set(expected) - set(actual))
            extra = sorted(set(actual) - set(expected))
            if missing:
                problems.append(f"{path}: rules stopped firing: {missing}")
            if extra:
                problems.append(f"{path}: unexpected new findings: {extra}")
            for rule in sorted(set(expected) & set(actual)):
                if expected[rule] != actual[rule]:
                    problems.append(
                        f"{path}: {rule} fired {actual[rule]}x, expected {expected[rule]}x"
                    )
    return problems


def check_file_consistency(manifest: dict[str, list[str]], samples_root: Path) -> list[str]:
    """Ensure manifest and sample files on disk stay in sync."""
    problems: list[str] = []
    unlisted = sorted(
        p.relative_to(samples_root).as_posix()
        for p in samples_root.rglob("*.y*ml")
        if p.relative_to(samples_root).as_posix() not in manifest
    )
    if unlisted:
        problems.append(f"files present but not in manifest: {unlisted}")
    stale = sorted(p for p in manifest if not (samples_root / p).exists())
    if stale:
        problems.append(f"manifest entries with no sample file: {stale}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rules", default=str(REPO_ROOT / "rules"))
    parser.add_argument("--update", action="store_true", help="Rewrite the manifest from a fresh scan")
    args = parser.parse_args(argv)

    found = run_scan(Path(args.rules))
    if args.update:
        manifest = {k: dict(sorted(v.items())) for k, v in sorted(found.items())}
        MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"manifest updated: {MANIFEST}")
        return 0

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    problems = compare(manifest, found) + check_file_consistency(manifest, SAMPLES)
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        print(f"\n{len(problems)} problem(s). Fix rules/samples or re-freeze with --update.")
        return 1
    print(f"e2e OK: {len(manifest)} sample file(s) match the manifest exactly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
