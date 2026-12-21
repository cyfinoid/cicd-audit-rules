# allow-failure-on-critical

**Rule id:** `cicd-audit-rules.gitlab-ci.allow-failure-on-critical` · **Severity:** warning

A deploy/release/security job sets allow_failure: true, so the pipeline passes green even when the deployment or scan fails. Remove the flag from critical jobs, or split the best-effort part into a separate non-critical job.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_control.html](https://docs.gitlab.com/ee/ci/jobs/job_control.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/allow-failure-on-critical.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/allow-failure-on-critical.test.yaml)

