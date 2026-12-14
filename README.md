# Backbar reference applications

The product names changed on 2026-12-06: General is now Gas, Regional is now Block, and Observatory is now Monitor. The owner's original v0.3 specification in `docs/` keeps the old names.

The specification is the owner's **Design specification · Draft 0.3 · 6 December 2026**

This repository holds the specifications for the Backbar reference collection: a set of small, independently deployed applications for a fictional South Bay Sailing Club. It holds specifications only. Each implementation lives in its own repository, and is built from its brief here.

The owner's text below is copied from the specification, v0.3, sections 1, 6 and 8, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is [docs/backbar-reference-applications-v0.3.md](../docs/backbar-reference-applications-v0.3.md). Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Purpose

Demonstrate that a small organisation can operate a collection of useful, independently developed applications on inexpensive shared infrastructure. The reference environment should show conventional portable OCI software, shared identity, explicit authorisation, diverse visual design, automated maintenance, recovery and frequent safe deployment. It is a reference implementation and agent benchmark, not a production service for confidential or mission-critical information.

Use a fictional South Bay Sailing Club, with synthetic members, boats, equipment, courses and committee records. The club setting gives the applications a coherent reason to exist without restricting their applicability to other organisations. Each dynamic application is independently buildable and deployable using Gas (the dynamic application template) and Circuit; Handbook uses Block (the static website template). Label supplies the common organisational brand, not a compulsory page layout.

## The owner's direction (2026-12-06)

The demonstration is the centrepiece of Backbar's website. It is "Backbar running Backbar": anyone can reproduce it from a public deployment manifest using the ordinary install, with no infrastructure that exists only for the demonstration.

Each app's card on the homepage carries four links:

- **Explore** opens the running app.
- **Brief** opens the app's folder in this repository.
- **Source** opens the app's own repository.
- **Verification** opens the access matrix, the test results and the deployment evidence for the release that is running.

The reference apps are also the platform's acceptance test. A fresh agent builds each app from its brief, the templates, the brand pack and the CLI only. The time, the human interventions and the tests that fail first are recorded for each app. Every unnecessary difficulty is fixed in the platform, and then a fresh agent builds the app again. No app is polished by hand to hide the evidence. The apps are MIT-licensed, and usable as a small open-source catalogue in their own right.

The briefs and the source stay private until launch. The agent sessions that build each app are recorded, mistakes included, and published with them. [docs/plan.md](docs/plan.md) sets out the milestones in the owner's order, and how the publishing works.

provisional: Coordinator update, 11 December 2026: builders should read [current implementation guidance](shared/current-implementation.md) alongside their brief. It reconciles released API names and the later design plan without changing the original requirements.

## Where each part of the specification lives

| Section of v0.3 | File |
|---|---|
| 1. Purpose | This page, and [shared/organisation.md](shared/organisation.md) |
| 2. The demonstration experience | [portal/](portal/SPEC.md), [demo-mailbox/](demo-mailbox/SPEC.md) and [shared/demo-isolation.md](shared/demo-isolation.md) |
| 3. Shared design contract | [shared/design-contract.md](shared/design-contract.md) |
| 4. Application briefs | Each app's SPEC.md, DESIGN.md and ACCEPTANCE.md |
| 5. Access matrix and testing contract | [shared/design-contract.md](shared/design-contract.md), and each app's ACCESS-MATRIX.md |
| 6. Platform coverage and release plan | This page, and [docs/plan.md](docs/plan.md) |
| 7. Performance and operational evidence | [shared/benchmark.md](shared/benchmark.md) |
| 8. Repository and agent workflow | This page |
| 9. Static homepage, live APIs and published assurance | [portal/](portal/SPEC.md), [monitor/](monitor/SPEC.md), [demo-mailbox/](demo-mailbox/SPEC.md) and [handbook/](handbook/SPEC.md) |
| 10. Persistent identities and rolling population | [shared/demo-identities.md](shared/demo-identities.md) and [shared/demo-isolation.md](shared/demo-isolation.md) |

