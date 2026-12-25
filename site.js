// Hero: words light up in time, like LyricBar. The full text is in the HTML, so nothing depends on this.
(function () {
  var intro = document.getElementById('intro'), btn = document.getElementById('play');
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lines = [].slice.call(intro.querySelectorAll('.line')), words = [], t = still ? 500 : 1700;
  lines.forEach(function (line) {
    var walker = document.createTreeWalker(line, NodeFilter.SHOW_TEXT), nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var f = document.createDocumentFragment();
      n.data.split(/(\s+)/).forEach(function (p) {
        if (!p.trim()) { f.append(p); return; }
        var s = document.createElement('span');
        s.className = 'w'; s.textContent = p; f.append(s);
        words.push({ el: s, at: t, line: line });
        t += 130 + p.length * 26;
      });
      n.replaceWith(f);
    });
    line.endAt = t + 150; t += 420;
  });
  var end = t, pos = 0, last = 0, running = false;
  function draw() {
    words.forEach(function (w) { w.el.classList.toggle('on', pos >= w.at); });
    lines.forEach(function (l) { l.classList.toggle('done', pos >= l.endAt); });
  }
  function tick(now) {
    if (!running) return;
    pos += Math.min(now - last, 100); last = now; draw();
    if (pos >= end) { running = false; return; }
    requestAnimationFrame(tick);
  }
  // One button stops or starts everything that moves by itself: the words here, the blocks in world.js.
  var moving = !still;
  function motion(on) {
    moving = on; btn.querySelector('span').textContent = on ? 'Pause motion' : 'Play motion'; btn.classList.toggle('off', !on);
    dispatchEvent(new CustomEvent('motion', { detail: !on }));
    if (on && !still && pos < end) { intro.classList.add('timed'); running = true; last = performance.now(); requestAnimationFrame(tick); } else running = false;
  }
  btn.hidden = still;
  btn.addEventListener('click', function () { motion(!moving); });
  if (!still) motion(true);

  // Underline the section you are in.
  var links = [].slice.call(document.querySelectorAll('.top nav a'));
  var areas = [['#work', '.more'], ['#experience', '.strengths'], ['#education', '.lead-sec'], ['#story'], ['#contact']].map(function (l) {
    return [].slice.call(document.querySelectorAll(l.join()));
  });
  var waiting = false;
  function mark() {
    waiting = false;
    var now = -1;
    var y = innerHeight * 0.4;
    areas.forEach(function (els, i) {
      if (els.some(function (el) { var r = el.getBoundingClientRect(); return r.top < y && r.bottom > y; })) now = i;
    });
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = links.length - 1;
    links.forEach(function (a, i) { if (i === now) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  addEventListener('scroll', function () { if (!waiting) { waiting = true; requestAnimationFrame(mark); } }, { passive: true });
  mark();

  // The 3D model viewer loads only when you get near it.
  function near(id, file) {
    var el = document.getElementById(id);
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting) return;
      o.disconnect();
      var s = document.createElement('script'); s.type = 'module'; s.src = file; document.body.append(s);
    }, { rootMargin: '900px' }).observe(el);
  }
  if (!(navigator.connection && navigator.connection.saveData)) near('stage', '/js/spin.js');

  var copy = document.getElementById('copy'), msg = document.getElementById('copied');
  if (navigator.clipboard) {
    copy.hidden = false;
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText('ethanyen@gapp.nthu.edu.tw').then(
        function () { msg.textContent = 'Copied'; },
        function () { msg.textContent = 'Couldn’t copy. Select the address above instead.'; });
    });
  }
})();
