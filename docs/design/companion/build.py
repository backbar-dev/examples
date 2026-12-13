#!/usr/bin/env python3
"""Builds the companion prototypes: three options (a, b, c), each with the
sign-in moment, Bookings and a Chartroom page. Every page is static HTML with
the Lucide sprite inlined and one small script. Run: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
SPRITE = (HERE / "shared/icons.svg").read_text()

ADDR = "alex.morgan.k4q@demo.example.invalid"
CODE = "418207"
CODE_SHOWN = "418 207"

BURGEE_BAND = BURGEE = ''  # the owner chose the text wordmark only (2026-12-07)


def i(name, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def page(title, body, pack="sailcloth", extra_css="", body_class=""):
    pack_css = "sailcloth.css" if pack == "sailcloth" else "chartroom.css"
    scoped = '<link rel="stylesheet" href="../shared/sailcloth-scoped.css">' if pack != "sailcloth" else ""
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../shared/{pack_css}">
{scoped}
<link rel="stylesheet" href="../shared/base.css">
<style>{extra_css}</style>
</head>
<body class="{body_class}">
{SPRITE}
{body}
<script src="../shared/proto.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- companion

PEOPLE = [
    ("alex", "AM", "Alex Morgan", "Member"),
    ("jamie", "JC", "Jamie Chen", "Volunteer"),
    ("taylor", "TR", "Taylor Reid", "Club administrator"),
]


def identity_panel(who="alex"):
    me = {p[0]: p for p in PEOPLE}[who]
    first = me[2].split()[0]
    rows = []
    for key, ini, name, role in PEOPLE:
        if key == who:
            state = f'<span class="state-ok">{i("circle-check","i i-sm")}Signed in</span>'
        else:
            state = f'<button class="btn btn-secondary btn-sm" type="button">Sign in as {name.split()[0]}</button>'
        rows.append(f'<li><span class="avatar av-{key}" aria-hidden="true">{ini}</span><span>{name}<span class="role">{role}</span></span>{state}</li>')
    article = "an" if me[3][0] in "AEIOU" else "a"
    return f"""<p>You are at the club as {me[2]}, {article} {me[3].lower()}.</p>
<ul class="people">{''.join(rows)}</ul>
<p class="small muted">When you choose another member, Interlock sends that member a new sign-in code. Anything you have done as {first} stays with {first}.</p>
<p class="small">The club keeps your visit until Monday 14 December. <a href="#">Start the visit again</a></p>"""


def code_letter(fill=False):
    use = f'<button class="btn btn-primary btn-sm" type="button" data-fill="{CODE}">Use this code</button>' if fill else ""
    return f"""<div class="letter">
