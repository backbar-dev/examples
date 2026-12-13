"""Brand pack colour derivation in OKLCH, with the contrast checks.

A pack gives seed colours. Every token, in light and in dark, is a tone of a
seed: the seed's hue kept, its lightness set to a fixed step, its chroma
capped for the role and pulled into the sRGB gamut. Nothing is mixed in sRGB,
which is what turned the old dark tints brown and olive.
"""
import math

# ---------------------------------------------------------------- colour math
def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def rgb2hex(c):
    return '#' + ''.join('%02x' % max(0, min(255, round(v * 255))) for v in c)

def _lin(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

def _gam(v):
    return 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1 / 2.4)) - 0.055

def rgb2oklab(c):
    r, g, b = (_lin(v) for v in c)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)

def oklab2rgb_lin(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)

def hex2lch(h):
    L, a, b = rgb2oklab(hex2rgb(h))
    C = math.hypot(a, b)
    H = math.degrees(math.atan2(b, a)) % 360
    return L, C, H

def lch2hex(L, C, H):
    """OKLCH to hex, reducing chroma until the colour is inside sRGB."""
    for _ in range(60):
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        lin = oklab2rgb_lin(L, a, b)
        if all(-1e-4 <= v <= 1 + 1e-4 for v in lin):
            return rgb2hex(tuple(_gam(min(1, max(0, v))) for v in lin))
        C *= 0.94
    return rgb2hex(tuple(_gam(min(1, max(0, v))) for v in oklab2rgb_lin(L, 0, 0)))

def lum(h):
    r, g, b = (_lin(v) for v in hex2rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)

def apca(text, bg):
    """APCA-W3 0.0.98G-4g Lc, absolute value, for reference only."""
    def y(h):
        r, g, b = hex2rgb(h)
        return 0.2126729 * r ** 2.4 + 0.7151522 * g ** 2.4 + 0.0721750 * b ** 2.4
    yt, yb = y(text), y(bg)
    clamp = lambda v: v if v > 0.022 else v + (0.022 - v) ** 1.414
    yt, yb = clamp(yt), clamp(yb)
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        lc = 0 if s < 0.1 else s - 0.027
    else:
        s = (yb ** 0.65 - yt ** 0.62) * 1.14
        lc = 0 if s > -0.1 else s + 0.027
    return abs(lc * 100)

def tone(seed, L, cmax):
    _, C, H = hex2lch(seed)
    return lch2hex(L, min(C, cmax), H)

def solve(seed, start, cmax, ok, step, limit=0.6):
    """Moves a tone's lightness by step from start until ok(colour) holds."""
    L = start
    for _ in range(int(limit / abs(step))):
        c = tone(seed, L, cmax)
        if ok(c):
            return c, L
        L += step
    return tone(seed, L, cmax), L

# ---------------------------------------------------------------- derivation
STATUS = {"success": "#1f7a4d", "warning": "#a86a00", "danger": "#b3261e"}
ROLES = ["primary", "highlight", "accent-1", "accent-2", "accent-3"]

