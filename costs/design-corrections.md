# Design corrections after the first render

This first sample covers the Requests and Equipment Log walkthroughs on
14 December 2026. The counts cover the corrections listed below. A dash
means the walkthrough or the later comparison has yet to be measured.

| Demo | Corrections after the first render | Detectable by a browser check | Repeated from an earlier demo |
| --- | ---: | ---: | ---: |
| Portal and demo mailbox | — | — | — |
| Bookings | — | — | — |
| Requests | 3 | 3 | — |
| Equipment Log | 2 | 1 | — |
| Handbook | — | — | — |
| Monitor | — | — | — |

## What changed

**Requests**

- The header grew from 56 to 79 pixels when the account appeared. Compare
  the header height, padding and logo position across pages and roles.
- The committee sidebar scrolled separately. On a short screen, scroll the
  document and measure how far the navigation moves.
- The resolution action was hard to read in dark mode. Measure its text
  against the background under it at rest, on hover and on focus.

**Equipment Log**

- The catalogue looked too much like the Requests queue. A person chose
  Drydock for the workshop and kept Chartroom for requests.
- A border boxed in each boat illustration. Check the figure's computed
  border and background on a record with an illustration. Photographs
  have their own treatment.

[Label change 19](https://github.com/backbar-dev/label/pull/19) adds
shared navigation and a browser check. The check measures header geometry,
scrolling, link positions and navigation contrast. The resolution action
and the boat figure still need checks on the apps' own pages.

## How to compare the next build

Count each distinct correction once per app, even when several pages
share the fault. A correction counts as detectable when a browser can
measure the failure on the original screen. Record a repeat only when a
later build shows the same fault after the shared fix was available.
Record zero only after checking. Keep the task and the first render with
the build record so the next comparison starts at the same point.
