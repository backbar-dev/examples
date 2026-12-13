# The demonstration companion

The owner asked for research and working prototypes before the companion's
form is chosen (spec v0.4, section 5.10). The companion carries three things
for a visitor at South Bay Sailing Club: **Identity** (who is at the club
today, where choosing another member starts a real new sign-in), **Inbox**
(the captured mail) and **Under the bonnet** (a few sentences on what just
happened, with links to the evidence). The owner rejected a button in each
app and a panel injected into each app, because both could look ugly, and
asked for something visible at the same time as the app, above all while
signing in, or a drawer.

**Status: option A chosen on 7 December 2026.** The owner chose option A,
"the desk beside the club", and approved its strings as they stood in the
first version of this note. The owner also decided that the club uses its
text wordmark only, so the flag mark is gone from every prototype, and that
persona addresses use the readable form (`alex.morgan.k4q@demo.example.invalid`).
The section [Option A as chosen](#option-a-as-chosen-a-design-for-the-front-desks-builder)
below refines A for the Front desk's builder. Options B and C, the research
and the recommendation that preceded the choice are kept as the record.
Nothing has been built into any app.

- The comparison page is [compare.html](compare.html). It shows options A,
  B and C side by side at 1440 by 900 and 390 by 844, and each picture opens
  the working prototype.
- The prototypes are in [a/](a/), [b/](b/) and [c/](c/). They are static
  HTML built by `build.py` from the real Sailcloth and Chartroom tokens
  (copied unchanged from vps-site-brands into `shared/`), with one script of
  about 2 KB. `render.py` takes the 21 screenshots in [shots/](shots/) with
  Playwright and reports any page that scrolls sideways; none does.
- The host names (`signin.backbar.run`, `bookings.backbar.run`,
  `frontdesk.backbar.run`) are illustrative. Each stands for a separate
  origin under backbar.run.

## What the companion must do

These come from the owner's sections 2, 5, 6 and 23 and the spec's sections
2 to 4, 5.7 and 5.10.

1. The journey feels like exploring a real club. The companion is there for
   the visitor who becomes curious, and never interrupts ordinary use.
2. At the code step, the code and the field are visible together, on a
   desktop and on a phone, with no separate tab and no typing of an
   address.
3. Choosing another member starts Interlock's real sign-in for that member.
4. The inbox also receives booking confirmations and request updates.
5. "Under the bonnet" explains what just happened and links to evidence.
6. It works by keyboard, on a phone, with reduced motion, and in light mode
   first.
7. No app ever loads another origin's script. The inbox's credential never
   reaches another app's JavaScript, and codes never appear in a URL.

## Research

Read on 7 December 2026. Each pattern is judged on what works, what looks
cheap, how it behaves on a phone, and what it would need under the security
rule.

### Product tours and onboarding overlays

Appcues, Shepherd, Intro.js and similar tools step a visitor through
tooltips and spotlights. Vendors' own figures say most users skip a tour of
more than five steps, and that users learn to dismiss "Next" sequences by
reflex ([Userpilot](https://userpilot.com/blog/everybody-hates-product-tours/),
[Product Fruits](https://productfruits.com/blog/product-tours-need-to-evolve)).
Appcues itself now favours action-driven hints over passive tooltips
([Appcues](https://www.appcues.com/blog/product-tours-when-to-use-which-ui-pattern)),
and Elastic's EUI guidance asks for a skip and a way to relaunch
([EUI](https://eui.elastic.co/pr_8515/new-docs/docs/display/tour/guidelines)).

- **What works:** hints tied to something the visitor has just done.
- **What looks cheap:** spotlights and scrims that grey out the app, and
  numbered "1 of 7" steps. A tour is exactly the tutorial feel the owner
  wants to avoid.
- **Phones:** tooltips anchored to small targets collide and cover the page.
- **Security:** a tour library runs inside the app's page, so it is the
  injected panel the owner rejected, and it would need the companion's data
  on the app's own origin.
- **Taken from it:** "Under the bonnet" speaks only about what the visitor
  has just done, and never opens itself in the apps.

### Embedded demonstration sandboxes

Navattic, Storylane and Demostack build demonstrations from captured HTML,
which is not a live account
([Navattic](https://www.navattic.com/blog/what-is-a-sandbox-demo),
[HowdyGo](https://web.howdygo.com/blog/demostack-alternatives)). Products
that give a real seeded account usually mark it with a banner. Stripe marks
its test environment with a coloured banner across the dashboard
([Stripe](https://docs.stripe.com/test-mode-sandboxes-comparison)) and puts
its test-mode assistant at the bottom right of the page
([Stripe](https://docs.stripe.com/sdks/stripejs-test-mode-assistant)); Clerk
redesigned its sign-in component to show plainly that an instance is in
development ([Clerk](https://clerk.com/changelog/2024-08-02-dev-notice)).

- **What works:** a quiet, permanent marker of the visitor's identity, in
  the product's own chrome.
- **What looks cheap:** a full-width coloured warning band that shouts "this
  is fake", and a floating badge stuck in a corner over the content.
- **Phones:** a band eats vertical space on every page.
- **Security:** a banner that shows only the member's name needs nothing
  beyond what the app already knows from Interlock's headers.
- **Taken from it:** in option B the companion opens from the member's name
  in the app's own bar, which every app must show anyway (v0.3, section 10).

### Developer-tool overlays

Astro's dev toolbar sits at the foot of the page and appears on hover
([Astro](https://docs.astro.build/en/guides/dev-toolbar/)); the Vercel
Toolbar can appear on any page in any environment
([Vercel](https://vercel.com/blog/introducing-new-developer-tools-in-the-vercel-toolbar));
Laravel Debugbar draws a collapsible bar along the bottom.

- **What works:** a collapsed state that costs a few pixels, and panels that
  open on demand.
- **What looks cheap:** a dark strip of icons with counts in capsules, which
  reads as a developer's tool rather than part of the club.
- **Phones:** a bottom bar collides with the app's own tab bar.
- **Security:** all three inject their own script into the page. That is
  acceptable in development and fails our rule in production.

### Split-view email testing tools

Mailpit and MailHog capture mail on a local SMTP port and show it in a web
inbox; Mailpit added a message list beside the open message in version 1.20
([Mailpit](https://newreleases.io/project/github/axllent/mailpit/release/v1.20.0)).
Mailtrap's sandbox opens a message on its rendered view with tabs for text,
source and checks ([Mailtrap](https://docs.mailtrap.io/email-sandbox)).

- **What works:** the newest message is open and readable at once, with the
  list beside or below it, and the plain-text body shown as text.
- **What looks cheap:** nothing in particular, but these are developers'
  tools with dense chrome, headers and raw source.
- **Phones:** none of them design for one; the list and message stack.
- **Security:** each is a separate origin with its own page, which is the
  model the Front desk already follows.
- **Taken from it:** the inbox opens on the newest message in full, with the
  code large and copyable, and lists the rest by time.

### Side drawers and sheets in native design systems

Material 3 has standard side sheets, which sit beside the content and allow
both to be used, and modal ones with a scrim, which replace them on narrow
screens; on larger screens a phone's bottom sheet becomes a side sheet
([Material side sheets](https://material.io/components/sheets-side),
[Material bottom sheets](https://material.io/components/sheets-bottom)).
Apple's sheets rest at detents, a large and a medium height, with a grabber
([Apple HIG, sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)),
and Apple's inspectors are a trailing column that supplements the main
content and can be collapsed
([WWDC 2023, Meet Inspectors](https://developer.apple.com/videos/play/wwdc2023/10161/)).

- **What works:** a standard side sheet that pushes the page over on a wide
  screen, a modal one below that width, and a bottom sheet at a medium
  detent on a phone, so that the page above stays usable.
- **What looks cheap:** a sheet with a heavy shadow, a floating circular
  launcher button, or rounded corners on everything.
- **Phones:** the medium detent is the one pattern that keeps a form field
  and a helper visible together on a 390 px screen.
- **Taken from it:** option B is a standard side sheet at 1200 px and wider,
  modal below, and a bottom sheet with a grabber on phones; it rests at the
  medium height on the code page.

### "Check your email" pages

The guidance on passwordless sign-in agrees on a few points. The waiting
page names the address, offers a resend and another account, and plans for
the hand-off out to the mail and back
([LogRocket](https://blog.logrocket.com/ux-design/how-to-use-magic-links),
[WorkOS](https://workos.com/blog/a-guide-to-magic-links)). A code entered in
the page suits phones better than a link, because the visitor does not leave
the page. The code field is one text field with
`autocomplete="one-time-code"` and `inputmode="numeric"`, never one box a
digit ([web.dev](https://web.dev/articles/sms-otp-form)). WebOTP is for SMS
only and does not apply to email
([MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API)).

- **Taken from it:** every option keeps Interlock's page an ordinary code
  page (address, one field, Sign in, send a new code, choose another member)
  and puts the arrived code beside or directly above the field, with "Use
  this code" to fill it and "Copy the code" as the plain alternative.

### The browser's own side panel and floating windows

Chrome's side panel is open to extensions only, through the `sidePanel`
permission ([Chrome](https://developer.chrome.com/docs/extensions/reference/sidePanel)),
so a visitor would have to install something. Document Picture-in-Picture
opens an always-on-top window that can hold any HTML, in Chrome and Edge
116 and later and not in Safari or Firefox
([Chrome](https://developer.chrome.com/docs/web-platform/document-picture-in-picture)).

- **Taken from it:** neither can be the main design. Document
  Picture-in-Picture is a possible enhancement for option C on Chromium
  desktops, and nothing more.

## The security mechanisms

The Front desk owns the visit, the inbox and the companion's data, behind a
host-only, HttpOnly, Secure cookie on its own origin (v0.3, sections 9 and
10). Every name under backbar.run is the same site, so that cookie is sent
to the Front desk when one of the club's pages frames it, and third-party
cookie blocking and storage partitioning do not apply. The question for
each mechanism is whose JavaScript can read the inbox.

| Mechanism | Who can read the inbox | Safe? | What it costs |
|---|---|---|---|
| Same-origin HTML that Circuit renders in each app, with data from the Front desk's API | Every app's script, because the data sits in the app's own page | **No.** A fault in any app would expose every persona's codes, so a bug in Bookings becomes a sign-in as the club administrator | Nothing to build; ruled out |
| An allowlisted same-origin route on an **app's** origin, which Caddy proxies to the Front desk | Every app's script: the cookie is HttpOnly, but the app's script can still fetch the route and read the answer | **No**, for the same reason | Ruled out for apps |
| An allowlisted same-origin route on **Interlock's** origin, proxied to the Front desk (the gateway design's inline panel) | Interlock's script only. Interlock already creates the codes, so it learns nothing new | **Yes** | A Caddy route, a handoff that binds Interlock's origin to the visit, and `no-store` answers |
| A cross-origin frame of the Front desk inside each app's page | The Front desk only. The app cannot read a frame from another origin, and no script crosses | **Yes**, with the conditions below | Each app's CSP gains `frame-src` for the Front desk; the Front desk's `frame-ancestors` lists the club's app origins and Interlock |
| A split view in which the Front desk frames the apps and Interlock | The Front desk only | **Yes**, if only the Front desk may frame | Every app and Interlock must relax `frame-ancestors 'none'` to allow the Front desk. Address bars show the Front desk. Deep links and Back act on the frame |
| A separate tab or window of the Front desk | The Front desk only | **Yes**, the strongest | Nothing beyond a link; the visitor arranges the windows |
| The browser's side panel | The extension | Yes | The visitor must install an extension; ruled out |

**Clickjacking.** A framed page can be covered or disguised by the page that
frames it. For option B, the app frames the Front desk, so a faulty app
could draw over the frame to trick a click. The frame's buttons are
therefore limited to actions that cost the visitor nothing: "Sign in as
Jamie" navigates the top-level page to Interlock, which still needs a code;
"Start the visit again" opens the Front desk's own top-level page, where the
visitor confirms. The frame carries `sandbox="allow-scripts allow-same-origin
allow-forms allow-popups allow-top-navigation-by-user-activation"`, so it can
leave the app only when the visitor clicks. For option A, the Front desk
frames Interlock's sign-in page, which is the classic clickjacking target;
it is safe only because the Front desk alone may frame it and the Front desk
already holds the codes.

**"Use this code" across a frame.** In option B on the code page, the button
in the frame posts the code to the parent with `postMessage`, addressed to
Interlock's exact origin, and Interlock accepts a message only from the Front
desk's exact origin and only into its own field. The code never enters a URL.
In option C the inbox is on Interlock's own origin, so the button fills the
field directly.

**Codes in URLs.** No option puts a code or the inbox's credential in a URL.
Switching member goes to Interlock's start page for that persona, named by
a single-use handoff held in Interlock's signed state cookie, as the gateway
design already does.

## The options

Each option covers the two moments: signing in with the code arriving, and
using Bookings with the companion closed and open. The companion's contents
are the same in all three: three underlined tabs, the member rows with
initials, the newest message open with its code, and two or three sentences
under the bonnet with their links. The companion always keeps the Front
desk's pack, Sailcloth, even over a Chartroom staff app, because the Front
desk draws it; the Chartroom pictures show how that looks.

### A. The desk beside the club

The Front desk owns the top-level page. Your visit is a 380 px column on the
left, which folds to a 72 px rail of four labelled symbols, and the app or
Interlock's page runs in a frame on the right, under one line naming its
address ("You are using Bookings at bookings.backbar.run.").

*The refined design in "Option A as chosen" below supersedes the phone
strip and adds the address-bar design.*

- **Signing in.** The column opens on the inbox with the code; Interlock's
  page is framed beside it. On a phone, a strip at the top names the member
  and the new message, and a block beneath shows the arrived code with "Copy
  the code" above the framed sign-in page.
- **Using Bookings.** Closed, the rail is always there. Open, the column sits
  beside the app. On a phone, "Your visit" opens the companion over the app
  below the strip.
- **Security mechanism.** The Front desk frames the apps and Interlock, which
  must allow the Front desk, and only it, in `frame-ancestors`.
- **What it does well.** The companion is visible beside every page, and the
  code and field sit side by side with no effort.
- **Main weakness.** The visitor is never really in the app: the address bar
  shows the Front desk, Back and deep links act on the frame, and phones
  carry the desk's strip above the app's own bar and tab bar. It reads as a
  demonstration harness, which is the tutorial feel the owner wants to avoid,
  and it asks every app and Interlock to accept framing.

### B. A drawer from the app's own name

Every app already shows who is signed in. In option B the member's name in
the app's bar, with a quiet "1 new message" beneath it, opens your visit as
a side sheet. At 1200 px and wider the sheet is a standard side sheet: the
page moves over and both stay usable. Below that it is modal over a scrim,
and on a phone it is a bottom sheet with a grabber.

- **Signing in.** On Interlock's code page the sheet is already open on the
  inbox, docked beside the form, with "Use this code" and "Copy the code".
  On a phone it rests at half height below the field; "Use this code" fills
  the field and lowers the sheet, and "Show the club's inbox" raises it
  again.
- **Using Bookings.** Closed, Bookings is exactly itself, apart from the line
  under the member's name. Open, the sheet sits on the right; Escape closes
  it and returns focus to the name.
- **Security mechanism.** Circuit draws only the sheet's edge and its close
  control, behind the companion setting (C7). The contents are a
  cross-origin frame served by the Front desk, which no app's script can
  read. On the code page, "Use this code" crosses to Interlock by
  `postMessage` between exact origins.
- **What it does well.** It adds no new button: the opener is the identity
  control that every app needs. It is visible beside the page when the
  visitor wants it and absent when they do not, and it is the same component
  on Interlock and in every app.
- **Main weakness.** Every app carries a frame, a CSP entry and the companion
  setting, and the frame needs a moment to load the first time it opens
  (it can be fetched when the page is idle). Below 1200 px the sheet covers
  part of the page while open.

### C. The inbox on the code page, the desk in its own tab

Interlock's code page sets the inbox beside the field as part of its own
layout: a second column headed "Alex Morgan's club inbox", served from an
allowlisted route on Interlock's own address. In the apps nothing is drawn:
the member's menu and the footer each offer "your visit and inbox" in a
separate tab, which the Front desk renders as an ordinary page.

- **Signing in.** On a desktop the two columns sit side by side. On a phone
  the arrived code sits in a tinted block directly above the field, with
  "Use this code" and a link to the whole inbox.
- **Using Bookings.** Closed, Bookings is untouched. Open, the Front desk is a
  narrow window beside the app on a desktop, or another tab on a phone.
  Document Picture-in-Picture could keep that window on top on Chromium
  desktops.
- **Security mechanism.** No page frames another. The inbox on the code page
  comes from Interlock's own origin, which already holds the codes.
- **What it does well.** It is the simplest and strongest: no frames, no app
  changes beyond a link, and the code page reads as an ordinary sign-in page
  with mail beside it.
- **Main weakness.** In the apps, the companion is beside the app only if the
  visitor arranges the windows, which nobody does on a phone, and a new
  booking confirmation goes unnoticed unless the visitor goes to look.

## Recommendation (before the choice)

*The owner chose A. This recommendation is kept as the record.*

**B, a drawer from the app's own name.** It is the only option that meets
both of the owner's wishes at once: the inbox and the code field side by side
while signing in, and a drawer in the apps that is there when wanted and
invisible otherwise. It adds no button and no injected panel, because the
opener is the member's name that every app already shows, and no app's
script can read what the drawer holds. Its costs fall on Circuit once (the
sheet's edge, the setting and the CSP entry) rather than on each app.

C is the fallback if the owner would rather keep every app free of frames:
its code page is as good as B's, and it gives up only the companion beside
the apps. A is not recommended, because it makes the club feel like a
harness around the apps and asks every app and Interlock to accept framing.

If B is chosen, the gateway design's inline panel on Interlock (an
allowlisted same-origin route) can still be used for the code page instead
of the frame, since both are safe there; the frame keeps one component for
every page, and the route avoids `postMessage`. That is a build decision for
Circuit and Interlock rather than one for the owner.

## Option A as chosen: a design for the Front desk's builder

The Front desk owns the top-level page at `frontdesk.backbar.run`. The visit
is a column on the left (a 72 px rail when folded), and the app or Interlock
runs in one frame on the right, under a line naming the frame's address. The
prototypes in [a/](a/) show it; the `window-*.html` pages draw it inside a
browser window, so that the address bar can be seen.

### Who may frame whom

| Page | Header it sends | Effect |
|---|---|---|
| Every club app, in the demonstration build | `Content-Security-Policy: frame-ancestors https://frontdesk.backbar.run` | Only the Front desk can frame an app. Any other site, including another app, is refused |
| Interlock's demonstration build | The same, naming the Front desk's exact origin | Only the Front desk can frame the sign-in page, which removes the clickjacking risk from every other origin |
| The Front desk | `frame-ancestors 'none'`, and `frame-src` listing Interlock and the club's apps | Nothing frames the Front desk, and the Front desk frames only the club |

Every name under backbar.run is the same site, so Interlock's session cookie
and each app's cookies are set and sent inside the frame without any
third-party cookie exception. Production Interlock and production apps keep
`frame-ancestors 'none'`; only the demonstration build changes the header.

### Back, Forward and deep links

**The message.** Each app's page, when it is framed, posts one message to the
Front desk and listens for none:

```js
// Circuit's demonstration script, served from the app's own origin.
if (window.top !== window) {
  const report = () => parent.postMessage(
    { type: "location", path: location.pathname + location.search, title: document.title },
    "https://frontdesk.backbar.run");
  report();
  addEventListener("pageshow", (e) => { if (e.persisted) report(); }); // restored from the back-forward cache
}
```

The script is the app's own, from the app's own origin, so no app loads
another origin's script. The message carries the path and the query only:
never the fragment, never a code, and nothing from a form. Interlock's
demonstration build posts `{ type: "signing-in", title }` with no path at
all, because its addresses carry sign-in state that must not reach the
Front desk's address bar.

**The Front desk's listener** accepts a message only when `event.source` is
its own frame's window and `event.origin` is one of the club's app origins
or Interlock's, each mapped to a fixed name (`https://bookings.backbar.run`
to `bookings`). It checks that the path begins with one `/`, holds no
scheme, no `//` and no backslash, and is under 512 characters, and it treats
the title as text under 120 characters. It then:

1. calls `history.replaceState` to show
   `frontdesk.backbar.run/bookings/boats?day=2026-12-12`, and sets
   `document.title` to the app's title;
2. sets the line above the frame to "You are using Bookings at
   bookings.backbar.run.";
3. on `signing-in`, leaves the address bar where it is, sets the line to
   "You are signing in at signin.backbar.run.", and opens the inbox.

**Why `replaceState` and not `pushState`.** A navigation inside a frame
already adds an entry to the tab's joint session history, which is what Back
and Forward walk. If the Front desk also pushed an entry for each app page,
every page would cost two presses of Back. Replacing the Front desk's own
entry keeps one entry per page, and the address bar still follows the app.

**Deep links.** `frontdesk.backbar.run/<app>/<path>` is a Front desk route.
The server looks the app's name up in its fixed list and renders the desk
with the frame's `src` set to that app's origin plus the path, built with the
URL parser rather than by joining strings. An unknown name gets the Front
desk's own not-found page. A visitor with no visit yet is given one first, as
"Visit the club" does, and then lands on the same path.

**Visits to an app's own address.** If a visitor reaches
`bookings.backbar.run/boats` directly, Caddy sends them to
`frontdesk.backbar.run/bookings/boats`. Caddy can tell a top-level visit from
a framed one by the browser's `Sec-Fetch-Dest` header (`document` against
`iframe`), so the rule needs no change in the app. A browser that sends no
such header simply shows the app on its own, without the desk.

| What the visitor does | What happens |
|---|---|
| Follows a link in the app | The frame loads the page, which reports its path; the address bar follows |
| Presses Back or Forward | The browser moves the frame through its own entries; the restored page reports its path, and the address bar follows |
| Refreshes | The Front desk reloads at the address shown, and the frame opens at that app path. A page reached by sending a form reloads as its ordinary address, so nothing is sent twice |
| Opens the address in a new tab | The new tab opens the desk at the same app path, in the same visit, because the Front desk's cookie belongs to the browser |
| Shares the address with another person | That person is given a visit of their own and lands on the same app path. A record from the sender's visit is not theirs, so the app shows its own not-found page; a page such as the day's boats shows that person's own club |
| Signs in | The frame goes to Interlock and back; the address bar keeps the app path the visitor asked for throughout. After sign-in, Interlock returns the frame to that path |
| Switches member | "Sign in as Jamie" sends the frame to Interlock for Jamie; after sign-in the frame returns to the same app path, now as Jamie |

**Limits that remain.**

- The address bar always shows the Front desk's origin, and the browser's
  padlock and site settings describe the Front desk. The line above the frame
  says which app is running, because the address bar cannot.
- A link that an app opens in a new tab, or that the visitor opens in a new
  tab from inside the frame, goes to the app's own address, and Caddy's rule
  then brings it back into a desk.
- Back can return the frame to Interlock's code page after sign-in. Interlock
  must answer a visit to its code page from a member who is already signed in
  by sending the frame on to the app, and its code pages must not be cached.
- Refreshing on the code page asks the app for the page again, which sends
  the frame to Interlock again. Interlock must resume the pending code rather
  than send another, within its existing limits.
- Changes within one page that do not change its address, such as a sheet
  opening, are not in the address bar, as on any site.
- Bookmarks, saved passwords and history list the Front desk, not the app.

### The phone

The doubled chrome is reduced to one 44 px bar above the app. The bar holds
the member's initials, name and "1 new message", and a chevron; its spoken
name includes "Your visit". The app gets every other pixel.

- **Opening the visit.** Tapping the bar pulls the companion down from under
  it, over the app, to about four-fifths of the screen, above a scrim. The
  chevron turns over. Tapping the bar or the scrim, or pressing Escape, puts
  it away.
- **When a code arrives.** A notice slides down between the bar and the
  frame, pushing the frame down rather than covering it, so the code field
  stays in view below. The notice says "The sign-in code for Alex has arrived
  in the club's inbox.", shows the code and "Copy the code", and has a control
  to hide it. The Front desk withdraws the notice when the frame reports the
  app again after sign-in.
- **Motion.** The notice grows into place and the companion slides down over
  the pack's medium duration with the entering easing; under reduced motion
  both appear in place.

### The sign-in frame

Interlock's code page runs inside the frame, framable only by the Front
desk's exact origin. The Front desk opens the inbox in the column (or the
notice on a phone) as soon as the code arrives. "Use this code" is gone from
option A: nothing reaches into Interlock's page. The visitor copies the code
from the inbox, or reads and types it, and presses Interlock's own Sign in.
After sign-in, Interlock returns the frame to the app path, and the address
bar has stayed on that path throughout.

### New strings since the owner's approval

These are the only visible or spoken strings that the refinement adds. The
owner approved all four as written on 7 December 2026.

| Where | String |
|---|---|
| The control that hides the code notice on a phone (spoken) | Hide this notice |
| The Front desk's page for a deep link to an app it does not know | The Front desk has no app at this address. |
| The same page, its link | Go to the club's front page |
| The line shown in the frame's place when an app does not answer | Bookings is not answering at the moment. If you reload the page, the Front desk will try again. |

The phone bar reuses approved strings: "Alex Morgan", "1 new message" and
"Your visit". The line above the frame follows the approved pattern for each
app ("You are using Requests at requests.backbar.run.").

## Checks

- **Sideways scroll:** none of the 21 views scrolls sideways at 390 or
  1440 px (`render.py`).
- **Targets:** every control in the companion is at least 44 px high on a
  phone and 40 px at desktop width.
- **Keyboard:** the opener is a real button with `aria-expanded`; the sheet's
  heading takes focus on opening; Escape closes the sheet and returns focus;
  the tabs are buttons with `aria-selected`.
- **Pills:** nothing that holds text is rounded beyond a quarter of its
  height. The avatars are circles holding two letters, and the new-message
  dot is a circle beside the word "New".
- **Texture:** only the edge strip, on the one request whose boat is out of
  service in the Chartroom queue, with its words beside it and the flat and
  forced-colours fallbacks.
- **Motion:** the sheet rises or slides in over the pack's medium duration
  with the entering easing; under reduced motion it appears in place.
- **Dark mode:** not drawn. The packs' dark tokens meet the OKLCH method, but
  these prototypes were checked in light mode only.

## Decisions for the owner

1. **The companion's form.** *Decided on 7 December 2026: A, the desk beside
   the club.*
2. **The wording.** *Decided: A's strings as listed below are approved.* The
   strings that the refinement adds are listed under "New strings since the
   owner's approval", and the owner approved them on 7 December 2026.

## STRINGS

Every visible string in the prototypes, for approval. Strings marked *scene*
belong to Bookings, Requests or Interlock and are shown only to dress the
scene; they are not part of this decision.

### The companion, in every option

| Where | String |
|---|---|
| Heading | Your visit |
| Tabs | Identity; Inbox; Under the bonnet |
| Count beside Inbox | 1 new |
| Close control (spoken) | Close this panel |
| Identity, first line | You are at the club as Alex Morgan, a member. |
| Identity, first line (as Jamie) | You are at the club as Jamie Chen, a volunteer. |
| Roles | Member; Volunteer; Club administrator |
| The current member's state | Signed in |
| Switch buttons | Sign in as Alex; Sign in as Jamie; Sign in as Taylor |
| Identity, note | When you choose another member, Interlock sends that member a new sign-in code. Anything you have done as Alex stays with Alex. |
| Identity, the visit | The club keeps your visit until Monday 14 December. |
| Identity, link | Start the visit again |
| Inbox, sender of a code | South Bay Sailing Club sign-in |
| Inbox, recipient and time | To Alex Morgan, today at 10.42 am |
| Code message, subject | Your sign-in code for South Bay Sailing Club |
| Code message, body | Use this code to sign in to South Bay Sailing Club. The code lasts 10 minutes. If you did not ask for it, you can ignore this message. |
| Code buttons | Use this code; Copy the code |
| Inbox, at sign-in | Alex's inbox holds one message. Booking confirmations and request updates will arrive here too. |
| Inbox, after booking | Alex's inbox holds three messages, and one is new. |
| Inbox, as Jamie | Jamie's inbox holds two messages, and one is new. |
| Unread marker | New |
| Senders in the list | Sign-in; Bookings; Requests |
| Subjects in the list | Your booking: Laser 2, Saturday 12 December, morning. Jamie Chen has picked up your request about Laser 4. Alex Morgan has raised a request about Laser 4. |
| Under the bonnet, at sign-in | Interlock created this code and sent it to Alex Morgan's club address. The message went over SMTP to the club's capture service, which keeps it in this visit's inbox and sends nothing beyond the server. The inbox cannot sign you in. Interlock checks the code when you enter it, as it would for any member. |
| Links, at sign-in | How Interlock sends and checks sign-in codes; How the capture service keeps each visit's mail apart; The security evidence for signing in |
| Under the bonnet, after booking | Bookings saved Alex's booking of Laser 2 for Saturday morning, after checking that nobody else held that session. Bookings then sent a confirmation, which reached this inbox over the same SMTP path as the sign-in code. If you sign in as Jamie, Bookings will refuse to cancel Alex's booking, because only the member who made a booking or the club administrator may cancel it. |
| Links, after booking | The rule that decides who may cancel a booking; How Bookings was built; How long the server took to answer, in Observatory |
| Under the bonnet, in Requests as Jamie | Requests showed Jamie the maintenance queue because Jamie is the club's bosun for this visit. If you sign in as Alex, Requests will show only the requests that Alex raised. |
| Links, in Requests | Who can see and change a request; How Requests was built |

### Option A only

| Where | String |
|---|---|
| Rail | Show your visit; Alex; Inbox; 1 new; Under the bonnet |
| Fold control (spoken) | Hide this panel |
| Address line, signing in | You are signing in at signin.backbar.run. |
| Address line, in an app | You are using Bookings at bookings.backbar.run. |
| Phone bar | Alex Morgan; 1 new message; Your visit (spoken) |
| Phone, code arrived | The sign-in code for Alex has arrived in the club's inbox. |

The owner approved these on 7 December 2026, with the shared companion
strings above. The strings that option A's refinement adds are listed under
"New strings since the owner's approval".

### Option B only

| Where | String |
|---|---|
| Under the member's name in the app's bar | 1 new message |
| Beside the initials on a phone | 1 new |
| On the code page, below the other links | Show the club's inbox |
| Foot of the sheet | The Front desk shows this panel from its own address, frontdesk.backbar.run. |
| Grabber (spoken) | Resize the panel |

### Option C only

| Where | String |
|---|---|
| Inbox column heading | Alex Morgan's club inbox |
| Inbox column, note | Booking confirmations and request updates will arrive in the same inbox once you have signed in. |
| Disclosure | Under the bonnet |
| Inbox column, link | Open the whole inbox in a separate tab |
| Phone, above the field | The code has arrived in Alex's club inbox: |
| Phone, link | Open the whole inbox |
| Member's menu | Your visit and inbox; Opens in a separate tab; Sign out |
| App footer | Open your visit and inbox in a separate tab |
| Front desk bar | Front desk |

### Scene strings (not for this decision)

| Where | String |
|---|---|
| Interlock | Enter your sign-in code. Interlock has sent a sign-in code to Alex Morgan's club address: Sign-in code. The code has six digits and lasts 10 minutes. Sign in. Send a new code. Choose another member. |
| Bookings | Book a boat. Your booking of Laser 2 for Saturday morning is confirmed. Bookings has sent a confirmation to your club inbox. Three boats are free on Saturday 12 December in the morning, and four in the afternoon. Boat; Morning; Afternoon; 8.00 am to 12.30 pm; 1.00 pm to 5.30 pm; Booked; Book; Your booking; Out of service; A soft spot in the foredeck is waiting for inspection. Mornings run from 8.00 am to 12.30 pm, and afternoons from 1.00 pm to 5.30 pm. Book the morning; Book the afternoon; Morning booked; Afternoon booked; Boats; Rooms; My bookings; Account; How Bookings was built |
| Requests | Maintenance queue. Two requests are assigned to you, and one is waiting for its first look. The wheel on launching trolley 3 has seized. Laser 4 has a soft spot in the foredeck. A racing mark is leaking. Raised by Hollis Tran on 2 December. Raised by Alex Morgan today at 10.47 am. Raised by Owen Barraclough on 28 November. Laser 4 is out of service until the inspection. In progress; Waiting for inspection; Requested; Queue; Raised by me; How Requests was built |

## Rebuilding

From this folder, `python3 build.py` writes the pages, and `python3
render.py` takes the screenshots (Playwright for Python, Chromium). The
fonts in `shared/fonts/` are the packs' own, under the SIL Open Font
License, whose texts sit beside them. The symbols are Lucide 0.460.0 (ISC),
inlined as a sprite of 27 symbols.
