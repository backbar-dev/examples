# Texture

The owner found Datasheet's graph paper unpleasant and asked for texture that
is more subtle: texture that occupies part of an element, or that is used for
emphasis. This note sets out what published guidance says about texture in
interfaces, the rules Backbar takes from it, and how version 4.1 applies them
to Datasheet and Chartroom. The comparison pages are
`design-directions/v4-1.html` and `design-directions/v4-2.html`.

**Status: decided on 7 December 2026.** The owner chose where texture goes
(Datasheet option A and Chartroom option B, from version 4.1) and the motif
(the edge strip, from version 4.2), and added a rule about images over
texture. The packs ship the edge strip, described in "The pack texture motif"
below. The other options in versions 4.1 and 4.2 are superseded and are kept
only as the record of what was tried. The rules below are now principles, in
[principles.md](principles.md).

## What the guidance says

Read on 7 December 2026.

- **Legibility comes first, and contrast is measured at the texture's worst
  point.** WCAG's failure technique [F83](https://www.w3.org/WAI/WCAG22/Techniques/failures/F83)
  fails text over a background image when the text does not contrast with the parts of the image
  nearest it, and its test is to check the darkest or lightest part. The
  [Understanding page for 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
  exempts pure decoration, and sends charts and patterns that carry meaning to 1.4.11, which asks
  for 3:1 for graphical objects that are needed to understand the content.
- **Grain shifts measured contrast.** Figma's [note on film grain](https://www.figma.com/resource-library/film-grain/)
  warns that a grain pass can take body text below the WCAG minimum. Smashing Magazine's long-standing
  advice on [textures in web design](https://www.smashingmagazine.com/2011/10/whys-hows-textures-web-design/)
  is never to trade legibility for texture. The practitioner guides agree that grain belongs on large,
  quiet areas or raised surfaces, not behind small text, tables or code.
- **Apple keeps busy surfaces away from text.** The HIG's
  [materials](https://developer.apple.com/design/human-interface-guidelines/materials) guidance asks for
  thicker materials behind text, the regular rather than the clear glass where what lies behind could
  hurt legibility, and no stacking of light materials. Texture is a property of a surface chosen for
  its job, not a pattern laid over everything.
- **In charts, grids are non-data ink, and hatching vibrates.** Tufte's *The Visual Display of
  Quantitative Information* counts heavy grids and cross-hatching among chart junk, and describes the
  moiré "vibration" that close parallel lines produce. The EU's
  [data visualisation guide](https://data.europa.eu/apps/data-visualisation-guide/chart-junk-and-data-ink-origins)
  summarises the same point: remove the grid, or mute it so far that it recedes. A full-field grid
  behind every chart is exactly what this warns against.
- **Hatching works when it means one thing.** Charts use hatching for land and cross-hatching for
  foul ground; engineering drawings use it for a cut section; print and cartography reserve it for a
  region that differs in kind. In each case the pattern marks an area, not the whole sheet. This point
  is drawn from those conventions; no single source was read today.
- **Linear and Stripe.** Both are often cited for subtle noise or grain on raised and marketing
  surfaces. Neither publishes guidance on it, and nothing here rests on that claim.

## The rules

These eight rules are adopted as principles 22 and 23 in
[principles.md](principles.md).

1. **Texture marks a part, never the whole.** It occupies one edge of the
   region that it marks. It never covers a page, a whole card or every chart.
2. **Texture means one thing, everywhere: "outside normal".** It marks a value
   beyond its limit, a stretch with no data, or a boat out of service. No
   texture is decoration.
3. **The common case is plain.** If most cells or panels would carry the
   texture, it has become background: mark the exception instead.
4. **Text never depends on texture.** Words sit beside a texture or on a
   knock-out. The build still measures each text colour against the darkest
   pixel of any texture it could touch, and it must reach 4.5:1.
5. **A texture that carries meaning reaches 3:1, and so does anything drawn
   over it.** That applies to hatching that marks a state, and to a trace that
   crosses a hatched band. The meaning is also given in words.
6. **Fallbacks.** Reduced transparency, more contrast and print replace a
   texture with a flat tone. Forced colours replaces it with a border or with
   nothing, and the words remain.
7. **Cheap.** CSS gradients or an SVG pattern, a few hundred bytes each; no
   raster images.
8. **No opaque box over texture.** An image placed over a textured region is a
   cut-out or has a transparent background, so the texture shows round its
   shape; an image with an opaque square or rectangular background is never
   placed over texture. Where an image must keep its background, the texture
   is kept away from it.

## The pack texture motif

The packs ship one motif, the edge strip, and no other texture.

| Part | Light | Dark |
|---|---|---|
| The region that is outside normal | A flat tint: the ink at 4 per cent over the surface | The ink at 5 per cent |
| The strip | 5 px on one edge only, of 45° stripes 2.5 px wide in every 5 px, in the ink at 48 per cent | The ink at 50 per cent |
| Where the strip runs | Datasheet: the outer edge of the band beyond a limit, on a panel that has crossed it, and the foot of a stretch with no data. Chartroom: the left edge of the cell for a boat out of service | The same |
| Contrast | The strip reaches 3.14:1 against its region | 3.54:1 |
| Reduced transparency, more contrast, print | The strip becomes a solid line of the same colour | The same |
| Forced colours | The strip is removed. In Chartroom, the cell takes a 5 px solid border in the system text colour; in Datasheet, the limit line and the word remain | The same |

Warning colour appears only on the limit line and the state's word, never on
the textured region. The pack contract takes this as `texture: edge`; a pack
either uses it or has no texture.

## The browser check: texture (designed, not built)

These items belong in the browser check that already runs on every page at
390 and 1280 px in light and dark. Each one is a warning, never a failure,
because a design choice is documented rather than policed.

| Warning | How the check finds it |
|---|---|
| A texture covers a whole element or the page | Sum the area of every box whose computed `background-image` holds a repeating gradient or a pattern, and every SVG shape filled with a `pattern`; warn when one covers more than a quarter of its element's area or appears on the `body` or `main` |
| The common case is textured | Among sibling cells or rows, warn when more than half carry a texture |
| Text over texture below AA | For each text element that overlaps a textured box, compute its contrast against the darkest colour in the texture (the stripe colour mixed as it is drawn), and warn below 4.5:1 |
| An opaque image over texture | For each `img`, `picture`, `svg` image, `canvas` or `video` whose box overlaps a textured box drawn beneath it: warn when the image or any wrapper between it and the texture has an opaque computed `background-color`, or when the image is a raster with no transparency. A same-origin raster is sampled through a canvas: a JPEG, or a PNG or WebP whose four corner pixels are all fully opaque, counts as having an opaque rectangular background |
| A texture with no fallback | Emulate reduced transparency, more contrast, forced colours and print, and warn when any textured box still draws its pattern |

## Version 4.1: placement (superseded; Datasheet A and Chartroom B decided)

**Datasheet.** The graph paper is removed. Each plot keeps a baseline and an
hour scale of ticks along its foot: the scale survives, the field does not.
Three ways of using texture were rendered:

| Option | Texture | Where |
|---|---|---|
| A, beyond the limit | Warning-tinted hatching | Only in the band above the limit, and only on a panel whose value has crossed it; grey cross-hatching on the stretch of a trace with no recent samples |
| B, attention | A hatched strip | Across the top of a panel that has crossed its limit or gone quiet, and down the edge of a silent service's row |
| C, grain on raised | A fine matte grain | Only on the title block and on a panel that needs attention |

**Chartroom.** The graticule behind the whole availability grid fails rule 1
and is removed in every option. Three treatments of the remaining hatching
were rendered:

| Option | Texture | Where |
|---|---|---|
| A, hatching only | Hatching and cross-hatching as in version 4 | Booked sessions and the boat out of service |
| B, the exception only | Cross-hatching | Only the boat out of service; booked sessions are a plain buff tone with their word |
| C, a ruler for time | Hatching as in A, plus hour ticks | A scale of hour ticks along the foot of each session heading |

## Measurements over texture

| Texture | Light | Dark |
|---|---|---|
| Datasheet grain: ink on its darkest pixel | 13.15 | 10.34 |
| Datasheet grain: muted text on its darkest pixel (plain: 5.97 and 7.57) | 4.79 | 5.94 |
| Datasheet trace crossing the warning hatch | 3.33 | 3.14 |
| Datasheet attention strip (warning) against the panel | 4.44 | 7.38 |
| Chartroom: ink on the darkest hatch line | 9.53 | 6.21 |
| Chartroom: ink on the buff tone | 15.0 | 10.97 |
| Chartroom ruler ticks against the panel | 5.76 | 7.39 |

Every rendered view of every option was also measured in Chromium at 390 and
1280 px, in light and dark. None had text below AA, a symbol below 3:1, a small
target or sideways scroll. The six option stylesheets come to 5.4 KB together,
and the two grain files to 0.6 KB; a pack ships one option, between 0.2 and
1.5 KB.

## Recommendation in version 4.1 (decided)

The owner chose both recommendations; the motif was then replaced in version
4.2.

- **Datasheet: option A.** Its texture appears only where a value is outside
  normal, which is what an operator scans for. It also uses hatching with the
  same meaning as Chartroom. Option B is the quieter alternative if even that
  feels too much inside the plots.
- **Chartroom: option B.** Booked sessions are the common case, so hatching
  them made the grid a texture field again. Leaving only the boat out of
  service hatched puts the texture on the exception, and the buff tone with
  its word still separates booked from free.

## Version 4.2: the motif (decided: the edge strip; the other motifs superseded)

The owner chose Datasheet option A and Chartroom option B for where texture
goes, and found the motif unattractive: thin hatching on a yellow ground. In
version 4.2 the placement is unchanged and the yellow ground is gone. Warning
colour appears only on the limit line and the word, and every texture is a
neutral in the element's own hue. Five motifs were rendered for exactly those
spots (`design-directions/v4-2.html`).

| Motif | What is textured | Contrast of the texture | Stands on its own at 3:1 |
|---|---|---|---|
| 1. Tone-on-tone stripes | Soft 8 px bands at 45° across the region; in Chartroom, only the cell's first 72 px | 1.17 to 1.22 | No: it relies on the word and the limit line |
| 2. An edge strip | A faint tint over the region, and a 5 px striped strip on one edge only | 3.14 to 3.54 | Yes |
| 3. A halftone fade | Dots dense at one end, fading to nothing | 1.52 to 1.73 | No |
| 4. A corner notch | A faint tint, and one solid triangle in a corner | 3.14 to 3.54 | Yes |
| 5. A tint and a swatch | A flat tint, and a small patterned swatch beside the state's word | 3.42 to 3.91 | Yes |

Text over each motif stays well above AA: ink on the darkest pixel is at least
7.61:1, and muted text on the soft tint at least 4.92:1. The trace crossing the
darkest region reaches at least 4.02:1, and the limit line on the tint at least
3.79:1.

**What the research supports.** Keeping texture beside words rather than under
them is well supported, by WCAG's worst-point test and by every guide on grain
and texture. That favours the edge strip, the notch and the swatch. Tufte's
warning about the vibration of close parallel lines is about exactly the thin
hatching that was rejected; wide soft bands or a single solid shape avoid it.
The swatch beside a word comes from map and print legends.

**Where the evidence is thin.** No study was found that compares edge strips,
notches or halftone fades in an interface. The choice rests on the contrast
rules, the conventions and the renders. A short test with the club's operators
would settle it.

**Recommendation, which the owner chose: 2, the edge strip, in both packs.** It keeps the texture to
5 px on one edge, so it is never under a word or a trace. It carries the meaning
at 3:1 by itself, and it falls back to a solid edge. Merged into the packs as
they would ship, Datasheet comes to 59.8 KB (14.8 KB compressed) and Chartroom
to 57.3 KB (14.2 KB compressed), both within budget. The corner notch is the
bolder alternative, and the tint with a swatch the calmest.

Version 4's Datasheet also had its time axis squeezed to share a line with the
limit label, so "now" sat at about four-fifths of the width. The limit label
now sits above each plot and the axis spans it.