## Design notes beside the specification

These notes are not the owner's specification. Each says what it proposes and which decisions it leaves to the owner.

| Note | What it covers |
|---|---|
| [docs/threat-model.md](docs/threat-model.md) | What must hold at each trust boundary of the public demonstration, and the test that proves it |
| [docs/kit-tenant-scope.md](docs/kit-tenant-scope.md) | The kit's tenancy primitive, which confines every record to one workspace |
| [docs/gateway-demo-sign-in.md](docs/gateway-demo-sign-in.md) | A proposal for the gateway's demonstration sign-in |
| [docs/monitor-evidence.md](docs/monitor-evidence.md) | What the host collector publishes to Monitor (operational and security evidence), and where each piece comes from today |
| [docs/living-demo-spec-v0.4.md](docs/living-demo-spec-v0.4.md) | The living demonstration: the owner's document of 2026-12-07 ([verbatim](docs/living-demonstration-owner.md)) merged with v0.3 |
| [docs/living-demo-checklist.md](docs/living-demo-checklist.md) | The owner's 45 acceptance criteria, with each one's state and launch class |
| [docs/living-demo-roadmap.md](docs/living-demo-roadmap.md) | The capability roadmap, the build order, the external app and the owner's decisions |
| [docs/plan.md](docs/plan.md) | The build plan, in the owner's milestone order, with publishing, capacity, evidence and the open decisions |

## Platform coverage and release plan

| Capability | Example |
|---|---|
| Shared authentication and role discovery | Portal, all apps, mailbox |
| Private record access and mutation tests | Requests, Directory, Learning |
| Transactional contention | Bookings, Learning |
| Role separation and audit history | Approvals, Roster |
| Public routes and analytics | Survey, Monitor |
| File handling, exports and PDFs | Approvals, Survey, Learning |
| Notifications and scheduled work | Mailbox, Register, Bookings |
| Static publishing and editor integration | Handbook |
| Live resource measurement | Monitor |
| Actual host, Docker and authentication assurance | Monitor |
| Backup/restore and blue/green updates | Compatible dynamic apps |

Start with Portal + mailbox/session mechanism, Bookings, Requests, Register, Handbook and Monitor. Follow with remaining applications. Treat general email delivery, scheduled jobs, attachment primitives, signed identity enforcement and blue/green support as evolving capabilities; verify their availability before relying on them. The public demonstration must not claim these features are complete before tests pass.

Optionally add a conventional third-party Compose deployment (e.g. Planka + PostgreSQL with synthetic data and scoped authentication) to show interoperability. A separate isolated test deployment of monitoring software may be useful for validating Monitor. Avoid exposing a real password vault or privileged management UI as a public demo.

## Repository and agent workflow

Maintain specification source separately from reference implementations, initially in a proposed `backbar-dev/examples` repository (name subject to confirmation):

Each implementation gets its own independently deployable image/release (or static publication artefact), application manifest, seed fixtures, access matrix, integration tests and design-specific screenshots. Record tested Backbar component versions. Use Induction CLI when available, delegating to existing approved deployment operations. A fresh agent should be able to take a brief, implement an application, run checks, request approval for new capabilities and verify the deployed release without root access.

### Definition of done

A visitor can open the dashboard, use the isolated mailbox to complete sign-in, explore both member and application-admin perspectives, use multiple visually distinct apps, inspect real coarse server telemetry and understand how the software was built and deployed. Every protected operation is tested, the environment can be reproducibly reset and restored, and public claims are supported by measurements. The reference collection demonstrates independence and interoperability rather than dependence on a proprietary runtime.

## Rules for this repository

- Everything here is fictional. No real people, email addresses, organisations or places appear, and every address uses a reserved domain such as `demo.example.invalid`.
- No credentials appear anywhere in this repository.
- The repository is private. Commits carry `[skip ci]`, and checks run locally.
