# Kit design: tenancy

This note designs a second condition beside ownership in the kit (Circuit), so that an app confines every read, change, count, export, cache key and background job to one tenant. The demonstration's tenant is the visitor workspace. The primitive is named for tenancy rather than workspaces, because the same need arises wherever one deployment serves groups that must not see one another's records.

The first part of the design is in a draft pull request, vps-app-kit#48, which the owner reviews. This note explains it, says what is left for later, and lists the decisions it needs.

## What the kit has today

The kit's `ownership` package decides which records a person may reach within a page. Each table that holds people's records is declared once in `app.yaml` under `records`, with a read mode, a change mode and, since #42, a create mode. The modes are `private`, `public`, `role:<name>` and `managed:<name>`. Three calls reach those records.

- `Check` returns a `Grant` for one record.
- `Visible` returns a `Scope` for a list, a count or an export.
- `Create` returns a `Grant` that carries the new record's owner.

The store's functions take a `Grant` or a `Scope` as a parameter, so a missing check is a compile error. Since #36, `Grant.Where` repeats the check's condition inside the statement that changes the record, so a record that changes hands between the check and the write is left alone. Since #39, a `read_flag` column shares single records. Since #45, the access matrix can head a column for each privileged role. `testkit` runs the matrix against the real router, and `kitmutate` switches checks off one at a time to prove the matrix would notice.

## The design

### The manifest

An app declares tenancy once, with a plain word for one tenant, and each table names its tenant column.

```yaml
tenancy:
  label: Workspace
records:
  - table: requests
    label: Requests
    owner: author_email
    tenant: workspace
    read: managed:admin
    change: managed:admin
  - table: resources
    label: Resources
    tenant: workspace
    baseline: true
    read: public
    change: role:admin
    reason: Everyone in a workspace sees the resources they may book
```

`manifest.Parse` refuses a table without a tenant column when the app declares tenancy, and refuses a tenant column when it does not. A table that every tenant shares is not declared without a tenant. The app reads it through `Unrestricted`, whose reason is published on the records page.

### The condition

The tenant condition is applied before the owner and role rules, and is joined to them with AND. Neither a role nor a read flag can reach past it. For a person in tenant `t`, the kit builds:

| Operation | Condition |
|---|---|
| Showing one record, a list, a count or an export | `tenant = t AND (the read rule)`, or `(tenant = t OR tenant IS NULL) AND (the read rule)` on a baseline table |
| Changing or deleting one record | `tenant = t AND (the change rule)`, so the baseline is never changed through a grant |
| Adding a record | Allowed only when the gateway names a tenant; the grant carries it |

A person the gateway names no tenant for reaches only a baseline, and only to read it. A record of another tenant answers `ErrNotFound`, from the same single query, so it cannot be told from a missing record.

The tenant rides inside the existing `Grant` and `Scope`. No store function gains a parameter, so every app that already compiles against the ownership package gains the tenant condition without a code change beyond storing the tenant on insert.

### Where the tenant comes from

The tenant comes only from the trusted identity. Today that is the `Remote-Tenant` header, which the gateway sets and the guard snippets delete from the client's request, in the same way as `Remote-Email` and `Remote-Roles`. Once apps verify the signed assertion (signed identity phase 2), it becomes a `tenant` claim in the assertion, and the header is retired.

The router reads the header only once the kit has loaded a manifest that declares tenancy, so the app has nothing to set by hand, and an app without tenancy never reads it. The header must hold one lower-case identifier of at most 64 characters, beginning with a letter so that it cannot be read as a number, and a repeated header is refused. `StripHeaders` deletes it on public and webhook routes. The tenant is never read from a form, a query, a path or a cookie the app sets.

An app that declares tenancy refuses to start unless the server sets `GATEWAY_SENDS_TENANT=true`. The setting confirms that the server's gateway sends the header and its guard snippets delete the client's copy. A forgotten Caddy change is therefore a refused start rather than an open one.

Each tenant column must be declared `TEXT`. With numeric affinity, SQLite stores `100`, `0100` and `1e2` as one value, so the kit refuses any other column type at start-up.

### Adding records

`Grant.Tenant(table)` gives the tenant to store, beside `Grant.Owner(table)`. The grant carries its table's tenancy itself. `CreateFor`, which adds a record for a named person outside a request, is a method of the policy, and on a tenanted table it answers `ErrNoTenant` with a grant that allows nothing. A webhook or a command therefore cannot add a record that belongs to no tenant, or, on a baseline table, a record every tenant would read.

A scope for a list is for reading only. It admits the shared baseline, so a change is always built from one record's grant. kitlint warns about a function that takes a scope and changes rows, and testkit fails any request that changes a baseline row.

### Crossing tenants

