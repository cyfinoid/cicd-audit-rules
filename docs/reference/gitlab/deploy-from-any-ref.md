# deploy-from-any-ref

**Rule id:** `cicd-audit-rules.gitlab-ci.deploy-from-any-ref` · **Severity:** error

A deploy/release job is not limited to the default branch, tags or protected refs (no rules/only/except restricting it). Any branch - and potentially merge-request code - can reach the production deployment and its credentials. Add rules restricting the job to protected refs, and protect the environment in project settings.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/environments/](https://docs.gitlab.com/ee/ci/environments/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/deploy-from-any-ref.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/deploy-from-any-ref.test.yaml)

