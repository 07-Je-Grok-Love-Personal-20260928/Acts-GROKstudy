/* 使徒行传深读 GROKstudy v3.0.0 */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var html=document.documentElement,wide=function(){return innerWidth>1100};
function store(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}}
/* TOC: 3-level collapse, resize, scroll-spy, persist */
var toc=$('#toc');
var TOC_MIN=220, TOC_MAX=640, TOC_DEF=300;
function tocWide(){return innerWidth>1100}
function focusMobileToc(){
  var sw=$('.toc-site-wrap');
  if(sw && !tocWide() && !sw.dataset.userToggled) sw.open=false;
  var active=$('.toc-page .toc-focus') || $('.toc-page a.act') || $('.toc-page');
  if(active && toc){
    requestAnimationFrame(function(){
      var hdr=$('.toc-h', toc);
      var off=hdr ? hdr.offsetHeight + 10 : 90;
      var top=active.offsetTop - off;
      toc.scrollTop = Math.max(0, top);
    });
  }
}
var swInit=$('.toc-site-wrap');
if(swInit){
  if(!tocWide()) swInit.open=false;
  swInit.addEventListener('toggle', function(){ swInit.dataset.userToggled='1'; });
}
function tocToggle(force){
  if(tocWide()){var off=force!==undefined?!force:!html.classList.contains('toc-off');html.classList.toggle('toc-off',off);store('acts-toc',off?'0':'1')}
  else{
    var opening = force!==undefined ? force : !html.classList.contains('toc-open');
    html.classList.toggle('toc-open', opening);
    if(opening) focusMobileToc();
  }
}
$('#tocbtn').addEventListener('click',function(){tocToggle()});
$('#tocx').addEventListener('click',function(){tocToggle(false)});
$('#scrim').addEventListener('click',function(){html.classList.remove('toc-open')});
$$('#toc a[href^="#"]').forEach(function(a){a.addEventListener('click',function(){if(!tocWide())html.classList.remove('toc-open')})});
document.addEventListener('keydown',function(e){
  if(/INPUT|TEXTAREA/.test(e.target.tagName))return;
  if(e.key==='t'||e.key==='T'){tocToggle()}
  if(e.key==='Escape'){html.classList.remove('toc-open');hidePop();var nd=$('#navdrop');if(nd)nd.classList.remove('open')}
});
function tocPageKey(){return 'acts-toc-fold:'+location.pathname.split('/').pop()}
function saveFold(){
  var o={};
  $$('#toc li[data-id]').forEach(function(li){if(li.classList.contains('is-collapsed'))o[li.dataset.id]=1});
  store(tocPageKey(),JSON.stringify(o));
}
function loadFold(){
  var raw=store(tocPageKey()), o=null;
  try{o=raw?JSON.parse(raw):null}catch(e){o=null}
  $$('#toc li[data-id]').forEach(function(li){
    var tw=$('.tw[data-for="'+li.dataset.id+'"]',li);
    if(!tw)return;
    var col;
    if(o) col=!!o[li.dataset.id];
    else col=li.classList.contains('tl2')&&!!li.closest('.toc-page')&&!!li.querySelector('.toc-kids');
    li.classList.toggle('is-collapsed',col);
    tw.setAttribute('aria-expanded',col?'false':'true');
  });
}
loadFold();
toc.addEventListener('click',function(e){
  var b=e.target.closest('.tw'); if(!b||!b.dataset.for)return;
  e.preventDefault();
  var li=toc.querySelector('li[data-id="'+b.dataset.for+'"]'); if(!li)return;
  var col=!li.classList.contains('is-collapsed');
  li.classList.toggle('is-collapsed',col);
  b.setAttribute('aria-expanded',col?'false':'true');
  saveFold();
});
function tocSetAll(expand, onlyLower){
  $$('#toc li[data-id]').forEach(function(li){
    if(onlyLower&&li.classList.contains('tl1')&&li.closest('.toc-page'))return;
    var tw=$('.tw[data-for="'+li.dataset.id+'"]',li); if(!tw)return;
    li.classList.toggle('is-collapsed',!expand);
    tw.setAttribute('aria-expanded',expand?'true':'false');
  });
  saveFold();
}
var ex=$('#toc-ex'),cl=$('#toc-cl');
if(ex)ex.addEventListener('click',function(){tocSetAll(true,false)});
if(cl)cl.addEventListener('click',function(){tocSetAll(false,true)});
$('#tocq').addEventListener('input',function(){
  var q=this.value.trim().toLowerCase();
  $$('#toc li[data-id], #toc li.leaf').forEach(function(li){
    if(!q){li.classList.remove('hid');return;}
    var child=li.textContent.toLowerCase().indexOf(q)>=0;
    li.classList.toggle('hid',!child);
    if(child){li.classList.remove('is-collapsed'); var tw=$('.tw[data-for]',li); if(tw)tw.setAttribute('aria-expanded','true');}
  });
});
function clampW(w){
  var cap=tocWide()?TOC_MAX:Math.min(TOC_MAX, Math.floor(innerWidth*0.9));
  return Math.max(TOC_MIN, Math.min(cap, Math.round(w)));
}
function applyW(w,persist){
  w=clampW(w); html.style.setProperty('--tocw',w+'px');
  var rz=$('#tocresizer'); if(rz)rz.setAttribute('aria-valuenow',String(w));
  if(persist!==false) store('acts-tocw',String(w));
  return w;
}
(function(){var w=store('acts-tocw'); if(w) applyW(+w,false);})();
(function bindResize(){
  var rz=$('#tocresizer'); if(!rz||!toc)return;
  var shell=$('#tocwrap')||toc;
  var startX=0,startW=0,dragging=false,pid=null;
  function widthNow(){return shell.getBoundingClientRect().width}
  function down(e){
    if(e.pointerType==='mouse'&&e.button!==0)return;
    e.preventDefault();
    dragging=true; pid=e.pointerId; startX=e.clientX; startW=widthNow();
    html.classList.add('toc-dragging');
    try{rz.setPointerCapture(e.pointerId)}catch(err){}
  }
  function move(e){ if(!dragging||(pid!==null&&e.pointerId!==pid))return; applyW(startW+(e.clientX-startX),false); }
  function up(e){ if(!dragging||(pid!==null&&e.pointerId!==pid))return; dragging=false; pid=null; html.classList.remove('toc-dragging'); applyW(widthNow(),true); try{rz.releasePointerCapture(e.pointerId)}catch(err){} }
  rz.addEventListener('pointerdown',down);
  rz.addEventListener('pointermove',move);
  rz.addEventListener('pointerup',up);
  rz.addEventListener('pointercancel',up);
  rz.addEventListener('dblclick',function(){applyW(TOC_DEF,true)});
  var lastTap=0;
  rz.addEventListener('pointerup',function(e){
    if(e.pointerType==='touch'||e.pointerType==='pen'){
      var now=Date.now(); if(now-lastTap<350){applyW(TOC_DEF,true); e.preventDefault();} lastTap=now;
    }
  });
  rz.addEventListener('keydown',function(e){
    var w=widthNow();
    if(e.key==='ArrowLeft'){e.preventDefault();applyW(w-16,true)}
    if(e.key==='ArrowRight'){e.preventDefault();applyW(w+16,true)}
    if(e.key==='Home'){e.preventDefault();applyW(TOC_MIN,true)}
    if(e.key==='End'){e.preventDefault();applyW(TOC_MAX,true)}
    if(e.key==='0'||e.key==='Enter'){e.preventDefault();applyW(TOC_DEF,true)}
  });
})();
/* scroll-spy via IntersectionObserver + light rAF for progress */
var pageLinks=$$('.toc-page a[href^="#"]'), prog=$('#prog'), topBtn=$('#totop'), ticking=false;
function expandAncestors(a){
  var li=a.closest('li[data-id]');
  while(li){
    if(li.classList.contains('is-collapsed')){
      li.classList.remove('is-collapsed');
      var tw=$('.tw[data-for="'+li.dataset.id+'"]',li);
      if(tw) tw.setAttribute('aria-expanded','true');
    }
    li=li.parentElement && li.parentElement.closest('li[data-id]');
  }
}
var currentAct=null;
function setAct(a){
  if(currentAct===a)return;
  if(currentAct)currentAct.classList.remove('act');
  currentAct=a;
  if(!a)return;
  a.classList.add('act');
  expandAncestors(a);
  if(tocWide()){
    var tr=toc.getBoundingClientRect(),ar=a.getBoundingClientRect();
    if(ar.top<tr.top+80||ar.bottom>tr.bottom-24) toc.scrollTop+=ar.top-tr.top-tr.height/3;
  }
}
if('IntersectionObserver' in window && pageLinks.length){
  var vis={};
  var ioSpy=new IntersectionObserver(function(es){
    es.forEach(function(en){vis[en.target.id]=en.isIntersecting?en.boundingClientRect.top:1e9;});
    var best=null,bestTop=1e9;
    pageLinks.forEach(function(a){
      var id=a.getAttribute('href').slice(1), el=document.getElementById(id);
      if(!el)return;
      var top=vis[id];
      if(top===undefined){var r=el.getBoundingClientRect(); top=r.top;}
      if(top<140 && 140-top<=bestTop){bestTop=140-top;best=a;}
    });
    if(!best){
      for(var i=0;i<pageLinks.length;i++){
        var el=document.getElementById(pageLinks[i].getAttribute('href').slice(1));
        if(el&&el.getBoundingClientRect().top>=0){best=pageLinks[i];break;}
      }
    }
    if(best)setAct(best);
  },{rootMargin:'-80px 0px -55% 0px',threshold:[0,.1,1]});
  pageLinks.forEach(function(a){var el=document.getElementById(a.getAttribute('href').slice(1)); if(el)ioSpy.observe(el);});
}
function onScrollLite(){
  var h=document.documentElement,sc=h.scrollTop||document.body.scrollTop,max=h.scrollHeight-h.clientHeight;
  if(prog)prog.style.width=(max>0?sc/max*100:0)+'%';
  if(topBtn)topBtn.classList.toggle('show',sc>600);
  ticking=false;
}
addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(onScrollLite)}},{passive:true});
onScrollLite();
if(topBtn)topBtn.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})});

