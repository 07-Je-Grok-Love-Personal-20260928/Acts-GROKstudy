# -*- coding: utf-8 -*-
import json, re, html as H
from rcuv import verses
import vref
CCI = "/workspace/cci"
VER = "v5.0.0"; DATE = "2026-12-26"; ASSET_V = "20261226a"
def strip(t): return re.sub(r'\^\d+', '', t)
_c = json.load(open(f"{CCI}/creeds.json")); _h = json.load(open(f"{CCI}/heidelberg.json"))
_b = json.load(open(f"{CCI}/belgic.json")); _d = json.load(open(f"{CCI}/dort.json"))
HCQ = {q['q']: dict(q, ld=l['number'], url=l.get('url', _h['url'])) for l in _h['lordsdays'] for q in l['questions']}
BCA = {a['number']: a for a in _b['articles']}
DH = {1: _d['heads'][0], 2: _d['heads'][1], 3: _d['heads'][2], 4: _d['heads'][2], 5: _d['heads'][3]}
DLAB = {1: "第一项教义", 2: "第二项教义", 3: "第三、四项教义", 4: "第三、四项教义", 5: "第五项教义"}
CREEDS = _c
QUOTES = []   # (source_key, text) for verification
def bc_body(n): return strip(BCA[n]['text']).split('\n\n- ')[0].strip()
def dort_art(h, n):
    for a in DH[h]['articles']:
        if a['number'] == n: return a
    raise KeyError((h, n))
def dort_body(h, n): return strip(dort_art(h, n)['text']).split('\n\n- ')[0].strip()
def esc(s): return H.escape(s, quote=True)

def vr_span(ref):
    """Turn a compact ref (徒2:38) into a clickable RCUV popover span."""
    w = vref.wrap_text(str(ref).strip(), None)
    return w if 'data-r=' in w else f'<span class="vs0">{esc(ref)}</span>'


def cq(item, compact=False):
    """返回逐字引文块（来自 ccifellowship.org）。item: ('hc',n[,excerpt]) / ('bc',n[,excerpt]) / ('dort',head,n[,excerpt])"""
    kind = item[0]
    if kind == 'hc':
        n = item[1]; q = HCQ[n]; full = strip(q['answer']); qq = strip(q['question'])
        ex = item[2] if len(item) > 2 else None
        label = f"海德堡要理问答 第{n}问（主日{q['ld']}）"; url = q['url']
        body = ex or full
        if ex: assert ex in full, ("HC", n, ex)
        QUOTES.append(('hc', n, body)); QUOTES.append(('hcq', n, qq))
        inner = f'<p class="q">{esc(qq)}</p><p class="a">{esc(body)}</p>'
        cls = "hc"
    elif kind == 'bc':
        n = item[1]; a = BCA[n]; full = bc_body(n); ex = item[2] if len(item) > 2 else None
        if ex: assert ex in full, ("BC", n, ex)
        body = ex or full; label = f"比利时信条 {a['title']}"; url = a['url']
        QUOTES.append(('bc', n, body)); inner = "".join(f'<p>{esc(p)}</p>' for p in body.split('\n\n') if p.strip()); cls = "bc"
    else:
        h, n = item[1], item[2]; a = dort_art(h, n); full = dort_body(h, n); ex = item[3] if len(item) > 3 else None
        if ex: assert ex in full, ("DORT", h, n, ex)
        body = ex or full; label = f"多特信经 {DLAB[h]} {a['title']}"; url = a['url']
        QUOTES.append(('dort', (h, n), body)); inner = "".join(f'<p>{esc(p)}</p>' for p in body.split('\n\n') if p.strip()); cls = "dt"
    part = "（节录）" if len(item) > (3 if kind == 'dort' else 2) else ""
    return (f'<blockquote class="cci {cls}" data-cci="{kind}"><div class="cci-h"><span class="tag">{"📘" if cls=="hc" else "📗" if cls=="bc" else "📕"} {esc(label)}{part}</span>'
            f'<a href="{url}" target="_blank" rel="noopener">CCI 原文 ↗</a></div>{inner}</blockquote>')