<div class="meta"><span>South Bay Sailing Club sign-in</span><span>To Alex Morgan, today at 10.42 am</span></div>
<div class="subj">Your sign-in code for South Bay Sailing Club</div>
<div class="codeline"><span class="code" aria-label="4 1 8 2 0 7">{CODE_SHOWN}</span>{use}<button class="btn btn-secondary btn-sm" type="button" data-copy="{CODE}">{i("copy","i i-sm")}Copy the code</button></div>
<div class="body">Use this code to sign in to South Bay Sailing Club. The code lasts 10 minutes. If you did not ask for it, you can ignore this message.</div>
</div>"""


MAIL_SIGNIN = [
    ("10.42 am", "Sign-in", "Your sign-in code for South Bay Sailing Club", True),
]
MAIL_BOOKING = [
    ("10.51 am", "Bookings", "Your booking: Laser 2, Saturday 12 December, morning", True),
    ("10.48 am", "Requests", "Jamie Chen has picked up your request about Laser 4", False),
    ("10.42 am", "Sign-in", "Your sign-in code for South Bay Sailing Club", False),
]


def mail_list(items):
    rows = []
    for t, frm, subj, new in items:
        mark = '<span class="newmark">New</span>' if new else ""
        rows.append(f'<li class="{"new" if new else ""}"><time>{t}</time><a href="#" style="color:inherit;text-decoration:none"><span class="from">{frm} {mark}</span><span class="subj">{subj}</span></a></li>')
    return f'<ul class="mail">{"".join(rows)}</ul>'


MAIL_JAMIE = [
    ("10.55 am", "Sign-in", "Your sign-in code for South Bay Sailing Club", True),
    ("10.48 am", "Requests", "Alex Morgan has raised a request about Laser 4", False),
]


def inbox_panel(scene, fill=False):
    if scene == "requests":
        return f'<p class="small muted">Jamie\'s inbox holds two messages, and one is new.</p>{mail_list(MAIL_JAMIE)}'
    if scene == "signin":
        return code_letter(fill) + '<p class="small muted">Alex\'s inbox holds one message. Booking confirmations and request updates will arrive here too.</p>'
    return f'<p class="small muted">Alex\'s inbox holds three messages, and one is new.</p>{mail_list(MAIL_BOOKING)}'


def bonnet_panel(scene):
    if scene == "signin":
        paras = [
            "Interlock created this code and sent it to Alex Morgan's club address.",
            "The message went over SMTP to the club's capture service, which keeps it in this visit's inbox and sends nothing beyond the server.",
            "The inbox cannot sign you in. Interlock checks the code when you enter it, as it would for any member.",
        ]
        links = ["How Interlock sends and checks sign-in codes", "How the capture service keeps each visit's mail apart", "The security evidence for signing in"]
    elif scene == "requests":
        paras = [
            "Requests showed Jamie the maintenance queue because Jamie is the club's bosun for this visit.",
            "If you sign in as Alex, Requests will show only the requests that Alex raised.",
        ]
        links = ["Who can see and change a request", "How Requests was built"]
    else:
        paras = [
            "Bookings saved Alex's booking of Laser 2 for Saturday morning, after checking that nobody else held that session.",
            "Bookings then sent a confirmation, which reached this inbox over the same SMTP path as the sign-in code.",
            "If you sign in as Jamie, Bookings will refuse to cancel Alex's booking, because only the member who made a booking or the club administrator may cancel it.",
        ]
        links = ["The rule that decides who may cancel a booking", "How Bookings was built", "How long the server took to answer, in Observatory"]
    p = "".join(f"<p>{x}</p>" for x in paras)
    l = "".join(f'<li><a href="#">{x}</a></li>' for x in links)
    return f'{p}<ul class="links">{l}</ul>'


def companion(scene, tab, who="alex", closable=True, fill=False, head_extra="", foot=""):
    tabs = [("identity", "Identity", ""), ("inbox", "Inbox", '<span class="count">1 new</span>'), ("bonnet", "Under the bonnet", "")]
    tb = "".join(
        f'<button type="button" role="tab" data-tab="{k}" aria-selected="{str(k == tab).lower()}">{label}{(" " + c) if c else ""}</button>'
        for k, label, c in tabs)
    panels = {
        "identity": identity_panel(who),
        "inbox": inbox_panel(scene, fill),
        "bonnet": bonnet_panel(scene),
    }
    pn = "".join(f'<div role="tabpanel" data-panel="{k}"{"" if k == tab else " hidden"}>{v}</div>' for k, v in panels.items())
    close = f'<button class="iconbtn" type="button" data-close-companion aria-label="Close this panel">{i("x")}</button>' if closable else ""
    return f"""<section class="comp pack-sailcloth" id="companion" aria-labelledby="comp-title"{" data-closable" if closable else ""}>
{head_extra}
<div class="comp-head">{BURGEE}<h2 id="comp-title">Your visit</h2>{close}</div>
<div class="comp-tabs" role="tablist" aria-label="Your visit">{tb}</div>
<div class="comp-body">{pn}</div>
{foot}
</section>"""


# ---------------------------------------------------------------- the apps

def appbar(app, nav, who_html, burgee=BURGEE_BAND):
    links = "".join(f'<a href="#"{" aria-current=\"page\"" if n == 0 else ""}>{x}</a>' for n, x in enumerate(nav))
    return f"""<header class="appbar"><div class="appbar-in">
