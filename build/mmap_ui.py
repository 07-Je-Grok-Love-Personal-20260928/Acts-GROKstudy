# -*- coding: utf-8 -*-
"""Five-mode icon memory maps (pattern from the continental three-forms hct.html).
Short labels are complete study words, never ellipsized. CCI text is not touched."""
from common import esc

# Palette aligned with the reference (总纲黄 / 困苦红 / 拯救蓝 / 感恩绿) plus Acts section colors.
Y, R, B, G, P, O = "#d4af37", "#e07a5f", "#5aa9e6", "#81b29a", "#b794ff", "#f0a05a"
SEC_COL = {"jer": Y, "sam": G, "mis": B, "rom": R}

# Compact but complete short titles (2–6 字) for 28 chapters; full titles come from c["t"].
CH_SHORT = {
    1: "升天等候", 2: "五旬浇灌", 3: "美门瘸腿", 4: "公会审问",
    5: "亚拿尼亚", 6: "选立七人", 7: "司提反", 8: "到撒马利亚",
    9: "扫罗归信", 10: "哥尼流", 11: "安提阿", 12: "希律之死",
    13: "第一次旅行", 14: "路司得", 15: "耶路撒冷会", 16: "腓立比",
    17: "雅典", 18: "哥林多", 19: "以弗所", 20: "米利都",
    21: "耶路撒冷捕", 22: "向百姓辩", 23: "夜送凯撒", 24: "腓力斯前",
    25: "上诉凯撒", 26: "亚基帕前", 27: "航海船难", 28: "终于罗马",
}

# 1:8 structure
CH_PARTS = [
    ("耶路撒冷", "升天到司提反", 1, 7, Y),
    ("犹太·撒马利亚", "边界被越过", 8, 12, G),
    ("直到地极", "旅行与罗马", 13, 28, B),
]
# tighter 1:8 with intro
CH_18 = [
    ("升天应许", "徒1：到地极的使命", 1, 1, Y),
    ("耶路撒冷", "徒2–7：教会诞生", 2, 7, Y),
    ("犹太·撒马利亚", "徒8–12：越过边界", 8, 12, G),
    ("外邦宣教", "徒13–19：三次旅行", 13, 19, B),
    ("直到地极", "徒20–28：锁链到罗马", 20, 28, R),
]
# covenant / redemptive-historical
CH_COV = [
    ("应许", "升天的基督与父的应许", 1, 1, Y),
    ("浇灌", "新约的灵、教会诞生", 2, 5, O),
    ("分散", "逼迫中把道带出去", 6, 8, R),
    ("外邦入约", "扫罗、哥尼流、安提阿", 9, 12, G),
    ("会议与差遣", "不加轭、奉差往外邦", 13, 15, B),
    ("外邦教会", "欧洲与亚细亚的建立", 16, 20, B),
    ("锁链见证", "受审、船难、罗马放胆", 21, 28, P),
]


def _tile(href, emo, num, title, col, i, kind="fit"):
    cls = "icm-t" + (" icm-fit-t" if kind == "fit" else "")
    return (
        f'<a class="{cls}" href="{esc(href)}" style="--c:{col};--i:{i}" data-e="{emo}" '
        f'title="{esc(str(num)+" "+title)}"><b>{esc(str(num))}</b><small>{esc(title)}</small></a>'
    )


def _tabs(names):
    btns = []
    for i, (key, lab, tip) in enumerate(names):
        on = " on" if i == 0 else ""
        sel = "true" if i == 0 else "false"
        btns.append(
            f'<button type="button" class="mmap-tab{on}" role="tab" data-pane="{key}" '
            f'aria-selected="{sel}" title="{esc(tip)}">{esc(lab)}</button>'
        )
    return '<div class="mmap-tabs" role="tablist" aria-label="记忆地图版本">' + "".join(btns) + "</div>"


def _panes(views):
    out = []
    for i, (key, html) in enumerate(views):
        hid = "" if i == 0 else " hidden"
        out.append(f'<div class="mmap-pane" data-pane="{key}" role="tabpanel"{hid}>{html}</div>')
    return "".join(out)


def _key(items):
    return '<span class="icm-k">' + "".join(
        f'<span style="--c:{c}"><i></i>{esc(k)}</span>' for k, c in items
    ) + "</span>"


def _bands(rows, ch_of, href_of, only=None):
    blocks = []
    for i, (name, cap, lo, hi, c) in enumerate(rows):
        ns = [n for n in range(lo, hi + 1) if only is None or n in only]
        if not ns:
            continue
        tiles = "".join(
            _tile(href_of(n), ch_of(n)["ic"], n, CH_SHORT[n], c, n, "fit")
            for n in ns
        )
        span = str(ns[0]) if len(ns) == 1 else f"{ns[0]}–{ns[-1]}"
        blocks.append(
            f'<div class="mmap-band" style="--c:{c};--i:{i}">'
            f'<h5>{esc(name)} <small>{esc(cap)} · 第 {span} 章</small></h5>'
            f'<div class="icm-g icm-fit">{tiles}</div></div>'
        )
    return "".join(blocks)


def _wrap(mid, title, keyhtml, names, views, note):
    quiz = (
        '<button type="button" class="mmap-quiz" aria-pressed="false" title="遮住标题，点按回忆">'
        "默记</button>"
    )
    return (
        f'<div class="icmap reveal" data-mmap="{esc(mid)}" id="mmap-{esc(mid)}">'
        f'<div class="mmap-h"><h2 class="mmap-title" id="mmap-{esc(mid)}-h">{esc(title)}</h2>'
        f"{keyhtml}{quiz}</div>"
        f"{_tabs(names)}"
        f"{_panes(views)}"
        f'<p class="icm-n">{note}</p></div>'
    )


