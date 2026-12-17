# Shared design and testing contract

## Shared design contract

Read the [original design requirements](../docs/backbar-reference-applications-v0.3.md#3-shared-design-contract) and the [living demonstration’s visual identity](../docs/living-demo-spec-v0.4.md#13-visual-identity). Each app’s `DESIGN.md` quotes its original visual direction. Follow the pack choice below for colours. Passages marked `provisional:` are proposals.

## The active identity

provisional: every app shows the active persona's display name in its account navigation, with a role badge beside it. The badge reads Member, or the label of the app's privileged role the persona holds, such as Administrator or Reviewer. The badge is text, never colour alone, as section 3 requires. Section 10 asks for this: "Show the active identity on each app."

## The brand: Label

The owner assigned a pack by role on 7 December 2026. Linked names show where the implementation now differs. For an existing project, follow its own configuration.

Keep the club’s burgee and the fonts supplied by the pack. The approved Gas phone navigation labels are "Home", "Notes", "Administration", "Account" and "Close", with the accessible name "Sections".

| App | Role | Pack |
|---|---|---|
| Bookings | Members | `sailcloth` |
| Requests | Members | [`chartroom`](https://github.com/backbar-dev/requests/blob/main/brand/brand.yaml) (originally `sailcloth`) |
| Directory | Members | `sailcloth` |
| Learning | Members | `sailcloth` |
| Survey | Members, who answer it | `sailcloth` |
| Portal | Visitors and members | `sailcloth` |
| Demo mailbox | Visitors, acting as members | `sailcloth` |
| Handbook (a static site, through Block) | Visitors and members | `sailcloth` |
| Register | Officers, who keep the equipment and its loans | `chartroom` |
| Roster | Staff and officers | `chartroom` |
| Approvals | The committee | `chartroom` |
| Monitor | Operators | [`helm`](https://github.com/backbar-dev/monitor/blob/main/brand/brand.yaml) (originally `datasheet`) |

Keep `harbour-glass` for the demonstration. The pack supplies the colours. Use the brief for the page structure, density, type hierarchy and the information each person needs.

### Apply a pack

Use [Label’s instructions](https://github.com/backbar-dev/label#naming-a-pack) and the project’s pinned version of `github.com/backbar-dev/label`.

- In Gas, set `pack.name`, `pack.module` and `pack.version` in `brand/brand.yaml`. Run `make pack` and `make generate`. Check `brand/pack/SOURCE` against the choice before inspecting the page.
- For Handbook in Block, use `brand.name: sailcloth` and `brand.module: github.com/backbar-dev/label` in `site.yaml` with the version in `go.mod`. Run `make access`, `make brands` and `make check`.

### Choose a layout for the task

Label’s working examples on `main` illustrate different starting points. Check which files your version contains.

- For finding and changing a record, try [live search, edit and return](https://github.com/backbar-dev/label/tree/main/examples/records).
- For inspecting a work before deciding, see [the Atlas collection](https://github.com/backbar-dev/label/tree/main/examples/collection).
- For comparing measurements, see [the Helm readings](https://github.com/backbar-dev/label/tree/main/examples/readings).

Use the [task review](https://github.com/backbar-dev/label/blob/main/design-docs/task-review.md) with the app’s own data. Try a narrow screen, a short window and a long page. Check that opening details leaves the list steady and that the keyboard reaches each field and footer link. Pin navigation only where it leaves room for the task.

### Original proposals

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

See [section 5 of the original specification](../docs/backbar-reference-applications-v0.3.md#5-access-matrix-and-testing-contract) for the complete testing contract and Bookings example. Each app’s `ACCEPTANCE.md` links to its own matrix. [Requests](../requests/ACCESS-MATRIX.md) records the change from the original workspace model to a shared set of fictional records.

## How the matrix is kept

provisional: an app's ACCESS-MATRIX.md records the people and actions
from the brief. For an implemented app, link to its current table and
executable tests. See [Requests](../requests/ACCESS-MATRIX.md). When
building from a table here, map it to the app's routes and roles in
`design-docs/access-matrix.md`. The Circuit mutation run
(`kitmutate -ops`) checks whether the tests notice a missing check.
