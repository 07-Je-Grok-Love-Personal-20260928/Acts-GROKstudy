/* Icon memory maps: 5-mode tabs, recall toggle, transform/opacity only. */
(function(){
  function panesOf(box){ return box.querySelectorAll(':scope > .mmap-pane'); }
  function show(box, key){
    var tabs = box.querySelectorAll(':scope > .mmap-tabs .mmap-tab');
    var panes = panesOf(box);
    tabs.forEach(function(t){
      var on = t.getAttribute('data-pane') === key;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    panes.forEach(function(p){
      var on = p.getAttribute('data-pane') === key;
      if(on){ p.hidden = false; }
      else { p.hidden = true; }
    });
  }
  document.querySelectorAll('.icmap').forEach(function(box){
    var tabs = box.querySelectorAll(':scope > .mmap-tabs .mmap-tab');
    tabs.forEach(function(tab, i){
      if(i) tab.tabIndex = -1;
      tab.addEventListener('click', function(){ show(box, tab.getAttribute('data-pane')); });
    });
    var list = box.querySelector(':scope > .mmap-tabs');
    if(list){
      list.addEventListener('keydown', function(e){
        var keys = {ArrowRight:1, ArrowLeft:-1, Home:'s', End:'e'};
        if(!(e.key in keys)) return;
        var ts = [].slice.call(tabs);
        var i = ts.indexOf(document.activeElement);
        if(i < 0) i = ts.findIndex(function(t){ return t.classList.contains('on'); });
        var n = (e.key === 'Home') ? 0 : (e.key === 'End') ? ts.length-1 : (i + keys[e.key] + ts.length) % ts.length;
        e.preventDefault();
        ts[n].focus();
        show(box, ts[n].getAttribute('data-pane'));
      });
    }
    var quiz = box.querySelector(':scope > .mmap-h .mmap-quiz');
    if(quiz){
      quiz.addEventListener('click', function(){
        var on = box.classList.toggle('is-quiz');
        quiz.setAttribute('aria-pressed', on ? 'true' : 'false');
        quiz.textContent = on ? '显示' : '默记';
        if(!on) box.querySelectorAll('.icm-t.on, .mmap-kw.on').forEach(function(el){ el.classList.remove('on'); });
      });
      box.addEventListener('click', function(e){
        if(!box.classList.contains('is-quiz')) return;
        var t = e.target.closest('.icm-t, .mmap-kw');
        if(!t || !box.contains(t)) return;
        if(!t.classList.contains('on')){ e.preventDefault(); t.classList.add('on'); }
      });
    }
  });
})();