def _ch_index(chs):
    return {c["no"]: c for c in chs}


def _href_ch(c):
    from chap import SEC
    return f'{SEC[c["sec"]][2]}#c{c["no"]}'


def mmap_chapters(chs, mid="acts28", title="图标记忆地图 · 二十八章"):
    ix = _ch_index(chs)
    nums = [c["no"] for c in chs]

    def href(n):
        return _href_ch(ix[n])

    def col(n):
        return SEC_COL[ix[n]["sec"]]

    fit = "".join(_tile(href(n), ix[n]["ic"], n, CH_SHORT[n], col(n), n, "fit") for n in nums)
    full = "".join(_tile(href(n), ix[n]["ic"], n, ix[n]["t"], col(n), n, "full") for n in nums)
    parts = _bands([row for row in CH_18 if any(n in ix for n in range(row[2], row[3]+1))], ix.__getitem__, href, only=ix)
    story = _bands([row for row in CH_COV if any(n in ix for n in range(row[2], row[3]+1))], ix.__getitem__, href, only=ix)
    heat = "".join(
        f'<a class="mmap-kw" href="{esc(href(n))}" style="--c:{col(n)}" title="{esc(ix[n]["t"])}">'
        f'<b>{n}</b><span>{esc(ix[n]["kw"])}</span></a>'
        for n in nums
    )
    names = [
        ("fit", "一屏图块", "28 章短标题图块，尽量一屏看完"),
        ("full", "完整标题", "各章完整标题，可换行"),
        ("parts", "结构分段", "按徒 1:8：耶路撒冷 → 犹太撒马利亚 → 直到地极"),
        ("story", "圣约脉络", "应许、浇灌、外邦入约、锁链见证"),
        ("heat", "关键词谱", "每章一个钥字"),
    ]
    views = [
        ("fit", f'<div class="icm-g icm-fit">{fit}</div>'),
        ("full", f'<div class="icm-g icm-full">{full}</div>'),
        ("parts", f'<div class="mmap-bands">{parts}</div>'),
        ("story", f'<div class="mmap-bands mmap-story">{story}</div>'),
        ("heat", f'<div class="mmap-kws">{heat}</div>'),
    ]
    key = _key([("耶路撒冷", Y), ("犹太·撒马利亚", G), ("外邦宣教", B), ("直到地极", R)])
    note = "五种看法：一屏图块用完整短标题（不截断）；完整标题可换行。结构按徒 1:8；脉络按救赎历史。点「默记」可遮住标题再点开核对。图标与标题为本站学习辅助。"
    return _wrap(mid, title, key, names, views, note)


def mmap_section(chs, mid, title):
    """Memory map for a 4–9 chapter section page."""
    return mmap_chapters(chs, mid=mid, title=title)


def _generic(mid, title, legend, names, items, bands, cov_bands, note):
    """items: list of dict n,ic,short,full,kw,href,col."""
    by = {it["n"]: it for it in items}

    def tile(it, kind, title_key):
        return _tile(it["href"], it["ic"], it["n"], it[title_key], it["col"], it["n"], kind)

    fit = "".join(tile(it, "fit", "short") for it in items)
    full = "".join(tile(it, "full", "full") for it in items)

    def band_html(rows, story=False):
        blocks = []
        for i, (name, cap, nums, c) in enumerate(rows):
            tiles = "".join(tile(by[n], "fit", "short") for n in nums if n in by)
            if not tiles:
                continue
            blocks.append(
                f'<div class="mmap-band" style="--c:{c};--i:{i}">'
                f'<h5>{esc(name)} <small>{esc(cap)}</small></h5>'
                f'<div class="icm-g icm-fit">{tiles}</div></div>'
            )
        cls = "mmap-bands mmap-story" if story else "mmap-bands"
        return f'<div class="{cls}">' + "".join(blocks) + "</div>"

    heat = "".join(
        f'<a class="mmap-kw" href="{esc(it["href"])}" style="--c:{it["col"]}" title="{esc(it["full"])}">'
        f'<b>{it["n"]}</b><span>{esc(it["kw"])}</span></a>'
        for it in items
    )
    views = [
        ("fit", f'<div class="icm-g icm-fit">{fit}</div>'),
        ("full", f'<div class="icm-g icm-full">{full}</div>'),
        ("parts", band_html(bands, False)),
        ("story", band_html(cov_bands, True)),
        ("heat", f'<div class="mmap-kws">{heat}</div>'),
    ]
    key = _key(legend)
    return _wrap(mid, title, key, names, views, note)


def _it(n, ic, short, full, kw, href, col):
    return dict(n=n, ic=ic, short=short, full=full, kw=kw, href=href, col=col)


