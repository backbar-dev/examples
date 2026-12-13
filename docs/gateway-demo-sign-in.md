# Gateway proposal: demonstration sign-in

This note proposes how the gateway (Interlock) supports the public demonstration's sign-in. It is a proposal for the session that owns the gateway, and changes nothing in the gateway's repository. It was written against the gateway's main branch at 146ec8d.

The specification asks for:

- server-assigned personas;
- a real code sent to a captured mailbox scoped to the workspace;
- no email address typed in;
- a demonstration mode that a production gateway cannot run;
- a stable `uid` claim;
- revocation when a workspace is evicted.

Section 10 asks that the gateway's core authentication semantics stay intact, so the proposal reuses the gateway's own code path wherever one exists.

## What the gateway already offers

| Need | What exists today | Where |
|---|---|---|
| A real one-time code | Six digits from crypto/rand, stored only as a keyed hash, ten-minute expiry capped by validation, deleted on a correct guess | `internal/otp/otp.go`, `ConsumeCode` in `internal/store/sqlite_signin.go` |
| Limits on codes | A 60-second resend cooldown, five wrong attempts per address and client, daily caps per address and per site, and per-address and per-IP request limits | `internal/config/config.go`, `internal/server/signin_code.go` |
| A sign-in where the server chooses the address | The invitation flow: the person never types the address, and the button posts to `/invite/send`, which sends a code to the invited address under the same limits as `/request`; the invitation is named in a signed state cookie, and `/verify-code` accepts it | `internal/server/invite_public.go` |
| A safe return to the app | `rd`, checked by `authz.SafeRedirect` against the cookie domain, with a fuzz test | `FuzzValidateRedirect` |
| Pluggable mail | A `Sender` interface with SMTP, Resend and a log sender; the log sender is refused unless cookies are insecure, so a production configuration fails closed | `internal/email/`, `config/validate.go`, `TestLoadLogBackendRequiresInsecure` |
| Revocation | Server-side sessions, `endSessions` for an address, and a `session_cutoffs` record written under the sign-in lock, so a sign-in already in progress is refused too | `internal/server/sessions_end.go` |
| Roles that expire | Role assignments of kind `person`, with an optional `until` | `role_assignments` |
| A signed identity | `Remote-Assertion`, an Ed25519 JWS with `iss`, `aud`, `sub` (the address), `roles`, `reader`, `iat`, `exp` and `jti`, emitted but not yet verified by apps | `internal/assertion/assertion.go`, `admit()` in `internal/server/signed_identity.go` |
| A reserved `uid` claim | Decided in the signed-identity design (owner, 2026-12-06): `uid` will sit beside `sub` and is not sent yet; verifiers ignore unknown claims | The gateway's signed-identity design note |
| An internal API for apps | The members API on the internal-only listener, with a bearer token per app and the administrator's approval | `members_api.go` |
| Configuration checks | Environment only, validated at start-up, with retired settings refused by name, and `-check-config` running the same checks | `config/validate.go`, `checkconfig.go` |

The gateway has none of the following today:

- a demonstration or persona mode;
- an email prefill or lock on `/login`;
- a users table or a stable user ID;
- a mail transport that captures rather than delivers;
- a recipient allowlist in the mail layer;
- a programmatic way to create people or assign roles;
- a disabled-user state;
- build tags beyond the end-to-end tests;
- host-only session cookies.

## What the proposal adds

### A separate build that a production gateway cannot run

The demonstration features live in one package, `internal/demo`, compiled only under a `demo` build tag. The release workflow publishes the demonstration build as a separate image, with its own name and the OCI label `org.backbar.gateway.build=demo`. The production image is built without the tag and carries `org.backbar.gateway.build=standard`.

Enforcement is layered, so no single mistake enables the mode on a production gateway.

1. **The code is absent.** Without the tag, the routes, the persona provisioning API and the capture transport are not compiled in. A test in the default build asserts that `demo.Enabled` is false and that every demonstration route answers 404. The same test pattern already guards the kit's dev stand-in (`TestDevBuildAbsent`).
2. **The settings are refused.** In the standard build, any `DEMO_` setting is refused at start-up and by `-check-config`, by name, in the same way retired settings are refused today. A test covers each one.
3. **The demonstration build refuses production settings.** The demonstration build refuses to start unless its mail transport is the capture transport, refuses `ADMIN_EMAILS` and every other gateway administrator setting, and leaves the administration pages out. Each refusal has a test.
4. **The server refuses the wrong image.** The server repository's deploy-time policy check (machine #259) reads the image label and refuses a demonstration build on any server whose inventory does not mark it as a demonstration server, and refuses a standard build on one that does. The policy check's own tests cover both.
5. **CI checks the published image.** After publishing, the workflow pulls each image by digest, reads its label, and runs `-check-config` with a demonstration setting, expecting the standard image to refuse it.

### Personas assigned by the server

The demo coordinator, a small Gas (the dynamic application template) service beside the Portal, owns workspaces. The gateway owns the personas' identities. The coordinator calls a new internal endpoint on the gateway's internal listener, with its own bearer token, in the same way an app calls the members API:

- `POST /v1/demo/workspaces` creates a workspace's three personas and returns their persona IDs, display names and addresses;
- `POST /v1/demo/workspaces/{id}/revoke` revokes them, as described below;
- `GET /v1/demo/workspaces/{id}` reports their state.

For each persona, the gateway creates the following records:

- **A persona ID.** It is random, immutable and never reused. It becomes the `uid`.
- **A capture-only address.** It takes the form `p-<persona ID>@demo.example.invalid`. Because the persona ID is never reused, the address is never reassigned.
- **A memorable display name.** Names such as Silver Heron are generated from word lists. The display name is not a credential or an ownership key.
- **Role assignments of kind `person`.** These use the existing table, with `until` set to the workspace's maximum lifetime. They give member roles to Member A and Member B, and the application administrator roles to the third persona.
- **The workspace ID.** The gateway sends it as `Remote-Tenant`, and later as the assertion's `tenant` claim.

