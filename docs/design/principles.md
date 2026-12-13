# Backbar design principles

These rules apply to every Backbar app (built from Gas) and every site (built
from Block), whatever the brand pack. A brand pack chooses colours, fonts,
corners, density and motion within the limits set here; it never changes the
rules. Each rule says how it is checked, so that an agent building an app can
test its own work. [research.md](research.md) gives the published guidance
behind each rule, and [brand-pack-tokens.md](brand-pack-tokens.md) gives what
a pack must define.

The status of this document is a draft for the owner. The owner's decisions
of 7 December 2026 are already built in: the display-size `h1` appears only
on home and error pages, lists are plain rows, cards take a 2 px border in
the rule colour, Block's page sheet has a border and no shadow, sites stay
light, and a section's colour is a swatch beside its title. So are the texture
decisions: texture marks only what is outside normal, with one motif, the edge
strip, and no opaque image is placed over texture (rules 22 and 23).

## The rules at a glance

| # | Rule | Value | How it is checked |
|---|---|---|---|
| 1 | Spacing comes from the scale | `--space-1` to `--space-8`: 4, 8, 12, 16, 24, 32, 48, 64 px | The design audit counts distinct spacing values; more than the eight steps plus 1 and 2 px borders is a warning |
| 2 | Type comes from the scale | `--text-xs` to `--text-display`; at most eight sizes a page | The design audit counts distinct font sizes |
| 3 | Body text is large enough | 16 to 19 px, chosen by the pack; 13 px never holds a sentence | Pack check; the design audit flags a paragraph under 15 px |
| 4 | Lines are short | At most 68 characters (`--measure`) for paragraphs, list items and definitions | The browser check warns above about 85 characters a line |
| 5 | One `h1` a page, at display size only on home and error pages | `--text-2xl` (30 to 40 px) elsewhere | The browser check warns on zero or several `h1` |
| 6 | Text contrast | At least 4.5:1 for every text pair, in light and in dark; muted text at least 5:1 in light and 6:1 in dark | Pack check on every token pair; the design audit on every rendered text element |
| 7 | Non-text contrast | At least 3:1 for field edges, control borders, focus rings and state dots, against what is next to them | Pack check on the `edge`, `focus` and state tokens |
| 8 | Focus is always visible | A ring at least 2 px thick, 3:1 against the page and against the control | Pack check; the browser check tabs through each page |
| 9 | Colour is never the only signal | Every state has a word; links in text are underlined | Review; the `status` element always holds a word |
| 10 | Targets are large enough | 44 px for controls on phones; 40 px allowed at desktop width in a compact pack; never under 24 px | The browser check measures controls at 390 px |
| 11 | Nothing scrolls sideways | No page wider than 390 px; wide tables scroll inside `table-wrap` | The browser check fails a page that scrolls sideways |
| 12 | Dark mode is derived, never mixed | Every dark colour is a tone of a pack seed at a fixed lightness step (see below) | The generator writes it; the pack check verifies the steps and the pairs |
| 13 | Motion is brief and optional | 100 to 240 ms; opacity and position only; none under reduced motion | Review; the stylesheet's reduced-motion block |
| 14 | Errors are summarised and explained | An error summary above the form, and a message beside each field | Review; the access-matrix tests post bad input and look for both |
| 15 | Records are lists, not tables | A cell has a picture, two lines, a state and a chevron if it opens something; tables only for data that is truly a grid | The browser check warns on a table whose first column holds names and links |
| 16 | A state is a symbol, a colour and a word | Never colour alone; the symbol from the list in symbols-and-images.md | The browser check measures every state symbol at 3:1 |
| 17 | Pictures inform or are left out | Thumbnails of kinds, initials avatars, one empty-state drawing a page | Review |
| 18 | Phones get native navigation | A bottom tab bar of at most five sections, a large title, sheets for short forms, a sticky primary action | The browser check at 390 px |
| 19 | Motion explains, briefly, and can be switched off | The moments, durations and easing in motion.md | Review; the reduced-motion block |
| 20 | Each direction's line, shape, colour and texture mean something | A grammar table in directions.md for each pack | Review: every element in the table answers "what does this tell the reader?" |
| 21 | Pages stay light | CSS, symbols and script under 60 KB (15 KB compressed) a page, fonts under 100 KB in all; the page works without script | The browser check sums the transferred bytes |
| 22 | Texture marks part of an element, and only what is outside normal | The edge strip: a 5 px striped strip on one edge of a faintly tinted region, 3:1 against it; never under text; a flat or solid fallback | The browser check warns on full-field texture, texture on the common case, text over texture below 4.5:1 at its darkest, and a texture with no fallback |
| 23 | No opaque image over texture | An image over a textured region is a cut-out or transparent; otherwise texture is kept away from images | The browser check warns on an image with an opaque bounding background drawn over a textured region |