def mmap_bible():
    items = [
        _it(1, "🌍", "创造", "创造：万有的主", "创造", "#w1", Y),
        _it(2, "🍎", "堕落", "堕落与巴别的分散", "堕落", "#w1", R),
        _it(3, "⭐", "亚伯拉罕", "万国必因你得福", "应许", "#w3", Y),
        _it(4, "🌊", "出埃及", "救赎与西奈之约", "救赎", "#w3", O),
        _it(5, "👑", "大卫之约", "永远的王位", "王位", "#w3", Y),
        _it(6, "📜", "新约应许", "新心、新灵、赦罪", "新约", "#w2", B),
        _it(7, "✝️", "福音", "死而复活的基督", "福音", "#w2", R),
        _it(8, "☁️", "升天", "坐在父右边的主", "升天", "#w1", P),
        _it(9, "🔥", "五旬节", "应许的灵浇灌下来", "浇灌", "#w2", O),
        _it(10, "🌍", "外邦入约", "万国蒙福的应验", "万国", "#w3", G),
        _it(11, "✉️", "书信", "行传年代里写成的书信", "书信", "#w4", B),
        _it(12, "🌅", "成全", "直等到万物复兴", "成全", "#w5", P),
    ]
    names = [
        ("fit", "一屏图块", "救赎历史站短标题，尽量一屏看完"),
        ("full", "完整标题", "各站完整标题，可换行"),
        ("parts", "结构分段", "创造—堕落—应许—成全"),
        ("story", "圣约脉络", "从亚伯拉罕到五旬节的一条约"),
        ("heat", "关键词谱", "每站一个关键词"),
    ]
    parts = [
        ("创造与堕落", "为何需要救赎", [1, 2], R),
        ("诸约应许", "亚伯拉罕、出埃及、大卫、新约", [3, 4, 5, 6], Y),
        ("应验", "福音、升天、五旬节", [7, 8, 9], B),
        ("扩展与成全", "外邦、书信、盼望", [10, 11, 12], G),
    ]
    cov = [
        ("恩典之约", "同一约，渐渐显明", [3, 4, 5, 6], Y),
        ("中保降临", "死、复活、升天", [7, 8], R),
        ("圣灵与万国", "五旬节到地极", [9, 10, 11], B),
        ("盼望成全", "万物复兴", [12], P),
    ]
    return _generic("bible", "图标记忆地图 · 圣约与救赎历史",
                    [("应许", Y), ("应验", B), ("万国", G), ("盼望", P)],
                    names, items, parts, cov,
                    "五种看法把使徒行传放回整本圣经：不是孤立的教会史，而是恩典之约扩展到万国。短标题完整显示，不截断。")


def mmap_intro():
    items = [
        _it(1, "📜", "历史辩护", "向提阿非罗作可靠的叙述", "叙述", "#n2", Y),
        _it(2, "🔥", "圣灵降临", "应许的灵已经来到", "圣灵", "#n2", O),
        _it(3, "🌍", "外邦使命", "福音临到万国", "万国", "#n2", B),
        _it(4, "⚖️", "罗马无咎", "这道并不违法", "无咎", "#n2", G),
        _it(5, "⛪", "教会生活", "教训、交接、擘饼、祈祷", "教会", "#n2", P),
        _it(6, "⭐", "耶路撒冷", "全书大纲第一圈：耶路撒冷", "圣城", "#n3", Y),
        _it(7, "🌾", "犹太全地", "全书大纲第二圈：犹太全地", "犹太", "#n3", O),
        _it(8, "🌊", "撒马利亚", "全书大纲第三圈：撒马利亚", "撒马利亚", "#n3", G),
        _it(9, "🏛️", "直到地极", "全书大纲第四圈：直到地极", "地极", "#n3", B),
        _it(10, "1️⃣", "道兴旺一", "第一次进展：道在耶路撒冷兴旺", "6:7", "#n4", Y),
        _it(11, "2️⃣", "道兴旺二", "第二次进展：犹太加利利撒马利亚", "9:31", "#n4", G),
        _it(12, "3️⃣", "道兴旺三", "第三次进展：希律之后道日见兴旺", "12:24", "#n4", O),
        _it(13, "4️⃣", "道兴旺四", "第四次进展：众教会坚固加增", "16:5", "#n4", B),
        _it(14, "5️⃣", "道兴旺五", "第五次进展：以弗所道大大兴旺", "19:20", "#n4", B),
        _it(15, "6️⃣", "道兴旺六", "第六次进展：罗马放胆传讲", "28:31", "#n4", R),
    ]
    names = [
        ("fit", "一屏图块", "目的、1:8 大纲与进展报告，尽量一屏看完"),
        ("full", "完整标题", "各项完整标题，可换行"),
        ("parts", "结构分段", "五个目的 · 1:8 四圈 · 六次进展"),
        ("story", "圣约脉络", "从圣城到地极，道一直兴旺"),
        ("heat", "关键词谱", "每项一个关键词"),
    ]
    parts = [
        ("五个目的", "路加为什么写", [1, 2, 3, 4, 5], Y),
        ("1:8 大纲", "四个同心圆", [6, 7, 8, 9], G),
        ("六个进展报告", "主语是“道”", [10, 11, 12, 13, 14, 15], B),
    ]
    cov = [
        ("应许发出", "目的与大纲都指向万国", [1, 2, 3, 6], Y),
        ("圣城到撒马利亚", "前三次进展", [7, 8, 10, 11, 12], G),
        ("地极与罗马", "后三次进展", [9, 13, 14, 15], B),
        ("教会被建立", "教训与生活", [4, 5], P),
    ]
    return _generic("intro", "图标记忆地图 · 导论与全书结构",
                    [("目的", Y), ("1:8 大纲", G), ("进展报告", B)],
                    names, items, parts, cov,
                    "五种看法对应导论：五个目的、徒 1:8 四圈、六次“道兴旺”。短标题完整显示，不截断。")


