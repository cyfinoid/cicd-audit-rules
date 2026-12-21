# untrusted-inputs-in-run

**Rule id:** `cicd-audit-rules.injection.untrusted-inputs-in-run` · **Severity:** warning

A workflow interpolates its workflow_dispatch / workflow_call inputs directly into a run script. Dispatchers have write access today, but reusable workflows (workflow_call) inherit the calling workflow's trust: if an unprivileged-triggered workflow calls this one passing event data as inputs, the input value becomes part of the command. Route inputs through step env vars and read them as quoted shell variables instead.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/untrusted-inputs-in-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/untrusted-inputs-in-run.test.yaml)

