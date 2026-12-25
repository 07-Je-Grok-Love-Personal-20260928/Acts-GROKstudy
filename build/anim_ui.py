# -*- coding: utf-8 -*-
"""可播放、暂停、拖动的动画块（仅 transform / opacity / stroke-dashoffset）。"""
from common import md, esc

CTRL = '''<div class="anim-ctrl" data-anim="{aid}"><button type="button" class="btn sm anim-play" aria-label="播放或暂停">▶ 播放</button>
<input type="range" class="anim-scrub" min="0" max="100" value="100" aria-label="动画进度"><span class="anim-pct">100%</span></div>'''

import re as _re
def _box(aid, title, hid, svg, cap):
    m = _re.search(r'viewBox="0 0 (\d+)', svg)
    vw = int(m.group(1)) if m else 760
    minw = max(620, min(vw, 880))
    return f'''<section class="animbox glass" id="{hid}" data-anim="{aid}">
<h3 id="{hid}-t">{esc(title)}</h3>
<figure class="animfig"><p class="maphint scroll-hint">← 左右滑动查看完整图示 →</p><div class="svgscroll" style="--svw:{minw}px">{svg}</div>{CTRL.format(aid=aid)}<figcaption>{esc(cap)}</figcaption></figure>
</section>'''

def growth_chart():
    # Acts progress reports
    rows=[
        (0.05,"徒2:41","三千人","五旬节受洗"),
        (0.18,"徒4:4","男人约五千","美门之后"),
        (0.32,"徒6:7","道兴旺 · 祭司多归信","第一次进展报告"),
        (0.46,"徒9:31","教会建立，人数增加","扫罗归信之后"),
        (0.58,"徒12:24","神的道日见兴旺、越发广传","希律死后"),
        (0.70,"徒16:5","信心越发坚固，人数天天加增","第二次旅行"),
        (0.84,"徒19:20","主的道大大兴旺，而且得胜","以弗所"),
        (1.00,"徒28:31","放胆传讲，没有人禁止","罗马，开放的结尾"),
    ]
    bars=""
    for i,(at,ref,lab,note) in enumerate(rows):
        y=56+i*42
        w=70+at*420
        bars+=f'''<g class="sn grow" data-at="{at:.2f}">
          <rect class="gbar" x="126" y="{y}" width="{w:.0f}" height="24" rx="6" fill="#f5b942" style="transform-origin:126px {y+12}px"/>
          <text x="116" y="{y+17}" text-anchor="end" fill="#ffd36b" font-size="14" font-weight="700">{esc(ref)}</text>
          <text x="{126+w+12:.0f}" y="{y+17}" fill="#e8ecf6" font-size="14.5" font-weight="700">{esc(lab)}</text>
          <text x="126" y="{y-4}" fill="#b7c3db" font-size="12">{esc(note)}</text>
        </g>'''
    svg=f'''<svg class="cmo anim-svg growth" viewBox="0 0 920 404" role="img" aria-label="福音扩展进展图">
      <rect width="920" height="404" fill="#152445"/>
      <text x="18" y="30" fill="#ffd36b" font-size="17" font-weight="700">福音怎样「长大」：八次进展报告（六次路加总结句 + 两次早期人数统计）</text>
      {bars}
    </svg>'''
    return _box("growth","福音扩展：八次进展报告","an-growth",svg,
                "路加用重复的进展句，而不是统计年报，来显明道自己在生长。播放时柱体按时间依次升起。")

def pentecost_spread():
    # simple rings + nations fade; can also be the map schematic but this is dedicated
    from maps_extra import pentecost_schematic
    return _box("pentecost","五旬节：乡谈传开的动画","an-pentecost", pentecost_schematic(),
                "火舌落下之后，十五个地名按徒2:9-11的顺序亮起。这是一次性的救赎历史事件，不是每个信徒必须重复的模式。")