/* nav dropdown + theme */
$('#navbtn').addEventListener('click',function(e){e.stopPropagation();$('#navdrop').classList.toggle('open')});
document.addEventListener('click',function(e){if(!e.target.closest('#navdrop'))$('#navdrop').classList.remove('open')});
/* theme moved to the bottom-right dock (v4) */
/* leftover per-frame scrollspy removed in v4 (IO spy + onScrollLite remain) */
/* reveal */
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
  $$('.reveal').forEach(function(el){io.observe(el)});
}else $$('.reveal').forEach(function(el){el.classList.add('in')});
/* verse popover */
var pop=null;
function hidePop(){if(pop){pop.remove();pop=null}}
document.addEventListener('click',function(e){
  var b=e.target.closest('.vs');
  if(!b){if(!e.target.closest('#pop'))hidePop();return}
  e.preventDefault();var same=pop&&pop._src===b;hidePop();if(same)return;
  pop=document.createElement('div');pop.id='pop';pop._src=b;pop.setAttribute('role','dialog');
  pop.textContent=b.dataset.t;var sm=document.createElement('small');sm.textContent='— '+b.textContent+'（和合本）';pop.appendChild(sm);
  document.body.appendChild(pop);
  var r=b.getBoundingClientRect(),pw=pop.offsetWidth,x=Math.min(Math.max(8,r.left+scrollX),scrollX+document.documentElement.clientWidth-pw-8),y=r.bottom+scrollY+8;
  if(r.bottom+pop.offsetHeight+16>innerHeight&&r.top>pop.offsetHeight+16)y=r.top+scrollY-pop.offsetHeight-8;
  pop.style.left=x+'px';pop.style.top=y+'px';
});
addEventListener('resize',hidePop);
/* flip cards */
document.addEventListener('click',function(e){var f=e.target.closest('.flip');if(f&&!e.target.closest('.vs'))f.classList.toggle('on')});
document.addEventListener('keydown',function(e){var f=e.target.closest&&e.target.closest('.flip');if(f&&(e.key==='Enter'||e.key===' ')){e.preventDefault();f.classList.toggle('on')}});
/* timeline filter */
$$('.tlf button').forEach(function(b){b.addEventListener('click',function(){
  $$('.tlf button').forEach(function(x){x.classList.toggle('on',x===b)});var f=b.dataset.f;
  $$('.tli').forEach(function(li){var show=f==='all'||(f==='ep'?li.classList.contains('ep'):li.classList.contains('c-'+f));li.classList.toggle('hid',!show);if(show)li.classList.add('in')});
})});
/* map */
var gm=$('.gmap');
if(gm){
  $$('.maptools .lb[data-l]').forEach(function(b){b.addEventListener('click',function(){b.classList.toggle('on');$$('.lyr[data-l="'+b.dataset.l+'"]',gm).forEach(function(g){g.classList.toggle('off',!b.classList.contains('on'))})})});
  var pl=$('#playroutes');if(pl)pl.addEventListener('click',function(){gm.classList.remove('playing');void gm.getBoundingClientRect();gm.classList.add('playing')});
  var info=$('#cityinfo');
  $$('.city[data-n]',gm).forEach(function(c){
    function sel(){$$('.city.sel',gm).forEach(function(x){x.classList.remove('sel')});c.classList.add('sel');var i=c.dataset.i;info.innerHTML='';var b=document.createElement('b');b.textContent='📍 '+c.dataset.n+'：';info.appendChild(b);info.appendChild(document.createTextNode(i?i:'与书信写作/收信无直接关系，是行程中的城市。'))}
    c.addEventListener('click',sel);c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();sel()}});
  });
}
/* creed recite modes */
$$('.recite').forEach(function(r){
  var body=$('.rbody',r);
  $$('.rmodes button',r).forEach(function(b){b.addEventListener('click',function(){
    var m=b.dataset.m;
    if(m==='big'){b.classList.toggle('on');body.classList.toggle('big');return}
    if(m==='tts'){var ss=window.speechSynthesis;if(!ss){b.textContent='🔇 不支持朗读';return}
      if(ss.speaking){ss.cancel();b.classList.remove('on');b.textContent='🔊 朗读';return}
      var txt=$$('.rt',body).map(function(x){return x.dataset.o||x.textContent}).join('');var u=new SpeechSynthesisUtterance(txt);u.lang='zh-CN';u.rate=.9;
      var v=ss.getVoices().filter(function(x){return /zh/i.test(x.lang)})[0];if(v)u.voice=v;
      u.onend=u.onerror=function(){b.classList.remove('on');b.textContent='🔊 朗读'};b.classList.add('on');b.textContent='⏹ 停止';ss.speak(u);return}
    $$('.rmodes button:not([data-m=big]):not([data-m=tts])',r).forEach(function(x){x.classList.toggle('on',x===b)});
    body.classList.remove('hint','hide');$$('.rt.show',body).forEach(function(x){x.classList.remove('show')});
    $$('.rt',body).forEach(function(x){if(x.dataset.o){x.textContent=x.dataset.o;delete x.dataset.o}});
    if(m==='hint'){body.classList.add('hint');$$('.rt',body).forEach(function(x){var t=x.textContent;x.dataset.o=t;var k=t.replace(/^\d+\)\s*/,'');var pre=t.slice(0,t.length-k.length);x.innerHTML='';x.appendChild(document.createTextNode(pre));var s=document.createElement('b');s.className='hint1';s.textContent=k.charAt(0);x.appendChild(s);x.appendChild(document.createTextNode(k.slice(1)))})}
    if(m==='hide')body.classList.add('hide');
  })});
  body.addEventListener('click',function(e){var t=e.target.closest('.rt');if(t&&(body.classList.contains('hint')||body.classList.contains('hide')))t.classList.toggle('show')});
});
/* memory page */
var dEl=$('#epdata');
if(dEl){
  var D=JSON.parse(dEl.textContent);
  var shuffle=function(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a};
  var fc=$('#fcards');
  $('#fcshuf').addEventListener('click',function(){shuffle($$('.flip',fc)).forEach(function(c){fc.appendChild(c)})});
  $('#fcall').addEventListener('click',function(){$$('.flip.on',fc).forEach(function(c){c.classList.remove('on')})});
  /* cloze */
  var cz=$('#cloze');
  shuffle(D).slice(0,6).forEach(function(d){
    var t=d.kvt,cands=['圣灵','耶稣','神','主','见证','罗马','耶路撒冷','外邦人','教会','道','复活','恩','光明','异象','放心','锁链','百姓','救恩','能力','悔改'].filter(function(w){return t.indexOf(w)>=0});
    var w=cands.length?cands[Math.floor(Math.random()*cands.length)]:t.slice(2,4),i=t.indexOf(w);
    var row=document.createElement('div');row.className='cz2';var p=document.createElement('p');
    p.appendChild(document.createTextNode(t.slice(0,i)));var g=document.createElement('span');g.className='gap';g.textContent=w;p.appendChild(g);p.appendChild(document.createTextNode(t.slice(i+w.length)));
    var s=document.createElement('small');s.textContent='— '+d.kv;var b=document.createElement('button');b.className='btn';b.textContent='显示';b.addEventListener('click',function(){row.classList.toggle('rev')});
    row.appendChild(p);row.appendChild(s);row.appendChild(b);cz.appendChild(row);
  });
  /* quiz */
  var kinds=[
    function(d){return{q:'使徒行传'+d.n+'的钥字是？',a:d.kw,o:D.map(function(x){return x.kw})}},
    function(d){return{q:'“'+d.kvt.slice(0,40)+(d.kvt.length>40?'……':'')+'” 出自使徒行传哪一章？',a:d.n,o:D.map(function(x){return x.n})}},
    function(d){return{q:d.n+'：主要发生在哪里？',a:d.place,o:D.map(function(x){return x.place}),p:1}},
    function(d){return{q:'记忆钩“'+d.mn.slice(0,34)+(d.mn.length>34?'……':'')+'”对应哪一章？',a:d.n,o:D.map(function(x){return x.n})}}
  ];
  var qi=0,sc=0,cur=null,done=false,ord=[];
  function newQ(){
    if(!ord.length)ord=shuffle(D);var d=ord.pop();var k=kinds[Math.floor(Math.random()*kinds.length)](d);
    var opts=shuffle(k.o.filter(function(x,i,a){return x!==k.a&&a.indexOf(x)===i&&!(k.p&&x.slice(0,2)===k.a.slice(0,2))})).slice(0,3);opts.push(k.a);cur=k;done=false;
    $('#qzn').textContent='第 '+(++qi)+' 题';$('#qzq').textContent=k.q;$('#qzf').textContent='';var o=$('#qzo');o.innerHTML='';
    shuffle(opts).forEach(function(t){var b=document.createElement('button');b.textContent=t;b.addEventListener('click',function(){if(done)return;done=true;var ok=t===k.a;if(ok)sc++;b.classList.add(ok?'ok':'no');$$('button',o).forEach(function(x){if(x.textContent===k.a)x.classList.add('ok')});$('#qzs').textContent='得分 '+sc+' / '+qi;$('#qzf').textContent=ok?'✅ 正确！':'❌ 正确答案：'+k.a});o.appendChild(b)});
  }
  $('#qznext').addEventListener('click',newQ);$('#qzre').addEventListener('click',function(){qi=0;sc=0;ord=[];$('#qzs').textContent='得分 0';newQ()});newQ();
  /* plan */
  var saved={};try{saved=JSON.parse(store('acts-plan')||'{}')}catch(e){}
  $$('#plan input').forEach(function(c){c.checked=!!saved[c.dataset.d];c.addEventListener('change',function(){saved[c.dataset.d]=c.checked;store('acts-plan',JSON.stringify(saved))})});
}
/* draw svg in twoage */
$$('.twoage').forEach(function(f){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){$$('.draw',f).forEach(function(d){d.classList.add('in')});o.disconnect()}})});o.observe(f)});
/* prefetch next pages on hover/idle for snappy switches */
function prefetch(href){
  if(!href||href.charAt(0)==='#'||/^(https?:|mailto:|javascript:)/i.test(href))return;
  href=href.split('#')[0]; if(!href)return;
  if(document.querySelector('link[rel="prefetch"][href="'+href+'"]'))return;
  var l=document.createElement('link'); l.rel='prefetch'; l.as='document'; l.href=href; document.head.appendChild(l);
}
document.addEventListener('pointerover',function(e){
  var a=e.target.closest&&e.target.closest('a[href]'); if(a)prefetch(a.getAttribute('href'));
},true);
(function(){
  /* Only prev/next, and only after first paint has had a long quiet window.
     Prefetching every nav page on idle contended with LCP on slow mobile. Hover still prefetches any link. */
  var start=function(){
    var hrefs=[], seen={};
    $$('.pn a').forEach(function(a){
      var h=(a.getAttribute('href')||'').split('#')[0];
      if(h && !seen[h]){ seen[h]=1; hrefs.push(h); }
    });
    hrefs.forEach(function(h,i){ setTimeout(function(){ prefetch(h); }, i*700); });
  };
  var delay=function(){ setTimeout(start, 3500); };
  if(document.readyState==='complete') delay();
  else addEventListener('load', delay);
})();
})();


