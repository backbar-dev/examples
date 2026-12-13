# Demo mailbox

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, sections 2, 9 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## The mailbox (section 2)

A small email inbox is a first-class part of the showcase. It allows visitors to see sign-in codes, booking confirmations, request updates and other synthetic notifications without sending real email.

**Sign-in walkthrough:** visitor selects a persona → server creates or resumes their persistent workspace and supplies its assigned address → Interlock displays the prefilled, non-editable demo address and sends a genuine OTP → the OTP entry screen automatically opens an inline mailbox panel (or accessible popover on mobile) → visitor copies or chooses “Use this code” → visitor explicitly verifies through Interlock → return to requested app. No real email input, separate tab or account registration is required. Display delivery pending, resend cooldown, expiry and errors; retain a manual entry and full inbox link. “Use this code” fills the input, not a bypass of verification. The mailbox is not a substitute for authentication: its pre-login access is independently bound to the visitor's workspace and selected persona. Keep demo-specific UI/configuration isolated from the normal Interlock production flow.

Use a demo-only SMTP capture service or a compatible test transport (e.g. Mailpit behind a custom scoped inbox interface, subject to verification). Do not expose a shared raw SMTP viewer or API. Never deliver to external addresses; use reserved synthetic addresses such as member-a@demo.example.invalid, with globally unique, never-reassigned addresses for each workspace persona. Rate-limit delivery, expire codes normally, suppress secrets from logs, sanitise HTML or render plain text, bound message size/count and remove messages on reset/expiry/eviction. The production email configuration must not be available to this environment.

Member view: only messages addressed to the current authorised demo persona. Application admin view: own mailbox plus a synthetic delivery summary (counts and statuses), never other visitors' OTPs or raw message contents. A persona switch may deliberately grant access to another synthetic persona *within the same isolated session*; this is a demo feature, not production behaviour.

## Demo mailbox integration (section 9)

Block's JavaScript may fetch `/api/demo/v1/session` and `/api/demo/v1/messages` through the narrowly scoped Gas (the dynamic application template) service. The server, not a browser-supplied email address, resolves the session and authorised recipient. Use an opaque secure HttpOnly session cookie, expiry and server-side scope checks; private responses use `Cache-Control: no-store`, never a public CDN cache. Do not put codes or mailbox tokens in URLs, analytics, logs or local storage. Render messages as text. Require CSRF protection for session creation, persona changes and reset; bound polling and message retention. Full Mailbox pages remain usable separately. The persistent workspace credential and the shorter-lived Interlock authentication session are distinct. Use explicitly allowlisted same-origin routes on the sign-in origin to embed the scoped inbox, rather than sharing a broad parent-domain cookie or exposing mailbox tokens to JavaScript. A server-validated, short-lived, single-use handoff may bind a new origin to the workspace; bind the handoff to the intended destination and session, and keep credentials out of URLs and logs. The session cookie permits access only to the demo inbox/session workflow, not to Interlock protected applications before actual verification.

## Retention (section 10)

| OTPs | Normal Interlock expiry and one-time verification; purge captured codes promptly |
| Other captured mail | Bounded count, bytes and age; purge on eviction/reset |

## Data scope

| Data | Scope |
|---|---|
| Mail and OTPs | Workspace and persona scoped; no cross-visitor administrator access |

provisional: the mailbox is a Gas app beside the Portal, sharing its demo coordinator's database for workspace state but holding the captured mail itself. It receives mail on an internal SMTP listener from the gateway's demonstration build only, and has no outbound mail of its own.
