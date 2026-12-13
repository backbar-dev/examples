# Demo mailbox: acceptance

The owner's text below is copied from the specification, v0.3, sections 9 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## From section 10

- Real OTP delivery reaches only the assigned mailbox; inline panel handles pending delivery, resend, expiry, copy/fill and explicit verification. Direct API requests, guessed IDs, forged roles and cross-origin requests cannot retrieve other visitors' codes. No production email delivery or secret leakage.

## From section 9

- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
- Demonstrate the actual captured OTP workflow and at least one notification, without delivering real email or granting infrastructure administration.

## From the testing contract

Test cross-workspace isolation separately: even a demo administrator in workspace B must not access workspace A's private records, administrative overlays or mailbox. Explicitly approved public projections are the only exception. Include applicable ownership mutation tests, CSRF, unsafe redirects, rate limiting, file handling, export restrictions and validation. CI should exercise real gateway authentication as well as isolated handler tests. Never log OTPs or session tokens. Require reproducible seed data and reset tests.
