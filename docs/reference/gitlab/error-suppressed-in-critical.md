# error-suppressed-in-critical

**Rule id:** `cicd-audit-rules.gitlab-ci.error-suppressed-in-critical` · **Severity:** warning

A deploy/release/security job suppresses command failures (|| true, || exit 0, || :, set +e). The gate exists but silently passes when the command fails. Let the command fail, or handle the specific recoverable error explicitly instead of discarding every non-zero exit.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_control.html](https://docs.gitlab.com/ee/ci/jobs/job_control.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/error-suppressed-in-critical.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/error-suppressed-in-critical.test.yaml)

