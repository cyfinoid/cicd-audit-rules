# docker-mutable-image

**Rule id:** `cicd-audit-rules.supply-chain.docker-mutable-image` · **Severity:** warning

This job container or service image is referenced by a mutable tag (or no tag, which implies latest): whoever controls the registry can change the code this workflow executes without any repo change. Pin the image by digest (image@sha256:...) or use a trusted registry you control.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions, containers |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/docker-mutable-image.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/docker-mutable-image.test.yaml)

