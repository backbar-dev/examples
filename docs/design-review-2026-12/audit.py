"""Screenshot and measure pages: spacing values, type sizes, radii, contrast
(WCAG 2.2 AA), line length, table overflow, and the 'generated' tells.

    python3 audit.py <outdir> <surface-set> [widths] [schemes]
"""
import hashlib
import json
import pathlib
import sys
import urllib.parse

from playwright.sync_api import sync_playwright

SETS = {
    "block": ("http://localhost:18090", None, [
        ("home", "/"), ("start-infra", "/start/infrastructure/"), ("start-creator", "/start/creator/"),
        ("explore-demo", "/explore/demo/"), ("reference", "/reference/"), ("operate", "/operate/")]),
    "monitor": ("http://localhost:18090", None, [
        ("overview", "/monitor/"), ("resources", "/monitor/resources/?window=1h"), ("services", "/monitor/services/"),
        ("assurance", "/monitor/assurance/"), ("deployments", "/monitor/deployments/"), ("method", "/monitor/method/")]),
    "tpl": ("http://127.0.0.1:8104", "ana.ruiz@example.org|user,admin", [
        ("home", "/"), ("notes", "/notes"), ("elements", "/elements"), ("admin", "/admin")]),
    "cr3": ("http://127.0.0.1:8101", "ana.ruiz@example.org|user,admin", [
        ("home", "/"), ("requests", "/requests"), ("new", "/requests/new"), ("record", "/requests/1"),
        ("staff-record", "/admin/requests/1"), ("report", "/admin/report")]),
    "cr4": ("http://127.0.0.1:8102", "ana.ruiz@example.org|user,admin", [
        ("home", "/"), ("assets", "/assets"), ("asset", "/assets/1"), ("loans", "/loans"), ("faults", "/faults"),
        ("labels", "/admin/labels")]),
    "cr5": ("http://127.0.0.1:8103", "ana.ruiz@example.org|user,admin", [
        ("home", "/"), ("availability", "/availability?resource=1"), ("reservations", "/reservations"),
        ("resources", "/resources"), ("admin-resources", "/admin/resources"), ("rules", "/admin/rules")]),
    "tplnew": ("http://127.0.0.1:8105", "ana.ruiz@example.org|user,admin", [
        ("home", "/"), ("notes", "/notes"), ("elements", "/elements"), ("admin", "/admin")]),
    "blocktpl": ("http://localhost:18200", None, [
        ("home", "/"), ("section", "/guidelines/"), ("page", "/guidelines/parking/")]),
}