def council_flow():
    nodes=[
        (0.00,80,50,"问题","有人从犹太下来：「必须受割礼才能得救」（15:1）","#ff6b8b"),
        (0.15,300,50,"安提阿辩论","保罗、巴拿巴与他们大大地纷争辩论（15:2）","#f5b942"),
        (0.30,520,50,"上耶路撒冷","教会派他们去见使徒和长老（15:2-3）","#4fb3ff"),
        (0.45,80,180,"彼得见证","神赐外邦人圣灵，如同赐给我们（15:7-11）","#3fd39a"),
        (0.60,300,180,"巴拿巴·保罗","述说神在外邦人中所行的神迹（15:12）","#67e8f9"),
        (0.75,520,180,"雅各裁决","引阿摩司 9：重建大卫的帐幕（15:13-21）","#b794ff"),
        (0.90,300,310,"公函发出","不把难担的轭放在外邦门徒颈上（15:22-29）","#f5b942"),
    ]
    boxes=""
    for at,x,y,t,d,c in nodes:
        boxes+=f'''<g class="sn" data-at="{at:.2f}">
          <rect x="{x}" y="{y}" width="200" height="70" rx="12" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="2"/>
          <text x="{x+100}" y="{y+24}" text-anchor="middle" fill="{c}" font-size="14" font-weight="700">{esc(t)}</text>
          <text x="{x+100}" y="{y+48}" text-anchor="middle" fill="#e8ecf6" font-size="11">{esc(d[:28])}</text>
        </g>'''
    # arrows as paths
    arrows='''
    <path class="draw" d="M280,85 L300,85" stroke="#94a3b8" stroke-width="2" fill="none"/>
    <path class="draw" d="M500,85 L520,85" stroke="#94a3b8" stroke-width="2" fill="none"/>
    <path class="draw" d="M620,120 L180,180" stroke="#94a3b8" stroke-width="2" fill="none"/>
    <path class="draw" d="M280,215 L300,215" stroke="#94a3b8" stroke-width="2" fill="none"/>
    <path class="draw" d="M500,215 L520,215" stroke="#94a3b8" stroke-width="2" fill="none"/>
    <path class="draw" d="M620,250 L400,310" stroke="#94a3b8" stroke-width="2" fill="none"/>
    '''
    svg=f'''<svg class="cmo anim-svg" viewBox="0 0 760 400" role="img" aria-label="耶路撒冷会议流程图">
      <rect width="760" height="400" fill="#152445"/>
      <text x="16" y="28" fill="#ffd36b" font-size="16" font-weight="700">耶路撒冷会议：问题 → 见证 → 圣经 → 公函</text>
      {arrows}{boxes}
    </svg>'''
    return _box("council","耶路撒冷会议：决策流程","an-council",svg,
                "次序要记牢：先是福音事实（神已经把圣灵赐给外邦人），再是经文裁决（阿摩司 9），最后是牧养性的公函。不是多数表决另立新律。")

def trials_flow():
    nodes=[
        (0.00,40,70,"圣殿暴动","徒21:27-36","#ff6b8b"),
        (0.14,220,70,"台阶上自辩","徒22","#f5b942"),
        (0.28,400,70,"公会分裂","徒23:1-10","#4fb3ff"),
        (0.42,580,70,"夜送凯撒利亚","徒23:23-33","#3fd39a"),
        (0.56,40,200,"腓力斯前","徒24","#67e8f9"),
        (0.70,220,200,"非斯都 · 上诉","徒25:1-12","#b794ff"),
        (0.84,400,200,"亚基帕前","徒26","#fb7185"),
        (1.00,580,200,"无罪却往罗马","徒26:32；27–28","#f5b942"),
    ]
    boxes=""
    for at,x,y,t,d,c in nodes:
        boxes+=f'''<g class="sn" data-at="{at:.2f}">
          <rect x="{x}" y="{y}" width="160" height="64" rx="12" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-width="2"/>
          <text x="{x+80}" y="{y+26}" text-anchor="middle" fill="#e8ecf6" font-size="13" font-weight="700">{esc(t)}</text>
          <text x="{x+80}" y="{y+46}" text-anchor="middle" fill="{c}" font-size="11">{esc(d)}</text>
        </g>'''
    svg=f'''<svg class="cmo anim-svg" viewBox="0 0 800 300" role="img" aria-label="五次辩护流程">
      <rect width="800" height="300" fill="#152445"/>
      <text x="16" y="28" fill="#ffd36b" font-size="16" font-weight="700">从暴动到上诉凯撒：五次辩护</text>
      <path class="draw" d="M200,102 L220,102 M380,102 L400,102 M560,102 L580,102 M120,134 L120,200 M200,232 L220,232 M380,232 L400,232 M560,232 L580,232" stroke="#94a3b8" stroke-width="2" fill="none"/>
      {boxes}
    </svg>'''
    return _box("trials","受审序列：五次辩护","an-trials",svg,
                "路加要读者看见：暴民、公会、巡抚、君王都不能找出死罪。上诉凯撒不是投机，是主在徒23:11的应许正在兑现。")

