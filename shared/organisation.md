# The organisation

The owner's text below is copied from the specification, v0.3, section 1, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## The fictional club

Use a fictional South Bay Sailing Club, with synthetic members, boats, equipment, courses and committee records. The club setting gives the applications a coherent reason to exist without restricting their applicability to other organisations. Each dynamic application is independently buildable and deployable using Gas (the dynamic application template) and Circuit; Handbook uses Block (the static website template). Label supplies the common organisational brand, not a compulsory page layout.

## Permanent fixtures

The retention policy in section 10 treats the club's own fixtures as permanent:

| Population or data | Policy |
|---|---|
| Fictional club fixtures and members | Permanent, versioned seed baseline |

## The club as the seed baseline

On 2026-12-06 the owner asked for the seed content to describe a credible club rather than filler. Everything below is invented. The club, its foreshore, its people and its boats do not exist, and any resemblance of a name to a real person or place is accidental. Every address is at `club.example.invalid`, and visitor personas use `demo.example.invalid`.

This page is the source for every app's seed fixtures. Each app draws the same members, boats, rooms and events from it, so a visitor meets the same club in every app. Once the first app needs machine-readable fixtures, they will be generated from this page into `shared/fixtures/`, and this page will remain the version people read.

### History

The South Bay Sailing Club began in 1953, when eleven families who kept dinghies on the beach at Brannock Point agreed to share a shed, a starting gun and a rule book. The shed was a former boatbuilder's store. The club bought it outright in 1961 with the proceeds of a decade of raffles. It is still the clubhouse, although the club relaid the floor after the 1974 storm tide and added the training room in 1998.

For its first forty years the club raced on Saturday afternoons and did little else. In the 1990s, falling junior numbers led the committee to start a learn-to-sail programme, which now brings in most new members. A rescue boat replaced the volunteer with binoculars in 1987. The club added a second in 2011, after a near miss during a southerly change, and its present safety rules date from the review that followed.

The club has about 240 members today. Volunteers run it. It owns a training fleet and a small number of club boats, and hires its clubroom to the community on weekdays. Its income comes from subscriptions, course fees and room hire, and its largest annual cost is insurance.

### Where the club is

The club keeps local time in `Australia/Melbourne`, by the owner's decision of 2026-12-07. Every app shows times in that zone.


The clubhouse stands on the foreshore at Brannock Point, at the southern end of the bay. Boats launch from a concrete ramp into a sheltered reach that suits beginners in a morning breeze. The racing area lies beyond the point, where the afternoon sea breeze fills in from the south-east. Members' boats sit on racks and trailers in the boat compound, and the club's own boats are kept in a locked shed beside the ramp.

### The committee

The members elect the committee at the annual general meeting in July. The committee meets on the first Tuesday of each month.

| Role | Member | What the role looks after |
|---|---|---|
| Commodore | Tamsin Feraday | Chairs the committee and speaks for the club |
| Vice Commodore | Owen Barraclough | Racing, the sailing programme and the race officers |
| Rear Commodore | Priya Halloran | The clubhouse, the boat compound and working bees |
| Secretary | Joss Whitcombe | Minutes, correspondence and the register of members |
| Treasurer | Ines Marchetti | The budget, subscriptions and expenditure proposals |
| Principal Instructor | Dev Arkwright | Courses, instructors and training records |
| Equipment Officer | Hollis Tran | The club's boats and equipment, inspections and repairs |
| Safety Officer | Ruth Calloway | Rescue boats, the safety rules and incident reports |
| Juniors Coordinator | Benedict Oyelaran | The junior squad and its parents' roster |
| Social Convenor | Saoirse Pemberton | Events, the clubroom calendar and the galley |

### Members

Membership falls into five categories, each with its own subscription and privileges.

| Category | Who it is for | Privileges |
|---|---|---|
| Senior | Adults who sail | May book club boats once assessed, and vote at general meetings |
| Family | Two adults and their children under 18 | One membership, with each person listed |
| Junior | Sailors under 18 not on a family membership | Needs a parent or guardian named on the record |
| Crew | Adults who crew on other members' boats | May not book club boats as skipper |
| Social | Friends of the club who do not sail | May use the clubroom and attend events |

Besides the committee, the baseline holds about twenty further members with ordinary lives in the club. Among them are race officers, instructors, parents on the juniors' roster, a few who sail only in the twilight races, and two life members who joined in the 1960s. Each member chose how visible their profile is, so the Directory shows a mix of full profiles, partial ones and none.

### Interest groups

The Directory's interest groups are Racing, Cruising, Juniors' parents, Instructors, Race management, Boat maintenance and the Galley crew.

### The sailing season

The season runs from October to April. Winter is kept for maintenance, training ashore and committee work.

