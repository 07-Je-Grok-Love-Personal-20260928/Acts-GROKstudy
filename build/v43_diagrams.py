# -*- coding: utf-8 -*-
"""v4.3 新增四张高价值信息图：讲道结构对比、文本鉴別对比、保罗宣教策略流程图、行传×保罗书信合并总览时间轴。"""

def _wrap_scroll(svg, caption, hint="← 左右滑动示意图查看完整内容 →", minw=760):
    return (
        f'<figure class="glass reveal gwrap v43fig">'
        f'<p class="maphint scroll-hint">{hint}</p>'
        f'<div class="svgscroll" style="--svw:{minw}px">{svg}</div>'
        f'<figcaption>{caption}</figcaption></figure>'
    )

def speech_compare_svg():
    """图 1：使徒行传四类讲道结构对比图（intro.html）。"""
    cols = [
        ("var(--sgold)", "彼得布道讲章", "徒2 · 3 · 10", "犹太群众 / 哥尼流",
         ["① 旧约应许已应验", "② 你们钉死主耶稣", "③ 神叫祂从死复活", "④ 使徒是见证人", "⑤ 悔改·受洗·得圣灵"]),
        ("var(--sgrn)", "司提反护教长篇", "徒7:2-53", "大祭司与公会",
         ["① 回溯亚伯拉罕·约瑟", "② 摩西屡遭百姓弃绝", "③ 神不住人手所造殿", "④ 指控硬心抗拒圣灵", "⑤ 仰望站着的人子"]),
        ("var(--sblue)", "保罗宣教讲道", "徒13 · 14 · 17", "会堂 / 异教群众",
         ["① 按听众起点切入", "   会堂引旧约；外邦讲创造", "② 指向复活的基督", "③ 因信称义·离弃偶像", "④ 呼召悔改面对审判"]),
        ("var(--spink)", "保罗受审辩护", "徒22 · 24 · 26", "群众 / 巡抚 / 君王",
         ["① 澄清诬告·守无亏良心", "② 见证归信与天上异象", "③ 福音合乎律法与先知", "④ 核心争点：死人复活", "⑤ 盼望听众归向基督"]),
    ]
    W, H = 960, 355
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="使徒行传四类讲道结构对比图">']
    parts.append('<text x="480" y="28" text-anchor="middle" font-size="18" font-weight="800" fill="currentColor">四类讲道的结构对比：听众不同，核心福音（Kerygma）一致</text>')
    cw = 216
    for idx, (col, title, ref, aud, steps) in enumerate(cols):
        x = 22 + idx * 234
        parts.append(f'<rect x="{x}" y="46" width="{cw}" height="292" rx="14" fill="{col}" fill-opacity=".10" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<rect x="{x}" y="46" width="{cw}" height="62" rx="14" fill="{col}" fill-opacity=".22"/>')
        parts.append(f'<text x="{x+cw/2}" y="72" text-anchor="middle" font-size="17" font-weight="800" fill="currentColor">{title}</text>')
        parts.append(f'<text x="{x+cw/2}" y="95" text-anchor="middle" font-size="13" fill="currentColor" opacity=".85">{ref} · {aud}</text>')
        for j, st in enumerate(steps):
            sy = 132 + j * 40
            parts.append(f'<rect x="{x+10}" y="{sy-20}" width="{cw-20}" height="32" rx="8" fill="currentColor" fill-opacity=".06"/>')
            parts.append(f'<text x="{x+18}" y="{sy+1}" font-size="13.5" fill="currentColor">{st}</text>')
    parts.append('</svg>')
    return _wrap_scroll(
        "".join(parts),
        "四类讲道虽然面对截然不同的听众与场合，却共同指向复活升天的基督与悔改信靠的呼召。",
        hint="← 左右滑动查看四类讲道完整对比 →",
        minw=820,
    )

