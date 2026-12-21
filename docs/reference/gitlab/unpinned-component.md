# unpinned-component

**Rule id:** `cicd-audit-rules.gitlab-ci.unpinned-component` · **Severity:** error

A CI/CD component is included at a moving ref (~latest, main, master, dev): the component author's next push changes what runs in your pipeline. Include components with a full semantic version or commit SHA (component: path@1.2.3 / @sha). Components without any @version suffix are also moving refs.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/components/](https://docs.gitlab.com/ee/ci/components/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/unpinned-component.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/unpinned-component.test.yaml)

