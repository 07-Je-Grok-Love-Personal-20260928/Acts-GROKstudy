# -*- coding: utf-8 -*-
from common import md, esc, cq, verse_card, VER, DATE, CREEDS, callout
from chap import SEC, mindtree
from mmap_ui import mmap_chapters, mmap_sources
from p_intro import rings, PR

def index(chs):
    """v5.0 首页：直接进入《使徒行传》核心学习内容（无冗余导航说明）。"""
    b = []
    b.append('<h2 id="i1">一、一节总纲与 1:8 同心圆</h2>')
    b.append(verse_card("徒1:8"))
    b.append(rings())
    b.append('<h3 id="i1a">四段结构直达</h3><div class="tbl"><table><thead><tr><th>段落</th><th>章</th><th>中心城市</th><th>核心推进</th><th>年代</th></tr></thead><tbody>' +
             "".join(f'<tr><td><a href="{h}"><b>{a}</b></a></td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, c, d, e, f, h in [
                 ("🔥 耶路撒冷", "1–7", "耶路撒冷", "圣灵降临、教会诞生、司提反殉道", "30–34", "jerusalem.html"),
                 ("🌊 犹太与撒马利亚", "8–12", "撒马利亚、凯撒利亚、安提阿", "扫罗归信、哥尼流与外邦人归主", "34–44", "samaria.html"),
                 ("⛵ 宣教旅行", "13–19", "安提阿 → 小亚细亚 → 欧洲 → 以弗所", "三次宣教旅程与耶路撒冷会议", "46–57", "missions.html"),
                 ("⛓️ 往罗马", "20–28", "耶路撒冷 → 凯撒利亚 → 罗马", "五次辩护、船难与罗马放胆传道", "57–62", "rome.html"),
             ]) + '</tbody></table></div>')

    b.append('<h2 id="i2">二、二十八章全览</h2>' + mmap_chapters(chs))
    b.append('<div class="bgrid">' + "".join(
        f'<a class="bk glass reveal" href="{SEC[c["sec"]][2]}#c{c["no"]}" style="--gc:{SEC[c["sec"]][1]}"><span class="bi">{c["ic"]}</span><b>{c["no"]} · {c["t"]}</b><small>{c["kw"]}</small></a>'
        for c in chs) + '</div>')
    b.append('<div class="glegend">' + "".join(f'<span style="--gc:{c}">{n}</span>' for n, c, _ in SEC.values()) + '</div>')

    b.append('<h2 id="i3">三、全书思维导图</h2>' + mindtree("🔥 使徒行传 28 章", chs))

    b.append('<h2 id="i4">四、六个进展报告：道的兴旺</h2>')
    b.append('<div class="tbl"><table><thead><tr><th>经文</th><th>地理范围</th><th>总结句</th><th>段落</th></tr></thead><tbody>' +
             "".join(f'<tr><td><b class="key">徒{r}</b></td><td>{pl}</td><td>{md("{{徒"+r+"}}")}</td><td>{rg}</td></tr>' for r, pl, t, rg in PR) +
             '</tbody></table></div>')
    b.append('<div class="vlinks-bar"><a href="intro.html#n4">导论 · 进展报告图示 →</a><a href="history.html#h1b">时间与地图 · 八次进展动画 →</a><a href="doctrine.html">十五个改革宗专题 →</a><a href="sources.html">导航说明与来源 →</a></div>')
    return "".join(b)

