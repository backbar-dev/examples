# Requests: access matrix

The matrix uses the kit's format (`testkit`), so the app's tests run it directly. The columns map onto the owner's identities as follows:

| Column in the matrix | Identity in the specification |
|---|---|
| Owner | Member A |
| Another person | Member B |
| Administrator | The application administrator |
| Another tenant | An administrator in another visitor workspace (workspace B) |
| Volunteer | Jamie Chen in the `volunteer` role (decided, 8 December 2026); `assigned` below means only requests assigned to them, which the builder expresses in the kit's form for a managed role |
| Not signed in | The anonymous visitor |
| Network | Not used by the demonstration; every cell reads no |
| Break-glass card | Not used by the demonstration; every cell reads no |

provisional: the owner's "unrelated authenticated user" (signed in, but holding no role in this app) is refused by the gateway before the app sees the request, so the gateway end-to-end suite (`kitgate`) tests that column rather than this matrix.

Circuit's tenancy is released, so the Another tenant column runs. Every cell in it reads no, because no page reaches another workspace's records.

provisional: the owner has not given a matrix for this app. The rows below are derived from the member and administrator bullets in the brief, and await the owner's approval.

| Action | Owner | Another person | Administrator | Another tenant | Not signed in | Network | Break-glass card |
|---|---|---|---|---|---|---|---|
| List requests `request.list` | own | own | yes | no | no | no | no |
| Open a request, with its thread `request.read` | own | own | yes | no | no | no | no |
| Submit a request `request.create` | yes | yes | yes | no | no | no | no |
| Add a comment `comment.create` | own | own | yes | no | no | no | no |
| Confirm that a resolved request is resolved `request.confirm` | own | own | own | no | no | no | no |
| Assign, prioritise or categorise `request.triage` | no | no | yes | no | no | no | no |
| Read internal notes `note.read` | no | no | yes | no | no | no | no |
| Add an internal note `note.create` | no | no | yes | no | no | no | no |
| Read the unresolved requests report `request.report` | no | no | yes | no | no | no | no |
| Download the unresolved requests report as CSV `request.export` | no | no | yes | no | no | no | no |

provisional: only the member who sent a request confirms its resolution. An administrator cannot confirm on a member's behalf, and confirms only the requests they sent themselves, which is why the Administrator cell reads own. The handler checks that the person confirming sent the request, beside the kit's check. The owner has not yet confirmed this rule.

provisional: confirmation applies only to a resolved request. The test seeds the row's requests as resolved (`testkit.OnRecord(...).In("resolved")`), and the app's own tests check that an open or closed request cannot be confirmed.

provisional: the comments and status changes in a request's thread, and the internal notes, belong to a request. The app declares them as child tables of `requests` (`child_of: requests` in `app.yaml`, from vps-app-kit#51). The thread is read with its request, so `request.read` covers it. Comments add no rules of their own. Internal notes add `read: role:admin` and `change: role:admin`, so a member never sees them, even on their own request. The comment and note rows are `testkit.CreateUnder` actions.

provisional: the report is both a page and a CSV download, so each has its own row.

The owner asks for Circuit ownership mutation testing here. The template's CI runs `kitmutate` on every pull request that changes the access rules, and `kitmutate -ops` weekly and on each release.

## The volunteer's rows (decided, 8 December 2026)

| Action | Volunteer |
|---|---|
| List requests `request.list` | assigned |
| Open a request, with its thread `request.read` | assigned |
| Add a comment `comment.create` | assigned |
| Move a request through its states `request.progress` | assigned |
| Submit a request `request.create` | yes |
| Confirm that a resolved request is resolved `request.confirm` | own |
| Assign, prioritise or categorise `request.triage` | no |
| Read internal notes `note.read` | no |
| Add an internal note `note.create` | no |
| Read the unresolved requests report `request.report` | no |
| Download the report as CSV `request.export` | no |

The builder merges this column into the main table above, adding `request.progress` (Owner no, Another person no, Administrator yes, every other column no).