def mmap_speeches():
    items = [
        _it(1, "🔥", "彼得五旬", "徒2：耶稣是主是基督", "五旬节", "intro.html#n5", Y),
        _it(2, "🦵", "彼得美门", "徒3：悔改，使罪涂抹", "美门口", "jerusalem.html#c3", Y),
        _it(3, "⚖️", "彼得公会", "徒4–5：除祂以外别无拯救", "公会", "jerusalem.html#c4", Y),
        _it(4, "🪨", "司提反", "徒7：你们抗拒圣灵", "殉道", "jerusalem.html#c7", R),
        _it(5, "🕊️", "彼得哥尼流", "徒10：神不偏待人", "外邦门", "samaria.html#c10", G),
        _it(6, "⛵", "保罗安提阿", "徒13：因信称义", "皮西迪", "missions.html#c13", B),
        _it(7, "🏛️", "保罗雅典", "徒17：未识之神", "亚略巴古", "missions.html#c17", B),
        _it(8, "👋", "米利都", "徒20：牧养神的教会", "长老", "rome.html#c20", O),
        _it(9, "🗣️", "向百姓辩", "徒22：大马士革的光", "自辩", "rome.html#c22", R),
        _it(10, "📜", "腓力斯前", "徒24：公义、节制、审判", "腓力斯", "rome.html#c24", R),
        _it(11, "💡", "亚基帕前", "徒26：从黑暗归向光明", "亚基帕", "rome.html#c26", P),
        _it(12, "⛓️", "罗马放胆", "徒28：神的国与主耶稣", "罗马", "rome.html#c28", B),
    ]
    names = [
        ("fit", "一屏图块", "十二篇关键讲章，尽量一屏看完"),
        ("full", "完整标题", "讲章场合与经文，可换行"),
        ("parts", "结构分段", "彼得 / 司提反 / 保罗"),
        ("story", "圣约脉络", "从五旬节到外邦、再到锁链中的见证"),
        ("heat", "关键词谱", "每篇一个关键词"),
    ]
    parts = [
        ("彼得", "耶路撒冷与外邦的门", [1, 2, 3, 5], Y),
        ("司提反", "救赎历史的答辩", [4], R),
        ("保罗宣教", "会堂、雅典、长老", [6, 7, 8], B),
        ("保罗受审", "自辩直到罗马", [9, 10, 11, 12], P),
    ]
    cov = [
        ("应许应验", "五旬节宣告大卫的子孙", [1, 2], Y),
        ("抗拒与分散", "公会与司提反", [3, 4], R),
        ("外邦同蒙应许", "哥尼流、安提阿、雅典", [5, 6, 7], G),
        ("牧养与锁链", "米利都到罗马", [8, 9, 10, 11, 12], B),
    ]
    return _generic("speeches", "图标记忆地图 · 讲章与演说",
                    [("彼得", Y), ("司提反", R), ("宣教", B), ("受审", P)],
                    names, items, parts, cov,
                    "全书约三分之一是讲章。五种看法按讲者与圣约推进分组。短标题完整显示，不截断。")


def mmap_history():
    items = [
        _it(1, "☁️", "约30", "升天与五旬节（徒1–2）", "五旬节", "#h1", Y),
        _it(2, "🪨", "约34", "司提反殉道、教会分散", "分散", "#h1", R),
        _it(3, "⚡", "约35", "扫罗归信", "扫罗", "#h1", O),
        _it(4, "🕊️", "约40", "哥尼流：外邦人的门", "哥尼流", "#h1", G),
        _it(5, "👑", "44", "亚基帕一世之死", "希律", "#h1", R),
        _it(6, "⛵", "约46", "第一次宣教旅行", "一旅", "#h1", B),
        _it(7, "⚖️", "约49", "耶路撒冷会议", "会议", "#h1", Y),
        _it(8, "🌅", "约49", "第二次宣教旅行", "二旅", "#h1", B),
        _it(9, "⛺", "51–52", "迦流铭文：哥林多", "迦流", "#h1", O),
        _it(10, "🔥", "约52", "第三次宣教旅行", "三旅", "#h1", B),
        _it(11, "⛓️", "约57", "耶路撒冷被捕", "被捕", "#h1", R),
        _it(12, "🏛️", "约59", "非斯都接任、上诉", "非斯都", "#h1", P),
        _it(13, "🌊", "约60", "船难并抵达罗马", "罗马", "#h1", B),
        _it(14, "📖", "60–62", "首次软禁中的书信", "书信", "#h1", G),
        _it(15, "🔥", "64", "罗马大火与逼迫", "尼禄", "#h2", R),
        _it(16, "🏛️", "70", "圣殿被毁（书外背景）", "圣殿", "#h2", O),
    ]
    names = [
        ("fit", "一屏图块", "主后 30–70 关键节点，尽量一屏看完"),
        ("full", "完整标题", "各节点完整说明，可换行"),
        ("parts", "结构分段", "诞生 · 扩展 · 旅行 · 锁链"),
        ("story", "圣约脉络", "应许临到万国的时间线"),
        ("heat", "关键词谱", "每点一个关键词"),
    ]
    parts = [
        ("诞生", "约 30–34", [1, 2], Y),
        ("越过边界", "约 35–44", [3, 4, 5], G),
        ("三次旅行", "约 46–57", [6, 7, 8, 9, 10], B),
        ("锁链到罗马", "约 57–70", [11, 12, 13, 14, 15, 16], R),
    ]
    cov = [
        ("灵已浇灌", "升天与五旬节", [1], Y),
        ("约向外邦敞开", "扫罗与哥尼流", [3, 4], G),
        ("会议不定规外邦", "耶路撒冷会议", [7], Y),
        ("道抵达地极", "罗马与书信", [13, 14], B),
    ]
    return _generic("history", "图标记忆地图 · 时间线 30–70 年",
                    [("诞生", Y), ("扩展", G), ("旅行", B), ("锁链", R)],
                    names, items, parts, cov,
                    "年代为常用近似值。五种看法按时间与圣约推进分组。短标题完整显示，不截断。")


