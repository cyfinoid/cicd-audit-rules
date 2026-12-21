# personal-access-token-in-ci

**Rule id:** `cicd-audit-rules.gitlab-ci.personal-access-token-in-ci` · **Severity:** warning

The job authenticates with a personal access token (PRIVATE-TOKEN header, glpat- token or a PAT-named variable). PATs are long-lived and tied to a person; use the job's short-lived CI_JOB_TOKEN for API and registry access, or a group-scoped token.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/ci_job_token.html](https://docs.gitlab.com/ee/ci/jobs/ci_job_token.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/personal-access-token-in-ci.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/personal-access-token-in-ci.test.yaml)

