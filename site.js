// Scenes move only when the page is scrolled. Nothing runs by itself, and all words are in the HTML.
(function () {
  var root = document.documentElement, $ = function (s) { return document.querySelector(s); };
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v) { return Math.min(1, Math.max(0, v)); };
  var part = function (p, a, b) { return clamp((p - a) / (b - a)); };
  var smooth = function (t) { return t * t * (3 - 2 * t); };
  if (!still) root.classList.add('live');

  // ---------- 1. The dagger cuts the first screen in half
  var open = $('#open'), hold = open.querySelector('.hold'), left = open.querySelector('.half'), dagger = $('#dagger'), right = null, cut = {};
  if (!still) {
    right = left.cloneNode(true); right.classList.add('right'); right.setAttribute('aria-hidden', 'true');
    right.querySelectorAll('[id]').forEach(function (e) { e.removeAttribute('id'); });
    right.querySelectorAll('a').forEach(function (e) { e.tabIndex = -1; });
    left.after(right);
  }
  // keyboard focus on the first screen after it was cut brings it back
  left.addEventListener('focusin', function () { if (!still && scrollY > 20) scrollTo(0, 0); });
  function measureCut() {
    var W = hold.clientWidth, H = hold.clientHeight, tall = W < 821, a = (tall ? 0.7 : 0.655) * W, b = (tall ? 0.5 : 0.53) * W;
    cut = { W: W, H: H, a: a, b: b, angle: Math.atan2(a - b, H), len: Math.hypot(a - b, H) };
    hold.style.setProperty('--tilt', cut.angle + 'rad');
    hold.style.setProperty('--cut-x', (a + (b - a) * 0.4) + 'px');
    if (!right) return;
    left.style.clipPath = 'polygon(0 0,' + a + 'px 0,' + b + 'px 100%,0 100%)';
    right.style.clipPath = 'polygon(' + a + 'px 0,100% 0,100% 100%,' + b + 'px 100%)';
    left.style.transformOrigin = right.style.transformOrigin = b + 'px 100%';
  }
  function slice(p) {
    var fall = Math.pow(part(p, 0, 0.5), 1.4) * cut.len * 1.35, part2 = Math.pow(part(p, 0.4, 1), 1.8);
    var turn = 0.3 + 6 * smooth(part(p, 0, 0.55)) + 12 * part2, away = part2 * cut.W * 0.95;
    dagger.style.transform = 'translate(' + -Math.sin(cut.angle) * fall + 'px,' + Math.cos(cut.angle) * fall + 'px)';
    left.style.transform = 'translateX(' + -away + 'px) rotate(' + -turn + 'deg)';
    right.style.transform = 'translateX(' + away + 'px) rotate(' + turn + 'deg)';
    var gone = p >= 1; right.style.visibility = dagger.style.visibility = gone ? 'hidden' : ''; left.style.opacity = gone ? 0 : 1; left.style.pointerEvents = gone ? 'none' : '';
  }

  // ---------- 2. LyricBar: scrolling sings the line
  var words = [];
  $('#sing').querySelectorAll('span').forEach(function (line) {
    var t = line.textContent.split(' '); line.textContent = '';
    t.forEach(function (w, i) { var s = document.createElement('span'); s.className = 'w'; s.textContent = w; line.append(s, i < t.length - 1 ? ' ' : ''); words.push(s); });
  });
  function sing(p) { var n = p * (words.length + 0.6); words.forEach(function (w, i) { w.classList.toggle('on', i < n - 0.4); w.classList.toggle('now', i < n - 0.4 && i >= n - 1.4); }); }

  // ---------- 3. Handy Arsenal: the hammer flattens its own title
  var hammer = $('#hammer'), anvil = $('#arsenal-h');
  function smash(p) {
    var lift = smooth(part(p, 0, 0.36)), hit = Math.pow(part(p, 0.36, 0.5), 2.2), back = smooth(part(p, 0.56, 0.9));
    var H = hammer.parentNode.clientHeight, flat = smooth(part(p, 0.485, 0.505));
    hammer.style.transform = 'translate(-50%,' + (-lift * 0.16 + hit * 0.42 - back * 0.3) * H + 'px) rotate(' + (180 + lift * 9 - hit * 9 - back * 14) + 'deg)';
    anvil.style.transform = 'scaleY(' + (1 - flat * 0.52) + ')';
  }

  // ---------- 4. EcoAtlas: from the streets of Taipei to the whole island
  var map = $('#map'), pen = map.getContext('2d'), island = new Image(), mapP = still ? 1 : 0;
  function drawMap(p) {
    mapP = p; var w = map.clientWidth, h = map.clientHeight, d = Math.min(devicePixelRatio || 1, 2);
    if (map.width !== Math.round(w * d) || map.height !== Math.round(h * d)) { map.width = Math.round(w * d); map.height = Math.round(h * d); }
    pen.setTransform(d, 0, 0, d, 0, 0); pen.clearRect(0, 0, w, h);
    if (!island.naturalWidth) return;
    var tall = w < 821, IW = island.naturalWidth, IH = island.naturalHeight, small = (tall ? 0.7 : 0.94) * h / IH, near = Math.max(w, h) / 105;
    var t = smooth(p), k = near * Math.pow(small / near, t), e = (k - near) / (small - near);
    var fx = 822 + (IW / 2 - 822) * e, fy = 192 + (IH / 2 - 192) * e;
    var cx = w * (0.5 + (tall ? 0 : 0.2) * e), cy = h * (0.42 + ((tall ? 0.4 : 0.49) - 0.42) * e);
    pen.imageSmoothingEnabled = k < 1.5; pen.drawImage(island, cx - fx * k, cy - fy * k, IW * k, IH * k);
  }
  island.onload = function () { drawMap(mapP); }; island.src = '/img/taiwan.webp';

  // ---------- 5. Transform3D: flat, edge-on, then not flat at all
  var print = $('#print'), cup = $('#cup'), say = document.querySelectorAll('#transform3d .say span');
  function flip(p) {
    var a = smooth(part(p, 0.12, 0.46)) * 90, b = -90 + 90 * smooth(part(p, 0.46, 0.72)) + 22 * smooth(part(p, 0.74, 1)), solid = p >= 0.46 && root.classList.contains('has-cup');
    print.style.transform = 'perspective(1400px) rotateY(' + (solid || p < 0.46 ? a : 90 * (1 - part(p, 0.46, 0.7))) + 'deg)';
    print.style.visibility = solid ? 'hidden' : ''; cup.style.visibility = solid ? 'visible' : 'hidden';
    say[0].classList.toggle('off', p > 0.44); say[1].classList.toggle('off', p <= 0.44);
    dispatchEvent(new CustomEvent('cup', { detail: b }));
  }

  // ---------- 6. Words that grow as they arrive
  var grow = document.querySelectorAll('.grow');

  // ---------- the scroll drives it all, with a little weight
  var pins = [
    { el: open, run: function (p) { slice(part(p, 0, 0.5)); sing(part(p, 0.52, 0.96)); } },
    { el: $('#arsenal .pin'), run: smash }, { el: $('#ecoatlas .pin'), run: drawMap }, { el: $('#transform3d .pin'), run: flip }
  ];
  var asked = false;
  function where(pin) { var r = pin.el.getBoundingClientRect(); return clamp((60 - r.top) / Math.max(1, r.height - (innerHeight - 60))); }
  function step() {
    asked = false; var more = false;
    pins.forEach(function (pin) {
      var want = where(pin); if (pin.p === undefined) pin.p = want;
      var next = Math.abs(want - pin.p) < 0.0006 ? want : pin.p + (want - pin.p) * 0.22;
      if (next !== want) more = true;
      if (next !== pin.p || !pin.done) { pin.p = next; pin.done = true; pin.run(next); }
    });
    grow.forEach(function (g) { var r = g.parentNode.getBoundingClientRect(); g.style.transform = 'scaleY(' + (0.08 + 0.92 * smooth(clamp((innerHeight - r.top) / (innerHeight * 0.95)))) + ')'; });
    if (more) ask();
  }
  function ask() { if (!asked) { asked = true; requestAnimationFrame(step); } }
  function resize() { measureCut(); pins.forEach(function (p) { p.done = false; }); if (still) drawMap(1); else ask(); }
  if (!still) addEventListener('scroll', function () { pins[3].done = pins[3].done && root.classList.contains('has-cup') === pins[3].cup; pins[3].cup = root.classList.contains('has-cup'); ask(); }, { passive: true });
  addEventListener('resize', resize); resize();
  if (!still) requestAnimationFrame(function () { root.classList.add('drop'); });

  // ---------- contact: hello in the next language
  var hellos = [].slice.call(document.querySelectorAll('#hellos svg')), now = 0, again = $('#again');
  again.hidden = false;
  again.addEventListener('click', function () { hellos[now].classList.remove('on'); now = (now + 1) % hellos.length; hellos[now].classList.add('on'); $('#lang').textContent = ['English', '中文', 'Czech'][now]; });

  // Underline the section you are in.
  var links = [].slice.call(document.querySelectorAll('.top nav a'));
  var areas = [['#works', '.proof', '.more'], ['#experience', '.strengths'], ['#education', '.lead-sec'], ['#story'], ['#contact']].map(function (l) {
    return [].slice.call(document.querySelectorAll(l.join()));
  });
  var waiting = false;
  function mark() {
    waiting = false;
    var on = -1, y = innerHeight * 0.4;
    areas.forEach(function (els, i) { if (els.some(function (el) { var r = el.getBoundingClientRect(); return r.top < y && r.bottom > y; })) on = i; });
    if (innerHeight + scrollY >= root.scrollHeight - 4) on = links.length - 1;
    links.forEach(function (a, i) { if (i === on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  addEventListener('scroll', function () { if (!waiting) { waiting = true; requestAnimationFrame(mark); } }, { passive: true });
  mark();

  // The 3D parts load only when you get near them.
  function near(el, file) {
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting) return;
      o.disconnect();
      var s = document.createElement('script'); s.type = 'module'; s.src = file; document.body.append(s);
    }, { rootMargin: '1200px' }).observe(el);
  }
  if (!(navigator.connection && navigator.connection.saveData)) { if (!still) near(cup.parentNode, '/js/cup.js'); near($('#stage'), '/js/spin.js'); }

  var copy = $('#copy'), msg = $('#copied');
  if (navigator.clipboard) {
    copy.hidden = false;
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText('ethanyen@gapp.nthu.edu.tw').then(
        function () { msg.textContent = 'Copied'; },
        function () { msg.textContent = 'Couldn’t copy. Select the address above instead.'; });
    });
  }
})();
