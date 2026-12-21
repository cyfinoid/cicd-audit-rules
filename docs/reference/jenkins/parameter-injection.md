# parameter-injection

**Rule id:** `cicd-audit-rules.jenkins.parameter-injection` · **Severity:** error

A sh/bat step interpolates a Jenkins parameter or change/branch variable (params.*, env.BRANCH_NAME, env.CHANGE_*) into the command string. Groovy interpolation happens before the shell runs: whoever controls the parameter (any user who can start the build, or an attacker-controlled branch name) executes shell syntax with the job's credentials. Pass the value through withCredentials/single-quoted environment assignment and validate it against an allowlist before use.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | jenkins, ci-cd |
| Category | security |

## References

- [https://www.jenkins.io/doc/book/pipeline/syntax/](https://www.jenkins.io/doc/book/pipeline/syntax/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/jenkins/parameter-injection.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/jenkins/parameter-injection.test.yaml)