/* v4: theme dock, horizontal TOC bar, focus subtree, native-feel in-page scroll */
(function(){
  var html=document.documentElement;
  var $ = function(s,r){return (r||document).querySelector(s)};
  var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
  function store(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){return null}}

  /* dock */
  var launch=$('#launchbtn'), dock=$('#dock');
  function setTheme(name){
    html.dataset.theme=name; store('acts-theme',name);
    $$('.dock-th').forEach(function(b){b.classList.toggle('on',b.dataset.themeSet===name)});
  }
  setTheme(html.dataset.theme||'night');
  if(launch&&dock){
    launch.addEventListener('click',function(e){e.stopPropagation();var on=launch.getAttribute('aria-expanded')==='true';launch.setAttribute('aria-expanded',on?'false':'true');dock.hidden=on});
    document.addEventListener('click',function(e){if(!e.target.closest('#launch')){launch.setAttribute('aria-expanded','false');dock.hidden=true}});
    dock.addEventListener('click',function(e){
      var th=e.target.closest('[data-theme-set]'); if(th){setTheme(th.dataset.themeSet);return}
      var go=e.target.closest('[data-go]'); if(!go) return;
      var k=go.dataset.go;
      if(k==='back') history.back();
      else if(k==='fwd') history.forward();
      else if(k==='top') window.scrollTo({top:0,behavior:'smooth'});
      else if(k==='bottom') window.scrollTo({top:document.documentElement.scrollHeight,behavior:'smooth'});
    });
  }

  /* horizontal TOC bar */
  var bar=$('#tocbar'), barbtn=$('#barbtn'), barx=$('#tocbarx');
  function showBar(on){
    html.classList.toggle('bar-on',!!on);
    if(bar) bar.hidden=!on;
    store('acts-tocbar', on?'1':'0');
  }
  if(bar && html.classList.contains('bar-on')) bar.hidden=false;
  if(barbtn) barbtn.addEventListener('click',function(){showBar(!html.classList.contains('bar-on'))});
  if(barx) barx.addEventListener('click',function(){showBar(false)});

  /* current L1 subtree to top, others collapse to level 1 */
  function focusTree(hid){
    var page=$('.toc-page'); if(!page||!hid) return;
    var li=page.querySelector('li[data-id="'+CSS.escape(hid)+'"]');
    if(!li) return;
    var l1=li.classList.contains('tl1')?li:li.closest('.tl1');
    if(!l1) return;
    $$('.toc-page > .tl1').forEach(function(n){
      var on=n===l1;
      n.classList.toggle('toc-focus',on);
      n.classList.toggle('toc-dim',!on);
      var tw=n.querySelector(':scope > .toc-row .tw');
      if(tw) tw.setAttribute('aria-expanded', on?'true':'false');
    });
    /* keep the target's ancestor path open */
    var p=li;
    while(p && p!==l1){
      if(p.matches('li')){
        var tw=p.querySelector(':scope > .toc-row .tw');
        if(tw) tw.setAttribute('aria-expanded','true');
      }
      p=p.parentElement;
    }
  }
  function centerTocbarPill(el){
    var barIn=$('.tocbar-in');
    if(!barIn || !el) return;
    var target=el.offsetLeft - Math.max(12, (barIn.clientWidth - el.offsetWidth) / 2);
    var maxScroll=Math.max(0, barIn.scrollWidth - barIn.clientWidth);
    var next=Math.max(0, Math.min(maxScroll, target));
    if(Math.abs(barIn.scrollLeft - next) > 4){
      try{ barIn.scrollTo({left:next, behavior:'smooth'}); }catch(e){ barIn.scrollLeft=next; }
    }
  }
  /* hook existing spy: when .act is set, focus its tree & center active pill in tocbar */
  var lastBarId='';
  var mo=new MutationObserver(function(){
    var a=$('.toc-page a.act'); if(a){ var li=a.closest('li'); if(li) focusTree(li.getAttribute('data-id')); }
    var href=a && a.getAttribute('href');
    if(href && href.charAt(0)==='#'){
      var l1=a.closest('.tl1'); var id=l1 && l1.getAttribute('data-id');
      var matchHref=id ? ('#'+id) : href;
      var activePill=null;
      $$('.tocbar-in a').forEach(function(x){
        var isOn=(x.getAttribute('href')===matchHref);
        x.classList.toggle('on', isOn);
        if(isOn) activePill=x;
      });
      if(activePill && matchHref!==lastBarId){
        lastBarId=matchHref;
        centerTocbarPill(activePill);
      }
    }
  });
  var tp=$('.toc-page'); if(tp) mo.observe(tp,{subtree:true,attributes:true,attributeFilter:['class']});

  /* in-page links: smooth scroll only when the user asked (click), wheel stays instant */
  document.addEventListener('click',function(e){
    var a=e.target.closest && e.target.closest('a[href^="#"]');
    if(!a) return;
    var id=a.getAttribute('href').slice(1); if(!id) return;
    var el=document.getElementById(id); if(!el) return;
    e.preventDefault();
    el.scrollIntoView({behavior:'smooth',block:'start'});
    try{history.replaceState(null,'','#'+id)}catch(err){}
    focusTree(id);
  });
})();

