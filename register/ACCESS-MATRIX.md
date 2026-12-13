# Register: access matrix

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
| Search the catalogue `asset.list` | yes | yes | yes | no | no | no | no |
| Inspect an asset `asset.read` | yes | yes | yes | no | no | no | no |
| Register an asset `asset.register` | no | no | yes | no | no | no | no |
| Retire an asset `asset.retire` | no | no | yes | no | no | no | no |
| View loans `loan.list` | own | own | yes | no | no | no | no |
| Record a loan `loan.create` | no | no | yes | no | no | no | no |
| Change a loan `loan.edit` | no | no | yes | no | no | no | no |
| Report damage `fault.create` | yes | yes | yes | no | no | no | no |
| Read a damage report `fault.read` | own | own | yes | no | no | no | no |
| Change an inspection record `inspection.edit` | no | no | yes | no | no | no | no |
| See the categories `category.list` | yes | yes | yes | no | no | no | no |
| Manage categories `category.edit` | no | no | yes | no | no | no | no |
| See the locations `location.list` | yes | yes | yes | no | no | no | no |
| Manage locations `location.edit` | no | no | yes | no | no | no | no |
| Record an inspection `inspection.create` | no | no | yes | no | no | no | no |
| See an asset's maintenance history `inspection.list` | no | no | yes | no | no | no | no |
| See overdue returns `loan.overdue` | no | no | yes | no | no | no | no |
| Print an asset's label `asset.label` | no | no | yes | no | no | no | no |
| List damage reports `fault.list` | own | own | yes | no | no | no | no |

provisional: `assets` is a baseline table. The seed equipment is shared and read-only, and an administrator's new or retired assets stay in the workspace.

provisional: the brief's "register/retire assets" is two actions with two ids. Recording a loan for a member, and a member reporting damage with a photo, depend on two kit recipes still in progress: recording on someone else's behalf, and uploads.