No request from a browser can create a persona or name an address.

### A sign-in with no address typed in

The demonstration sign-in reuses the invitation flow's shape.

1. The coordinator gives the browser a single-use handoff for one persona and one destination. The handoff is short-lived, bound to the workspace and the `rd`, and stored on the server. The browser carries it in a POST body, never in a URL.
2. The gateway's demonstration sign-in page shows the persona's display name and address as text. The page has no address field. Its one button posts the handoff to `/demo/send`, which resolves the persona on the server and sends a code under exactly the limits `/request` applies.
3. The code page opens the inline mailbox panel automatically. The panel is served from an allowlisted route on the sign-in origin, which Caddy proxies to the mailbox service, so the page loads nothing from another origin and no mailbox token reaches JavaScript.
4. "Use this code" fills the code field. The visitor still submits it to `/verify-code`, and the gateway verifies it exactly as it does any other code.
5. A correct code creates an ordinary gateway session for the persona's address, and the gateway returns the visitor to `rd`.

The pending, resend, expiry and error states are the gateway's existing ones, with wording for the demonstration. A manual code field and a link to the full inbox stay on the page.

### A real code to a captured mailbox

A new mail transport, `capture`, exists only in the demonstration build. It sends over SMTP to the mailbox service on a private network that only the gateway and the mailbox share. It refuses any recipient outside `demo.example.invalid`, and refuses every message before it is sent if its recipient is not a live persona. The mailbox service accepts mail only from that network and only for live personas, and has no outbound mail of its own.

The code is never written to the gateway's log, the mailbox's log or any analytics. The existing `OTP-Token` header lets the mailbox show the code with a copy action without parsing the body.

### The stable `uid` claim

The persona ID is the `uid`. The proposal adds `uid` to the assertion's claims, beside `sub`, as the signed-identity design already reserves. In the standard build, `uid` waits for the general users table. In the demonstration build, it is the persona ID from the start.

Until apps verify the assertion, the kit keeps using the address as the owner. The demonstration's addresses are never reassigned, so the address is a safe ownership key there, and a test maps each address to its persona ID to prove it.

### The tenant

The gateway sends the persona's workspace ID as `Remote-Tenant`. Two changes to `deploy/auth.caddy` come with it. The `strip_client_identity` snippet deletes `Remote-Tenant`, and the guard snippets copy it from the gateway's answer. The gateway's forward-auth CI test then proves a forged `Remote-Tenant` never reaches the upstream. The standard build never sets the header, so nothing changes for a production server.

The gateway must assign workspace IDs that start with a letter and match `^[a-z][a-z0-9_-]{0,63}$`. The kit refuses any other value. A value that SQLite could read as a number, such as `0100` or `1e2`, would let two workspaces compare equal in a column with numeric affinity. A random ID with a fixed letter prefix, such as `w` followed by lower-case base-32, meets the rule.

An app that declares tenancy starts only when the server sets `GATEWAY_SENDS_TENANT=true`. The scaffold should allow that setting only when the server's `auth.caddy` deletes `Remote-Tenant` in `strip_client_identity`. The scaffold's checks would refuse a server repository whose secrets or environment set it while the snippet does not. That makes the strip a precondition the server proves, not a promise the setting makes. The scaffold's own CI tests the check both ways.

### Revocation on eviction

When the coordinator evicts or resets a workspace, it calls `POST /v1/demo/workspaces/{id}/revoke`. The gateway then does the following, in this order:

1. It marks the personas retired, so a new code request or a handoff for them is refused.
2. It writes a `session_cutoffs` record for each persona's address under the sign-in lock, and ends their sessions with `endSessions`, so a sign-in already in progress is refused as well.
3. It deletes their live codes and role assignments.
4. It answers with an acknowledgement the coordinator records.

The call is idempotent, so the coordinator retries it until it is acknowledged. A retired persona ID and address are kept as tombstones and never issued again. A restore from backup reapplies the tombstones before the gateway serves traffic.

The tests the gateway's suite would add:

- after revocation, the old session cookie is refused by the forward-auth check;
- a sign-in that was waiting for its code is refused at verification;
- a handoff for a retired persona is refused;
- repeated revocation succeeds without error.

## Open questions for the gateway session

- **Where the build switch lives.** A build tag is proposed rather than a setting, because a setting can be changed on a production server and a missing package cannot.
- **Which cookie domain the demonstration uses.** The session cookie is set on the parent domain today. The demonstration should run on its own domain, with its own gateway, so that its apps cannot affect a production domain's cookie. Host-only sessions remain the general fix.
- **Whether the demonstration needs TOTP for its administrator persona.** The specification mentions "administrator MFA where safely testable". The application administrator is not a gateway administrator, so the proposal leaves TOTP off. The owner should confirm.

## Decisions for the owner

1. Decided (owner, 2026-12-06): the separate build is accepted. One repository and one commit build both images, and a test proves the production image contains no demonstration code.
2. Approve personas being created by the gateway through an internal API that the coordinator calls, rather than the coordinator writing role assignments directly.
3. Approve `Remote-Tenant` as a general gateway header, and later an assertion claim, rather than a demonstration-only one, with workspace IDs that always start with a letter.
4. Approve a scaffold check that allows `GATEWAY_SENDS_TENANT=true` only on a server whose `auth.caddy` deletes `Remote-Tenant`.
5. Decide whether `uid` waits for the general users table in the standard build, or ships first in the demonstration build.
