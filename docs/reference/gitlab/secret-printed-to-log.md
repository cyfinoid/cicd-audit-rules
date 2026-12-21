# secret-printed-to-log

**Rule id:** `cicd-audit-rules.gitlab-ci.secret-printed-to-log` · **Severity:** warning

A script echoes a credential-valued variable (CI_JOB_TOKEN, registry password, anything named TOKEN/PASSWORD/SECRET/KEY) or dumps the whole environment. Job logs are visible to everyone with read access and are archived. Drop the debug output, or print only non-secret metadata.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_logs.html](https://docs.gitlab.com/ee/ci/jobs/job_logs.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/secret-printed-to-log.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/secret-printed-to-log.test.yaml)

