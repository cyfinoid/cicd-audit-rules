# cicd-audit-rules

**Security audit rules for every CI/CD pipeline — GitHub Actions, GitLab CI
and Jenkins.**

91 semgrep rules that audit pipeline definitions for the vulnerabilities
that actually get exploited: pwn requests, script injection, artifact and
cache poisoning, dependency confusion, hardcoded credentials, privilege
gaps — tuned for the threats that still work after the 2026 platform
hardening.

- **GitHub Actions** — 49 rules for `.github/workflows` and composite actions
- **GitLab CI** — 38 rules for `.gitlab-ci.yml`
- **Jenkins** — 4 rules for `Jenkinsfile` (generic text mode)

Every rule ships with an annotated bad/good test fixture and an occurrence
count asserted end-to-end — 90/90 tests green.

## Quick start

```bash
pip install semgrep==1.180.0

# GitHub Actions (default target of the bundled action)
semgrep scan --config rules/github .github/workflows

# GitLab CI
semgrep scan --config rules/gitlab .gitlab-ci.yml

# Jenkins (generic mode; the action passes --scan-unknown-extensions automatically)
semgrep scan --config rules/jenkins --scan-unknown-extensions Jenkinsfile
```

Or use the bundled GitHub Action:

```yaml
- uses: cyfinoid/cicd-audit-rules@main
  with:
    paths: .github/workflows
    severity-threshold: ERROR
```

## Where to look

- **Catalog**: see the README at the
  [repository](https://github.com/cyfinoid/cicd-audit-rules) for the full
  annotated rule catalog.
- **Coverage**: how this collection compares to actsense, gh-workflow-auditor
  and legitify — [Coverage matrix](coverage-matrix.md).
- **Per-check reference**: the navigation sections list every rule with its
  severity, remediation guidance and sources.
