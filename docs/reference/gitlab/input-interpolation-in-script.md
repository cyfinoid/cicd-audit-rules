# input-interpolation-in-script

**Rule id:** `cicd-audit-rules.gitlab-ci.input-interpolation-in-script` · **Severity:** warning

A job interpolates a pipeline input into its script with $[[ inputs.name ]]. Inputs are substituted into the configuration text before the job runs, so a value containing quotes, semicolons or $(...) becomes part of the command. Pass the input through a job variable and quote it in the script, or restrict it with options:/regex:.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/inputs/](https://docs.gitlab.com/ee/ci/inputs/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/input-interpolation-in-script.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/input-interpolation-in-script.test.yaml)

