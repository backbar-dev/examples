# Roster: access matrix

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

provisional: the Another tenant column comes from the kit's tenancy draft (vps-app-kit#48), and the matrix runs as written only once that is released; until then, an app built from this brief leaves the column out of its own `design-docs/access-matrix.md` and says so there. Every cell in it reads no, because no page reaches another workspace's records.

provisional: the owner has not given a matrix for this app. The rows below are derived from the member and administrator bullets in the brief, one row for each page or action the brief names, and await the owner's approval.

| Action | Owner | Another person | Administrator | Another tenant | Not signed in | Network | Break-glass card |
|---|---|---|---|---|---|---|---|
| Submit availability `availability.create` | yes | yes | yes | no | no | no | no |
| Read availability `availability.read` | own | own | yes | no | no | no | no |
| View the published roster `assignment.list` | flagged | flagged | yes | no | no | no | no |
| Allocate a duty `assignment.edit` | no | no | yes | no | no | no | no |
| Request a swap `swap.create` | yes | yes | yes | no | no | no | no |
| Read a swap request `swap.read` | own | own | yes | no | no | no | no |
| Approve a swap `swap.approve` | no | no | yes | no | no | no | no |
| Create a duty period `duty.edit` | no | no | yes | no | no | no | no |
| Review the gaps in a roster `assignment.gaps` | no | no | yes | no | no | no | no |
| Publish a revision `assignment.publish` | no | no | yes | no | no | no | no |
| Create a calendar feed `feed.create` | yes | yes | yes | no | no | no | no |
| Revoke a calendar feed `feed.revoke` | own | own | yes | no | no | no | no |
| List availability `availability.list` | own | own | yes | no | no | no | no |
| List swap requests `swap.list` | own | own | yes | no | no | no | no |

provisional: assignments carry a `published` read flag. A draft roster is unflagged, so members never see it, their own assignments included.
