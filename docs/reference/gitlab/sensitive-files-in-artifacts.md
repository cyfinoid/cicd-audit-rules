# sensitive-files-in-artifacts

**Rule id:** `cicd-audit-rules.gitlab-ci.sensitive-files-in-artifacts` · **Severity:** error

A job lists credential files in artifacts:paths: .env files, private keys/certificates, kubeconfigs, Docker or npm credentials, or .ssh state. Artifacts are downloadable by anyone with read access. Restrict paths to build outputs and keep credential files out of the job workspace.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html](https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/sensitive-files-in-artifacts.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/sensitive-files-in-artifacts.test.yaml)