def storm_seq():
    stages=[
        (0.00,"启航","凯撒利亚 → 西顿 → 每拉，换上亚历山大粮船","#67e8f9"),
        (0.18,"逆风","沿岸难行，到革哩底佳澳；保罗劝告勿再开船","#4fb3ff"),
        (0.36,"暴风","优罗革罗从东北刮起；捆船、丢下货物","#ff6b8b"),
        (0.54,"黑暗","十四昼夜不见日月；神的使者应许全船必生","#b794ff"),
        (0.72,"测深","二十丈、十五丈；抛锚等天亮；砍断小船","#f5b942"),
        (0.90,"搁浅","两水夹流，船尾被浪撞碎；276 人上岸","#3fd39a"),
    ]
    g=""
    for i,(at,t,d,c) in enumerate(stages):
        x=30+i*140
        g+=f'''<g class="sn" data-at="{at:.2f}">
          <circle cx="{x+50}" cy="120" r="28" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width="3"/>
          <text x="{x+50}" y="125" text-anchor="middle" fill="{c}" font-size="13" font-weight="700">{i+1}</text>
          <text x="{x+50}" y="170" text-anchor="middle" fill="#e8ecf6" font-size="13" font-weight="700">{esc(t)}</text>
          <text x="{x+50}" y="190" text-anchor="middle" fill="#a5b0c8" font-size="11">{esc(d[:18])}</text>
          <text x="{x+50}" y="206" text-anchor="middle" fill="#a5b0c8" font-size="11">{esc(d[18:36])}</text>
        </g>'''
    # waves drawn
    waves='<path class="draw" d="M20,70 C80,50 140,90 200,70 S320,50 400,70 S560,90 640,70 S760,50 840,70" fill="none" stroke="#7dd3fc" stroke-width="2"/>'
    svg=f'''<svg class="cmo anim-svg" viewBox="0 0 880 280" role="img" aria-label="船难风暴序列">
      <rect width="880" height="280" fill="#0b2740"/>
      <text x="16" y="28" fill="#ffd36b" font-size="16" font-weight="700">船难六幕：从逆风到全船得救（徒27）</text>
      {waves}{g}
    </svg>'''
    return _box("storm","船难风暴序列","an-storm",svg,
                "路加以航海细节写下护理：暴风、测深、抛锚、砍缆，每一步都没有取消「你必站在凯撒面前」的应许。")

def timeline_play(items):
    """items: (year, label, detail) — a scrubbable playhead along a track."""
    n=len(items)
    w=max(720, n*70)
    dots=""
    for i,(y,lab,det) in enumerate(items):
        x=40+i*((w-80)/max(1,n-1))
        at=i/max(1,n-1)
        dots+=f'''<g class="sn" data-at="{at:.2f}">
          <circle cx="{x:.1f}" cy="90" r="7" fill="#f5b942" stroke="#fff" stroke-width="2"/>
          <text x="{x:.1f}" y="70" text-anchor="middle" fill="#ffd36b" font-size="11">{y}</text>
          <text x="{x:.1f}" y="118" text-anchor="middle" fill="#e8ecf6" font-size="11">{esc(lab)}</text>
        </g>'''
    svg=f'''<svg class="cmo anim-svg tlplay" viewBox="0 0 {w} 160" role="img" aria-label="时间线回放">
      <rect width="{w}" height="160" fill="#152445"/>
      <text x="16" y="24" fill="#ffd36b" font-size="15" font-weight="700">时间线回放（主后 30–62，选点）</text>
      <path class="draw sch-route" d="M40,90 L{w-40},90" fill="none" stroke="#4fb3ff" stroke-width="3"/>
      <circle class="anim-dot" r="9" fill="#ff6b8b" stroke="#fff" stroke-width="2"/>
      {dots}
    </svg>'''
    return _box("tlplay","时间线回放","an-tlplay",svg,
                "播放时沿时间轴向右移动。详细条目与罗马官员对照见本页下方列表。")

