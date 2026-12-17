# Demonstration isolation

This page traces the earlier workspace model. See the [living demonstration notes](living-demo.md) for the history and the [Requests matrix](../requests/ACCESS-MATRIX.md) for the current club database.

## Isolation and public access

See [the original boundaries](../docs/backbar-reference-applications-v0.3.md#isolation-and-public-access) and the [combined proposal](../docs/living-demo-spec-v0.4.md#7-workspaces-and-retention).

## Shared data and workspace isolation

See [the full data scope table and rules](../docs/backbar-reference-applications-v0.3.md#shared-data-and-workspace-isolation).

## Acceptance tests

See [the original isolation tests](../docs/backbar-reference-applications-v0.3.md#acceptance-tests-and-benchmarks) and [benchmark notes](benchmark.md).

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