def sources(stats):
    """v5.0 末页：承接原首页的学习路线、颜色标记图例与阅读说明，以及来源校验与版本记录。"""
    S = [
        ("信经与信条（逐字引用来源）", [
            ("CCI 使徒信经", CREEDS["apostles"]["url"]),
            ("CCI 尼西亚信经", CREEDS["nicene"]["url"]),
            ("CCI 亚他那修信经", CREEDS["athanasian"]["url"]),
            ("CCI 海德堡要理问答", "https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism"),
            ("CCI 比利时信条", "https://ccifellowship.org/books/book-of-praise/confessions/the-belgic-confession"),
            ("CCI 多特信经", "https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort"),
        ]),
        ("经文与地图", [
            ("和合本修订版（RCUV 2010，简体）：信望爱站 bible.fhl.net JSON API", "https://bible.fhl.net/"),
            ("Natural Earth 地图数据（公有领域）", "https://www.naturalearthdata.com/"),
            ("Leaflet（自托管，BSD-2-Clause）", "https://leafletjs.com/"),
            ("OpenStreetMap 图块", "https://www.openstreetmap.org/copyright"),
            ("Esri World Imagery / Topo / Street 图块", "https://www.esri.com/"),
            ("OpenTopoMap（CC-BY-SA）", "https://opentopomap.org/"),
            ("维基共享资源（自由许可影像）", "https://commons.wikimedia.org/"),
        ]),
        ("欧陆改革宗与神学院参考（延伸阅读）", [
            ("洛杉矶改革宗·恩约教会 ccreformed.org", "https://www.ccreformed.org/"),
            ("改革宗初学者 reformedbeginner.net", "https://reformedbeginner.net/"),
            ("加拿大改革宗教会 CanRC", "https://canrc.org/"),
            ("北美联合改革宗教会 URCNA", "https://www.urcna.org/"),
            ("传承改革宗教会 HRC", "https://heritagereformed.com/"),
            ("基督教改革宗教会 PRCA", "https://prca.org/"),
            ("正统长老会 OPC", "https://opc.org/"),
            ("Mid-America Reformed Seminary", "https://www.midamerica.edu/"),
            ("Canadian Reformed Theological Seminary", "https://canadianreformedseminary.ca/"),
            ("Puritan Reformed Theological Seminary", "https://prts.edu/"),
            ("Westminster Theological Seminary", "https://www.wts.edu/"),
        ]),
        ("威斯敏斯特标准（比较用）", [
            ("RTF-USA 简体中文译本（贾少彬 译）", "https://rtf-usa.org/"),
        ]),
    ]
    b = []
    b.append('<h2 id="s0">一、学习路线与阅读导航</h2>')
    b.append('<div class="card glass"><p>' + md(
        "使徒行传是**教会历史的第一章**：复活升天的基督藉着圣灵与圣道，把福音从耶路撒冷带到罗马。建议按以下路线研读：先从首页把握 1:8 同心圆与 28 章全景，再按四段逐章深读，结合导论、时间地图与地理文化，最后以主线专题、十五个改革宗专题、三大信经与记忆自测收拢。"
    ) + '</p></div>')
    b.append('<div class="flow">' + "".join(
        f'<a class="fstep" href="{h}"><span class="n">{k+1}</span>{t}</a>' + ('<i class="farr">➜</i>' if k < 8 else '')
        for k, (h, t) in enumerate([
            ("index.html", "使徒行传：28 章全览与 1:8 同心圆"),
            ("jerusalem.html", "逐章深读（四段 28 章）"),
            ("intro.html", "导论：作者、目的、讲道、文本鉴別"),
            ("history.html", "时间线、进展报告与总地图"),
            ("culture.html", "行省、道路、城市、离散与宗教"),
            ("bible.html", "整本圣经与圣约位置"),
            ("threads.html", "主线、保罗宣教策略与书信桥梁"),
            ("doctrine.html", "十五个改革宗专题与信条对照"),
            ("creeds.html", "三大信经与记忆自测"),
        ])) + '</div>')

    b.append('<h2 id="s0b">二、颜色与标记图例</h2><div class="tbl"><table><tbody>'
             '<tr><td><b class="key">金色粗体</b></td><td>重点：必须掌握的核心事件、教义与钥句</td></tr>'
             '<tr><td><span class="hard">珊瑚红底＋波浪线</span></td><td>难点：历来争议或容易误解之处（附改革宗解答）</td></tr>'
             '<tr><td><span class="cov">紫色实线下划线</span></td><td>圣约神学：恩典之约、应许、记号与印证</td></tr>'
             '<tr><td><span class="term">青色虚线</span></td><td>术语与历史名词</td></tr>'
             '<tr><td><mark class="hl">底纹必记</mark></td><td>需要记牢的短语或结论</td></tr>'
             '<tr><td><span class="mk-u">金色实线</span> · <span class="mk-d">蓝色虚线</span> · <span class="mk-w">波浪易错</span></td><td>三种下划线：强调、提示、易错</td></tr>'
             '<tr><td>⭐⚠️📖💬🌱🧠 色块</td><td>重点框、难点框、教义框、讨论题、应用框、记忆钩</td></tr>'
             '<tr><td>📖 徒1:8</td><td>经文出处，首次点按弹出<b>和合本修订版（RCUV 2010）</b>，再次点按收起</td></tr>'
             '<tr><td>📘📗📕📙</td><td>海德堡要理问答 · 比利时信条 · 多特信经（CCI 中译，逐字）· 威斯敏斯特标准（比较用）</td></tr></tbody></table></div>')

    b.append('<h2 id="s1">三、资料来源</h2>' + mmap_sources())
    for k, (t, L) in enumerate(S):
        b.append(f'<h3 id="s1-{k}">{t}</h3><ul class="src">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in L) + '</ul>')

    b.append('<h2 id="s2">四、校验结果（构建时自动生成）</h2><div class="tbl"><table><tbody>' + "".join(f'<tr><td><b>{k}</b></td><td>{v}</td></tr>' for k, v in stats) + '</tbody></table></div>')

    b.append('<h2 id="s3">五、说明与局限</h2><ul class="src"><li>信条引文逐字取自 ccifellowship.org 的中文译本；其他译本措辞可能不同。</li><li>年代多为近似值（保守学者常见观点），学界有其他看法。</li><li>地图路线为依据使徒行传地名连成的示意线，不代表精确的古代道路。在线底图来自第三方图块服务，网络不稳时会自动切换；示意图始终离线可用。</li><li>讲解、口诀与图表为本站学习整理，不是任何教会的正式文件；权威在圣经，其次在教会公认的信条。</li><li>经文采用和合本修订版（RCUV 2010）；关于 徒8:37、徒15:34 的古卷异文与西方文本说明，见 <a href="intro.html#n8">导论 · 文本鉴別与西方文本</a>。</li><li>“🔊 朗读”使用浏览器内置语音合成，音色因设备而异。</li></ul>')

    b.append("""<h2 id="s4">六、版本记录</h2><div class="tbl"><table><thead><tr><th>版本</th><th>日期（台北时间）</th><th>说明与当时链接</th></tr></thead><tbody>
<tr><td>v1.0.0</td><td>2026-10-31</td><td>首次发布：28 章深读、圣约、导论、时间线与离线示意图、十二专题、三大信经与三项联合信条、记忆自测。标签 <code>v1.0.0-20261031</code>。</td></tr>
<tr><td>v2.0.0</td><td>2026-11-14</td><td>地图对（离线概念图＋多源实景图与自动回退）、新「地理·历史·文化」专页、笔记标记与标注框强化。标签 <code>v2.0.0-20261114</code>。</td></tr>
<tr><td>v3.0.0</td><td>2026-11-14</td><td>三级可折叠目录、横向拖拽调宽、滚动高亮当前节；原生滚动、预取与视图过渡。标签 <code>v3.0.0-20261114</code>。</td></tr>
<tr><td>v3.1.0</td><td>2026-11-14</td><td>新增专题地图与可播放/暂停/拖动的路线与示意图动画、讲章剖析与难点补强。标签 <code>v3.1.0-20261114</code>。</td></tr>
<tr><td>v4.0.0</td><td>2026-11-29</td><td>经文出处弹出和合本修订版（RCUV 2010，离线打包）；来源与说明移至页底；主线专题；四套主题与右下角工具坞；目录横栏。标签 <code>v4.0.0-20261129</code>。</td></tr>
<tr><td>v4.1.0</td><td>2026-11-29</td><td>问答 Q/A 徽章、目录一级序号、分段标题完整换行、导航「撒马利亚」、四套主题微调。标签 <code>v4.1.0-20261129</code>。</td></tr>
<tr><td>v4.2.0</td><td>2026-11-29</td><td>各模块图标记忆地图（17 幅五模式切换与默记自测）。标签 <code>v4.2.0-20261129</code>。</td></tr>
<tr><td>v4.3.0</td><td>2026-12-25</td><td>28 章讨论题与参考解析、7 章难点补齐、28 章分层应用、文本鉴別与西方文本、保罗宣教策略、4 张新增信息图、手机端可视化可读性与目录横栏/抽屉聚焦修复。标签 <code>v4.3.0-20261225</code>。</td></tr>
<tr><td>v5.0.0</td><td>2026-12-26</td><td>参考整本圣经站重构分组圆圈序号导航（①–⑤ + 1.1 子页编号）与「展开到 1级/2级/3级/全部」统一目录树；首页精简标题为「使徒行传」并直入核心经文内容，原导航说明移至末页；全站清理正文冗余括号注释并将图例与说明统一沉底；新增三大欧陆改革宗高价值专题与三张主题自适应 SVG 图示；全面优化四套主题对比度、卡片排版层级与无感丝滑滚动性能。标签 <code>v5.0.0-20261226</code>。</td></tr>
</tbody></table></div>""")
    return "".join(b)