def mmap_places():
    items = [
        _it(1, "⭐", "耶路撒冷", "圣殿、公会、教会诞生地", "圣城", "#c-city", Y),
        _it(2, "🌊", "撒马利亚", "腓利在此传道", "边界", "#c-early", G),
        _it(3, "⚡", "大马士革", "扫罗遇见主的路", "归信", "samaria.html#c9", O),
        _it(4, "🕊️", "凯撒利亚", "哥尼流、保罗受审", "港口", "samaria.html#c10", B),
        _it(5, "⛪", "安提阿", "称为基督徒、差遣中心", "差遣", "samaria.html#c11", G),
        _it(6, "🏝️", "居比路", "第一次旅行的起点海岛", "海岛", "missions.html#c13", B),
        _it(7, "🗿", "路司得", "把保罗当神，又扔石头", "路司得", "missions.html#c14", O),
        _it(8, "🌅", "腓立比", "欧洲第一座教会", "欧洲", "missions.html#c16", B),
        _it(9, "📚", "庇哩亚", "天天考查圣经", "考查", "missions.html#c17", G),
        _it(10, "🏛️", "雅典", "亚略巴古的未识之神", "雅典", "missions.html#c17", P),
        _it(11, "⛺", "哥林多", "一年半、迦流法庭", "哥林多", "missions.html#c18", O),
        _it(12, "🔥", "以弗所", "道大大兴旺两年", "以弗所", "missions.html#c19", B),
        _it(13, "👋", "米利都", "与以弗所长老告别", "告别", "rome.html#c20", Y),
        _it(14, "🌊", "米利大", "船难后的海岛", "船难", "rome.html#c28", R),
        _it(15, "🛤️", "亚比亚道", "进入罗马的大道", "大道", "rome.html#c28", B),
        _it(16, "🏛️", "罗马", "放胆传讲，无人禁止", "地极", "rome.html#c28", P),
    ]
    names = [
        ("fit", "一屏图块", "十六座关键城市，尽量一屏看完"),
        ("full", "完整标题", "城市与它在书中的角色，可换行"),
        ("parts", "结构分段", "圣城 · 叙利亚 · 小亚细亚 · 欧洲 · 罗马"),
        ("story", "圣约脉络", "福音所到的地理，就是约所到的地方"),
        ("heat", "关键词谱", "每城一个关键词"),
    ]
    parts = [
        ("犹大与撒马利亚", "圣城与邻近", [1, 2, 3, 4], Y),
        ("叙利亚与海岛", "安提阿、居比路", [5, 6], G),
        ("小亚细亚", "路司得、以弗所、米利都", [7, 12, 13], B),
        ("欧洲与罗马", "腓立比到罗马", [8, 9, 10, 11, 14, 15, 16], P),
    ]
    cov = [
        ("应许之地出发", "耶路撒冷", [1], Y),
        ("越过边界", "撒马利亚、大马士革、凯撒利亚", [2, 3, 4], G),
        ("差遣中心", "安提阿", [5], G),
        ("直到地极", "雅典、罗马", [10, 16], B),
    ]
    return _generic("places", "图标记忆地图 · 城市与地理",
                    [("圣城", Y), ("叙利亚", G), ("亚细亚", B), ("欧洲·罗马", P)],
                    names, items, parts, cov,
                    "城市按行传叙事排列。短标题完整显示，不截断。示意图路线不是精确古道。")


def mmap_journeys():
    items = [
        _it(1, "⛪", "安提阿差遣", "圣灵说：为我分派他们", "差遣", "missions.html#c13", G),
        _it(2, "🏝️", "居比路", "素传福音到帕弗", "居比路", "missions.html#c13", B),
        _it(3, "📜", "彼西底安提阿", "会堂讲章：因信称义", "会堂", "missions.html#c13", Y),
        _it(4, "🗿", "以哥念路司得", "被当作神，又被打", "路司得", "missions.html#c14", O),
        _it(5, "↩️", "坚固后回程", "按立长老，回到安提阿", "长老", "missions.html#c14", G),
        _it(6, "⚖️", "耶路撒冷会", "不把轭放在外邦人颈上", "会议", "missions.html#c15", Y),
        _it(7, "🌅", "马其顿呼声", "请你过来帮助我们", "马其顿", "missions.html#c16", B),
        _it(8, "💧", "腓立比", "吕底亚与禁卒全家", "腓立比", "missions.html#c16", B),
        _it(9, "📚", "帖撒庇哩亚", "考查圣经的人", "庇哩亚", "missions.html#c17", G),
        _it(10, "🏛️", "雅典", "向未识之神悔改", "雅典", "missions.html#c17", P),
        _it(11, "⛺", "哥林多", "不要怕，在这城里我有许多百姓", "哥林多", "missions.html#c18", O),
        _it(12, "🔥", "以弗所", "主的道大大兴旺而且得胜", "以弗所", "missions.html#c19", B),
        _it(13, "👋", "米利都", "你们要为全群谨慎", "告别", "rome.html#c20", Y),
        _it(14, "⛓️", "耶路撒冷", "我为主耶稣的名，不但被人捆绑", "被捕", "rome.html#c21", R),
        _it(15, "🌊", "船难", "你必定站在凯撒面前", "船难", "rome.html#c27", R),
        _it(16, "🏛️", "罗马", "放胆传讲神国的道", "罗马", "rome.html#c28", P),
    ]
    names = [
        ("fit", "一屏图块", "十六个行程节点，尽量一屏看完"),
        ("full", "完整标题", "各站完整说明，可换行"),
        ("parts", "结构分段", "一旅 · 会议 · 二旅 · 三旅 · 往罗马"),
        ("story", "圣约脉络", "会堂先听，外邦同蒙应许，锁链也是道路"),
        ("heat", "关键词谱", "每站一个关键词"),
    ]
    parts = [
        ("第一次旅行", "徒13–14", [1, 2, 3, 4, 5], B),
        ("耶路撒冷会议", "徒15", [6], Y),
        ("第二次旅行", "徒15:36–18:22", [7, 8, 9, 10, 11], G),
        ("三旅与往罗马", "徒18:23–28", [12, 13, 14, 15, 16], R),
    ]
    cov = [
        ("奉差遣", "圣灵分派", [1], G),
        ("先到会堂", "彼西底安提阿", [3], Y),
        ("欧洲开门", "马其顿、腓立比", [7, 8], B),
        ("锁链成路", "被捕、船难、罗马", [14, 15, 16], R),
    ]
    return _generic("journeys", "图标记忆地图 · 行程与停站",
                    [("一旅", B), ("会议", Y), ("二旅", G), ("往罗马", R)],
                    names, items, parts, cov,
                    "路线为示意节点。短标题完整显示，不截断。")


