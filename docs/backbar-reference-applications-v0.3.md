# Backbar — Reference application collection

**Design specification · Draft 0.3 · 6 December 2026**

## 1. Purpose

Demonstrate that a small organisation can operate a collection of useful, independently developed applications on inexpensive shared infrastructure. The reference environment should show conventional portable OCI software, shared identity, explicit authorisation, diverse visual design, automated maintenance, recovery and frequent safe deployment. It is a reference implementation and agent benchmark, not a production service for confidential or mission-critical information.

Use a fictional South Bay Sailing Club, with synthetic members, boats, equipment, courses and committee records. The club setting gives the applications a coherent reason to exist without restricting their applicability to other organisations. Each dynamic application is independently buildable and deployable using General and Circuit; Handbook uses Regional. Label supplies the common organisational brand, not a compulsory page layout.

## 2. The demonstration experience

The public demonstration dashboard is the front door. Regional serves the static homepage and project pages; General applications provide versioned APIs and their own detailed interactive pages. A visitor can browse the collection, inspect the server's measured resource use and launch or resume a persistent pseudonymous demonstration workspace. No real email address or GitHub account should be required.

### Dashboard / Portal

The Regional homepage is the public showcase, not a duplicate dynamic portal. Its locally hosted JavaScript progressively enhances static HTML with Observatory summaries, application links and an optional session-scoped mailbox widget. The General Portal serves its own personalised catalogue and administrative pages. See section 9 for API and evidence requirements.

- A polished, neutral landing page with club branding, a short explanation and links to all reference applications. Each tile has its own icon, accent, description and available user/admin experiences.
- Show the current persistent pseudonym and persona, a mailbox shortcut with unread count, retention status and a reset action. Keep these controls visually consistent across the collection.
- Provide two distinct ordinary member identities and one application administrator identity per visitor workspace, plus anonymous browsing. Optional editor and approver roles remain narrowly scoped. All identities are assigned by the server; visitors never supply an email address.
- Launch links should use the normal Interlock authentication flow. A clearly labelled persona switch creates a new appropriately scoped session; it must not simply change a client-side role flag.
- Signed-in members see permitted application links and announcements. Application administrators can manage demo catalogue entries and announcements, but cannot change actual routes, identity policy or host configuration. Prefer deriving the authoritative catalogue from Vapour/Interlock; editable demo metadata is not an access policy.
- Provide a public architecture/benchmark link, source and specification links, and a concise explanation of how to reproduce the deployment.

### Demo mailbox

A small email inbox is a first-class part of the showcase. It allows visitors to see sign-in codes, booking confirmations, request updates and other synthetic notifications without sending real email.

Suggested visual direction: off-white paper, dark ink, compact inbox and a split-pane message reader. Display sender, recipient, subject, received time and plain-text message; show codes clearly with a copy action. On mobile use separate inbox and message screens.

**Sign-in walkthrough:** visitor selects a persona → server creates or resumes their persistent workspace and supplies its assigned address → Interlock displays the prefilled, non-editable demo address and sends a genuine OTP → the OTP entry screen automatically opens an inline mailbox panel (or accessible popover on mobile) → visitor copies or chooses “Use this code” → visitor explicitly verifies through Interlock → return to requested app. No real email input, separate tab or account registration is required. Display delivery pending, resend cooldown, expiry and errors; retain a manual entry and full inbox link. “Use this code” fills the input, not a bypass of verification. The mailbox is not a substitute for authentication: its pre-login access is independently bound to the visitor's workspace and selected persona. Keep demo-specific UI/configuration isolated from the normal Interlock production flow.

Use a demo-only SMTP capture service or a compatible test transport (e.g. Mailpit behind a custom scoped inbox interface, subject to verification). Do not expose a shared raw SMTP viewer or API. Never deliver to external addresses; use reserved synthetic addresses such as member-a@demo.example.invalid, with globally unique, never-reassigned addresses for each workspace persona. Rate-limit delivery, expire codes normally, suppress secrets from logs, sanitise HTML or render plain text, bound message size/count and remove messages on reset/expiry/eviction. The production email configuration must not be available to this environment.

Member view: only messages addressed to the current authorised demo persona. Application admin view: own mailbox plus a synthetic delivery summary (counts and statuses), never other visitors' OTPs or raw message contents. A persona switch may deliberately grant access to another synthetic persona *within the same isolated session*; this is a demo feature, not production behaviour.

### Isolation and public access

