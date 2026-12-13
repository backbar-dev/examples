# Demonstration identities

The owner's text below is copied from the specification, v0.3, sections 2 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Identities in the demonstration

These are from the Dashboard / Portal brief in section 2:

- Provide two distinct ordinary member identities and one application administrator identity per visitor workspace, plus anonymous browsing. Optional editor and approver roles remain narrowly scoped. All identities are assigned by the server; visitors never supply an email address.
- Launch links should use the normal Interlock authentication flow. A clearly labelled persona switch creates a new appropriately scoped session; it must not simply change a client-side role flag.

## Visitor journey and identity model

The demo is a living installation, not a database reset after every visit. On first launch (not merely a public homepage view), a demo session coordinator assigns a cryptographically random workspace ID, three immutable persona IDs and memorable randomly generated display names, e.g. Silver Heron (Member A), Amber Kestrel (Member B), Blue Albatross (app administrator). Generate unique internal capture-only addresses; display names are not credentials or ownership keys. Reserve all identities to the demo environment and never reuse a retired ID or address. Use immutable subject identifiers where supported; if an existing app uses email ownership keys, enforce unique non-reassigned synthetic addresses and test the mapping until stable subject support is available.

A secure, persistent, opaque browser credential resumes the same workspace across visits and applications. Store the association server-side, rotate/revoke credentials, and use host-scoped HttpOnly Secure cookies and explicit origin-bound handoffs rather than a broadly shared cookie. Authentication via Interlock remains mandatory and has its own expiry. Clearing browser credentials or using a different browser creates a new workspace; no account recovery via personal email is offered. Persona switching requires a real newly verified Interlock session; test logout, old tabs, stale tokens and concurrent tabs to prevent role confusion. Show the active identity on each app. The pre-login mailbox credential authorises only retrieval of messages for the visitor's own selected persona; never an application role or infrastructure access.

## Retention policy

| Population or data | Policy |
|---|---|
| Fictional club fixtures and members | Permanent, versioned seed baseline |
| Visitor workspaces | Target: 30 most recently active workspaces, including all three personas each |
| Visitor-created records and overlays | Retain while workspace is retained, subject to per-app quotas |
| OTPs | Normal Interlock expiry and one-time verification; purge captured codes promptly |
| Other captured mail | Bounded count, bytes and age; purge on eviction/reset |
| Operational aggregates | Longer bounded retention without individual identifiers |

Use last meaningful authenticated activity (not homepage polling) to order retention. Proposed initial implementation: 30 retained workspaces, with a configurable inactivity grace period (e.g. 30 minutes), a bounded maximum lifetime (e.g. 7 days) and explicit capacity admission. These durations are proposed defaults to benchmark, not requirements supplied by the project owner. Never silently evict an active workspace merely because a burst arrives; if all 30 are active, offer read-only browsing and retry rather than admitting unlimited workspaces. Apply a separate cap on concurrent requests, records, attachments and mail. Display the retention policy and warn that this is not durable personal storage. Returning visitors whose workspace was evicted receive a new identity after a clear notice.

## Lifecycle coordination

A small Gas (the dynamic application template) demo coordinator (potentially part of Portal) is the authority for workspace state and identity lifecycle, not for application databases. Proposed internal service operations: provision/seed workspace, expire workspace, inspect bounded usage. Each participating app implements narrowly scoped, authenticated, idempotent lifecycle handlers (illustrative `POST /internal/demo/seed`, `POST /internal/demo/expire`, `GET /internal/demo/usage`). These are not public browser APIs and cannot grant roles. Prefer reusing shared Circuit helpers once requirements are proven. No shared privileged database credentials. Use durable lifecycle records and retries so interrupted provisioning or partial cleanup can reconcile; prevent expired or pending-delete identities from accessing apps or writing new data.

Eviction/reset sequence: mark workspace inaccessible; revoke Interlock sessions and demo credentials, invalidate mailbox access and cancel pending work; remove scoped records, attachments, overlays, public pseudonym entries and reservations; clear captured mail; verify acknowledgements from all apps and retry failures; retain only minimal non-identifying cleanup evidence. Explicitly handle in-flight writes and stale sessions. Account for backup retention separately: do not promise immediate erasure from immutable backups; restore must reapply eviction tombstones or equivalent lifecycle state before accepting traffic so expired identities do not reappear. Keep baseline fixtures intact. Any cleanup failure blocks reuse of that workspace identity and is surfaced to operators.

## Open implementation decisions

Validate Interlock's supported login extension, provisioning and revocation interfaces before committing to a particular implementation; keep its core authentication semantics intact. Choose coordinator placement, origin-bound credential handoff, scope enforcement and overlay implementation after threat modelling and testing. The document does not claim these facilities already exist. Prioritise the scoped OTP and workspace lifecycle proof with Bookings and Requests before expanding to every app.

provisional: What each app does about workspaces is in [demo-isolation.md](demo-isolation.md).
