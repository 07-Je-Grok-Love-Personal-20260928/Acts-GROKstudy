# Playwright QA: overflow, clipping, header overlap, interactions, console errors
# widths: 390, 768, 1024, 1440, plus landscape phone 844x390
import asyncio, json, os, sys, subprocess, time, socket
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=os.path.join(ROOT,"docs"); OUT=os.path.join(ROOT,"build","qa"); os.makedirs(OUT,exist_ok=True)
PAGES=[f for f in sorted(os.listdir(D)) if f.endswith(".html")]
CHROME="/usr/bin/google-chrome"
JS=r"""()=>{const de=document.documentElement,vw=de.clientWidth,res={sw:de.scrollWidth,vw:vw,off:[],clip:[],hdr:[]};
const scrollers=n=>{for(let p=n.parentElement;p;p=p.parentElement){const s=getComputedStyle(p);if(/(auto|scroll|hidden)/.test(s.overflowX)&&p!==document.body&&p!==de)return true;if(p.id==='toc'||p.id==='navdrop'||p.classList.contains('lmap')||p.classList.contains('leaflet-container'))return true}return false};
document.querySelectorAll('main *').forEach(n=>{const r=n.getBoundingClientRect();if(!r.width||getComputedStyle(n).position==='fixed')return;
 if((r.right>vw+2||r.left<-2)&&!scrollers(n))res.off.push((n.className||n.tagName)+' '+Math.round(r.left)+'→'+Math.round(r.right));
 const s=getComputedStyle(n);if(['P','LI','TD','B','SPAN','A','H2','H3','H4','SMALL'].includes(n.tagName)&&s.overflowX==='visible'&&n.scrollWidth>n.clientWidth+3&&n.clientWidth>0&&s.display!=='inline'&&!scrollers(n))res.clip.push(n.tagName+'.'+n.className+':'+n.textContent.slice(0,20))});
const hs=[...document.querySelectorAll('.top > *')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.getBoundingClientRect());
for(let i=0;i<hs.length;i++)for(let j=i+1;j<hs.length;j++){const a=hs[i],b=hs[j];if(a.right>b.left+1&&b.right>a.left+1&&a.bottom>b.top&&b.bottom>a.top)res.hdr.push(i+'x'+j)}
res.off=res.off.slice(0,8);res.clip=res.clip.slice(0,8);return res}"""

async def safe_click(el, timeout=6000):
    try:
        await el.click(timeout=timeout)
        return True
    except Exception:
        try:
            await el.click(timeout=2000, force=True)
            return True
        except Exception:
            return False

