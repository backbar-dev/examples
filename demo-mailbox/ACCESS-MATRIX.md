# Demo mailbox: access matrix

The mailbox has two ways in, so it has two matrices. Before sign-in, the visitor reaches it with the workspace credential alone. After sign-in, the gateway's identity applies, as in every other app.

## After sign-in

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

provisional: the owner has not given a matrix for the mailbox. These rows follow the member view and the application administrator view in section 2.

| Action | Owner | Another person | Administrator | Another tenant | Not signed in | Network | Break-glass card |
|---|---|---|---|---|---|---|---|
| List messages `message.list` | own | own | own | no | no | no | no |
| Read a message `message.read` | own | own | own | no | no | no | no |
| See the delivery summary `delivery.summary` | no | no | yes | no | no | no | no |

The owner's text for the administrator: "Application admin view: own mailbox plus a synthetic delivery summary (counts and statuses), never other visitors' OTPs or raw message contents." The administrator's cell for messages therefore reads own, not yes.

## Before sign-in, with the workspace credential only

provisional: this is not the kit's format, because no gateway identity exists yet. The app's own tests run it.

| Action | The workspace's credential, for its selected persona | The same credential, for another persona of the same workspace | Another workspace's credential | No credential |
|---|---|---|---|---|
| List the selected persona's messages | yes | no, until the persona is selected again | no | no |
| Read one message | yes | no | no | no |
| Read any application's records | no | no | no | no |
| Start a session, change persona or reset | yes, with CSRF protection | yes, with CSRF protection | no | starts a new workspace |