def mmap_people():
    items = [
        _it(1, "🔑", "彼得", "开天国的钥匙：五旬节与哥尼流", "钥匙", "threads.html#t-people", Y),
        _it(2, "📖", "约翰", "与彼得同行的见证", "见证", "threads.html#t-people", Y),
        _it(3, "🪨", "司提反", "满有圣灵与智慧，直到看见天开了", "殉道", "jerusalem.html#c7", R),
        _it(4, "🌊", "腓利", "把福音带过边界", "传道", "samaria.html#c8", G),
        _it(5, "⚡", "扫罗/保罗", "蒙拣选的器皿，直到地极", "器皿", "samaria.html#c9", B),
        _it(6, "🤝", "巴拿巴", "劝慰子，把保罗带到安提阿", "劝慰", "samaria.html#c11", G),
        _it(7, "🕊️", "哥尼流", "外邦人中首先被接进来的百夫长", "外邦门", "samaria.html#c10", O),
        _it(8, "⚖️", "雅各", "耶路撒冷的柱石，主持会议", "柱石", "missions.html#c15", Y),
        _it(9, "🪧", "西拉", "与保罗同走第二次旅行", "同工", "missions.html#c16", B),
        _it(10, "🌱", "提摩太", "路司得来的儿子与同工", "儿子", "missions.html#c16", G),
        _it(11, "⛺", "亚居拉百基拉", "以织帐棚与准确教导同行", "同工", "missions.html#c18", O),
        _it(12, "💧", "吕底亚", "主开导她的心", "开心", "missions.html#c16", P),
        _it(13, "🏛️", "迦流", "方伯不受理这道为案", "方伯", "missions.html#c18", B),
        _it(14, "📜", "非斯都", "听上诉，把保罗送往凯撒", "上诉", "rome.html#c25", R),
        _it(15, "👑", "亚基帕", "你差一点劝我作基督徒", "亚基帕", "rome.html#c26", P),
        _it(16, "✍️", "路加", "我们同行的叙述者", "叙述", "bible.html#w1", Y),
    ]
    names = [
        ("fit", "一屏图块", "十六位关键人物，尽量一屏看完"),
        ("full", "完整标题", "每人一句本质，可换行"),
        ("parts", "结构分段", "耶路撒冷 · 过渡 · 宣教同工 · 官长"),
        ("story", "圣约脉络", "谁被用来把约带到万国"),
        ("heat", "关键词谱", "每人一个关键词"),
    ]
    parts = [
        ("耶路撒冷柱石", "彼得、约翰、司提反、雅各", [1, 2, 3, 8], Y),
        ("越过边界", "腓利、扫罗、巴拿巴、哥尼流", [4, 5, 6, 7], G),
        ("宣教同工", "西拉、提摩太、亚居拉百基拉、吕底亚、路加", [9, 10, 11, 12, 16], B),
        ("官长", "迦流、非斯都、亚基帕", [13, 14, 15], R),
    ]
    cov = [
        ("应许的见证人", "彼得与五旬节", [1, 2], Y),
        ("逼迫成为道路", "司提反、扫罗", [3, 5], R),
        ("外邦被接进来", "哥尼流、吕底亚", [7, 12], G),
        ("同工与叙述", "巴拿巴到路加", [6, 9, 10, 16], B),
    ]
    return _generic("people", "图标记忆地图 · 人物速写",
                    [("圣城", Y), ("边界", G), ("同工", B), ("官长", R)],
                    names, items, parts, cov,
                    "每人只记本质一句。短标题完整显示，不截断。不是人物传记全集。")


def mmap_doctrine():
    items = [
        _it(1, "👑", "升天的王", "升天的基督藉圣灵与圣道作王", "作王", "#d1", Y),
        _it(2, "🔥", "五旬节", "救赎历史中一次性的事件", "里程碑", "#d2", O),
        _it(3, "⏳", "使徒根基", "使徒职分与神迹恩赐：根基已立", "根基", "#d3", R),
        _it(4, "📖", "道的兴旺", "讲道是首要的蒙恩之道", "讲道", "#d4", B),
        _it(5, "🌷", "主权恩典", "拣选与有效呼召", "拣选", "#d5", P),
        _it(6, "⚖️", "因信称义", "不靠律法", "称义", "#d6", Y),
        _it(7, "🏛️", "教会职分", "执事、长老与会议", "治理", "#d7", G),
        _it(8, "💧", "圣礼家庭", "洗礼、擘饼、约的家庭", "圣礼", "#d8", B),
        _it(9, "🛡️", "纪律圣洁", "教会的标志与纪律", "纪律", "#d9", R),
        _it(10, "⚖️", "教会国家", "顺从神，不顺从人", "权柄", "#d10", O),
        _it(11, "🌊", "受苦护理", "进入神的国必须经历艰难", "护理", "#d11", P),
        _it(12, "🌍", "大公合一", "各国各族的一个身体", "大公", "#d12", G),
    ]
    names = [
        ("fit", "一屏图块", "十二个改革宗主题，尽量一屏看完"),
        ("full", "完整标题", "主题完整标题，可换行"),
        ("parts", "结构分段", "基督与灵 · 救恩 · 教会 · 生活"),
        ("story", "圣约脉络", "从作王的基督到万国的一个教会"),
        ("heat", "关键词谱", "每题一个关键词"),
    ]
    parts = [
        ("基督与圣灵", "作王、五旬节、使徒根基、圣道", [1, 2, 3, 4], Y),
        ("救恩", "拣选、称义", [5, 6], P),
        ("教会", "职分、圣礼、纪律", [7, 8, 9], G),
        ("生活在世", "国家、受苦、大公性", [10, 11, 12], B),
    ]
    cov = [
        ("中保作王", "升天的基督", [1], Y),
        ("应许的灵", "一次性的五旬节", [2], O),
        ("约中的救恩", "拣选与称义", [5, 6], P),
        ("约民的生活", "圣礼、纪律、大公", [8, 9, 12], G),
    ]
    return _generic("doctrine", "图标记忆地图 · 十二个改革宗主题",
                    [("基督与灵", Y), ("救恩", P), ("教会", G), ("生活", B)],
                    names, items, parts, cov,
                    "主题为本站提纲，信条引文仍逐字取自 CCI。短标题完整显示，不截断。")


