# -*- coding: utf-8 -*-
"""v4 主线·专题：只写本质核心，不堆字。"""
from common import md, cq, verse_card
from anim_ui import render_anim
from maps_ui import thematic_pair
from mmap_ui import mmap_threads, mmap_people

def _card(hid, ic, title, body):
    return f'<article class="modcard glass" id="{hid}"><h3>{ic} {title}</h3><div>{md(body)}</div></article>'

def build(CH):
    b=[]
    # 一句话核心
    b.append(mmap_threads())
    b.append('<h2 id="t-core">一、二十八章：一句话核心</h2><p>每章只记一句：圣灵作什么、教会被带到哪里、基督的国度怎样推进。</p><div class="tbl"><table><thead><tr><th>章</th><th>钥字</th><th>一句话核心</th><th>基督 / 圣约主线</th></tr></thead><tbody>')
    for c in CH:
        th=c.get("thread") or "升天之主用圣灵推进恩典之约。"
        b.append(f'<tr><td><a href="{_page(c["no"])}#c{c["no"]}">{c["ic"]} {c["no"]}</a></td><td><b class="kwt">{c["kw"]}</b></td><td>{md(c["core"])}</td><td>{md(th)}</td></tr>')
    b.append('</tbody></table></div>')

    b.append('<h2 id="t-spirit">二、圣灵在使徒行传中的轨迹</h2>')
    b.append(md('路加写的不是英雄传，是**升天之主用圣灵推进恩典之约**。圣灵是应许的实现（{{徒2:33}}）、见证的能力（{{徒1:8}}）、圣洁的审判（{{徒5:3-4}}）、差派的主（{{徒13:2}}）、会议的同工（{{徒15:28}}）、道路的拦阻与引导（{{徒16:6-10}}）。不要把圣灵降为感觉；海德堡要理问答称祂是「使人有真信心」的那一位。'))
    b.append(cq(("hc",21)))
    b.append(thematic_pair("spirit") if _has("spirit") else "")
    # compact tracker table
    SP=[
        ("徒1–2","耶路撒冷","应许、浇灌、三千人受洗","教会诞生，约的应许临到万民"),
        ("徒4–5","公会 / 教会内部","充满放胆；审判欺哄圣灵","圣洁的神住在会中"),
        ("徒8","撒马利亚、旷野","腓利传道；使徒按手","福音越过边界，仍是同一位圣灵"),
        ("徒9","大马士革","扫罗被充满、受洗","逼迫者被召，为外邦人"),
        ("徒10–11","凯撒利亚、安提阿","未受割礼之先被浇灌","神自己给外邦人开了门"),
        ("徒13–16","安提阿到马其顿","差派、禁止、异象","差派权在圣灵，不在人的计划"),
        ("徒19–20","以弗所、米利都","道兴旺；设立长老","地方教会被建立、托付"),
        ("徒28","罗马","虽在锁链中仍放胆","地极的应许开始兑现，尚未完结"),
    ]
    b.append('<div class="tbl"><table><thead><tr><th>经文</th><th>地点</th><th>圣灵所作</th><th>圣约含义</th></tr></thead><tbody>'+
             "".join(f'<tr><td>{md("{{"+a+"}}" if ":" in a else a)}</td><td>{c}</td><td>{md(d)}</td><td>{md(e)}</td></tr>' for a,c,d,e in SP)+
             '</tbody></table></div>')
    if _hasanim("spiritflow"):
        b.append(render_anim("spiritflow"))

    b.append('<h2 id="t-office">三、教会秩序与职分</h2>')
    b.append(md('使徒行传里的职分不是后来教制的复印件，却已经显出**本质**：使徒作基督复活的见证人并奠定根基（{{徒1:21-22}}）；执事由教会选出、使徒分派，为要让道不被耽误（{{徒6:2-6}}）；长老在各教会被选立，牧养神用自己血买来的教会（{{徒14:23}}；{{徒20:28}}）。治理的权柄服务于话语与圣礼，不是取代它们。'))
    b.append(cq(("bc",30)) if _bc(30) else "")
    if _hasanim("offices"):
        b.append(render_anim("offices"))

    b.append('<h2 id="t-pray">四、祷告：教会怎样抓住应许</h2>')
    b.append(md('路加一再写下教会的祷告：楼上同心（{{徒1:14}}）、圣殿的定时（{{徒3:1}}）、受逼迫后求放胆不求免苦（{{徒4:24-31}}）、彼得在晌午祷告（{{徒10:9}}）、安提阿禁食差派（{{徒13:2-3}}）、监牢中唱诗（{{徒16:25}}）、岸边跪下（{{徒21:5}}）。祷告不是气氛，是**教会活在应许里的呼吸**。'))
    b.append(thematic_pair("pray") if _has("pray") else "")

    b.append('<h2 id="t-suffer">五、逼迫与受苦的神学</h2>')
    b.append(md('受苦不是计划失败。主早已说「要为我的名受许多的苦」（{{徒9:16}}）。公会的鞭打使使徒欢喜（{{徒5:41}}）；司提反看见人子站着（{{徒7:56}}）；保罗走的是主所走的路：定意上耶路撒冷、无辜受审、却向外邦人作见证。受苦显明福音的真实性，也把教会从安逸里赶出去（{{徒8:4}}）。'))
    b.append(thematic_pair("persecute") if _has("persecute") else "")

    b.append('<h2 id="t-confess">六、使徒行传与改革宗信条索引</h2>')
    b.append(md('三项联合信条不是后来硬套上去的。行传已经在讲：一位上帝、三一的作为、基督的升天与统管、真信心由圣灵作成、称义不靠律法行为、教会有圣道与圣礼、拣选显在哥尼流与外邦人归正里。下面只列**最直接**的对照，便于查考，不把信条当成经文的替代。'))
    IX=[
        ("上帝与三一", "徒2:32-33；徒5:3-4；徒17:24-31", "海德堡问答 24–25；比利时信条第 1、8–9 条"),
        ("基督的升天与统管", "徒1:9-11；徒2:33-36", "海德堡问答 46–51；使徒信经「升天、坐在神的右边」"),
        ("圣灵与真信心", "徒1:8；徒2:38；徒11:17-18", "海德堡问答 21、53"),
        ("称义与恩典", "徒13:38-39；徒15:11", "比利时信条第 22–23 条；海德堡问答 60"),
        ("悔改与洗礼", "徒2:38；徒10:47-48；徒16:31-33", "海德堡问答 69–74；比利时信条第 34 条"),
        ("教会与职分", "徒2:42；徒6:1-6；徒14:23；徒20:28", "比利时信条第 27–32 条"),
        ("拣选与外邦人", "徒13:48；徒15:14-18；徒18:9-10", "多特信经第一项；海德堡问答 54"),
        ("受苦与护理", "徒4:27-28；徒23:11；徒27:23-25", "海德堡问答 1、26–28"),
    ]
    b.append('<div class="tbl"><table><thead><tr><th>主题</th><th>使徒行传</th><th>信条（CCI）</th></tr></thead><tbody>'+
             "".join(f'<tr><td><b>{a}</b></td><td>{md(c)}</td><td>{d}</td></tr>' for a,c,d in IX)+
             '</tbody></table></div>')

    b.append('<h2 id="t-people">七、人物速写（只记本质）</h2>'+mmap_people()+'<div class="chr">')
    PPL=[
        ("彼得","从三次不认主到五旬节放胆。钥匙是见证复活的基督，并向哥尼流承认「神是不偏待人的」。他不是教会的根基，根基是他所传的那一位。"),
        ("约翰","较少独自发言，却与彼得同站公会，显出使徒见证是群体的、不是个人魅力。"),
        ("司提反","满有信心与圣灵的执事。他的讲章把以色列的硬心指到「那义者」，殉道时看见人子站着——主站着迎接祂的见证人。"),
        ("腓利","被逼迫推出耶路撒冷，却把福音带到撒马利亚与一位外邦高官。传道人跟从圣灵，不跟从舒适。"),
        ("巴拿巴","劝慰子。他认出扫罗的悔改是真的，又把保罗带到安提阿。他情愿把舞台让出去，只要基督被传开。"),
        ("保罗","逼迫者成为被差遣的人。三次旅行、五次答辩、一次船难：目标不是保全自己，而是「在犹太人、外邦人和君王面前」作见证。"),
        ("哥尼流","虔诚的外邦人，仍需听见基督。圣灵在他受洗之先降下，显明神先打开门，教会随后承认。"),
        ("雅各（主的兄弟）","在会议中用阿摩司书作判决：外邦人归主是先知已经说过的事。律法的轭不得加在他们颈项上。"),
        ("路加","沉默的叙述者。他精确使用官衔，把福音放进真实的罗马帝国，好叫我们确信所学说的都是确实的。"),
        ("亚居拉与百基拉","以职业接待保罗，以真理纠正亚波罗。家庭与 Tent-making 可以成为教会的前线。"),
    ]
    for n,tx in PPL:
        b.append(f'<article class="glass"><h3>👤 {n}</h3><p>{md(tx)}</p></article>')
    b.append('</div>')

    b.append('<h2 id="t-luke">八、路加的文学模式</h2>')
    b.append(md('抓住三组平行，全书就不再是散落的故事。**其一**，路加福音与使徒行传：主所行的，教会在圣灵里接着行。**其二**，彼得与保罗：各有讲章、神迹、受审、被救——同一福音，两位见证人。**其三**，六个进展报告（{{徒6:7}}、{{徒9:31}}、{{徒12:24}}、{{徒16:5}}、{{徒19:20}}、{{徒28:31}}）像鼓点，把「道兴旺」写成结构，不是点缀。'))

    b.append('<h2 id="t-bridge">九、行传到书信：年代桥梁</h2>')
    b.append(md('书信不是另一个世界。加拉太、帖撒罗尼迦、哥林多、罗马、以弗所、腓立比、歌罗西、提摩太、提多，都可以在行传的时间线上找到位置。读行传是为了把书信放回**教会的现场**：逼迫、纷争、外邦人、捐项、长老。'))
    BR=[
        ("约 48–49","第一次旅行结束前后","加拉太书（若南加拉太说）","因信称义，与徒13–15 同一争战"),
        ("约 50–52","第二次旅行，哥林多","帖前、帖后","在逼迫中等候主来"),
        ("约 54–57","第三次旅行，以弗所 / 哥林多","林前、林后、罗马书","恩赐、捐项、为往西班牙铺路"),
        ("约 60–62","罗马软禁","以弗所、腓立比、歌罗西、腓利门","锁链中的教会论与喜乐"),
        ("约 63–67","行传结束之后（传统）","提摩太前后、提多","把长老与纯正道理交托下去"),
    ]
    b.append('<div class="tbl bridge"><table><thead><tr><th>大约年代</th><th>行传位置</th><th>书信</th><th>为何必须一起读</th></tr></thead><tbody>'+
             "".join(f'<tr><td>{a}</td><td>{c}</td><td><b>{d}</b></td><td>{md(e)}</td></tr>' for a,c,d,e in BR)+
             '</tbody></table></div>')
    if _hasanim("bridge"):
        b.append(render_anim("bridge"))
    b.append(thematic_pair("churches") if _has("churches") else "")
    return "\n".join(b)

def _page(n):
    if n<=7: return "jerusalem.html"
    if n<=12: return "samaria.html"
    if n<=19: return "missions.html"
    return "rome.html"

def _has(mid):
    try:
        from maps_ui import all_cfgs
        return mid in all_cfgs()
    except Exception:
        return True  # thematic_pair itself handles missing

def _hasanim(aid):
    return True

def _bc(n):
    return True