<a class="brand" href="#">{burgee}<b>{app}</b></a>
<nav class="appnav desk-only" aria-label="{app}">{links}</nav>
<span class="spacer"></span>{who_html}
</div></header>"""


DAYS = [("Mon", "7"), ("Tue", "8"), ("Wed", "9"), ("Thu", "10"), ("Fri", "11"), ("Sat", "12"), ("Sun", "13")]
BOATS = [
    ("Laser 1", "Rack 1", "taken", "book"),
    ("Laser 2", "Rack 2", "mine", "book"),
    ("Laser 3", "Rack 3", "book", "taken"),
    ("Laser 4", "Rack 4", "out", "out"),
    ("Pacer 11", "Rack 7, two crew", "book", "book"),
    ("Pacer 12", "Rack 8, two crew", "taken", "book"),
    ("Southerly", "Keelboat, mooring 3", "book", "taken"),
]


def slot(kind, boat, session):
    if kind == "book":
        return f'<button class="btn btn-secondary btn-sm" type="button" aria-label="Book {boat}, {session}">{i("plus","i i-sm") if False else ""}Book</button>'
    if kind == "taken":
        return '<span class="slot-taken">Booked</span>'
    if kind == "mine":
        return f'<span class="slot-mine">{i("circle-check","i i-sm")}Your booking</span>'
    return f'<span class="slot-out">{i("circle-minus","i i-sm")}Out of service</span>'


def bookings_main():
    days = "".join(f'<a class="day" href="#"{" aria-current=\"date\"" if d == "12" else ""}><small>{w}</small><b>{d}</b></a>' for w, d in DAYS)
    rows = []
    phone = []
    for boat, where, am, pm in BOATS:
        if am == "out":
            cells = f'<td colspan="2">{slot("out", boat, "")} <span class="muted small">A soft spot in the foredeck is waiting for inspection.</span></td>'
        else:
            cells = f'<td>{slot(am, boat, "morning")}</td><td>{slot(pm, boat, "afternoon")}</td>'
        rows.append(f'<tr><th scope="row">{boat}<small>{where}</small></th>{cells}</tr>')
        if am == "out":
            ps = f'<div class="sessions"><span style="grid-column:1/-1">{slot("out", boat, "")}</span></div>'
        else:
            ps = f'<div class="sessions"><span>{slot(am, boat, "morning").replace(">Book<", ">Book the morning<") if am != "taken" else "Morning booked"}</span><span>{slot(pm, boat, "afternoon").replace(">Book<", ">Book the afternoon<") if pm != "taken" else "Afternoon booked"}</span></div>'
            ps = ps.replace(">Book<", ">Book<")
        phone.append(f'<li><span class="name">{boat}</span> <span class="muted small">{where}</span>{ps}</li>')
    return f"""<main class="page" id="main">
<h1>Book a boat</h1>
<div class="message" role="status">{i("circle-check")}<p>Your booking of Laser 2 for Saturday morning is confirmed. Bookings has sent a confirmation to your club inbox.</p></div>
<div class="days" aria-label="Choose a day">{days}</div>
<p class="lede">Three boats are free on Saturday 12 December in the morning, and four in the afternoon.</p>
<div class="grid desk-only"><table>
<thead><tr><th scope="col">Boat</th><th scope="col">Morning<span>8.00 am to 12.30 pm</span></th><th scope="col">Afternoon<span>1.00 pm to 5.30 pm</span></th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p class="phone-only small muted" style="margin-top:var(--space-4)">Mornings run from 8.00 am to 12.30 pm, and afternoons from 1.00 pm to 5.30 pm.</p>
<ul class="rows phone-only">{''.join(phone)}</ul>
</main>
<footer class="footer"><a href="#">How Bookings was built</a>{{FOOTER_EXTRA}}</footer>"""


TABBAR = f"""<nav class="tabbar phone-only" aria-label="Bookings">
<a href="#" aria-current="page">{i("sailboat")}Boats</a>
<a href="#">{i("calendar-days")}My bookings</a>
<a href="#">{i("user")}Account</a></nav>"""


REQUESTS = [
    ("SBSC-TRL-003", "The wheel on launching trolley 3 has seized.", "Raised by Hollis Tran on 2 December", "wrench", "In progress", False),
    ("SBSC-DGY-004", "Laser 4 has a soft spot in the foredeck.", "Raised by Alex Morgan today at 10.47 am", "hourglass", "Waiting for inspection", True),
    ("SBSC-MRK-002", "A racing mark is leaking.", "Raised by Owen Barraclough on 28 November", "clock", "Requested", False),
]


def requests_main():
    rows = []
    for code, what, who, sym, state, out in REQUESTS:
        strip = ' class="out"' if out else ""
        note = '<span class="muted small">Laser 4 is out of service until the inspection.</span>' if out else ""
        rows.append(f'<li{strip}><span class="rcode">{code}</span><span><b>{what}</b><span class="muted small" style="display:block">{who}</span>{note}</span><span class="rstate">{i(sym,"i i-sm")}{state}</span>{i("chevron-right")}</li>')
    return f"""<main class="page" id="main">
<h1>Maintenance queue</h1>
<p class="lede">Two requests are assigned to you, and one is waiting for its first look.</p>
<ul class="queue">{''.join(rows)}</ul>
</main>
<footer class="footer"><a href="#">How Requests was built</a>{{FOOTER_EXTRA}}</footer>"""


REQ_CSS = """
.queue { list-style: none; margin: var(--space-5) 0 0; padding: 0; border-top: 1px solid var(--brand-rule); max-width: 60rem; }
.queue li { display: grid; grid-template-columns: 8.5rem 1fr auto 20px; gap: var(--space-4); align-items: center; padding: var(--space-3) var(--space-3); border-bottom: 1px solid var(--brand-rule); }
.queue .rcode { font-family: var(--brand-font-figures); font-size: var(--text-sm); }
.queue .rstate { display: inline-flex; gap: 6px; align-items: center; font-size: var(--text-sm); font-weight: 600; }
.queue li.out { position: relative; background: color-mix(in srgb, var(--brand-ink) 4%, var(--brand-surface)); }
.queue li.out::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 5px;
  background: repeating-linear-gradient(45deg, color-mix(in srgb, var(--brand-ink) 48%, transparent) 0 2.5px, transparent 2.5px 5px); }
