# Portal: acceptance

[Original brief](../docs/backbar-reference-applications-v0.3.md#10--portal) · [Testing contract](../shared/design-contract.md#access-matrix-and-testing-contract) · [Access matrix](ACCESS-MATRIX.md)

## From the brief

- Acceptance: direct URLs enforce gateway policy even if tile is hidden; persona switches are server-verified; malicious link destinations are rejected; session mailbox and state cannot leak across visitors.


## Homepage acceptance (section 9)

- Block (the static website template) homepage remains available and useful with Monitor (operational and security evidence), Portal or Mailbox stopped; widgets truthfully show unavailable/stale status.
- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