def derive(p):
    """p: dict with seeds (5 hex: primary, highlight, accent 1-3), neutral
    (hue source hex) and neutral_chroma, plus optional light/dark lightness
    settings. Returns {'light': {...}, 'dark': {...}} token dicts."""
    seeds = dict(zip(ROLES, p["seeds"]))
    nseed = p.get("neutral", p["seeds"][0])
    nc = p.get("neutral_chroma", 0.012)
    out = {}

    # ---- light
    t = {}
    t["ground"] = p.get("light_ground_hex") or tone(nseed, p.get("light_ground", 0.985), nc * 0.6)
    t["surface"] = p.get("light_surface_hex") or tone(nseed, p.get("light_surface", 1.0), nc * 0.6)
    t["surface-2"] = tone(nseed, p.get("light_surface2", 0.965), nc * 1.5)
    t["ink"] = tone(nseed, p.get("light_ink", 0.24), max(nc * 2.5, 0.02))
    for r in ROLES:
        t[r + "-tint"] = tone(seeds[r], p.get("light_tint", 0.955), p.get("tint_chroma", 0.035))
    bgs = [t["ground"], t["surface"], t["surface-2"], t["primary-tint"]]
    t["muted"], _ = solve(nseed, 0.62, nc * 2.5, lambda c: all(ratio(c, b) >= 5.0 for b in bgs), -0.01)
    t["rule"] = tone(nseed, p.get("light_rule", 0.89), nc * 1.5)
    t["edge"], _ = solve(nseed, 0.72, nc * 2.5, lambda c: all(ratio(c, b) >= 3.0 for b in (t["ground"], t["surface"], t["surface-2"])), -0.01)
    for r in ROLES:
        L0, C0, _ = hex2lch(seeds[r])
        if r == "highlight":
            t[r] = seeds[r]
        else:
            # Darken in OKLCH until white text reaches 4.5:1, keeping hue.
            t[r], _ = solve(seeds[r], min(L0, 0.75), C0, lambda c: ratio(c, "#ffffff") >= 4.6 and ratio(c, t["ground"]) >= 4.6 and ratio(c, t[r + "-tint"]) >= 4.6, -0.01)
        t["on-" + r] = "#ffffff" if ratio(t[r], "#ffffff") >= ratio(t[r], t["ink"]) else t["ink"]
    _pl = hex2lch(t["primary"])[0]
    t["primary-deep"] = tone(seeds["primary"], _pl - 0.12, 0.2)
    t["link"] = p.get("light_link") or t["primary"]
    t["link"] = t["link"] if ratio(t["primary"], t["surface"]) >= 4.5 else t["ink"]
    for s, h in STATUS.items():
        t[s] = h
        t[s + "-ink"] = tone(h, 0.36, 0.09)
        t[s + "-tint"] = tone(h, 0.955, 0.035)
    t["on-danger"] = "#ffffff"
    t["band"] = p.get("light_band") or t["primary"]
    t["on-band"] = "#ffffff" if ratio(t["band"], "#ffffff") >= 4.5 else t["ink"]
    t["footer"] = t[p["footer_role"]] if p.get("footer_role") else (p.get("light_footer") or t["band"])
    t["on-footer"] = "#ffffff" if ratio(t["footer"], "#ffffff") >= 4.5 else t["ink"]
    t["focus"] = t["ink"]
    t["focus-halo"] = t["highlight"]
    t["shadow"] = t["ink"]
    out["light"] = t

    # ---- dark: elevation by lightness, tones of the same hues
    d = {}
    g = p.get("dark_ground", 0.2)
    # Warm neutrals (hue 20 to 100) read as brown at low lightness, so
    # their dark chroma is capped harder.
    _nh = hex2lch(nseed)[2]
    nc = min(nc, 0.005) if 20 <= _nh <= 100 else nc
    d["ground"] = tone(nseed, g, nc * 1.3)
    d["surface"] = tone(nseed, g + 0.04, nc * 1.3)
    d["surface-2"] = tone(nseed, g + 0.08, nc * 1.5)
    d["ink"] = tone(nseed, p.get("dark_ink", 0.93), min(nc, 0.012))
    for r in ROLES:
        d[r + "-tint"] = tone(seeds[r], g + p.get("dark_tint_step", 0.11), p.get("dark_tint_chroma", 0.045))
    bgs = [d["ground"], d["surface"], d["surface-2"], d["primary-tint"]]
    d["muted"], _ = solve(nseed, 0.66, nc * 2, lambda c: all(ratio(c, b) >= 6.0 for b in bgs), 0.01)
    d["rule"] = tone(nseed, g + 0.14, nc * 1.5)
    d["edge"], _ = solve(nseed, 0.5, nc * 2, lambda c: all(ratio(c, b) >= 3.0 for b in (d["ground"], d["surface"], d["surface-2"])), 0.01)
    for r in ROLES:
        cap = p.get("dark_fill_chroma", 0.11)
        start = p.get("dark_fill", 0.78)
        # Light enough for dark text on it, and 3:1 against the page.
        d[r], _ = solve(seeds[r], start, cap, lambda c: ratio(c, d["ground"]) >= 4.6 and ratio(c, d["surface-2"]) >= 3.0, 0.01)
        d["on-" + r] = tone(seeds[r], 0.2, 0.04)
        if ratio(d[r], d["on-" + r]) < 4.6:
            d["on-" + r] = d["ground"]
    d["primary-deep"] = tone(seeds["primary"], hex2lch(d["primary"])[0] - 0.2, 0.1)
    d["link"] = d["primary"] if not p.get("dark_link_role") else d[p["dark_link_role"]]
    for s, h in STATUS.items():
        d[s] = tone(h, 0.76, 0.13)
        d[s + "-ink"] = tone(h, 0.88, 0.06)
        d[s + "-tint"] = tone(h, g + 0.09, 0.05)
    d["on-danger"] = tone(STATUS["danger"], 0.2, 0.04)
    d["band"] = tone(p.get("dark_band_seed", p["seeds"][0]), g + p.get("dark_band_step", 0.08), p.get("dark_band_chroma", 0.04))
    d["on-band"] = d["ink"]
    d["footer"] = d["surface"] if p.get("footer_role") != "band" else d["band"]
    d["on-footer"] = d["ink"]
    d["focus"] = d["ink"]
    d["focus-halo"] = d["highlight"]
    d["shadow"] = tone(nseed, 0.1, nc)
    out["dark"] = d
    return out

