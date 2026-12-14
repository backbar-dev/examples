# Shared design and testing contract

provisional: Implementation update: read [current implementation guidance](current-implementation.md) before using the older API spellings or design assignments below. The quoted requirements remain unchanged.

The owner's text below is copied from the specification, v0.3, sections 3 and 5, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Shared design contract

Use the same club logo, account navigation, accessible focus/error patterns and local font assets. Permit application-specific typography, accents, density, navigation, layout and interactions. Colour is never the only status indicator. Target WCAG 2.2 AA, responsive mobile and desktop views, keyboard navigation and meaningful labels; verify rather than claim conformance. Use semantic HTML, progressive enhancement, htmx/Alpine where useful, no external frontend services. Include useful empty, error, loading and confirmation states. Avoid generic dashboard cards where a calendar, document, conversation or catalogue is more appropriate.

Each brief below specifies member and administrator experiences. An administrator means an app-scoped role, unless otherwise stated. All permissions must be enforced server-side, including direct HTTP requests, exports and background tasks; hiding controls is not authorisation.

## The active identity

provisional: every app shows the active persona's display name in its account navigation, with a role badge beside it. The badge reads Member, or the label of the app's privileged role the persona holds, such as Administrator or Reviewer. The badge is text, never colour alone, as section 3 requires. Section 10 asks for this: "Show the active identity on each app."

## The brand: Label

The club's burgee logo and its Label pack are not published yet. Until they are, each app shows the club's name, "South Bay Sailing Club", as a text wordmark in its own heading font, with no logo image, and leaves `pack.name` empty in `brand/brand.yaml`. No app draws or downloads a substitute logo. [organisation.md](organisation.md) describes the burgee for when it is drawn.

Decided by the owner on 7 December 2026: each app names the Label pack for its role. The packs are published in `github.com/uppertoe/vps-site-brands`, release `v0.3.0`, with the club's burgee as their logo, so an app on a pack shows the burgee rather than a text wordmark. Each app sets `pack.name` in `brand/brand.yaml` to its pack, `pack.module` to `github.com/uppertoe/vps-site-brands` and `pack.version` to `v0.3.0`, then runs `make pack` and `make generate`. A pack brings dark mode, the pack's faces, corners and material, and the native structure: the tab bar and account sheet read "Home", "Notes", "Administration", "Account" and "Close", and the tab bar's accessible name is "Sections", exactly as the owner approved them.

| App | Role | `pack.name` |
|---|---|---|
| Bookings | Members | `sailcloth` |
| Requests | Members | `sailcloth` |
| Directory | Members | `sailcloth` |
| Learning | Members | `sailcloth` |
| Survey | Members, who answer it | `sailcloth` |
| Portal | Visitors and members | `sailcloth` |
| Demo mailbox | Visitors, acting as members | `sailcloth` |
| Handbook (a static site, through Block) | Visitors and members | `sailcloth` |
| Register | Officers, who keep the equipment and its loans | `chartroom` |
| Roster | Staff and officers | `chartroom` |
| Approvals | The committee | `chartroom` |
| Monitor | Operators | `datasheet` |

Handbook, a static site, names its pack in `site.yaml` as `brand.name: sailcloth` with `brand.module: github.com/uppertoe/vps-site-brands`, then runs `make access` and `make brands`; Block reads a version 2 pack from uppertoe/vps-static-site-template#16 onwards.

`harbour-glass` is for the demonstration only and no app is given it. A pack's colours replace the app's own palette, so the colours in each app's visual direction no longer reach the app; the rest of each visual direction (layout, density, typography choices within the pack, and the app's content) still applies.

provisional: Register serves members as well as officers, and Approvals serves members who submit proposals as well as the committee. Each is given the pack of the people who use it most, the officers and the committee, because an app takes one pack.

provisional: an app that leaves `pack.name` empty uses its own palette instead. `brand.yaml` takes five colours, and each visual direction gives three. Each app's palette is its three colours, followed by two the whole club shares, harbour navy `#1F2A44` and sail white `#F7F7F5`, so that the apps read as one club. Write the palette in quotes, because YAML reads an unquoted `#` as the start of a comment:

| App | `palette:` in `brand/brand.yaml` |
|---|---|
| Approvals | `"#743648 #BA8792 #F2E8EB #1F2A44 #F7F7F5"` |
| Bookings | `"#234D43 #729C8B #E5EEE8 #1F2A44 #F7F7F5"` |
| Directory | `"#984F3B #D8A18B #F3E8DB #1F2A44 #F7F7F5"` |
| Learning | `"#20354D #D5A72F #FBFAF6 #1F2A44 #F7F7F5"` |
| Monitor (operational and security evidence) | `"#14212B #2A3B49 #1F2A44 #F7F7F5 #3FB6C8"` |
| Portal | `"#202A30 #60717A #E7EBED #1F2A44 #F7F7F5"` |
| Register | `"#292E34 #D97736 #F7F7F5 #1F2A44 #E7EBED"` |
| Requests | `"#624497 #A998CC #F0ECF7 #1F2A44 #F7F7F5"` |
| Roster | `"#254F9B #7299D5 #E9EFFA #1F2A44 #F7F7F5"` |
| Survey | `"#007F86 #75BFC0 #E5F4F3 #1F2A44 #F7F7F5"` |

provisional: Monitor's direction gives two colours and a cyan signal, so its fifth colour is a cyan, `#3FB6C8`. Register's direction already includes sail white, so its fifth colour is the slate `#E7EBED`. Handbook is a static site and Demo mailbox gives no colours, so neither is listed. Each app keeps `lead: 1`. `make generate` darkens or lightens any colour that would leave text unreadable, and says which it changed.

## Access matrix and testing contract

Each application maintains an explicit access matrix in its specification and executable integration tests using actual router, middleware and SQLite. Include anonymous visitor, member A, member B, app admin, unrelated authenticated user and any special role. Test negative and direct endpoint cases, not just visible controls. Example for Bookings:

| Action | Anonymous | Member A | Member B | Booking admin |
|---|---|---|---|---|
| View availability | Deny | Allow | Allow | Allow |
| Create own reservation | Deny | Allow | Allow | Allow |
| Read A's private details | Deny | Allow | Deny | Allow |
| Cancel A's reservation | Deny | Allow | Deny | Allow |
| Configure resources | Deny | Deny | Deny | Allow |
| View utilisation report | Deny | Deny | Deny | Allow |

Test cross-workspace isolation separately: even a demo administrator in workspace B must not access workspace A's private records, administrative overlays or mailbox. Explicitly approved public projections are the only exception. Include applicable ownership mutation tests, CSRF, unsafe redirects, rate limiting, file handling, export restrictions and validation. CI should exercise real gateway authentication as well as isolated handler tests. Never log OTPs or session tokens. Require reproducible seed data and reset tests.

## How the matrix is kept

provisional: each app's ACCESS-MATRIX.md uses the kit's Markdown format, so the same file is the table the owner approves and the input the app's tests run (`testkit.Run`). The app copies it to `design-docs/access-matrix.md` in its own repository. The kit's mutation run (`kitmutate -ops`) then proves that the matrix would notice a missing check, including the workspace condition.
