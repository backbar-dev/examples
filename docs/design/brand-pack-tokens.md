# Brand pack token specification

This is a proposal for version 2 of the brand pack contract
(`vps-site-brands/CONTRACT.md`). Version 1 lets a pack set colours, a heading
font, a header motif and section colours, and lets the app generator derive
its own colours from five palette entries. Version 2 gives sites and apps one
set of names, derives both modes properly, and lets a pack set type, corners,
density and motion, so that two organisations' apps can differ in more than
colour. Nothing here is built yet; it needs the owner's yes before it goes
into the contract, the generator and the templates.

[principles.md](principles.md) sets the limits that every value below must
stay within.

## What a pack declares

A pack's `brand.yaml` declares choices. The generator turns them into
`brand.css`, with every token in light and in dark, and a pack never writes
dark colours by hand.

```yaml
name: southbay
organisation: South Bay Sailing Club
short_name: South Bay

colour:
  primary: "#1f2a44"      # the main colour: buttons, links, the band
  highlight: "#d5a72f"    # marks: the current page, the focus halo, one word
  accents: ["#b5302a", "#2f6f62", "#4a78a8"]  # sections, illustrations
  neutral: "#1f2a44"      # the hue that tints greys; chroma is set below
  neutral_chroma: 0.012   # 0 to 0.02; above that, greys read as coloured
  paper: "#f7f7f5"        # optional: the light page colour
  band: "#1f2a44"         # optional: the header band, if not primary
  footer: band            # band, surface-2 or primary

type:
  heading: Source Serif 4     # served by vps-site-brands or shipped in fonts/
  body: Atkinson Hyperlegible Next
  figures: ""                 # optional monospaced face for codes and IDs
  body_size: 17               # 16 to 19
  heading_weight: 600         # 500 to 800
  heading_tracking: -0.01em   # -0.03em to 0
  label_case: upper           # none or upper, for table headings and eyebrows

shape:
  corner: 2                 # 0 to 16 px; the three radii derive from it
  control: corner           # corner or pill
  border: 1                 # 1 or 2 px for controls and fields
  masthead: rule            # band, shell or rule
  highlight_style: italic   # marker, underline or italic
  illustrations: none       # shapes or none
  primary_button: flat      # flat, lip or offset

density: default            # compact, default or comfortable
motion: productive          # productive (100 to 150 ms) or expressive (up to 240 ms)
dark: true                  # whether apps follow the device into dark mode
motif: plain                # pinstripes, dots or plain, as now
section_colours: [...]      # as now
line_colours: [...]         # as now
```

Every field is checked, and an unknown field is an error, as in version 1.

## The tokens the generator writes

All colour tokens are written as `#rrggbb` for light in `:root` and for dark
inside `@media (prefers-color-scheme: dark)`. A site reads the dark block only
when it sets `data-brand-dark`, which by the owner's decision it does not.

### Neutrals

| Token | Role | Light | Dark |
|---|---|---|---|
| `--brand-ground` | The page | 0.985, or `paper` | 0.20 |
| `--brand-surface` | Cards, fields, the masthead | 1.00 | 0.24 |
| `--brand-surface-2` | Panels, menus, dialogs, a secondary button | 0.965 | 0.28 |
| `--brand-ink` | Text | 0.24 | 0.93 |
| `--brand-muted` | Secondary text | Solved to 5:1 | Solved to 6:1 |
| `--brand-rule` | Dividers | 0.89 | 0.34 |
| `--brand-edge` | Field and control borders | Solved to 3:1 | Solved to 3:1 |

The numbers are OKLCH lightness, on the neutral hue at the pack's chroma.
"Solved" means the generator moves the lightness until the pair passes
against the ground and both surfaces.

### Brand colours

For each of `primary`, `highlight`, `accent-1`, `accent-2` and `accent-3`:

| Token | Role | Light | Dark |
|---|---|---|---|
| `--brand-<role>` | The fill | The seed, darkened in OKLCH until its text and its contrast with the page reach 4.5:1 (the highlight stays as given) | 0.78, chroma at most 0.11, solved to 4.5:1 against the page |
| `--brand-on-<role>` | Text on the fill | White or ink | The role's hue at 0.20 |
| `--brand-<role>-tint` | A tinted background | 0.955, chroma at most 0.035 | 0.31, chroma at most 0.045 |

