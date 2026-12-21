# curl-pipe-shell

**Rule id:** `cicd-audit-rules.jenkins.curl-pipe-shell` · **Severity:** error

A step downloads content and pipes it straight into a shell (curl/wget ... | sh/bash). The executed payload is whatever the remote serves at run time. Vendor the script, pin it by checksum, and execute the reviewed copy.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | jenkins, ci-cd |
| Category | security |

## References

- [https://www.jenkins.io/doc/book/pipeline/syntax/](https://www.jenkins.io/doc/book/pipeline/syntax/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/jenkins/curl-pipe-shell.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/jenkins/curl-pipe-shell.test.yaml)

