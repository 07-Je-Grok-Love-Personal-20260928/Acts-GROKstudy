# -*- coding: utf-8 -*-
from common import md, esc, cq, verse_card, VER, DATE, CREEDS, callout
from chap import SEC, mindtree
from mmap_ui import mmap_chapters, mmap_sources
def index(chs):
    b=['<div class="intro2 glass reveal"><p>'+md("使徒行传是**教会历史的第一章**：复活升天的基督藉着圣灵与圣道，把福音从耶路撒冷带到罗马。本站先从**整本圣经与圣约**看它的位置，再看**导论结构**与**时间、故事、地图、文化**，然后逐章深读 28 章（故事线、真实背景、前因后果、圣经神学、==圣约神学==、!!难点!!、信条对照、应用），最后用**改革宗专题**、**三大信经**与**记忆自测**把它们收拢。")+'</p></div>']
    b.append('<h2 id="i1">📚 28 章一览</h2>'+mmap_chapters(chs))
    b.append('<div class="bgrid">'+"".join(f'<a class="bk glass reveal" href="{SEC[c["sec"]][2]}#c{c["no"]}" style="--gc:{SEC[c["sec"]][1]}"><span class="bi">{c["ic"]}</span><b>{c["no"]} · {c["t"]}</b><small>{c["kw"]}</small></a>' for c in chs)+'</div>')
    b.append('<div class="glegend">'+"".join(f'<span style="--gc:{c}">{n}</span>' for n,c,_ in SEC.values())+'</div>')
    b.append('<h2 id="i2">🧭 学习路线</h2><div class="flow">'+"".join(f'<a class="fstep" href="{h}"><span class="n">{k+1}</span>{t}</a>'+('<i class="farr">➜</i>' if k<8 else '') for k,(h,t) in enumerate([("bible.html","整本圣经与圣约：先看全景"),("intro.html","导论：作者、目的、结构、讲道"),("history.html","时间线、故事线、总地图"),("culture.html","行省、道路、城市、离散与宗教"),("jerusalem.html","逐章深读（四段 28 章）"),("threads.html","主线专题：圣灵、职分、祷告、信条索引"),("doctrine.html","十二个改革宗专题 · 信条对照"),("creeds.html","三大信经背诵与比较"),("memory.html","口诀、记忆卡、小考")]))+'</div>')
    b.append('<h2 id="i3">🌳 全书思维导图</h2>'+mindtree("🔥 使徒行传 28 章",chs))
    b.append('<h2 id="i4">✨ 一节总纲</h2>'+verse_card("徒1:8")+'<p class="note">全书照这节经文展开：圣灵降临（2 章）→ 耶路撒冷（1–7）→ 犹太与撒马利亚（8–12）→ 直到地极（13–28）。</p>')
    b.append('<h2 id="i5">🎨 颜色与标记</h2><div class="tbl"><table><tbody>'
             '<tr><td><b class="key">金色粗体</b></td><td>重点：必须掌握的核心事件、教义与钥句</td></tr>'
             '<tr><td><span class="hard">珊瑚红底＋波浪线</span></td><td>难点：历来争议或容易误解之处（附改革宗解答）</td></tr>'
             '<tr><td><span class="cov">紫色实线下划线</span></td><td>圣约神学：恩典之约、应许、记号与印证</td></tr>'
             '<tr><td><span class="term">青色虚线</span></td><td>术语与历史名词</td></tr>'
             '<tr><td><mark class="hl">底纹必记</mark></td><td>需要记牢的短语或结论</td></tr>'
             '<tr><td><span class="mk-u">金色实线</span> · <span class="mk-d">蓝色虚线</span> · <span class="mk-w">波浪易错</span></td><td>三种下划线：强调、提示、易错</td></tr>'
             '<tr><td>⭐⚠️📖🌱🧠 色块</td><td>重点框、难点框、教义框、应用框、记忆钩</td></tr>'
             '<tr><td>📖 徒1:8</td><td>经文出处，点按弹出<b>和合本修订版（RCUV 2010）</b></td></tr>'
             '<tr><td>📘📗📕📙</td><td>海德堡要理问答 · 比利时信条 · 多特信经（CCI 中译，逐字）· 威斯敏斯特标准（比较用）</td></tr></tbody></table></div>')
    b.append(callout("key","怎么读这站","先走「整本圣经与圣约」，再看导论与时间地图，然后用「地理·历史·文化」把行省和大道放进脑子里，再逐章读。信条引文是逐字的原文，不是解说。"))
    return "".join(b)