Also `--brand-primary-deep` (a darker tone for a button's lip or hover),
`--brand-link` (links in text, the primary unless the pack names another
role), `--brand-band` and `--brand-on-band`, `--brand-footer` and
`--brand-on-footer`, `--brand-focus` and `--brand-focus-halo`, and
`--brand-shadow`.

### States

`--brand-success`, `--brand-warning` and `--brand-danger`, each with `-ink`
and `-tint`, and `--brand-on-danger`. They are fixed hues for every pack,
with their own tones in each mode, as in version 1.

### The site template's names

Block keeps its version 1 names as aliases written from the same values:
`--brand-accent` is `--brand-primary`, `--brand-accent-ink` is
`--brand-on-primary`, `--brand-band-ink` is `--brand-on-band`,
`--brand-band-deep` and `--brand-footer-ink` follow the footer, and
`--brand-accent-tint` with `--brand-accent-tint-ink` follow the primary tint.
The aliases can be retired once Block reads the new names.

### Type, shape, density and motion

| Token | From | Values |
|---|---|---|
| `--brand-font-heading`, `--brand-font-body`, `--brand-font-figures` | `type` | Font stacks, with the face first |
| `--text-body` and the steps around it | `type.body_size` | Within the ranges in principles.md |
| `--brand-heading-weight`, `--brand-heading-tracking` | `type` | 500 to 800; -0.03em to 0 |
| `--radius-s`, `--radius-m`, `--radius-l` | `shape.corner` | `corner` / 2, `corner`, `corner` × 1.5 (capped at 28 px) |
| `--brand-control-radius` | `shape.control` | `--radius-m`, or 999px for pills |
| `--border` | `shape.border` | 1 or 2 px |
| `--control-h`, `--row-pad` | `density` | 40, 48 or 52 px; `--space-3` or `--space-4` |
| `--motion-fast`, `--motion-page`, `--motion-ease` | `motion` | 110 and 150 ms with `cubic-bezier(0.2, 0, 0.38, 0.9)`; or 150 and 240 ms with `cubic-bezier(0.2, 0, 0, 1)` |

Motion tokens are written from `motion`, as set out in motion.md:
`--dur-fast`, `--dur-med` and `--dur-slow` (110, 150 and 240 ms when
productive; 150, 250 and 350 ms by default; 200, 300 and 450 ms when
expressive), and `--ease-std`, `--ease-enter` and `--ease-exit` (Material 3's
standard and emphasised curves, or Carbon's productive curve for a productive
pack).

Version 2 adds three layout choices: `navigation` (`top`, `sidebar` or
`rail` on wider screens; phones always take a bottom tab bar), `lists`
(`inset`, `rows` or `ruled`) and `texture` (`none`, `hatch` or `chart`), the
last of which decides how a pack marks what cannot be chosen.

The keyword choices (`masthead`, `highlight_style`, `illustrations`,
`primary_button`, `label_case`) each switch a short, fixed block of rules that
the templates ship. A pack chooses among them; it cannot add rules of its
own, so every app built on a pack still meets the principles.

The body font is a new freedom. Version 1 keeps app body text in Atkinson
Hyperlegible Next. Version 2 would allow Atkinson Hyperlegible Next, Public
Sans, IBM Plex Sans or Source Sans 3, each of which has open counters, clear
figures and a licence that allows self-hosting. Whether to allow this is a
decision for the owner.

## The checks

The contract test (`contract.Module`) and `make generate` run the same
checks, and fail with a sentence that names the token, the mode and the
ratio.

1. **Every text pair, in light and in dark, reaches 4.5:1.** The pairs are:
   ink on the ground, the surfaces and every tint; muted on the ground, the
   surfaces and the primary tint; the link on the ground and the surface;
   each fill's text on the fill; band and footer text on the band and footer;
   each state's ink on its tint and on the surface; text on the danger fill.
2. **Muted text reaches 5:1 in light and 6:1 in dark.**
3. **Non-text pairs reach 3:1:** the edge on the ground and both surfaces;
   the focus ring on the ground and the surface; the primary fill and each
   state fill against the surface.
4. **Dark mode has no pure black and no pure white:** the ground's OKLCH
   lightness is at least 0.17 and the ink's at most 0.95.
5. **Dark surfaces step up:** the surface is lighter than the ground, and
   the second surface lighter than the first.
6. **Dark fills stay soft:** no dark fill has an OKLCH chroma above 0.13.
7. **Hues hold:** each dark tint is within 5° of its seed's hue, so that no
   tint turns brown or olive.
8. **Type, shape, density and motion values fall within the ranges** in
   principles.md, and each named font is served or shipped with its licence.
9. **APCA values are recorded, not enforced.** The generator writes each
   pair's APCA Lc beside its WCAG ratio in the stylesheet's opening comment.

The proof that the method works on real choices is the four demonstration
directions in [directions.md](directions.md): every pair in all four passes in
both modes, with the numbers given there.
