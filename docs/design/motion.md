# Motion

Motion in a Backbar app explains something that has just happened: where a
record went, that a change was saved, that a row was added, that a view
changed, or that an answer is on its way. Motion that explains nothing is
left out. Every page works, and says the same things, with no motion at all.

## When motion is allowed

| Moment | What the motion tells the reader | How it is made |
|---|---|---|
| A list row opens its record | The record on screen is the row that was tapped | A cross-document view transition: the row's picture and the record's picture share a `view-transition-name` |
| A change is saved | The app has the change | A check that draws itself once, in a message that says what has happened |
| A row is added | Where the new record now sits in the list | The row grows into place and its tint fades |
| A tab or a segment changes | Which view is now showing, and that the page around it is the same | The indicator slides to its new place, by a named view transition |
| A sheet opens or closes | The sheet belongs to the page beneath it, and closing it returns there | The sheet rises from the bottom on phones and settles in place on wider screens |
| Something is slow to load | The app is working, and roughly what will appear | A skeleton in the shape of the content, never a spinner alone |
| The page scrolls | The page's title is still known after the large title has gone | The bar's small title fades in as the large title scrolls away (scroll-driven, no script) |

Motion is never used to decorate, to draw attention to something on its own
schedule, or to delay an answer. Nothing loops except a skeleton while it
waits. Pull-to-refresh is not used: server-rendered pages are fresh when they
load, so the gesture would promise something it does not do.

## Durations and easing

The durations are Material 3's short and medium steps, with Carbon's
productive steps for a dense pack. A pack chooses `productive` or
`expressive` (see brand-pack-tokens.md), and the generator writes the tokens.

| Token | Productive | Default | Expressive | Used for |
|---|---|---|---|---|
| `--dur-fast` | 110 ms | 150 ms | 200 ms | Hover, press, a segment's tint |
| `--dur-med` | 150 ms | 250 ms | 300 ms | A sheet, a message appearing, a page cross-fade |
| `--dur-slow` | 240 ms | 350 ms | 450 ms | A view transition between list and record, a row growing into place |

| Token | Value | Source | Used for |
|---|---|---|---|
| `--ease-std` | `cubic-bezier(0.2, 0, 0, 1)` | Material 3 standard | Things that move within the page |
| `--ease-enter` | `cubic-bezier(0.05, 0.7, 0.1, 1)` | Material 3 emphasised decelerate | Things that arrive: a sheet, a row, a message |
| `--ease-exit` | `cubic-bezier(0.3, 0, 0.8, 0.15)` | Material 3 emphasised accelerate | Things that leave |
| Productive `--ease-std` | `cubic-bezier(0.2, 0, 0.38, 0.9)` | Carbon productive standard | A dense pack's movement |

No motion runs longer than 450 ms, except the fading tint on a new row
(1.6 s), which is colour only. Movement is opacity, position and size; never
rotation, bounce or blur.

## Reduced motion

When the reader's device asks for reduced motion:

- view transitions between pages become a 120 ms cross-fade of the whole
  page, with nothing sliding;
- the check is shown already drawn, the new row is shown in place, and
  sheets appear without rising;
- skeletons stop shimmering and stay as plain shapes;
- the small title in the bar still follows the scroll, because it moves with
  the reader's own hand and carries the page's name.

## How it is built

- `@view-transition { navigation: auto; }` in the stylesheet turns on
  cross-document transitions for same-origin links, with no script. A
  browser without support simply loads the next page.
- A row's picture takes its name from its own attribute:
  `view-transition-name: attr(data-vt type(<custom-ident>), none)`, so no
  `style` attribute is needed and the CSP stays strict. Browsers that cannot
  read the attribute fall back to the page cross-fade.
- Sheets are the HTML `popover` attribute with `popovertarget` buttons, so
  they open and close without script; `@starting-style` gives them their
  entrance.
- The self-drawing check, the row insertion and the skeleton shimmer are
  CSS keyframes. The only script is `motion.js` (under 1 KB), which swaps a
  skeleton for content that a section fetches; without it, the section shows
  a link to the same content.
