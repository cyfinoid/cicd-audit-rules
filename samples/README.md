# Sample corpus

Realistic GitHub Actions scenarios used to validate the `rules/` collection.

- **`bad/`** — attack scenarios from documented, real-world patterns. These
  files are intentionally vulnerable; every rule id they must produce is
  frozen in `expected.json` and enforced end-to-end by `scripts/e2e.py`.
- **`good/`** — hardened equivalents. They must produce **zero** findings
  from the bundled collection.

## Why some lines carry `# nosemgrep:` annotations

The fixtures are also scanned by generic scanners (e.g. the semgrep registry
set `p/github-actions` in repo-wide security scans). Findings on these trees
are expected by design:

- In `bad/`, the flagged constructs *are* the scenarios (mutable tags,
  `pull_request_target` checkouts, script injection) — silencing the
  registry's duplicate warning avoids double-reporting the same defect.
- In `good/`, the `# nosemgrep: github-actions-mutable-action-tag`
  annotations mark a deliberate, documented choice: `actions/checkout@v4.4.0`
  is a patched mutable major that inherits checkout's fork-checkout
  protections (see the Wiz 2026 reference in the root README). The registry
  rule demands full SHA pinning, which is stricter than this collection's
  policy.

Do not add `nosemgrep` annotations for rules from the bundled `rules/`
collection on `bad/` files — those findings are the point of the corpus and
are asserted by the manifest.

The `tests/*.test.yaml` unit-test corpora carry the same style of inline
`# nosemgrep:` annotations for the same reason: they contain deliberately
vulnerable `uses:`/`run:` lines that the registry set flags. The annotations
sit on the finding lines themselves, so line numbers never shift and the
`# ruleid:` annotations above them stay valid for `semgrep --test`.

Multi-file scenarios: `03a` + `03b` together form the artifact-poisoning
chain (unprivileged upload, privileged download+execute).
