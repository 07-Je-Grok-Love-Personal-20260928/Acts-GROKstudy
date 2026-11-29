# -*- coding: utf-8 -*-
from common import md, esc, cq, verse_card, callout
from maps_ui import (mappair, concept_geo, path_schematic, diaspora_schematic,
                     religion_schematic, ring_schematic, thematic_pair)
from maps_extra import JOURNEY_SCH
from geo import JOURNEYS, EARLY
from mmap_ui import mmap_places

def _hist(ps):
    return "".join(f'<p>{md(p)}</p>' for p in ps)

def build():
    b=[mmap_places()]
    b.append('<div class="intro2 glass reveal"><p>'+md(
        "使徒行传不是抽象寓言，而是**发生在罗马帝国里的真实历史**。行省、大道、海路、会堂、偶像与官员，构成福音前进的舞台。++地理不是装饰++：明白这些背景，才能读懂为什么保罗先走会堂、为什么能上诉凯撒、为什么以弗所会暴动、为什么船要在米利大过冬。本节把地图、历史与文化收在一处——先看概念图（离线），再看可切换多源的实景图。"
    )+'</p></div>')
    b.append(callout("key","抓住这一句","福音在「时候满足」的世界里推进：罗马和平、石铺大道、共通希腊语、离散犹太人的会堂，都是==恩典之约==向外邦展开时所用的历史管道；主角仍是升天的基督与圣灵，不是帝国本身。"))

    # 1. 1:8 overview
    stops=[("耶路撒冷","jer"),("犹太全地","city"),("撒马利亚","city"),("安提阿","city"),("爱琴海沿岸","port"),("罗马","rome")]
    sch=path_schematic("徒1:8 的地理实现：耶路撒冷 → 罗马",stops,"#f5b942")
    # also show ring? We'll use concept_geo for overview
    ov=concept_geo("从耶路撒冷到罗马（概念图）",
                   [("早期","#2dd4bf",ks) for ks in EARLY]+[(n,c,ks) for _,n,c,ks in JOURNEYS],
                   ["jerusalem","antioch","ephesus","corinth","philippi","athens","rome","malta","caesarea"], True)
    b.append('<h2 id="c-ov">一、总图：福音怎样走到罗马</h2>')
    b.append(mappair("overview","从耶路撒冷到罗马",ov,_hist([
        "路加用「直到地极」（{{徒1:8}}）作全书大纲，又用罗马作叙事终点。对第一世纪的读者，罗马就是已知世界的中心与尽头：福音在此「放胆传讲……并没有人禁止」（{{徒28:31}}），不是帝国归信，而是**基督的道已经进入帝国心脏**。",
        "早期扩展（青绿色）发生在犹太、撒马利亚、沿海与叙利亚；三次宣教旅行（金、蓝、绿）把福音送进小亚细亚与欧洲；紫色／玫红线是被押往罗马的海路。路线为示意，不代替古道实测。点按城市可读该地在书中的事件；可用播放按钮看路线推进。",
    ]),play=True,caption="概念图：以色块标出地区，并以动画点沿路线移动（离线可用）"))

    b.append('<h2 id="c-early">二、早期扩展（徒1–12）：越过边界</h2>')
    early_sch=path_schematic("从圣殿到安提阿",
        [("耶路撒冷","jer"),("撒马利亚","city"),("迦萨路","event"),("约帕","port"),("凯撒利亚","port"),("大马士革","city"),("安提阿","city")],
        "#2dd4bf")
    b.append(mappair("early","犹太、撒马利亚与叙利亚",early_sch,_hist([
        "福音第一次越界，不是保罗的旅行，而是**逼迫逼出来的分散**（{{徒8:4}}）。腓利到撒马利亚（与犹太人有七百年的裂痕），又在往迦萨的路上遇见埃提阿伯太监；彼得在约帕看见「不要当作俗物」的异象，走进凯撒利亚外邦人哥尼流的家。",
        "安提阿（叙利亚省会，帝国第三大城）成为第一个以希腊人为主的教会，门徒称为「基督徒」是从这里起首（{{徒11:26}}）。宣教的基地从耶路撒冷转到安提阿，是全书结构的转折。",
    ])))

    b.append('<h2 id="c-j">三、三次宣教旅行与往罗马</h2>')
    jnotes={
      "j1":["第一次（约 46–48）：从安提阿出发，经西流基渡海到塞浦路斯（撒拉米、帕弗），再抵旁非利亚的别加、彼西底的安提阿、以哥念、路司得、特庇。方伯士求保罗信主，是路加第一次记下**罗马官员归信**。","南加拉太城镇多沿罗马修建的塞巴斯特大道。路司得人呼巴拿巴为丢斯、保罗为希耳米，说明本地宙斯—赫尔墨斯崇拜仍活着（附近即有宙斯庙遗迹传统）。"],
      "j2":["第二次（约 49–52）：耶路撒冷会议之后，保罗经陆路回访加拉太，在特罗亚见马其顿的异象，**福音首次进入欧洲**。腓立比（罗马殖民地，无会堂）、帖撒罗尼迦（厄纳齐亚大道上的自由城）、庇哩亚、雅典、哥林多。","哥林多住一年半，碰上亚该亚方伯迦流（德尔斐铭文将其任职定在约 51–52 年，是全书最硬的外证年锚）。"],
      "j3":["第三次（约 52–57）：以__以弗所__为中心，约两年零三个月。推喇奴的学房、邪术书卷被焚、银匠底米丢煽动暴动——福音碰到了亚底米神庙支撑的城市经济。","回程走海路，在米利都请以弗所长老来，留下「圣灵立你们作全群的监督……牧养神的教会」（{{徒20:28}}）这段改革宗教会论的关键经文。"],
      "j4":["被押往罗马（约 59–60）：凯撒利亚换上亚历山大的粮船，经每拉、革哩底佳澳，遇「友拉革罗」大风，在米利大搁浅。二百七十六人「全都得了救」（{{徒27:44}}）。","部丢利上岸后，弟兄出到亚比乌市和三馆迎接——这两处就在__亚比亚大道__上。路加写海程的气象、水手术语与港口顺序，被航海史与地理一再印证。"],
    }
    jstops={
      "j1":[("安提阿","city"),("撒拉米","port"),("帕弗","port"),("别加","city"),("彼西底安提阿","city"),("路司得","city"),("特庇","city")],
      "j2":[("特罗亚","port"),("腓立比","city"),("帖撒罗尼迦","city"),("雅典","city"),("哥林多","city"),("以弗所","port")],
      "j3":[("安提阿","city"),("以弗所","city"),("特罗亚","port"),("米利都","port"),("推罗","port"),("凯撒利亚","port")],
      "j4":[("凯撒利亚","port"),("每拉","port"),("佳澳","port"),("米利大","event"),("叙拉古","port"),("部丢利","port"),("罗马","rome")],
    }
    kinds={"j1":"land","j2":"land","j3":"land","j4":"sea"}
    for jid,name,col,_ in JOURNEYS:
        sch=JOURNEY_SCH[jid]() if jid in JOURNEY_SCH else path_schematic(name,jstops[jid],col,kinds[jid])
        b.append(mappair(jid,name,sch,_hist(jnotes[jid]),play=True))

    # 4 provinces
    b.append('<h2 id="c-prov">四、罗马行省：行政地图决定行动路线</h2>')
    b.append(callout("doc","读行省，为的是读路加的史学","路加对官衔极其精确：塞浦路斯、亚该亚用「方伯」（proconsul），犹太用「巡抚」，帖撒罗尼迦用「地方官」（politarch，铭文已证实），以弗所用「亚细亚的首领」（Asiarch）。这不是文学修辞，而是第一世纪的行政实况。"))
    prov_sch=concept_geo("罗马行省（示意色块）",[],
        ["jerusalem","caesarea","antioch","ephesus","philippi","corinth","athens","paphos","rome","pantioch"],True)
    b.append(mappair("provinces","使徒行传中的主要行省",prov_sch,_hist([
        "犹太行省：罗马巡抚驻__凯撒利亚__而非耶路撒冷，因此保罗受审、坐监两年都在沿海首府（徒23–26）。耶路撒冷仍由大祭司与公会管理圣殿事务，形成「双重权力」。",
        "叙利亚：安提阿是省会与交通枢纽，也是外邦宣教的母会。加拉太（本书主要涉及南加拉太诸城）、亚细亚（以弗所）、马其顿、亚该亚、塞浦路斯、意大利，构成保罗行动的行政区划。公民权让他在腓立比和耶路撒冷能主张罗马法的保护，并在非斯都面前上诉凯撒（{{徒25:11}}）。",
    ]),play=False))
    PROV=[
      ("犹太","巡抚（驻凯撒利亚）","耶路撒冷、凯撒利亚、约帕、吕大","圣殿与公会；腓力斯、非斯都；亚基帕二世"),
      ("叙利亚","总督／省会安提阿","安提阿、大马士革、推罗、西顿","第三大城；「基督徒」之名的起源地"),
      ("塞浦路斯","方伯（驻帕弗）","撒拉米、帕弗","士求保罗信主（徒13）"),
      ("加拉太","罗马殖民地与本地城邦并存","彼西底安提阿、以哥念、路司得、特庇","塞巴斯特大道；提摩太的家乡"),
      ("亚细亚","省会以弗所","以弗所、特罗亚、米利都","亚底米崇拜；亚细亚的首领"),
      ("马其顿","腓立比为罗马殖民地","腓立比、帖撒罗尼迦、庇哩亚","厄纳齐亚大道；地方官（politarch）"),
      ("亚该亚","方伯驻哥林多","雅典、哥林多、坚革哩","迦流铭文（约 51–52）是年代锚点"),
      ("意大利","首都罗马","部丢利、亚比乌市、三馆、罗马","粮船航线终点；软禁中的宣教"),
    ]
    b.append('<div class="tbl"><table><thead><tr><th>行省／地区</th><th>治理</th><th>书中主要城市</th><th>阅读要点</th></tr></thead><tbody>'+
             "".join(f'<tr><td><b>{a}</b></td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a,c,d,e in PROV)+
             '</tbody></table></div>')

    # 5 roads
    b.append('<h2 id="c-road">五、道路与海路：福音所走的基础设施</h2>')
    road_sch=path_schematic("大道与粮船",
        [("南加拉太大道","city"),("厄纳齐亚大道","city"),("爱琴海海路","sea"),("亚历山大粮船","port"),("亚比亚大道","rome")],
        "#67e8f9","sea")
    b.append(mappair("roads","罗马道路与地中海航线",road_sch,_hist([
        "陆路：南加拉太的塞巴斯特大道把彼西底安提阿、以哥念、路司得串起来；马其顿的__厄纳齐亚大道__（Via Egnatia）则经过尼亚波利、腓立比、暗妃波里、帖撒罗尼迦。保罗在欧洲的路线几乎是沿着这道帝国主干在走。",
        "海路：冬日地中海（约 11 月至 3 月）被视为不宜航行，这是徒 27 章「已经过了禁食的节期」仍要冒险的背景。亚历山大粮船向罗马运埃及的粮，每拉是重要的换船港；徒 27–28 的港口顺序（每拉、革尼土、佳澳、米利大、叙拉古、利基翁、部丢利）符合粮船习惯航线。",
        "亚比亚大道：弟兄出到亚比乌市和三馆迎接保罗（{{徒28:15}}），这两站是罗马南郊大道上的知名驿站。福音进入首都，走的是帝国自己的路。",
    ])))

    # 6 cities
    b.append('<h2 id="c-city">六、城市志：考古与文化札记</h2>')
    b.append(mappair("cities","十座关键城市",concept_geo("十座关键城市",[],
        ["jerusalem","caesarea","antioch","philippi","athens","corinth","ephesus","rome","malta","paphos"],True),
        _hist(["下列城市各有考古或文献上的锚点。它们不是把信仰变成「文物展」，而是证明路加所写的是可核对的世界：官衔、剧场、座（bema）、大道与港口都在原地。"]),play=False))

    CITIES=[
      ("耶路撒冷","圣殿、公会、安东尼堡","第二圣殿的平台与阶梯、南方考古公园、第一世纪街道与逃城遗迹，帮助想象徒 2–7、21–23 的场景。公会在圣殿一带运作；千夫长驻军于安东尼堡传统位置，才能「跑下去」拦阻暴动（{{徒21:31-32}}）。","犹太身份的核心是圣殿。指控司提反与保罗「糟蹋圣殿」，等于指控他们拆掉民族的根基。"),
      ("凯撒利亚","巡抚官邸、希律海港","大希律建的人工港与剧场；1961 年出土的「彼拉多石」证实巡抚在此设立总部。保罗在此被囚两年，向腓力斯、非斯都、亚基帕陈述。","这里是罗马行政的犹太，不是圣殿的犹太。福音在总督府里被审问，却不被定罪。"),
      ("安提阿（叙利亚）","多民族大都会","奥龙特斯河畔，帝国第三大城，估计有数十万居民、庞大的犹太社区与「敬畏神的人」。哥伦布式的十字街与岛区是古代作家笔下的名城。","教会在此第一次稳定地面向希腊人，也从这里差派宣教士。世界性的城，配上世界性的福音。"),
      ("腓立比","罗马殖民地、厄纳齐亚大道","城门通往河边的传统「祷告地方」；大道、剧场、监狱遗址与拉丁铭文，显示这里的法律与气质是罗马的，不是希腊城邦的。所以没有会堂，保罗才到河边去（{{徒16:13}}）。","吕底亚一家、禁卒一家，都以「家」为单位受洗——==圣约==的家庭结构在外邦土地上显现。"),
      ("雅典","亚略巴古、偶像之城","亚略巴古（战神山）仍在卫城脚下。 Pausanias 等古代作家记载雅典有「未识之神」一类的坛，与徒 17 的场景相合。斯多亚与伊壁鸠鲁是当时的主流学堂。","保罗不引用摩西，而从创造与复活讲起：同一位神，对不同的听众，用不同的起点，不改福音的终点。"),
      ("哥林多","迦流座、以拉都铭文","市中心的「座」（bema）传统上即迦流审判之处；一处路面铭文提到市政官以拉都（参罗 16:23）。会堂门楣残片也已发现。哥林多控制地峡两条海路，商贸与庙妓文化齐名。","在最放纵的港口住一年半，证明福音不是找「好土壤」才撒种，而是把教会建立在城市的中心。"),
      ("以弗所","剧场、亚底米庙、亚细亚首领","剧场可容约两万五千人，正是徒 19 暴动的舞台；亚底米神庙为古代七大奇迹之一；铭文证实「亚细亚的首领」职衔。库瑞特斯大道与港口街勾勒出保罗每日走过的城市尺度。","当「这道」威胁银匠生意，宗教、经济与市政就绑在一起反对福音。冲突不是偶然，是偶像体系的自我保护。"),
      ("罗马","亚比亚大道、软禁宣教","亚比乌市与三馆为大道驿站；罗马犹太社区集中在河西等地。使徒行传停在软禁两年：「放胆传讲神国的道，将主耶稣基督的事教导人，并没有人禁止。」（{{徒28:31}}）","终点不是凯撒归信，而是道已到达地极。余下的故事（传统中的殉道）交给教会记忆，路加把灯留在点燃的地方。"),
    ]
    cards=""
    for n,k,a,t in CITIES:
        slug={"耶路撒冷":"jerusalem","凯撒利亚":"caesarea","安提阿（叙利亚）":"antioch","腓立比":"philippi","雅典":"athens","哥林多":"corinth","以弗所":"ephesus","罗马":"rome"}.get(n,"city")
        cards+=f'<article class="citycard glass reveal" id="city-{slug}"><h4 id="city-{slug}-t">🏛 {esc(n)}</h4><p class="kicker">{esc(k)}</p><p>{md(a)}</p><p>{md(t)}</p></article>'
    b.append('<div class="citygrid">'+cards+'</div>')
    b.append(callout("mem","记忆钩：八座城的一件文物","耶路＝圣殿／公会；凯撒利亚＝彼拉多石与巡抚府；安提阿＝「基督徒」之名；腓立比＝殖民地与河边；雅典＝亚略巴古；哥林多＝迦流座；以弗所＝剧场与亚底米；罗马＝亚比亚大道与软禁。"))

    # 7 diaspora
    b.append('<h2 id="c-dia">七、犹太离散与会堂网络</h2>')
    b.append(mappair("diaspora","五旬节的万邦（徒2:9-11）",diaspora_schematic(),_hist([
        "五旬节名单从帕提亚、玛代、以拦、美索不达米亚，经犹太、加帕多家、本都、亚细亚、弗吕家、旁非利亚，到埃及、古利奈、罗马、克里特与阿拉伯——这是一幅**离散犹太人的世界地图**。他们来过节，听见自己的乡谈，把听见的带回会堂所在的城市。",
        "保罗的策略几乎是固定的：「先是犹太人，后是希腊人」——每到一城先进会堂，对「犹太人」和「敬畏神的人」（外邦慕道者，已熟悉律法与先知）讲论基督如何应验圣经。会堂是==恩典之约==的旧群体，福音在此宣告应许的「是」已经在耶稣里成了。",
        "革老丢年间犹太人被逐出罗马（徒 18:2，与苏维托尼乌斯的记载相印证），把亚居拉、百基拉带到哥林多，成为保罗的同工。离散有时是审判，有时是差遣。",
    ]),play=False))

    # 8 religion
    b.append('<h2 id="c-rel">八、希腊罗马的宗教世界</h2>')
    b.append(mappair("religion","圣殿、偶像与帝王崇拜",religion_schematic(),_hist([
        "第一世纪的「宗教」不是私人爱好，而是城邦、行会与帝国的公共生活。以弗所的亚底米、路司得的丢斯与希耳米、腓立比的占卜业、哥林多的偶像肉市、雅典的诸多神坛，加上遍布全帝国的__帝王崇拜__（凯撒被称为「主」「神之子」），构成使徒所面对的空气。",
        "因此「另有一个王耶稣」（{{徒17:7}}）会被听成政治口号；「人所制造的不是神」（{{徒19:26}}）会触发暴动。福音不是补充一个神祇，而是宣告独一的创造主与复活的审判主。",
        "与此并行的是邪术：行邪术的西门、以吕马、巫鬼的使女、士基瓦七子、以弗所的邪书。路加反复写同一件事——**耶稣的名胜过一切黑暗权势**，不是靠更强的法术，而是靠被钉与复活的那一位。",
    ]),play=False))
    REL=[
      ("犹太圣殿与公会","耶路撒冷","律法、祭祀、洁净与民族身份；撒都该人与法利赛人的分歧"),
      ("会堂与离散","各城","读经、讲论、劝勉；外邦「敬畏神的人」常是福音的桥梁"),
      ("帝王崇拜","全帝国，尤其罗马与殖民地","凯撒为「主」；承认耶稣为主，必与之冲突"),
      ("城邦神明与行会","以弗所亚底米、路司得丢斯","神庙经济与手艺行会绑在一起（银匠、占卜）"),
      ("哲学学堂","雅典（亦影响哥林多）","斯多亚（理性、命运）与伊壁鸠鲁（快乐、神不干预）；复活被讥为「传说」"),
      ("邪术与鬼魔","撒马利亚、帕弗、腓立比、以弗所","耶稣的名驱鬼、胜过书卷与法术"),
    ]
    b.append('<div class="tbl"><table><thead><tr><th>类型</th><th>地点</th><th>在使徒行传中的意义</th></tr></thead><tbody>'+
             "".join(f'<tr><td><b>{a}</b></td><td>{c}</td><td>{d}</td></tr>' for a,c,d in REL)+'</tbody></table></div>')

    b.append('<h2 id="c-early2">九、早期专线：腓利、扫罗、彼得、安提阿</h2>')
    b.append('<p class="note">四条专线把徒 8–11 的越界写清楚：每一幅都是离线情景图＋多源实景图。播放按钮可按故事顺序画出路线。</p>')
    for mid in ("philip","saul","peter","scatter"):
        b.append(thematic_pair(mid))
    b.append('<h2 id="c-cityplan">十、圣城平面与亚细亚七教会</h2>')
    b.append(thematic_pair("jercity"))
    b.append(thematic_pair("asia7"))
    b.append('<h2 id="c-roads2">十一、厄纳齐亚大道、船难与亚比亚大道</h2>')
    for mid in ("egnatia","shipwreck","appia"):
        b.append(thematic_pair(mid))
    b.append('<h2 id="c-vid">十二、可自由使用的影像</h2>')
    b.append('<p class="note">短片与照片来自维基共享资源（CC BY / CC BY-SA），已在本站留下副本；即使外部网络被拦，图片与视频仍可在本页播放。示意图与文字不依赖这些文件。</p>')
    b.append("""<div class="media-grid">
<figure class="media glass">
  <div class="vidwrap">
    <video controls preload="metadata" playsinline poster="assets/img/ephesus-theatre.jpg">
      <source src="assets/img/ephesus-2015.webm" type="video/webm">
    </video>
  </div>
  <figcaption>以弗所遗址巡览（<a href="https://commons.wikimedia.org/wiki/File:Ephesus_Efes_Turkey_2015.webm" target="_blank" rel="noopener">Ephesus Efes Turkey 2015.webm</a>，Klapi，CC BY-SA 4.0）。剧场是徒 19 章暴动的舞台；亚底米神庙曾是古代世界七大奇迹之一。</figcaption>
</figure>
<figure class="media glass"><img src="assets/img/ephesus-theatre.jpg" alt="以弗所大剧场" width="1280" height="853" loading="lazy" decoding="async"><figcaption>以弗所大剧场（Furkan Akkurt，CC BY-SA 4.0）。</figcaption></figure>
<figure class="media glass"><img src="assets/img/caesarea.jpg" alt="凯撒利亚希律圆形剧场" width="1280" height="853" loading="lazy" decoding="async"><figcaption>凯撒利亚滨海城的希律时期建筑（Godot13，CC BY-SA 4.0）。巡抚府在此，保罗被囚两年。</figcaption></figure>
<figure class="media glass"><img src="assets/img/areopagus.jpg" alt="从卫城望亚略巴古" width="1280" height="853" loading="lazy" decoding="async"><figcaption>从卫城俯瞰亚略巴古（Jakub Hałun，CC BY 4.0）。保罗在此向雅典人讲论未识之神与复活（徒17）。</figcaption></figure>
<figure class="media glass"><img src="assets/img/corinth-bema.jpg" alt="哥林多的迦流座" width="1280" height="853" loading="lazy" decoding="async"><figcaption>哥林多市中心的「座」（bema，Zde，CC BY-SA 4.0），传统上即迦流审判保罗之处（徒18:12-17）。</figcaption></figure>
<figure class="media glass"><img src="assets/img/via-egnatia.jpg" alt="厄纳齐亚大道遗迹" width="1280" height="853" loading="lazy" decoding="async"><figcaption>厄纳齐亚大道遗迹（DocWoKav，CC BY-SA 4.0）。保罗入欧洲后，大体沿此道经腓立比、帖撒罗尼迦。</figcaption></figure>
<figure class="media glass"><img src="assets/img/via-appia.jpg" alt="亚比亚大道" width="1280" height="853" loading="lazy" decoding="async"><figcaption>亚比亚大道（Kleuske，CC BY-SA 3.0）。弟兄出到亚比乌市与三馆迎接保罗（徒28:15）。</figcaption></figure>
</div>""")
    b.append(callout("app","读地图，是为了跟从主","把行省、大道与会堂记在心里，不是为了炫博学，而是为了更准确地听话：同一位主，曾走在这些路上，如今仍差遣祂的教会走向「地极」。我们的「地极」也许是邻舍、职场或另一门语言，逻辑与当日相同——圣灵、圣道、真实的地方。"))
    return "".join(b)