def mmap_creeds():
    items = [
        _it(1, "🌍", "全能的父", "我信神，全能的父，创造天地的主", "创造", "#r-apostles", Y),
        _it(2, "✝️", "耶稣基督", "我信我主耶稣基督，神的独生子", "圣子", "#r-apostles", B),
        _it(3, "👶", "感孕降生", "因圣灵感孕，从童贞女马利亚所生", "道成肉身", "#r-apostles", B),
        _it(4, "⛓️", "受害埋葬", "在本丢·彼拉多手下受难，被埋葬", "十字架", "#r-apostles", R),
        _it(5, "🌅", "复活", "第三天从死里复活", "复活", "#r-apostles", O),
        _it(6, "☁️", "升天", "坐在全能父神的右边", "升天", "#r-apostles", P),
        _it(7, "🎺", "再来审判", "将来必从那里降临，审判活人死人", "再来", "#r-apostles", R),
        _it(8, "🔥", "我信圣灵", "我信圣灵", "圣灵", "#r-apostles", O),
        _it(9, "⛪", "圣教会", "圣而公之教会，圣徒相通", "教会", "#r-apostles", G),
        _it(10, "🤲", "罪得赦免", "我相信罪得赦免", "赦罪", "#r-apostles", Y),
        _it(11, "♾️", "身体复活", "我相信身体复活", "复活", "#r-apostles", B),
        _it(12, "🌿", "永生", "我相信永生。阿们", "永生", "#r-apostles", G),
        _it(13, "🔺", "同质", "尼西亚：子与父同质", "同质", "#r-nicene", B),
        _it(14, "💨", "主赐生命", "尼西亚：圣灵是主，是赐生命的", "圣灵", "#r-nicene", O),
        _it(15, "🛡️", "三一", "亚他那修：我们当敬拜独一的神在三位中", "三一", "#r-athanasian", P),
        _it(16, "⚖️", "道成肉身", "亚他那修：我们的主耶稣基督是神、也是人", "二性", "#r-athanasian", Y),
    ]
    names = [
        ("fit", "一屏图块", "使徒信经十二条加尼西亚、亚他那修要点，尽量一屏看完"),
        ("full", "完整标题", "条款完整表述，可换行（正文仍见背诵版）"),
        ("parts", "三经结构", "使徒 · 尼西亚 · 亚他那修"),
        ("story", "信仰脉络", "从创造到永生"),
        ("heat", "关键词谱", "每条一个关键词"),
    ]
    parts = [
        ("使徒信经", "十二条：从父到永生", list(range(1, 13)), Y),
        ("尼西亚信经", "同质与圣灵是主", [13, 14], B),
        ("亚他那修信经", "三一与二性", [15, 16], P),
    ]
    cov = [
        ("创造的父", "全能的父", [1], Y),
        ("中保基督", "降生到再来", [2, 3, 4, 5, 6, 7, 16], B),
        ("圣灵与教会", "圣灵、教会、赦罪", [8, 9, 10, 14], O),
        ("盼望", "复活与永生", [11, 12], G),
    ]
    return _generic("creeds", "图标记忆地图 · 三大信经",
                    [("使徒信经", Y), ("尼西亚", B), ("亚他那修", P)],
                    names, items, parts, cov,
                    "图块为本站记忆辅助；信经正文与导言仍一字不差取自 CCI，见本页背诵版。短标题完整显示，不截断。")


def mmap_memory(chs):
    ix = _ch_index(chs)

    def href(n):
        return f"#m2"  # table of hooks; individual flips nearby

    items = [
        _it(c["no"], c["ic"], c["kw"], (c.get("mn") or c["t"])[:28], c["kw"],
            f'{_href_ch(c)}', SEC_COL[c["sec"]])
        for c in chs
    ]
    # use full memory hook as full title if short enough; else chapter title
    for it in items:
        mn = ix[it["n"]].get("mn") or ix[it["n"]]["t"]
        it["full"] = mn if len(mn) <= 36 else ix[it["n"]]["t"]
        it["href"] = _href_ch(ix[it["n"]])
    names = [
        ("fit", "一屏图块", "28 章钥字图块，尽量一屏看完"),
        ("full", "完整标题", "记忆钩或章题，可换行"),
        ("parts", "结构分段", "四周：耶路撒冷 · 撒马利亚 · 旅行 · 罗马"),
        ("story", "圣约脉络", "与 28 章主线同一条约"),
        ("heat", "关键词谱", "每章一个钥字"),
    ]
    parts = [
        ("第 1 周", "徒1–7 耶路撒冷", list(range(1, 8)), Y),
        ("第 2 周", "徒8–12 越过边界", list(range(8, 13)), G),
        ("第 3 周", "徒13–19 宣教旅行", list(range(13, 20)), B),
        ("第 4 周", "徒20–28 往罗马", list(range(20, 29)), R),
    ]
    cov = [
        ("应许与浇灌", "徒1–5", list(range(1, 6)), Y),
        ("外邦入约", "徒8–12", list(range(8, 13)), G),
        ("建立众教会", "徒13–20", list(range(13, 21)), B),
        ("锁链中的道", "徒21–28", list(range(21, 29)), R),
    ]
    return _generic("memory", "图标记忆地图 · 28 天钥字",
                    [("第1周", Y), ("第2周", G), ("第3周", B), ("第4周", R)],
                    names, items, parts, cov,
                    "与本页口诀、翻卡、28 天计划同一套钥字。短标题完整显示，不截断。点「默记」可自测。")