async def interact(pg):
    # TOC open + expand/collapse levels + resize
    w=pg.viewport_size["width"]
    btn=await pg.query_selector("#tocbtn")
    if btn:
        if w<=1100:
            await safe_click(btn); await pg.wait_for_timeout(200)
        else:
            # ensure TOC visible
            off=await pg.evaluate("document.documentElement.classList.contains('toc-off')")
            if off: await safe_click(btn); await pg.wait_for_timeout(150)
        ex=await pg.query_selector("#toc-ex")
        if ex: await safe_click(ex); await pg.wait_for_timeout(80)
        # collapse then expand a level-1
        tw=await pg.query_selector(".toc-page .tl1 > .toc-row .tw")
        if tw:
            await safe_click(tw); await pg.wait_for_timeout(80)
            await safe_click(tw); await pg.wait_for_timeout(80)
        rz=await pg.query_selector("#tocresizer")
        if rz:
            box=await rz.bounding_box()
            if box:
                x,y=box["x"]+box["width"]/2, box["y"]+40
                await pg.mouse.move(x,y); await pg.mouse.down()
                await pg.mouse.move(x+180,y,steps=4); await pg.mouse.up()
                await pg.wait_for_timeout(80)
                await pg.mouse.move(x,y); await pg.mouse.down()
                await pg.mouse.move(x-260,y,steps=4); await pg.mouse.up()
                await pg.wait_for_timeout(80)
                await rz.dblclick(); await pg.wait_for_timeout(80)
        cl=await pg.query_selector("#toc-cl")
        if cl: await safe_click(cl); await pg.wait_for_timeout(60)
        if ex: await safe_click(ex); await pg.wait_for_timeout(60)
        if w<=1100:
            await safe_click(btn); await pg.wait_for_timeout(150)
    # expand hard questions / details
    for i,el in enumerate(await pg.query_selector_all("details.hardq, details.intro, details")):
        if i>8: break
        try:
            await el.evaluate("e=>{if(!e.open)e.open=true}")
        except Exception:
            pass
    # flip a card
    fl=await pg.query_selector(".flip")
    if fl:
        try: await safe_click(fl); await pg.wait_for_timeout(150)
        except Exception: pass
    # map source buttons (do not wait for tiles)
    btns=await pg.query_selector_all(".srcs button")
    for b in btns[:3]:
        try:
            await safe_click(b); await pg.wait_for_timeout(120)
        except Exception:
            pass
    # SVG layer toggles if present
    lbs=await pg.query_selector_all(".maptools .lb[data-l]")
    for b in lbs[:2]:
        try: await b.click(); await pg.wait_for_timeout(80)
        except Exception: pass
    # animation play / scrub
    vr=await pg.query_selector("main .vr[data-r], #legend + * .vr[data-r], main .vr")
    if vr:
        try:
            await safe_click(vr); await pg.wait_for_timeout(200)
            # dismiss
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(80)
        except Exception:
            pass
    pl=await pg.query_selector(".anim-play")
    if pl:
        try:
            await safe_click(pl); await pg.wait_for_timeout(120)
            scr=await pg.query_selector(".anim-scrub")
            if scr:
                await scr.evaluate("e=>{e.value=60;e.dispatchEvent(new Event('input'));e.dispatchEvent(new Event('change'))}")
                await pg.wait_for_timeout(80)
            await safe_click(pl); await pg.wait_for_timeout(80)
        except Exception:
            pass
        await pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")

    # v4.2 icon memory maps: switch 5 modes, recall, measure default-mode phone fit
    try:
        maps=await pg.query_selector_all("main .icmap")
        minfo=[]
        for box in maps:
            tabs=await box.query_selector_all(":scope > .mmap-tabs .mmap-tab")
            for tb in tabs:
                await safe_click(tb); await pg.wait_for_timeout(30)
            if tabs:
                await safe_click(tabs[0]); await pg.wait_for_timeout(30)
            quiz=await box.query_selector(":scope > .mmap-h .mmap-quiz")
            if quiz:
                await safe_click(quiz); await pg.wait_for_timeout(30)
                await safe_click(quiz)
            y=await box.evaluate("""el=>{
              const top=document.querySelector('.top');
              const bar=document.querySelector('.tocbar');
              const bh=(bar&&getComputedStyle(bar).display!=='none')?bar.getBoundingClientRect().height:0;
              const hh=(top?top.getBoundingClientRect().height:58)+bh;
              return el.getBoundingClientRect().top+window.scrollY-hh-4;
            }""")
            await pg.evaluate("(y)=>window.scrollTo(0,Math.max(0,y))", y)
            await pg.wait_for_timeout(40)
            info=await box.evaluate("""el=>{
              const top=document.querySelector('.top');
              const bar=document.querySelector('.tocbar');
              const bh=(bar&&getComputedStyle(bar).display!=='none')?bar.getBoundingClientRect().height:0;
              const hh=(top?top.getBoundingClientRect().height:58)+bh;
              const pane=el.querySelector('.mmap-pane:not([hidden])')||el;
              const r=pane.getBoundingClientRect();
              const tr=el.getBoundingClientRect();
              const used=r.bottom-Math.min(tr.top, hh?hh:tr.top);
              const start=Math.max(tr.top, 0);
              const used2=r.bottom-start;
              const sm=[...el.querySelectorAll('.mmap-pane:not([hidden]) .icm-t small')];
              const trunc=sm.filter(s=>s.scrollWidth>s.clientWidth+2 && getComputedStyle(s).textOverflow==='ellipsis').map(s=>s.textContent).slice(0,4);
              const tabs=el.querySelectorAll('.mmap-tab').length;
              const vw=document.documentElement.clientWidth;
              return {id:el.id,tabs,h:Math.round(used2),vh:window.innerHeight,hh:Math.round(hh),
                      onescreen: r.bottom<=window.innerHeight+1, trunc,
                      overflow:r.right>vw+2||tr.left<-2, ntiles:sm.length};
            }""")
            minfo.append(info)
        await pg.evaluate("(x)=>{window.__v42=x}", minfo)
    except Exception as e:
        await pg.evaluate("(s)=>{window.__v42={err:s}}", str(e)[:200])

    # v4.1: theme contrast + overflow; TOC focus; dock
    try:
        await pg.evaluate("""() => {
          const html=document.documentElement;
          const launch=document.getElementById('launchbtn');
          const dock=document.getElementById('dock');
          if(launch&&dock){ launch.setAttribute('aria-expanded','true'); dock.hidden=false; }
        }""")
        themes=['night','dusk','light','mist']
        contrast_issues=[]
        for name in themes:
            await pg.evaluate("""(name) => { document.documentElement.dataset.theme=name; }""", name)
            await pg.wait_for_timeout(60)
            info=await pg.evaluate("""(name) => {
              const cs=getComputedStyle(document.documentElement);
              const bg=cs.getPropertyValue('--bg').trim()||getComputedStyle(document.body).backgroundColor;
              const fg=cs.getPropertyValue('--fg').trim()||getComputedStyle(document.body).color;
              function lum(c){
                c=c.trim();
                let r,g,b;
                if(c[0]==='#'){
                  const h=c.slice(1);
                  const n=h.length===3?[h[0]+h[0],h[1]+h[1],h[2]+h[2]]:[h.slice(0,2),h.slice(2,4),h.slice(4,6)];
                  [r,g,b]=n.map(x=>parseInt(x,16)/255);
                } else {
                  const m=c.match(/([0-9]+).*?([0-9]+).*?([0-9]+)/); if(!m) return 1;
                  [r,g,b]=[m[1],m[2],m[3]].map(x=>+x/255);
                }
                const k=x=>x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4);
                return 0.2126*k(r)+0.7152*k(g)+0.0722*k(b);
              }
              const ratio=(Math.max(lum(fg),lum(bg))+0.05)/(Math.min(lum(fg),lum(bg))+0.05);
              const de=document.documentElement, vw=de.clientWidth;
              return {name, ratio:+ratio.toFixed(2), sw:de.scrollWidth, vw, bg, fg};
            }""", name)
            if info['ratio']<4.2:
                contrast_issues.append(name+':'+str(info['ratio']))
            if info['sw']>info['vw']+2:
                contrast_issues.append(name+'-overflow')
        await pg.evaluate("""() => {
          const launch=document.getElementById('launchbtn');
          const dock=document.getElementById('dock');
          if(launch&&dock){ launch.setAttribute('aria-expanded','false'); dock.hidden=true; }
          document.documentElement.dataset.theme=localStorage.getItem('acts-theme')||'night';
        }""")
        # TOC: pick a mid-page L1, click, expect toc-focus and others toc-dim
        tocstat=await pg.evaluate("""() => {
          const a=document.querySelector('.toc-page > .tl1:nth-child(2) a.t1') || document.querySelector('.toc-page > .tl1 a.t1');
          if(a){ a.click(); }
          const f=document.querySelectorAll('.toc-page > .tl1.toc-focus').length;
          const d=document.querySelectorAll('.toc-page > .tl1.toc-dim').length;
          const all=document.querySelectorAll('.toc-page > .tl1').length;
          const el=document.querySelector('.toc-page > .tl1.toc-focus');
          const ordered=el?getComputedStyle(el).order:'';
          return {f,d,all,ordered,ok: (all<=1) || (f===1 && d===all-1)};
        }""")
        # stash on page for main() to read
        await pg.evaluate("""(x) => { window.__v41 = x; }""", {'contrast':contrast_issues, 'toc':tocstat})
    except Exception as e:
        await pg.evaluate("""(s) => { window.__v41 = {err:s}; }""", str(e)[:200])

    await pg.wait_for_timeout(200)

