# untrusted-context-in-action-input

**Rule id:** `cicd-audit-rules.injection.untrusted-context-in-action-input` · **Severity:** warning

Untrusted event data is passed to an action through its inputs. Environment variables protect run scripts, but they do NOT protect third-party actions: if the action interpolates the input into a shell command, os.system or template (many do), the untrusted value becomes code execution inside a privileged job. Audit what the action does with this input before trusting it, and prefer maintainers who document safe usage.

| Field | Value |
| --- | --- |
| Confidence | LOW |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)
- [https://semgrep.dev/blog/2021/protect-your-github-actions-with-semgrep/](https://semgrep.dev/blog/2021/protect-your-github-actions-with-semgrep/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/untrusted-context-in-action-input.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/untrusted-context-in-action-input.test.yaml)