/* v4.3: mark horizontally scrollable tables so phones show subtle scroll hint */
(function(){
  function markScrollTables(){
    Array.prototype.slice.call(document.querySelectorAll('.tbl')).forEach(function(el){
      el.classList.toggle('tbl-can-scroll', el.scrollWidth > el.clientWidth + 4);
    });
  }
  if(document.readyState!=='loading') markScrollTables();
  else document.addEventListener('DOMContentLoaded', markScrollTables);
  addEventListener('resize', markScrollTables, {passive:true});
})();

/* v5.0: reference grouped topbar dropdowns (.ng > .ngb) + expand-to-level (.toclv) */
(function(){
  var ngs = Array.prototype.slice.call(document.querySelectorAll('.mainnav .ng'));
  function closeAllNg(except){
    ngs.forEach(function(ng){
      if(ng !== except){
        ng.classList.remove('open');
        var b = ng.querySelector('.ngb');
        if(b) b.setAttribute('aria-expanded', 'false');
      }
    });
  }
  ngs.forEach(function(ng){
    var b = ng.querySelector('.ngb');
    if(!b) return;
    b.addEventListener('click', function(e){
      e.stopPropagation();
      var open = !ng.classList.contains('open');
      closeAllNg(ng);
      ng.classList.toggle('open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function(){ closeAllNg(null); });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape') closeAllNg(null); });

  /* .toclv segmented expand-to-level bar */
  var lvBtns = Array.prototype.slice.call(document.querySelectorAll('.toclv button[data-lv]'));
  function applyTocLevel(lv){
    lvBtns.forEach(function(b){ b.setAttribute('aria-pressed', String(+b.dataset.lv === lv)); });
    var lis = Array.prototype.slice.call(document.querySelectorAll('#toc .toc-page li[data-id]'));
    lis.forEach(function(li){
      if(li.classList.contains('leaf')) return;
      var myLv = li.classList.contains('tl1') ? 1 : (li.classList.contains('tl2') ? 2 : 3);
      var collapse = myLv >= lv;
      li.classList.toggle('is-collapsed', collapse);
      var tw = li.querySelector(':scope > .toc-row .tw');
      if(tw) tw.setAttribute('aria-expanded', collapse ? 'false' : 'true');
    });
  }
  lvBtns.forEach(function(b){
    b.addEventListener('click', function(){ applyTocLevel(+b.dataset.lv); });
  });
})();
