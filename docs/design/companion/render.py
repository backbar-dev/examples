#!/usr/bin/env python3
"""Renders every option at 1440 by 900 and 390 by 844 into shots/, and
reports any page that scrolls sideways. Run: python3 render.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent.resolve()
SHOTS = [
    # (file, option, scene, width)
    ("a/window-signin.html", "a-signin-desktop", "desktop"), ("a/signin.html", "a-signin-phone", "phone"),
    ("a/window-bookings.html", "a-bookings-closed-desktop", "desktop"), ("a/window-bookings-open.html", "a-bookings-open-desktop", "desktop"),
    ("a/bookings.html", "a-bookings-closed-phone", "phone"), ("a/bookings.html#open", "a-bookings-open-phone", "phone"),
    ("a/window-requests-open.html", "a-requests-open-desktop", "desktop"),
    ("b/signin.html", "b-signin-desktop", "desktop"), ("b/signin.html", "b-signin-phone", "phone"),
    ("b/bookings.html", "b-bookings-closed-desktop", "desktop"), ("b/bookings.html#open", "b-bookings-open-desktop", "desktop"),
    ("b/bookings.html", "b-bookings-closed-phone", "phone"), ("b/bookings.html#open", "b-bookings-open-phone", "phone"),
    ("b/requests.html#open", "b-requests-open-desktop", "desktop"),
    ("c/signin.html", "c-signin-desktop", "desktop"), ("c/signin.html", "c-signin-phone", "phone"),
    ("c/bookings.html", "c-bookings-closed-desktop", "desktop"), ("c/two-windows.html", "c-bookings-open-desktop", "desktop"),
    ("c/bookings.html", "c-bookings-closed-phone", "phone"), ("c/desk.html", "c-bookings-open-phone", "phone"),
    ("c/two-windows-requests.html", "c-requests-open-desktop", "desktop"),
]
SIZES = {"desktop": (1440, 900, 1), "phone": (390, 844, 2)}

with sync_playwright() as p:
    br = p.chromium.launch()
    for f, name, size in SHOTS:
        w, h, dsf = SIZES[size]
        ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=dsf, reduced_motion="reduce")
        pg = ctx.new_page()
        pg.goto((HERE / f.split("#")[0]).as_uri() + ("#open" if "#open" in f else ""))
        pg.wait_for_timeout(400)
        sw = pg.evaluate("document.documentElement.scrollWidth")
        if sw > w:
            print(f"SIDEWAYS {name}: {sw} > {w}")
        pg.screenshot(path=str(HERE / "shots" / f"{name}.png"))
        ctx.close()
    br.close()
print("rendered", len(SHOTS))
