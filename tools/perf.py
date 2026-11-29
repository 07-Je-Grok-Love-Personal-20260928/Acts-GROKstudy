#!/usr/bin/env python3
"""Scroll perf vs v3.1: 48px/frame, cap 3.5s, jank >24ms, dsf=1."""
import json, time, subprocess, socket, os, sys
from playwright.sync_api import sync_playwright

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=os.path.join(ROOT,'docs')
OUT=os.path.join(ROOT,'build','perf_v4.json')
PAGES=['index.html','history.html','rome.html']
CHROME='/usr/bin/google-chrome'

SCROLL_JS='''async () => {
  const cap=3500, step=48, jankMs=24;
  const start=performance.now();
  let frames=0, last=start, jank=0, maxGap=0;
  let longs=[];
  try{
    const po=new PerformanceObserver((list)=>{for(const e of list.getEntries())longs.push(e.duration)});
    po.observe({type:'longtask',buffered:true});
  }catch(e){}
  window.scrollTo(0,0);
  await new Promise(res=>{
    function tick(t){
      frames++;
      const gap=t-last; last=t;
      if(gap>jankMs) jank++;
      if(gap>maxGap) maxGap=gap;
      const y=document.documentElement.scrollTop||document.body.scrollTop||0;
      const max=Math.max(0, document.documentElement.scrollHeight - innerHeight);
      if((t-start)<cap && y<max-1){ window.scrollBy(0, step); requestAnimationFrame(tick); }
      else res();
    }
    requestAnimationFrame(tick);
  });
  const el=performance.now()-start;
  const lt=longs.concat((performance.getEntriesByType&&performance.getEntriesByType('longtask')||[]).map(e=>e.duration));
  const longMs=lt.reduce((s,d)=>s+d,0);
  return {fps:+(frames*1000/el).toFixed(1), jank, max:+maxGap.toFixed(1), frames, ms:+el.toFixed(1),
          longTasks:lt.length, longMs:+longMs.toFixed(1), scrollH:document.documentElement.scrollHeight};
}'''

so=socket.socket(); so.bind(('127.0.0.1',0)); PORT=so.getsockname()[1]; so.close()
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--bind','127.0.0.1','-d',D],
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(0.4)
out={}
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=CHROME, args=['--headless=new','--no-sandbox','--disable-dev-shm-usage'])
        for scen,w,h,rate in [
            ('desk-1x',1440,900,1),
            ('desk-4x',1440,900,4),
            ('phone-1x',390,844,1),
            ('phone-4x',390,844,4),
        ]:
            out[scen]={}
            for path in PAGES:
                ctx=browser.new_context(viewport={'width':w,'height':h}, device_scale_factor=1)
                page=ctx.new_page()
                if rate>1:
                    cdp=ctx.new_cdp_session(page)
                    cdp.send('Emulation.setCPUThrottlingRate', {'rate':rate})
                page.goto(f'http://127.0.0.1:{PORT}/{path}', wait_until='domcontentloaded', timeout=90000)
                page.wait_for_timeout(400)
                rec=page.evaluate(SCROLL_JS)
                out[scen][path]=rec
                print(scen, path, rec)
                ctx.close()
        browser.close()
finally:
    srv.terminate()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT,'w'), indent=2)
print('wrote', OUT)
