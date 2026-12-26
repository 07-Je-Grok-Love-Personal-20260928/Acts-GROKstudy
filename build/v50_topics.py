# -*- coding: utf-8 -*-
"""v5.0 新增三大欧陆改革宗高价值专题与主题自适应 SVG 信息图。"""
from common import md, cq, wq

def _fig(svg, caption, hint="← 左右滑动查看完整图示 →", minw=760):
    return (
        f'<figure class="glass reveal gwrap v43fig">'
        f'<p class="maphint scroll-hint">{hint}</p>'
        f'<div class="svgscroll" style="--svw:{minw}px">{svg}</div>'
        f'<figcaption>{caption}</figcaption></figure>'
    )

def spirit_rh_svg():
    """专题十三图示：救赎历史一次性里程碑 vs 今日圣道与圣灵常规护理。"""
    W, H = 940, 320
    s = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="圣灵在使徒行传中的救赎历史一次性里程碑与今日常规护理对照图">
  <text x="470" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="currentColor">救赎历史的一次性跨越（上） × 今日教会的常规蒙恩之道（下）</text>
  <!-- Upper band: Once-for-all redemptive-historical milestones -->
  <rect x="20" y="46" width="900" height="118" rx="14" fill="var(--sgold)" fill-opacity=".09" stroke="var(--sgold)" stroke-width="1.8"/>
  <text x="38" y="70" font-size="14" font-weight="800" fill="var(--sgold)">▲ 救赎历史一次性里程碑（不再重演 · 标记福音跨越四道边界）</text>
  <g>
    <rect x="38" y="84" width="196" height="64" rx="10" fill="var(--sgold)" fill-opacity=".16" stroke="var(--sgold)" stroke-width="1.5"/>
    <text x="136" y="109" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">① 五旬节 · 徒2</text>
    <text x="136" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">耶路撒冷 · 犹太教会诞生</text>
  </g>
  <g>
    <rect x="260" y="84" width="196" height="64" rx="10" fill="var(--sgrn)" fill-opacity=".16" stroke="var(--sgrn)" stroke-width="1.5"/>
    <text x="358" y="109" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">② 撒马利亚 · 徒8</text>
    <text x="358" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">使徒按手 · 消除南北分裂</text>
  </g>
  <g>
    <rect x="482" y="84" width="196" height="64" rx="10" fill="var(--sblue)" fill-opacity=".16" stroke="var(--sblue)" stroke-width="1.5"/>
    <text x="580" y="109" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">③ 哥尼流家 · 徒10</text>
    <text x="580" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">外邦人五旬节 · 隔墙拆毁</text>
  </g>
  <g>
    <rect x="704" y="84" width="198" height="64" rx="10" fill="var(--spink)" fill-opacity=".16" stroke="var(--spink)" stroke-width="1.5"/>
    <text x="803" y="109" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">④ 以弗所 · 徒19</text>
    <text x="803" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">约翰门徒归入基督新约</text>
  </g>
  <!-- Arrows -->
  <text x="247" y="122" text-anchor="middle" font-size="16" font-weight="800" fill="var(--sgold)">➜</text>
  <text x="469" y="122" text-anchor="middle" font-size="16" font-weight="800" fill="var(--sgrn)">➜</text>
  <text x="691" y="122" text-anchor="middle" font-size="16" font-weight="800" fill="var(--sblue)">➜</text>
  <!-- Lower band: Ordinary ongoing ministry -->
  <rect x="20" y="182" width="900" height="120" rx="14" fill="var(--sblue)" fill-opacity=".09" stroke="var(--sblue)" stroke-width="1.8"/>
  <text x="38" y="206" font-size="14" font-weight="800" fill="var(--sblue)">▼ 今日教会的常规蒙恩之道（持续有效 · 圣灵与圣道永不分离）</text>
  <g>
    <rect x="38" y="220" width="272" height="66" rx="10" fill="currentColor" fill-opacity=".06" stroke="var(--sblue)" stroke-width="1.3"/>
    <text x="174" y="245" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">📖 圣灵藉讲道使人重生</text>
    <text x="174" y="268" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">徒10:44 · 徒16:14 · 信主即领受圣灵</text>
  </g>
  <g>
    <rect x="334" y="220" width="272" height="66" rx="10" fill="currentColor" fill-opacity=".06" stroke="var(--sgrn)" stroke-width="1.3"/>
    <text x="470" y="245" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">💧 圣礼印证并坚固真信心</text>
    <text x="470" y="268" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">洗礼与擘饼 · 海德堡问答 65–66</text>
  </g>
  <g>
    <rect x="630" y="220" width="272" height="66" rx="10" fill="currentColor" fill-opacity=".06" stroke="var(--spurp)" stroke-width="1.3"/>
    <text x="766" y="245" text-anchor="middle" font-size="14" font-weight="800" fill="currentColor">🌱 结出成圣与顺服的果子</text>
    <text x="766" y="268" text-anchor="middle" font-size="12.5" fill="currentColor" opacity=".88">不以神迹奇观为确据，以爱与悔改为凭</text>
  </g>
