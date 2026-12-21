# composite-inputs-in-run

**Rule id:** `cicd-audit-rules.injection.composite-inputs-in-run` · **Severity:** warning

A composite action interpolates its own inputs into a run script. Composite actions are frequently invoked with event-derived values (e.g. called from a pull_request_target workflow passing a PR title or branch name), so inputs must be treated as untrusted shell content. Have the caller pass inputs via env: and read them as quoted environment variables inside the script instead.

| Field | Value |
| --- | --- |
| Confidence | LOW |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/composite-inputs-in-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/composite-inputs-in-run.test.yaml)

