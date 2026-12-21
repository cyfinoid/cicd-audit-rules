# unpinned-package-installs

**Rule id:** `cicd-audit-rules.gitlab-ci.unpinned-package-installs` · **Severity:** warning

A script installs packages by name without an exact version (npm install <pkg>, pip install <pkg>). Unpinned installs resolve to whatever the registry serves at run time - a compromised or typosquatted package executes with this job's credentials. Use lockfiles (npm ci, pip install -r) or exact version/hash pins.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, npm, pypi |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/](https://docs.gitlab.com/ee/ci/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/unpinned-package-installs.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/unpinned-package-installs.test.yaml)

