# env-indirect-untrusted

**Rule id:** `cicd-audit-rules.injection.env-indirect-untrusted` · **Severity:** error

Untrusted event data is passed through a step environment variable and the same step's script either interpolates it back via ${{ env.* }} (re-opening the injection channel the env var was supposed to close) or writes shell variables derived from it to $GITHUB_ENV/$GITHUB_OUTPUT (poisoning later steps, which can define LD_PRELOAD/NODE_OPTIONS or alter PATH). Consume untrusted env values as quoted shell variables only, and never persist them to the workflow env/output files.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)
- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/env-indirect-untrusted.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/env-indirect-untrusted.test.yaml)