@media (prefers-contrast: more), print { .queue li.out::before { background: color-mix(in srgb, var(--brand-ink) 48%, var(--brand-surface)); } }
@media (forced-colors: active) { .queue li.out::before { display: none; } .queue li.out { border-left: 5px solid CanvasText; } }
"""


def interlock_page(left_extra="", inline_phone="", opener=""):
    return f"""<header class="appbar"><div class="appbar-in"><a class="brand" href="#">{BURGEE_BAND}<b>South Bay Sailing Club</b></a></div></header>
<div class="signin-wrap"><div class="signin-row">
<form class="signin" action="#" onsubmit="return false">
<h1>Enter your sign-in code</h1>
<p style="margin-top:var(--space-3)">Interlock has sent a sign-in code to Alex Morgan's club address:</p>
<p class="addr">{ADDR}</p>
{inline_phone}
<div class="field"><label for="code">Sign-in code</label><span class="hint" id="code-hint">The code has six digits and lasts 10 minutes.</span>
<input id="code" name="code" inputmode="numeric" autocomplete="one-time-code" aria-describedby="code-hint"></div>
<div class="actions"><button class="btn btn-primary" type="submit">Sign in</button></div>
<div class="others"><a href="#">Send a new code</a><a href="#">Choose another member</a>{opener}</div>
</form>
{left_extra}
</div></div>"""


COMMON_CSS = """
.phone-only { display: none !important; }
@media (max-width: 700px) {
  .desk-only { display: none !important; }
  .phone-only { display: revert !important; }
  ul.rows.phone-only { display: block !important; }
  .tabbar.phone-only { display: grid !important; }
  main.page { padding-bottom: 96px; }
  h1 { font-size: 1.625rem; }
  .signin { padding: var(--space-5); border-radius: var(--brand-radius-m); }
  .signin h1 { font-size: 1.5rem; }
  .signin-wrap { padding: var(--space-4); }
  .appbar-in { min-height: 56px; gap: var(--space-3); }
  .brand b { font-size: var(--text-body); }
  .day:nth-child(-n+2) { display: none; }
}
.signin-row { display: flex; gap: var(--space-6); align-items: flex-start; }
"""


def write(rel, html):
    p = HERE / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html)


# ================================================================ Option A
# The Front desk owns the top-level page and frames the app beside it.

A_CSS = COMMON_CSS + """
body { height: 100vh; overflow: hidden; }
.desk { display: grid; grid-template-columns: 72px 1fr; height: 100vh; }
body.comp-open .desk { grid-template-columns: 380px 1fr; }
.desk-col { border-right: 2px solid var(--brand-rule); background: var(--brand-surface); display: flex; flex-direction: column; min-height: 0; }
.desk-col .comp { flex: 1; }
body:not(.comp-open) .desk-col .comp { display: none; }
body.comp-open .rail { display: none; }
.rail { display: grid; align-content: start; gap: var(--space-2); padding: var(--space-3) 0; justify-items: center; }
.rail button { display: grid; justify-items: center; gap: 4px; width: 64px; padding: var(--space-2) 0; border: 0; background: none; color: var(--brand-ink); font: 600 var(--text-xs)/1.2 var(--brand-font-body); cursor: pointer; border-radius: var(--brand-radius-s); text-align: center; }
.rail .cnt { color: var(--brand-primary); font-weight: 700; }
.framecol { display: flex; flex-direction: column; min-width: 0; min-height: 0; background: var(--brand-surface-2); }
.origin { display: flex; align-items: center; gap: var(--space-2); padding: var(--space-2) var(--space-4); font-size: var(--text-sm); color: var(--brand-muted); }
.origin b { color: var(--brand-ink); font-weight: 600; }
.frameview { flex: 1; overflow: auto; background: var(--brand-ground); border-top: 2px solid var(--brand-rule); position: relative; }
.frameview .tabbar { position: sticky; }
.collapse { margin-left: auto; }
.pbar, .arrived, .pscrim { display: none; }
/* Phone: the visit folds to one 44 px bar. The companion pulls down from it,
   and a code's arrival slides a notice down between the bar and the frame,
   which moves the frame down rather than covering it. */
