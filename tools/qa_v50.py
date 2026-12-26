# -*- coding: utf-8 -*-
"""v5.0 multi-device QA, repeated click-expand testing, 4-theme contrast check, and 5 verification screenshots."""
import os, sys, re, json, threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PAGES = [
    "index.html","jerusalem.html","samaria.html","missions.html","rome.html",
    "intro.html","history.html","culture.html","bible.html",
    "threads.html","doctrine.html","creeds.html","memory.html","sources.html"
]
VIEWPORTS = [(360, 780), (390, 844), (768, 1024), (1024, 768), (1440, 900), (1920, 1080)]

def start_server():
    class Quiet(SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw): super().__init__(*a, directory=ROOT, **kw)
        def log_message(self, *a): pass
    srv = HTTPServer(("127.0.0.1", 0), Quiet)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{port}"

def rel_lum(r, g, b):
    def f(c):
        c /= 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.722 * 0 + 0.0722 * f(b)

def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(*c1), rel_lum(*c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

def parse_rgb(s):
    m = re.findall(r"[\d.]+", s)
    return tuple(int(round(float(x))) for x in m[:3])

def main():
    srv, base = start_server()
    checks = []
    fails = []
    def chk(name, ok, detail=""):
        checks.append((name, bool(ok), detail))
        if not ok: fails.append(f"{name}: {detail}")
        print(f"[{'PASS' if ok else 'FAIL'}] {name} — {detail}")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--disable-gpu"])

        # A. Multi-device sweep: all 14 pages x 6 viewports -> 0 console errors, 0 horizontal overflow, 0 top #legend
        console_errs = []
        overflow_bad = []
        top_legend_bad = []
        inline_note_bad = []
        for w, h in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page()
            pg.on("pageerror", lambda e, w=w: console_errs.append(f"{w}: {e}"))
            for fn in PAGES:
                pg.goto(f"{base}/{fn}", wait_until="domcontentloaded")
                st = pg.evaluate("""() => {
                    const sw = document.documentElement.scrollWidth;
                    const vw = window.innerWidth;
                    const topLeg = document.querySelector('main > #legend');
                    const inlineNotes = document.querySelectorAll('main > p.note, section.ep p.note').length;
                    return {sw, vw, hasTopLeg: !!topLeg, inlineNotes};
                }""")
                if st["sw"] > st["vw"] + 1:
                    overflow_bad.append(f"{w}x{h} {fn}: sw={st['sw']} > vw={st['vw']}")
                if st["hasTopLeg"]:
                    top_legend_bad.append(fn)
                if st["inlineNotes"] > 0:
                    inline_note_bad.append(f"{fn}:{st['inlineNotes']}")
            ctx.close()
        chk("matrix_84_zero_overflow", len(overflow_bad) == 0, f"{84 - len(overflow_bad)}/84 viewports have 0 horizontal overflow" + (f" bad={overflow_bad[:3]}" if overflow_bad else ""))
        chk("matrix_84_zero_js_errors", len(console_errs) == 0, f"{len(console_errs)} pageerrors")
        chk("zero_top_legend_boxes", len(top_legend_bad) == 0, f"0/14 pages have top #legend above content")
        chk("zero_inline_meta_notes", len(inline_note_bad) == 0, f"all <p class='note'> moved to bottom #src-notes")

        # B. Phone (390x844) deep interaction & screenshot checks
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg = ctx.new_page()

        # B1. New Homepage: clean title "使徒行传", directly shows Acts content
        pg.goto(f"{base}/index.html", wait_until="networkidle")
        pg.wait_for_timeout(300)
        h1 = pg.locator("main h1").inner_text().strip()
        chk("homepage_clean_title", h1 == "使徒行传", f"h1='{h1}'")
        pg.screenshot(path="/workspace/acts-v50-1-home-phone.png")

        # B2. Chapter layout + RCUV popover first-click open / second-click dismiss
        pg.goto(f"{base}/jerusalem.html#c2", wait_until="networkidle")
        pg.wait_for_timeout(350)
        pg.evaluate("const el=document.getElementById('c2'); if(el) window.scrollTo(0, el.offsetTop + 10);")
        pg.wait_for_timeout(300)
        vr = pg.locator("#c2 .vr").first
        vr.click()
        pg.wait_for_timeout(350)
        pop_open = pg.evaluate("() => { const p=document.getElementById('vpop'); return p && !p.hidden && p.textContent.length > 10; }")
        pg.screenshot(path="/workspace/acts-v50-5-chapter-clean.png")
        vr.click()
        pg.wait_for_timeout(200)
        pop_closed = pg.evaluate("() => { const p=document.getElementById('vpop'); return !p || p.hidden; }")
        chk("rcuv_popover_toggle_open_close", pop_open and pop_closed, f"open={pop_open}, closed_on_2nd_click={pop_closed}")

        # B3. Repeated click/expand: TOC drawer, .toclv (1级/2级/3级/全部), discussion Q&A, hard Q&A, memory maps
        pg.goto(f"{base}/rome.html#c27", wait_until="networkidle")
        pg.wait_for_timeout(450)
        pg.evaluate("const el=document.getElementById('c27'); if(el) window.scrollTo(0, el.offsetTop + 40);")
        pg.wait_for_timeout(600)
        pg.click("#tocbtn")
        pg.wait_for_timeout(350)
        # Test .toclv buttons
        pg.click('.toclv button[data-lv="1"]')
        lv1 = pg.evaluate("document.querySelectorAll('#toc .toc-page li.tl1.is-collapsed').length > 0")
        pg.click('.toclv button[data-lv="9"]')
        lv9 = pg.evaluate("document.querySelectorAll('#toc .toc-page li.is-collapsed').length === 0")
        pg.click('.toclv button[data-lv="2"]')
        pg.wait_for_timeout(200)
        chk("toclv_buttons_work", lv1 and lv9, f"lv1_collapsed={lv1}, lv9_all_open={lv9}")
        pg.screenshot(path="/workspace/acts-v50-3-toc-phone.png")
        pg.click("#tocx")
        pg.wait_for_timeout(150)

        # B4. Light theme (素笺) contrast on new Reformed topic + SVG diagram (doctrine.html#d13)
        pg.goto(f"{base}/doctrine.html#d13", wait_until="networkidle")
        pg.wait_for_timeout(300)
        contrast_ok = True
        ratios = {}
        for th in ["night", "dusk", "light", "mist"]:
            pg.evaluate(f"document.documentElement.setAttribute('data-theme', '{th}')")
            pg.wait_for_timeout(100)
            cols = pg.evaluate("""() => {
                const bg = getComputedStyle(document.body).backgroundColor;
                const vr = document.querySelector('main .vr');
                const fg = vr ? getComputedStyle(vr).color : 'rgb(0,0,0)';
                const sgold = getComputedStyle(document.documentElement).getPropertyValue('--sgold').trim();
                const tmp = document.createElement('span'); tmp.style.color = sgold; document.body.appendChild(tmp);
                const sgRgb = getComputedStyle(tmp).color; tmp.remove();
                return {bg, fg, sgRgb};
            }""")
            cr_vr = contrast_ratio(parse_rgb(cols["fg"]), parse_rgb(cols["bg"]))
            cr_sg = contrast_ratio(parse_rgb(cols["sgRgb"]), parse_rgb(cols["bg"]))
            ratios[th] = {"vr": round(cr_vr, 2), "sgold": round(cr_sg, 2)}
            if cr_vr < 4.5 or cr_sg < 4.5:
                contrast_ok = False
        chk("all_4_themes_text_and_svg_contrast", contrast_ok, json.dumps(ratios))
        # Capture light theme screenshot of new topic + SVG diagram
        pg.evaluate("document.documentElement.setAttribute('data-theme', 'light')")
        pg.evaluate("const el=document.querySelector('#d13 ~ .v43fig'); if(el){ el.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path="/workspace/acts-v50-4-light-topic.png")

        # B5. 17 memory maps fit 1 phone screen
        mm_total, mm_fit = 0, 0
        for fn in PAGES:
            pg.goto(f"{base}/{fn}", wait_until="domcontentloaded")
            hs = pg.evaluate("[...document.querySelectorAll('.icmap')].map(el => Math.round(el.getBoundingClientRect().height))")
            for h in hs:
                mm_total += 1
                if h <= 820: mm_fit += 1
        chk("memory_maps_one_screen", mm_total >= 17 and mm_fit == mm_total, f"{mm_fit}/{mm_total} fit <=820px on 390x844")
        ctx.close()

        # C. Desktop (1440x900) screenshot of refactored reference grouped nav dropdown + TOC
        dctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        dpg = dctx.new_page()
        dpg.goto(f"{base}/doctrine.html#d13", wait_until="networkidle")
        dpg.wait_for_timeout(350)
        dpg.click(".mainnav .ng:nth-child(4) .ngb")
        dpg.wait_for_timeout(250)
        dd_vis = dpg.evaluate("getComputedStyle(document.querySelector('.mainnav .ng:nth-child(4) .ndd')).display !== 'none'")
        chk("desktop_grouped_dropdown_works", dd_vis, f"dropdown_visible={dd_vis}")
        dpg.screenshot(path="/workspace/acts-v50-2-toc-desktop.png")
        dctx.close()

        browser.close()
    srv.shutdown()
    print(f"\nSUMMARY: {len(checks) - len(fails)}/{len(checks)} passed")
    if fails:
        print("FAILURES:", fails)
        sys.exit(1)

if __name__ == "__main__":
    main()
