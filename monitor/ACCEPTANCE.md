# Monitor: acceptance

The owner's text below is copied from the specification, v0.3, sections 4, 5 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## From the brief

- Acceptance: public endpoints cannot retrieve private diagnostics; collector failure does not affect app availability; freshness and measurement provenance are visible; resource usage and traffic charts match independently sampled test values within documented tolerances. Deploy an update under continuous test traffic and show measured results, not a claim of zero downtime without evidence.

## From the testing contract

The access matrix in [ACCESS-MATRIX.md](ACCESS-MATRIX.md) runs as integration tests with the actual router, middleware and SQLite. Section 5 adds the following to every app:

Test cross-workspace isolation separately: even a demo administrator in workspace B must not access workspace A's private records, administrative overlays or mailbox. Explicitly approved public projections are the only exception. Include applicable ownership mutation tests, CSRF, unsafe redirects, rate limiting, file handling, export restrictions and validation. CI should exercise real gateway authentication as well as isolated handler tests. Never log OTPs or session tokens. Require reproducible seed data and reset tests.

## Static homepage and assurance acceptance (section 9)

- Block (the static website template) homepage remains available and useful with Monitor (operational and security evidence), Portal or Mailbox stopped; widgets truthfully show unavailable/stale status.
- API values and detailed pages agree for the same snapshot/run ID; chart labels, time windows and counts are reproducible.
- A real Machine CIS run, Docker audit and Interlock assurance run each populate the homepage and detailed pages with correct target/release provenance.
- Deliberately failed, interrupted, stale and mismatched-release runs are visibly distinguishable from passing current results; accepted exceptions remain visible.
- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
- Resource overhead of sampling, report ingestion, cached API polling and homepage traffic is measured on the reference VPS. Heavy scans/builds respect Machine's resource and maintenance scheduling; page visits never initiate scans.
