# event-head-context-in-env

**Rule id:** `cicd-audit-rules.pwn-request.event-head-context-in-env` · **Severity:** warning

Pull request head or workflow_run head context is passed to a step through an environment variable. Passing untrusted refs through env vars is the safe pattern for shell interpolation - but if a step uses these values to fetch, build or execute code (git clone, gh pr checkout, scripts, images), the workflow runs attacker-controlled code in a privileged context. Verify no step consumes these env vars to run fork code.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/event-head-context-in-env.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/event-head-context-in-env.test.yaml)

