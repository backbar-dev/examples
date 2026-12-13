# Portal

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4 and the sections named below, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (10)

**Purpose:** demonstration entry point and organisational application directory. See section 2 for the complete experience.

- Visitor: explore catalogue, public status and documentation; start demo session and open mailbox.
- Member: launch permitted apps, see announcements, personalise favourites and use mailbox.
- Admin: manage synthetic catalogue metadata, announcements and check link availability; no infrastructure access.
- Entities: catalogue metadata, announcements, preferences; session launcher handled by demo-specific component.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |
| Public activity and metrics | Allowlisted event types and aggregate counts only; no free text, private record IDs or secret data |

## The demonstration experience (section 2)

The public demonstration dashboard is the front door. Block (the static website template) serves the static homepage and project pages; Gas (the dynamic application template) applications provide versioned APIs and their own detailed interactive pages. A visitor can browse the collection, inspect the server's measured resource use and launch or resume a persistent pseudonymous demonstration workspace. No real email address or GitHub account should be required.

### Dashboard / Portal

The Block homepage is the public showcase, not a duplicate dynamic portal. Its locally hosted JavaScript progressively enhances static HTML with Monitor (operational and security evidence) summaries, application links and an optional session-scoped mailbox widget. The Gas Portal serves its own personalised catalogue and administrative pages. See section 9 for API and evidence requirements.

- A polished, neutral landing page with club branding, a short explanation and links to all reference applications. Each tile has its own icon, accent, description and available user/admin experiences.
- Show the current persistent pseudonym and persona, a mailbox shortcut with unread count, retention status and a reset action. Keep these controls visually consistent across the collection.
- Provide two distinct ordinary member identities and one application administrator identity per visitor workspace, plus anonymous browsing. Optional editor and approver roles remain narrowly scoped. All identities are assigned by the server; visitors never supply an email address.
- Launch links should use the normal Interlock authentication flow. A clearly labelled persona switch creates a new appropriately scoped session; it must not simply change a client-side role flag.
- Signed-in members see permitted application links and announcements. Application administrators can manage demo catalogue entries and announcements, but cannot change actual routes, identity policy or host configuration. Prefer deriving the authoritative catalogue from Vapour/Interlock; editable demo metadata is not an access policy.
- Provide a public architecture/benchmark link, source and specification links, and a concise explanation of how to reproduce the deployment.

## Homepage composition (section 9)

### Homepage composition

- Static project introduction, architecture, installation instructions, source links, app catalogue fallback and benchmark methodology.
- Live resource strip: memory available/total, CPU, request rate, latency, container count and measurement timestamp. Each links to the detailed Monitor chart or service page.
- Security assurance strip: host CIS, Docker hardening and Interlock authentication assurance, each with last actual run date, outcome counts, scope and freshness. Link directly to the detailed report for that run.
- Application cards: distinct visual identities, member/admin launch links and optionally current health from the catalogue API.
- Demo-session launcher and compact mailbox widget: unread count, recent messages, copy-code action and link to full inbox. Actual captured messages, never fabricated OTPs. On the OTP entry page the inline panel opens automatically; it remains accessible on mobile and via keyboard. If the session is unavailable, display a start-session action rather than any shared mailbox.
- Progressive enhancement: static content renders without JavaScript; metric widgets independently handle loading, stale, unavailable and error states. Never display a static green status when the source is unavailable. Use accessible status text and no externally hosted frontend assets.

## Homepage and API additions (section 10)

Block continues to render static pages with local JS consuming Gas APIs. Add a privacy-filtered population/activity summary to the existing homepage (e.g. retained workspace count, cumulative bookings and requests, recent allowlisted public activity). Label current counts versus lifetime aggregates, sample time and scope. Do not generate fake activity or show mailbox content in public responses. Personalised launcher shows the visitor's pseudonym, selected persona, permitted links and inbox unread count; offer persona switching, expiry information and reset. The OTP page automatically displays the scoped inbox, using the same service as the full Mailbox page. Use text rendering, no-store private responses, CSRF protection and bounded polling. No real email entry anywhere in the demo flow; reject arbitrary recipient input server-side and disable external mail egress.

## Owner decisions (2026-12-06)

Each app's card carries four links:

- **Explore** opens the running app.
- **Brief** opens the app's folder in the specification repository.
- **Source** opens the app's own repository.
- **Verification** opens the access matrix, the test results and the deployment evidence for the release that is running.

A link that is not yet live is shown as not yet available, never hidden. The briefs and the source become public at launch.

## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
