# Design directions, version 3

Version 4, which removes the pills, audits the LLM look and adds Datasheet,
is in [directions-4.md](directions-4.md).

The owner liked version 2's motion and found the rest too close to a
government website: generic, boxed, with a cheap rounded badge. Version 3
starts from a research pass on how admired design languages achieve cohesion
([research-2.md](research-2.md)), audits version 2 against it, and replaces
the four directions with three. Each is one material, built on the same shared
layer, and each keeps version 2's motion. The strings are drafts.

The comparison page, with every render, the motion clips and the side-by-side
of version 2 and version 3, is kept outside the repository in the session's
scratch folder (`design-directions/v3.html`, linked from `index.html`).

## What made version 2 look generic

The callouts are on the comparison page; each number below matches one.

**Public notice, availability.**

1. A full-width navy band with a heavy blue rule under it. It is the GOV.UK
   masthead, and it tells the reader "government service" before anything else.
2. Every day in the week strip is a bordered box, so the one chosen day has to
   fight six boxes of the same weight.
3. Every free session is a bordered box holding an underlined word. It is a
   link drawn as a button, and the grid of boxed links is the Windows 98 look.
4. A taken session is a grey box the same size as a free one, so what cannot be
   pressed looks as pressable as what can.
5. A boat under repair repeats "Repair" in three boxes, when it is one fact
   about the whole row.
6. The grid needs a legend because the boxes have no meaning of their own.

**Clubhouse, availability.**

1. The session headings are tinted pills, and each session's slots take that
   tint, so three colours compete across the grid.
2. Free sessions are filled pills in those three tints: a row of badges.
3. Taken sessions are dotted pills, and so still shapes.
4. A boat under repair is three dashed pills with a spanner. This is the
   rounded badge the owner disliked: full radius, a hairline edge, tight padding,
   repeated in every cell.
5. The chosen day as one solid circle is the element that works. It is a single
   filled shape for the single selection, and version 3 keeps it.

**Instrument, bookings.**

1. A dark shell band across a phone, borrowed from a desktop console.
2. A large title at weight 400, so the page has no type contrast.
3. The whole group is boxed, and a state is shown by a coloured bar down the
   row's left edge, which colours the row rather than the state.
4. Secondary text at 13 px, compressed beneath 14 px titles.
5. The boat drawings sit on tinted squares that read as a second accent.

**Logbook, server health.**

1. A double rule under the bar, then a rule above every group: lines doing the
   grouping that spacing should do.
2. The verdict in a ruled box.
3. A state shown by underlining the row's title, which reads as a link.
4. Small capitals for every label; Atlassian removed all-capital labels in its
   2024 refresh because they are harder to read.
5. A ticked gauge with a red limit line: busy for what it says.

**Across all four.** Each element was drawn with its own outline, so the pages
are assembled from boxes, bands and rules instead of from one material. Greys
were barely tinted, corners did not nest, and the accent and the state colours
were spread over whole rows and columns.

**What stays from version 2.** The motion (the view transition from row to
record, the self-drawing check, the row that grows into place, the sliding
segment and tab indicators, the sheet that rises, the shrinking title), the UX
pass and its patterns, the native structure, the drawings, the OKLCH method,
the Lucide symbols and the checks.

## The three directions

All three share one stylesheet (`native3.css`, 35 KB) that builds in the
research's rules: one material, depth from tone, inset hairlines only between
rows, concentric corners, one accent, a state as a symbol and a word, one tag a
record, only free sessions drawn as shapes, sentence case, and the motion. A
pack sets the material and its numbers in about 3 to 5 KB.

### Sailcloth: soft cloth layers on canvas

**Material.** Opaque, softly rounded layers, like sailcloth laid on a canvas
ground. **For** the member apps: Bookings, Learning, Survey, Portal.

| Element | Choice | Traced to |
|---|---|---|
| Page and layers | A warm canvas ground (`#f6f3ee`); white layers with a 4 per cent ring and a low ambient shadow in light; in dark, layers lift by lightness alone | Material's tonal containers; Geist's faint ring; Atlassian's "lighter is higher" in dark |
| Corners | 24 px layers, 16 px controls, 8 px padding, so an inner shape takes 16 px; 32 px sheets | Apple's concentricity |
| Type | Figtree 750 for titles, tracked at minus 3 per cent; Atkinson Hyperlegible Next for text | Material Expressive's emphasised weights; Geist's tightening at large sizes |
| Colour | One spinnaker orange (`#d4471f` seed) for the main action, the chosen day, a free session and the current tab | Fluent's one brand colour, Apple's one tinted control |
| Motion | Expressive durations (180, 320 and 480 ms) on a gentle spring with a 3.8 per cent overshoot | Material Expressive's spatial springs |
| State | A symbol in the state's colour and a word; one tinted tag under a record's title, 8 px corners | Geist, Polaris, Atlassian |

