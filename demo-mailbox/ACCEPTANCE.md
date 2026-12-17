# Demo mailbox: acceptance

[Original brief](../docs/backbar-reference-applications-v0.3.md#demo-mailbox) · [Testing contract](../shared/design-contract.md#access-matrix-and-testing-contract) · [Access matrix](ACCESS-MATRIX.md)

## From section 10

- Real OTP delivery reaches only the assigned mailbox; inline panel handles pending delivery, resend, expiry, copy/fill and explicit verification. Direct API requests, guessed IDs, forged roles and cross-origin requests cannot retrieve other visitors' codes. No production email delivery or secret leakage.

## From section 9

- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
- Demonstrate the actual captured OTP workflow and at least one notification, without delivering real email or granting infrastructure administration.
