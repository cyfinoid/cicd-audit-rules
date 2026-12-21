# obfuscated-execution

**Rule id:** `cicd-audit-rules.gitlab-ci.obfuscated-execution` · **Severity:** error

A script decodes encoded content (base64 -d, xxd -r) and pipes it into a shell, or evaluates decoded output. Decode-then-execute hides the payload from review. Vendor and review scripts; decode to a file and inspect it before running.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/](https://docs.gitlab.com/ee/ci/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/obfuscated-execution.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/obfuscated-execution.test.yaml)

