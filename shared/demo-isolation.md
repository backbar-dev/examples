# Demonstration isolation

provisional: Implementation update: read [current implementation guidance](current-implementation.md) before using the older API spellings or design assignments below. The quoted requirements remain unchanged.

The owner's text below is copied from the specification, v0.3, sections 2 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Isolation and public access

- Dedicated demonstration host, DNS, credentials, registry permissions, GitHub repositories and backup destinations, separate from real deployments.
- Permanent synthetic club members and fixtures coexist with the rolling visitor population. Shared read models may show deliberately public, sanitised activity, pseudonyms and availability; private records remain scoped. Administrative changes are confined to the visitor workspace, including editing, approval and cancellation. No visitor can modify the global baseline or another workspace's data.
- Prefer one independently deployed container per application, with explicit workspace partitioning of mutable records and files, and per-workspace administrative overlays. Benchmark against disposable per-workspace instances if needed; do not assume either approach meets the capacity target. Shared booking availability may incorporate bounded visitor reservations, but a global conflict check must be transactional and must not reveal private details. See section 10 for the precise model.
- Application administrators are not infrastructure administrators. No Docker socket, shell, real secrets, unrestricted outbound email, real GitHub credentials, actual identity administration or privileged deployment actions are accessible to visitors.
- For Handbook editing, use an isolated synthetic repository or explicitly labelled simulated editor until safe per-workspace GitHub write scoping is implemented; never permit edits to the public project homepage.
- Apply bounded authentication lifetime, rate limits, storage and concurrency quotas, and automated cleanup. Reset revokes credentials and deletes only that workspace's data. Provide read-only fallback at capacity. Retain the most recent 30 visitor workspaces according to section 10, not 30 individual persona accounts.

## Shared data and workspace isolation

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

## Acceptance tests

These are the population and isolation tests from section 10. The benchmark item is in [benchmark.md](benchmark.md).

- First visit assigns three unique personas without email entry; return in the same browser resumes identity and records across all apps; another browser receives a different workspace.
- Real OTP delivery reaches only the assigned mailbox; inline panel handles pending delivery, resend, expiry, copy/fill and explicit verification. Direct API requests, guessed IDs, forged roles and cross-origin requests cannot retrieve other visitors' codes. No production email delivery or secret leakage.
- Member A creates a private request; Member B in same workspace is denied; workspace admin may read it; a second workspace admin is denied. Shared projections reveal only approved fields. Test stale sessions, direct URLs, exports, caches, files and background jobs.
- Create 31 workspaces with an inactive eligible oldest group: only the oldest eligible workspace is evicted; all three identities and their records are cleaned; seed fixtures and remaining workspaces survive. If all 30 are active, admission falls back to read-only. Test interrupted cleanup, restore, reset and repeated expiry requests.
- Simultaneous booking conflict checks remain atomic across the shared availability scope; quota abuse cannot monopolise resources. Admin edits and Handbook editing cannot alter the public baseline.

provisional: the tests an app must pass for these are in its own ACCEPTANCE.md and ACCESS-MATRIX.md.

## Owner decisions (2026-12-06)

- **Capacity has two separate limits.** Retention keeps the 30 most recently active workspaces. A concurrency cap limits the workspaces active at once and the requests in flight, and is set from measurements rather than assumed.
- **Admission is graceful when the cap is reached.** A new visitor sees a clear page that offers read-only browsing of the club and a time to try again. A visitor already active is never cut off.
- **Isolation is logical only.** Every workspace shares one container per app, separated by the kit's tenancy, and the demonstration never starts a container per workspace.
- **The demonstration stays on the staging server.** The rebuild drills, which hold production secrets while they run, move to a new, separate throwaway server reinstalled before each drill, and that move must happen before the demonstration goes public.
- **Bookings crosses workspaces in one place only.** Other workspaces' reservations show as occupied slots, with times only, through one published cross-workspace read, and the conflict check runs inside the write transaction.
- **The demonstration runs on the ordinary install.** It is deployed from a public deployment manifest, and needs no trust relationship with any other server.

## What each app does about workspaces

Circuit's tenancy is released (v0.18.0 and later), so every club app declares it, and its ACCESS-MATRIX.md's Another tenant column runs.

- **The manifest.** The app declares `tenancy:` with the label `Workspace`, and every table under `records` names its tenant column with `tenant:`, child tables included.
- **The column type.** Every tenant column is declared `TEXT`. The kit refuses to start with any other type.
- **Where the workspace comes from.** It comes only from the gateway's identity, never from a form, a query or a cookie the app sets.
- **Adding a record.** The store saves the tenant from the kit's create grant (`Grant.Tenant`), beside the owner.
- **The shared baseline.** A table whose seed rows every workspace reads declares `baseline: true`. Its rows with no tenant are read by every workspace and changed by none.
- **Changes.** A change is always built from one record's grant, never from a list's scope.
- **Caches.** Every cache key is built with `TenantKey`.
- **Crossing workspaces.** The only way across workspaces is `Unrestricted`, with a published reason, such as Bookings' occupied slots.
- **The access matrix.** The matrix has a column headed Another tenant, and every cell in it reads `no`.
