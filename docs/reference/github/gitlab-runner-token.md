# gitlab-runner-token

**Rule id:** `cicd-audit-rules.secrets.gitlab-runner-token` · **Severity:** error

String that looks like a GitLab runner authentication token (glrt-...) is committed in this workflow. A runner token lets anyone register and impersonate the runner. Revoke it in project settings and reference it via secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets, gitlab |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/runners/](https://docs.gitlab.com/ee/ci/runners/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/gitlab-runner-token.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/gitlab-runner-token.test.yaml)

