# Design directions, version 4

**Texture, decided on 7 December 2026.** Versions 4.1 and 4.2 replaced the
full-field textures below (Datasheet's graph paper, and Chartroom's graticule
and hatched booked sessions) with one motif, the edge strip, which the owner
chose for both packs. The packs ship with the edge strip; the texture sections
below are kept as the record of version 4 and are superseded by
[texture.md](texture.md) and principles 22 and 23 in
[principles.md](principles.md).

The owner liked version 3 and asked for one more pass, for three things. The
first is to remove or improve the pills, which crowd their contents,
especially when the text wraps. The second is to lose the "LLM look". The
third is to give one direction texture or other visual interest that also
carries information. A fourth direction was then asked for: one suited to
Monitor and other operator tools, with an engineering or scientific bent and
without the hacker-neon cliché.

Version 4 keeps the motion, the UX-pass tasks, the native structure, the
colour method, one material for each pack, and every check and budget. The
comparison page (`design-directions/v4.html`, linked from `index.html`) shows
the evidence for each section below. The strings are drafts.

## The pill audit

Every fully rounded end in version 3 was found and tested. A stress page puts
the longest wording the club's apps use into each element at 390 px: a
three-word segment, a ten-word tag, a four-choice return date, two long button
labels and a two-line toast.

| Element | Version 3 | What went wrong | Version 4 |
|---|---|---|---|
| Tag at the head of a record | A capsule in Harbour glass; 8 px and 5 px tiles elsewhere; all set not to wrap | A long tag did not wrap, so it pushed the page sideways by 159 px (Sailcloth), 167 px (Harbour glass) and 36 px (Chartroom) | A tile with corners of 6 px at most, and 4 px or 3 px in practice, which wraps with its symbol held to the first line. Harbour glass drops the container altogether and writes the state inline with its symbol. Datasheet uses its shape-and-word marker. |
| Buttons | Capsules in Harbour glass, 16 px and 8 px elsewhere; line height 1 and padding only at the sides | Wrapped labels touched each other, and a capsule's ends cut into a second line | Corners from the nesting rule: a layer's radius less its padding, giving 12 px (Sailcloth, Harbour glass), 8 px (Chartroom) and 4 px (Datasheet). Padding is 0.7 by 1.15 em, the line height 1.25 and the text centred, so a wrapped label sits in a taller button with even margins. |
| Return-date chips | One-line capsules (Harbour glass) or rounded chips, with the date in a sentence below | "At the end of the season, Sunday 29 March" crowded its capsule | Two-line tiles in a grid: the choice, then its date. The tile takes the inner radius, and a selected tile has a 2 px accent ring and a tint. |
| Segmented control | A track with a capsule or rounded thumb | "Cancelled by the club" crowded its segment | Underlined tabs (Sailcloth, Chartroom, Datasheet), whose 2 px underline still slides between views. Harbour glass keeps segments but squares them, a 10 px track with 7 px segments, and a wrapped label simply makes the segment taller. |
| Toast | A capsule (Harbour glass) or 20 px | A two-line message crowded the rounded ends | 16 px at most, a grid with the message wrapping on the left and Undo held to the top on the right |
| Tab bar | A floating capsule bar with a capsule thumb (Harbour glass); a 56 by 30 px pill behind the current symbol (Sailcloth) | The pill read as the badge motif the owner disliked | Harbour glass: a rounded rectangle inset 10 px with 26 px corners, nested inside the phone's own, and a 20 px tile inside it. Elsewhere: a 3 to 4 px bar on the bar's top edge above the current tab. |
| Free sessions | Capsules in Harbour glass | Not text-crowding, but part of the motif | 8 px tiles (4 px in Chartroom) |

**Pills that survive.** None holds text. Avatars stay circular because they
hold two fixed letters. The progress track's dots stay round because they hold
a symbol, and Harbour glass's chosen day stays a circle round a two-digit
numeral. Nothing that can wrap is rounded at more than a quarter of its height.

The stress page now measures no sideways scroll and no clipped element in any
direction.

## The LLM look

[llm-look.md](llm-look.md) holds the checklist, its sources and the audit of
version 3. The changes, in short:

