# untrusted-context-in-run

**Rule id:** `cicd-audit-rules.injection.untrusted-context-in-run` · **Severity:** error

Untrusted event data is interpolated directly into a run script with ${{ }}. An attacker controls these fields (PR title/body, branch names, commit messages and author data, comment bodies, discussion posts, client_payload...) and can break out of the script to run arbitrary commands with the job's secrets and GITHUB_TOKEN - no fork checkout required, so none of GitHub's 2026 checkout protections apply. Pass the value through an env var instead and quote it in the script: env: { PR_TITLE: ${{ github.event.pull_request.title }} } then run: echo "$PR_TITLE".

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://securitylab.github.com/research/github-actions-untrusted-input/](https://securitylab.github.com/research/github-actions-untrusted-input/)
- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/untrusted-context-in-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/untrusted-context-in-run.test.yaml)

