# Design review, December 2026

This review looks at the look and feel of everything Backbar shows to a
reader: the backbar.run site, Monitor, the app template's starter, the three
clean-room apps built from the template (Requests, Register and Bookings) and
the static-site template. The aim is to find what makes the pages look
machine-made, to measure the spacing, type and contrast, and to return the
fixes to the templates so that every later app and site starts from them.

Every page was opened in Chromium at 1280 and 390 px wide, in light and dark,
and measured by a script (`design-review-2026-12/audit.py`) that records the
computed spacing, font sizes, corner radii, text contrast against WCAG 2.2 AA,
line length, table widths and numerals. In all, 148 page views were measured
on the code as it stood on 7 December 2026: backbar-website e2ffa95, Monitor
fa79180, vps-app-template 9724dc2, cleanroom3 ca7eaab, cleanroom4 3fba98a,
cleanroom5 4d88524 and vps-static-site-template 42b6cb2. The clean-room apps
were run read-only, with their databases copied elsewhere and seeded with a
few records through their own forms.

The fixes are in two pull requests, both held as drafts until the owner has
seen the screenshots: uppertoe/vps-app-template#39 and
uppertoe/vps-static-site-template#15.

## The ten findings that matter most

| # | Finding | Evidence | Belongs to |
|---|---|---|---|
| 1 | There is no spacing or type scale. Each surface uses 25 to 29 distinct spacing values, 13 to 26 font sizes and 8 to 10 corner radii. | The measurements below | Platform: both templates |
| 2 | Every app page opens with a 72 px display heading and a highlighted word, so on a list or table page the content starts below the fold. Register's catalogue table begins 740 px down a 900 px screen. | `register-catalogue-1280.png`, `monitor-overview-1280-light.png` | Platform: Gas |
| 3 | Badges are used for every state, so they lose their meaning. Register shows 148 badges on its catalogue (two on every row) and Bookings 16 on its resources page. The neutral badge is an outlined pill that reads as a button, and Monitor's "Not yet checked" pill wraps onto two lines. | `register-catalogue-1280.png`, `requests-inbox-1280.png`, `monitor-overview-1280-light.png` | Platform (no plain status element), then each app |
| 4 | Coloured rules along the top of items. The backbar.run home page has 14 of them; every Block card has one; the starter's notes list gives each note its own colour, a 4 px rule and a 01, 02 marker, although the notes are not a sequence. | `backbar-home-1280.png`, `starter-notes-1280.png` | Platform: both templates |
| 5 | Content is boxed inside boxes. The backbar.run home page puts count cells inside check cards inside a panel, three levels deep. Block sets each page on a white sheet with a border and a shadow, with a tinted box inside it. Requests draws each inbox row as a card with an accent edge. | `backbar-home-1280.png`, `block-starter-page-1280.png`, `requests-inbox-1280.png` | Mixed: Block's sheet is platform; the rest are the apps' own |
| 6 | The facts about a record have no element, so every app wrote its own. Requests, Register, Bookings and Monitor each define a different `.facts`. | The apps' `app.css` files | Platform: Gas |
| 7 | Tables are uneven. Register's figures use proportional numerals in 76 cells, a row-header cell took the column heading's heavy ink rule (Monitor's checks table), zebra stripes run into unpadded first cells, and three apps re-declare `.table-wrap`. | `monitor-overview-1280-light.png`, `register-catalogue-1280.png` | Platform: Gas |
| 8 | The menu breaks words at desktop width. Bookings at 1280 px shows "Boats and / rooms", "Sign / out" and the email address broken as "example.or / g". | `bookings-boats-and-rooms-1280.png` | Platform: Gas |
| 9 | Block's focus ring fails WCAG 2.2 SC 1.4.11. The ring is the brand highlight alone, at 1.96:1 against a white page, and the search field's edge is 1.35:1 against the page. | `block-starter-page-1280.png` | Platform: Block |
| 10 | Lines run too long. Bookings' resource administration runs to 155 characters a line, Monitor's method page has a median of 112 and its apps page 158, and the backbar.run home page 94. | `bookings-admin-resources-1280.png` | Platform (a measure), then each app |

## The generated tells, one by one

| Tell | Where it appears | What the PRs do |
|---|---|---|
| Coloured top borders on every card | Block cards; the backbar.run home page (14); the starter's notes | Removed. A section's colour is a swatch beside the title, as in Block's menu. Notes are plain rows. |
| Equal-weight card grids | The backbar.run home page's four Start, Explore, Operate and Reference cards; Monitor's eight figure cards | Left in the templates, where peer sections do have equal weight. Noted for the site and Monitor below. |
| Badges everywhere | Register (148), Bookings (16), Requests, Monitor | A `status` element (the word and a dot) for columns of states; badges are kept for roles and for the one state at the head of a record. The browser check warns above twelve. |
| Default rounded rectangles | Ten radii on the starter, from 12 to 24 px, plus 999 px pills | Three radii: 6, 12 and 18 px. Labels are square-cornered, so they never resemble buttons. |
| Inconsistent spacing steps | 25 to 29 values on every surface | Eight steps, 4 to 64 px, as custom properties in both templates |
| Weak typographic hierarchy | h3 at 17.6 px beside 17 px body text; a 72 px h1 on every page | h1 40 px (display only on home and error pages), h2 24 px, h3 20 px, body 17 px |
| Over-boxed content | See finding 5 | Cards lose the ink border and Block's shadow; DESIGN.md forbids a card inside a card |
| Generic icon use | Little: icons sit inside buttons and messages, and Monitor's figure icons label real quantities | No change |
| Tables that overflow | None at 390 px: every table scrolls inside its wrapper and no page scrolls sideways | The browser check warns when a table sits outside `table-wrap` |
| Pills used as status | Every app | `status` and square-cornered badges |
| Unbalanced line lengths | See finding 10 | A 68-character measure on paragraphs, list items and definitions inside the page |
| Poor vertical rhythm | Sections 32 px apart and headings equally far from what precedes and follows them | Sections 48 px apart; a heading sits closer to its own section |
| Numbers on things that are not a sequence | The starter's notes (01, 02, 03) | Numbered markers only with `notes--numbered` |
| Middle-dot meta strings | The backbar.run home page's links under the live strip | Noted for the site |

## Spacing

Neither template has a scale. The script counted every non-zero margin,
padding and gap on the rendered pages at 1280 px in light mode.

| Surface | Distinct spacing values | The values |
|---|---|---|
| backbar.run | 25 | 1, 2, 3, 4, 6, 8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 26, 28, 32, 36, 40, 44, 48, 56, 64, 80 |
| Monitor | 25 | 1.5, 2.5, 4, 5, 5.5, 6.5, 8, 9.5, 12, 13, 14.5, 16, 17, 18.5, 19, 20, 24, 25.5, 28, 32, 36, 40, 43, 51, 56 |
| Gas starter | 29 | As Monitor, with 7, 9 and 11 |
| Requests, Register, Bookings | 26, 28, 27 | As the starter, plus each app's own |
| Block starter | 25 | 1 to 80, in steps of 1 to 16 |

The odd values (6.5, 9.5, 25.5, 43, 51) come from `em` and `vw` values set
against a 17 px body. After the pass, both templates take every margin,
padding and gap from eight steps (4, 8, 12, 16, 24, 32, 48 and 64 px) under
the same names, `--space-1` to `--space-8`, and the page gutter is
`clamp(--space-4, 4vw, --space-8)`.

## Typography

| Surface | Distinct font sizes | Notes |
|---|---|---|
| backbar.run | 26 | Includes the Hextra theme's 12.5, 13.6 and 14.7 px |
| Monitor | 15 | h1 72 px; figures 25.6 and 22.4 px; body 17 px |
| Gas starter | 16 | h1 72 px; h2 21.6 px; h3 17.6 px; body 17 px |
| Block starter | 16 | h1 40 or 48 px; h2 28 px; h3 22 px; body 18 px |

Atkinson Hyperlegible Next for body text is a good choice and stays. Unbounded
for headings gives the apps their character and stays, but at 72 px on every
page it crowds out the content. The new type steps are 13, 15, 17 (18 on a
site), 20, 24, 30 to 40 and 40 to 72 px. Weights are 400 for text, 700 for
labels and table headings, and 800 for the `h1`.

Tabular numerals were used only where an app asked for them. Register's
catalogue had 76 cells of figures in proportional numerals, and Bookings'
calendar 14. Both templates now set tabular numerals on every table and on the
facts grid.

Line length is now capped at 68 characters for paragraphs, list items and
definitions inside the page, in both templates.

## Hierarchy and density by page type

| Page type | What the starter and apps do now | What DESIGN.md now asks for |
|---|---|---|
| Landing | Display h1, lede, one primary button and the shapes: good | Unchanged; the display size stays here |
| List | Display h1, then cards with accent edges (Requests) or rows with a coloured rule (starter) | Working h1, then search or tabs, then rows divided by rules |
| Table | Display h1 and a tinted search panel before the table, with two badges per row (Register) | Working h1, a one-line lede, the table, states as `status` |
| Record | Facts in tinted tiles, each app's own design | The `facts` grid: the same cells in the same order, a missing fact shown as missing |
| Form | One tinted panel holding the form: good | Unchanged |

## Colour and contrast

Text contrast was measured for every element with text of its own, against
the composited background, on all 148 views. No text failed WCAG 2.2 AA in
light or dark on any surface. The lowest pair was 4.59:1, white on the
starter's lead colour, which the palette generator has deliberately darkened
until it passes; muted text measured 5.3:1 or more. The generator's guarantee
is working and should be kept.

Non-text contrast (SC 1.4.11, 3:1) was measured by hand for the controls.

| Pair | Ratio | Result |
|---|---|---|
| Block focus ring (highlight `#e0b341`) on white | 1.96:1 | Fails. Fixed in Block PR #15: ink inside the highlight. |
| Block focus ring on the header band | 3.50:1 | Passes |
| Block search field edge (`#d9dee4`) on white | 1.35:1 | Fails. Fixed: the muted colour, 5.58:1. |
| Gas focus ring (ink outline) on white | 10.08:1 | Passes |
| Gas field edge (2 px ink) | 10.08:1 | Passes |
| Gas link underline (highlight) on white | 1.67:1 | Not required: the underline itself identifies the link, and link text is body colour |

The backbar.run site and every Block site are light only, while the apps
follow the device. The neutral pack already carries dark colours that the
layout does not use. That is a decision for the owner, set out below.

## What is already good, and stays

- The palette generator guarantees 4.5:1 for every text pair in both modes.
- No page on any surface scrolls sideways at 390 px; every wide table scrolls
  inside its wrapper, and the browser check already fails a page that does.
- Every control is at least 44 px high, and the Gas focus ring passes
  everywhere.
- Reduced motion is respected on every surface, and the motion that remains is
  brief and answers what the reader did.
- The apps have a character of their own: the highlighter, the primary
  button's hard shadow and the shapes are distinctive and not a generic kit.
  The pass keeps all three and spends them in one place a page.
- Monitor's grid of figures with a dashed cell for a figure not yet measured
  is exactly the owner's rule for facts, and became the model for `facts`.
- Block's In short box, section swatches and access labels in words are
  clear, and the menu never lists another section's pages.
- The backbar.run live strip states plainly whether its figures are loading,
  current, old or unavailable.

## Findings for one app or site

These belong to the app or site, not to the templates, and are left for each
one's own session.

| Where | Finding | Suggestion |
|---|---|---|
| backbar.run home | Four equal cards with coloured top rules, then a panel holding six check cards that each hold six count cells, three levels of boxes; links joined by middle dots | Set the checks as one table like Monitor's, and the four sections as a plain list of links with their descriptions |
| backbar.run home | The hero's 72 px bar above the title adds an accent without meaning | Remove it, or let it carry the brand line only |
| Monitor | The h1 runs to two lines at 72 px; the "Not yet checked" pill wraps; the method page runs to 112 characters a line | Adopt the template's working h1, `status` and measure when the dark theme work has landed |
| Requests | Each inbox row is a card with an accent edge, and the signed-in line sits above the h1 | Rows divided by rules; the signed-in line in the menu |
| Register | Two badges on every catalogue row, and a tinted search panel before the table | `status` for condition and availability; a compact search row |
| Bookings | Five menu links, the signed-in block and Sign out do not fit the masthead at 1280 px; every free slot is its own bordered box; admin resources run to 155 characters a line | The template's wrapping menu, or fewer links; free slots as a plain list of times; the measure |

Monitor was not edited, because its dark theme is being added in another
session.

## Returned to the foundations

| Change | Gas (vps-app-template#39) | Block (vps-static-site-template#15) |
|---|---|---|
| The scale as custom properties | Yes | Yes, the same names and steps; body 18 px |
| Hierarchy: display h1 only on landing pages | Yes | Already so |
| No coloured top rules; colour means something | Notes list | Cards |
| Status as text | New `status`; square badges | Square access labels |
| Facts grid | New `facts` | Already has In short; alignment fixed |
| Tables | Tabular numerals, row headers, optional stripes | Tabular numerals |
| Measure | 68 characters | 68 characters |
| Less boxing | Cards take a rule-coloured border | No shadow on cards or the page sheet |
| Accessibility | Unchanged, and re-measured | Focus ring and search field fixed |
| Rules for authors and agents | DESIGN.md: the scale, page types, seven rules | The Handbook design doc: the scale and the rules |
| Cheap automated checks | Browser check warnings: broken menu links, more than twelve badges, lines over about 85 characters, not exactly one h1, a table outside its wrapper | None added; the existing browser tests pass |

The browser check only warns, in keeping with the rule that design choices are
documented and never gated. Run against the clean-room apps, it flags the 148
badges in Register, the broken menu links and the 155-character lines in
Bookings, and nothing on the starter.

Further kitlint rules were considered and set aside for now. A template rule
could flag `style=` (already refused) and a `badge` inside a `{{range}}` over
table rows, but the browser check catches the result more reliably than a
pattern over the template source.

## The brand packs

The scale does not belong in a brand pack: spacing, type steps and the measure
are the same for every organisation, so they live in the templates. Two
tokens may belong in the pack later, and are proposed here rather than built.

- `--brand-edge`, a colour for the edges of fields and other controls that
  reaches 3:1 against the page. Block now uses `--brand-muted`, which passes
  but is darker than some brands would choose.
- `--brand-corner`, a single radius from which the three radii are derived,
  for an organisation whose identity is square-cornered.

## Decisions for the owner

The pull requests are built on option A in each case.

1. **The size of an app's h1.** (A) display size on home and error pages
   only; (B) display size everywhere, capped at 52 px; (C) 72 px on every page,
   as before.
2. **Numbered list markers in apps.** (A) plain rows, with numbered markers
   only for sequences; (B) numbered markers by default, as before.
3. **Card borders in apps.** (A) 2 px in the rule colour, which is quieter;
   (B) 2 px ink, as before, which matches the fields and buttons.
4. **Block's page sheet.** (A) the white sheet with a border and no shadow;
   (B) no sheet, the page set directly on the background; (C) as before.
5. **Dark mode for sites.** (A) sites stay light; (B) a site follows the
   device when its pack ships dark colours, as the apps do.
6. **The section colour on Block cards.** (A) a swatch beside the title, as in
   the menu; (B) a coloured rule down the left edge.

The only new strings are two headings on the development-only `/elements`
page, "Status and badges" and "Facts", which are built from the page's
existing made-up content and need the owner's yes.

## Evidence

The screenshots named above are in `design-review-2026-12/`, cropped to the
part of the page each finding concerns, with three after-images
(`after-starter-notes-1280.png`, `after-block-starter-home-1280.png` and
`after-block-focus-ring.png`). The full before-and-after pairs for the two
starters are on the `design/screenshots-2026-12` branch of each template
repository and are shown in each pull request.
