# insecure-remote-include

**Rule id:** `cicd-audit-rules.gitlab-ci.insecure-remote-include` · **Severity:** error

The pipeline includes configuration fetched over plain HTTP. The included content defines what jobs run; a network attacker can rewrite it in transit. Use HTTPS - and prefer a pinned include:project.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/includes/](https://docs.gitlab.com/ee/ci/includes/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/insecure-remote-include.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/insecure-remote-include.test.yaml)

