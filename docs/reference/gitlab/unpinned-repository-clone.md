# unpinned-repository-clone

**Rule id:** `cicd-audit-rules.gitlab-ci.unpinned-repository-clone` · **Severity:** warning

A script clones another repository or checks out a ref from a variable, so the cloned code is whatever that ref serves at run time. Pin clones to a full commit SHA and verify it before use.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/](https://docs.gitlab.com/ee/ci/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/unpinned-repository-clone.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/unpinned-repository-clone.test.yaml)

