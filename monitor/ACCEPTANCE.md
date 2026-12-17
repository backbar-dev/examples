# Monitor: acceptance

[Original brief](../docs/backbar-reference-applications-v0.3.md#11--observatory) · [Testing contract](../shared/design-contract.md#access-matrix-and-testing-contract) · [Access matrix](ACCESS-MATRIX.md)

## From the brief

- Acceptance: public endpoints cannot retrieve private diagnostics; collector failure does not affect app availability; freshness and measurement provenance are visible; resource usage and traffic charts match independently sampled test values within documented tolerances. Deploy an update under continuous test traffic and show measured results, not a claim of zero downtime without evidence.


## Static homepage and assurance acceptance (section 9)

- Block (the static website template) homepage remains available and useful with Monitor (operational and security evidence), Portal or Mailbox stopped; widgets truthfully show unavailable/stale status.
- API values and detailed pages agree for the same snapshot/run ID; chart labels, time windows and counts are reproducible.
- A real Machine CIS run, Docker audit and Interlock assurance run each populate the homepage and detailed pages with correct target/release provenance.
- Deliberately failed, interrupted, stale and mismatched-release runs are visibly distinguishable from passing current results; accepted exceptions remain visible.
- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
- Resource overhead of sampling, report ingestion, cached API polling and homepage traffic is measured on the reference VPS. Heavy scans/builds respect Machine's resource and maintenance scheduling; page visits never initiate scans.
