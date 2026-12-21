# untrusted-variable-in-script

**Rule id:** `cicd-audit-rules.gitlab-ci.untrusted-variable-in-script` · **Severity:** warning

A script uses a predefined GitLab variable that an outsider controls (commit message/title/branch, merge request title/description/labels). The runner hands the script to the shell, which expands the variable: a crafted commit message or branch name becomes shell syntax in a job that may run on a protected runner with secrets. Quote the variable, validate it against a strict allowlist, or avoid interpolating it.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/variables/](https://docs.gitlab.com/ee/ci/variables/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/untrusted-variable-in-script.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/untrusted-variable-in-script.test.yaml)