@media (max-width: 700px) {
  .desk, body.comp-open .desk { grid-template-columns: 1fr; grid-template-rows: auto auto 1fr; }
  .desk-col { display: none; }
  .origin { display: none; }
  .collapse { display: none; }
  .pbar { display: flex; align-items: center; gap: var(--space-2); width: 100%; min-height: 44px; padding: 0 var(--space-4); border: 0; border-bottom: 1px solid var(--brand-rule); background: var(--brand-surface); color: var(--brand-ink); font: 600 var(--text-sm)/1.2 var(--brand-font-body); text-align: left; cursor: pointer; position: relative; z-index: 22; }
  .pbar .avatar { width: 26px; height: 26px; font-size: 0.6875rem; }
  .pbar .cnt { font-weight: 400; color: var(--brand-primary); flex: 1; }
  .pbar .chev { transition: transform var(--brand-dur-fast) var(--brand-ease-std); }
  body.comp-open .pbar .chev { transform: rotate(180deg); }
  body.comp-open .desk-col { display: flex; position: fixed; top: 44px; left: 0; right: 0; height: min(82vh, 640px); z-index: 21; border: 0; border-bottom: 2px solid var(--brand-rule); border-radius: 0 0 var(--brand-radius-l) var(--brand-radius-l); overflow: hidden; animation: pull var(--brand-dur-med) var(--brand-ease-enter); }
  body.comp-open .desk-col .comp { display: flex; }
  body.comp-open .pscrim { display: block; position: fixed; inset: 44px 0 0 0; z-index: 20; background: color-mix(in srgb, var(--brand-ink) 40%, transparent); }
  .arrived { display: grid; grid-template-columns: 1fr 44px; gap: var(--space-2); padding: var(--space-3) 0 var(--space-3) var(--space-4); background: var(--brand-primary-tint); border-bottom: 1px solid var(--brand-rule); overflow: hidden; animation: slide var(--brand-dur-med) var(--brand-ease-enter); }
  .arrived[hidden] { display: none; }
  .arrived .codeline { margin-top: var(--space-2); }
}
@keyframes pull { from { transform: translateY(-100%); } to { transform: none; } }
@keyframes slide { from { max-height: 0; padding-block: 0; } to { max-height: 200px; } }
"""


def a_shell(inner, origin, scene, tab, who="alex", arrived=""):
    first = {"alex": "Alex Morgan", "jamie": "Jamie Chen"}[who]
    ini = {"alex": "AM", "jamie": "JC"}[who]
    rail = f"""<div class="rail">