# ---------------------------------------------------------------- checks
TEXT_PAIRS = [
    ("ink", "ground"), ("ink", "surface"), ("ink", "surface-2"), ("muted", "ground"), ("muted", "surface"),
    ("muted", "surface-2"), ("ink", "primary-tint"), ("muted", "primary-tint"), ("link", "surface"), ("link", "ground"), ("link", "primary-tint"),
    ("on-primary", "primary"), ("on-highlight", "highlight"), ("on-band", "band"), ("on-footer", "footer"),
    ("success-ink", "success-tint"), ("warning-ink", "warning-tint"), ("danger-ink", "danger-tint"),
    ("danger-ink", "surface"), ("on-danger", "danger"),
] + [("on-" + r, r) for r in ROLES[2:]] + [("ink", r + "-tint") for r in ROLES[1:]]
NONTEXT_PAIRS = [("edge", "surface"), ("edge", "ground"), ("focus", "ground"), ("focus", "surface"),
                 ("primary", "ground"), ("danger", "surface"), ("success", "surface"), ("warning", "surface")]

def check(tokens):
    rows = []
    for mode in ("light", "dark"):
        t = tokens[mode]
        for a, b in TEXT_PAIRS:
            if a in t and b in t:
                r = ratio(t[a], t[b]); rows.append((mode, "text", a, b, r, r >= 4.5, apca(t[a], t[b])))
        for a, b in NONTEXT_PAIRS:
            if a in t and b in t:
                r = ratio(t[a], t[b]); rows.append((mode, "non-text", a, b, r, r >= 3.0, None))
    return rows

def css_block(t, indent="  "):
    lines = []
    for k, v in t.items():
        lines.append(f"{indent}--brand-{k}: {v};")
    # The site template's names, from the same tones.
    alias = {"accent": t["primary"], "accent-ink": t["on-primary"], "band-ink": t["on-band"],
             "band-deep": t["footer"], "footer-ink": t["on-footer"], "accent-tint": t["primary-tint"],
             "accent-tint-ink": t["ink"]}
    for k, v in alias.items():
        lines.append(f"{indent}--brand-{k}: {v};")
    return "\n".join(lines)
