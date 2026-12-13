# How contemporary design languages achieve cohesion

This is the second research pass, written on 7 December 2026 after the owner
found version 2 of the demonstration's design too close to a government
website and the rounded badge cheap. The first pass ([research.md](research.md))
read the public-sector systems for accessibility rules. This one reads the
product design languages that people currently admire, to find out what
makes each of them look like one thing, and what separates that from the
generic look.

The findings feed the third iteration of the directions, in
[directions-3.md](directions-3.md). Everything here is in our own words; the
few figures quoted are the systems' published values.

## Sources and what could be read

Three research lanes read the primary sources in parallel. Many design-system
sites now render in JavaScript and return nothing to a plain fetch, so where a
page came back empty the lane read the system's own source code or the data
behind the page instead, and says so below. A claim marked *inferred* was not
read in a primary source.

| System | Version or date read | What could be read | What was used where the page was empty |
|---|---|---|---|
| Material 3 Expressive | Launched 13 May 2025 ([blog.google](https://blog.google/products/android/material-3-expressive-android-wearos-launch/)); the research article ([design.google](https://design.google/library/expressive-material-design-google-research)) | The launch post and the research article | m3.material.io was unreadable. The values come from Google's own token sources: [material-components-android docs](https://github.com/material-components/material-components-android/tree/master/docs/theming) and the AndroidX Compose `tokens/*.kt` and `MaterialShapes.kt` files |
| Apple Liquid Glass and the HIG | HIG Materials changed 9 June and 9 September 2025; Typography 16 December 2025; WWDC25 sessions [219](https://developer.apple.com/videos/play/wwdc2025/219/) and [356](https://developer.apple.com/videos/play/wwdc2025/356/); [iOS 27](https://www.apple.com/os/ios/) (June 2026) | The session transcripts and the iOS page | The HIG pages are rendered in JavaScript; the lane read the JSON behind them, which carries the full text and change logs |
| Microsoft Fluent 2 | [fluent2.microsoft.design](https://fluent2.microsoft.design) (undated); Microsoft Learn [Acrylic](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic) (3 December 2026) and [Mica](https://learn.microsoft.com/en-us/windows/apps/design/style/mica) (22 July 2026) | The guidance pages, which mostly omit numbers | The `microsoft/fluentui` token and component source |
| Vercel Geist | [vercel.com/geist](https://vercel.com/geist/materials) (undated) | The guidance text | The page's own CSS for every value |
| Linear | [A design reset](https://linear.app/now/a-design-reset) (27 March 2024), [How we redesigned the Linear UI](https://linear.app/now/how-we-redesigned-the-linear-ui) (28 March 2024), [A calmer interface](https://linear.app/now/behind-the-latest-design-refresh) (12 March 2026) | All three | Linear publishes almost no values |
| Stripe | [Designing accessible color systems](https://stripe.com/blog/accessible-color-systems) (October 2019); [Stripe Apps design](https://docs.stripe.com/stripe-apps/design) and [style](https://docs.stripe.com/stripe-apps/style) | All | The token tables, from the page HTML |
| Shopify Polaris | Version 12 and the 2025 web components ([s-badge](https://shopify.dev/docs/api/app-home/latest/web-components/feedback-and-status-indicators/badge)) | The archived [Shopify/polaris](https://github.com/Shopify/polaris) repository (last push 11 September 2026), whose guidance is in `.mdx` files; polaris.shopify.com now redirects to shopify.dev | The token and component source |
| Atlassian | Refresh announced [4 October 2024](https://community.developer.atlassian.com/t/a-visual-refresh-of-our-ui-foundations-is-coming/84949); [update](https://atlassian.design/whats-new/atlassian-ui-refresh-updates) 22 April 2025; [icon system](https://www.atlassian.com/blog/design/behind-the-screens-building-atlassians-new-icon-system) 9 September 2025 | The foundations and usage pages | The published `@atlaskit` packages for exact values |
| Radix and shadcn/ui | [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale), [Radix Themes](https://www.radix-ui.com/themes/docs/components/theme); [shadcn/ui theming](https://ui.shadcn.com/docs/theming), [Tailwind v4 notes](https://ui.shadcn.com/docs/tailwind-v4), [shadcn create](https://ui.shadcn.com/docs/changelog/2025-12-shadcn-create) (December 2025) | All | The `badge.css` and `badge.tsx` source on GitHub |
| Spotify Encore, Airbnb DLS | [Encore three years on](https://spotify.design/article/can-i-get-an-encore-spotifys-design-system-three-years-on) (December 2022); [Building a visual language](https://airbnb.design/building-a-visual-language/) (about 2016) | Both, through the Internet Archive, because spotify.design now redirects to a missing page and airbnb.design refused the fetch | |
| Things 3, Raycast, Notion, Arc | [Things features](https://culturedcode.com/things/features/), [MacStories review](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/) (2017); Raycast [2022](https://www.raycast.com/blog/a-fresh-look-and-feel) and [2026](https://www.raycast.com/blog/the-new-raycast) posts; Notion [page design update](https://www.notion.com/blog/updating-the-design-of-notion-pages) (18 March 2026) | All except Arc and Cultured Code's own design essay, which now returns a missing page | Arc has no design writing of its own; only secondary interviews exist, so nothing here rests on them |

The lanes also read the platform facts on translucency: [caniuse](https://caniuse.com/css-backdrop-filter),
[MDN on prefers-reduced-transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency),
[MDN on forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors),
the Chrome team's [note on blur cost](https://developer.chrome.com/blog/animated-blur),
a Firefox bug on [backdrop-filter jank on cheap Android phones](https://bugzilla.mozilla.org/show_bug.cgi?id=1732817),
and the Nielsen Norman Group's critique, [Liquid Glass Is Cracked](https://www.nngroup.com/articles/liquid-glass/)
(10 October 2025). For badges they read GOV.UK's Tag, Primer's Label, Carbon's Tag and
Atlassian's Lozenge, in source as well as in guidance.

## The systems, one at a time

Each section says what the interface is made of, how it shows depth, how its
corners, type, colour, motion, symbols and density work, and how it treats
small elements such as states, tags and counts.

### Material 3 Expressive (Google, 2025)

- **Material.** Flat, toned containers with no glass. The research behind the
  expressive update names its levers as shape, colour, motion, *containment*
  (grouping related things in a container of strong contrast) and *size*
  (making the key action larger). Google reports 46 studies with more than
  18,000 participants, and that people found the key element up to four
  times faster.
- **Depth.** Six elevation levels, expressed mostly by the tone of the
  container rather than by shadow (*inferred*: the elevation page could not be
  read, but the tokens are tonal).
- **Shape.** A corner scale of 0, 4, 8, 12, 16, 20, 28, 32 and 48 dp plus fully
  round, with 35 named shapes (cookies, clovers, bursts, a gem) that can morph
  into one another. Material publishes no rule for nesting corners.
- **Type.** The 2025 change gives every style an *emphasised* twin at the same
  size and a heavier weight. Emphasis comes from weight, never from size.
- **Colour.** Palettes are generated from a seed in the HCT space, so every
  tone of a hue has a predictable lightness. One colour is lifted to make one
  action stand out.
- **Motion.** The signature is the spring. Each speed has a *spatial* spring,
  which may overshoot slightly (damping 0.6 to 0.8), and an *effects* spring,
  which never overshoots, for colour and opacity.
- **Symbols.** Material Symbols are a variable font with fill, weight, grade
  and optical size, so a symbol can match the weight of the text beside it and
  fill when selected.
- **Small elements.** A badge is a 6 dp dot or a 16 dp count in the error
  colour. Chips are 32 dp high with an 8 dp radius and a 1 dp outline, and an
  elevated chip is only for use over an image.
- **How it coheres.** The research warns that flourishes must not cost
  function, and found that a strong minority of people preferred the calmer
  variants. Expressiveness is a small number of loud moments on a calm base.

### Liquid Glass and the 2025 Human Interface Guidelines (Apple)

- **Material.** Liquid Glass is the material of a *functional layer* that
  floats above the content: tab bars, toolbars, sidebars and controls. The
  guidelines forbid it in the content layer and ask for it sparingly on custom
  controls. Glass is never placed on glass. There are two kinds: *regular*,
  which blurs and adjusts what lies behind it and suits text, and *clear*,
  which is for controls over photographs and video and needs a dimming layer
  behind it when the content is bright.
- **Depth.** Two layers only, content and glass. Glass bends light (lensing)
  rather than simply blurring it, and its shadow strengthens over text and
  softens over light backgrounds. A soft or hard edge where content scrolls
  under a bar replaces a divider.
- **Shape: concentricity.** WWDC session 356 defines three kinds of shape: a
  *fixed* radius, a *capsule* (half the height), and a *concentric* radius,
  which is the parent's radius minus the padding between them. Everything nests
  inside the window, and the window inside the device's own corners. Corners
  that look pinched or flared are the sign that a nested shape is not
  concentric.
- **Type.** San Francisco at 17 pt for body text, 34 pt for the large title,
  and a December 2025 addition of emphasised weights at the same sizes. Thin
  weights are discouraged. The 2025 type is bolder and set to the left.
- **Colour.** Glass has no colour of its own; it takes colour from what is
  behind it. Tint is reserved for the primary action and for state, and only
  one control's background should be tinted. Over colourful content, bars stay
  monochrome.
- **Motion.** Glass behaves like a gel. Controls morph from one context into
  another (a menu grows out of its button), elements appear by changing their
  lensing rather than by fading, and tab bars shrink as the page scrolls.
- **Symbols.** SF Symbols come in nine weights that map one to one to the
  font's weights, so a symbol always matches the text beside it. Outline is the
  default; fill marks the selected tab.
- **Small elements.** The only badge is the red count on a tab, kept for
  critical information so that it keeps its force. State is one of the few
  legitimate uses of tint on glass.
- **Accessibility and 2026.** Reduce Transparency makes the glass frostier,
  Increase Contrast makes it mostly black or white with a border, and Reduce
  Motion turns off the elastic effects. After criticism, iOS 26.1 added a
  *Tinted* setting that raises opacity, and iOS 27 turned it into a slider
  from clear to fully tinted, with stronger edges and a solid backing under
  toolbars when content scrolls beneath them.

### Fluent 2 (Microsoft)

- **Material.** Three named materials. *Mica* is opaque and faintly tinted by
  the desktop wallpaper, the base of a long-lived window. *Acrylic* is frosted
  glass, for transient surfaces only: menus, flyouts and panes that overlap.
  *Smoke* is the translucent black behind a dialog. Microsoft advises against
  stacking acrylic, against acrylic panes that touch, and against accent-coloured
  text on acrylic.
- **Depth.** Shadows, in six steps, each made of a soft ambient layer and a
  sharper key layer below it (from 2 px for a card to 64 px for a dialog).
- **Shape.** 4 px by default, 2 px for anything under 32 px high, 8 or 12 px
  for large surfaces, and none where a component meets the screen's edge.
- **Type.** Segoe UI on Windows and the platform's own face elsewhere, with a
  ramp from 10 to 68 px. Emphasis is *strong* (600) or *stronger* (700) at the
  same size.
- **Colour.** Neutrals carry the interface; one brand colour per product is
  used sparingly and never on large areas; state colours are for information
  only and always paired with another cue.
- **Motion.** Curves rather than springs, 50 to 500 ms.
- **Symbols.** Fluent System Icons in *regular* and *filled*. Filled marks
  selection.
- **Small elements.** Badges come in six sizes and four appearances (filled,
  tint, outline and ghost), with the rule that sizes are never mixed in one
  place. Counts stop at 99 and a count of zero is hidden.
- **Translucency fallback.** Acrylic turns into a solid colour when the person
  has turned transparency off, when the battery saver is on, on low-end
  hardware, and in high contrast. Microsoft describes it as GPU-intensive.

### Geist (Vercel)

- **Material.** Eight named materials in two groups: four surfaces and four
  floating layers (tooltip, menu, modal, full screen). Each has its own radius:
  6 px for small things, 12 px for panels and menus, 16 px for full-screen
  layers.
- **Depth.** A 1 px ring at about 8 per cent black plus very faint layered
  shadows, not tone. Only two page backgrounds exist.
- **Type.** Geist Sans and Geist Mono. Headings are a single weight (600) and
  are tracked tighter as they grow: minus 6 per cent at 72 px, minus 4 per cent
  at 24 to 32 px. Labels use tabular figures.
- **Colour.** Ten scales of ten steps, each step with a fixed job (backgrounds,
  borders, fills, secondary text, primary text). The greys have no hue at all.
- **Small elements.** The most explicit rules of any system read. Badges are
  never clickable, one per row at most, one or two words, no stacked icons.
  A *status dot* (10 px, with an 8 px gap before its label) is kept for the
  life cycle of a deployment, and changes only when the state changes.

### Linear

- **Why it changed.** In 2024 features had piled up on surfaces not designed
  for them. In 2026 the product had become crowded and inconsistent, and the
  team set out to stop elements competing for attention they had not earned.
  The 2026 post's principle is worth quoting: "Structure should be felt, not
  seen" (Aufmann and Heckel, Linear).
- **Depth.** Surface elevation is generated in LCH. The 2026 refresh rounded
  the corners, softened the contrast, used fewer separators, and dimmed the
  sidebar a few steps so that the content leads.
- **Colour.** Themes are generated from three inputs (base, accent, contrast)
  instead of 98 hand-set values. The 2024 team pulled the blue out of the
  neutrals; the 2026 team moved to a warmer, less saturated grey, and noted
  that going too warm turned muddy.
- **Symbols.** Redrawn, smaller, and fewer. Decorative coloured squares behind
  team icons were removed.
- **Density.** Kept high on purpose; what was reduced is the visual weight
  around the information.

### Stripe

- **Colour.** Stripe rebuilt its palette in a perceptual space so that every
  hue has the same lightness curve. Any two colours five steps apart pass 4.5:1
  and four steps apart pass 3:1, which makes contrast a property of the
  system rather than of each choice.
- **Depth.** For app builders, two surfaces and a keyline; no shadows.
- **Small elements.** Badges are read-only. *Warning* means act now but
  resolving it is optional; *urgent* means act now and resolve it. Chips are a
  separate, interactive element for values.
- **Cohesion.** Builders get very little choice, so every app looks like the
  dashboard around it.

### Polaris (Shopify, version 12 onward)

- **Material.** Tactile: buttons press in, raised things catch light and
  pressed things darken. A *bevel* shadow (a pale inner top edge and darker
  inner sides) gives buttons their physical feel.
- **Depth rule.** Depth signals interactivity or importance and nothing else.
  Static elements, named explicitly as badges and tags, never get depth, and
  nothing protrudes from its parent.
- **Type.** Inter at unusual weights (450, 550, 650), tracking tightened at
  heading sizes, and tabular figures instead of a monospaced face for
  aligning numbers.
- **Colour.** Twelve hues of sixteen shades built on HSLuv lightness, and each
  role carries its own limits: one brand element in an area, success never
  used to entice, caution never used for announcements.
- **Symbols.** A 20 px frame, a 1.5 px stroke, outline by default; filled only
  in navigation and for a lasting selected state.
- **Small elements.** A badge is a subtle tint with text of the same hue,
  12 px text on 13 px body, 8 px corners, 2 px by 8 px padding. Statuses are in
  the past tense, warning and critical badges are used only when necessary
  because they cause stress, the larger badge is for a single primary status,
  and in a table badges get a column of their own.

### Atlassian (2024 to 2025 refresh)

- **Why it changed.** Customers found the products lacked visual appeal, the
  system fonts rendered inconsistently, and the icons were too heavy and had
  been duplicated more than a thousand times.
- **Depth.** Four surfaces (sunken, default, raised, overlay); raised and
  overlay always take their matching shadow. One raised focal point, and
  borders or white space preferred over elevation for grouping.
- **Shape.** Each radius belongs to a class of component: 2 px for badges, 4 px
  for lozenges and tags, 6 px for buttons and fields, 8 px for cards and
  menus, 12 px for dialogs and tables.
- **Type.** Atlassian Sans replaced system fonts; the smallest size rose from
  11 to 12 px, and *all-capital headings were removed*.
- **Symbols.** One 16 px size, a 1.5 px stroke chosen to match the stroke of
  the text, and line icons instead of filled ones.
- **Small elements.** The clearest division of labour read. A *lozenge* marks
  a state that changes what the reader does; a *tag* is descriptive metadata
  and never a state; a *badge* holds a number only. The refreshed lozenge is
  12 px text at weight 500 in sentence case on a subtle tint with a faint 1 px
  edge, 4 px corners, and its bold variant deprecated.

### Radix and shadcn/ui, the de facto web baseline

- **Radix Colors** gives each of twelve steps a job: page, subtle background,
  three component states, three border strengths, a solid fill, its hover, and
  two text strengths, with each text step guaranteed against the subtle
  background. Each step has an alpha twin that looks the same over any surface.
- **Radix Themes** sets corners, scaling and panel translucency for the whole
  interface from one setting each. Its badge follows the theme's radius and
  becomes a pill only when the theme is fully rounded.
- **shadcn/ui** copies components into each project. Its defaults are grey at
  zero chroma, a near-black primary, a 10 px radius everywhere, a 1 px border
  at 92 per cent lightness, and a 12 px medium-weight badge that is always a
  full pill with a solid fill.
- **Why so many sites look the same.** The defaults are sound, and most
  products ship them unchanged, as do starter templates and AI generators. The
  sameness comes from untinted greys, one radius for everything, faint borders
  round every group and pill badges, together. No single element causes it.

### Spotify Encore, Airbnb, and admired products

- **Encore** replaced 22 separate systems with a family that inherits one
  foundation. The lesson its authors report is that colour tokens named for
  their appearance failed, and tokens named for their role succeeded, with
  themes generated from a few inputs at guaranteed contrast.
- **Airbnb's language** rejected freely recombined parts in favour of
  components with fixed required elements: a component owns its divider,
  rather than an author placing one.
- **Things 3** turns an opened task into a sheet of paper on a dimmed list,
  hides tags, checklists and deadlines until they are needed, and shows a count
  as a small progress pie. Colour appears in small, deliberate touches on a
  page of white space.
- **Raycast** redrew more than 400 outline icons at one stroke and corner
  radius, enlarged the search field and leading icons for scanning, and in its
  2026 rebuild used Apple's glass only where it helps a function.
- **Notion's** 2026 page update replaced baseline alignment with spacing that
  depends on the neighbouring block, so consecutive list items close up into a
  group and paragraphs breathe.

## What separates cohesive and contemporary from generic

Reading the systems side by side, the same dozen techniques recur. Each can
be named, and each can be checked.

| # | Technique | What it replaces | Where it comes from |
|---|---|---|---|
| 1 | **One material, stated.** The interface is made of something: toned sheets, glass over content, a matte panel. Every surface is drawn from that material and nothing else. | A mixture of boxes, bands, rules and pills, each drawn on its own terms | Apple, Fluent, Geist, Polaris |
| 2 | **Depth from tone, not outlines.** Groups sit on a layer one step lighter or darker than the page, with at most a faint ring or a soft ambient shadow. Lines appear only between rows, inset past the picture. | A 1 or 2 px border round every group, card and cell | Linear, Material, Atlassian, Geist |
| 3 | **Few separators.** A divider is used only where two things of the same tone meet. | Rules above, below and between everything | Linear 2026, Apple's scroll edge |
| 4 | **Concentric corners.** An inner element's radius is the outer radius minus the padding between them, so curves run parallel. Capsules for controls, a fixed radius for content. | One radius everywhere, or radii chosen per element so that nested corners pinch | Apple's concentricity, Radix's theme radius |
| 5 | **Tinted, perceptual neutrals.** Greys carry a trace of the brand's hue, set in a perceptual space so that every step has a predictable lightness. Not too warm (Linear found it turns muddy), and never sRGB mixing. | Untinted greys or greys mixed in sRGB, which turn olive and brown in dark mode | Linear, Stripe, Polaris, Material |
| 6 | **One strong accent, held back.** One colour marks the main action and the current selection. State colours appear on state symbols only. | Several brand colours each painting an area; state colour on whole rows | Fluent, Apple, Polaris |
| 7 | **Type contrast, not size inflation.** A large, tightly tracked title in a strong weight against a calm body; emphasis by weight at the same size; no all-capital labels. | Mid-weight headings at many sizes, small capitals for every label | Material Expressive, Apple, Geist, Atlassian |
| 8 | **Symbols matched to the text.** One symbol family, one stroke that matches the text's stroke (1.5 to 2 px), outline by default, emphasis by colour or fill on selection. | Symbols of mixed weight, decorative tinted squares behind symbols | Apple, Atlassian, Polaris, Linear |
| 9 | **Only what can be pressed looks pressable.** A shape with a fill means "press me"; static things are text, possibly with a symbol. | Static states drawn as buttons, buttons drawn as boxed links | Geist, Atlassian, Polaris, GOV.UK |
| 10 | **Metadata recedes.** Secondary facts are hidden until needed, or quiet; the thing itself leads. | Every attribute shown as a badge on every row | Things 3, Linear, NN/g on indicators |
| 11 | **Spacing does the grouping.** Related items close up; groups breathe. | Uniform gaps, with borders doing the grouping | Notion, Atlassian |
| 12 | **Motion as a signature, briefly.** Springs or a single expressive curve, used on arrivals and changes of place, never decoration. | Either no motion or motion for its own sake | Material Expressive, Apple; NN/g's critique |

**Why version 2 read as "government" or "Windows 98".** The government look
is technique 2 and 3 inverted: thick borders, full-width coloured bands and
rules dividing every block, which GOV.UK uses deliberately for public forms.
The Windows 98 look is technique 9 inverted: every cell, chip and state drawn
as a bordered rectangle of the same weight, so actions, states and labels all
look like buttons. Both come from drawing each element with its own outline
instead of drawing the page from one material.

## Badges, chips and status

The owner's objection to the rounded rectangle badge is shared by most of the
systems read. Five rules come out of them.

1. **Decide the job first, and give each job one element.** Atlassian's
   division is the clearest: a *state* that changes what the reader does, a
   *tag* of descriptive metadata, and a *count*. Geist and Smart Interface
   Design Patterns add a fourth line: static things and interactive things must
   never look alike. Stripe, Geist, Atlassian, Polaris and GOV.UK all make badges
   non-interactive.
2. **Prefer no container at all.** In a list, a state reads best as a small
   symbol in the state's colour followed by a word in the text colour, like
   Geist's status dot (a 10 px mark, an 8 px gap) or Apple's tinted symbol.
   The word takes the state's colour only when the reader must act. Colour
   alone never carries the state.
3. **Where a container is right, keep it quiet.** One state at the head of a
   record (Primer's StateLabel, Polaris's large badge) earns a container. The
   systems converge on these proportions:
   - text at body size or one step below (GOV.UK uses body size; Polaris 12 on
     13 px; Atlassian 12 on 14 px), regular to medium weight, sentence case, and
     never 11 px capitals;
   - padding of about a quarter of an em vertically and three-fifths of an em
     horizontally (GOV.UK 2 by 8 px; Polaris 2 by 8 px; Radix half and one and a
     half of its space unit), so the container is never taller than the line;
   - a tint of the state's own hue with text of the same hue at a dark step, no
     border, or at most a faint 1 px edge of the same hue (Atlassian);
   - corners from the theme: 1 to 4 px in square systems (GOV.UK, Atlassian,
     Carbon's next version), a capsule only in a system whose controls are all
     capsules, and then with generous side padding.
4. **Solid fills are rare.** A solid badge is kept for the one primary state of
   an object or an unread count (Primer, Atlassian, Polaris). Warning and
   critical badges cause stress and are used only when needed (Polaris).
5. **Often, leave it out.** An item with no badge means the default state
   (GOV.UK); a count of zero is hidden (Fluent, Primer); a sequence of states
   is better as a progress track than as a pill; and Apple keeps the red count
   for critical information only.

What makes a pill look cheap is the combination of a full radius, a hairline
border, small bold capitals, a saturated fill and tight padding, repeated on
every row. Each of those is a choice the better systems avoid.

## Translucency on the web

On the web, glass means `backdrop-filter: blur()` on a semi-transparent
background. It is supported by about 97 per cent of browsers in use
(Safari still wants the `-webkit-` prefix as well).

**Cost.** Blur is a convolution on the graphics processor, and its cost grows
with the blur radius and with the area blurred. Animating the radius forces a
fresh blur every frame. On cheap Android phones a fixed, blurred bar can stop
the browser reusing what it has already drawn, so the whole page is redrawn on
every scroll; a Firefox bug traced severe jank on 3 GB phones to this, and
removing the blur from fixed bars cured it. Microsoft gives the same reason for
turning acrylic solid on low-end hardware and in battery saver.

**Contrast.** Text on glass sits on whatever passes beneath it, so its contrast
varies. WCAG measures contrast against the background in normal use, and a
background that changes must pass at its worst. The defensible test is to
composite the glass colour over the darkest and the lightest content that can
scroll beneath it, and require the text to pass against both. Microsoft advises
against accent-coloured text and links on acrylic for this reason, and the
Nielsen Norman Group's critique of Liquid Glass documents the failures when
this is ignored: text over text, symbols lost against maps, and floating bars
competing with content.

**Accessible practice.**

- Keep glass to the chrome (the bar, the tab bar, a toast), as Apple and
  Microsoft both do. Content sits on opaque layers.
- Keep the blurred area small, the radius moderate (12 to 20 px), never
  animate the blur, and never stack glass on glass.
- Make the default legible on its own, because Safari and iOS do not report
  `prefers-reduced-transparency` at all (Chrome and Edge do; Firefox only
  behind a flag). In practice, only the ink colour goes on glass, at an opacity
  chosen so that the worst case passes.
- Provide a solid surface under `@supports not (backdrop-filter: blur(1px))`,
  under `prefers-reduced-transparency: reduce` and under
  `prefers-contrast: more`, and give every glass surface a real border under
  `forced-colors: active`, where shadows and gradients are removed.

## What Backbar takes from this

These become the rules for the third iteration. Each is built into the shared
layer of the demonstration (`native3.css`) so that a pack cannot undo it.

| Rule | How it is built |
|---|---|
| A pack declares one material | `material: cloth`, `glass` or `panel`, which sets the page, layer, sunk and chrome surfaces and the elevation |
| Groups are layers, not boxes | One `.layer` style; rows divided by inset hairlines; never a border round a group in light or dark |
| Corners nest | `--r-outer`, `--pad` and `--r-inner` (outer minus padding); controls inside a track use the track's radius minus its padding |
| One accent | `--accent` for the main action, the current tab, the chosen day and a free session; state colours only on state symbols and the one head tag |
| A state is a symbol and a word | `.status` has no container; the word takes the state's ink only when the reader must act |
| One tag a record | `.tag`, at the head of a record only, tinted, borderless, a quarter by three-fifths of an em, corners from the pack |
| Only free sessions are shapes | In the availability grid, a taken session is a quiet word, and a boat out of service says so once across its row |
| Type contrast | A heavier, tightly tracked large title; sentence case everywhere; symbols at the text's stroke |
| Glass only on chrome, ink only on glass | Worst-case contrast is computed by the generator, with a solid fallback for every case above |
| Motion keeps version 2's moments | The same view transitions, drawn check, row insertion and sheets, with a pack choosing a gentle spring or a productive curve |