def mmap_threads():
    items = [
        _it(1, "💎", "一句话", "二十八章一句核心", "核心", "#t-core", Y),
        _it(2, "🕊️", "圣灵轨迹", "圣灵在行传中所作的是一条使命线", "圣灵", "#t-spirit", O),
        _it(3, "👔", "教会职分", "使徒、执事、长老", "职分", "#t-office", G),
        _it(4, "🙏", "祷告", "教会怎样抓住应许", "祷告", "#t-pray", B),
        _it(5, "⛓️", "受苦神学", "进入神的国必须经历艰难", "受苦", "#t-suffer", R),
        _it(6, "📜", "信条索引", "行传与三项联合信条", "信条", "#t-confess", Y),
        _it(7, "👤", "人物速写", "只记本质", "人物", "#t-people", P),
        _it(8, "✍️", "文学模式", "路加的平行与重复", "文学", "#t-luke", B),
        _it(9, "✉️", "行传到书信", "书信写在行传的时间线上", "桥梁", "#t-bridge", G),
    ]
    names = [
        ("fit", "一屏图块", "九条主线专题，尽量一屏看完"),
        ("full", "完整标题", "各专题完整标题，可换行"),
        ("parts", "结构分段", "核心 · 教会生活 · 神学索引"),
        ("story", "圣约脉络", "圣灵、职分、受苦、书信都在同一条约上"),
        ("heat", "关键词谱", "每题一个关键词"),
    ]
    parts = [
        ("核心与轨迹", "一句核心、圣灵", [1, 2], Y),
        ("教会生活", "职分、祷告、人物、文学", [3, 4, 7, 8], G),
        ("神学索引", "受苦、信条、书信桥", [5, 6, 9], B),
    ]
    cov = [
        ("应许的灵", "圣灵轨迹", [2], O),
        ("约民的秩序", "职分与祷告", [3, 4], G),
        ("十字架的道路", "受苦", [5], R),
        ("同一福音", "信条与书信", [6, 9], Y),
    ]
    return _generic("threads", "图标记忆地图 · 主线专题",
                    [("核心", Y), ("教会生活", G), ("神学", B)],
                    names, items, parts, cov,
                    "九条主线是本站提纲，不是教会正式文件。短标题完整显示，不截断。")


def mmap_sources():
    items = [
        _it(1, "📘", "海德堡", "海德堡要理问答 · CCI 原文", "HC", "#s1", Y),
        _it(2, "📗", "比利时", "比利时信条 · CCI 原文", "BC", "#s1", G),
        _it(3, "📕", "多特", "多特信经 · CCI 原文", "Dort", "#s1", R),
        _it(4, "✝️", "三大信经", "使徒、尼西亚、亚他那修", "信经", "creeds.html", P),
        _it(5, "📖", "和合修订", "RCUV 2010，信望爱站", "RCUV", "#s1", B),
        _it(6, "📜", "威斯敏斯特", "可引用的长老会准则", "WCF", "#s1", O),
        _it(7, "🗺️", "地图底图", "Natural Earth 与 OSM／Esri", "地图", "#s1", G),
        _it(8, "🏫", "改革宗资源", "恩约、初学者与神学院链接", "资源", "#s1", B),
        _it(9, "✅", "自动校验", "构建时与 CCI 现场逐字核对", "校验", "#s2", Y),
        _it(10, "🔖", "版本记录", "本站各版标签与镜像", "版本", "#s4", P),
    ]
    names = [
        ("fit", "一屏图块", "来源与校验要点，尽量一屏看完"),
        ("full", "完整标题", "各来源完整说明，可换行"),
        ("parts", "结构分段", "信条 · 经文地图 · 校验版本"),
        ("story", "圣约脉络", "权威在圣经，其次在公认信条"),
        ("heat", "关键词谱", "每项一个关键词"),
    ]
    parts = [
        ("三项联合与信经", "CCI 原文", [1, 2, 3, 4], Y),
        ("经文与地图", "RCUV、底图、资源", [5, 6, 7, 8], B),
        ("校验与版本", "构建核对与发布", [9, 10], G),
    ]
    cov = [
        ("最高权威", "圣经（RCUV 弹出）", [5], B),
        ("教会公认", "三项联合与三大信经", [1, 2, 3, 4], Y),
        ("可参照", "威斯敏斯特", [6], O),
        ("本站说明", "校验与版本", [9, 10], G),
    ]
    return _generic("sources", "图标记忆地图 · 来源与校验",
                    [("信条", Y), ("经文地图", B), ("校验", G)],
                    names, items, parts, cov,
                    "本图只作导航。信条引文仍逐字取自 CCI；讲解不是教会正式文件。短标题完整显示，不截断。")