<button type="button" data-open-companion aria-expanded="false">{i("panel-left-open")}Show your visit</button>
<button type="button" data-open-companion>{i("user")}{first.split()[0]}</button>
<button type="button" data-open-companion>{i("inbox")}Inbox<span class="cnt">1 new</span></button>
<button type="button" data-open-companion>{i("info")}Under the bonnet</button></div>"""
    collapse = f'<button class="iconbtn collapse" type="button" data-close-companion aria-label="Hide this panel">{i("panel-left-close")}</button>'
    comp = companion(scene, tab, who, closable=True).replace(
        f'<button class="iconbtn" type="button" data-close-companion aria-label="Close this panel">{i("x")}</button>', collapse)
    pbar = f"""<button class="pbar" type="button" data-open-companion aria-expanded="false" aria-controls="companion"><span class="avatar av-{who}" aria-hidden="true">{ini}</span><span>{first}</span><span class="cnt">1 new message</span><span class="vh">Your visit</span>{i("chevron-down","i chev")}</button>"""
    return f"""<div class="desk">
{pbar}
{arrived}
<aside class="desk-col">{rail}{comp}</aside>
<div class="pscrim" data-close-companion></div>
<div class="framecol">
<div class="origin">{i("info","i i-sm")}<span>{origin}</span></div>
<div class="frameview">{inner}</div>
</div></div>"""


A_URLS = {
    "signin": "frontdesk.backbar.run/bookings/boats?day=2026-12-12",
    "bookings": "frontdesk.backbar.run/bookings/boats?day=2026-12-12",
    "requests": "frontdesk.backbar.run/requests/queue",
}

WIN_CSS = """
body { margin: 0; height: 100vh; display: flex; flex-direction: column; background: #e7ebf0; font-family: system-ui, sans-serif; }
.addr { flex: none; height: 36px; display: flex; align-items: center; gap: 10px; padding: 0 12px; border-bottom: 1px solid #b8c0cb; font-size: 13px; color: #39424e; }
.addr .field { flex: 1; max-width: 640px; height: 24px; display: flex; align-items: center; padding: 0 10px; background: #fff; border: 1px solid #b8c0cb; border-radius: 4px; }
.addr .nav { letter-spacing: 6px; color: #5d6775; }
iframe { flex: 1; border: 0; width: 100%; }
"""


def a_window(name, target, url):
    body = f'<div class="addr"><span class="nav" aria-hidden="true">&#8592;&#8594;&#8635;</span><span class="field">{url}</span></div><iframe src="{target}" title="The Front desk"></iframe>'
    write(f"a/{name}", f"<!doctype html><html lang=en-AU><head><meta charset=utf-8><title>A: in a browser window</title><style>{WIN_CSS}</style></head><body>{body}</body></html>")


def build_a():
    arrived = f"""<div class="arrived" role="status"><div><p class="small"><b>The sign-in code for Alex has arrived in the club's inbox.</b></p>
<div class="codeline"><span class="code" style="font-size:1.5rem">{CODE_SHOWN}</span><button class="btn btn-secondary btn-sm" type="button" data-copy="{CODE}">{i("copy","i i-sm")}Copy the code</button></div></div>
<button class="iconbtn" type="button" aria-label="Hide this notice" onclick="this.parentNode.hidden=true">{i("x")}</button></div>"""
    write("a/signin.html", page("A: sign-in", a_shell(interlock_page(), "You are signing in at <b>signin.backbar.run</b>.", "signin", "inbox", arrived=arrived), extra_css=A_CSS, body_class="comp-open auto-open"))
    who = f'<span class="who">{"<span class=avatar aria-hidden=true>AM</span>"}<span class="desk-only">Alex Morgan</span></span>'
    app = appbar("Bookings", ["Boats", "Rooms", "My bookings"], who) + bookings_main().replace("{FOOTER_EXTRA}", "") + TABBAR
    write("a/bookings.html", page("A: Bookings", a_shell(app, "You are using Bookings at <b>bookings.backbar.run</b>.", "booking", "bonnet"), extra_css=A_CSS))
    who = '<span class="who"><span class="avatar" aria-hidden="true">JC</span><span class="desk-only">Jamie Chen</span></span>'
    app = appbar("Requests", ["Queue", "Raised by me"], who) + requests_main().replace("{FOOTER_EXTRA}", "")
    write("a/requests.html", page("A: Requests", a_shell(app, "You are using Requests at <b>requests.backbar.run</b>.", "requests", "identity", who="jamie"), pack="chartroom", extra_css=A_CSS + REQ_CSS))
    a_window("window-signin.html", "signin.html", A_URLS["signin"])
    a_window("window-bookings.html", "bookings.html", A_URLS["bookings"])
    a_window("window-bookings-open.html", "bookings.html#open", A_URLS["bookings"])
    a_window("window-requests-open.html", "requests.html#open", A_URLS["requests"])


# ================================================================ Option B
# Each app's own name in its bar opens a drawer; the drawer's contents are a
# frame served by the Front desk. On the sign-in page the drawer is docked open.

B_CSS = COMMON_CSS + """
#companion { position: fixed; top: 0; right: 0; bottom: 0; width: var(--sheet-w); z-index: 30; border-left: 2px solid var(--brand-rule);
  transform: translateX(100%); visibility: hidden; transition: transform var(--brand-dur-med) var(--brand-ease-enter), visibility 0s linear var(--brand-dur-med); }
body.comp-open #companion { transform: none; visibility: visible; transition: transform var(--brand-dur-med) var(--brand-ease-enter); }
@media (min-width: 1200px) { body.comp-open .shift { margin-right: var(--sheet-w); } }
.scrim { display: none; }
@media (max-width: 1199px) { body.comp-open .scrim { display: block; position: fixed; inset: 0; background: color-mix(in srgb, var(--brand-ink) 40%, transparent); z-index: 25; } }
.drawer-foot { padding: var(--space-3) var(--space-4); border-top: 1px solid var(--brand-rule); font-size: var(--text-sm); color: var(--brand-muted); }
.who .lines { display: grid; text-align: left; line-height: 1.25; }
.who .lines small { font-size: var(--text-sm); opacity: 0.92; }
.grabber { display: none; }
@media (max-width: 700px) {
  #companion { top: auto; left: 0; width: auto; height: 88vh; border-left: 0; border-top: 2px solid var(--brand-rule);
    border-radius: var(--brand-radius-l) var(--brand-radius-l) 0 0; transform: translateY(100%); }
  body.comp-open #companion { transform: none; }
  body.medium #companion { height: 50vh; }
  body.medium .scrim { display: none !important; }
  .grabber { display: block; width: 36px; height: 5px; border-radius: 3px; background: var(--brand-edge); margin: var(--space-2) auto 0; border: 0; padding: 0; }
  .grabber-hit { display: grid; place-items: center; height: 24px; background: none; border: 0; width: 100%; }
  .drawer-foot { display: none; }
}
"""

B_OPEN = '<button class="btn-quiet" type="button" data-open-companion style="border:0;background:none;padding:0;font:inherit;text-align:left;cursor:pointer;text-decoration:underline">Show the club\'s inbox</button>'
B_FOOT = '<div class="drawer-foot">The Front desk shows this panel from its own address, frontdesk.backbar.run.</div>'
B_GRAB = '<button class="grabber-hit phone-only" type="button" aria-label="Resize the panel"><span class="grabber"></span></button>'


def build_b():
    comp = companion("signin", "inbox", fill=True, head_extra=B_GRAB, foot=B_FOOT)
    body = f'<div class="shift">{interlock_page(opener=B_OPEN)}</div><div class="scrim" data-close-companion></div>{comp}'
    write("b/signin.html", page("B: sign-in", body, extra_css=B_CSS, body_class="comp-open medium"))
    who = f"""<button class="who" type="button" data-open-companion aria-expanded="false" aria-controls="companion"><span class="avatar" aria-hidden="true">AM</span>
<span class="lines desk-only"><span>Alex Morgan</span><small>1 new message</small></span><span class="phone-only small">1 new</span></button>"""
    app = appbar("Bookings", ["Boats", "Rooms", "My bookings"], who) + bookings_main().replace("{FOOTER_EXTRA}", "") + TABBAR
    comp = companion("booking", "bonnet", head_extra=B_GRAB, foot=B_FOOT)
    write("b/bookings.html", page("B: Bookings", f'<div class="shift">{app}</div><div class="scrim" data-close-companion></div>{comp}', extra_css=B_CSS))
    who = who.replace("AM", "JC").replace("Alex Morgan", "Jamie Chen")
    app = appbar("Requests", ["Queue", "Raised by me"], who) + requests_main().replace("{FOOTER_EXTRA}", "")
    comp = companion("requests", "identity", who="jamie", head_extra=B_GRAB, foot=B_FOOT)
    write("b/requests.html", page("B: Requests", f'<div class="shift">{app}</div><div class="scrim" data-close-companion></div>{comp}', pack="chartroom", extra_css=B_CSS + REQ_CSS))


# ================================================================ Option C
# Interlock's code page holds the inbox as part of its own layout (a
# same-origin route proxied to the Front desk). In the apps, the visit is the
# Front desk's own page in a separate tab or window.

C_CSS = COMMON_CSS + """
.inbox-col { flex: 1; max-width: 34rem; background: var(--brand-surface); border: 1px solid var(--brand-rule); border-radius: var(--brand-radius-l); padding: var(--space-5); display: grid; gap: var(--space-4); }
.inbox-col h2 { font-size: var(--text-lg); }
.arrive { margin-top: var(--space-4); padding: var(--space-3) var(--space-4); background: var(--brand-primary-tint); border-radius: var(--brand-radius-s); }
.arrive .codeline { margin-top: var(--space-2); }
details summary { cursor: pointer; font-weight: 700; min-height: 44px; display: list-item; padding-top: 10px; }
details > div { display: grid; gap: var(--space-3); }
.menuwrap { position: relative; }
.menu { position: absolute; right: 0; top: calc(100% + 6px); background: var(--brand-surface); color: var(--brand-ink); border: 1px solid var(--brand-rule); border-radius: var(--brand-radius-m); padding: var(--space-2); min-width: 17rem; display: none; z-index: 10; box-shadow: 0 6px 18px color-mix(in srgb, var(--brand-shadow) 14%, transparent); }
body.comp-open .menu { display: grid; }
.menu a { display: flex; gap: var(--space-3); align-items: center; padding: var(--space-3); color: inherit; text-decoration: none; border-radius: var(--brand-radius-s); min-height: 44px; }
.menu a:first-child { background: var(--brand-surface-2); }
.menu small { display: block; color: var(--brand-muted); font-size: var(--text-sm); }
"""


def build_c():
    inbox_col = f"""<section class="inbox-col desk-only pack-sailcloth" aria-labelledby="inb">
<h2 id="inb">Alex Morgan's club inbox</h2>
{code_letter(fill=True)}
<p class="small muted">Booking confirmations and request updates will arrive in the same inbox once you have signed in.</p>
<details><summary>Under the bonnet</summary><div>{bonnet_panel("signin")}</div></details>
<p class="small"><a href="#">Open the whole inbox in a separate tab</a></p>
</section>"""
    inline = f"""<div class="arrive phone-only" role="status"><p class="small"><b>The code has arrived in Alex's club inbox:</b></p>
<div class="codeline"><span class="code" style="font-size:1.5rem">{CODE_SHOWN}</span><button class="btn btn-primary btn-sm" type="button" data-fill="{CODE}">Use this code</button></div>
<p class="small" style="margin-top:var(--space-2)"><a href="#">Open the whole inbox</a></p></div>"""
    write("c/signin.html", page("C: sign-in", interlock_page(inbox_col, inline), extra_css=C_CSS))

    menu = f"""<span class="menuwrap"><button class="who" type="button" data-open-companion aria-expanded="false" aria-haspopup="true"><span class="avatar" aria-hidden="true">AM</span><span class="desk-only">Alex Morgan</span></button>
<span class="menu" role="menu"><a role="menuitem" href="desk.html" target="southbay-desk">{i("inbox")}<span>Your visit and inbox<small>Opens in a separate tab</small></span></a><a role="menuitem" href="#">{i("log-out")}Sign out</a></span></span>"""
    footer = f'<a href="desk.html" target="southbay-desk">Open your visit and inbox in a separate tab</a>'
    app = appbar("Bookings", ["Boats", "Rooms", "My bookings"], menu) + bookings_main().replace("{FOOTER_EXTRA}", footer) + TABBAR
    write("c/bookings.html", page("C: Bookings", app, extra_css=C_CSS))

    desk_css = C_CSS + """
body { background: var(--brand-surface); }
.deskbar { display: flex; align-items: center; gap: var(--space-3); min-height: 56px; padding: 0 var(--space-4); background: var(--brand-band); color: var(--brand-on-band); font-weight: 700; }
.deskbar svg { width: 30px; height: 20px; }
.comp { min-height: calc(100vh - 56px); }
.comp .comp-head svg.burgee { display: none; }
.apps { padding: 0 var(--space-4) var(--space-5); font-size: var(--text-sm); }
"""
    for scene, tab, who, name in [("booking", "bonnet", "alex", "desk.html"), ("signin", "inbox", "alex", "desk-inbox.html"), ("requests", "identity", "jamie", "desk-jamie.html")]:
        body = f"""<div class="deskbar">{BURGEE_BAND}<span>Front desk</span></div>
{companion(scene, tab, who, closable=False)}"""
        write(f"c/{name}", page("C: Your visit", body, extra_css=desk_css))

    # The open state on a desktop: two windows, drawn side by side.
    twin_css = """
body { margin: 0; background: #c9cfd8; height: 100vh; overflow: hidden; font-family: system-ui, sans-serif; }
.screen { display: flex; gap: 12px; padding: 12px; height: 100vh; box-sizing: border-box; }
.win { display: flex; flex-direction: column; background: #fff; border: 1px solid #8d96a3; border-radius: 6px; overflow: hidden; }
.win .bar { height: 30px; flex: none; display: flex; align-items: center; gap: 8px; padding: 0 10px; background: #e7ebf0; border-bottom: 1px solid #b8c0cb; font-size: 12px; color: #39424e; }
.win .bar b { font-weight: 600; }
.win iframe { border: 0; flex: 1; width: 100%; }
.big { flex: 1; } .small { width: 420px; flex: none; }
"""
    for app, desk, name in [("bookings.html", "desk.html", "two-windows.html"), ("requests.html", "desk-jamie.html", "two-windows-requests.html")]:
        host = app.split(".")[0]
        body = f"""<div class="screen">
<div class="win big"><div class="bar"><b>{host}.backbar.run</b></div><iframe src="{app}" title="{host.title()}"></iframe></div>
<div class="win small"><div class="bar"><b>frontdesk.backbar.run</b>&nbsp;opened from {host.title()}</div><iframe src="{desk}" title="Your visit"></iframe></div>
</div>"""
        write(f"c/{name}", f"<!doctype html><html lang=en-AU><head><meta charset=utf-8><title>C: two windows</title><style>{twin_css}</style></head><body>{body}</body></html>")

    who = menu.replace("AM", "JC").replace("Alex Morgan", "Jamie Chen").replace("desk.html", "desk-jamie.html")
    app = appbar("Requests", ["Queue", "Raised by me"], who) + requests_main().replace("{FOOTER_EXTRA}", footer.replace("desk.html", "desk-jamie.html"))
    write("c/requests.html", page("C: Requests", app, pack="chartroom", extra_css=C_CSS + REQ_CSS))


if __name__ == "__main__":
    build_a(); build_b(); build_c()
    print("built")
