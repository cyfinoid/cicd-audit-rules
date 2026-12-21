# self-hosted-runner

**Rule id:** `cicd-audit-rules.privilege.self-hosted-runner` · **Severity:** warning

This workflow targets self-hosted runners. In repositories that outsiders can trigger workflows in (pull_request, issue_comment, etc.), untrusted code can reach the runner host, persist between jobs on non-ephemeral machines and poison later trusted runs - including release pipelines sharing the runner group. Use ephemeral, isolated runners for anything untrusted events can reach, and keep untrusted and trusted workflows in separate runner groups.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)
- [https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/security-hardening-for-self-hosted-runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/security-hardening-for-self-hosted-runners)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/self-hosted-runner.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/self-hosted-runner.test.yaml)