</svg>'''
    return _fig(s, "五旬节与随后的三次圣灵降临是福音跨越地理与族群边界的一次性历史事件；今天圣灵藉着纯正的讲道与圣礼在所有真信徒心中持续作工。", minw=800)

def polity_sacraments_svg():
    """专题十四图示：使徒行传有形教会治理、职分与圣礼架构图。"""
    W, H = 920, 310
    s = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="使徒行传有形教会治理职分与圣礼架构图">
  <text x="460" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="currentColor">基督为元首的有形教会秩序：职分、圣礼与会议治理</text>
  <!-- Top: Christ -->
  <rect x="300" y="44" width="320" height="46" rx="12" fill="var(--sgold)" fill-opacity=".22" stroke="var(--sgold)" stroke-width="2"/>
  <text x="460" y="72" text-anchor="middle" font-size="15.5" font-weight="800" fill="currentColor">👑 升天坐王的基督（教会唯一元首）</text>
  <line x1="460" y1="90" x2="460" y2="112" stroke="var(--sgold)" stroke-width="2"/>
  <line x1="160" y1="112" x2="760" y2="112" stroke="var(--sgold)" stroke-width="1.8"/>
  <line x1="160" y1="112" x2="160" y2="128" stroke="var(--sgold)" stroke-width="1.8"/>
  <line x1="460" y1="112" x2="460" y2="128" stroke="var(--sgold)" stroke-width="1.8"/>
  <line x1="760" y1="112" x2="760" y2="128" stroke="var(--sgold)" stroke-width="1.8"/>
  <!-- 3 Offices -->
  <rect x="24" y="128" width="272" height="82" rx="12" fill="var(--sblue)" fill-opacity=".13" stroke="var(--sblue)" stroke-width="1.8"/>
  <text x="160" y="153" text-anchor="middle" font-size="15" font-weight="800" fill="var(--sblue)">📖 圣道牧师（传道与圣礼）</text>
  <text x="160" y="176" text-anchor="middle" font-size="12.5" fill="currentColor">承继使徒所立圣经根基（徒6:4）</text>
  <text x="160" y="196" text-anchor="middle" font-size="12" fill="currentColor" opacity=".84">专心祈祷传道 · 按正意施行圣礼</text>

  <rect x="324" y="128" width="272" height="82" rx="12" fill="var(--sgrn)" fill-opacity=".13" stroke="var(--sgrn)" stroke-width="1.8"/>
  <text x="460" y="153" text-anchor="middle" font-size="15" font-weight="800" fill="var(--sgrn)">🛡️ 治理长老（牧养与监督）</text>
  <text x="460" y="176" text-anchor="middle" font-size="12.5" fill="currentColor">各城复数选立（徒14:23；20:28）</text>
  <text x="460" y="196" text-anchor="middle" font-size="12" fill="currentColor" opacity=".84">防备豺狼 · 执行合乎圣经的纪律</text>

  <rect x="624" y="128" width="272" height="82" rx="12" fill="var(--spurp)" fill-opacity=".13" stroke="var(--spurp)" stroke-width="1.8"/>
  <text x="760" y="153" text-anchor="middle" font-size="15" font-weight="800" fill="var(--spurp)">🤲 怜悯执事（慈惠与供给）</text>
  <text x="760" y="176" text-anchor="middle" font-size="12.5" fill="currentColor">教会选出、使徒按手（徒6:1-6）</text>
  <text x="760" y="196" text-anchor="middle" font-size="12" fill="currentColor" opacity=".84">顾念寡妇与穷人 · 显明基督怜悯</text>

  <!-- Bottom: Sacraments + Synod -->
  <rect x="24" y="228" width="424" height="66" rx="12" fill="var(--steal)" fill-opacity=".12" stroke="var(--steal)" stroke-width="1.6"/>
  <text x="236" y="253" text-anchor="middle" font-size="14.5" font-weight="800" fill="var(--steal)">💧 圣约圣礼：洗礼（含信徒全家）与主日擘饼</text>
  <text x="236" y="276" text-anchor="middle" font-size="12.5" fill="currentColor">徒2:38-42 · 徒16:15,33 · 徒20:7（恩典之约的外在印证）</text>

  <rect x="472" y="228" width="424" height="66" rx="12" fill="var(--spink)" fill-opacity=".12" stroke="var(--spink)" stroke-width="1.6"/>
  <text x="684" y="253" text-anchor="middle" font-size="14.5" font-weight="800" fill="var(--spink)">⚖️ 议会联结：耶路撒冷会议模式（徒15）</text>
  <text x="684" y="276" text-anchor="middle" font-size="12.5" fill="currentColor">众教会代表共同查考圣经 · 决议具普世牧养约束力</text>
</svg>'''
    return _fig(s, "改革宗教会体制（牧师、长老、执事三职分与堂会—区会—大会联结）直接扎根于使徒行传所启示的教会治理原则。", minw=780)

