# Living demonstration decisions of 7 and 8 December 2026

These notes record the original demonstration. See the [owner’s document](../docs/living-demonstration-owner.md), [combined specification](../docs/living-demo-spec-v0.4.md) and [original application briefs](../docs/backbar-reference-applications-v0.3.md#4-application-briefs). The owner settled points marked “owner”. The demonstration lead settled those marked “decided” under the owner’s delegation.

For an implemented app, check its own repository and matrix. For example, [Requests](https://github.com/backbar-dev/requests/blob/main/docs/DEMO.md#start-with-the-shared-club-database) now uses one database per club. Its [current matrix](../requests/ACCESS-MATRIX.md) explains how the demonstration shares fictional records. The workspace settings below belong to the earlier design.

## The three members of each visit

Each visitor gets a private visit (a workspace) with three club members, created by the sign-in service. The app never creates people; it reads who is signed in from the sign-in service's verified identity.

| Member | Role in the app | Matrix column |
|---|---|---|
| Alex Morgan | An ordinary member | Owner |
| Jamie Chen | A volunteer, and also an ordinary member | Another person, and the Volunteer column where the app has one |
| Taylor Reid | The club's administrator for this app | Administrator |

The names are the same in every visit (owner). Taylor Reid is an app administrator only: never a server or sign-in administrator.

## Workspaces (tenancy)

Every club app declares tenancy, as [demo-isolation.md](demo-isolation.md) describes under "What each app does about workspaces". Circuit's tenancy is released, so the Another tenant column of the access matrix runs, with every cell `no`. The app takes the workspace only from the verified `tenant` claim, and starts only with `GATEWAY_SENDS_TENANT=true` and `GATEWAY_ASSERTION=enforce`. The app also serves Circuit's internal lifecycle handler (usage and expiry) for the demonstration's Front desk.

## Notifications

The app sends its notifications as plain-text email through Circuit's mail package and job queue, to the signed-in member's address. In the demonstration the mail goes to the club's capture inbox and never leaves the server. Each app's SPEC.md names its messages. The message wording is written by the builder and listed in the app's STRINGS.md for the owner's approval.

## The noticeboard

The app declares its noticeboard events and its resource keys in `app.yaml`, and emits an event with a key, never text. The Front desk turns each event into a line on the club's noticeboard. The approved vocabulary (owner, 7 December 2026):

| App | Events | Resource keys |
|---|---|---|
| Bookings | `booking.made`, `booking.cancelled` | `dinghy`, `keelboat`, `clubroom`, `training_room` |
| Requests | `request.submitted`, `request.resolved` | `dinghy`, `keelboat`, `rescue_boat`, `clubroom`, `boat_shed`, `ramp` |
| Register | `loan.made` | `buoyancy_aid`, `radio`, `sail` |

Resource keys are lower case with underscores, as Circuit requires. A record whose resource has no key emits the event without one. Nothing a visitor typed is ever emitted, and the app's tests prove it.

## Framing, the footer and the healthcheck

The demonstration shows each app beside the Front desk, in a frame. The app turns on Circuit's framing setting (`FRAME_ANCESTOR`, the Front desk's exact origin, set by the server) and the footer's "How this was built" link (`BUILT_URL`). The link text "How this was built" is approved by the owner (8 December 2026); each app records the approval in its STRINGS.md. With the setting off, the app behaves as any other app. Circuit's healthcheck reports the identity mode; the app needs nothing for that.

## Seed data

The app seeds the club's baseline from [organisation.md](organisation.md), so the club looks as though it has run for years: last season's records and their histories. Seed rows are the shared baseline (no tenant), and Circuit forbids changing a baseline row or adding records under one, so seeded records are read-only club history (decided, 8 December 2026). Open items a visitor can act on are created in their own workspace, for example by the Front desk when a visit starts, or by the visitor.