def textual_criticism_svg():
    """图 2：亚历山大文本 vs 西方文本（贝扎抄本）对比示意图（intro.html）。"""
    W, H = 920, 310
    s = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="使徒行传两大抄本传统对比：亚历山大文本与西方文本">
  <text x="460" y="28" text-anchor="middle" font-size="18" font-weight="800" fill="currentColor">使徒行传抄本传统对比：为何和合本修订版（RCUV）不收 8:37 与 15:34？</text>
  <!-- Left: Alexandrian -->
  <rect x="24" y="48" width="380" height="178" rx="14" fill="var(--sgrn)" fill-opacity=".11" stroke="var(--sgrn)" stroke-width="2"/>
  <text x="214" y="76" text-anchor="middle" font-size="17" font-weight="800" fill="var(--sgrn)">亚历山大文本（现代译本主据）</text>
  <text x="42" y="106" font-size="14" fill="currentColor">• 代表抄本：西奈抄本（ℵ）、梵蒂冈抄本（B）、P45/P74</text>
  <text x="42" y="132" font-size="14" fill="currentColor">• 篇幅特征：精炼紧凑，更接近最早可追溯的抄本形态</text>
  <text x="42" y="158" font-size="14" fill="currentColor">• 徒 8:37 / 15:34：最早抄本均无此二节，现代译本列脚注</text>
  <text x="42" y="184" font-size="14" fill="currentColor">• 中文对应：和合本修订版（RCUV 2010）依此标示节号</text>
  <text x="42" y="208" font-size="13" fill="currentColor" opacity=".8">（注：并非删减圣经，而是忠实呈现最早抄本原貌）</text>
  <!-- Center VS -->
  <circle cx="460" cy="136" r="28" fill="var(--sgold)" fill-opacity=".22" stroke="var(--sgold)" stroke-width="2"/>
  <text x="460" y="142" text-anchor="middle" font-size="16" font-weight="800" fill="currentColor">对比</text>
  <!-- Right: Western -->
  <rect x="516" y="48" width="380" height="178" rx="14" fill="var(--sblue)" fill-opacity=".11" stroke="var(--sblue)" stroke-width="2"/>
  <text x="706" y="76" text-anchor="middle" font-size="17" font-weight="800" fill="var(--sblue)">西方文本（篇幅约长 8%–10%）</text>
  <text x="534" y="106" font-size="14" fill="currentColor">• 代表抄本：贝扎抄本（Codex Bezae, D，5 世纪）</text>
  <text x="534" y="132" font-size="14" fill="currentColor">• 篇幅特征：增添背景细节、礼仪认信句与叙事过渡</text>
  <text x="534" y="158" font-size="14" fill="currentColor">• 徒 8:37：补充受洗认信（“我信耶稣基督是神的儿子”）</text>
  <text x="534" y="184" font-size="14" fill="currentColor">• 徒 15:34：补充西拉留在安提阿，以衔接 15:40 启程</text>
  <text x="534" y="208" font-size="13" fill="currentColor" opacity=".8">（部分异文经后期公认文本传入旧译本正文或括号）</text>
  <!-- Bottom Conclusion -->
  <rect x="24" y="242" width="872" height="54" rx="12" fill="var(--sgold)" fill-opacity=".14" stroke="var(--sgold)" stroke-width="1.8"/>
  <text x="460" y="266" text-anchor="middle" font-size="15" font-weight="800" fill="currentColor">改革宗结论（神护理保守圣经）：所有抄本异文均不改变任何一项核心教义</text>
  <text x="460" y="286" text-anchor="middle" font-size="13" fill="currentColor" opacity=".86">基督的神性、受洗归主与因信称义早已在整卷使徒行传与全本圣经中清清楚楚启示。</text>
