# remote-include

**Rule id:** `cicd-audit-rules.gitlab-ci.remote-include` · **Severity:** warning

The pipeline includes configuration from a remote URL. The included file defines what jobs run with this project's runners and variables; anyone controlling that URL controls the pipeline. Prefer include:project pinned to a commit SHA in a repository you control.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/includes/](https://docs.gitlab.com/ee/ci/includes/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/remote-include.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/remote-include.test.yaml)

