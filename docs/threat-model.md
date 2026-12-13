# Threat model for the public demonstration

This note sets out what must hold at each trust boundary of the public demonstration, and the test that proves it. It is written as defensive notes. Each test is one the implementation's own suite runs, on a test machine or in CI, with synthetic identities and non-destructive requests. Nothing here describes how to attack the demonstration.

The note covers the demonstration described in the specification, v0.3, sections 2, 9 and 10. Where it relies on a platform piece that does not exist yet, it says so, and the piece is listed in [plan.md](plan.md).

## What is being protected

The demonstration holds no real personal information, so the assets are different from those of a production deployment. Four things matter.

- The host and its credentials must stay out of reach. A visitor who becomes an application administrator must gain nothing on the server, in the registry, in GitHub or in the backup store.
- Each visitor workspace must stay private to its visitor. One visitor must not read another's sign-in codes, mail or records, even though every visitor is anonymous.
- The shared baseline and the public homepage must stay as the project published them.
- The published evidence must be true. Monitor's numbers and assurance results must come from the real host and say plainly when they are stale or missing.

Availability matters too, but the demonstration is allowed to refuse new workspaces and fall back to read-only browsing when it is full, as section 10 says.

## Trust boundaries

| Boundary | Trusted side | Untrusted side |
|---|---|---|
| The browser and Caddy | Caddy and everything behind it | Every request, header, cookie and form field from the browser |
| The workspace credential and the gateway session | The gateway's session, after a verified code | The workspace credential, which proves only that this browser started the workspace |
| The gateway and the apps | The identity headers Caddy copies from the gateway's answer, and later the signed assertion | Anything else on the request, including identity headers the client sent |
| One workspace and another | Nothing crosses, except the approved public projections | Every record, file, cache entry and message of another workspace |
| The apps and the host | The host, its collector and its audit jobs | Every container, including Monitor (operational and security evidence), which reads only a published snapshot |
| Visitors and capacity | The admission rules and quotas | The number of workspaces, requests, records, attachments and messages a visitor asks for |

## The public demonstration's trust boundaries

What must hold:

- The demonstration runs on its own host, with its own DNS, credentials, registry permissions, GitHub repositories and backup destinations. No production credential is present on the host.
- The demonstration's gateway is the demonstration build, and that build cannot run with a real mail transport or production configuration. A production gateway cannot run the demonstration build's features.
- Caddy is the only listener on the public interface, and the guard snippets delete every identity header the client sends, `Remote-Tenant` included, before the gateway's answer is copied in.
- No app container mounts the Docker socket, the host's `/proc`, raw logs or secrets, and no app can send mail beyond the internal capture service.
- Application administrators hold an app role only. No persona holds a gateway administrator role, and the gateway's administration pages are absent from the demonstration build.

The tests that prove it:

| What must hold | The test that proves it |
|---|---|
| No production credential reaches the demonstration host | The server repository's policy check refuses a secret whose name or source belongs to a production deployment; a conformance check lists the host's secrets and compares them with an allowlist |
| The demonstration build cannot start with a real mail transport | A gateway unit test starts the demonstration build with each real transport and expects a refusal at configuration time |
| A production gateway lacks the demonstration features | A test in the default build asserts the demonstration routes answer 404 and the demonstration settings are refused; a CI step inspects the production image's label and refuses one marked as the demonstration build |
| Client identity headers never reach an app | The gateway's forward-auth CI test sends forged `Remote-User`, `Remote-Email`, `Remote-Roles` and `Remote-Tenant` and checks that none arrives at the echo upstream |
| No app reaches the host | `audit-compose` passes for every demonstration container, and the runtime check confirms no container holds the Docker socket or a host mount outside its own volumes |
| No persona is a gateway administrator | The gateway's demonstration tests sign in as each persona and expect the administration pages to answer 404 |

## The workspace credential and the gateway session

The workspace credential and the gateway session are separate, and must stay separate.

- The workspace credential is an opaque, random, host-only, HttpOnly, Secure cookie, set by the demo coordinator on its own origin. The coordinator stores only a hash of it. It resumes the workspace, selects a persona and reads that persona's mailbox. It grants no application role and opens no protected app.
- The gateway session is created only by a verified sign-in code, and has the gateway's own lifetime, renewal and revocation. Holding a workspace credential never creates one.
- Neither credential appears in a URL, a log, analytics, local storage or a response body. A handoff between origins is single-use, short-lived, bound to its destination and to the workspace, and carried in a POST body or a server-side record rather than a query string.