### Harbour glass: glass chrome over sea and sky

**Material.** Clear glass for navigation only, floating over a soft wash of sea
and sky; content on opaque white layers. **For** a demonstration of glass done
accessibly, and for a club that wants a light, native, iOS-like feel.

| Element | Choice | Traced to |
|---|---|---|
| Glass | The bar, the floating tab bar and the toast, at 76 per cent of the surface in light and 72 per cent of the second surface in dark, blurred 16 px with 170 per cent saturation, a 1 px rim and a top highlight | Apple's functional layer; Fluent's acrylic for transient surfaces |
| Text on glass | Ink only. Muted text and the accent fail on glass over the worst content (3.61:1 and 3.31:1 in light); ink passes at 9.9:1 in light and 5.29:1 in dark | Microsoft's advice against accent text on acrylic; the worst-case test in research-2.md |
| Fallback | A solid surface without backdrop blur, under reduced transparency, and under more contrast; borders under forced colours | Fluent's solid fallback; Apple's Reduce Transparency |
| Corners | 26 px layers; capsules for every control, the tab bar and the tag, with generous side padding | Apple's capsule and concentric shapes |
| Type | Public Sans throughout, 700 for titles | The vetted list; a neutral grotesque nearest to the platform face |
| Motion | The same spring as Sailcloth; the tab bar's selected capsule slides between tabs | Apple's fluid morphing |

On desktop the navigation is a floating glass sidebar inset 12 px from the
window. Glass costs the graphics processor, so it is kept to three small
surfaces, never animated and never stacked, and the page works without it.

### Chartroom: a matte instrument panel

**Material.** Flat, matte planes that step in tone, with a hairline only where
two planes of the same tone meet; no shadows. **For** staff and operator apps:
Register, Roster, Monitor.

| Element | Choice | Traced to |
|---|---|---|
| Planes | A ground at 0.975 lightness; on desktop, a flat sidebar on the ground and the page as a raised panel beside it; a darker dark mode (ground at 0.17) | Linear's dimmed sidebar and content panel; Stripe's surface and container |
| Corners | 12 px panels, 8 px controls, 5 px tags | Fluent's small radii; Atlassian's radius per component |
| Type | IBM Plex Sans at 16 px; titles at 600, tracked; IBM Plex Mono for codes, figures and dates in facts | Geist Sans with Geist Mono; Polaris's tabular figures |
| Symbols | A 1.75 px stroke to match Plex's lighter text | Atlassian and Polaris at 1.5 px |
| Colour | One indigo (`#4f46e5` seed); the current tab marked by ink and a 4 px accent dot | Linear |
| Motion | Productive: 110, 160 and 240 ms on Carbon's curve; no spring and no press scaling | Carbon and Fluent |
| Density | 40 px controls (44 px on phones), 52 px rows, 32 px thumbnails | Linear's density, kept on purpose |

## The pack format

Each direction is a `brand.yaml` in the version 2 contract proposed in
[brand-pack-tokens.md](brand-pack-tokens.md), with four proposed fields marked
*new*. The generator derived every colour in both modes from these seeds.

```yaml
# Sailcloth
colour: { primary: "#d4471f", highlight: "#f0b429", accents: ["#2b7a9b", "#2f855a", "#6b5bb5"],
          neutral: "#7a6a58", neutral_chroma: 0.012, paper: "#f6f3ee" }
type:   { heading: Figtree, body: Atkinson Hyperlegible Next, body_size: 17, heading_weight: 750, heading_tracking: -0.032em, label_case: none }
shape:  { corner: 24, control: 16, tag: 8, nest_padding: 8 }      # control, tag and nest_padding: new
material: cloth                                                    # new: cloth, glass or panel
density: comfortable
motion: expressive-spring                                          # new value
---
# Harbour glass
colour: { primary: "#0a6fb8", highlight: "#5ec4d6", accents: ["#4fb3c9", "#e07a5f", "#7c6fd6"], neutral: "#3a5068", neutral_chroma: 0.018 }
type:   { heading: Public Sans, body: Public Sans, body_size: 17, heading_weight: 700, heading_tracking: -0.022em, label_case: none }
shape:  { corner: 26, control: capsule, tag: capsule, nest_padding: 6 }
material: glass
density: default
motion: expressive-spring
---
# Chartroom
colour: { primary: "#4f46e5", highlight: "#f5a524", accents: ["#3e9fd6", "#0f9f6e", "#e5484d"], neutral: "#2a2f3a", neutral_chroma: 0.008 }
type:   { heading: IBM Plex Sans, body: IBM Plex Sans, figures: IBM Plex Mono, body_size: 16, heading_weight: 600, heading_tracking: -0.018em, label_case: none }
shape:  { corner: 12, control: 8, tag: 5, nest_padding: 4 }
material: panel
density: compact
motion: productive
```

## Checks and weight

