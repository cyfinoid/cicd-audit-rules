# untrusted-variable-eval

**Rule id:** `cicd-audit-rules.gitlab-ci.untrusted-variable-eval` · **Severity:** error

A script evaluates attacker-controllable predefined variables (commit message, branch name, merge request title) with eval, sh -c, python -c or node -e. Those values are chosen by whoever pushes or opens the merge request; re-parsing them as code executes their syntax with the job's credentials. Pass the value as an argument to a fixed script and validate it before use.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/variables/](https://docs.gitlab.com/ee/ci/variables/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/untrusted-variable-eval.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/untrusted-variable-eval.test.yaml)

