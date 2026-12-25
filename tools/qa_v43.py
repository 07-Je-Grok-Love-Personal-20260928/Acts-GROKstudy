# -*- coding: utf-8 -*-
"""v4.3 automated verification + 5 phone screenshots."""
import os, sys, math, json, threading, functools
from http.server import HTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))

def start_server():
    handler = functools.partial(SimpleHTTPRequestHandler, directory=ROOT)
    class Quiet(SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw): super().__init__(*a, directory=ROOT, **kw)
        def log_message(self, *a): pass
    srv = HTTPServer(("127.0.0.1", 0), Quiet)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, f"http://127.0.0.1:{port}"

def rel_lum(r, g, b):
    def f(c):
        c /= 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(*c1), rel_lum(*c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

def parse_rgb(s):
    import re
    m = re.findall(r"[\d.]+", s)
    return tuple(int(round(float(x))) for x in m[:3])

def main():
    srv, base = start_server()
    results = {"checks": {}, "fails": []}
    def chk(name, ok, detail=""):
        results["checks"][name] = {"ok": bool(ok), "detail": detail}
        if not ok:
            results["fails"].append(f"{name}: {detail}")
        print(f"[{'PASS' if ok else 'FAIL'}] {name} — {detail}")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--disable-gpu"])
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        page = ctx.new_page()

        # 1. Check all 28 chapters have hard Q&A and discuss Q&A (collapsed by default)
        hard_cnt, disc_cnt, open_disc = 0, 0, 0
        for fn in ["jerusalem.html", "samaria.html", "missions.html", "rome.html"]:
            page.goto(f"{base}/{fn}", wait_until="domcontentloaded")
            info = page.evaluate("""() => {
                const eps = [...document.querySelectorAll('section.ep')];
                return eps.map(ep => ({
                    id: ep.id,
                    hard: ep.querySelectorAll('details.hardq').length,
                    disc: ep.querySelectorAll('details.discq').length,
                    discOpen: ep.querySelectorAll('details.discq[open]').length,
                    discVr: ep.querySelectorAll('details.discq .vr').length,
                    apps: ep.querySelectorAll('.apps li .app-tag').length
                }));
            }""")
            for x in info:
                if x["hard"] > 0: hard_cnt += 1
                if x["disc"] >= 2: disc_cnt += 1
                open_disc += x["discOpen"]
        chk("all_28_hard_qa", hard_cnt == 28, f"{hard_cnt}/28 chapters have hard Q&A")
        chk("all_28_discuss_qa", disc_cnt == 28 and open_disc == 0, f"{disc_cnt}/28 chapters have >=2 discuss Q&As, {open_disc} open by default")

        # 2. Check .vr contrast >= 4.5:1 across all 4 themes
        page.goto(f"{base}/intro.html", wait_until="networkidle")
        for th in ["night", "dusk", "light", "mist"]:
            page.evaluate(f"document.documentElement.setAttribute('data-theme', '{th}')")
            page.wait_for_timeout(120)
            cols = page.evaluate("""() => {
                const vr = document.querySelector('main .vr');
                const bg = getComputedStyle(document.body).backgroundColor;
                const fg = vr ? getComputedStyle(vr).color : 'rgb(0,0,0)';
                return {fg, bg};
            }""")
            cr = contrast_ratio(parse_rgb(cols["fg"]), parse_rgb(cols["bg"]))
            chk(f"vr_contrast_{th}", cr >= 4.5, f"ratio={cr:.2f} (fg={cols['fg']} on bg={cols['bg']})")
        page.evaluate("document.documentElement.setAttribute('data-theme', 'night')")

        # 3. Check rome.html#c27 tocbar active visibility, hide-button non-overlap, and phone TOC drawer focus
        page.goto(f"{base}/rome.html#c27", wait_until="networkidle")
        page.wait_for_timeout(600)
        # Ensure tocbar is visible (scroll slightly into c27 so spy triggers)
        page.evaluate("""() => {
            const el = document.getElementById('c27');
            if (el) window.scrollTo(0, el.offsetTop + 40);
        }""")
        page.wait_for_timeout(700)
        tb = page.evaluate("""() => {
            const bar = document.querySelector('.tocbar');
            const barIn = document.querySelector('.tocbar-in');
            const on = document.querySelector('.tocbar-in a.on');
            const hideBtn = document.querySelector('.tocbar-x');
            if (!bar || !on || !hideBtn) return {ok:false, reason:'missing elements'};
            const or = on.getBoundingClientRect();
            const br = barIn.getBoundingClientRect();
            const hr = hideBtn.getBoundingClientRect();
            const visible = or.left >= br.left - 2 && or.right <= hr.left + 2;
            return {ok: visible, onText: on.textContent.trim(), onLeft: Math.round(or.left), onRight: Math.round(or.right), hideLeft: Math.round(hr.left), barLeft: Math.round(br.left)};
        }""")
        chk("tocbar_c27_visible_no_overlap", tb.get("ok"), json.dumps(tb, ensure_ascii=False))

        # Open phone TOC drawer and verify site-nav collapsed & c27 visible in viewport
        page.click("#tocbtn")
        page.wait_for_timeout(450)
        dr = page.evaluate("""() => {
            const sw = document.querySelector('.toc-site-wrap');
            const toc = document.getElementById('toc');
            const act = document.querySelector('.toc-page a.act, .toc-page .toc-focus');
            const tr = toc.getBoundingClientRect();
            const ar = act ? act.getBoundingClientRect() : null;
            const siteCollapsed = sw ? !sw.open : false;
            const actVisible = ar ? (ar.top >= tr.top && ar.bottom <= tr.bottom) : false;
            return {siteCollapsed, actVisible, actText: act ? act.textContent.trim().slice(0,24) : '', actTop: ar ? Math.round(ar.top) : -1};
        }""")
        chk("phone_toc_drawer_focus", dr["siteCollapsed"] and dr["actVisible"], json.dumps(dr, ensure_ascii=False))
        # Screenshot 3: ch.27 tocbar + phone TOC drawer
        page.screenshot(path="/workspace/acts-v43-3-tocbar-drawer.png")
        page.click("#tocx")
        page.wait_for_timeout(200)

        # Screenshot 4: new discussion Q&A expanded on rome.html#c27
        page.evaluate("""() => {
            const el = document.querySelector('#c27 .co-disc');
            if (el) {
                const d = el.querySelector('details.discq');
                if (d) d.open = true;
                el.scrollIntoView({block:'center'});
            }
        }""")
        page.wait_for_timeout(300)
        page.screenshot(path="/workspace/acts-v43-4-discuss.png")

        # 4. Check history.html progress-report chart: completed state (100%), zero clipping
        page.goto(f"{base}/history.html#h1b", wait_until="networkidle")
        page.wait_for_timeout(500)
        gr = page.evaluate("""() => {
            const box = document.getElementById('an-growth');
            const svg = box.querySelector('svg');
            const pct = box.querySelector('.anim-pct').textContent.trim();
            const vb = svg.viewBox.baseVal;
            const texts = [...svg.querySelectorAll('text')];
            const last = texts.find(t => t.textContent.includes('放胆传讲'));
            const bb = last ? last.getBBox() : null;
            const sw = svg.getBoundingClientRect().width;
            return {pct, vbW: vb.width, textEnd: bb ? Math.round(bb.x + bb.width) : -1, svgRenderedW: Math.round(sw), notClipped: bb ? (bb.x + bb.width < vb.width - 8) : false};
        }""")
        chk("growth_chart_completed_no_clip", gr["pct"] == "100%" and gr["notClipped"] and gr["svgRenderedW"] >= 600, json.dumps(gr, ensure_ascii=False))
        # Scroll growth chart slightly right to verify full readability, then screenshot centered
        page.evaluate("document.getElementById('an-growth').scrollIntoView({block:'start'}); window.scrollBy(0, -100);")
        page.wait_for_timeout(300)
        page.screenshot(path="/workspace/acts-v43-2-growth.png")

        # 5. Check missions.html journey schematic readability on phone
        page.goto(f"{base}/missions.html", wait_until="networkidle")
        page.wait_for_timeout(500)
        jm = page.evaluate("""() => {
            const fig = document.querySelector('#c13 .schematic, .mappair .schematic');
            const svg = fig ? fig.querySelector('svg') : null;
            const hint = fig ? fig.querySelector('.scroll-hint') : null;
            const sw = svg ? svg.getBoundingClientRect().width : 0;
            return {svgW: Math.round(sw), hintVisible: hint ? getComputedStyle(hint).display !== 'none' : false, overflowX: document.documentElement.scrollWidth > window.innerWidth + 1};
        }""")
        chk("journey_schematic_readable_phone", jm["svgW"] >= 580 and jm["hintVisible"] and not jm["overflowX"], json.dumps(jm, ensure_ascii=False))
        page.evaluate("document.querySelector('#c13 .mappair, .mappair').scrollIntoView({block:'start'}); window.scrollBy(0, -90);")
        page.wait_for_timeout(300)
        page.screenshot(path="/workspace/acts-v43-1-journey.png")

        # 6. Screenshot 5: Paul's missionary strategy flowchart on threads.html#t-strategy
        page.goto(f"{base}/threads.html#t-strategy", wait_until="networkidle")
        page.wait_for_timeout(500)
        page.evaluate("document.querySelector('#t-strategy ~ .v43fig').scrollIntoView({block:'center'});")
        page.wait_for_timeout(300)
        page.screenshot(path="/workspace/acts-v43-5-strategy.png")

        # 7. Verify all 17 memory maps fit one phone screen in default mode (height <= 844)
        mm_pages = ["index.html","bible.html","intro.html","history.html","culture.html","jerusalem.html","samaria.html","missions.html","rome.html","threads.html","doctrine.html","creeds.html","memory.html","sources.html"]
        mm_total, mm_fit = 0, 0
        for fn in mm_pages:
            page.goto(f"{base}/{fn}", wait_until="domcontentloaded")
            hs = page.evaluate("""() => [...document.querySelectorAll('.icmap')].map(el => Math.round(el.getBoundingClientRect().height))""")
            for h in hs:
                mm_total += 1
                if h <= 820: mm_fit += 1
        chk("memory_maps_one_screen", mm_total >= 17 and mm_fit == mm_total, f"{mm_fit}/{mm_total} fit <=820px on 390x844 phone")

        browser.close()
    srv.shutdown()
    print(f"\nSUMMARY: {len(results['checks']) - len(results['fails'])}/{len(results['checks'])} passed")
    if results["fails"]:
        print("FAILURES:", results["fails"])
        sys.exit(1)

if __name__ == "__main__":
    main()