def church_state_svg():
    """专题十五图示：罗马帝国律法、政教关系与受苦见证分辨图。"""
    W, H = 920, 290
    s = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="使徒行传政教关系与受苦见证分辨流程图">
  <text x="460" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="currentColor">基督徒与世俗政权：比利时信条第 36 条在使徒行传中的实践</text>
  <!-- Left root -->
  <rect x="24" y="96" width="230" height="96" rx="14" fill="var(--sgold)" fill-opacity=".16" stroke="var(--sgold)" stroke-width="2"/>
  <text x="139" y="128" text-anchor="middle" font-size="15" font-weight="800" fill="currentColor">🏛️ 神设立地上官长</text>
  <text x="139" y="152" text-anchor="middle" font-size="12.5" fill="currentColor">维护秩序 · 刑罚作恶</text>
  <text x="139" y="174" text-anchor="middle" font-size="12" fill="currentColor" opacity=".82">徒18:14-16 · 徒23:5</text>

  <!-- Branches -->
  <line x1="254" y1="124" x2="318" y2="90" stroke="var(--sgrn)" stroke-width="2.4"/>
  <line x1="254" y1="164" x2="318" y2="206" stroke="var(--spink)" stroke-width="2.4"/>

  <!-- Upper branch: Obey & lawful rights -->
  <rect x="318" y="48" width="578" height="92" rx="14" fill="var(--sgrn)" fill-opacity=".12" stroke="var(--sgrn)" stroke-width="1.8"/>
  <text x="338" y="76" font-size="15" font-weight="800" fill="var(--sgrn)">✅ 凡不违背圣经之事：诚实顺服，并合法运用公民权利</text>
  <text x="338" y="102" font-size="13" fill="currentColor">• 纳税、尊重官长职分（保罗向大祭司道歉，徒23:5）</text>
  <text x="338" y="124" font-size="13" fill="currentColor">• 善用正当法律程序保护福音见证（申明公民权、上诉凯撒，徒16:37；22:25；25:11）</text>

  <!-- Lower branch: Obey God rather than men -->
  <rect x="318" y="160" width="578" height="106" rx="14" fill="var(--spink)" fill-opacity=".12" stroke="var(--spink)" stroke-width="1.8"/>
  <text x="338" y="188" font-size="15" font-weight="800" fill="var(--spink)">✝️ 若人命直接禁止敬拜、传道或强迫犯罪：「顺从神，不顺从人」</text>
  <text x="338" y="214" font-size="13" fill="currentColor">• 柔和而坚定持守真道，不用暴力反抗（徒4:19-20；5:29）</text>
  <text x="338" y="236" font-size="13" fill="currentColor">• 甘心承担锁链与羞辱，以清白良心在君王与巡抚前见证复活之主（徒5:41；24:16；26:29）</text>
  <text x="338" y="256" font-size="12" fill="currentColor" opacity=".84">终极确据：捆锁能限制使徒的脚步，却永不能捆绑神的道（徒28:31）。</text>