- Dedicated demonstration host, DNS, credentials, registry permissions, GitHub repositories and backup destinations, separate from real deployments.
- Permanent synthetic club members and fixtures coexist with the rolling visitor population. Shared read models may show deliberately public, sanitised activity, pseudonyms and availability; private records remain scoped. Administrative changes are confined to the visitor workspace, including editing, approval and cancellation. No visitor can modify the global baseline or another workspace's data.
- Prefer one independently deployed container per application, with explicit workspace partitioning of mutable records and files, and per-workspace administrative overlays. Benchmark against disposable per-workspace instances if needed; do not assume either approach meets the capacity target. Shared booking availability may incorporate bounded visitor reservations, but a global conflict check must be transactional and must not reveal private details. See section 10 for the precise model.
- Application administrators are not infrastructure administrators. No Docker socket, shell, real secrets, unrestricted outbound email, real GitHub credentials, actual identity administration or privileged deployment actions are accessible to visitors.
- For Handbook editing, use an isolated synthetic repository or explicitly labelled simulated editor until safe per-workspace GitHub write scoping is implemented; never permit edits to the public project homepage.
- Apply bounded authentication lifetime, rate limits, storage and concurrency quotas, and automated cleanup. Reset revokes credentials and deletes only that workspace's data. Provide read-only fallback at capacity. Retain the most recent 30 visitor workspaces according to section 10, not 30 individual persona accounts.

## 3. Shared design contract

Use the same club logo, account navigation, accessible focus/error patterns and local font assets. Permit application-specific typography, accents, density, navigation, layout and interactions. Colour is never the only status indicator. Target WCAG 2.2 AA, responsive mobile and desktop views, keyboard navigation and meaningful labels; verify rather than claim conformance. Use semantic HTML, progressive enhancement, htmx/Alpine where useful, no external frontend services. Include useful empty, error, loading and confirmation states. Avoid generic dashboard cards where a calendar, document, conversation or catalogue is more appropriate.

Each brief below specifies member and administrator experiences. An administrator means an app-scoped role, unless otherwise stated. All permissions must be enforced server-side, including direct HTTP requests, exports and background tasks; hiding controls is not authorisation.

## 4. Application briefs

