# The living demonstration (owner's document, verbatim, 2026-12-07)

I would make the demo an entire living, breathing software ecosystem, rather than a showcase of individual Backbar features.

The visitor should arrive with no knowledge of Backbar, spend five minutes exploring, and come away understanding what it enables, how little it costs, how it protects data, how applications are created and how the infrastructure maintains itself.

Crucially, **the visitor should experience these things before having to read about them.**

# **Backbar — the living demonstration**

## **1. The overarching concept**

South Bay Sailing Club is a fictional organisation operating a complete suite of real software on a small Backbar server.

Its applications are functional. Its authentication is real. Its email delivery is observable. Its infrastructure is genuinely maintained automatically. Its backups are real backups. Its operational statistics come from the actual server.

The fictional elements are the organisation, its members and its business data — not the underlying engineering.

# **An entire organisation's software. Running on one small server.**

Explore the club as a member, volunteer or administrator. See how its software works, how it was built and what keeps it running.

# **10+**

Real applications

# **1**

Small VPS

# **$0**

Software licence fees

**Explore the club**

No registration or personal information required

Look under the bonnet

Proposed visual direction. All operational numbers on the eventual site would be sourced from measured evidence.

I would make the experience accessible through three interconnected perspectives:

- **Explore:** Use the software as an ordinary member of the organisation.
- **Create:** Discover how the applications were built and how to make your own.
- **Operate:** Examine the real infrastructure, security and maintenance underneath.

These are perspectives on the same environment, not separate demonstrations.

## **2. The visitor journey**

I want the experience to require almost no effort from the visitor. No lengthy instructions, account registration, configuration or technical knowledge.

The most compelling demonstration would happen naturally as they use the site.

1. **Arrive**

   See a beautiful, functioning sailing club website, with live operational statistics.
2. **Explore**

   Open an application and receive a fictional club identity automatically.
3. **Authenticate**

   Experience the actual Interlock email OTP flow using an integrated demonstration mailbox.
4. **Use**

   Book a boat, submit a request, complete training or manage a roster.
5. **Experiment**

   Switch identities, challenge permissions and observe genuine security boundaries.
6. **Discover**

   See how the application was created, tested, deployed and maintained.
7. **Inspect**

   Explore the underlying infrastructure, its actual costs and recovery history.
8. **Create**

   Take the application template or a ready-to-use prompt to their own coding agent.

The entire experience should feel like exploring a real product, not completing a tutorial.

# **Part I — The living organisation**

## **3. A genuinely impressive application ecosystem**

I'd make the applications interconnected where that adds realistic value, without creating unnecessary runtime dependencies between them.

| Application          | Demonstrated functionality              | Engineering demonstrated                     |
| -------------------- | --------------------------------------- | -------------------------------------------- |
| Bookings             | Reserve boats, facilities and equipment | Concurrency, overlapping bookings, calendars |
| Register             | Inventory and maintenance history       | Relational data, audit trails, attachments   |
| Roster               | Volunteer scheduling                    | Recurrence, assignment and permissions       |
| Directory            | Members and qualifications              | Privacy, roles and search                    |
| Requests             | Repairs and maintenance requests        | State transitions and notifications          |
| Approvals            | Expenditure and committee decisions     | Multi-stage workflows and authorisation      |
| Learning             | Courses, assessments and qualifications | Progress tracking and record ownership       |
| Survey               | Member feedback and club polls          | Anonymous submissions and aggregation        |
| Handbook             | Policies, sailing guides and procedures | Protected static content                     |
| Website              | Public club information                 | Hugo, content editing and publishing         |
| Portal               | Personalised application discovery      | Shared identity and branding                 |
| Mailbox              | Demonstration email                     | Real notification delivery                   |
| Observatory          | Infrastructure evidence                 | Monitoring and operational assurance         |
| External application | Something not built with Gas            | Platform interoperability                    |

The last one is worth including. A third-party application such as a project management tool would demonstrate that Backbar is not limited to software generated from its own templates.

I'd also ensure every application has realistic, detailed, pre-populated fictional data. Empty applications are profoundly unconvincing.

The club should look like it has been operating for years.

## **4. A cohesive visual identity**

The sailing club should have a professional identity of its own, distinct from Backbar.