AUDIT_JS = r"""
() => {
  const out = {spacing:{}, fonts:{}, radii:{}, topBorders:[], pills:0, badgeLike:0, boxed:0,
               contrastFails:[], measures:[], tables:[], numerals:{tabular:0, proportional:0}, colours:{}};
  const tally = (m,k) => { m[k] = (m[k]||0)+1; };
  const vis = el => { const r = el.getBoundingClientRect(); if (r.width<=0||r.height<=0) return false;
    const s = getComputedStyle(el); return s.visibility!=='hidden' && s.display!=='none' && parseFloat(s.opacity)>0; };
  const name = el => el.tagName.toLowerCase() + (el.classList.length ? '.'+[...el.classList].slice(0,2).join('.') : '');
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return [p[0],p[1],p[2], p.length>3?p[3]:1]; };
  const lum = ([r,g,b]) => { const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const blend = (fg,bg) => [0,1,2].map(i => fg[i]*fg[3] + bg[i]*(1-fg[3])).concat(1);
  const bgOf = el => { let stack=[]; for (let e=el; e; e=e.parentElement) { const s=getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage!=='none' && !s.backgroundImage.startsWith('url')) stack.hasImage = true;
      const c = parse(s.backgroundColor); if (c && c[3]>0) { stack.push(c); if (c[3]>=1) break; } }
    let base=[255,255,255,1]; const root=parse(getComputedStyle(document.documentElement).backgroundColor);
    if (root && root[3]>0) base=root; for (let i=stack.length-1;i>=0;i--) base=blend(stack[i],base); return [base, !!stack.hasImage]; };
  const all = [...document.querySelectorAll('body *')].filter(vis);
  for (const el of all) {
    const s = getComputedStyle(el);
    for (const p of ['marginTop','marginBottom','paddingTop','paddingBottom','paddingLeft','paddingRight','rowGap','columnGap']) {
      const v = parseFloat(s[p]); if (v>0 && !isNaN(v)) tally(out.spacing, Math.round(v*2)/2); }
    const direct = [...el.childNodes].some(n => n.nodeType===3 && n.textContent.trim().length>0);
    const rad = s.borderTopLeftRadius;
    const hasBox = parseFloat(s.borderTopWidth)>0 || (parse(s.backgroundColor)||[0,0,0,0])[3]>0;
    if (rad !== '0px' && hasBox) tally(out.radii, rad);
    if (direct) {
      tally(out.fonts, Math.round(parseFloat(s.fontSize)*10)/10 + 'px/' + s.fontWeight);
      const r = el.getBoundingClientRect();
      if (parseFloat(rad)>=r.height/2-1 && hasBox && r.height<48) out.pills++;
      const fg = parse(s.color); const [bg, img] = bgOf(el);
      if (fg) { const f = blend(fg,bg); const L1=lum(f), L2=lum(bg); const ratio=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
        const size=parseFloat(s.fontSize), bold=parseInt(s.fontWeight)>=700; const large = size>=24 || (bold && size>=18.66);
        const need = large?3:4.5;
        if (ratio < need) out.contrastFails.push({el:name(el), text:el.textContent.trim().slice(0,50), ratio:Math.round(ratio*100)/100, need, fg:s.color, bg:'rgb('+bg.slice(0,3).map(Math.round).join(',')+')', overImage:img});
      }
      if (/\d/.test(el.textContent) && (el.closest('td,th,.num,dd,[class*=stat],[class*=figure],[class*=metric]'))) {
        if (s.fontVariantNumeric.includes('tabular')) out.numerals.tabular++; else out.numerals.proportional++; }
    }
    const bt=parseFloat(s.borderTopWidth), bb=parseFloat(s.borderBottomWidth), bl=parseFloat(s.borderLeftWidth);
    if (bt>=3 && bb<bt && bl<bt) out.topBorders.push(name(el)+' '+s.borderTopColor);
    if (/badge|chip|pill|tag|status|label/.test(el.className && el.className.baseVal===undefined ? el.className : '') && el.textContent.trim().length<40) out.badgeLike++;
    if (bl>0 && bt>0 && rad!=='0px' && parseFloat(s.paddingTop)>=12) out.boxed++;
    if (/^(P|LI|DD)$/.test(el.tagName) && el.textContent.trim().length>140) {
      const lh = parseFloat(s.lineHeight) || parseFloat(s.fontSize)*1.5; const r=el.getBoundingClientRect();
      const lines = Math.max(1, Math.round(r.height/lh));
      if (lines>=2) out.measures.push(Math.round(el.textContent.trim().length/lines));
    }
    if (direct) tally(out.colours, s.color);
  }
  for (const t of document.querySelectorAll('table')) {
    const par = t.parentElement; const s = getComputedStyle(par);
    out.tables.push({wrap: name(par), tableW: Math.round(t.scrollWidth), boxW: Math.round(par.clientWidth), scrolls: /(auto|scroll)/.test(s.overflowX), pageOverflow: t.getBoundingClientRect().right > document.documentElement.clientWidth+1});
  }
  out.docOverflow = document.documentElement.scrollWidth - document.documentElement.clientWidth;
  out.topBordersCount = out.topBorders.length; out.topBorders = [...new Set(out.topBorders)].slice(0,8);
  out.contrastFails = out.contrastFails.slice(0,25);
  const ms = out.measures.sort((a,b)=>a-b); out.measure = ms.length? {n:ms.length, min:ms[0], median:ms[Math.floor(ms.length/2)], max:ms[ms.length-1]}:null; delete out.measures;
  return out;
}
"""


def main():
    outdir = pathlib.Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
    sets = sys.argv[2].split(",")
    widths = [int(w) for w in (sys.argv[3] if len(sys.argv) > 3 else "1280,390").split(",")]
    schemes = (sys.argv[4] if len(sys.argv) > 4 else "light,dark").split(",")
    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for sname in sets:
            base, who, pages = SETS[sname]
            for scheme in schemes:
                for w in widths:
                    ctx = b.new_context(viewport={"width": w, "height": 900}, color_scheme=scheme)
                    if who:
                        ctx.add_cookies([{"name": "kit_dev_identity", "value": urllib.parse.quote(who), "url": base}])
                    pg = ctx.new_page()
                    for pname, path in pages:
                        try:
                            r = pg.goto(base + path)
                            pg.wait_for_load_state("networkidle", timeout=8000)
                        except Exception as e:
                            print("ERR", sname, pname, e); continue
                        pg.wait_for_timeout(400)
                        f = outdir / ("%s-%s-%d-%s.png" % (sname, pname, w, scheme))
                        pg.screenshot(path=str(f), full_page=True)
                        data = pg.evaluate(AUDIT_JS)
                        data["status"] = r.status if r else None
                        data["shot"] = f.name
                        data["hash"] = hashlib.md5(f.read_bytes()).hexdigest()[:8]
                        results["%s/%s/%d/%s" % (sname, pname, w, scheme)] = data
                        print(sname, pname, w, scheme, r.status if r else None, "fails", len(data["contrastFails"]), "overflow", data["docOverflow"])
                    ctx.close()
        b.close()
    (outdir / ("audit-%s.json" % "-".join(sets))).write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
