# Requests

[Original brief](../docs/backbar-reference-applications-v0.3.md#04--requests) · [Design](DESIGN.md) · [Acceptance](ACCEPTANCE.md) · [Access matrix](ACCESS-MATRIX.md)

## Brief (04)

**Purpose:** handle maintenance, administrative and general enquiries.

- Member: submit and track own requests; add comments; confirm resolution.
- Admin: organisational inbox; assign, prioritise and categorise; internal notes; unresolved requests report.
- Entities: requests, comments, assignments, status changes.

## Data scope

For the running code, see the [current matrix](ACCESS-MATRIX.md) and [shared club database](https://github.com/backbar-dev/requests/blob/main/docs/DEMO.md#start-with-the-shared-club-database). The [original scope table](../docs/backbar-reference-applications-v0.3.md#shared-data-and-workspace-isolation) records the earlier workspace model.

- Requests, learning history, drafts, individual survey answers, attachments
- Administrator edits, roster changes, approvals, catalogue edits

## The living demonstration (decided, 8 December 2026)

The [December 8 demonstration notes](../shared/living-demo.md) recorded these Requests decisions.

- **The volunteer.** The app has a `volunteer` role, held by Jamie Chen. The club's bosun sees the maintenance requests assigned to them, comments on them and moves them through their states. A volunteer cannot read internal notes, triage, or change a request's text, and sees no request not assigned to them.
- **Notifications.** A change of a request's state emails the member who sent it.
- **Noticeboard.** `request.submitted` when a member sends a request, and `request.resolved` when a request is resolved, each with the resource key of the request's resource where it has one.
- **The challenge.** The Front desk invites the visitor to switch member and try something the app refuses. The app's own refusal is what they see, so refusals are clear, in plain words, and link to the app's access matrix page.
