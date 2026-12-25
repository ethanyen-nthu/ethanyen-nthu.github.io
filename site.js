// Hero: words light up in time, like LyricBar. The full text is in the HTML, so nothing depends on this.
(function () {
  var intro = document.getElementById('intro'), btn = document.getElementById('play');
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lines = [].slice.call(intro.querySelectorAll('.line')), words = [], t = 500;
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
  // The bars under the intro: each word kicks the ones above which it sits, and the pointer lifts them.
  var beat = (function () {
    var cv = document.getElementById('beat'), c = cv.getContext('2d'), css = getComputedStyle(document.documentElement);
    var hues = ['--lemon', '--coral', '--mint', '--amber', '--sky'].map(function (n) { return css.getPropertyValue(n).trim(); });
    var W = 0, H = 0, n = 0, h = [], rest = [], queued = false, px = -1, sungTo = -1;
    function size() {
      var d = Math.min(devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
      n = Math.max(18, Math.round(W / 26)); rest = []; h = [];
      for (var i = 0; i < n; i++) { rest[i] = 0.16 + 0.13 * Math.sin(i * 0.55) + 0.1 * Math.sin(i * 0.21 + 2); h[i] = rest[i]; }
      ask();
    }
    function frame() {
      queued = false;
      var moving = false, w = W / n;
      c.clearRect(0, 0, W, H);
      for (var i = 0; i < n; i++) {
        var goal = rest[i];
        if (px >= 0) goal = Math.max(goal, 0.95 * Math.exp(-Math.pow((i + 0.5) * w - px, 2) / (2 * 110 * 110)));
        h[i] += (goal - h[i]) * (goal > h[i] ? 0.25 : 0.07);
        if (Math.abs(goal - h[i]) > 0.004) moving = true;
        var b = Math.max(4, h[i] * H);
        c.fillStyle = hues[i % hues.length];
        c.beginPath(); c.roundRect(i * w + 3, H - b, w - 6, b + 10, 6); c.fill();
      }
      if (moving) ask();
    }
    function ask() { if (!queued) { queued = true; requestAnimationFrame(frame); } }
    function kick(at, power) {
      for (var i = 0; i < n; i++) {
        var far = Math.abs(i / n - at);
        h[i] = Math.min(1, h[i] + power * Math.exp(-far * far * 60) * (0.55 + 0.45 * Math.abs(Math.sin(i * 12.9 + at * 40))));
      }
      ask();
    }
    new ResizeObserver(size).observe(cv);
    if (!still && matchMedia('(hover: hover)').matches) {
      var hero = document.querySelector('.hero');
      hero.addEventListener('pointermove', function (e) { px = e.clientX; ask(); });
      hero.addEventListener('pointerleave', function () { px = -1; ask(); });
    }
    return {
      sing: function () {
        var k = -1;
        words.forEach(function (w, i) { if (pos >= w.at) k = i; });
        if (k > sungTo) {
          var line = words.filter(function (w) { return w.line === words[k].line; });
          kick((line.indexOf(words[k]) + 0.5) / line.length, 0.8);
        }
        sungTo = k;
      }
    };
  })();
  var end = t, pos = 0, last = 0, running = false;
  function draw() {
    beat.sing();
    words.forEach(function (w) { w.el.classList.toggle('on', pos >= w.at); });
    lines.forEach(function (l) { l.classList.toggle('done', pos >= l.endAt); });
  }
  function tick(now) {
    if (!running) return;
    pos += Math.min(now - last, 100); last = now; draw();
    if (pos >= end) { running = false; btn.textContent = 'Play the words again'; return; }
    requestAnimationFrame(tick);
  }
  function start() {
    if (pos >= end) pos = 0;
    intro.classList.add('timed'); running = true; last = performance.now();
    btn.textContent = 'Pause the words'; requestAnimationFrame(tick);
  }
  btn.hidden = false;
  btn.addEventListener('click', function () {
    if (running) { running = false; btn.textContent = 'Keep going'; } else start();
  });
  if (still) btn.textContent = 'Play the words'; else start();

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

  // The project panels slide over each other. If the keyboard lands on one that is covered, bring it back.
  document.querySelectorAll('.panel').forEach(function (p) {
    p.addEventListener('focusin', function (e) {
      if (!e.target.matches(':focus-visible')) return;
      var next = p.nextElementSibling && p.nextElementSibling.nextElementSibling;
      if (next && next.getBoundingClientRect().top < e.target.getBoundingClientRect().bottom) p.previousElementSibling.scrollIntoView();
    });
  });

  // The globe and the 3D models load only when you get near them.
  function near(id, file) {
    var el = document.getElementById(id);
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting) return;
      o.disconnect();
      var s = document.createElement('script'); s.src = file; document.body.append(s);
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
