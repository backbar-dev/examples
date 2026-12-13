# Design directions for the demonstration

Versions 1 and 2 are below. Version 3, which replaces the four directions
with three after a second research pass, is in
[directions-3.md](directions-3.md).

The specification asks the reference apps to show "diverse visual design"
under one club brand. These four directions are brand pack proposals for the
South Bay Sailing Club demonstration. Each is a coherent pack that leans on
one family of published guidance, and each differs from the others in type,
density, corners and layout rhythm as well as colour. All four follow
[principles.md](principles.md) and derive their colours by the method in
[brand-pack-tokens.md](brand-pack-tokens.md).

They were built as throwaway local packs and rendered on the same four Gas
pages (a home page, a list, a form with errors and a table) and the same
Block page, in light and dark, at 1280 and 390 px in headless Chromium. The
comparison page with every picture is kept outside the repository, in the
session's scratch folder (`design-directions/index.html`), and can be
published as a private page on request. The pages' strings are drafts.

The templates cannot yet read some of the choices below (the body font,
density, and the masthead and button styles), so each rendered pack carried a
small stylesheet standing in for what the generator would write.

## The four directions

| | Public notice | Instrument | Clubhouse | Logbook |
|---|---|---|---|---|
| Leans on | GOV.UK and AgDS | IBM Carbon and Fluent 2 | Material 3 and Apple | Editorial print, with GOV.UK's form rules |
| Headings | Public Sans 700 | IBM Plex Sans, 400 for `h1`, 600 below | Figtree 800 | Source Serif 4, 500 to 600 |
| Body | Public Sans, 19 px (16 px on phones) | IBM Plex Sans, 16 px; tables 14 px; Plex Mono figures | Atkinson Hyperlegible Next, 17 px | Atkinson Hyperlegible Next, 17 px |
| Corners | 0 px | 2 to 4 px | 8, 16 and 28 px; pill buttons | 0 to 2 px |
| Density | Default, 48 px controls | Compact, 40 px controls, 40 px rows | Comfortable, 52 px controls | Default, 48 px controls |
| Masthead | Navy band with a blue rule | Dark shell, 48 px | Plain, a pill on the current page | Paper with a double rule |
| Primary button | Green, with a dark lip | Flat blue | Terracotta pill | Navy, square |
| Fields | Black 2 px edges; a red bar beside a field in error | Filled, with an edge along the bottom | Rounded, 52 px | 1 px edges on white |
| Tables | Ink rule under the headings | Grey heading row, mono figures | Plain rows | Small capitals in the headings, serif row names |
| Lists | Rows divided by rules | Tight rows | Alternating tinted rows | Rows under a heavy rule, serif titles |
| Seeds | `#16723f`, `#ffd60a`, `#1f5fa8`, `#b3261e`, `#14213d` | `#2457d6`, `#3fb6c8`, `#7c4dbd`, `#c2185b`, `#0e7c7b` | `#cf5a3c`, `#f2b84b`, `#2a8c8c`, `#5b6ee8`, `#8e5bb5` | `#1f2a44`, `#d5a72f`, `#b5302a`, `#2f6f62`, `#4a78a8`; paper `#f7f7f5` |
| Dark mode | Navy-grey page, pale blue links | Cool grey layers that lighten as they rise | A near-neutral page with terracotta tints | Night-watch navy with parchment text |
| Suits | Forms the public meets once: joining, incident reports, surveys | Roster, Register and Monitor | Bookings, Learning and Survey | Handbook, Portal and Directory |

### Public notice

A calm public-service style. Public Sans is the Australian Government's own
typeface in GOLD and AgDS, and GOV.UK's 19 px body, square corners, black
field edges and error summary are the most tested patterns there are for
forms that people meet once. The error summary is a bordered box above the
form, and each field in error carries a red bar beside it.

### Instrument

A crisp product style for people who work through tables all day. It follows
Carbon's productive type set and compact rows, Fluent's 4 px corners, and
Carbon's layering of dark surfaces. Fields are filled with an edge along the
bottom, as in Carbon, and figures are set in Plex Mono so that columns of
codes line up.

