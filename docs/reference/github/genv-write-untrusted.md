# genv-write-untrusted

**Rule id:** `cicd-audit-rules.injection.genv-write-untrusted` · **Severity:** error

Untrusted event data is written to $GITHUB_ENV or $GITHUB_OUTPUT. Values stored there are exposed to later steps as environment variables and via the env/outputs contexts - downstream steps and actions may interpolate them into commands or treat them as trusted workflow data, turning untrusted input into code execution. Write only fixed values, or sanitize against a strict allowlist first.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/genv-write-untrusted.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/genv-write-untrusted.test.yaml)