VCACHE = {}
def vtext(ref):
    if ref in VCACHE: return VCACHE[ref]
    t = None
    m = re.match(r'^(\D+?)(\d+):(\d+)(?:-(\d+))?$', ref)
    if m:
        try: t = verses(ref)
        except Exception as e: print("VERSE FAIL", ref, e); t = None
    VCACHE[ref] = t; return t

def md(s):
    s = esc(s).replace("&quot;", "\"")
    def vref(m):
        r = H.unescape(m.group(1)); t = vtext(r)
        return vr_span(r)
    s = re.sub(r'\{\{(.+?)\}\}', vref, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b class="key">\1</b>', s)
    s = re.sub(r'!!(.+?)!!', r'<span class="hard">\1</span>', s)
    s = re.sub(r'==(.+?)==', r'<span class="cov">\1</span>', s)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span class="term">\1</span>', s)
    s = re.sub(r'__(.+?)__', r'<mark class="hl">\1</mark>', s)
    s = re.sub(r'~~(.+?)~~', r'<span class="mk-w">\1</span>', s)
    s = re.sub(r'\+\+(.+?)\+\+', r'<span class="mk-d">\1</span>', s)
    return s


def md_rich(s):
    """Like md(), but keep literal HTML (trusted generator content such as speech grids)."""
    def vref(m):
        r = m.group(1); t = vtext(r)
        return vr_span(r)
    s = re.sub(r'\{\{(.+?)\}\}', vref, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b class="key">\1</b>', s)
    s = re.sub(r'!!(.+?)!!', r'<span class="hard">\1</span>', s)
    s = re.sub(r'==(.+?)==', r'<span class="cov">\1</span>', s)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span class="term">\1</span>', s)
    s = re.sub(r'__(.+?)__', r'<mark class="hl">\1</mark>', s)
    s = re.sub(r'~~(.+?)~~', r'<span class="mk-w">\1</span>', s)
    s = re.sub(r'\+\+(.+?)\+\+', r'<span class="mk-d">\1</span>', s)
    return s

def verse_card(ref, cls=""):
    t = vtext(ref); assert t, ref
    return f'<figure class="kv {cls}"><blockquote>{esc(t)}</blockquote><figcaption>— {vr_span(ref)}（和合本修订版）</figcaption></figure>'

def callout(kind, title, body, hid=None):
    icon={"key":"⭐","hard":"⚠️","doc":"📖","app":"🌱","mem":"🧠"}[kind]
    label={"key":"重点","hard":"难点","doc":"教义","app":"应用","mem":"记忆钩"}[kind]
    ida=f' id="{esc(hid)}"' if hid else ""
    return f'<aside class="co co-{kind}"><h4{ida}>{icon} {label} · {esc(title)}</h4><div>{md(body)}</div></aside>'

NAV = [
    ("index.html", "🔥", "使徒行传"),
    ("jerusalem.html", "🔥", "耶路撒冷 1–7"),
    ("samaria.html", "🌊", "犹太·撒马利亚 8–12"),
    ("missions.html", "⛵", "宣教旅行 13–19"),
    ("rome.html", "⛓️", "往罗马 20–28"),
    ("intro.html", "🧭", "导论与结构"),
    ("history.html", "🗺️", "时间与地图"),
    ("culture.html", "🏺", "地理与文化"),
    ("bible.html", "📖", "圣经与圣约"),
    ("threads.html", "🧵", "主线与宣教策略"),
    ("doctrine.html", "🌷", "改革宗专题"),
    ("creeds.html", "✝️", "三大信经"),
    ("memory.html", "🧠", "记忆与自测"),
    ("sources.html", "🧭", "导航说明与来源"),
]

NAV_SUB = {
    "index.html": "28章全览 · 1:8同心圆 · 四段脉络",
    "jerusalem.html": "1–7章 · 五旬节 · 教会诞生",
    "samaria.html": "8–12章 · 扫罗归信 · 哥尼流",
    "missions.html": "13–19章 · 三次旅程 · 耶城会议",
    "rome.html": "20–28章 · 五次辩护 · 船难与罗马",
    "intro.html": "作者年代 · 讲道对比 · 文本鉴別",
    "history.html": "大事年表 · 进展报告 · 双轨时间轴",
    "culture.html": "罗马行省 · 大道海路 · 城市与宗教",
    "bible.html": "救赎历史 · 恩典之约 · 八个视角",
    "threads.html": "圣灵轨迹 · 职分 · 保罗宣教策略",
    "doctrine.html": "15大专题 · 灵恩辨析 · 政教关系",
    "creeds.html": "使徒 · 尼西亚 · 亚他那修信经",
    "memory.html": "口诀 · 记忆卡 · 填空 · 自测",
    "sources.html": "学习路线 · 标记图例 · 校验与版本",
}

SITE_GROUPS = [
    ("①", "🔥", "使徒行传", ["index.html"]),
    ("②", "📖", "逐章深读", ["jerusalem.html", "samaria.html", "missions.html", "rome.html"]),
    ("③", "🗺️", "导论·历史", ["intro.html", "history.html", "culture.html", "bible.html"]),
    ("④", "🌷", "专题·信经", ["threads.html", "doctrine.html", "creeds.html"]),
    ("⑤", "🧠", "记忆·说明", ["memory.html", "sources.html"]),
]
SITE = [(g, hs) for _, _, g, hs in SITE_GROUPS]
NAV_D = {h:(ic,t) for h,ic,t in NAV}
_CN = "零一二三四五六七八九"
def cn_num(n):
    if n<=0: return str(n)
    if n<10: return _CN[n]
    if n==10: return "十"
    if n<20: return "十"+_CN[n-10]
    if n<100:
        return _CN[n//10]+"十"+(_CN[n%10] if n%10 else "")
    return str(n)

def _htext(t, attrs):
    m=re.search(r'\bdata-toc="([^"]+)"', attrs or "")
    if m: return H.unescape(m.group(1))
    t=re.sub(r'<small[^>]*>.*?</small>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>','',t)
    t=H.unescape(re.sub(r'\s+',' ',t).strip())
    t=re.sub(r'^[一二三四五六七八九十百]+、\s*','',t)
    return t

def _toc_items(body):
    raw=re.findall(r'<h([2-4])([^>]*)>(.*?)</h\1>', body, re.S)
    items=[]
    for lv,attrs,t in raw:
        mid=re.search(r'\bid="([^"]+)"', attrs or "")
        if not mid: continue
        items.append((int(lv), mid.group(1), _htext(t, attrs)))
    while items and items[0][0]>2:
        items.pop(0)
    return items

def toc_icon(label):
    import re as _re
    m=_re.match(r'^(\s*)([\U0001F300-\U0001FAFF\u2600-\u27BF\u2300-\u23FF][\uFE0F\u200D\U0001F300-\U0001FAFF]*)', label or "")
    if m: return m.group(2)
    keys=(('时间','⏱️'),('故事','📖'),('地图','🗺️'),('地理','🧭'),('文化','🏺'),('圣灵','🕊️'),('祷告','🙏'),('逼迫','⛓️'),
          ('职分','👔'),('人物','👤'),('信条','📜'),('圣约','🤝'),('文学','✍️'),('书信','✉️'),('核心','💎'),('讲章','🎤'),
          ('信经','✝️'),('记忆','🧠'),('来源','🔖'),('导论','🧭'),('圣经','📖'),('历史','🏛️'),('罗马','🏛️'),('耶路撒冷','🔥'),
          ('撒马','🌊'),('宣教','⛵'),('旅行','⛵'),('会议','⚖️'),('船难','🌊'),('道路','🛤️'),('城市','🏙️'),('七教会','🕯️'),
          ('版本','🗂️'),('校验','✅'),('说明','📌'),('应用','🌱'),('教义','📘'),('重点','⭐'),('难点','⚠️'),('总览','🗂️'),
          ('结构','🧩'),('目的','🎯'),('大纲','📋'),('进展','📈'),('平行','🪞'),('图像','🖼️'),('专线','📍'))
    for k,ic in keys:
        if k in (label or ""): return ic
    return '▸'

def _plain_lab(label):
    import re as _re
    return _re.sub(r'^[\s\U0001F300-\U0001FAFF\u2600-\u27BF\u2300-\u23FF\uFE0F\u200D]+','', label or "").strip() or label

def _li(level, hid, label, kids_html, num=None):
    has=bool(kids_html)
    tw=(f'<button type="button" class="tw" aria-expanded="true" aria-label="折叠「{esc(label)}」" data-for="{esc(hid)}"></button>'
        if has else '<span class="tw tw-sp" aria-hidden="true"></span>')
    badge=f'<span class="tn">{esc(num)}</span>' if num else ""
    ic=f'<span class="tic" aria-hidden="true">{toc_icon(label)}</span>'
    lab=_plain_lab(label)
    a=f'<a href="#{esc(hid)}" class="t{level}">{ic}{badge}{esc(lab)}</a>'
    inner=f'<div class="toc-row">{tw}{a}</div>'
    if has:
        return f'<li class="tl{level}" data-id="{esc(hid)}">{inner}<ol class="toc-kids">{kids_html}</ol></li>'
    return f'<li class="tl{level} leaf" data-id="{esc(hid)}">{inner}</li>'

def toc_from(body):
    items=_toc_items(body)
    # nest: list of (lv,id,label,children)
    root=[]; stack=[]
    for lv,hid,lab in items:
        node={"lv":lv,"id":hid,"lab":lab,"ch":[]}
        while stack and stack[-1]["lv"]>=lv:
            stack.pop()
        if not stack:
            root.append(node)
        else:
            stack[-1]["ch"].append(node)
        stack.append(node)
    def render(nodes, level, prefix=None):
        out=[]
        for i,n in enumerate(nodes,1):
            if level==1:
                num=cn_num(i)+"、"
            elif level==2:
                num=f"{i}."
            else:
                num=f"({i})"
            kids=render(n["ch"], level+1) if n["ch"] else ""
            out.append(_li(level, n["id"], n["lab"], kids, num))
        return "".join(out)
    page_ol=render(root,1) or '<li class="leaf"><div class="toc-row"><span class="tw tw-sp"></span><a href="#main">本页</a></div></li>'
    return page_ol

def site_toc(fn):
    out=['<ol class="toc-l toc-site">']
    for i,(gn,gic,g,hs) in enumerate(SITE_GROUPS,1):
        kids=""
        cur=any(h==fn for h in hs)
        for j,h in enumerate(hs,1):
            ic,t=NAV_D[h]
            on=' class="on"' if h==fn else ""
            kids+=f'<li class="tl2 leaf"><div class="toc-row"><span class="tw tw-sp" aria-hidden="true"></span><a href="{h}"{on} class="t2"><span class="tn">{i}.{j}</span>{ic} {esc(t)}</a></div></li>'
        out.append(f'<li class="tl1{" curp" if cur else ""}" data-id="site-{i}"><div class="toc-row">'
                   f'<button type="button" class="tw" aria-expanded="true" aria-label="折叠「{esc(g)}」" data-for="site-{i}"></button>'
                   f'<a href="{hs[0]}" class="t1"><span class="tn">{gn}</span>{gic} {esc(g)}</a></div>'
                   f'<ol class="toc-kids">{kids}</ol></li>')
    out.append('</ol>')
    return "".join(out)

def nav_groups_html(fn, mobile=False):
    out=[]
    for i,(gn,gic,g,hs) in enumerate(SITE_GROUPS,1):
        cur=any(h==fn for h in hs)
        items="".join(
            f'<a href="{h}" class="{"on" if h==fn else ""}"><span class="pn">{i}.{j}</span>{NAV_D[h][0]} {esc(NAV_D[h][1])}<small>{esc(NAV_SUB.get(h,""))}</small></a>'
            for j,h in enumerate(hs,1)
        )
        if mobile:
            out.append(f'<div class="ndg{" on" if cur else ""}"><b class="ndh">{gn} {gic} {esc(g)}</b>{items}</div>')
        else:
            out.append(f'<div class="ng{" on" if cur else ""}"><button type="button" class="ngb" aria-expanded="false" aria-haspopup="true"><span class="gn">{gn}</span><span class="gi">{gic}</span>{esc(g)}<i>▾</i></button><div class="ndd" role="menu"><b class="ndh">{gn} {esc(g)}</b>{items}</div></div>')
    return "".join(out)


# Per-page source / conversion / verification notes, rendered at the bottom.
PAGE_NOTES = {
  "index.html": ["本页图示、学习路线与口诀为本站整理，便于记忆，不是任何教会的正式文件。"],
  "bible.html": ["本页圣约与圣经神学脉络为本站欧陆改革宗学习整理；信条引文逐字取自 CCI，经文弹出为和合本修订版。"],
  "intro.html": ["导论中的年代、五个目的与文学结构为本站整理；进展报告经文以和合本修订版弹出核对。"],
  "history.html": ["年表年代多为保守学者常用的近似值；定年锚点包括亚基帕一世之死（44）、革老丢逐犹太人（49）、迦流铭文（51–52）、非斯都接任（约 59/60）。","地图底图为 Natural Earth（公有领域，离线可用）；路线为示意线，不代表精确的古代道路。在线实景图来自 OpenStreetMap、Esri、OpenTopoMap 等第三方图块，失败时自动切换。"],
  "culture.html": ["行省、大道、海路、城市考古与宗教札记为本站学习整理，结合使徒行传叙事与公开历史地理资料。","每幅图均为离线示意图 + 多源在线实景图；底图来源见页底通注。示意图路线不代表精确古道。"],
  "jerusalem.html": ["逐章讲解、思维导图与讲章剖析为本站学习整理；信条引文逐字取自 CCI。"],
  "samaria.html": ["逐章讲解、思维导图与讲章剖析为本站学习整理；信条引文逐字取自 CCI。"],
  "missions.html": ["逐章讲解、思维导图与讲章剖析为本站学习整理；信条引文逐字取自 CCI。"],
  "rome.html": ["逐章讲解、思维导图、船难示意与讲章剖析为本站学习整理；信条引文逐字取自 CCI。"],
  "threads.html": ["主线专题（圣灵、职分、祷告、受苦、人物、文学结构、行传与书信对照、信条索引）为本站按三项联合信条整理的学习提纲，不是教会正式文件。"],
  "doctrine.html": ["十二个教义主题为本站提纲；CCI 与威斯敏斯特引文均按原文逐字核对。"],
  "creeds.html": ["三大普世信经正文、导言与三项联合信条引文逐字取自 ccifellowship.org《敬拜手册》。分行只为便于背诵，标点与字词不改。朗读使用浏览器内置语音合成，音色因设备而异。"],
  "memory.html": ["口诀、翻卡、填空、小考与 28 天计划为本站记忆工具；钥节弹出为和合本修订版。"],
  "sources.html": ["本页集中列出引用来源与自动校验结果。构建时会联网对照 ccifellowship.org 与本地缓存。"],
}

def src_footer(fn, extra_notes=None):
    common = [
        '信经与信条引文逐字取自 <a href="https://ccifellowship.org/books/book-of-praise" target="_blank" rel="noopener">ccifellowship.org《敬拜手册》</a>，构建时由程序与现场页面逐字核对。',
        '点按经文出处弹出的正文为<strong>和合本修订版（RCUV 2010，简体）</strong>，取自信望爱站 <a href="https://bible.fhl.net/" target="_blank" rel="noopener">bible.fhl.net</a> JSON API（参数 version=rcuv、gb=1）。构建时只打包本站实际引用的经节，供离线弹出；亦可在弹出层打开 bible.com 阅读全章。',
        '离线地图底图为 Natural Earth（公有领域）。在线实景图来自 OpenStreetMap、Esri、OpenTopoMap、OSM Humanitarian、OSM Deutschland；某一源失败会自动改换下一个。示意图始终离线可用。Leaflet 为自托管，无 CDN。',
        '讲解、图表、动画、口诀与专题提纲为本站学习整理，不是任何教会的正式文件；权威在圣经，其次在教会公认的信条。',
        '本站由 Markdown / 结构化文稿与公开网页资料编制为静态 HTML，不保留原 PDF 或扫描件的页码标记；段落按全宽重排。',
    ]
    items = list(extra_notes or []) + list(PAGE_NOTES.get(fn, [])) + common
    lis = "".join(f"<li>{x}</li>" for x in items)
    leg = ('<div class="legend-foot" id="legend"><b class="lg-t">标记说明</b>'
           '<span class="key">重点</span><span class="hard">难点</span><span class="cov">圣约</span><span class="term">术语</span>'
           '<mark class="hl">必记</mark><span class="lg-vr">📖 点按经文弹出和合本修订版</span><span class="lg-cci">📘📗📕 CCI 逐字引文</span></div>')
    return (f'<section class="srcfoot" id="src-notes"><details>'
            f'<summary>注释、标记说明与来源</summary>{leg}<ol>{lis}</ol>'
            f'<p class="src-id">使徒行传 · Acts-{DATE.replace("-","")}-{VER}-GROKstudy</p>'
            f'</details></section>')

def tocbar(body):
    items=_toc_items(body)
    l1=[(hid,lab) for lv,hid,lab in items if lv==2]  # wait, h2 is level 2 in html, we store int(lv) from h2-h4 so L1 is lv==2
    # items lv is 2,3,4 from h2,h3,h4. First visible level after strip is 2.
    top=[(hid,lab) for lv,hid,lab in items if lv==2]
    if not top: return ""
    links="".join(f'<a href="#{esc(hid)}"><span class="tb-n">{cn_num(k)}、</span>{toc_icon(lab)} <span>{esc(_plain_lab(lab))}</span></a>' for k,(hid,lab) in enumerate(top,1))
    return f'<div id="tocbar" class="tocbar" hidden><div class="tocbar-in">{links}</div><button type="button" class="tocbar-x" id="tocbarx" aria-label="隐藏横栏目录">隐藏</button></div>'

THEMES = (("night","墨夜"),("dusk","暮蓝"),("light","素笺"),("mist","青雾"))

def dock_html():
    th="".join(f'<button type="button" class="dock-th" data-theme-set="{k}" title="{esc(n)}" aria-label="{esc(n)}主题"><i class="th-{k}"></i></button>' for k,n in THEMES)
    return (f'<div id="launch" class="launch">'
            f'<button type="button" id="launchbtn" class="launch-dots" aria-label="打开工具与主题" aria-expanded="false" title="工具与主题"><i></i><i></i></button>'
            f'<div id="dock" class="dock" hidden role="toolbar" aria-label="工具与主题">'
            f'{th}'
            f'<span class="dock-sep" aria-hidden="true"></span>'
            f'<button type="button" data-go="back" title="后退" aria-label="后退">←</button>'
            f'<button type="button" data-go="fwd" title="前进" aria-label="前进">→</button>'
            f'<button type="button" data-go="top" title="到顶部" aria-label="到顶部">↑</button>'
            f'<button type="button" data-go="bottom" title="到底部" aria-label="到底部">↓</button>'
            f'<a href="index.html" title="首页" aria-label="首页">⌂</a>'
            f'</div></div>')

def _extract_notes(body):
    notes = []
    def _take(m):
        txt = m.group(1).strip()
        if txt: notes.append(txt)
        return ""
    clean = re.sub(r'<p class="note">([\s\S]*?)</p>', _take, body)
    return clean, notes

def page(fn, title, sub, body, hero_cls="", extra_head="", maps=False):
    body, extracted_notes = _extract_notes(body)
    nav_desk = nav_groups_html(fn, mobile=False)
    nav_mob = nav_groups_html(fn, mobile=True)
    idx = [h for h, _, _ in NAV].index(fn)
    prv = NAV[idx-1] if idx > 0 else None; nxt = NAV[idx+1] if idx < len(NAV)-1 else None
    pn = '<nav class="pn">' + (f'<a href="{prv[0]}">← {prv[1]} {prv[2]}</a>' if prv else '<span></span>') + (f'<a href="{nxt[0]}">{nxt[1]} {nxt[2]} →</a>' if nxt else '<span></span>') + '</nav>'
    maps_js = (f'<script src="assets/maps-data.js?v={ASSET_V}" defer></script><script src="assets/maps.js?v={ASSET_V}" defer></script>' if maps else '')
    return f'''<!doctype html><html lang="zh-CN" data-theme="night"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)+" · 使徒行传 GROKstudy" if fn!="index.html" else "使徒行传 · 欧陆改革宗深读 GROKstudy"}</title><meta name="description" content="{esc(sub)}">
<script>try{{var t=localStorage.getItem('acts-theme');if(['night','dusk','light','mist'].indexOf(t)>=0)document.documentElement.dataset.theme=t;if(localStorage.getItem('acts-toc')==='0')document.documentElement.classList.add('toc-off');if(localStorage.getItem('acts-tocbar')!=='0')document.documentElement.classList.add('bar-on');var w=localStorage.getItem('acts-tocw');if(w){{var n=+w;if(n>=220&&n<=640)document.documentElement.style.setProperty('--tocw',n+'px')}}}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/style.css?v={ASSET_V}">{extra_head}</head><body>
<div class="bg" aria-hidden="true"><i></i><i></i><i></i></div><div id="prog"></div>
<header class="top" id="topbar"><button id="tocbtn" class="ib" aria-label="目录" title="显示/隐藏目录 (T)">☰</button><a class="brand" href="index.html">🔥 <b>使徒行传</b><small>{VER}</small></a>
<nav class="mainnav">{nav_desk}</nav><button id="navbtn" class="ib" aria-label="全站导航" title="全站导航">▦</button><button type="button" id="barbtn" class="ib" aria-label="显示或隐藏横栏目录" title="横栏目录">☰̅</button></header>
<div class="navdrop" id="navdrop">{nav_mob}</div>{tocbar(body)}
<div id="tocwrap"><aside id="toc" aria-label="本页目录"><div class="toc-h"><div class="toc-h-top"><b>📑 本页目录</b><button class="ib sm" id="tocx" aria-label="收起目录">✕</button></div>
<div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span>
<button type="button" data-lv="1" id="toc-cl" aria-pressed="false" title="只看一级">1级</button>
<button type="button" data-lv="2" aria-pressed="false" title="展开到二级">2级</button>
<button type="button" data-lv="3" aria-pressed="false" title="展开到三级">3级</button>
<button type="button" data-lv="9" id="toc-ex" aria-pressed="false" title="全部展开">全部</button></div>
<input id="tocq" type="search" placeholder="🔍 筛选目录…" aria-label="筛选目录"></div>
<details class="toc-sec toc-site-wrap" open><summary class="toc-sh">站内导航 <span class="toc-sh-hint">点按展开/收起</span></summary>{site_toc(fn)}</details>
<div class="toc-sec"><h2 class="toc-sh">本页目录</h2><ol class="toc-l toc-page">{toc_from(body)}</ol></div>
</aside>
<div id="tocresizer" class="toc-resizer" role="separator" aria-orientation="vertical" aria-valuemin="220" aria-valuemax="640" aria-label="拖动以调整目录宽度，双击恢复默认" tabindex="0"></div>
</div>
<div id="scrim"></div>
<main id="main"><section class="hero {hero_cls}"><div class="hero-in"><p class="eyebrow">欧陆改革宗深读 · {VER}</p><h1>{title}</h1><p class="sub">{sub}</p></div></section>
{body}
{pn}
{src_footer(fn, extracted_notes)}
</main>
{dock_html()}
{maps_js}<script src="assets/anim.js?v={ASSET_V}" defer></script><script src="assets/verse.js?v={ASSET_V}" defer></script><script src="assets/mmap.js?v={ASSET_V}" defer></script><script src="assets/app.js?v={ASSET_V}" defer></script></body></html>'''

_W = json.load(open("/workspace/Westminster-Standards-GROKstudy/generator/data/standards.json"))
def _ws(t): return re.sub(r'⟦\d+⟧', '', t)
def wq(kind, a, b=None, ex=None):
    """威斯敏斯特引文（RTF-USA 简体中文译本，贾少彬 译）。kind: wcf(ch,sec) / wsc(q) / wlc(q)"""
    if kind == 'wcf':
        full = _ws(_W['wcf'][a-1]['secs'][b-1]['text']); label = f"威斯敏斯特信仰告白 {a}.{b}（{_W['wcf'][a-1]['title']}）"
    else:
        it = _W[kind][a-1]; full = _ws(it['ques']) + "　" + _ws(it['ans']); label = ("威斯敏斯特小要理问答" if kind=='wsc' else "威斯敏斯特大要理问答") + f" 第{a}问"
    body = ex or full
    if ex: assert ex in full, (kind, a, b, ex)
    QUOTES.append(('w'+kind, (a, b), body))
    return (f'<blockquote class="cci ws" data-cci="w"><div class="cci-h"><span class="tag">📙 {esc(label)}{"（节录）" if ex else ""}</span>'
            f'<span class="src">RTF-USA 中文译本</span></div><p>{esc(body)}</p></blockquote>')