## Type

The type scale lives in the templates, under the same names in Gas and
Block. A pack may move the body size and the steps around it, but only to
the values in this table.

| Token | Default | Allowed range | Use |
|---|---|---|---|
| `--text-xs` | 13 px | 12 to 13 px | Labels in a compact table heading; never a sentence |
| `--text-sm` | 15 px | 14 to 16 px | Hints, dates, table notes |
| `--text-body` | 17 px (18 px on a site) | 16 to 19 px | Body text |
| `--text-lg` | 20 px | 18 to 22 px | The lede, `h3` |
| `--text-xl` | 24 px | 20 to 28 px | `h2` |
| `--text-2xl` | 30 to 40 px | 28 to 40 px | `h1` on working pages |
| `--text-display` | 40 to 72 px | 36 to 80 px | `h1` on the home and error pages only |

- Line height is 1.5 to 1.6 for body text and 1.1 to 1.25 for headings.
- Weights are 400 for text and 600 to 800 for headings and labels. A pack
  never uses a weight under 400 for text, following Apple's advice against
  thin weights.
- Every table and every facts grid uses tabular numerals, and numbers in a
  table align to the right.
- Text survives the WCAG 1.4.12 spacing overrides: no fixed heights on
  anything that holds text.

## Spacing and layout

- Every margin, padding and gap is one of `--space-1` to `--space-8`. The
  page gutter is `clamp(--space-4, 4vw, --space-8)`.
- A heading sits closer to its own section than to the one before it:
  sections are `--space-7` apart, and a heading is `--space-3` above its
  content.
- Paragraphs, list items and definitions stop at `--measure` (68
  characters). Forms stop at 40 rem, about the GOV.UK two-thirds column.
  Tables and the page itself may run wider: 72 rem by default, 80 rem in a
  compact pack.
- A card never holds another card, and a list of records is rows divided by
  rules, never a stack of cards.

## Colour

Colours are named by role, never by appearance. The full list is in
[brand-pack-tokens.md](brand-pack-tokens.md); the rules are these.

- **Text pairs reach 4.5:1** in both modes: ink and muted on the ground, the
  surfaces and the main tint; the text colour on every fill; each state's ink
  on its tint.
- **Muted text goes further:** 5:1 in light and 6:1 in dark. A grey that
  scrapes past 4.5:1 is what makes a dark page feel hard to read, and APCA
  rates the same pair lower on a dark ground than WCAG 2 does.
- **Edges reach 3:1.** `--brand-edge` is the colour of a field's border and
  of any control's outline, and reaches 3:1 against the ground and both
  surfaces. `--brand-rule` is for dividers, which carry no meaning and may be
  paler.
- **State colours are fixed.** Success is green (OKLCH hue about 155°),
  warning is amber (about 70°) and danger is red (about 27°), with their own
  light and dark tones, so that a red brand never reads as an error.
- **The highlight is decoration.** It marks the current page, the focus halo
  and one word of a display heading. Text never sits on it unless its pair
  passes.

## Dark mode

Apps follow the device into dark mode unless `dark_mode: false`; sites stay
light by the owner's decision. Dark mode is a second set of tokens derived
from the same seeds by the method below. Nothing is mixed in sRGB.

**The method.** Each seed colour is converted to OKLCH. Every token is that
seed's hue at a fixed lightness step, with its chroma capped for its role and
then reduced until the colour fits in sRGB. The generator then checks every
pair and, where a pair fails, moves the lightness one step at a time until it
passes, recording the move.

