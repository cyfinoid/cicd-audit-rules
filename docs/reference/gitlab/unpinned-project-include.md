# unpinned-project-include

**Rule id:** `cicd-audit-rules.gitlab-ci.unpinned-project-include` · **Severity:** warning

At least one include:project entry has no ref, so it follows the other project's default branch: their next push changes your pipeline. Pin every project include to a full commit SHA. (If some entries do pin refs, split this include list.)

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/includes/](https://docs.gitlab.com/ee/ci/includes/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/unpinned-project-include.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/unpinned-project-include.test.yaml)