### Clubhouse

A warm, rounded style for members using their phones now and then. It takes
Material 3's tonal buttons, chips and containers and Apple's comfortable
targets, and it keeps the Gas shapes and highlighter on the home page, which
are the template's own character. Its dark mode is the hardest test of the
method: warm neutrals turn brown at low lightness, so the generator caps
their chroma, and the terracotta tints carry more chroma so that they read as
terracotta rather than mud.

### Logbook

An editorial style in the club's own shared colours, harbour navy and sail
white, for the club's public face. Rules replace boxes, a double rule sits
under the masthead like the border of a chart, table headings are small
capitals, and one word of a display heading is set in red italic instead of
the highlighter. The forms keep GOV.UK's error pattern.

## Contrast

The generator checked 27 text pairs (at 4.5:1) and 8 non-text pairs (at
3:1) for each pack in each mode. Each rendered page was then checked element
by element in Chromium, against the composited background: 288 text elements
per pack per mode on the app pages, and 57 on the Block page.

| Pack | Mode | Pairs passing | Lowest text pair | Ink on the page | Lowest non-text pair | Lowest rendered text | Rendered text below AA |
|---|---|---|---|---|---|---|---|
| Gas default, current | Light | Not checked as pairs | | | | 4.59 | 0 |
| Gas default, current | Dark | Not checked as pairs | | | | 5.23 | 0 |
| Gas default, fixed | Light | 35 of 35 | 4.63 (link on the main tint) | 15.7 (Lc 100) | 3.20 (edge on the page) | 5.21 | 0 |
| Gas default, fixed | Dark | 35 of 35 | 6.05 (muted on the main tint) | 14.7 (Lc 92) | 3.41 (edge on the surface) | 7.72 | 0 |
| Public notice | Light | 35 of 35 | 5.10 (muted on the main tint) | 15.7 (Lc 100) | 3.21 | 5.47 | 0 |
| Public notice | Dark | 35 of 35 | 5.62 (link on the main tint) | 14.8 (Lc 92) | 3.37 | 7.11 | 0 |
| Instrument | Light | 35 of 35 | 5.03 (muted on the second surface) | 14.9 (Lc 97) | 3.29 | 5.42 | 0 |
| Instrument | Dark | 35 of 35 | 6.19 (muted on the main tint) | 15.0 (Lc 92) | 3.49 | 7.63 | 0 |
| Clubhouse | Light | 35 of 35 | 4.73 (link on the main tint) | 15.7 (Lc 100) | 3.22 | 4.73 | 0 |
| Clubhouse | Dark | 35 of 35 | 6.02 (muted on the main tint) | 14.8 (Lc 92) | 3.40 | 6.05 | 0 |
| Logbook | Light | 35 of 35 | 5.04 (muted on the main tint) | 15.4 (Lc 99) | 3.14 | 5.37 | 0 |
| Logbook | Dark | 35 of 35 | 6.13 (muted on the main tint) | 14.7 (Lc 92) | 3.41 | 8.42 | 0 |

Every Block render passes as well: the lowest text pair is 5.21:1 in light and
6.56:1 in dark. No page scrolls sideways at 390 px. Two failures found on the
first render were fixed in the method rather than by hand: footer links took
the link colour on a navy footer (1:1), and Clubhouse's Cancel link reached
only 4.16:1 on its tinted panel, so the generator now solves the link colour
against the main tint too.

### The current and the fixed dark mode

The current Gas dark mode already passes AA on every element, so the
complaint that it is hard to read and muddy is not a failing ratio. The
measurements show where it comes from.