| What must hold | The test that proves it |
|---|---|
| The workspace credential opens no app | An integration test presents only the workspace credential to every app route and expects the gateway's sign-in redirect |
| A gateway session needs a verified code | A gateway test drives the demonstration sign-in without the code step and expects no session cookie |
| Neither credential is logged | A test collects every log line from the coordinator, the mailbox and the gateway during a full sign-in and searches them for the credential, the session token and the code |
| A handoff is single-use and bound | A test replays a used handoff, presents one to a different destination, and presents one after its expiry, and expects each to be refused |
| Rotation and revocation work | A test resets a workspace and expects the old credential to be refused by the coordinator and the mailbox |
| Private responses are not cached | A test checks `Cache-Control: no-store` on every session and mailbox response, and that the same URL with two different credentials returns two different answers through Caddy |

## The mailbox before sign-in

Before sign-in, the visitor reaches the mailbox with the workspace credential alone. That access is narrow by design.

- The server resolves the recipient from the workspace credential and the selected persona. No request names a recipient, and an address in a request is ignored.
- The mailbox returns only messages addressed to the selected persona of the visitor's own workspace.
- Messages are rendered as text. Codes are shown with a copy action and a "Use this code" action that fills the gateway's code field, and the visitor still submits it to the gateway.
- Session creation, persona changes and reset need a CSRF token. Polling is bounded.
- Captured codes are purged promptly after use or expiry, and all mail is removed on reset, expiry and eviction.

| What must hold | The test that proves it |
|---|---|
| A visitor reads only their selected persona's mail | A test with two workspaces, each with three personas, requests every message list and every message ID with each credential and persona, and expects only the matching ones |
| Guessed message IDs reveal nothing | A test requests message IDs of another workspace and IDs that do not exist, and expects the same answer for both |
| Recipient input is ignored | A test adds a recipient field and a recipient header to every mailbox request and expects the answer to be unchanged |
| The mailbox never renders HTML | A test captures a message whose body is HTML with script and style, and checks the response is escaped text with the app's CSP |
| State-changing requests need CSRF | A test sends each state-changing request without the token and from another origin, and expects each to be refused |
| Mail is removed on reset and eviction | The eviction test in section 10 counts the workspace's messages after cleanup and expects none |
| Codes are not kept longer than they are useful | A test verifies a code, waits past the purge interval on a test clock, and expects the captured code to be gone |

## Persona switching

A persona switch is a new sign-in, not a change of a client-side flag.

- Switching persona ends the current gateway session for the old persona and starts the sign-in for the new one, with a new code sent to the new persona's mailbox.
- The new persona's mailbox becomes readable with the workspace credential only once the visitor has selected that persona.
- Every app shows the active identity. An old tab that still holds the old persona's page cannot act as the old persona once the session has ended, and cannot act as the new persona with a token from the old page.

| What must hold | The test that proves it |
|---|---|
| A switch needs a new verified code | A test switches persona and expects every app to redirect to sign-in until the new code is verified |
| An old tab cannot act | A test keeps a form from the old persona's session, switches, and submits the form; the app refuses it because the session or the CSRF token no longer matches |
| Concurrent tabs do not mix roles | A test opens two tabs, switches persona in one, and checks that the other's next request shows the new persona or a sign-in, never the old persona's role on the new persona's records |
| Logout ends the session everywhere | A test logs out and replays the old session cookie to the gateway's verify endpoint, and expects a refusal |

## Cross-workspace isolation

Each workspace's records are confined to it by a second condition beside ownership, which the kit enforces ([kit-tenant-scope.md](kit-tenant-scope.md)).

- The workspace comes only from the gateway's identity, never from a header the client sent, a form field, a query parameter or a cookie an app set.
- Every read, change, count, export, cache key, file lookup and background job is confined to the workspace. A record of another workspace answers exactly as a missing record does.
- An administrator in one workspace reaches nothing in another. The only exceptions are the explicitly approved public projections, each of which is an `Unrestricted` read with its reason published.
- The shared baseline is readable by every workspace and changeable by none.
- Lifecycle handlers act on one workspace at a time, are reachable only on the internal network, and need the coordinator's credential.

| What must hold | The test that proves it |
|---|---|
| No page reaches another workspace's records | Each app's access matrix has a column for an administrator in another workspace, every cell of which reads no; testkit seeds records in two workspaces and fails any response that carries the other workspace's record |
| The workspace never comes from the request | testkit forges workspace fields into every form and checks the stored workspace is the person's own |
| The matrix would notice a missing workspace condition | `kitmutate -ops` switches off only the workspace condition on each table and expects the matrix to fail |
| Caches are partitioned | A test fills each app's caches as workspace A and reads the same keys as workspace B; cache keys come from `TenantKey` |
| The baseline is not changed | A test signs in as the administrator of each workspace, tries each change action on a baseline record, and expects 404 and an unchanged row |
| Lifecycle handlers are internal | A test calls each lifecycle handler through Caddy from outside and expects it to be absent; on the internal network, a call without the coordinator's credential is refused |
| Section 10's population test | Member A creates a private request; member B in the same workspace is denied; the workspace's administrator may read it; another workspace's administrator is denied |

