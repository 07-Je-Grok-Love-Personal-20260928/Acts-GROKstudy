# -*- coding: utf-8 -*-
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from common import page, QUOTES, VER, DATE, md
from acts_a import CH_A; from acts_b import CH_B; from acts_c import CH_C; from acts_d import CH_D
from chap import chapter, mindtree, gtable
import geo, p_whole, p_intro, p_hist, p_doc, p_creed, p_mem, p_misc, p_cult, p_threads, maps_ui, enrich, vref, rcuv, re as _re, html as _H
from mmap_ui import mmap_chapters, mmap_journeys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(D, "assets", "geo"), exist_ok=True)
geo.base_svg(os.path.join(D, "assets", "geo", "med.svg"))
CH = CH_A + CH_B + CH_C + CH_D
enrich.apply(CH)
assert [c["no"] for c in CH] == list(range(1, 29))
nmaps=maps_ui.dump_js(os.path.join(D, "assets", "maps-data.js"), CH); print("maps", nmaps)
def _audit_unparsed(fn, html, bag):
    s=html.find("<main"); e=html.rfind("</main>")
    if s<0: return
    body=html[s:e]
    body=_re.sub(r'<svg[\s\S]*?</svg>',' ',body)
    body=_re.sub(r'<script[\s\S]*?</script>',' ',body)
    body=_re.sub(r'<span class="vr"[\s\S]*?</span>',' ',body)
    body=_re.sub(r'<[^>]+>',' ',body)
    body=_H.unescape(body)
    rx=_re.compile(r'(?<![\u4e00-\u9fff])(徒|罗|林前|林后|加|弗|腓|西|帖前|帖后|提前|提后|多|门|来|雅|彼前|彼后|约壹|约贰|约叁|犹|启|太|可|路|约|创|出|利|民|申|书|士|得|撒上|撒下|王上|王下|代上|代下|拉|尼|斯|伯|诗|箴|传|歌|赛|耶|哀|结|但|何|珥|摩|俄|拿|弥|鸿|哈|番|该|亚|玛)\s*\d+\s*[:：章]\s*\d+')
    for m in rx.finditer(body):
        ctx=_re.sub(r'\s+',' ',body[max(0,m.start()-18):m.end()+18])
        bag.append((fn, m.group(0).strip(), ctx))