| Role | Light: OKLCH lightness, chroma cap | Dark: OKLCH lightness, chroma cap |
|---|---|---|
| `ground` (the page) | 0.985, neutral at 0.6 of the pack's neutral chroma, or the pack's own paper colour | 0.20, neutral |
| `surface` (cards, the masthead) | 1.00 | 0.24 |
| `surface-2` (panels, menus, dialogs) | 0.965 | 0.28 |
| `rule` (dividers) | 0.89 | 0.34 |
| `edge` (field and control borders) | Darkened until 3:1 against every surface | Lightened until 3:1 against every surface |
| `ink` (text) | 0.24 | 0.93, chroma no more than 0.012 |
| `muted` | Darkened until 5:1 against every surface | Lightened until 6:1 against every surface |
| Fills (`primary`, accents) | The seed, darkened in OKLCH until white text reaches 4.5:1 and the fill reaches 4.5:1 against the page | 0.78, chroma no more than 0.11, lightened until 4.5:1 against the page |
| Text on a fill | White, or ink where ink reads better | The fill's hue at 0.20 |
| Tints (`primary-tint` and so on) | 0.955, chroma no more than 0.035 | 0.31, chroma no more than 0.045 |
| State fills | Fixed: green, amber, red | 0.76, chroma 0.13 |
| State ink and tint | 0.36 and 0.955 | 0.88 and 0.29 |
| `band` (a header band) | The pack's band colour | The band's hue at 0.26 to 0.28, chroma no more than 0.04 |
| `footer` | The band, or `surface-2` | `surface` |
| `shadow` | Ink | Near-black (0.10); a pack may set none |

The rules behind the table come straight from the guidance:

- The page is never black and text is never white. A ground at 0.20 and text
  at 0.93 give about 14:1, which is plenty without glare.
- Higher surfaces are lighter, by about 0.04 a level, as in Material,
  Carbon, Atlassian and Apple. Shadows do not show on a dark page and are not
  relied on.
- Brand colours become lighter and less saturated tones of the same hue. A
  fill reused at its light-mode strength glows and vibrates; a tint made by
  mixing towards a coloured black turns brown or olive.
- Large areas never take a full-strength fill in dark mode. The masthead
  band and the footer become low-chroma tones of the brand hue, and the
  brand colour appears in the line beneath the band, the primary button,
  links and the current page.

[directions.md](directions.md) gives the contrast numbers for the current and
the fixed dark mode, and the comparison page shows the two side by side.

## Density

A pack chooses one of three densities. The setting changes control heights
and row padding, never the type scale's ratios.

| Density | Control height | Table row | List row padding | Suits |
|---|---|---|---|---|
| Compact | 40 px (44 px on phones) | 40 px | `--space-3` | Tables people scan all day |
| Default | 48 px | 48 px | `--space-4` | Most apps |
| Comfortable | 52 px | 56 px | `--space-4`, with `--space-5` inline | Occasional use, public forms |

## Forms and errors

- A label sits above its field, in words, and a hint sits between the label
  and the field.
- The app validates when the form is sent, on the server, and never clears
  what the person typed.
- When anything is wrong, the page shows an error summary at the top of the
  main content, before the form: a `message message--danger` with
  `role="alert"`, a sentence saying what has not happened, and a list of
  links, one to each field with a problem. The page title begins "Error: ".
- Each field with a problem carries `aria-invalid="true"`, a red border at
  least 2 px wide, and a `field-error` message linked by
  `aria-describedby`. The message says what to do, in the same words as the
  summary, and is never only "Invalid".
- Copy follows the app's COPY.md: say what has and has not happened, from
  the reader's side.

## Tables and lists

- Records with several facts each go in a table inside `table-wrap`; records
  with one main line go in rows (`ol.notes`); the facts about one record go
  in the `facts` grid.
- Column headings sit on one rule in ink; body rows are divided by the rule
  colour. A row's name is a `th scope="row"`.
- States in a column are `status` (the word and a dot), not badges. Badges
  are for roles and for the one state at the head of a record, and a page
  carries no more than twelve.