## The Monitor evidence pipeline

Monitor publishes what the host measures and what its audits found, and nothing else ([monitor-evidence.md](monitor-evidence.md)).

- The collector runs on the host, outside every container. Monitor reads a published, read-only snapshot and has no Docker socket, root privilege, raw log, private CI credential or permission to start a check.
- The exporter publishes allowlisted fields only. Unknown fields are dropped, not passed through. Free text from scanners is replaced by the rule's published title.
- Each snapshot is bounded in size and count, validated against a versioned schema before it is published, and published atomically. Monitor rejects a malformed or oversized snapshot and shows the last good one as stale.
- Every result carries its provenance: the run ID, the tool and its version, the profile, the target class, the component digest and the configuration revision. A run against a different release than the one deployed is marked as a mismatch, never as a pass.
- A page visit never starts a scan, a load test or a deployment.

| What must hold | The test that proves it |
|---|---|
| Monitor cannot reach the host | `audit-compose` and the runtime check pass for Monitor; its container has one read-only bind of the snapshot folder and no other host path |
| Only allowlisted fields are published | The exporter's tests feed it real scanner outputs with added fields, paths, addresses and host names, and expect none of them in the snapshot |
| Malformed or oversized input is refused | The exporter's tests feed truncated, oversized and schema-breaking input and expect the previous snapshot to stay published |
| Stale and missing data are shown as such | Monitor's tests serve a snapshot older than its freshness limit and an absent snapshot, and expect the stale and unavailable states, never a green status |
| A mismatched release is visible | A test publishes an assurance run whose digest differs from the deployed one and expects the mismatch to be shown |
| Page visits start nothing | A test requests every public route repeatedly and checks that no job ran on the host, from the collector's own log of what started each run |
| Public responses carry no identifiers | A test scans every public API response for IP addresses, host names, internal ports, usernames and URLs with identifiers |

## Capacity abuse

The demonstration is public and anonymous, so it must bound what one visitor can ask for, and it must refuse gracefully when it is full.

- Admission is explicit. Retention keeps 30 workspaces, and a separate concurrency cap limits the workspaces active at once and the requests in flight. When either is reached, a new visitor is offered read-only browsing and a time to try again, never an unbounded workspace. An active workspace is never evicted because a burst arrives.
- Isolation is logical. The demonstration never starts a container per workspace, so a visitor cannot make the host start containers.
- Workspace creation, sign-in codes, mailbox polling and every write are rate-limited. The gateway's existing limits on code requests and wrong attempts apply unchanged.
- Each workspace has quotas on records, attachments, mail count and bytes, and booking duration, so one visitor cannot hoard shared availability.
- Heavy jobs, such as scans and builds, respect the host's maintenance lock and schedule, and visitors cannot start them.
- The collector and Monitor are cheap to run and fail without affecting other apps.

| What must hold | The test that proves it |
|---|---|
| Admission falls back to read-only | Section 10's test: create 31 workspaces with the oldest inactive and eligible, and expect only that one evicted; with all 30 active, expect read-only admission |
| Rate limits hold | A test exceeds each limit from one client and expects the limit's answer, and checks that another client is unaffected |
| Quotas hold | A test fills each quota in one workspace and expects the next write to be refused with a clear message, while another workspace still writes |
| Booking hoarding is bounded | A test reserves up to the quota and the maximum duration, and expects the next reservation to be refused |
| Collector failure does not affect apps | A test stops the collector during a load run and expects no change in the apps' error rate |
| The memory budget holds | The benchmark in [shared/benchmark.md](../shared/benchmark.md) runs 1, 10 and 30 workspaces and publishes memory pressure and errors through Monitor |

## Residual risks the owner should know about

- The gateway's session cookie is set on the parent domain today. Every app on that domain can therefore set a cookie the gateway reads. The demonstration should run on its own domain, with its own gateway, until host-only sessions exist.
- `Remote-Tenant` is trusted because Caddy deletes the client's copy. Until apps verify the signed assertion (signed identity phase 2), that deletion is the only protection, so the forward-auth CI test must cover it before any app declares tenancy.
- Backups are immutable for their retention period, so eviction cannot erase a workspace from them at once. Restore must reapply the eviction records before serving traffic, as section 10 requires.
- The demonstration shows visitor-entered text to that visitor's own workspace only, but a visitor may still type real personal information. The pages warn against it, and retention is short.