def W(fn, html):
    n0=vref.STATS["refs"]
    html=vref.wrap(html)
    vref.STATS["pages"][fn]=vref.STATS["refs"]-n0
    _audit_unparsed(fn, html, UNPARSED)
    open(os.path.join(D, fn), "w", encoding="utf-8").write(html); print("wrote", fn, len(html)//1024, "KB")

UNPARSED=[]
def grp(fn, title, sub, chs, intro):
    mid = fn.replace(".html", "")
    body = f'<h2 id="ov">🗂️ 本段总览</h2><div class="card glass"><p>{md(intro)}</p></div>' + mmap_chapters(chs, mid=mid, title=f"图标记忆地图 · {title}") + (mmap_journeys() if mid == "missions" else "") + mindtree(title, chs) + gtable(chs) + "".join(chapter(c) for c in chs)
    W(fn, page(fn, title, sub, body, maps=True))
W("index.html", page("index.html", "使徒行传深读", "教会历史的第一章 · 28 章逐章 · 整本圣经与圣约 · 时间故事地图 · 欧陆改革宗 · 三项联合信条与三大信经逐字对照", p_misc.index(CH), "home"))
W("bible.html", page("bible.html", "整本圣经与圣约", "先看全景：使徒行传在创造—堕落—救赎—成全的救赎历史与恩典之约中的位置", p_whole.build()))
W("intro.html", page("intro.html", "导论 · 结构", "作者、读者、年代、写作目的；1:8 大纲；六个进展报告；讲道一览；路加福音与彼得/保罗平行", p_intro.build()))
W("history.html", page("history.html", "时间 · 故事 · 地图", "主后 30–70 年：时间线、16 个场景、示意图＋多源实景地图、文化区域、罗马官员与真实世界", p_hist.build(), maps=True))
W("culture.html", page("culture.html", "地理 · 历史 · 文化", "罗马行省、道路与海路、城市考古札记、犹太离散、希腊罗马宗教：每幅图都有离线示意图与可切换的多源实景地图", p_cult.build(), maps=True))
grp("jerusalem.html", "耶路撒冷 · 1–7 章", "升天 · 五旬节 · 使徒教训 · 逼迫 · 司提反殉道", CH[0:7],
    "主后约 30–34 年。圣灵降临，教会在耶路撒冷诞生，**使徒的教训、交接、擘饼、祈祷**成为教会的生命。逼迫从外面来（公会），罪从里面来（亚拿尼亚），纷争在中间（寡妇被忽略）——道却一直兴旺（{{徒6:7}}）。以司提反殉道作结。")
grp("samaria.html", "犹太 · 撒马利亚 · 8–12 章", "腓利 · 扫罗归信 · 彼得与哥尼流 · 安提阿 · 希律之死", CH[7:12],
    "主后约 34–44 年。逼迫使门徒分散，福音**跨越种族与宗教的边界**：撒马利亚人、埃提阿伯太监、外邦人哥尼流、安提阿的希腊人。最大的逼迫者扫罗成为外邦人的使徒。以暴君希律之死与“神的道日见兴旺”（{{徒12:24}}）作结。")
grp("missions.html", "宣教旅行 · 13–19 章", "安提阿差派 · 第一、二、三次宣教旅行 · 耶路撒冷会议 · 以弗所", CH[12:19],
    "主后约 46–57 年。安提阿教会按圣灵的吩咐差派巴拿巴与保罗；福音进入小亚细亚、欧洲与亚细亚省。耶路撒冷会议确认**因恩典得救，不必受割礼**。以“主的道大大兴旺，而且得胜”（{{徒19:20}}）作结。")
grp("rome.html", "往罗马 · 20–28 章", "米利都告别 · 耶路撒冷被捕 · 五次辩护 · 船难 · 罗马", CH[19:28],
    "主后约 57–62 年。保罗像他的主一样定意上耶路撒冷，被捕、受审、上诉凯撒，经船难到罗马。罗马官员一再宣告他无罪；主的应许“也必怎样在罗马为我作见证”（{{徒23:11}}）一一成就。全书以“放胆传讲神国的道……并没有人禁止”（{{徒28:31}}）开放作结。")
W("threads.html", page("threads.html", "主线 · 专题", "二十八章一句话核心、圣灵轨迹、教会职分、祷告、受苦、信条索引、人物速写、文学模式、行传到书信", p_threads.build(CH), maps=True))
W("doctrine.html", page("doctrine.html", "改革宗专题", "十二个主题：从使徒行传经文到三项联合信条（CCI 逐字）与威斯敏斯特标准", p_doc.build()))
W("creeds.html", page("creeds.html", "三大普世信经", "使徒信经 · 尼西亚信经 · 亚他那修信经：干净背诵版（可朗读）、深度对比、为何有三份；三项联合信条比较", p_creed.build()))
W("memory.html", page("memory.html", "记忆 · 自测", "口诀、数字、钥字、记忆卡、钥节填空、小考、记忆宫殿与 28 天计划", p_mem.build(CH)))
json.dump([[k, str(a), b] for k, a, b in QUOTES], open(os.path.join(ROOT, "build", "quotes.json"), "w"), ensure_ascii=False, indent=0)
stats_f = os.path.join(ROOT, "build", "verify_stats.json")
stats = json.load(open(stats_f)) if os.path.exists(stats_f) else [["状态", "尚未运行 verify.py"]]
W("sources.html", page("sources.html", "来源 · 校验", "引用来源、逐字校验结果、局限说明与版本记录", p_misc.sources(stats)))
open(os.path.join(D, ".nojekyll"), "w").write("")
VST = rcuv.build_json(D, os.path.join(ROOT, "build", "data", "vstats.json"))
audit={"refs":vref.STATS["refs"],"pages":vref.STATS["pages"],"unique":len(vref.REFS),"unparsed":[{"page":a,"hit":b,"ctx":c} for a,b,c in UNPARSED],"rcuv":VST}
json.dump(audit, open(os.path.join(ROOT,"build","data","refaudit.json"),"w"), ensure_ascii=False, indent=2)
print("quotes:", len(QUOTES))
print("verse refs:", vref.STATS["refs"], "unique", len(vref.REFS), "unparsed", len(UNPARSED))