| Token | Current dark | OKLCH L, C, hue | Fixed dark | OKLCH L, C, hue |
|---|---|---|---|---|
| ground | `#0f1c21` | 0.22, 0.021, 224° | `#0e181b` | 0.20, 0.016, 218° |
| surface | `#202c31` | 0.28, 0.019, 225° | `#172125` | 0.24, 0.016, 224° |
| ink | `#eef7f6` | 0.97, 0.010, 189° | `#e0eaee` | 0.93, 0.012, 224° |
| primary | `#2a9d8f` | 0.63, 0.101, 183° | `#62cdbd` | 0.78, 0.102, 183° |
| highlight tint | `#3f4131` | 0.37, 0.026, 113° (seed 87°) | `#3a2f14` | 0.31, 0.045, 88° |
| accent 1 tint | `#41392f` | 0.35, 0.020, 73° (seed 58°) | `#412a19` | 0.31, 0.044, 57° |
| accent 2 | `#e76f51` | 0.68, 0.156, 35° | `#f59d87` | 0.78, 0.111, 35° |
| shadow | `#e9c46a` | the yellow highlight | `#010405` | near-black |

- The tints drift 15 to 26° in hue and keep almost no colour, which is the
  olive and brown. The fixed tints hold their hue to within a degree.
- Text on the primary fill rises from 5.23:1 (APCA Lc 42) to 9.39:1 (Lc 66),
  because the fill moves from a middle lightness to a light, soft tone.
- Muted text on the surface rises from 6.61:1 to 7.72:1, and is now held to
  at least 6:1 on every surface.
- The ink moves from 0.97 to 0.93 lightness, which takes the glare off long
  text without losing contrast (14.7:1).

## Decisions for the owner

1. **Adopt the OKLCH derivation for Gas's dark mode.** (A) Replace the sRGB
   mixing in `brand/palette.go` with the tone method and the checks in
   brand-pack-tokens.md, which changes every app's dark colours and slightly
   changes its light ones; (B) change dark mode only and leave light mode as
   it is; (C) keep the current generator.
2. **Version 2 of the pack contract.** (A) One set of token names for sites
   and apps, with type, corners, density and motion in the pack as proposed;
   (B) colours only, as now, with the new names; (C) leave the contract at
   version 1.
3. **The body font.** (A) A pack may choose the body font from a short
   vetted list (Atkinson Hyperlegible Next, Public Sans, IBM Plex Sans,
   Source Sans 3); (B) app body text stays Atkinson Hyperlegible Next for
   every pack.