</svg>'''
    return _fig(s, "基督徒既不是无政府主义者，也不是国家主义者：在一切合乎圣经的事上作最诚实的公民，在唯独属于基督的主权上绝不妥协。", minw=780)

def render_extra_topics():
    """返回三大新增欧陆改革宗专题 HTML，追加于 doctrine.html。"""
    b = []

    # 专题十三
    b.append('<h2 id="d13">🔥 圣灵在使徒行传中的救赎历史工作与灵恩争议辨析</h2>')
    b.append('<div class="card glass"><p>' + md(
        '使徒行传常被称为「圣灵行传」，但若把书中的历史记载直接当作每位信徒必须复制的个人经验模板，就会落入「信主后再追求第二次圣灵洗」的灵恩派误区。欧陆改革宗以**救赎历史**为钥匙分辨全书：五旬节（{{徒2:1-4}}）、撒马利亚（{{徒8:14-17}}）、哥尼流家（{{徒10:44-48}}）与以弗所约翰门徒（{{徒19:1-7}}）四次圣灵浇灌，是复活基督按 {{徒1:8}} 推进国度、把不同群体一次接上新约教会的**历史里程碑**。'
    ) + '</p><p>' + md(
        '今天圣灵的常规工作从不脱离圣道：祂在人听见真道时开导人心（{{徒16:14}}），使一切真信徒在重生时一次受圣灵的洗、归入基督的身体（{{林前12:13}}），并借着主日讲道、圣礼与团契持续结出悔改、忍耐与喜乐的果子。'
    ) + '</p><p class="refs">📖 主要经文：徒1:8；徒2:1-39；徒8:14-17；徒10:44-48；徒16:14；徒19:1-7；罗8:9；林前12:13</p></div>')
    b.append(spirit_rh_svg())
    b.append('<div class="confs">' + cq(("hc", 53)) + cq(("bc", 7, "我们相信，圣经中包含了神全部的旨意；我们也相信它对人得救所必须信的一切真理作了充分的教导。")) + '</div>')

    # 专题十四
    b.append('<h2 id="d14">⛪ 使徒行传中的教会治理、职分与圣礼</h2>')
    b.append('<div class="card glass"><p>' + md(
        '使徒行传不仅记述福音向外传开，也清楚呈现**有形教会的神圣秩序**。十二使徒是基督复活的目击见证人（{{徒1:21-22}}），其职分具有奠基性与一次性；随教会增长，主借着会众选举与使徒按手设立**执事**专责慈惠供给（{{徒6:1-6}}），使传道人专心祈祷传道；在宣教工场，保罗离开前必定在各教会选立复数**长老**牧养群羊（{{徒14:23}}；{{徒20:28}}）。遇到重大教义争议时，众教会借着**耶路撒冷会议**共同查考圣经、发出具有约束力的牧养公函（{{徒15:6-29}}）。'
    ) + '</p><p>' + md(
        '在圣礼方面，彼得在五旬节宣告「这应许是给你们和你们的儿女」（{{徒2:39}}），随后吕底亚全家、腓立比禁卒全家与基利司布全家相继归主受洗（{{徒16:15,31-33}}；{{徒18:8}}），显明恩典之约的家庭性延续；而教会在七日的第一日聚会擘饼（{{徒2:42}}；{{徒20:7}}），成为新约主日敬拜与圣餐的清晰见证。'
    ) + '</p><p class="refs">📖 主要经文：徒1:21-22；徒2:38-42；徒6:1-6；徒14:23；徒15:6-29；徒16:15,31-33；徒20:7,17-35</p></div>')
    b.append(polity_sacraments_svg())
    b.append('<div class="confs">' + cq(("bc", 30, "教会须有牧师传讲神的道，并执行圣礼；还须有长老和执事，他们要与牧师一同组成教会议会。")) + cq(("hc", 74)) + wq('wcf', 31, 3) + '</div>')

    # 专题十五
    b.append('<h2 id="d15">⚖️ 罗马帝国律法、政教关系与受苦见证</h2>')
    b.append('<div class="card glass"><p>' + md(
        '路加刻意记录多位罗马官长——塞浦路斯方伯士求保罗、亚该亚方伯迦流、千夫长吕西亚、巡抚非斯都与亚基帕王——一再证实基督徒没有犯叛乱或违背罗马法之罪（{{徒18:14-16}}；{{徒23:29}}；{{徒26:31-32}}）。保罗既尊重神所设立的官长职分（{{徒23:5}}），又在关键时刻合法运用罗马公民权与上诉凯撒的权利（{{徒16:37}}；{{徒22:25}}；{{徒25:11}}），显明基督徒应当作守法、诚实、为掌权者祷告的公民。'
    ) + '</p><p>' + md(
        '然而，当公会明令禁止使徒奉耶稣的名讲道时，彼得与众使徒柔和而坚定地宣告：「顺从神，不顺从人，是应当的」（{{徒4:19-20}}；{{徒5:29}}）。面对鞭打、殉道与锁链，初代教会不以暴力报复，反倒在受苦中以无亏良心向官长与列国见证复活的君王（{{徒5:41}}；{{徒24:16}}；{{徒28:30-31}}）。'
    ) + '</p><p class="refs">📖 主要经文：徒4:19-20；徒5:29,41；徒16:35-39；徒18:12-17；徒22:25-29；徒23:5；徒24:16；徒25:10-12；徒28:30-31</p></div>')
    b.append(church_state_svg())
    b.append('<div class="confs">' + cq(("bc", 36, "此外，每个人，无论他是什么身份、地位，处于何种境遇，都当顺服执政掌权的，向他们纳税，尊敬他们，并在不违反圣经的一切事上顺服他们。")) + cq(("hc", 27)) + '</div>')

    return "".join(b)
