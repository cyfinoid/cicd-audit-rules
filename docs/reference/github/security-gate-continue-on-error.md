# security-gate-continue-on-error

**Rule id:** `cicd-audit-rules.privilege.security-gate-continue-on-error` · **Severity:** warning

continue-on-error: true on a security/audit step means vulnerabilities, exposed secrets or license violations found by the scan will not fail the build - the gate exists but silently passes. If the step is allowed to warn, route its findings to a visible report (code scanning, job summary) instead of suppressing failures, and remove the flag once the findings are triaged.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/security-gate-continue-on-error.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/security-gate-continue-on-error.test.yaml)