### 01 — Bookings
**Visual direction:** botanical green (#234D43, #729C8B, #E5EEE8), spacious weekly calendar, availability strips and clear reservation blocks. Mobile agenda.

**Purpose:** reserve boats, rooms or shared resources without conflicts.

- Member: browse resources and daily/weekly availability; create/cancel own reservations; upcoming bookings; calendar download. Other members' bookings appear as occupied slots without private details.
- Admin: manage resources, opening hours, booking rules and closures; create/cancel any reservation; utilisation report.
- Entities: resources, reservations, availability rules, closures.
- Acceptance: simultaneous overlapping reservations cannot both commit; member B cannot access or cancel A's booking; time-zone and DST boundaries are tested. Enforce conflict checks inside the write transaction.

### 02 — Register
**Visual direction:** charcoal and orange (#292E34, #D97736, #F7F7F5), industrial catalogue, compact tables, photos, monospaced asset identifiers and printable QR labels.

**Purpose:** track equipment, condition and loans.

- Member: search catalogue; inspect availability and details; report damage; view own loans.
- Admin: register/retire assets; manage categories and locations; inspections, loans, overdue returns and maintenance history; print labels.
- Entities: assets, categories, locations, loans, inspections, faults.
- Acceptance: member cannot modify inspection records, asset ownership or another member's loan; QR links enforce normal permissions; retired assets cannot be loaned.

### 03 — Roster
**Visual direction:** cobalt (#254F9B, #7299D5, #E9EFFA), aligned weekly grid and duty categories; chronological mobile agenda.

**Purpose:** coordinate volunteers and duty allocations.

- Member: submit availability; view published roster and personal commitments; request swaps; calendar subscription.
- Admin: create duty periods; allocate participants; review gaps; approve swaps; publish revisions.
- Entities: duties, availability, assignments, swap requests, publications.
- Acceptance: draft rosters and others' private availability never leak; swaps cannot create conflicting assignments; private calendar feed tokens are revocable and not logged.

### 04 — Requests
**Visual direction:** lavender (#624497, #A998CC, #F0ECF7), conversation-led inbox, threaded timeline and clear status labels.

**Purpose:** handle maintenance, administrative and general enquiries.

- Member: submit and track own requests; add comments; confirm resolution.
- Admin: organisational inbox; assign, prioritise and categorise; internal notes; unresolved requests report.
- Entities: requests, comments, assignments, status changes.
- Acceptance: another member's requests and admin-only notes cannot be read via HTML, fragments, APIs or exports; enforce valid status transitions. Exercise Circuit ownership mutation testing.

### 05 — Directory
**Visual direction:** terracotta (#984F3B, #D8A18B, #F3E8DB), warm paper, editorial serif headings and opt-in portrait cards.

**Purpose:** discover members, skills and interest groups.

- Member: browse opted-in profiles; search interests; edit own profile and contact visibility.
- Admin: moderate profile content; manage membership categories; review incomplete profiles; authorised export.
- Entities: profiles, interests, groups, visibility preferences.
- Acceptance: hidden contact details cannot appear in page source, API, search or unauthorised export; member cannot edit another profile. Use synthetic portraits or locally generated initials.

### 06 — Learning
**Visual direction:** navy and ochre (#20354D, #D5A72F, #FBFAF6), academic editorial layout, course cards and carefully typeset certificates.

**Purpose:** coordinate training and maintain participation records.

- Member: browse sessions, register, view personal learning history and resources, download certificates.
- Admin: create sessions and capacity; confirm attendance; issue certificates; generate participation reports.
- Entities: sessions, registrations, attendance, certificates.
- Acceptance: member cannot award their own credit or retrieve another person's record/certificate; concurrent registration respects capacity. Certificates are illustrative, not real qualifications.

### 07 — Survey
**Visual direction:** teal (#007F86, #75BFC0, #E5F4F3), quiet single-column respondent forms and analytical admin charts.

**Purpose:** collect feedback and present aggregate results.

- Respondent: complete accessible anonymous or authenticated questionnaire, receive confirmation, view published aggregate results if enabled.
- Admin: configure questions, submission rules and opening/closing; analyse distributions; authorised CSV export.
- Entities: surveys, questions, options, responses, answers.
- Acceptance: anonymous responses do not retain respondent identity in application records; document gateway/logging limitations and avoid claiming absolute anonymity. Enforce closed survey and submission limits; prevent CSV formula injection.

### 08 — Approvals
**Visual direction:** burgundy (#743648, #BA8792, #F2E8EB), document-led review, supporting evidence and decision timeline.

**Purpose:** manage small expenditure proposals and committee decisions.

- Member: draft and submit proposals; attach synthetic documents; answer clarification; view decisions.
- Admin/approver: review assigned proposals; approve, reject or request changes; inspect history. Separate reviewer role from general admin where appropriate.
- Entities: proposals, attachments, reviewers, decisions, revisions.
- Acceptance: no self-approval, including administrators; historical decisions cannot be silently overwritten; attachments require authorisation and size/type controls. No real payments.

### 09 — Handbook
**Visual direction:** maritime blue (#183B49, #709AA3, #F0EBDF), editorial photography, serif headings and a complementary documentation layout.

**Purpose:** public club website and protected member handbook.

- Visitor/member: browse news, public information, permitted handbook pages and downloads; search only accessible content.
- Editor: edit through Decap CMS, create pages, manage navigation and inspect build/publication status; use isolated demo repository or labelled simulation.
- Components: Regional template, hugo-orchestrate (Regional Builder), cms-auth (Regional Editor), Label and Interlock.
- Acceptance: restricted content absent from public indexes, RSS, sitemaps, generated files and alternate routes. Failed builds retain previous publication; verify atomic switch and old asset availability. Demonstrate the actual builder workflow where safely scoped.

### 10 — Portal
**Visual direction:** neutral slate (#202A30, #60717A, #E7EBED), architectural typography and a restrained launcher grid. Individual app accents appear on tiles.

**Purpose:** demonstration entry point and organisational application directory. See section 2 for the complete experience.

- Visitor: explore catalogue, public status and documentation; start demo session and open mailbox.
- Member: launch permitted apps, see announcements, personalise favourites and use mailbox.
- Admin: manage synthetic catalogue metadata, announcements and check link availability; no infrastructure access.
- Entities: catalogue metadata, announcements, preferences; session launcher handled by demo-specific component.
- Acceptance: direct URLs enforce gateway policy even if tile is hidden; persona switches are server-verified; malicious link destinations are rejected; session mailbox and state cannot leak across visitors.

### 11 — Observatory
**Visual direction:** dark navy/graphite (#14212B, #2A3B49), restrained cyan and amber signals, legible charts, tabular numerals, light-mode alternative. Inspired by an instrument panel, not a wall of gauges.

**Purpose:** demonstrate the economics and operational behaviour of the actual shared server using real measured telemetry.

- Public/member view: server memory capacity and available memory; CPU utilisation and load; aggregate traffic/request rate; aggregate response latency and error rate; number of running applications/containers; public deployment availability and last measurement time. Show hosting cost with currency, date, scope and whether measured or estimated. Provide 1h/24h/7d views, sparklines and explanations.
- Demo admin view: per-app resource and request summaries, synthetic deployment history, simulated alerts and capacity planning. Explicitly label simulated records. Real detailed diagnostics are operator-only, outside the public demo.
- Actual operator view: authenticated, separate role/environment; per-container CPU/memory, disk/inodes, network counters, restart counts, OOM events, backup age, audit status and release identifiers where appropriate. No destructive actions in the reference app.
- Entities: bounded metric samples, aggregates, public service summaries, synthetic incidents and deployment events.
- Collection: use a small trusted host-side collector that exports allowlisted aggregates to a read-only file or tightly scoped endpoint. Never mount Docker socket, host /proc, raw Caddy logs or secrets into the public app. Measure collector overhead; avoid a mandatory heavyweight metrics stack. Separate host memory available from container memory usage; document cgroup/cache accounting, sampling interval, aggregation, units and latency methodology. Avoid misleading CPU percentages across core counts. Keep samples bounded (e.g. 15–60 s collection with downsampling and retention limits, subject to measurement).
- Public exposure: coarse delayed aggregate data only, no IP addresses, URLs containing identifiers, hostnames, internal ports, usernames, secrets, raw logs, vulnerability details or granular traffic that could identify visitors. Suppress low-volume sensitive breakdowns. No public load generator or deployment control. Clearly show stale/unavailable data instead of substituting invented numbers.
- Acceptance: public endpoints cannot retrieve private diagnostics; collector failure does not affect app availability; freshness and measurement provenance are visible; resource usage and traffic charts match independently sampled test values within documented tolerances. Deploy an update under continuous test traffic and show measured results, not a claim of zero downtime without evidence.

## 5. Access matrix and testing contract

Each application maintains an explicit access matrix in its specification and executable integration tests using actual router, middleware and SQLite. Include anonymous visitor, member A, member B, app admin, unrelated authenticated user and any special role. Test negative and direct endpoint cases, not just visible controls. Example for Bookings:

| Action | Anonymous | Member A | Member B | Booking admin |
|---|---|---|---|---|
| View availability | Deny | Allow | Allow | Allow |
| Create own reservation | Deny | Allow | Allow | Allow |
| Read A's private details | Deny | Allow | Deny | Allow |
| Cancel A's reservation | Deny | Allow | Deny | Allow |
| Configure resources | Deny | Deny | Deny | Allow |
| View utilisation report | Deny | Deny | Deny | Allow |

Test cross-workspace isolation separately: even a demo administrator in workspace B must not access workspace A's private records, administrative overlays or mailbox. Explicitly approved public projections are the only exception. Include applicable ownership mutation tests, CSRF, unsafe redirects, rate limiting, file handling, export restrictions and validation. CI should exercise real gateway authentication as well as isolated handler tests. Never log OTPs or session tokens. Require reproducible seed data and reset tests.

## 6. Platform coverage and release plan

| Capability | Example |
|---|---|
| Shared authentication and role discovery | Portal, all apps, mailbox |
| Private record access and mutation tests | Requests, Directory, Learning |
| Transactional contention | Bookings, Learning |
| Role separation and audit history | Approvals, Roster |
| Public routes and analytics | Survey, Observatory |
| File handling, exports and PDFs | Approvals, Survey, Learning |
| Notifications and scheduled work | Mailbox, Register, Bookings |
| Static publishing and editor integration | Handbook |
| Live resource measurement | Observatory |
| Actual host, Docker and authentication assurance | Observatory |
| Backup/restore and blue/green updates | Compatible dynamic apps |

Start with Portal + mailbox/session mechanism, Bookings, Requests, Register, Handbook and Observatory. Follow with remaining applications. Treat general email delivery, scheduled jobs, attachment primitives, signed identity enforcement and blue/green support as evolving capabilities; verify their availability before relying on them. The public demonstration must not claim these features are complete before tests pass.

Optionally add a conventional third-party Compose deployment (e.g. Planka + PostgreSQL with synthetic data and scoped authentication) to show interoperability. A separate isolated test deployment of monitoring software may be useful for validating Observatory. Avoid exposing a real password vault or privileged management UI as a public demo.

## 7. Performance and operational evidence

Initial benchmark hypothesis: ten or eleven lightweight examples plus shared services and a representative third-party stack on a 2 GB VPS, approximately US$12/month compute as an illustrative target, not a quote or measured result. Also test 1 GB and 512 MB configurations with appropriately smaller workloads. Do not equate visitor sessions with running applications; report isolation overhead separately.

Publish provider, region, CPU, memory, image versions, workload mix, request rate, concurrent users, sample duration, warmup, p50/p95/p99 latency, unexpected HTTP errors, memory pressure, disk use, deployment interruption, backup/restore results and actual billed cost (including external services where relevant). Measure idle, normal and peak workloads; exercise backup and build operations. For blue/green, test successful and failed releases under authenticated traffic, verify acknowledged writes survive and old assets remain accessible. Report limitations and reproducible scripts. No benchmark results are asserted by this design document.

## 8. Repository and agent workflow

Maintain specification source separately from reference implementations, initially in a proposed `backbar-dev/examples` repository (name subject to confirmation):

```text
examples/
  README.md
  shared/
    organisation.md
    design-contract.md
    demo-identities.md
    demo-isolation.md
    benchmark.md
  bookings/          SPEC.md DESIGN.md ACCESS-MATRIX.md ACCEPTANCE.md
  register/          ...
  roster/            ...
  requests/          ...
  directory/         ...
  learning/          ...
  survey/            ...
  approvals/         ...
  handbook/          ...
  portal/            ...
  observatory/       ...
  demo-mailbox/      ...
```

Each implementation gets its own independently deployable image/release (or static publication artefact), application manifest, seed fixtures, access matrix, integration tests and design-specific screenshots. Record tested Backbar component versions. Use Induction CLI when available, delegating to existing approved deployment operations. A fresh agent should be able to take a brief, implement an application, run checks, request approval for new capabilities and verify the deployed release without root access.

### Definition of done

A visitor can open the dashboard, use the isolated mailbox to complete sign-in, explore both member and application-admin perspectives, use multiple visually distinct apps, inspect real coarse server telemetry and understand how the software was built and deployed. Every protected operation is tested, the environment can be reproducibly reset and restored, and public claims are supported by measurements. The reference collection demonstrates independence and interoperability rather than dependence on a proprietary runtime.


## 9. Static homepage, live APIs and published assurance

### Architecture

Regional is the public-facing homepage and documentation site. Its generated HTML, CSS and local JavaScript are served directly by Caddy. It must remain useful when every dynamic application is unavailable. Observatory is an independently deployed General/Circuit application that provides both a versioned JSON API and server-rendered pages for deeper inspection. Portal and Mailbox similarly expose narrowly scoped APIs and their own full interfaces. No new permanent dashboard backend or heavyweight monitoring stack is required solely to compose the homepage.

```text
Browser → Caddy → Regional static homepage and documentation
            ├── /api/observatory/v1/* → General Observatory (public projection)
            ├── /observatory/*       → General Observatory (detail pages)
            ├── /api/demo/v1/*        → General Portal/Mailbox (session scoped)
            └── application links    → Interlock → individual applications

Machine audit jobs + Interlock assurance CI + host collector
            → validated, bounded, sanitised evidence snapshots
            → Observatory (read-only ingestion)
            → public API and detailed evidence pages
```

Routes are illustrative; use the existing Caddy route-generation and identity contracts. Prefer explicitly allowlisted same-origin API routes for homepage widgets, rather than broad cross-origin credential sharing. Private operator pages can use a separate protected origin. Public routes must not be capable of reaching private API handlers through arbitrary proxy paths.

### Homepage composition

- Static project introduction, architecture, installation instructions, source links, app catalogue fallback and benchmark methodology.
- Live resource strip: memory available/total, CPU, request rate, latency, container count and measurement timestamp. Each links to the detailed Observatory chart or service page.
- Security assurance strip: host CIS, Docker hardening and Interlock authentication assurance, each with last actual run date, outcome counts, scope and freshness. Link directly to the detailed report for that run.
- Application cards: distinct visual identities, member/admin launch links and optionally current health from the catalogue API.
- Demo-session launcher and compact mailbox widget: unread count, recent messages, copy-code action and link to full inbox. Actual captured messages, never fabricated OTPs. On the OTP entry page the inline panel opens automatically; it remains accessible on mobile and via keyboard. If the session is unavailable, display a start-session action rather than any shared mailbox.
- Progressive enhancement: static content renders without JavaScript; metric widgets independently handle loading, stale, unavailable and error states. Never display a static green status when the source is unavailable. Use accessible status text and no externally hosted frontend assets.

### Observatory API and detail pages

| Public API (proposed) | Corresponding detailed page | Content |
|---|---|---|
| `/api/observatory/v1/summary` | `/observatory/` | Current bounded host and request aggregates |
| `/api/observatory/v1/history` | `/observatory/resources/` | Downsampled CPU, memory, disk and traffic series |
| `/api/observatory/v1/services` | `/observatory/services/` | Allowlisted application health and resource summaries |
| `/api/observatory/v1/assurance` | `/observatory/assurance/` | Latest real runs of each assurance suite |
| `/api/observatory/v1/assurance/{suite}/{run_id}` | `/observatory/assurance/{suite}/{run_id}/` | Sanitised immutable report for a particular run |
| `/api/observatory/v1/deployments` | `/observatory/deployments/` | Measured deployment outcomes and interruptions |

Return versioned JSON with explicit units, timestamps, freshness, data source and coverage. Public telemetry is sampled once and served from cached snapshots; browser polling every 15–30 seconds is a proposed starting point. Assurance changes only on completion of a run; use longer cache lifetimes and conditional requests. Bound query intervals, result lengths and concurrency. The API and HTML views must use the same underlying public evidence model. Do not expose a general-purpose metrics query language or a command execution API.

### Actual security assurance results

Publish evidence from the real deployed demonstration host, not merely screenshots or successful CI on an unrelated runner. Keep distinct evidence streams, with their target and release identity explicit:

| Suite | Evidence source | Public detail |
|---|---|---|
| Ubuntu CIS host | Machine's actual live-host OpenSCAP/CIS scan and applicable live-state probes | Benchmark/profile version, per-rule outcome, aggregate counts, tailoring and documented exceptions |
| Docker hardening | Machine's actual Docker benchmark and deployed Compose policy audits | Runtime/host controls and container policy outcomes, applicability and exceptions |
| Authentication hardening | Interlock's actual CI security tests for the deployed release, plus safe live end-to-end checks through Caddy | Tested release, suite version, positive and negative access/session checks, outcomes and gaps |
| Application assurance (optional extension) | Actual per-app access matrix and mutation tests for the deployed image | Tested commit/digest, case counts, surviving mutants and coverage limitations |

Authentication is not a CIS percentage. Distinguish upstream standards-based review (if performed), automated test results, and live configuration checks. A passing CI suite does not prove the running configuration is secure; bind results to the deployed image digest/configuration revision, and explicitly mark mismatches. Live tests should use dedicated synthetic accounts and non-destructive probes, not public attack tooling. Relevant examples include header spoofing rejection, role enforcement, session expiry/revocation, OTP replay rejection, administrator MFA and rate limits where safely testable. Do not claim an unimplemented test has run.

For every report record: stable run ID, suite/tool and version, benchmark/profile and tailoring version if applicable, target class (live demo host, fresh test VM, CI build or deployed synthetic smoke test), deployed component digest/commit, configuration revision, started/completed timestamps, execution outcome, rule/test identifiers and counts, and link to sanitised source evidence. Record provenance and integrity hash; keep original restricted evidence separately. Include pass, fail, error, not checked, not applicable and accepted exception as distinct categories, retaining the underlying result for exceptions. Publish numerator and denominator for any score and explain excluded rules; do not silently count exceptions or unknowns as passes. Show last attempted run separately from last successful collection. Historical reports remain available with freshness and supersession indicated. No real numerical results are assumed in this specification.

### Evidence ingestion and trust boundary

Reuse Machine's existing audit jobs, evidence renderer and Interlock CI artefacts. A trusted host-side exporter validates and sanitises the outputs, then atomically publishes a bounded read-only snapshot. Observatory has no Docker socket, root privileges, raw audit logs, private CI credentials or permission to initiate audits. Prefer an allowlisted projection of rule IDs, safe descriptions and results; keep raw scanner output, paths, sensitive settings, exploit details and private identifiers restricted to operators. Report that details are withheld where needed. Store historical public reports with immutable IDs and limited retention; reject malformed or oversized inputs. Optionally sign evidence manifests using a dedicated key, distinct from application signing keys. The public UI must not imply independent certification or tamper-proof evidence merely because an internal report is hashed or signed.

### Demo mailbox integration

Regional's JavaScript may fetch `/api/demo/v1/session` and `/api/demo/v1/messages` through the narrowly scoped General service. The server, not a browser-supplied email address, resolves the session and authorised recipient. Use an opaque secure HttpOnly session cookie, expiry and server-side scope checks; private responses use `Cache-Control: no-store`, never a public CDN cache. Do not put codes or mailbox tokens in URLs, analytics, logs or local storage. Render messages as text. Require CSRF protection for session creation, persona changes and reset; bound polling and message retention. Full Mailbox pages remain usable separately. The persistent workspace credential and the shorter-lived Interlock authentication session are distinct. Use explicitly allowlisted same-origin routes on the sign-in origin to embed the scoped inbox, rather than sharing a broad parent-domain cookie or exposing mailbox tokens to JavaScript. A server-validated, short-lived, single-use handoff may bind a new origin to the workspace; bind the handoff to the intended destination and session, and keep credentials out of URLs and logs. The session cookie permits access only to the demo inbox/session workflow, not to Interlock protected applications before actual verification.

### Acceptance criteria

- Regional homepage remains available and useful with Observatory, Portal or Mailbox stopped; widgets truthfully show unavailable/stale status.
- API values and detailed pages agree for the same snapshot/run ID; chart labels, time windows and counts are reproducible.
- A real Machine CIS run, Docker audit and Interlock assurance run each populate the homepage and detailed pages with correct target/release provenance.
- Deliberately failed, interrupted, stale and mismatched-release runs are visibly distinguishable from passing current results; accepted exceptions remain visible.
- Public API requests cannot trigger privileged checks, retrieve restricted evidence or access another visitor's mailbox; cache isolation and direct endpoint access are tested.
- Resource overhead of sampling, report ingestion, cached API polling and homepage traffic is measured on the reference VPS. Heavy scans/builds respect Machine's resource and maintenance scheduling; page visits never initiate scans.
- Demonstrate the actual captured OTP workflow and at least one notification, without delivering real email or granting infrastructure administration.


## 10. Persistent identities and rolling demonstration population

### Visitor journey and identity model

The demo is a living installation, not a database reset after every visit. On first launch (not merely a public homepage view), a demo session coordinator assigns a cryptographically random workspace ID, three immutable persona IDs and memorable randomly generated display names, e.g. Silver Heron (Member A), Amber Kestrel (Member B), Blue Albatross (app administrator). Generate unique internal capture-only addresses; display names are not credentials or ownership keys. Reserve all identities to the demo environment and never reuse a retired ID or address. Use immutable subject identifiers where supported; if an existing app uses email ownership keys, enforce unique non-reassigned synthetic addresses and test the mapping until stable subject support is available.

A secure, persistent, opaque browser credential resumes the same workspace across visits and applications. Store the association server-side, rotate/revoke credentials, and use host-scoped HttpOnly Secure cookies and explicit origin-bound handoffs rather than a broadly shared cookie. Authentication via Interlock remains mandatory and has its own expiry. Clearing browser credentials or using a different browser creates a new workspace; no account recovery via personal email is offered. Persona switching requires a real newly verified Interlock session; test logout, old tabs, stale tokens and concurrent tabs to prevent role confusion. Show the active identity on each app. The pre-login mailbox credential authorises only retrieval of messages for the visitor's own selected persona; never an application role or infrastructure access.

### Retention policy

| Population or data | Policy |
|---|---|
| Fictional club fixtures and members | Permanent, versioned seed baseline |
| Visitor workspaces | Target: 30 most recently active workspaces, including all three personas each |
| Visitor-created records and overlays | Retain while workspace is retained, subject to per-app quotas |
| OTPs | Normal Interlock expiry and one-time verification; purge captured codes promptly |
| Other captured mail | Bounded count, bytes and age; purge on eviction/reset |
| Operational aggregates | Longer bounded retention without individual identifiers |

Use last meaningful authenticated activity (not homepage polling) to order retention. Proposed initial implementation: 30 retained workspaces, with a configurable inactivity grace period (e.g. 30 minutes), a bounded maximum lifetime (e.g. 7 days) and explicit capacity admission. These durations are proposed defaults to benchmark, not requirements supplied by the project owner. Never silently evict an active workspace merely because a burst arrives; if all 30 are active, offer read-only browsing and retry rather than admitting unlimited workspaces. Apply a separate cap on concurrent requests, records, attachments and mail. Display the retention policy and warn that this is not durable personal storage. Returning visitors whose workspace was evicted receive a new identity after a clear notice.

### Shared data and workspace isolation

| Data | Scope |
|---|---|
| Seed equipment, resources, club members and published content | Shared, read-only baseline |
| Visitor reservations | Shared coarse availability projection; details private to owner and authorised same-workspace admin |
| Member directory | Opted-in synthetic public pseudonyms only |
| Requests, learning history, drafts, individual survey answers, attachments | Workspace scoped, then subject/role scoped |
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |
| Mail and OTPs | Workspace and persona scoped; no cross-visitor administrator access |
| Public activity and metrics | Allowlisted event types and aggregate counts only; no free text, private record IDs or secret data |

Use separate workspace scope and ownership predicates on all reads, writes, counts, exports, caches, background tasks and file lookups. Derive workspace and role from trusted server-side identity mapping, never arbitrary headers or request parameters. Shared availability is intentionally visible, but enforce quotas and bounded reservation duration to prevent resource hoarding. Where a shared projection cannot safely represent admin overlays, keep that view entirely workspace-local and label it. A single app administrator may see both ordinary members' private records within their own workspace as the access matrix allows, not other visitors' records. Retain public activity only as appropriate and expire pseudonymous events when their workspace is evicted. Public aggregate counters can remain anonymous. Render user content safely; avoid publishing arbitrary visitor text, and warn against entering real personal information.

### Lifecycle coordination

A small General demo coordinator (potentially part of Portal) is the authority for workspace state and identity lifecycle, not for application databases. Proposed internal service operations: provision/seed workspace, expire workspace, inspect bounded usage. Each participating app implements narrowly scoped, authenticated, idempotent lifecycle handlers (illustrative `POST /internal/demo/seed`, `POST /internal/demo/expire`, `GET /internal/demo/usage`). These are not public browser APIs and cannot grant roles. Prefer reusing shared Circuit helpers once requirements are proven. No shared privileged database credentials. Use durable lifecycle records and retries so interrupted provisioning or partial cleanup can reconcile; prevent expired or pending-delete identities from accessing apps or writing new data.

Eviction/reset sequence: mark workspace inaccessible; revoke Interlock sessions and demo credentials, invalidate mailbox access and cancel pending work; remove scoped records, attachments, overlays, public pseudonym entries and reservations; clear captured mail; verify acknowledgements from all apps and retry failures; retain only minimal non-identifying cleanup evidence. Explicitly handle in-flight writes and stale sessions. Account for backup retention separately: do not promise immediate erasure from immutable backups; restore must reapply eviction tombstones or equivalent lifecycle state before accepting traffic so expired identities do not reappear. Keep baseline fixtures intact. Any cleanup failure blocks reuse of that workspace identity and is surfaced to operators.

### Homepage and API additions

Regional continues to render static pages with local JS consuming General APIs. Add a privacy-filtered population/activity summary to the existing homepage (e.g. retained workspace count, cumulative bookings and requests, recent allowlisted public activity). Label current counts versus lifetime aggregates, sample time and scope. Do not generate fake activity or show mailbox content in public responses. Personalised launcher shows the visitor's pseudonym, selected persona, permitted links and inbox unread count; offer persona switching, expiry information and reset. The OTP page automatically displays the scoped inbox, using the same service as the full Mailbox page. Use text rendering, no-store private responses, CSRF protection and bounded polling. No real email entry anywhere in the demo flow; reject arbitrary recipient input server-side and disable external mail egress.

### Acceptance tests and benchmarks

- First visit assigns three unique personas without email entry; return in the same browser resumes identity and records across all apps; another browser receives a different workspace.
- Real OTP delivery reaches only the assigned mailbox; inline panel handles pending delivery, resend, expiry, copy/fill and explicit verification. Direct API requests, guessed IDs, forged roles and cross-origin requests cannot retrieve other visitors' codes. No production email delivery or secret leakage.
- Member A creates a private request; Member B in same workspace is denied; workspace admin may read it; a second workspace admin is denied. Shared projections reveal only approved fields. Test stale sessions, direct URLs, exports, caches, files and background jobs.
- Create 31 workspaces with an inactive eligible oldest group: only the oldest eligible workspace is evicted; all three identities and their records are cleaned; seed fixtures and remaining workspaces survive. If all 30 are active, admission falls back to read-only. Test interrupted cleanup, restore, reset and repeated expiry requests.
- Simultaneous booking conflict checks remain atomic across the shared availability scope; quota abuse cannot monopolise resources. Admin edits and Handbook editing cannot alter the public baseline.
- Measure memory, CPU, disk, request latency, mailbox polling, cleanup time, shared projection overhead and resource pressure for 1, 10 and 30 retained workspaces with realistic active concurrency. Publish actual results, including failed tests and admission behaviour, through Observatory. The 30-workspace population is a retention target, not a claim that 30 concurrent active visitors fit a particular VPS.

### Open implementation decisions

Validate Interlock's supported login extension, provisioning and revocation interfaces before committing to a particular implementation; keep its core authentication semantics intact. Choose coordinator placement, origin-bound credential handoff, scope enforcement and overlay implementation after threat modelling and testing. The document does not claim these facilities already exist. Prioritise the scoped OTP and workspace lifecycle proof with Bookings and Requests before expanding to every app.