| When | Event | Apps that show it |
|---|---|---|
| First Saturday in October | Opening day, with the sail-past | Handbook, Portal |
| Saturdays, October to April | Club racing, two races from 1.30 pm | Roster, Bookings |
| Wednesday evenings, November to March | The twilight series, one race and a barbecue | Roster, Survey |
| Sunday mornings in school term | Learn to Sail, levels 1 and 2 | Learning, Bookings |
| Saturday mornings | Junior squad training | Learning, Roster |
| Late January | The Brannock Point Regatta, a weekend open to visiting clubs | Handbook, Roster, Bookings |
| March | The long-distance race around the bay's two marks and back | Handbook |
| End of April | Closing day and prize-giving | Handbook, Survey |
| May | The end-of-season survey | Survey |
| First Sunday of each winter month | Working bees | Roster, Requests |
| July | The annual general meeting | Handbook, Approvals |
| August | The instructors' refresher and a first-aid course | Learning |
| September | The pre-season inspection of every club boat | Register |

### Duties

Every senior member does two duties a season, which the Roster app allocates. The duties are Race Officer, Assistant Race Officer, rescue boat driver, rescue boat crew, shore marshal and galley. A rescue boat driver must hold the club's powerboat assessment, which is recorded in the Learning app.

### Courses

| Course | Length | Places | Prerequisite |
|---|---|---|---|
| Learn to Sail, level 1 | Four Sunday mornings | 8 | None |
| Learn to Sail, level 2 | Four Sunday mornings | 8 | Level 1 |
| Start Racing | Three Saturday mornings | 6 | Level 2 |
| Powerboat assessment | One day | 4 | Senior membership |
| Race management | One evening and one race day | 10 | Senior membership |
| First-aid refresher | One day | 12 | None |

The certificates the Learning app issues are illustrative and are not real qualifications, as its brief says.

### Equipment catalogue

The Register app's identifiers take the form `SBSC-<category>-<number>`.

| Identifier | Item | Category | Location | Condition | Notes |
|---|---|---|---|---|---|
| `SBSC-DGY-001` to `SBSC-DGY-006` | Single-handed training dinghies | Dinghy | Boat shed, racks 1 to 6 | Good, except one with a soft spot in the foredeck | Bookable by assessed members |
| `SBSC-DGY-011` to `SBSC-DGY-014` | Two-person training dinghies | Dinghy | Boat shed, racks 7 to 10 | Good | Used for Learn to Sail on Sundays |
| `SBSC-KEL-001` | The keelboat *Southerly* | Keelboat | Mooring 3 | Fair, and due for antifouling | Skippers need the keelboat endorsement |
| `SBSC-RIB-001` | The rescue boat *Sandbar* | Rescue boat | Ramp trailer A | Good | Engine serviced each September |
| `SBSC-RIB-002` | The rescue boat *Ebb* | Rescue boat | Ramp trailer B | Good | The boat bought in 2011 |
| `SBSC-SAI-001` to `SBSC-SAI-010` | Training sails | Sail | Sail loft | Mixed, with two retired this season | Issued with each dinghy |
| `SBSC-LIF-001` to `SBSC-LIF-040` | Buoyancy aids in four sizes | Safety | Changing room | Inspected each September | Lent free to course participants |
| `SBSC-RAD-001` to `SBSC-RAD-004` | Handheld marine radios | Safety | Race box | Good | Signed out to the Race Officer and rescue crews |
| `SBSC-MRK-001` to `SBSC-MRK-006` | Inflatable racing marks | Race equipment | Race box | One leaking | Laid for each Saturday race |
| `SBSC-TRL-001` to `SBSC-TRL-003` | Launching trolleys | Shore | Ramp | One with a seized wheel | Not bookable |

### Rooms and other bookable resources

| Resource | Capacity | Notes |
|---|---|---|
| Clubroom | 60 seated | Hired to the community on weekdays, and kept for members' events at weekends |
| Training room | 16 | Used for courses ashore and committee meetings |
| Galley | Booked with the clubroom only | Not bookable on its own |
| The club's dinghies and keelboat | One crew each | Members book them by the half-day |

### Matters before the committee

The Approvals and Requests apps start with a realistic backlog, so the demonstration has something to show before a visitor adds anything.

- The Treasurer has a proposal to replace the two retired training sails, with two quotes attached.
- The Equipment Officer has a request to repair the seized wheel on trolley `SBSC-TRL-003`.
- A member has reported the soft spot in a training dinghy's foredeck, which awaits inspection.
- A proposal to buy a defibrillator for the clubhouse was deferred at the last meeting, pending a grant.
- A junior's parent has asked about the squad's plan for wet weather.

### Brand

Label supplies the club's logo and shared brand. The logo is a simple two-coloured burgee. Each app keeps its own accents, as section 3 sets out.
