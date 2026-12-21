"""Unit tests for scripts/e2e.py comparison logic (no semgrep invocation)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import e2e


def test_exact_match_has_no_problems():
    manifest = {"bad/a.yml": {"rule.one": 1, "rule.two": 2}, "good/b.yml": {}}
    found = {"bad/a.yml": {"rule.one": 1, "rule.two": 2}, "good/b.yml": {}}
    assert e2e.compare(manifest, found) == []


def test_good_sample_with_findings_is_flagged():
    manifest = {"good/b.yml": {}}
    found = {"good/b.yml": {"rule.one": 1}}
    problems = e2e.compare(manifest, found)
    assert any("GOOD sample" in p and "rule.one" in p for p in problems)


def test_bad_sample_without_findings_is_flagged():
    manifest = {"bad/a.yml": {"rule.one": 1}}
    found = {"bad/a.yml": {}}
    problems = e2e.compare(manifest, found)
    assert any("NO findings" in p for p in problems)


def test_stopped_firing_and_unexpected_are_both_reported():
    manifest = {"bad/a.yml": {"rule.one": 1, "rule.two": 1}}
    found = {"bad/a.yml": {"rule.two": 1, "rule.three": 1}}
    problems = e2e.compare(manifest, found)
    assert any("stopped firing" in p and "rule.one" in p for p in problems)
    assert any("unexpected new findings" in p and "rule.three" in p for p in problems)


def test_occurrence_count_mismatch_is_flagged():
    manifest = {"bad/a.yml": {"rule.one": 1}}
    found = {"bad/a.yml": {"rule.one": 3}}
    problems = e2e.compare(manifest, found)
    assert any("fired 3x, expected 1x" in p and "rule.one" in p for p in problems)


def test_matching_occurrence_counts_pass():
    manifest = {"bad/a.yml": {"rule.one": 2}}
    found = {"bad/a.yml": {"rule.one": 2}}
    assert e2e.compare(manifest, found) == []


def test_unlisted_and_stale_manifest_entries(tmp_path):
    manifest = {"bad/gone.yml": {"rule.one": 1}}
    (tmp_path / "bad").mkdir()
    (tmp_path / "bad" / "new.yml").write_text("on: push\n")
    problems = e2e.check_file_consistency(manifest, tmp_path)
    assert any("not in manifest" in p and "bad/new.yml" in p for p in problems)
    assert any("no sample file" in p and "bad/gone.yml" in p for p in problems)


def test_check_file_consistency_sees_yaml_extension(tmp_path):
    manifest = {}
    (tmp_path / "bad").mkdir()
    (tmp_path / "bad" / "new.yaml").write_text("on: push\n")
    problems = e2e.check_file_consistency(manifest, tmp_path)
    assert any("bad/new.yaml" in p for p in problems)


def test_check_file_consistency_clean(tmp_path):
    manifest = {"bad/new.yml": {"rule.one": 1}}
    (tmp_path / "bad").mkdir()
    (tmp_path / "bad" / "new.yml").write_text("on: push\n")
    assert e2e.check_file_consistency(manifest, tmp_path) == []


def test_bad_sample_that_fires_everything_expected():
    # a bad sample listed in the manifest but with zero actual findings is
    # already covered above; a good sample that is expected to have findings
    # (mis-frozen manifest) should be flagged as mismatch both ways
    manifest = {"good/b.yml": ["rule.one"]}
    found = {"good/b.yml": set()}
    problems = e2e.compare(manifest, found)
    assert any("NO findings" in p for p in problems)
