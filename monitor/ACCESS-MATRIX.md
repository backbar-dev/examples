# Monitor: access matrix

Monitor (operational and security evidence) holds no person's records. Its matrix is about views and the evidence each may show, and its own tests run it against the actual router.

provisional: the owner has not given a matrix for this app. These rows follow the three views in the brief, and await the owner's approval.

| Action | Visitor not signed in | Member | Demonstration administrator | Operator (separate role and environment) |
|---|---|---|---|---|
| Read the public summary, history, services, assurance and deployments APIs and pages | yes | yes | yes | yes |
| Read a sanitised assurance report by run ID | yes | yes | yes | yes |
| Read per-app summaries, synthetic deployment history, simulated alerts and capacity planning, each labelled as simulated | no | no | yes | yes |
| Read per-container diagnostics, backup age, audit status and release identifiers | no | no | no | yes, outside the public demonstration |
| Read restricted evidence, raw scanner output or raw logs | no | no | no | no, through Monitor; operators read the originals on the host |
| Start a scan, a load test or a deployment | no | no | no | no |
