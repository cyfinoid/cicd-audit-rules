# obfuscated-execution

**Rule id:** `cicd-audit-rules.jenkins.obfuscated-execution` · **Severity:** error

A step decodes base64 content and pipes it into a shell or evaluates it (echo ... | base64 -d | sh, eval $(... base64 -d)). Decode-then-execute hides the payload from review. Vendor and review scripts; decode to a file and inspect before running.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | jenkins, ci-cd |
| Category | security |

## References

- [https://www.jenkins.io/doc/book/pipeline/syntax/](https://www.jenkins.io/doc/book/pipeline/syntax/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/jenkins/obfuscated-execution.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/jenkins/obfuscated-execution.test.yaml)

