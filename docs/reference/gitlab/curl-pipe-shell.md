# curl-pipe-shell

**Rule id:** `cicd-audit-rules.gitlab-ci.curl-pipe-shell` · **Severity:** error

A script downloads content and pipes it straight into a shell (curl/wget ... | sh/bash). The executed payload is whatever the remote serves at run time, with the job's credentials in scope. Vendor the script, pin it by checksum, and execute the reviewed copy.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/](https://docs.gitlab.com/ee/ci/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/curl-pipe-shell.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/curl-pipe-shell.test.yaml)