def spirit_flow():
    steps=[("浇灌","徒2","五旬节"),("跨越","徒8–10","撒马利亚·哥尼流"),("差派","徒13","安提阿"),("引导","徒16","马其顿"),("建立","徒20","长老"),("地极","徒28","罗马")]
    n=len(steps); w=720; gap=w/n
    nodes=""
    for i,(lab,ref,d) in enumerate(steps):
        x=50+i*gap; at=i/max(1,n-1)
        nodes += '<g class="sn" data-at="%.2f">' % at
        nodes += f'<circle cx="{x:.1f}" cy="90" r="26" fill="none" stroke="#67e8f9" stroke-width="3" class="draw"/>'
        nodes += f'<text x="{x:.1f}" y="94" text-anchor="middle" fill="#ffd36b" font-size="14" font-weight="700">{i+1}</text>'
        nodes += f'<text x="{x:.1f}" y="140" text-anchor="middle" fill="#e8ecf6" font-size="13">{lab}</text>'
        nodes += f'<text x="{x:.1f}" y="158" text-anchor="middle" fill="#9ab" font-size="11">{ref}</text></g>'
        if i<n-1:
            x2=x+gap
            nodes += f'<line class="draw-ray" x1="{x+28:.1f}" y1="90" x2="{x2-28:.1f}" y2="90" stroke="#4fb3ff" stroke-width="2"/>'
    svg = f'<svg class="cmo anim-svg" viewBox="0 0 {w} 180" role="img" aria-label="圣灵轨迹"><rect width="{w}" height="180" fill="#152445"/><text x="16" y="26" fill="#67e8f9" font-size="15" font-weight="700">圣灵的轨迹：浇灌 → 地极</text>{nodes}</svg>'
    return _box("spiritflow","圣灵的轨迹","an-spirit",svg,"播放时按次序亮起：圣灵所作的是一条使命线，不是一条情绪线。")

def offices_flow():
    boxes=[(80,70,"使徒","徒1:22"),(280,70,"执事","徒6:3-4"),(480,70,"长老","徒20:28"),(280,150,"会众","徒6:5；14:23")]
    nodes=""
    for i,(x,y,lab,ref) in enumerate(boxes):
        at=i/3
        nodes += '<g class="sn" data-at="%.2f">' % at
        nodes += f'<rect x="{x-70}" y="{y-28}" width="140" height="52" rx="12" fill="#1c3358" stroke="#f5b942" stroke-width="2"/>'
        nodes += f'<text x="{x}" y="{y-6}" text-anchor="middle" fill="#ffd36b" font-size="14" font-weight="700">{lab}</text>'
        nodes += f'<text x="{x}" y="{y+14}" text-anchor="middle" fill="#cde" font-size="10">{ref}</text></g>'
    svg = ('<svg class="cmo anim-svg" viewBox="0 0 600 200" role="img" aria-label="教会职分">'
           '<rect width="600" height="200" fill="#152445"/>'
           '<text x="16" y="24" fill="#ffd36b" font-size="15" font-weight="700">教会职分：权柄服务于圣道</text>'
           '<path class="draw" d="M150,70 L210,70" stroke="#4fb3ff" stroke-width="2" fill="none"/>'
           '<path class="draw" d="M350,70 L410,70" stroke="#4fb3ff" stroke-width="2" fill="none"/>'
           '<path class="draw" d="M280,98 L280,122" stroke="#4fb3ff" stroke-width="2" fill="none"/>'
           + nodes + '</svg>')
    return _box("offices","教会职分","an-offices",svg,"使徒、执事、长老都服务于圣道与牧养，而不是彼此取代。")

def bridge_flow():
    rows=[("48–49","加拉太书","第一次旅行后"),("50–52","帖前·帖后","哥林多"),("54–57","林前林后·罗马书","以弗所／哥林多"),("60–62","监狱书信","罗马软禁")]
    nodes=""
    for i,(y,lab,d) in enumerate(rows):
        x=70+i*160; at=i/3.0
        nodes += '<g class="sn" data-at="%.2f">' % at
        nodes += f'<rect class="gbar" x="{x}" y="70" width="130" height="36" rx="8" fill="#f5b942"/>'
        nodes += f'<text x="{x+65}" y="92" text-anchor="middle" fill="#1a1300" font-size="12" font-weight="700">{lab}</text>'
        nodes += f'<text x="{x+65}" y="128" text-anchor="middle" fill="#e8ecf6" font-size="11">{y}</text>'
        nodes += f'<text x="{x+65}" y="146" text-anchor="middle" fill="#9ab" font-size="11">{d}</text></g>'
    svg = f'<svg class="cmo anim-svg" viewBox="0 0 720 170" role="img" aria-label="行传与书信"><rect width="720" height="170" fill="#152445"/><text x="16" y="24" fill="#ffd36b" font-size="15" font-weight="700">行传 → 书信：同一现场</text>{nodes}</svg>'
    return _box("bridge","行传到书信的桥梁","an-bridge",svg,"书信写在行传的时间线上：逼迫、外邦人、捐项与锁链都是同一个故事。")


REGISTRY={
    "growth": growth_chart,
    "pentecost": pentecost_spread,
    "council": council_flow,
    "trials": trials_flow,
    "storm": storm_seq,
    "spiritflow": spirit_flow,
    "offices": offices_flow,
    "bridge": bridge_flow,
}

def render_anim(aid, **kw):
    if aid=="tlplay":
        return timeline_play(kw["items"])
    return REGISTRY[aid]()
