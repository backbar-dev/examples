# What the published design systems say

This note summarises the published guidance that the Backbar design
principles rest on. It covers Material Design 3, Apple's Human Interface
Guidelines, the GOV.UK Design System, the Australian Government's design
systems, IBM Carbon, Microsoft Fluent 2, Atlassian, WCAG 2.2 and APCA, and
keeps to what matters for small apps made of forms and lists for busy
professionals. The pages were read on 7 December 2026. A fact marked
*unverified* comes from earlier knowledge rather than a page read that day.

Two sources could not be read as pages. Material 3's site renders only in a
browser, so its numbers come from Google's own token files in
`@material/web` 2.4.1 and from `material-color-utilities`. Apple's guidelines
were read through the JSON behind each page.

## The sources

| System | Where | Status |
|---|---|---|
| Material Design 3 | [m3.material.io](https://m3.material.io), [token files](https://unpkg.com/@material/web@2.4.1/tokens/versions/v0_192/_md-sys-typescale.scss), [colour roles](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts) | Current; a 2026 colour specification is now the library's default |
| Apple Human Interface Guidelines | [Dark mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode), [Colour](https://developer.apple.com/design/human-interface-guidelines/color), [Typography](https://developer.apple.com/design/human-interface-guidelines/typography), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) | Current |
| GOV.UK Design System | [Type scale](https://design-system.service.gov.uk/styles/type-scale/), [Spacing](https://design-system.service.gov.uk/styles/spacing/), [Layout](https://design-system.service.gov.uk/styles/layout/), [Error summary](https://design-system.service.gov.uk/components/error-summary/), [Validation](https://design-system.service.gov.uk/patterns/validation/) | Current; no dark mode |
| Australian Government | [GOLD](https://designsystemau.org) (the community successor to the DTA's system, dormant since 2021); [AgDS](https://design-system.agriculture.gov.au/about) (the Agriculture Design System, built on GOLD and maintained in 2026) | AgDS is the living descendant; it is a department's system, not a whole-of-government one |
| IBM Carbon | [Spacing](https://carbondesignsystem.com/elements/spacing/overview/), [Type sets](https://carbondesignsystem.com/elements/typography/type-sets/), [Colour and themes](https://carbondesignsystem.com/elements/color/overview/), [Data table](https://carbondesignsystem.com/components/data-table/style/), [Motion](https://carbondesignsystem.com/elements/motion/overview/) | Current |
| Microsoft Fluent 2 | [Typography](https://fluent2.microsoft.design/typography), [Layout](https://fluent2.microsoft.design/layout), [Colour](https://fluent2.microsoft.design/color), [Elevation](https://fluent2.microsoft.design/elevation) | Current |
| Atlassian | [Colour](https://atlassian.design/foundations/color), [Elevation](https://atlassian.design/foundations/elevation), [Spacing](https://atlassian.design/foundations/spacing), [Typography](https://atlassian.design/foundations/typography) | Current |
| WCAG 2.2 | [W3C Recommendation](https://www.w3.org/TR/WCAG22/) | The conformance standard |
| APCA | [Introduction](https://github.com/Myndex/apca-introduction); [WCAG 3 text contrast](https://www.w3.org/WAI/WCAG3/) | A candidate for WCAG 3, not adopted; WCAG 3 says its contrast method is yet to be decided |

## Type

| System | Body text | Headings |
|---|---|---|
| GOV.UK | 19 px on a 25 px line, on every screen; 16 px for small print | 24, 36 and 48 px, shrinking to 27 and 32 px on phones |
| AgDS | 16 px (its `sm`); 14 to 48 px in seven steps | Line heights on a 4 px grid |
| Material 3 | 16 px on 24 (body large); 14 on 20 (body medium) | 24 to 32 px headlines; 36 to 57 px display |
| Apple | 17 pt on iOS, 13 pt on macOS | Avoid the ultralight, thin and light weights |
| Carbon | 14 px on 20 for product screens, 16 px for expressive pages | 14, 20, 28, 32, 42 and 54 px |
| Fluent 2 | 14 px on 20 | 20 to 40 px titles; 68 px display |
| Atlassian | 14 px on 20; 16 px on 24 for long text | 12 to 32 px, bold |

The systems built for dense office tools (Carbon, Fluent and Atlassian) set
body text at 14 px. The systems built for the public and for reading (GOV.UK,
Material's body large and Apple's iOS default) set it at 16 to 19 px. All of
them keep a fixed, short list of sizes and set line height from it.

## Spacing and layout

Every system uses a fixed spacing scale on a 4 or 8 px base: Carbon's runs 2,
4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96 and 160 px; Atlassian's and AgDS's
are close to it; Fluent adds 2, 6 and 10 px for icons; GOV.UK uses 5 px steps
that shrink on phones. Carbon asks designers not to step off the scale.

Only GOV.UK gives a line length: content sits in a two-thirds column, and
lines should run to no more than about 75 characters. Apple asks for
readable widths without a number. GOV.UK's maximum page width is 1,020 px.

## Colour roles and contrast

The systems name colours by what they do, not by what they look like.
Atlassian's names run property, role, emphasis and state
(`color.background.danger.bold.hovered`); Fluent separates global colours
from alias tokens named by purpose; Material assigns each role a tone from a
tonal palette; Apple's system colours are semantic, with background and label
levels. Every system holds text to WCAG 2.2's 4.5:1, and borders, controls
and focus rings to 3:1. Apple asks for 7:1 for custom colours where it can,
especially for small text. Every system also says that colour must never be
the only signal.

## Dark mode

This is where the sources say most about why a dark theme looks muddy.

- **No pure black, and elevation by lightness.** Material's dark surface sits
  at tone 6, and its containers step up through tones 4, 10, 12, 17 and 22.
  Carbon's dark layers each become one step lighter as they rise; Atlassian
  says that in dark mode the higher the surface, the lighter it looks,
  because shadows are hard to see; Apple has a dimmer base set and a
  brighter elevated set. Fluent is the exception: it keeps shadows, stronger
  in dark (28 per cent against 14).
- **No pure white text.** Atlassian's dark text is `#C7D1DB`; Material uses
  tone 90 and, in its older guidance, white at 87 per cent, because pure
  white appears to bleed. Carbon, Fluent and AgDS do allow white.
- **Brand colours become lighter and softer.** Material's primary moves from
  tone 40 to tone 80; Atlassian's link blue moves from `#0C66E4` to `#579DFF`;
  AgDS's action blue moves from `#00558b` to `#9ee8ff`; Apple's dark and
  increased-contrast variants are lighter. Material's dark-theme guidance
  says saturated colours "visually 'vibrate'" on dark backgrounds.
- **Every token has its own dark value.** Apple, Atlassian and AgDS treat dark
  mode as a second, parallel set of colours, not a transformation of the
  light set; Apple says dark colours are not inversions.
- **State colours change too.** AgDS's error red moves from `#d10000` to
  `#ff4f4f`; Atlassian's danger text in dark is `#FF9C8F`.

### Why the current Gas dark mode looks muddy

The Gas generator makes dark mode by mixing colours in sRGB: each tint is the
palette colour mixed 78 per cent towards a teal-tinted near-black, the
surface is that ground with 7 per cent white, and the light-mode fills are
reused at full strength. Measured on the template's default palette:

- **The tints change hue and lose their colour.** The yellow highlight's tint
  moves from hue 87° to 113° in OKLCH, so it reads as olive; the orange
  accent's tint moves from 58° to 73°, and both end at a chroma of about
  0.02, so they read as brown and grey. Mixing a warm colour with a cool
  dark ground in sRGB produces exactly this.
- **The fills stay saturated and mid-toned.** The main teal (`#2a9d8f`) sits
  at an OKLCH lightness of 0.63 in dark mode, neither light nor dark, and
  fills the masthead strip, the footer and the primary button. Orange and
  coral fills stay at full chroma and glow against the page.
- **The button shadow turns yellow.** The primary button's hard shadow takes
  the highlight colour in dark, so every main action sits on a glowing
  yellow offset.
- **Nothing sets lightness on purpose.** Because each colour is mixed rather
  than placed at a chosen lightness, the steps between page, card, tint and
  rule vary with the palette.

The method that every source points to instead is to define each hue as a
ramp of perceptual lightness steps at a controlled chroma, give each role a
fixed step in each mode, and check every pair. The Backbar principles adopt
it, using OKLCH as the perceptual space.

## Density

Carbon names five table row heights (24, 32, 40, 48 and 64 px) and sizes its
header row to match. Apple's default touch target is 44 by 44 points, and
Fluent's is 44 px on the web. WCAG 2.2's minimum (SC 2.5.8, AA) is 24 by 24
CSS px with spacing exceptions. Fluent prefers space to separator lines for
grouping.

## Forms and errors

GOV.UK goes furthest. Validation runs when the form is sent, not when a
person leaves a field. A page with any error shows an error summary at the
top of the main content, above the heading, with focus moved to it and a
link from each item to its field; the page title starts with "Error:". Each
field's message sits after its hint, with a red bar beside the field, says
what went wrong and how to put it right in the same words as the summary,
and avoids "please", "sorry", "valid" and "invalid". The person's answers are
never cleared. WCAG 2.2 requires errors to be identified in text (SC 3.3.1)
and a correction to be suggested where one is known (SC 3.3.3), and asks that
nothing already entered has to be entered again (SC 3.3.7).

## Tables and lists

Carbon's column headings are 14 px semibold, and its striped rows use a
layer colour. GOV.UK and Carbon both align numbers to the right. Every
system keeps lists of records as rows rather than cards.

## Focus and states

WCAG 2.2 requires a visible focus indicator (SC 2.4.7, AA) that is not hidden
by other content (SC 2.4.11, AA); SC 2.4.13 (AAA) asks for an indicator at
least 2 px thick with a 3:1 change. GOV.UK pairs yellow with black so that
one of the two always stands out on any background; Carbon uses white in
dark themes; AgDS uses purple. Atlassian keeps selected and focused states
apart.

## Motion

Material's short durations run from 50 to 200 ms, with a standard easing of
`cubic-bezier(0.2, 0, 0, 1)`. Carbon separates productive motion (70 to
110 ms, for buttons, menus and tables) from expressive motion (240 to 400 ms,
for page-level moments). Apple asks for brief, purposeful motion that people
can switch off, and none on frequent actions. Every system offers a static
alternative.

## Content and voice

GOV.UK's error wording rules are the most specific: say what happened and
what to do, in plain words, without apology. Apple and Atlassian ask for
labels that describe the action. These match the Backbar copy rules.

## Accessibility

WCAG 2.2 AA is the shared bar: 4.5:1 for text and 3:1 for large text (24 px,
or 18.66 px bold), 3:1 for controls and graphics, text that survives the
SC 1.4.12 spacing overrides, visible focus and 24 px targets. APCA rates
contrast by lightness difference and text size (Lc 90 preferred and Lc 75
minimum for body text), and it is more demanding than WCAG 2 on dark
backgrounds, but the W3C has not adopted it. Backbar measures WCAG 2.2 ratios
as the rule and records APCA values for information.

## Where the sources agree and differ

| Topic | They agree | They differ |
|---|---|---|
| Body size | A fixed scale, with line height set from it | 14 px for dense office tools; 16 to 19 px for public and reading |
| Spacing | A 4 or 8 px base and a short list of steps | GOV.UK's 5 px steps that shrink on phones |
| Line length | Keep it short | Only GOV.UK gives a number (about 75 characters) |
| Dark surfaces | Never pure black; higher surfaces are lighter | Fluent keeps shadows; AgDS uses a navy page |
| Dark text | Off-white for long reading | Carbon, Fluent and AgDS allow white |
| Dark brand colours | Lighter, less saturated tones of the same hue | Fluent darkens its brand fill slightly |
| Errors | Text beside the field, never colour alone | GOV.UK alone prescribes a summary, focus and the title prefix |
| Focus | A thick ring with 3:1 contrast | Yellow and black, white, or purple |
| Motion | Short, eased and optional | Material and Carbon give numbers; Apple and Fluent do not |
