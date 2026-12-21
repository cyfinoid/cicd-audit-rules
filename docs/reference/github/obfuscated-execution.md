# obfuscated-execution

**Rule id:** `cicd-audit-rules.supply-chain.obfuscated-execution` · **Severity:** error

A run step decodes base64 content and pipes it into a shell or evals it. Decode-then-execute is a classic obfuscation pattern for hiding malicious commands from review - the executed payload is invisible in the workflow diff. Replace with an explicit script under version control; if content must be transported encoded, decode it to a file, inspect it, and execute that file.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/obfuscated-execution.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/obfuscated-execution.test.yaml)