- Sailcloth had landed almost exactly on the most common generated look: a
  warm cream ground with a terracotta accent. Version 4 moves it to a cool
  sail-white ground with harbour navy and signal yellow.
- The logo in a rounded square is replaced by the club's burgee in every pack.
- Chartroom's indigo was Tailwind's default; it is now chart magenta.
- Harbour glass loses its decorative gradient wash.
- Symbols in tinted squares no longer lead rows. Loans lead with their due
  date, and Monitor's rows lead with their words.
- Verdicts are headings rather than icons in tiles.
- Facts and the progress track sit on the page, and only lists are layers.
- Ledes state the answer ("Three items are out, and one is overdue").
- Monospace is used only for codes.
- Titles get distinct faces: Unbounded for Sailcloth and Source Serif 4 for
  Harbour glass. Chartroom and Datasheet each commit to one family.

## Texture that means something: Chartroom

*Superseded.* Chartroom now ships without the graticule and without hatching on
booked sessions, which are a plain neutral tone with their word. Only a boat
out of service is marked, by the edge strip along the left of its cell. The
course line (solid where sailed, dashed ahead) and chart magenta are kept.

Chartroom becomes the chart table. Its texture follows real chart conventions,
so each pattern tells the reader something.

| Texture | On a chart | In Chartroom |
|---|---|---|
| Fine diagonal hatching on a buff tone | Land: where no boat can go | A session another member has booked |
| Cross-hatching across a row | A foul area or an obstruction | A boat out of service, said once across its row |
| A faint graticule | Latitude and longitude | Behind the availability grid: boats down, time across |
| A solid course line | The track already sailed | Steps of a request that are done |
| A dashed course line | The course still to steer | Steps not yet reached |
| Magenta | Lights, buoys and cautions | The one accent: the main action and the current place |

Every word in a textured cell sits on a knock-out of the buff tone. The build
also measures each word against the darkest hatch line, in case a knock-out
were lost: ink reaches 9.53:1 in light and 6.21:1 in dark, so the word in a
booked cell is set in ink. Muted text would fall to 3.33:1, which is why it is
not used there. The texture is CSS gradients only, about 1.5 KB, and has these
fallbacks, each rendered on the comparison page:

- reduced transparency and more contrast remove the hatching and leave the
  tone and the word;
- forced colours removes it and draws a dashed edge round a booked cell, with
  a solid edge round a free one;
- print removes it and keeps the words.

## Datasheet: for operator and Monitor apps

**Material.** A drawing sheet and an instrument panel. **For** Monitor and
the other operator tools: Roster, the Register as its officer uses it, and the
host collector.

**References, read or consulted on 7 December 2026.**

