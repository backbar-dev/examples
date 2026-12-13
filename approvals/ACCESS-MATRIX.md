# Approvals: access matrix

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

| Action | Owner | Another person | Administrator | Reviewer | Another tenant | Not signed in | Network | Break-glass card |
|---|---|---|---|---|---|---|---|---|
| Draft a proposal `proposal.create` | yes | yes | yes | yes | no | no | no | no |
| Open a proposal `proposal.read` | own | own | yes | yes | no | no | no | no |
| Revise a draft `proposal.edit` | own | own | own | no | no | no | no | no |
| Record a decision `decision.create` | no | no | no | yes | no | no | no | no |
| Open an attachment `attachment.read` | own | own | yes | yes | no | no | no | no |
| Submit a draft for review `proposal.submit` | own | own | no | no | no | no | no | no |
| Attach a document to a draft `attachment.create` | own | own | no | no | no | no | no | no |
| Answer a clarification `proposal.reply` | own | own | no | no | no | no | no | no |
| See a proposal's history `proposal.history` | own | own | yes | yes | no | no | no | no |
| List proposals `proposal.list` | own | own | yes | yes | no | no | no | no |

provisional: only the member who drafted a proposal revises it. An administrator revises only their own drafts, never a member's, which is why the Administrator cell reads own. The owner has not yet confirmed this rule.

provisional: revision applies only to a proposal in draft. The test seeds the row's proposals as drafts (`testkit.OnRecord(...).In("draft")`), and the app's own tests check that a submitted or decided proposal cannot be revised.

provisional: attachments, decisions and revisions belong to a proposal, so the app declares them as child tables of `proposals` (`child_of: proposals` in `app.yaml`, from vps-app-kit#51). Decisions add `change: role:reviewer`. The row that adds an attachment is a `testkit.CreateUnder` action.

provisional: the matrix cannot express "anyone's but their own", so the rule against self-approval, administrators included, is an acceptance test of its own rather than a cell. The reviewer role is separate from the administrator, as the brief suggests.
