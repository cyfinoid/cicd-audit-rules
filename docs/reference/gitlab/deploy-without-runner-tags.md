# deploy-without-runner-tags

**Rule id:** `cicd-audit-rules.gitlab-ci.deploy-without-runner-tags` · **Severity:** warning

A deploy/release job sets no runner tags, so it runs on any runner that accepts untagged jobs - including shared or untrusted runners outside your control. Pin deploy jobs to specific, protected runner tags.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/runners/](https://docs.gitlab.com/ee/ci/runners/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/deploy-without-runner-tags.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/deploy-without-runner-tags.test.yaml)

