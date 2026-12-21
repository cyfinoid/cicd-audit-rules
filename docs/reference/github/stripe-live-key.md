# stripe-live-key

**Rule id:** `cicd-audit-rules.secrets.stripe-live-key` · **Severity:** error

String that looks like a Stripe live secret key (sk_live_/rk_live_...) is committed in this workflow. Rotate it in the Stripe dashboard and move it to secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/stripe-live-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/stripe-live-key.test.yaml)

