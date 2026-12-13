# Requests

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (04)

**Purpose:** handle maintenance, administrative and general enquiries.

- Member: submit and track own requests; add comments; confirm resolution.
- Admin: organisational inbox; assign, prioritise and categorise; internal notes; unresolved requests report.
- Entities: requests, comments, assignments, status changes.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Requests, learning history, drafts, individual survey answers, attachments | Workspace scoped, then subject/role scoped |
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |


## The living demonstration (decided, 8 December 2026)

[shared/living-demo.md](../shared/living-demo.md) applies. For this app:

- **The volunteer.** The app has a `volunteer` role, held by Jamie Chen. The club's bosun sees the maintenance requests assigned to them, comments on them and moves them through their states. A volunteer cannot read internal notes, triage, or change a request's text, and sees no request not assigned to them.
- **Notifications.** A change of a request's state emails the member who sent it.
- **Noticeboard.** `request.submitted` when a member sends a request, and `request.resolved` when a request is resolved, each with the resource key of the request's resource where it has one.
- **The challenge.** The Front desk invites the visitor to switch member and try something the app refuses. The app's own refusal is what they see, so refusals are clear, in plain words, and link to the app's access matrix page.

## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