[Squarespace - Ocean Crest - Yacht Club Website Design :: Behance](https://images.openai.com/static-rsc-4/pxL055c0BaztvE9C5npuemCgtmx1_r3telJ1jLyRmOiM-mScJI5-YDGhme9nKf0Q3G32KERncO_6AOJCQHtqZMrmTPj8VSXrhEMIdO60jVk5ejw0op1vRrwjj1YeIue1KEV9RFUz-bezPN1G1Vbn3eXck31ZSSQGID8Y4f8FP98?purpose=inline)

**Club identity**

Maritime, understated, editorial and welcoming.

[daisyUI and Tailwind CSS MCP server](https://images.openai.com/static-rsc-4/2KO8ie9ihfeg6oTyuI4mszSprcVnfbGTA34--icIu0vW0pg_GpAPQEDiG4RfMhXZ8UpEdiolKzjJr6MN_CRDvJWAAF_dV23lcVsYlYS_mLzyCP3K2CgZIvFEddLOq1pviWo-y0ZaWjWBZxX4BoOTO6yjGooOgs6qP0GBDMeXd_0?purpose=inline)

**Backbar Observatory**

Precise, technical, evidence-led and restrained.

The applications should share Label's design foundations, but their layouts should follow their purpose.

Bookings should look like a booking application. The handbook should look like an editorial publication. The register should be an excellent data-management interface. Observatory should look like an engineering instrument.

I would avoid the common AI aesthetic of rounded cards everywhere, gratuitous gradients, excessive whitespace and dashboards containing meaningless statistics.

The coherence should come from typography, spacing, colour, navigation and interaction conventions.

## **5. A shared demonstration companion**

One idea I particularly like is a small, persistent demonstration companion available throughout the applications.

Not a massive toolbar. Just a discreet floating control or collapsible panel.

**Your demonstration**

South Bay Sailing Club

Illustrative prototype

IdentityInboxUnder the bonnet

Explore as a different club memberAMAlex MorganClub memberJCJamie ChenVolunteerTRTaylor ReidClub administrator

This allows the visitor to uncover technical details whenever they become curious, without those details interrupting ordinary application use.

In the actual demo, selecting a different identity would initiate the genuine authentication process rather than simply changing a client-side role.

# **Part II — Authentication and email**

## **6. The integrated mailbox**

I agree that the OTP mailbox is one of the cleverest ideas for the demo.

It simultaneously demonstrates passwordless authentication, email integration, branding and the ease of using Backbar applications.

The visitor should experience the real Interlock login page alongside their fictional inbox.

INTERACTIVE LOGIN CONCEPT — SIMULATED

## **Welcome aboard**

Enter your email to access the club.Email address

Send sign-in codeNo password needed.

**Your inbox**



Your mailbox is empty. Request a sign-in code to see it arrive.

In the real implementation:

- Interlock generates the actual OTP.
- The message passes through a real SMTP-compatible delivery path.
- A capture-only mail service receives it.
- Mailbox displays the message for that visitor's workspace.
- The visitor completes the real authentication flow.
- Interlock establishes the actual session.

No hardcoded passwords, fabricated messages or bypassed authentication.

The same mailbox should receive booking confirmations, approval requests, roster reminders, maintenance notifications and other application-generated emails.

This means that email becomes a visible part of the ecosystem rather than an invisible technical integration.

The capture service must not be an open relay, deliver to arbitrary internet addresses or allow one visitor to read another visitor's OTPs. Separately, a controlled synthetic test can demonstrate actual external SES delivery.

## **7. Make access control tangible**

The visitor should be encouraged to change identities and observe what happens.

For example, within a private workspace:

| Action                          | Member | Volunteer | Club admin |
| ------------------------------- | ------ | --------- | ---------- |
| Book a boat                     | ✓      | ✓         | ✓          |
| Cancel own booking              | ✓      | ✓         | ✓          |
| Cancel another member's booking | —      | —         | ✓          |
| Manage assigned duties          | —      | ✓         | ✓          |
| Approve expenditure             | —      | —         | ✓          |
| Configure the server            | —      | —         | —          |

The club administrator must remain fundamentally distinct from the infrastructure administrator.

Visitors should be able to see how permissions affect not only navigation but the actual underlying application operations.

I'd include an optional guided challenge: create a record as one identity, switch to another, and attempt to modify it through the normal application interface.

The denial should come from the genuine application authorisation mechanism.

# **Part III — A living, shared demonstration**

## **8. Other visitors should be visible**

I think this would make a major difference to how the demo feels.

An isolated demo can feel artificial, even if the underlying software is real. Seeing other people genuinely using the system makes it feel alive.

## **Around the club**

Illustrative activity feed

# **24**

Active visitors

# **168**

Actions today

# **12**

Workspaces

Visitor 7F2

Reserved a dinghy

Just now

Visitor B14

Completed a sailing assessment

18s ago

Visitor C82

Approved a maintenance request

42s ago

Backbar

Verified the latest backup

2m ago

Visitor 91A

Explored administrator permissions

3m ago

I'd distinguish three kinds of activity:

| Activity                  | Visibility                                  |
| ------------------------- | ------------------------------------------- |
| Private workspace data    | Only the visitor controlling that workspace |
| Sanitised activity events | Visible to everyone                         |
| Public community content  | Optional, subject to moderation             |

For the shared activity feed, I wouldn't actually use an AI moderation service initially. It is simpler and safer to generate events using a fixed vocabulary.

For example, publish "Visitor 7F2 submitted a request" rather than the contents of the request.

Do not publish visitor-controlled names, text, images, credentials or record contents.

If we eventually introduce a shared discussion board or guestbook, content moderation becomes appropriate. But structured activity gives us most of the social benefit without that additional cost or risk.

## **9. Workspace isolation**

The demo is itself an opportunity to showcase multi-tenancy and record isolation.

I'd retain our previously discussed workspace model:

- Visitors automatically receive a pseudonymous workspace.
- Each workspace has several fictional identities.
- Applications contain identical initial seed data.
- Writes are genuinely persistent within that workspace.
- Workspaces have bounded storage, activity and lifetime.
- The oldest inactive workspaces expire automatically.

A visitor should be able to return to their workspace and find the booking they created earlier, provided it has not expired.

There should also be a reset option.

Importantly, not everything in the demo should be disposable. The infrastructure telemetry, recovery history, maintenance records and cost history should persist indefinitely.

That history is one of the demonstration's most valuable assets.

# **Part IV — Observatory**

## **10. Show the infrastructure as an operating system**

Observatory should be the technical centrepiece of the demonstration.

Not merely another Grafana-style dashboard, but an explanation of how the entire environment is functioning.

BACKBAR OBSERVATORY

# **One small server**

Example: operational

Memory

## **612 MiB**

1,024 MiB

CPU

## **12%**

1 vCPU

Disk

## **5.8 GB**

25 GB

Network

## **1.4 Mbps**

Current traffic

Example presentation and synthetic numbers. The real topology and measurements should be generated from the deployed environment.

A visitor should be able to select an application and discover its resource usage, deployed version, declared capabilities, health, most recent backup and update history.

The data should come from a trusted, read-only telemetry exporter. Observatory should not be given access to the Docker socket or privileged infrastructure credentials.

## **11. Proving the VPS can handle substantial load**

This deserves a dedicated demonstration.

There is something particularly compelling about showing a tiny server comfortably handling workloads that people assume require an expensive cloud stack.

I'd include both:

**Live organic load:** real requests, active visitors, concurrent sessions and application activity.

**Reproducible benchmark runs:** controlled workloads using synthetic identities and realistic application operations.

## **Performance under load**

Illustrative benchmark results — not measured Backbar performance

# **250**

Concurrent virtual users

# **84ms**

p95 response time

# **0.1%**

Error rate

0 ms150 ms300 ms450 ms102550100150250400500

The eventual report should disclose request mix, think time, requests per second, duration, hardware, memory pressure and correctness checks.

I'd publish the actual load-testing scripts, so that anyone can reproduce the benchmark.

It should exercise authenticated reads, concurrent bookings, database writes, content delivery and session handling — not just hammer a static `/healthz` endpoint.

We should also demonstrate performance while maintenance jobs are running.

I would run heavier benchmarks on an identically specified disposable VPS rather than allow anonymous visitors to launch arbitrary stress tests against the public demo.

The live server's genuine organic traffic remains an additional independent source of evidence.

## **12. The actual costs**

A permanently visible cost statement should include:

| Cost                          | Source                      |
| ----------------------------- | --------------------------- |
| VPS                           | Provider invoice            |
| Backup storage                | Storage usage and billing   |
| Email                         | Transactional email charges |
| Domain                        | Amortised registration      |
| Monitoring                    | Actual service charges      |
| Recovery drill infrastructure | Provider billing            |
| Build infrastructure          | Attributable CI expenditure |
| Backbar                       | Free, open-source software  |

I'd separate the ordinary cost of operating an organisation from the additional cost of operating a public stress-testing demonstration.

Otherwise, our ambitious testing programme could obscure how inexpensive an ordinary installation actually is.

# **Part V — Maintenance, security and recovery**

## **13. A real operational event history**

Rather than bury maintenance in a separate documentation section, give it the same prominence as application activity.

## **Backbar at work**

Illustrative operational timeline

1. Today · 15:00

   **Hourly backup completed**

   Snapshot created and recorded.
2. Today · 12:14

   **Application dependency updated**

   Tests passed, new image verified and deployed.
3. Today · 04:00

   **Host security maintenance**

   Security packages applied automatically.
4. Yesterday

   **Candidate update rejected**

   Application health verification failed. Existing release retained.
5. 6 December

   **Recovery drill completed**

   Replacement server restored and verified.
6. 5 December

   **Cryptographic configuration checked**

   Expected algorithms confirmed.

Each event should link to supporting evidence where available: CI run, deployed commit, signed artefact, backup identifier, recovery report or relevant source code.

Failed operations should be equally visible.

An automatic update that fails, safely rolls back, retries and eventually succeeds is arguably a better advertisement for Backbar than an uninterrupted string of successful updates.

## **14. The recurring disaster recovery experiment**

I'd have Observatory show the latest complete recovery drill, not just backup completion.

The drill would:

1. Create synthetic witness records across representative applications.
2. Complete and verify offsite backups.
3. Destroy a dedicated test server.
4. Commission a replacement server from declared configuration.
5. Restore application data.
6. Reconstruct authentication and email services.
7. Verify credential revocations and security boundaries.
8. Execute representative application transactions.
9. Measure recovery time, data loss and human intervention.
10. Publish the report and dispose of the temporary resources.

The public demo would remain available throughout.

The recovery history should include every attempted drill, including failures. The most recent successful drill alone is insufficient evidence.

I think this is a feature people would genuinely share with others.

## **15. A security assurance catalogue**

Instead of a meaningless overall security score, Observatory should publish a catalogue of individual, verifiable claims.

## **Security evidence**

Proposed categories — not a completed security assessment

**Host hardening**

CIS baseline and documented exceptions

**Container isolation**

Containment test results

**Authentication**

Interlock stateful and exhaustive policy tests

**Application authorisation**

Record ownership and role regression tests

**Supply chain**

Image digests, signatures and dependency scans

**Cryptographic readiness**

Algorithm inventory and active negotiation checks

**Secrets management**

Encryption, scanning and rotation tests

**Recovery**

Backup verification and destructive rebuilds

Every claim should have a clear scope, a test method, a date, a software version and an outcome.

The public website should automatically identify stale evidence. A successful containment test from six months ago against an obsolete gateway version should not be presented as current assurance.

# **Part VI — AI-assisted creation and safe defaults**

## **16. Show how every application was built**

Every application should have a discreet **How this was built** link.

For someone considering using Backbar, this could be the most persuasive part of the entire site.

## **Boat bookings**

Built using Gas and Circuit

Original application brief

Build a boat booking application for a sailing club. Members can reserve available boats, view their own bookings and cancel them. Administrators can manage equipment and all bookings. Prevent overlapping reservations, including concurrent requests.

Recorded

Development time

Recorded

AI expenditure

Recorded

Human decisions

Linked

Automated tests

Complete source repository

Original development conversation

Security and correctness tests

Deployment handover declaration

&#x20;Copy application brief

We should publish actual development records, sanitised to remove private information and secrets.

The most compelling experiment would use a coding agent with no previous familiarity with Backbar, given only the public documentation and an application brief.

This proves that it isn't your personal familiarity with the repositories making the process work.

## **17. Demonstrate safe-by-default AI development**

This should be explicit, because it addresses one of the greatest objections people have to AI-generated software.

The demonstration should show that an AI-created application is not automatically trusted.

**Coding agent creates an application**

Conventional Go, SQLite and server-rendered HTML

**Backbar application contract**

Declared routes and access requirements

Declared secrets and external destinations

Resource limits and persistent data

Record ownership and migration rules

Security and correctness tests

**Verified**

Deployment permitted

**Contract violated**

Deployment withheld

I'd publish examples of actual rejected builds.

| Deliberate defect                          | Expected Backbar behaviour |
| ------------------------------------------ | -------------------------- |
| Missing authorisation on a protected route | CI rejects application     |
| Unresolved hard-to-reverse design decision | Deployment withheld        |
| Undeclared external service                | Network access denied      |
| Secret accidentally committed              | Secret scan fails          |
| Increased application privileges           | Requires explicit grant    |
| Broken database migration                  | Candidate deployment held  |
| Unhealthy new release                      | Existing release retained  |
| Broken record ownership rules              | Regression test fails      |

The rejection records must come from real tests against the platform, not fabricated examples.

This is a particularly important distinction: Backbar cannot guarantee that arbitrary AI-generated code is safe. But it can provide containment, enforce declared boundaries and make common unsafe patterns substantially harder to deploy.

## **18. Show that AI is absent from the runtime**

I'd emphasise this prominently.

Once an application has been built and deployed, none of its ordinary functions should depend on a language model.

**During creation**

Coding agents, source generation, debugging and tests.

AI-assisted

**During operation**

Compiled binaries, SQLite, HTTP, scheduled maintenance.

Conventional software

The demonstration can prove this through its dependency declarations and outbound network policy.

There are no inference charges when somebody makes a booking.

There is no model deciding whether someone has permission to approve expenditure.

There is no AI agent required to execute routine infrastructure maintenance.

That should appeal even to people who are sceptical of AI.

# **Part VII — Secrets, deployment and handover**

## **19. Make invisible infrastructure engineering visible**

Most visitors have no idea what is involved in deploying software securely.

I would show a simplified, real application declaration and trace how it translates into running infrastructure.

## **Application declaration**

Illustrative format, not the final Backbar schema

```
application: bookings

access:
  member: use
  admin: manage

data:
  storage: persistent
  backup: hourly

capabilities:
  email: granted
  internet: denied

resources:
  memory: 64MiB

secrets:
  - mail_credentials
```

### **What Backbar provides**

HTTPS endpoint

Authentication and roles

Isolated runtime

Encrypted secret delivery

Persistent storage and backups

Verified deployment

Automatic maintenance

The visitor can follow a declaration through the actual deployment workflow and inspect the resulting evidence.

This helps communicate how much infrastructure expertise is being abstracted away.

## **20. Secrets management as a demonstrable capability**

Nobody should be able to see real infrastructure secrets, even in the administrator demonstration.

But we can demonstrate how secrets work using deliberately generated synthetic credentials in an isolated test fixture.

Show:

- A creator declares a required secret without providing its value.
- The organisation administrator supplies the secret through the authorised mechanism.
- Git contains encrypted material, not plaintext credentials.
- Only the intended application receives the secret.
- An unrelated application cannot read it.
- Rotation replaces the credential and verifies continued operation.
- Historical credentials are revoked.

Observatory can publish the outcome, age, type and rotation history of synthetic secrets without revealing their values.

For real operational credentials, expose only appropriately sanitised assurance results.

## **21. The creator-to-administrator handover**

This is one of the most distinctive workflows in Backbar and deserves its own demonstration.

**Creator**

Builds and tests the application.

**Application handover**

Source repository, immutable release, declared access, required capabilities, persistent data and resource requirements.

**Organisation administrator**

Authorises the application's purpose and access.

**Infrastructure**

Verifies, registers and deploys the application.

The demonstration could contain a genuine historical record of how each club application was handed over.

It should make clear that the creator never needed production SSH access, infrastructure secrets or authority to deploy arbitrary workloads.

The ultimate demonstration is a developer sending a repository URL to an administrator, and the administrator's agent handling the technical integration.

## **22. Ownership transfer and succession**

I'd also run a scheduled handover drill.

Start with a fictional founding administrator and application creator. Commission the environment under their ownership, then remove their access.

Demonstrate that another authorised administrator can:

- Manage the repositories.
- Access the organisational credential vault.
- Rotate departing users' credentials.
- Recover the server.
- Deploy an application update.
- Continue paying for the required external services.
- Identify all remaining ownership dependencies.

This is enormously relevant to volunteer clubs and small organisations.

It demonstrates that Backbar is not simply easy to establish, but can survive the departure of the person who established it.

# **Part VIII — Making the whole thing cohesive**

## **23. One experience, rather than twenty technical demos**

I'd organise the entire public website around a relatively modest navigation structure.

## **backbar.**

Explore

Create

Operate

# **Build what you need. Own what you build.**

An open-source platform for creating and operating your own software.

[About Us — Vaucluse Yacht Club](https://images.openai.com/static-rsc-4/gFXZFFb6qBASFrumsSLdS1Kb3ySCInnkfu5Di2SyHmwwC9cN35k4ttxg4cAZ6BcOwdqzw9XUPBI5U2yMqdwDub2RQI5TpJkIl2KjM1PY0Xhayfq5gEm0udnraKovSn-Dqp4LsYX8jMMuVCkoUaplLY5svolmHn1Q_U6hZxpbkyY?purpose=inline)

[vaucluseyachtclub.com.au](https://www.vaucluseyachtclub.com.au/about?utm_source=chatgpt.com)

## **Explore South Bay Sailing Club**

A real software ecosystem for a fictional organisation.

**Explore the club**

See how it works&#x20;

Live infrastructure

Application origins

Recovery evidence

The general visitor doesn't need to be confronted with cryptographic inventories and CI results on arrival.

But wherever they encounter something interesting, the next layer of explanation should be available.

I'd use progressive disclosure throughout:

| What the visitor sees | What they can uncover                       |
| --------------------- | ------------------------------------------- |
| A boat booking        | Application source and correctness tests    |
| A sign-in email       | Interlock and SMTP integration              |
| An access denial      | Role and record ownership policies          |
| A fast response       | Resource usage and performance measurements |
| An application update | Build, verification and deployment history  |
| A backup status       | Actual snapshot and restoration evidence    |
| A monthly cost        | Itemised provider expenditure               |
| A secret reference    | Encryption and isolation evidence           |
| A working application | Original prompt and development history     |

Every visible feature becomes an entry point into Backbar's engineering.

## **24. The evidence architecture**

The demo itself should be built using Backbar as far as possible.

Proposed read-only evidence architecture. Public-facing applications do not receive privileged access to infrastructure.

I would avoid introducing a complex central telemetry platform solely for the demo.

Small, versioned JSON evidence records and conventional SQLite-backed application data should be sufficient for much of this.

The public frontend could render these records directly, with each record providing links to its underlying evidence.

The infrastructure engineering that collects and validates evidence should also be available to ordinary Backbar installations.

## **25. Evidence must be honest by construction**

This deserves an explicit design specification.

Every operational metric should carry:

| Field            | Purpose                                  |
| ---------------- | ---------------------------------------- |
| Source           | Where the evidence originated            |
| Observation time | When it was measured                     |
| Scope            | Which server, application or environment |
| Release          | Exact software version                   |
| Outcome          | Passed, failed, unknown or not checked   |
| Method           | How the measurement was obtained         |
| Freshness limit  | When it should be considered stale       |
| Evidence link    | Supporting reproducible record           |

Missing measurements must not become zeroes. Stale checks must not remain green. Failed recovery drills must not disappear.

Synthetic benchmark results must be distinguished from organic traffic. Drill-box results must be distinguished from production observations. Development-time evidence must be distinguished from runtime evidence.

I would also establish external availability monitoring so that the demo cannot simply stop reporting its own failures when its server goes offline.

# **Part IX — Implementation priorities**

## **26. What I would actually build first**

A lot of this is already represented in our existing architecture. I would resist creating a new subsystem for every idea.

## **01**

**The experience**

Beautiful club identity, realistic application suite, shared navigation and contextual demonstration companion.

Core launch

## **02**

**The living environment**

Private workspaces, fictional identities, integrated mailbox and sanitised shared activity.

Core launch

## **03**

**The infrastructure**

Live topology, resource usage, actual costs, application versions and operational events.

Core launch

## **04**

**The engineering evidence**

Real development records, source repositories, tests, declarations and handover records.

Core launch

## **05**

**The assurance experiments**

Controlled load tests, destructive recovery, containment tests, secret rotation and rejected deployments.

Core launch

## **06**

**The longitudinal experiment**

Unattended operation counter, historical maintenance, external availability and recurring verification.

Starts at launch

## **07**

**The reproducible environment**

One-command recreation of the club and independently reproducible benchmarks.

Expand after launch

## **08**

**The external community**

Independent testing reports, contributions, vulnerability disclosure and provider compatibility.

Expand after launch

The public demo should become a permanent acceptance environment for Backbar development.

When we improve Machine, Interlock, Circuit or Gas, the demonstration should ultimately reflect that improvement through its ordinary maintenance mechanism.

Not through bespoke changes manually made to the demo server.

## **27. The master demonstration acceptance checklist**

## **Demo acceptance criteria**

Interactive planning checklist

## **0/45**

**Visitor experience**

0/8

No personal information or registration required

Private workspace created automatically

Real OTP authentication with integrated inbox

Multiple identities and genuine access restrictions

Realistic seeded application data

Visible sanitised activity from other visitors

Consistent, professional visual design

Mobile and keyboard-accessible experience

**Application creation**

0/8

Original prompts and development records

Measured human time and AI expenditure

Independent coding-agent creation experiment

Complete source repositories

Real handover artefacts

Rejected unsafe application builds

Standalone deployment demonstration

No mandatory AI runtime

**Infrastructure**

0/7

Live server topology and resource usage

Actual provider costs

Application health and version information

Realistic controlled load testing

Performance during maintenance

Third-party application interoperability

External availability monitoring

**Security and identity**

0/8

Genuine email and passkey flows

Role and record ownership demonstrations

Workspace isolation tests

Containment evidence

Cryptographic readiness evidence

Secret encryption and isolation evidence

Credential rotation evidence

Private vulnerability disclosure channel

**Maintenance and recovery**

0/8

Actual automatic update history

Visible failed updates and recovery

Verified backup records

Destructive rebuild drill

Data witness verification

Restore-safe credential revocation

Persistent intervention ledger

Evidence freshness checking

**Ownership and handover**

0/6

Creator-to-administrator handover

Capability grant boundaries

Organisational ownership records

Administrator succession drill

Application export and retirement

Reproducible complete demo installation

&#x20;Copy checklist

I've deliberately left the checklist unmarked rather than claim that particular acceptance criteria have already been satisfied. Several underlying capabilities exist or are being implemented, but the integrated demonstration needs to verify them.

# **The launch proposition**

I think we could ultimately introduce Backbar with something like this:

# An entire organisation's software, on one small server.

We built a sailing club.

It has boat bookings, equipment registers, volunteer rosters, training records, member directories, approval workflows, a handbook and its own website.

Every application is real. Every application was built with coding agents. Every application is conventional, independently owned software.

One small server runs the entire environment.

Authentication, encrypted secrets, deployment, security updates, offsite backups and recovery are handled by Backbar, an open-source infrastructure platform designed for people who don't have a platform engineering team.

You can explore the club without creating an account. Sign in as different members, make bookings, inspect permissions and watch the email arrive.

You can see the actual infrastructure, its resource usage, what it costs, when it was updated and whether its backups can be restored.

You can inspect the source code, reproduce the tests and build your own applications.

We are recording every infrastructure intervention, every recovery drill and every maintenance failure as part of an ongoing experiment in autonomous software operation.

Nothing depends on AI at runtime.

No per-user software subscriptions. No proprietary application runtime. No obligation to keep using Backbar.

**Don't take our word for it. Explore it. Reproduce it. Challenge it.**

backbar.run

That launch text assumes the corresponding demonstrations have been completed and verified; I'd only publish the claims that actually hold at launch.

# **What I think makes this exceptional**

Most demonstrations of AI-generated software prove that AI can write software.

Most demonstrations of deployment platforms prove that software can be deployed.

Most security dashboards prove that somebody has configured a collection of security tools.

Backbar's demonstration could prove something considerably more ambitious: that all these capabilities can coexist in a coherent, affordable, usable environment that remains operational without constant specialist attention.

And because the visitor can immediately use the applications, the technical engineering is not the only interesting thing about it.

The demo has something for everyone.

The non-technical visitor sees software they could use for their organisation. The developer sees an opportunity to create and publish applications. The systems administrator sees the infrastructure. The security researcher sees reproducible claims to challenge. The sceptic sees actual costs and failures.

**The demo should itself be Backbar's most impressive application — an application that continuously demonstrates the capabilities of the platform on which it runs.**

I would treat that as the organising principle for the next phase of the entire project.
