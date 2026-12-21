# full-git-history

**Rule id:** `cicd-audit-rules.gitlab-ci.full-git-history` · **Severity:** info

The pipeline fetches the full repository history (GIT_DEPTH: 0). Full history widens what a compromised job can learn (past commits, deleted secrets in history) and slows pipelines. Fetch a shallow clone unless a task genuinely needs the history.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/pipelines/settings.html](https://docs.gitlab.com/ee/ci/pipelines/settings.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/full-git-history.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/full-git-history.test.yaml)

