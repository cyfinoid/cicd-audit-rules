# unpinned-package-installs

**Rule id:** `cicd-audit-rules.supply-chain.unpinned-package-installs` · **Severity:** warning

A run step installs packages by name (npm install / yarn add / pip install <pkg>) in a workflow that untrusted-capable events can reach. Unpinned installs resolve to whatever the registry serves at run time: in a privileged context this turns dependency confusion or a compromised package into code execution with repository secrets in scope. Use lockfile-driven installs (npm ci, pip install -r with pinned versions) or exact version/hash pins.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions, npm, pypi |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/unpinned-package-installs.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/unpinned-package-installs.test.yaml)