- Striping (`table--striped`) is for long, wide tables only.

## Focus and states

- One focus style a pack, used everywhere: by default an ink ring 3 px
  thick inside a highlight halo, so that one of the two always stands out.
  A pack may choose another ring if it reaches 3:1 against the page and
  against the control, and is at least 2 px thick.
- Hover never carries information that focus does not.
- The current page in the menu and the current tab are marked by a bar or a
  fill and by `aria-current`, never by colour alone.
- A disabled control is avoided; where one is unavoidable, a sentence says
  why.

## Motion

- Motion answers something the reader did. It never runs on its own, except
  a loading placeholder.
- Durations are 100 to 240 ms: 100 to 150 ms for buttons and menus
  (Carbon's productive range), up to 240 ms for a page change.
- Movement is opacity and position only. Under `prefers-reduced-motion`
  there is none.

## Native structure

Version 2 of the design (see directions.md) moves apps towards the patterns of
Apple's and Material's own apps, adapted for server-rendered pages.

- **On phones**, an app's top sections sit in a bottom tab bar, each with a
  symbol and a word. A page opens with a large title, which hands over to a
  small title in the bar as the page scrolls. Filters are a segmented
  control. A short form opens as a sheet with its own Cancel and a sticky
  primary action at the bottom.
- **On wider screens**, a pack chooses a top navigation row, a sidebar or a
  navigation rail.
- **Lists** are inset cells: a picture or avatar, a main line, a second line,
  the state and, only if the row opens something, a chevron. Groups are
  ordered by what the reader needs to do next.
- **Tables** are kept for data that is truly a grid, such as tide times, and
  have no grid lines: a tint on alternate rows or a rule between rows.
- **Sheets and confirmation** follow ux-pass.md: undo for anything that can
  be reversed without harm to anyone else, and a confirming sheet only for
  what cannot.
- **Everything works without script.** Sheets use the HTML `popover`
  attribute, view transitions and the collapsing title are CSS, and the only
  script swaps a skeleton for content that loads late.

## Texture

Texture is used sparingly and always means the same thing. The guidance behind
these rules, the options that were tried and the measurements are in
[texture.md](texture.md).

1. Texture marks a part of an element, never the whole: it runs along one edge
   of the region that it marks, and never covers a page, a whole card or every
   chart.
2. Texture means one thing, everywhere: "outside normal". It marks a value
   beyond its limit, a stretch with no data, or a thing out of service. It is
   never decoration.
3. The common case stays plain. If most cells or rows would carry texture, the
   exception is marked instead.
4. Text never depends on texture. Words sit beside it, and each text colour is
   still measured against the darkest colour of any texture it could touch,
   and reaches 4.5:1.
5. A texture that carries meaning reaches 3:1 against what it sits on, and so
   does anything drawn over it. The meaning is also given in words.
6. Reduced transparency, more contrast and print turn the texture into a flat
   or solid line; forced colours remove it and leave a border or the words.
7. Texture is CSS gradients or an SVG pattern of a few hundred bytes, never a
   raster image.
8. An image placed over a textured region is a cut-out or has a transparent
   background, so that the texture shows round its shape. An image with an
   opaque square or rectangular background is never placed over texture;
   where an image must keep its background, the texture is kept away from it.

The packs ship one motif, the edge strip: the region outside normal takes a
flat tint (the ink at 4 per cent in light and 5 per cent in dark), and a 5 px
strip of 45° stripes in the ink at 48 to 50 per cent runs along one edge only.
Warning colour stays on the limit line and the word. The browser check's
texture warnings, designed but not yet built, are listed in texture.md.

## Content and voice

Every string follows the app template's `docs/COPY.md` and the owner's voice:
full sentences in Australian English, an actor in each sentence, and a remedy
introduced by the condition under which it applies. Strings an agent invents
are drafts until the owner has approved them.

## Accessibility

The bar is WCAG 2.2 AA, measured rather than claimed. Each app's browser
check covers the rules above at 1280 and 390 px, in light and dark. APCA
values are recorded for information alongside the WCAG ratios; APCA is not
yet a standard.
