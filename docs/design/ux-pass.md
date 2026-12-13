# UX pass: form and function

The second round of design work began with the work the pages ask of people,
before any restyling. Four real tasks from the reference apps were walked on
the clean-room builds of 7 December 2026 (the screenshots in
`design-review-2026-12/`), and each step that made the reader scan, compare,
remember, re-type or guess was noted. Each task then has a proposed design,
drawn in the direction that suits its app, with a sentence on what the reader
no longer has to do. The drawn pages are mock-ups with draft strings; none of
the apps has been changed.

## The heuristics used

The pass leans on Jakob Nielsen's ten usability heuristics
([nngroup.com](https://www.nngroup.com/articles/ten-usability-heuristics/)),
with Apple's and Material's guidance where they say something more specific.
In our own words, the ones that did the work were these.

| Heuristic | What it asks of a page |
|---|---|
| The state of the system is visible | Say where a thing stands, and what happens next, without the reader asking |
| Recognition rather than recall | Show the options; never make the reader carry a fact from one screen to another |
| Error prevention | Offer only what can be chosen, and fill in what the app already knows |
| Control and freedom | Let people undo a reversible action rather than asking them to confirm it first. Material's snackbar with an Undo action, and Apple's advice to prefer undo over alerts, say the same thing |
| Match with the real world | Arrange things as the reader thinks of them: a day at the club, a boat on loan, a request working its way through the committee |
| Minimal design | Lead with the answer; put the detail behind it |

## 1. Bookings: find a free boat and book it

**Before.** The calendar shows one boat or room at a time. The member chooses
a boat from a drop-down list, presses Show the calendar, and reads a week of
hourly cells in which almost every cell says "Free". To compare two boats,
the member changes the list, reloads, and remembers what the first one
showed. Once a slot is chosen, the booking form asks again for the boat, the
date and the time.

**After.** One page shows a day: every boat down the side, the three
sessions across the top, and each free session as a button labelled Book. A
row of day chips moves through the week. Choosing a free session opens a
short sheet with the boat, day and session already filled in, the number of
sailors as two choices, and the safety rules shown as already confirmed if
the member confirmed them before.

- The member no longer has to switch between boats and remember what each
  one showed, because every boat is in view at once.
- The member no longer has to re-enter the boat, the date and the time,
  because the session they chose carries all three.
- The member no longer has to read "Free" in every cell, because only the
  cells that can be booked are buttons, and taken or unavailable sessions
  are marked differently.

Pattern: an availability grid (resources against time) instead of a
per-resource calendar; a pre-filled sheet; smart defaults. Drawn in
Clubhouse, whose colour fields group each session's column.

## 2. Register: lend equipment to a member

**Before.** The catalogue opens on a search panel and a table of identifier
codes, with two badges on every row. Lending means finding the item, opening
it, and typing the member's details; the loan list does not show which
loans are close to their return date.

**After.** Lend is an action on the item, and opens a sheet that already
names the item and its condition. The member is chosen from the people the
officer lent to recently, as avatar rows, or by searching a name or member
number. The return date is a choice of three chips, with the resulting date
written out beneath. After the loan is saved, a toast offers Undo instead of
a confirmation step beforehand, and the On loan list shows each loan's
remaining days as a gauge, with overdue loans marked.

- The officer no longer has to type the item or a member's details,
  because the item comes from where they started and recent members are
  offered.
- The officer no longer has to work out a return date, because the choices
  are written as dates.
- The officer no longer has to answer an "Are you sure?" question, because a
  mistaken loan can be undone at once.
- The officer no longer has to read every due date to find the urgent ones,
  because the gauges show it.

Pattern: an action started from the object; recent choices; chips for
common values; undo instead of confirm; a gauge for time remaining. Drawn in
Instrument.

## 3. Requests: raise a request and follow its status

**Before.** The inbox is a stack of cards, each with a pill such as "In
progress", a priority, and the requester's and assignee's email addresses.
The pill does not say who has the request, what has happened to it, or what
happens next, so the member has to open it, read the comments, or ask.

**After.** A request's page leads with a progress track: Sent, Read by the
Rear Commodore, Committee decision, Ordered and fitted. Each finished step
carries its date. The current step says who has the request and when the
next thing will happen ("The committee decides at its meeting on Tuesday 6
January 2027."). The facts beneath show who raised it, who looks after it,
and a missing estimate as missing.

- The member no longer has to ask where the request is, because the track
  shows every step taken and the one under way.
- The member no longer has to guess when to expect an answer, because the
  current step names the date.

Pattern: a status track instead of a status pill; the next step written as
a sentence. Drawn in Public notice.

## 4. Monitor: is the server healthy?

**Before.** The overview opens with a 72 px heading, then eight figure
cards, then a nine-column table of checks with counts of passes, failures,
errors and exceptions. The answer to "is it healthy?" has to be assembled
from all of it.

**After.** The page leads with a verdict and a symbol: "Everything is
running. One check needs attention this week." Below it, the one check
that needs attention is listed first with a plain sentence. Capacity follows
as gauges, each with its limit marked; the passing checks become one
sentence with the date of the last failure. The detail stays one tap away.

- The owner no longer has to read every figure to know whether anything is
  wrong, because the page says so first.
- The owner no longer has to work out which numbers are close to a limit,
  because each gauge marks its own.

Pattern: an answer before evidence; grouping by what needs doing next;
gauges with thresholds. Drawn in Instrument.

## Patterns that came out of the pass

These now belong in the principles for every app.

| Pattern | Use it when | It replaces |
|---|---|---|
| Availability grid | People choose a resource and a time together | A calendar per resource |
| Pre-filled sheet | The choice that opens the form already answers some of its questions | A full form that asks again |
| Recent choices and chips | A few values cover most uses | A blank field or a long list |
| Undo | The action can be reversed without harm to anyone else | A confirmation dialog |
| Confirm in a sheet | The action cannot be reversed, or someone else may act on it at once (cancelling a boat another member may then book) | Undo |
| Progress track | A record passes through known steps | A status pill |
| Verdict first | People open the page to ask one question | A wall of figures |
| Gauge with a limit | A quantity matters relative to a threshold | A bare number |
| Group by next action | A list mixes things that need action with things that do not | One list sorted by date |
| Inline validation on leaving a field, for format only | A format can be checked without the server (a date that cannot exist) | Finding out only after sending; GOV.UK's rule of checking on submit still applies to everything that needs the server |