Each direction was rendered on 12 views (11 pages and an open sheet) at 390 and
1280 px in light and dark, 48 views a direction, and measured in Chromium
against the composited background. The generator also checked 35 token pairs
a mode.

| Direction | Mode | Token pairs passing | Lowest token pair | Ink on the page | Lowest rendered text | Lowest state symbol | Below AA, small targets, sideways scroll |
|---|---|---|---|---|---|---|---|
| Sailcloth | Light | 35 of 35 | 4.80 (link on the accent tint) | 14.9 (Lc 96) | 4.80 | 3.88 | None |
| Sailcloth | Dark | 35 of 35 | 6.00 (muted on the accent tint) | 14.7 (Lc 92) | 6.44 | 6.53 | None |
| Harbour glass | Light | 35 of 35 | 4.62 (link on the accent tint) | 15.8 (Lc 101) | 4.62 | 3.88 | None |
| Harbour glass | Dark | 35 of 35 | 6.12 (muted on the second surface) | 14.8 (Lc 92) | 6.32 | 6.53 | None |
| Chartroom | Light | 35 of 35 | 5.03 (muted on the accent tint) | 15.4 (Lc 99) | 5.04 | 3.88 | None |
| Chartroom | Dark | 35 of 35 | 6.14 (muted on the accent tint) | 15.6 (Lc 92) | 6.68 | 7.16 | None |

Text on glass was checked separately at its worst: the glass colour composited
over the darkest and lightest token colours that can scroll beneath it. Ink
reaches 9.9:1 in light and 5.29:1 in dark, so only ink is set on glass. A
render with reduced transparency emulated confirms that the blur is removed and
the chrome turns solid.

| Direction | CSS, symbols and script | Compressed | Fonts, fetched once | A page's HTML |
|---|---|---|---|---|
| Sailcloth | 50.0 KB | 12.6 KB | 53 KB | 2.8 to 8.8 KB |
| Harbour glass | 52.3 KB | 13.3 KB | 26 KB | 2.8 to 8.8 KB |
| Chartroom | 52.0 KB | 13.1 KB | 72 KB | 2.8 to 8.8 KB |

All three stay within principles.md's 60 KB (15 KB compressed) and 100 KB of
fonts. The shared layer is 35 KB, the colour tokens 3.4 to 3.8 KB, a pack 2.8
to 5.4 KB, the symbol sprite 8.9 KB and the script 0.9 KB. Nothing uses an
inline style or script; sheets are the `popover` attribute, the shrinking title
and the transitions are CSS, and the one script swaps a skeleton for late
content, with a link in its place when script is off.

## Decisions for the owner

1. **Which directions the demonstration uses.** (A) Sailcloth for the member
   apps and Chartroom for the staff and operator apps, with Harbour glass shown
   as an optional pack; (B) Sailcloth alone for every app; (C) Harbour glass as
   the club's pack. *Recommended: A.* Two materials show that one club can
   carry a soft member face and a dense working face, and the glass pack shows
   the method without making every visitor's phone pay for it.
2. **A `material` field in the pack contract.** (A) Add `material: cloth`,
   `glass` or `panel`, which sets the surfaces, elevation and chrome together;
   (B) leave surfaces to the existing `masthead` and `texture` fields.
   *Recommended: A.* Cohesion comes from choosing the material once; the
   separate fields let a pack mix a band, a rule and a shadow, which is how
   version 2 went wrong.
3. **Springs.** motion.md rules out bounce. (A) Allow a gentle spring (no more
   than 4 per cent overshoot) under an `expressive-spring` motion setting,
   removed under reduced motion; (B) keep curves only. *Recommended: A.*
   Material Expressive and Apple both make the spring their signature, and at
   3.8 per cent it reads as settling rather than bouncing.
4. **Badges and state in the principles.** (A) Replace rule 16's badge
   sentence with: a state in a list is a symbol and a word with no container;
   one tinted tag at the head of a record; counts hidden at zero; tags never
   interactive; (B) keep the current rule (badges for roles and the head state,
   at most twelve a page). *Recommended: A.*
5. **The symbol or a dot.** Geist marks state with a 10 px dot. (A) Keep the
   Lucide symbol, as principle 16 says, because its shape carries the state for
   readers who cannot tell the colours apart; (B) use a dot and rely on the
   word. *Recommended: A.*
6. **All-capital labels.** (A) Remove `label_case: upper` from the contract,
   following Atlassian's refresh and GOV.UK's tag research; (B) keep it as a
   pack's choice. *Recommended: A.*
7. **Glass in production apps.** (A) Allow `material: glass` in any pack, with
   the generator's worst-case check and the solid fallbacks; (B) keep it for
   the demonstration only until it has been measured on a cheap Android phone.
   *Recommended: B.* Safari does not report reduced transparency, and the jank
   on 3 GB phones is documented; a measurement on a real low-end phone should
   come first.
