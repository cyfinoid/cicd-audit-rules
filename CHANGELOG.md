# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Keep this file high-level: one bullet per user-visible change, grouped under the
right heading. Record the blow-by-blow detail (commands, diffs, reasoning) in
`DETAILED_CHANGELOG.md` instead.

## [Unreleased]

### Changed

- **Rule layout: one file per check** across all systems
  (`rules/github|gitlab|jenkins/<check>.yaml` + matching per-check test
  files) — the largest rule file is 62 lines; the previous family monoliths
  (up to 355 lines / 12 rules) are gone. 91 per-check pairs, 91/91
  annotated tests green.

### Added

- **CI/CD-wide review**: the collection now covers GitHub Actions (49 rules),
  **GitLab CI (38 rules, `gitlab-ci.*` family adapted from actsense 1.5.0's
  GitLab ruleset — PR #41)** and **Jenkins (4 generic-mode rules for
  Jenkinsfiles)** — 91 rules total. The audit CLI scans `.gitlab-ci.yml` and
  extensionless `Jenkinsfile` targets (`--scan-unknown-extensions`); GitLab
  and Jenkins rules are path-scoped so multi-system scans don't cross-fire.
- `actions-audit`: a Semgrep rules collection (49 GitHub Actions rules across six families:
  pwn-request, injection, poisoning, privilege, supply-chain and secrets)
  plus a composite GitHub Action that audits GitHub Actions workflows,
  targeting the 2026 residual-risk threat model not covered by
  `p/github-actions`.
- `secrets.*` family: 17 gitleaks-style credential-pattern rules as native
  semgrep `pattern-regex` rules (GitHub/AWS/GitLab/npm/PyPI/Stripe/Google/
  OpenAI/Anthropic/SendGrid tokens, Slack & Discord webhooks, JWTs, private
  key blocks, credentials-in-URL) — no external secret scanner needed for
  workflow files.
- Coverage matrix (`docs/coverage-matrix.md`) mapping every check in the
  three reference tools (actsense, gh-workflow-auditor, legitify) to this
  collection; 10 gap-closing rules added from it (env-indirect injection,
  secrets-in-run/matrix, hardcoded credentials, artifact secret material,
  security-gate continue-on-error, artifact retention, untrusted
  workflow_dispatch inputs, unpinned package installs, obfuscated
  execution) plus a `services:` image extension to the docker rule.
- Test harness: annotated per-family unit tests (`semgrep --test`; 29 of 30
  rules carry annotated bad/good cases — the file-level
  `privilege.missing-permissions` rule is covered by the e2e corpus), a
  frozen bad/good sample corpus with an occurrence-count findings manifest,
  and pytest coverage for the SARIF/summary/e2e/audit helper scripts.
- `scripts/audit.py` CLI producing SARIF + Markdown job summaries with
  severity-threshold and scan-error gating.

### Changed

### Deprecated

### Removed

### Fixed

### Security