- The [NASA Graphics Standards Manual](https://www.nasa.gov/wp-content/uploads/2015/01/nasa_graphics_manual_nhb_1430-2_jan_1976.pdf)
  (Danne and Blackburn, effective 1 January 1976): one typeface, a strict grid, and colour kept for
  meaning.
- Edward Tufte, [Sparkline theory and practice](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/):
  word-sized, data-intense graphics placed where a word or number would go, small multiples at one
  scale, direct labels, and no chart junk.
- Dieter Rams's [principles of good design](https://www.vitsoe.com/gb/about/good-design) (Vitsœ) and
  Braun's instruments: as little design as possible, and one accent kept for the control that
  matters. This last point is drawn from the products themselves, not from a page read today.
- [ISO 7200](https://www.iso.org/standard/35446.html) (title blocks, confirmed 2025): a drawing's
  identifying facts in one ruled block, with other data shown only when it applies.
- Josef Müller-Brockmann, *Grid Systems in Graphic Design* (Niggli): flush-left Swiss typography on
  a declared grid.
- The [SI Brochure](https://www.bipm.org/si-brochure-9) (9th edition, revised 2025): a space always
  separates a number from its unit, the percent sign included.
- Engineering datasheets and oscilloscope graticules. These are drawn from common practice; no single
  source was read today. They contribute the minor and major divisions, the reference lines, and the
  values tabulated with units and limits.

| Element | Choice |
|---|---|
| Title block | Each page opens with a ruled block of facts: host, region, when it was checked, the data's age, the sampling interval and the uptime, each with its symbol, as the owner's facts rule asks |
| Measurement first | Every value carries its unit and its limit: "310 MiB of 512 MiB", "limit 90 %". The peak and its time are read from the series itself, so the note always agrees with the plot |
| Small multiples | Three panels (six on the server page) share one 24-hour scale and hairline edges, like the cells of a datasheet |
| Scale, as shipped | A baseline and an hour scale of ticks along each plot's foot; the edge strip marks the band beyond the limit on a panel that has crossed it, and the foot of a stretch with no data. Version 4's graph paper, described in the next row, is superseded |
| Graph paper that carries scale | A minor line every hour and a major line every six hours, drawn inside each plot so they stay exact at any width; a dashed amber reference line at the limit, labelled directly; the last reading marked |
| Honesty about age | The title block gives the data's age. A service that has stopped reporting shows a hollow circle, "No recent data" and its last-seen time, and its trace turns dashed and grey from the last good sample |
| State | Shape and word: a filled circle is normal, a triangle a warning, a square a failure, a hollow circle no recent data. Colour appears only past a limit |
| Type | Public Sans (vetted), with tabular figures throughout. Units are set with a narrow no-break space (U+202F), and the axis uses the true minus (U+2212); the machine size uses the multiplication sign (2 × vCPU) |
| Colour | Near-monochrome graphite with one signal blue for the live trace and the current tab; amber and red only for a crossed limit |
| Dark mode | A graphite ground at 0.205 lightness, never black; the grid at 8 and 18 per cent of the ink; a soft blue trace at 8.08:1; no glow and no saturated greens |
| Corners | 4 px controls, 2 px panels; nothing is rounded beyond a quarter of its height |
| Generalising | The Register screen shows the same language on equipment: codes, conditions by shape and word, and each item's time since inspection drawn as a dimension line, with a tick at the end of its interval |

*Superseded by the edge strip.* In version 4, the graph paper's lines were deliberately faint (1.39:1 in light and 1.68:1 in
dark against the paper), because every value they frame is also given in
words. No text sits on the grid: figures and limit labels are set beside each
plot. If a muted label did land on a major line it would fall to 4.31:1, so
the rule that labels stay off the plot is part of the pack.

## The four directions in version 4

| Direction | Material | For | Titles and text | Corners | Accent |
|---|---|---|---|---|---|
| Sailcloth | White sailcloth layers on sail-white | Member apps | Unbounded; Atkinson Hyperlegible Next | 18, 12 and 4 px | Harbour navy, with signal yellow for the current place |
| Harbour glass | Glass chrome over a plain ground | A demonstration of glass done accessibly | Source Serif 4; Public Sans | 22, 12 and 10 px; a 26 px tab bar | Sea teal |
| Chartroom | Chart paper; the edge strip marks a boat out of service | Staff apps | IBM Plex Sans; Plex Mono for codes | 10, 8 and 3 px | Chart magenta |
| Datasheet | A drawing sheet and an instrument panel; the edge strip marks a crossed limit and a stretch with no data | Monitor and operator tools | Public Sans with tabular figures | 6, 4 and 2 px | Signal blue |

## Checks and weight

Each direction was rendered on 13 views (12 for Datasheet's own set), at 390
and 1280 px, in light and dark, including the stress page. Every view was
measured in Chromium. No view had text below AA, a symbol or state shape below
3:1, a target under 44 px on a phone or 24 px on a desktop, or a page that
scrolled sideways.

| Direction | Mode | Token pairs | Lowest pair | Ink on the page | Lowest rendered text | Lowest symbol |
|---|---|---|---|---|---|---|
| Sailcloth | Light | 35 of 35 | 5.04 (muted on the accent tint) | 15.3 (Lc 98) | 5.18 | 3.88 |
| Sailcloth | Dark | 35 of 35 | 6.13 | 14.8 (Lc 92) | 6.56 | 6.53 |
| Harbour glass | Light | 35 of 35 | 4.73 (link on the accent tint) | 14.8 (Lc 96) | 4.73 | 4.00 |
| Harbour glass | Dark | 35 of 35 | 6.05 | 14.7 (Lc 92) | 6.66 | 7.25 |
| Chartroom | Light | 35 of 35 | 5.02 | 15.5 (Lc 99) | 5.06 | 3.88 |
| Chartroom | Dark | 35 of 35 | 6.06 | 14.7 (Lc 92) | 6.40 | 6.53 |
| Datasheet | Light | 35 of 35 | 5.18 (muted on the second surface) | 15.1 (Lc 98) | 5.18 | 3.88 |
| Datasheet | Dark | 35 of 35 | 6.05 | 14.6 (Lc 92) | 6.45 | 6.38 |

Over textures and glass, at their worst, as measured in version 4 (texture.md has the measurements for the edge strip that ships):

- **Chartroom hatching.** Ink on the darkest hatch line reaches 9.53 (light)
  and 6.21 (dark), and ink on the buff tone 15.0 and 10.97. Muted text would
  fall to 3.33 on a line, so it is not used on texture.
- **Harbour glass.** Ink on glass over the worst content reaches 9.9 and 5.3.
  Only ink is set on glass.
- **Datasheet graph paper (version 4, superseded).** Ink on a major line would reach 11.84 and 7.85,
  and muted text 4.31 and 4.51, so labels sit beside the plots. The trace
  reaches 6.09 and 8.08 against the paper, and the reference line 4.44 and
  7.38.

| Direction | CSS, symbols and script | Compressed | Fonts, fetched once |
|---|---|---|---|
| Sailcloth | 51.3 KB | 12.9 KB | 83 KB |
| Harbour glass | 53.4 KB | 13.5 KB | 74 KB |
| Chartroom | 55.5 KB | 14.0 KB | 72 KB |
| Datasheet | 58.3 KB | 14.5 KB | 26 KB |

All four are within the 60 KB (15 KB compressed) and 100 KB font budgets.
Datasheet is the closest to its limit, because its pack carries the plot,
title-block and table rules (10 KB); an operator app that leaves out the
booking components would be lighter. Pages use no inline style or script, and
everything works without script.

## Decisions for the owner

1. **Which direction each app uses.** (A) Sailcloth for member apps,
   Chartroom for staff apps, Datasheet for Monitor and operator tools, with
   Harbour glass offered as an optional pack; (B) Sailcloth and Datasheet
   only; (C) one pack for everything. *Recommended: A.*
2. **A pill rule in principles.md.** (A) No control, tag, toast or bar rounded
   beyond a quarter of its height, and nothing that can wrap rounded at all,
   with the browser check warning on a violation; (B) leave corners to each
   pack. *Recommended: A.*
3. **The LLM-look checklist.** (A) Add it to the app template's review, with
   the measurable items as warnings in the browser check (font family, a body
   background image, symbol tiles leading rows, uppercase labels, capsule
   radii, centred text), never as failures; (B) keep it as guidance only.
   *Recommended: A.* Warnings, not gates, follow your rule that design choices
   are documented, not policed.
4. **Texture in the pack contract.** *Decided on 7 December 2026, after
   versions 4.1 and 4.2:* one motif, `texture: edge`, the edge strip, meaning
   "outside normal"; no other texture; and no opaque image over texture. See
   texture.md and principles 22 and 23. The earlier proposal of a
   `texture: chart` value with several patterns is withdrawn.
5. **How units are written.** The SI Brochure puts a space before % and every
   unit symbol ("61 %"), and Australian Government style writes "61%".
   (A) SI spacing with a narrow no-break space in operator apps, and the
   Australian style in member-facing prose; (B) the Australian style
   everywhere; (C) SI everywhere. *Recommended: A.*
6. **State shapes in operator packs.** Principle 16 asks for a Lucide symbol.
   (A) Allow Datasheet's geometric shapes (filled circle, triangle, square,
   hollow circle) in operator packs, always with a word; (B) Lucide symbols
   everywhere. *Recommended: A.* The shapes read at 9 px in dense tables, and
   shape alone separates them for readers who cannot tell the colours apart.
7. **Unbounded for Sailcloth's titles.** It is Gas's own heading face, wide and
   characterful, and adds 50 KB once. (A) Use it; (B) return to Figtree.
   *Recommended: A.*
8. **Glass in production** stays as decided in version 3: keep it for the
   demonstration until it has been measured on a cheap Android phone.