</svg>'''
    return _wrap_scroll(
        s,
        "亚历山大文本与西方文本的差异主要在叙事细节与过渡句，丝毫不影响圣经的权威与核心福音真理。",
        hint="← 左右滑动查看两大抄本传统对比 →",
        minw=780,
    )

def mission_strategy_svg():
    """图 3：保罗宣教策略六环流程图（threads.html）。"""
    steps = [
        ("var(--sgold)", "① 城市中心", "锁定帝国交通枢纽", "安提阿·腓立比·哥林多·以弗所", "辐射周边行省"),
        ("var(--sgrn)", "② 团队与自养", "同工配搭·织帐棚", "巴拿巴·西拉·提摩太·路加", "亚居拉百基拉并肩"),
        ("var(--sblue)", "③ 会堂 → 外邦", "先犹太人·后万民", "以旧约应许为起点", "拒绝后转向外邦群众"),
        ("var(--spurp)", "④ 深度教导", "圣道扎根·抵御错谬", "哥林多一年半·以弗所两年", "推喇奴学房天天讲论"),
        ("var(--spink)", "⑤ 选立长老", "建立有治理的地方教会", "徒14:23 · 徒20:28", "把群羊交托恩惠的道"),
        ("var(--steal)", "⑥ 书信与重访", "持续牧养·跨区合一", "十三卷书信 + 慈惠捐项", "坚固门徒·代代相传"),
    ]
    W, H = 960, 290
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="保罗宣教策略六环流程图">']
    parts.append('<text x="480" y="28" text-anchor="middle" font-size="18" font-weight="800" fill="currentColor">保罗宣教策略：从「传开福音」到「建立自治扎根的地方教会」</text>')
    bw, bh = 284, 102
    pos = [
        (24, 52), (338, 52), (652, 52),
        (652, 174), (338, 174), (24, 174),
    ]
    for i, (col, t, sub, l1, l2) in enumerate(steps):
        x, y = pos[i]
        parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<text x="{x+16}" y="{y+28}" font-size="16" font-weight="800" fill="{col}">{t}</text>')
        parts.append(f'<text x="{x+bw-14}" y="{y+27}" text-anchor="end" font-size="12.5" fill="currentColor" opacity=".82">{sub}</text>')
        parts.append(f'<text x="{x+16}" y="{y+58}" font-size="13.5" fill="currentColor">{l1}</text>')
        parts.append(f'<text x="{x+16}" y="{y+82}" font-size="13" fill="currentColor" opacity=".82">{l2}</text>')
    # Arrows: 0->1, 1->2, 2->3(down), 3->4(left), 4->5(left)
    arr = [
        (308, 103, 336, 103),
        (622, 103, 650, 103),
        (794, 154, 794, 172),
        (652, 225, 624, 225),
        (338, 225, 310, 225),
    ]
    parts.append('<defs><marker id="msarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,1 L9,5 L0,9 z" fill="var(--sgold)"/></marker></defs>')
    for x1, y1, x2, y2 in arr:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--sgold)" stroke-width="2.6" marker-end="url(#msarr)"/>')
    parts.append('</svg>')
    return _wrap_scroll(
        "".join(parts),
        "保罗的宣教不是游击式布道，而是「进入枢纽城市 → 团队长期教导 → 选立长老 → 书信重访」的闭环植堂策略。",
        hint="← 左右滑动查看完整六环流程图 →",
        minw=800,
    )

def unified_timeline_svg():
    """图 4：使徒行传年代 × 保罗书信合并总览时间轴（history.html）。"""
    W, H = 1040, 320
    y0, y1 = 29, 68
    X = lambda yr: 46 + (yr - y0) / (y1 - y0) * (W - 92)
    acts_spans = [
        (30, 34, "var(--sgold)", "耶路撒冷 (徒1–7)"),
        (34, 44, "var(--sgrn)", "犹太·撒马利亚·安提阿 (徒8–12)"),
        (46, 48.5, "var(--sblue)", "一旅 (徒13–14)"),
        (49, 52, "var(--sblue)", "会议+二旅 (徒15–18)"),
        (52.5, 57, "var(--spurp)", "三旅·以弗所 (徒19–20)"),
        (57, 62, "var(--spink)", "被捕→凯撒利亚→罗马 (徒21–28)"),
    ]
    epistles = [
        (48.5, "加拉太书", "约 48–49", 0, "var(--sblue)"),
        (50.8, "帖前 · 帖后", "约 50–51", 1, "var(--sblue)"),
        (55.0, "林前 · 林后", "约 55–56", 0, "var(--spurp)"),
        (57.0, "罗马书", "约 57", 1, "var(--spurp)"),
        (61.0, "以弗所·腓立比·歌罗西·腓利门", "约 60–62（监狱书信）", 0, "var(--spink)"),
        (64.5, "提前 · 提多 · 提后", "约 63–67（教牧书信）", 1, "var(--steal)"),
    ]
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="使徒行传年代与保罗书信合并总览时间轴">']
    parts.append('<text x="520" y="26" text-anchor="middle" font-size="18" font-weight="800" fill="currentColor">双轨总览：使徒行传历史进程（上轨）× 保罗十三卷书信写作时间（下轨）</text>')
    # Year axis
    parts.append(f'<line x1="40" y1="158" x2="{W-40}" y2="158" stroke="currentColor" stroke-opacity=".35" stroke-width="2"/>')
    for yr in range(30, 69, 4):
        x = X(yr)
        parts.append(f'<line x1="{x:.1f}" y1="48" x2="{x:.1f}" y2="294" stroke="currentColor" stroke-opacity=".08" stroke-dasharray="4 4"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="158" r="3.5" fill="currentColor" opacity=".6"/>')
        parts.append(f'<text x="{x:.1f}" y="177" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" opacity=".82">AD {yr}</text>')
    # Track labels
    parts.append('<text x="44" y="54" font-size="12.5" font-weight="800" fill="var(--sgold)">▲ 使徒行传进程（AD 30–62）</text>')
    parts.append('<text x="44" y="200" font-size="12.5" font-weight="800" fill="var(--sblue)">▼ 保罗书信（AD 48–67）</text>')
    # Upper track: Acts spans (staggered two rows to prevent overlap)
    for i, (a, b, col, label) in enumerate(acts_spans):
        x1, x2 = X(a), X(b)
        y = 66 if i % 2 == 0 else 108
        w = max(84, x2 - x1)
        parts.append(f'<rect x="{x1:.1f}" y="{y}" width="{w:.1f}" height="32" rx="8" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'<text x="{x1+w/2:.1f}" y="{y+21}" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor">{label}</text>')
        parts.append(f'<line x1="{(x1+x2)/2:.1f}" y1="{y+32}" x2="{(x1+x2)/2:.1f}" y2="154" stroke="{col}" stroke-opacity=".45" stroke-width="1.4"/>')
    # Lower track: Epistles
    for yr, name, dtxt, row, col in epistles:
        cx = X(yr)
        y = 212 if row == 0 else 258
        bw = max(116, len(name) * 12 + 26)
        bx = max(42, min(W - 42 - bw, cx - bw / 2))
        parts.append(f'<line x1="{cx:.1f}" y1="162" x2="{cx:.1f}" y2="{y}" stroke="{col}" stroke-width="1.6" stroke-dasharray="3 3"/>')
        parts.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="36" rx="9" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<text x="{bx+bw/2:.1f}" y="{y+16}" text-anchor="middle" font-size="13" font-weight="800" fill="currentColor">{name}</text>')
        parts.append(f'<text x="{bx+bw/2:.1f}" y="{y+30}" text-anchor="middle" font-size="11" fill="currentColor" opacity=".82">{dtxt}</text>')
    parts.append('</svg>')
    return _wrap_scroll(
        "".join(parts),
        "把保罗书信放回使徒行传的时间轴：加拉太书与耶路撒冷会议呼应，哥林多前后与罗马书写于第三次旅行，四卷监狱书信写于罗马软禁期间（徒28:30）。",
        hint="← 左右滑动查看主后 30–67 年双轨时间轴 →",
        minw=880,
    )