4. **Which directions the demonstration uses.** (A) All four, each assigned
   to the apps it suits, to show range under one club; (B) one club pack
   (Logbook, in the club's shared colours) for every app, with per-app
   accents as the specification's palettes now give; (C) another mix.
5. **Muted text in dark mode.** (A) Hold it to 6:1, as proposed; (B) hold it
   to 4.5:1 only, as WCAG requires.

## Version 2: native patterns and a visual grammar

The owner asked for symbols, images and motion that convey information, a more native feel, and line, shape, colour and texture used deliberately and differently in each direction. Version 2 keeps each direction's identity and adds those. The rules are in [motion.md](motion.md), [symbols-and-images.md](symbols-and-images.md) and [ux-pass.md](ux-pass.md); this section gives each direction's grammar.

Every direction now shares the same native structure: a bottom tab bar on phones, a large title that hands over to a small title in the bar as the page scrolls, inset lists with a picture, two lines, a state and a chevron, sheets for short forms, a sticky primary action, an availability grid, gauges with limits, and progress tracks. They differ in how each part is drawn and in what each line, shape, colour and texture means.

### Public notice

| Element | What it is | What it tells the reader |
|---|---|---|
| Line | A heavy blue rule under the navy band | You are inside this club service, and the band above it is the club's. |
| Line | A 2 px ink rule above each group | A new topic starts here. |
| Line | A 5 px bar down the left of a row, amber or red | This record needs someone to act. |
| Shape | Square, solid blocks; nothing is rounded | A filled block is the current choice; there is no decoration to read past. |
| Colour | Colour only for state and for links | Green, amber and red always mean state; blue always means a link. |
| Texture | None: flat fills and plain bars | Nothing competes with a warning, so a warning is always the loudest thing on the page. |

### Instrument

| Element | What it is | What it tells the reader |
|---|---|---|
| Line | Line weight: 1 px rows, a 3 px bar for a row that needs action | The heavier the line, the more the row needs you. |
| Line | Tick marks every 15 days and a limit line | How far a boat is through its 60-day inspection cycle, and where the limit is. |
| Shape | Square markers and a 3 px edge on the current item | Where you are in the app. |
| Colour | Blue for actions, cyan for the current place, state colours only past a threshold | A colour change means a value has crossed a limit. |
| Type | Monospaced numerals in figures and gauges | Figures line up, so they can be compared down a column. |
| Texture | Diagonal hatching on booked and out-of-service sessions (the availability page) | This cannot be chosen. |

### Clubhouse

| Element | What it is | What it tells the reader |
|---|---|---|
| Colour | A soft colour field for each session: morning, afternoon, twilight | Which session a slot belongs to, read across every boat at once. |
| Shape | Filled pills | Anything in a pill can be tapped. |
| Shape | A dotted outline with no fill | Someone else has this; it is there for context only. |
| Shape | A dashed outline with a wrench | The boat is out of service. |
| Shape | A solid circle on the chosen day | The day being shown. |
| Line | Almost none: a soft pill marks the current section | Where you are, without a hard edge. |

### Logbook

| Element | What it is | What it tells the reader |
|---|---|---|
| Line | A double rule under the masthead, as at the top of a chart | The top of the page; everything below belongs to the club. |
| Texture | A faint chart grid behind the sessions table | This is a chart: read across for time and down for boats. |
| Texture | Cross-hatching, as for land on a chart | This boat cannot be used at any time today. |
| Line | A red underline beneath the chosen day | The day being shown; red marks the one thing in focus. |
| Type | Small capitals for column labels; serif for names | Labels are quiet, and the things themselves carry the voice. |
| Colour | Ink on paper, with brass only for now and red only for attention | When colour appears, it means something. |
### Version 2 checks and weight

Each direction was rendered on 15 views (14 pages and an open sheet) at 390
and 1280 px in light and dark, 240 views in all, and measured in Chromium.
No text fell below WCAG AA, no state, fact or navigation symbol fell below
3:1, no control was smaller than 44 px on a phone or 24 px on a desktop, and
no page scrolled sideways.

| Pack | Lowest text, light | Lowest text, dark | Lowest symbol, light | Lowest symbol, dark |
|---|---|---|---|---|
| Public notice | 5.18 | 6.83 | 4.25 | 7.23 |
| Instrument | 5.03 | 6.78 | 3.73 | 6.55 |
| Clubhouse | 5.05 | 5.90 | 3.88 | 6.05 |
| Logbook | 5.37 | 6.62 | 4.14 | 6.62 |

A page's CSS, symbols and script come to 45 to 47 KB (11 to 12 KB
compressed): the shared native layer is 28.9 KB, a pack's colour tokens about
3.6 KB and its choices 3.3 to 5.4 KB, the symbol sprite 8.9 KB and the
script 0.9 KB. Each page's HTML is about 4.7 KB. Fonts come to 26 KB (Public
notice), 54 KB (Clubhouse), 72 KB (Instrument) and 81 KB (Logbook), fetched
once and cached. Instrument's first render used 40 px controls on phones;
the pack now raises them to 44 px below 700 px wide.

### Decisions raised by version 2

6. **Native structure in Gas.** (A) Make the bottom tab bar, inset cells,
   sheets and the collapsing title the template's defaults; (B) offer them
   as optional elements beside the current ones.
7. **Undo or confirm.** (A) Undo for every reversible action, with a
   confirming sheet only where another person could act at once; (B) keep
   confirmation dialogs everywhere.
8. **Checking a field before the form is sent.** (A) Check format only (a
   date that cannot exist) when the reader leaves the field, and everything
   else on sending; (B) follow GOV.UK and check only on sending.
9. **Cross-document view transitions.** (A) Use them, accepting that
   Firefox and older Safari show a plain page change; (B) leave page changes
   plain everywhere.
10. **The demonstration's symbol set.** (A) Lucide, under its ISC licence,
    as one sprite per app; (B) another open set.
