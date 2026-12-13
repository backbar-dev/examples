# Bookings: access matrix

The matrix uses the kit's format (`testkit`), so the app's tests run it directly. The columns map onto the owner's identities as follows:

| Column in the matrix | Identity in the specification |
|---|---|
| Owner | Member A |
| Another person | Member B |
| Administrator | The application administrator |
| Another tenant | An administrator in another visitor workspace (workspace B) |
| Not signed in | The anonymous visitor |
| Network | Not used by the demonstration; every cell reads no |
| Break-glass card | Not used by the demonstration; every cell reads no |

provisional: the owner's "unrelated authenticated user" (signed in, but holding no role in this app) is refused by the gateway before the app sees the request, so the gateway end-to-end suite (`kitgate`) tests that column rather than this matrix.

Circuit's tenancy is released, so the Another tenant column runs. Every cell in it reads no, because no page reaches another workspace's records.

## The owner's example

| Action | Anonymous | Member A | Member B | Booking admin |
|---|---|---|---|---|
| View availability | Deny | Allow | Allow | Allow |
| Create own reservation | Deny | Allow | Allow | Allow |
| Read A's private details | Deny | Allow | Deny | Allow |
| Cancel A's reservation | Deny | Allow | Deny | Allow |
| Configure resources | Deny | Deny | Deny | Allow |
| View utilisation report | Deny | Deny | Deny | Allow |

## The matrix for the tests

provisional: the owner's example, translated into the kit's format, with the actions it names. A list in the kit's format shows `own` when the reader sees full details only of their own records; other members' bookings may still appear as occupied slots showing start and end times only, never a name or any other detail, as the owner decided.

| Action | Owner | Another person | Administrator | Another tenant | Not signed in | Network | Break-glass card |
|---|---|---|---|---|---|---|---|
| View availability `reservation.availability` | own | own | yes | no | no | no | no |
| Create own reservation `reservation.create` | yes | yes | yes | no | no | no | no |
| Read a reservation's private details `reservation.read` | own | own | yes | no | no | no | no |
| Cancel a reservation `reservation.cancel` | own | own | yes | no | no | no | no |
| Configure resources `resource.edit` | no | no | yes | no | no | no | no |
| View the utilisation report `reservation.report` | no | no | yes | no | no | no | no |
| Browse resources `resource.list` | yes | yes | yes | no | no | no | no |
| See upcoming bookings `reservation.upcoming` | own | own | yes | no | no | no | no |
| Download a calendar of bookings `reservation.calendar` | own | own | yes | no | no | no | no |
| Book a reservation for a member `reservation.book-for` | no | no | yes | no | no | no | no |
| Set opening hours and booking rules `rule.edit` | no | no | yes | no | no | no | no |
| Record a closure `closure.edit` | no | no | yes | no | no | no | no |
| List every reservation in the workspace `reservation.all` | no | no | yes | no | no | no | no |
| See the opening hours and booking rules `rule.list` | yes | yes | yes | no | no | no | no |
| See the closures `closure.list` | yes | yes | yes | no | no | no | no |

provisional: `resources` is a baseline table. The seed resources are shared and read-only, and an administrator's changes are confined to the workspace.

provisional: the owner's text says shared availability "may incorporate bounded visitor reservations, but a global conflict check must be transactional and must not reveal private details". With workspace scope on, a workspace sees only its own reservations through the kit's checks. Occupied slots from other workspaces would therefore come from one `Unrestricted` projection, with its reason published ("The availability strip shows every workspace's reservations as occupied slots, without any detail"), and the conflict check runs across workspaces inside the write transaction. The owner decided on 2026-12-06 that other workspaces' reservations show as occupied slots, with times only, through that one published read, and that the conflict check runs inside the write transaction.

provisional: booking a reservation for a member depends on the kit's recipe for recording on someone else's behalf, which is still in progress.