def sources(stats):
    S=[("信经与信条（逐字引用来源）",[("CCI 使徒信经",CREEDS["apostles"]["url"]),("CCI 尼西亚信经",CREEDS["nicene"]["url"]),("CCI 亚他那修信经",CREEDS["athanasian"]["url"]),("CCI 海德堡要理问答","https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism"),("CCI 比利时信条","https://ccifellowship.org/books/book-of-praise/confessions/the-belgic-confession"),("CCI 多特信经","https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort")]),
       ("经文与地图",[("和合本修订版（RCUV 2010，简体）：信望爱站 bible.fhl.net JSON API（version=rcuv）","https://bible.fhl.net/"),("Natural Earth 地图数据（公有领域）","https://www.naturalearthdata.com/"),("Leaflet（自托管，BSD-2-Clause）","https://leafletjs.com/"),("OpenStreetMap 图块","https://www.openstreetmap.org/copyright"),("Esri World Imagery / Topo / Street 图块","https://www.esri.com/"),("OpenTopoMap（CC-BY-SA）","https://opentopomap.org/"),("维基共享资源（自由许可影像，若页面引用）","https://commons.wikimedia.org/")]),
       ("改革宗参考（未直接引用原文，仅供延伸）",[("ccreformed.org","https://www.ccreformed.org/"),("reformedbeginner.net","https://reformedbeginner.net/"),("加拿大改革宗教会 CanRC","https://canrc.org/"),("北美联合改革宗教会 URCNA","https://www.urcna.org/"),("传承改革宗教会 HRC","https://heritagereformed.com/"),("基督教改革宗教会 PRCA","https://prca.org/"),("正统长老会 OPC","https://opc.org/"),("Mid-America Reformed Seminary","https://www.midamerica.edu/"),("Canadian Reformed Theological Seminary","https://crts.ca/"),("Puritan Reformed Theological Seminary","https://prts.edu/"),("Westminster Theological Seminary（Gaffin 等）","https://www.wts.edu/")]),
       ("威斯敏斯特标准（比较用）",[("RTF-USA 简体中文译本（贾少彬 译），本站引文取自其数据","https://rtf-usa.org/")])]
    b=['<h2 id="s1">🔖 来源</h2>'+mmap_sources()]
    for k,(t,L) in enumerate(S): b.append(f'<h3 id="s1-{k}">{t}</h3><ul class="src">'+"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n,u in L)+'</ul>')
    b.append('<h2 id="s2">✅ 校验结果（构建时自动生成）</h2><div class="tbl"><table><tbody>'+"".join(f'<tr><td><b>{k}</b></td><td>{v}</td></tr>' for k,v in stats)+'</tbody></table></div>')
    b.append('<h2 id="s3">⚠️ 说明与局限</h2><ul class="src"><li>信条引文逐字取自 ccifellowship.org 的中文译本；其他译本措辞可能不同。</li><li>年代多为近似值（保守学者常见观点），学界有其他看法。</li><li>地图路线为依据使徒行传地名连成的示意线，不代表精确的古代道路。在线底图来自第三方图块服务，网络不稳时会自动切换；示意图始终离线可用。</li><li>讲解、口诀与图表为本站学习整理，不是任何教会的正式文件；权威在圣经，其次在教会公认的信条。</li><li>经文采用和合本修订版（RCUV 2010）；关于 徒8:37、徒15:34 的古卷异文与西方文本说明，见 <a href="intro.html#n8">导论 · 文本鉴別与西方文本</a>。</li><li>“🔊 朗读”使用浏览器内置语音合成（Web Speech API），音色因设备而异。</li></ul>')
    b.append("""<h2 id="s4">🗂️ 版本</h2><div class="tbl"><table><thead><tr><th>版本</th><th>日期（台北时间）</th><th>说明与当时链接</th></tr></thead><tbody>
<tr><td>v1.0.0</td><td>2026-10-31</td><td>首次发布：28 章深读、圣约、导论、时间线与离线示意图、十二专题、三大信经与三项联合信条、记忆自测。仓库标记 <code>v1.0.0-20261031</code> 可随时恢复。当时镜像：<a href="https://07-je-grok-love-personal-20260928.github.io/Acts-GROKstudy/">GitHub Pages</a> · <a href="https://acts-20261031-v1-grokstudy.surge.sh">surge v1</a> · <a href="https://acts-20261031-v1-grokstudy.netlify.app">Netlify v1</a></td></tr>
<tr><td>v2.0.0</td><td>2026-11-14</td><td>地图对（离线概念图＋多源实景图与自动回退）、新「地理·历史·文化」专页、笔记标记与标注框强化、滚动与渲染性能。标签 <code>v2.0.0-20261114</code>。镜像仍保留：<a href="https://acts-20261114-v2-grokstudy.surge.sh">surge v2</a> · <a href="https://acts-20261114-v2-grokstudy.netlify.app">Netlify v2</a>。</td></tr>
<tr><td>v3.0.0</td><td>2026-11-14</td><td>三级可折叠目录（一级中文序号）、横向拖拽调宽（记忆宽度、双击复位）、滚动高亮当前节；去掉滚动层毛玻璃与默认 Lenis，改用原生滚动、预取与视图过渡。标签 <code>v3.0.0-20261114</code>。镜像仍保留：见 README。</td></tr>
<tr><td>v3.1.0</td><td>2026-11-14</td><td>新增专题地图（五旬节万邦、腓利、扫罗、彼得、安提阿分散、三次旅行编号站、受审路线、船难与风向、厄纳齐亚/亚比亚大道、亚细亚七教会、圣城平面）；可播放/暂停/拖动的路线与示意图动画、进展报告柱状图、时间线回放、会议与受审流程、船难六幕；逐章讲章剖析与难点补强。标签 <code>v3.1.0-20261114</code>。镜像仍保留：见 README。</td></tr>
<tr><td>v4.0.0</td><td>2026-11-29</td><td>经文出处弹出和合本修订版（RCUV 2010，离线打包）；来源与说明移至页底；主线专题（圣灵、职分、祷告、受苦、信条索引、人物、文学模式、行传到书信）；新地图与动画；四套主题与右下角工具坞；目录横栏与当前枝移顶。标签 <code>v4.0.0-20261129</code>。当前镜像见 README。</td></tr>
<tr><td>v4.1.0</td><td>2026-11-29</td><td>按站内阅读偏好逐项核对并补齐：问答 Q/A 徽章、目录一级「一、」序号、记忆段标题完整换行、导航「撒马利亚」、主题对照 X／Facebook 观感、图标按钮补 tooltip。标签 <code>v4.1.0-20261129</code>。当前镜像见 README。</td></tr>
<tr><td>v4.2.0</td><td>2026-11-29</td><td>各模块图标记忆地图：五种看法（一屏图块、完整标题、结构分段、圣约脉络、关键词谱）可切换；默记自测；图块入场与脉络动画。标签 <code>v4.2.0-20261129</code>。当前镜像见 README。</td></tr>
<tr><td>v4.3.0</td><td>2026-12-25</td><td>全面优化：28 章讨论题与参考解析（默认收起、Q/A 徽章）、补齐 7 章难点问答、28 章分层应用（个人/教会/宣教）、文本鉴別与西方文本专节、保罗宣教策略模块、四张新增信息图、手机端示意图与进展报告可读性重构、目录横栏自动居中与不遮挡、手机抽屉聚焦当前章、表格滑动提示与对比度提升。标签 <code>v4.3.0-20261225</code>。当前镜像见 README。</td></tr>

</tbody></table></div>""")
    return "".join(b)