async def main():
    so=socket.socket(); so.bind(("127.0.0.1",0)); PORT=so.getsockname()[1]; so.close()
    srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--bind","127.0.0.1","-d",D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(0.6)
    rep={}; bad=0
    views=[(390,844,"phone"),(844,390,"phone-land"),(768,1024,"tablet"),(1024,768,"tablet-land"),(1440,900,"desktop"),(1920,1080,"wide")]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox","--disable-gpu"])
        for w,h,tag in views:
            ctx=await b.new_context(viewport={"width":w,"height":h},device_scale_factor=1)
            pg=await ctx.new_page(); errs=[]
            pg.on("pageerror",lambda e:errs.append(str(e)))
            for f in PAGES:
                errs.clear()
                await pg.goto(f"http://127.0.0.1:{PORT}/{f}",wait_until="load",timeout=30000)
                await pg.wait_for_timeout(180)
                title=await pg.title()
                assert "使徒行传" in title, (f,title)
                await interact(pg)
                r=await pg.evaluate(JS); r["errs"]=errs[:]; r["title"]=title; r["view"]=tag
                v41=await pg.evaluate("window.__v41||{}")
                v42=await pg.evaluate("window.__v42||{}")
                r["v41"]=v41; r["v42"]=v42
                v41bad=bool(v41.get("contrast") or v41.get("err") or (v41.get("toc") and not v41["toc"].get("ok") and v41["toc"].get("all",0)>1))
                v42bad=False
                if isinstance(v42, dict) and v42.get("err"):
                    v42bad=True
                elif isinstance(v42, list):
                    if not v42:
                        v42bad=True
                    elif tag=="phone":
                        v42bad=any((m.get("tabs")!=5) or m.get("trunc") or m.get("overflow") or (not m.get("onescreen")) for m in v42)
                    else:
                        v42bad=any((m.get("tabs")!=5) or m.get("trunc") or m.get("overflow") for m in v42)
                ok = r["sw"]<=r["vw"]+2 and not r["off"] and not r["clip"] and not r["hdr"] and not r["errs"] and not v41bad and not v42bad
                bad += (not ok); rep[f"{w}x{h}/{f}"]=r
                print(("OK " if ok else "BAD"),f"{w}x{h}",f,"sw",r["sw"],"vw",r["vw"],r["off"][:3],r["clip"][:3],r["hdr"],r["errs"][:2])
                if tag in ("phone","desktop") or not ok:
                    await pg.screenshot(path=os.path.join(OUT,f"{tag}-{w}-{f[:-5]}.png"),full_page=False)
            await ctx.close()
        await b.close()
    srv.terminate(); json.dump(rep,open(os.path.join(OUT,"qa.json"),"w"),ensure_ascii=False,indent=1); print("BAD PAGES",bad)
asyncio.run(main())