`Unrestricted` is the only way across tenants, as it is the only way across owners today. Its reason is published on the records page. The Bookings availability strip is the clearest case in the collection: occupied slots from every workspace are one `Unrestricted` projection, showing no detail, with its reason published.

### Caches and other stores outside the database

`gateway.Identity.TenantKey(parts...)` prefixes a key with the tenant, using a separator no tenant identifier can contain. Any cache or in-memory store keyed by request content uses it.

### Files

provisional: an attachment is a record in a declared table, and its file is stored under a path derived from the record's key, never from the request. A file is served only after `Check` on its record, so the tenant condition covers files without a second mechanism.

### Background jobs

Background jobs wait for the kit's job queue (#46). The proposal is that a job enqueued from a request stores the tenant from the person's grant, and the job runner restores it as the job's identity, so the job's own `Check`, `Visible` and `Create` calls are confined as the request's were. A job that genuinely crosses tenants uses `Unrestricted`, with its reason. The queue never takes a tenant from the job's payload.

### Lifecycle

provisional: the kit can derive a workspace's cleanup from the manifest, since every tenanted table names its tenant column. A later pull request would add `ownership.Expire(ctx, tenant)`, which deletes the tenant's rows from every tenanted table in one transaction and returns the counts, and `ownership.Usage(ctx, tenant)`, which counts them. The demo coordinator calls both through each app's internal lifecycle handlers, which the kit would also provide, reachable only on the internal network and only with the coordinator's credential.

## Testing

### The access matrix

An app that declares tenancy adds a seventh column to its matrix, for an administrator in another tenant, headed Another tenant. testkit requires the column when tenancy is declared, refuses it when it is not, and requires every cell in it to read `no`.

The outsider acts in a second tenant and holds the ordinary roles, the administrator's role and every person's role the app declares, so a missing tenant condition is caught whichever role the page needs. testkit then does the following without the author writing it:

- it seeds every list with records in both tenants, and fails any response that carries a record of another tenant, to any reader;
- it tries every action on one record as the outsider against a record in the first tenant, and expects the same 404 a missing record gives;
- it lets the outsider add records with fields naming the first tenant forged into the form, and checks each record is stored in the outsider's own tenant;
- it forges tenant fields into every write by every identity, and checks the stored tenant on create and after every allowed change;
- it checks that the app's `Seed` stored the seeding identity's tenant.

### The mutation run

`kitmutate -ops` gains a `tenant` run for each tenanted table, which switches off only the tenant condition. In the draft, the example app's matrix catches it with 32 failures, and the three deliberate cross-tenant mistakes in `testkit/tenantexample` are each caught.

## What this is not

Tenancy is a safeguard in the application, like ownership. It is not row-level security in SQLite, and a query that bypasses the package reaches every tenant's rows. kitlint's existing warning about SQL that names a declared table outside a checked function covers tenanted tables as well.

## Child tables (owner's decision, 2026-12-06)

The kit's child-records work (#51) lets a table reach its records through a parent, with `child_of`. Under tenancy, a child table carries its own tenant column, and does not inherit the tenant through the link. Every statement on the child table is then confined without a join to the parent. #51 merges first, and #48 rebases onto it, with these requirements:

- `manifest.Parse` requires a tenant column on a `child_of` table when the app declares tenancy;
- the tenant condition keeps its single outer pair of parentheses;
- testkit stores the parent's tenant on each seeded child, and checks on create that a child's tenant equals its parent's.

## Decisions for the owner

1. **The name.** The draft calls the primitive tenancy, with `tenancy:` in the manifest, a `tenant:` column on each table and a `Remote-Tenant` header. The alternative is "scope" or "partition". Tenancy is the term most readers will recognise.
2. **The source of the tenant.** The draft reads the gateway's `Remote-Tenant` header. The alternative is to derive the tenant from the persona's address, such as the domain `w-<workspace>.demo.example.invalid`, which needs no gateway change at all but ties the kit to an address convention. The header is the more general choice, and becomes a signed claim later.
3. **Signed identity first (decided).** The owner decided on 2026-12-06 that signed identity phase 2 must land before the demonstration goes public.
4. **The baseline.** The draft treats NULL-tenant rows as a read-only baseline on tables that declare `baseline: true`. The alternative is a separate baseline table per entity, read through `Unrestricted`. The baseline flag keeps seed data and workspace data in one table and one query.
5. **The outsider's cells.** The draft requires every cell in the Another tenant column to read `no`. If the owner wants a page to show another workspace's records, that page uses `Unrestricted` with a published reason rather than a `yes` cell.
6. **Lifecycle in the kit.** Whether `Expire`, `Usage` and the internal lifecycle handlers belong in the kit, or in each demonstration app.
