(function () {
  'use strict';
  var root = document.documentElement, zh = root.lang.indexOf('zh') === 0;
  var $ = function (s, e) { return (e || document).querySelector(s); }, all = function (s, e) { return [].slice.call((e || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); }, span = function (p, a, b) { return clamp((p - a) / (b - a), 0, 1); };
  var ease = function (t) { return t * t * (3 - 2 * t); }, mix = function (a, b, t) { return a + (b - a) * t; };
  function rgb(a, b, t) { return 'rgb(' + a.map(function (v, i) { return Math.round(mix(v, b[i], t)); }).join() + ')'; }

  // Switch between a project's screens. Arrow keys work too.
  all('.shots').forEach(function (fig) {
    var list = $('.tabs', fig); if (!list) return;
    var tabs = all('button', list), imgs = all('.stage img', fig); list.hidden = false;
    function show(n) {
      tabs.forEach(function (t, i) { t.setAttribute('aria-selected', i === n); t.tabIndex = i === n ? 0 : -1; });
      imgs.forEach(function (m, i) { m.classList.toggle('on', i === n); m.setAttribute('aria-hidden', i !== n); if (i === n) m.loading = 'eager'; });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(i); });
      t.addEventListener('keydown', function (e) {
        var to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault(); to = (to + tabs.length) % tabs.length; show(to); tabs[to].focus();
      });
    });
    show(0);
  });

  var copy = $('#copy'), said = $('#copied');
  if (copy && navigator.clipboard) {
    copy.hidden = false;
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText('ethanyen@gapp.nthu.edu.tw').then(function () { said.textContent = zh ? '已複製' : 'Copied'; }, function () { said.textContent = zh ? '無法複製，請直接選取信箱' : 'Couldn’t copy. Select the address instead.'; });
    });
  }

  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  root.classList.add('live');

  /* ---- header ---- */
  var bar = $('.bar'), last = scrollY, grounds = all('[data-ground]');
  function header() {
    var y = scrollY, under = null;
    if (Math.abs(y - last) > 6) { bar.classList.toggle('off', y > last && y > 80); last = y; }
    grounds.forEach(function (g) { var r = g.getBoundingClientRect(); if (r.top <= 40 && r.bottom > 40) under = g; });
    if (under) { var g = under.dataset.ground; bar.classList.toggle('on-night', (under._ground || g) === 'night'); bar.classList.toggle('solid', y > innerHeight * 0.5 && !under.classList.contains('dusk')); }
  }

  /* ---- scenes: each one gets how far you have scrolled through it, 0 to 1 ---- */
  var scenes = [];
  function scene(sel, draw) { var el = $(sel); if (el) scenes.push({ el: el, draw: draw, p: -1, to: 0 }); return el; }

  // Sunset: the name goes down behind the hills, then the light goes.
  var h1 = $('.dusk h1'), dim = $('.dusk .dim'), pic = $('.dusk img'), small = matchMedia('(max-width: 820px)');
  scene('.dusk', function (p, el) {
    var W = pic.clientWidth, H = pic.clientHeight, k = Math.max(W / 1932, H / 2576), at = small.matches ? 0.5 : 0.48;
    var head = 1134 * k - (2576 * k - H) * at, ridge = 1290 * k - (2576 * k - H) * at, box = h1.offsetHeight;
    var start = Math.max(small.matches ? 70 : 40, Math.min(head - box * 0.86, head * 0.5 - box * 0.36)), q = span(p, 0.03, 0.66);
    h1.style.transform = 'translate3d(0,' + mix(start, ridge + box * 0.12, q * q * 0.35 + q * 0.65) + 'px,0)';
    h1.style.color = rgb([194, 49, 22], [255, 120, 44], q);
    dim.style.opacity = ease(span(p, 0.3, 0.96)) ;
    el._ground = p > 0.45 ? 'night' : 'day';
  });

  // LyricBar: scrolling is the song.
  var words = all('.sing i'), box = $('.sing .words'), rows = all('.sing .words span');
  scene('.sing', function (p) {
    var n = span(p, 0.04, 0.93) * words.length, now = clamp(Math.floor(n), 0, words.length - 1);
    words.forEach(function (w, i) { w.style.setProperty('--f', clamp((n - i) * 112 - 12, -12, 100) + '%'); });
    var li = rows.indexOf(words[now].parentNode), f = 0, mine = words.filter(function (w) { return w.parentNode === rows[li]; });
    f = clamp((n - words.indexOf(mine[0])) / mine.length, 0, 1);
    var mid = (rows.length - 1) / 2, at = li + (f > 0.72 && li < rows.length - 1 ? ease((f - 0.72) / 0.28) : 0);
    box.style.transform = 'translate3d(0,' + (mid - at) * rows[0].offsetHeight * 0.55 + 'px,0)';
  });

  // Hsinchu: bus positions draw the map, then one junction gives away its rhythm.
  var cv = $('.city canvas');
  if (cv) {
    var g = cv.getContext('2d'), D = null, P = null, asked = false, caps = all('.city .cap'), num = $('.city .count b'), lab = $('.city .count span'), W = 0, H = 0;
    var size = function () { var d = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); };
    var get = function () {
      if (asked) return; asked = true;
      Promise.all([fetch('/data/lights.json').then(function (r) { return r.json(); }), fetch('/data/buses.bin').then(function (r) { return r.arrayBuffer(); })]).then(function (a) {
        D = a[0]; var u = new Uint16Array(a[1]), b = D.box; P = new Float32Array(u.length);
        for (var i = 0; i < u.length; i += 2) { P[i] = (b[0] + u[i] / 65535 * (b[1] - b[0]) - 120.966) * 1.0; P[i + 1] = -(b[2] + u[i + 1] / 65535 * (b[3] - b[2]) - 24.8015) * 1.1016; }
        kick(true);
      }, function () { asked = false; });
    };
    new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { get(); o.disconnect(); } }, { rootMargin: '1600px' }).observe(cv);
    addEventListener('resize', function () { size(); });
    size();
    var say = zh ? ['個公車位置', '個早上', '秒為一圈'] : ['bus positions', 'mornings', 'seconds a lap'];
    scene('.city', function (p) {
      if (!D) return;
      if (cv.clientWidth !== W || cv.clientHeight !== H) size();
      g.clearRect(0, 0, W, H);
      var n = P.length / 2, seen = Math.floor(n * Math.pow(span(p, 0.01, 0.34), 1.5)), zoom = ease(span(p, 0.5, 0.64)), z = Math.max(W / 1800, H / 1125) * 20500 * Math.pow(9, zoom);
      var jx = D.at[0] - 120.966, jy = -(D.at[1] - 24.8015) * 1.1016, cx = jx * zoom, cy = jy * zoom, X = W / 2 - cx * z, Y = H / 2 - cy * z, fade = 1 - ease(span(p, 0.55, 0.65));
      if (fade > 0.01) {
        g.globalAlpha = 0.72 * fade; g.fillStyle = '#a9c4e6'; var s = W < 700 ? 1.3 : 1.7;
        for (var i = 0; i < seen; i++) { var x = P[i * 2] * z + X, y = P[i * 2 + 1] * z + Y; if (x > -2 && x < W && y > -2 && y < H) g.fillRect(x, y, s, s); }
        var on = span(p, 0.35, 0.47) * D.lights.length;
        for (i = 0; i < on; i++) {
          x = (D.lights[i][0] - 120.966) * z + X; y = -(D.lights[i][1] - 24.8015) * 1.1016 * z + Y; var a = clamp(on - i, 0, 1) * fade;
          g.globalAlpha = 0.2 * a; g.fillStyle = '#5fe3b4'; g.beginPath(); g.arc(x, y, W < 700 ? 9 : 14, 0, 7); g.fill(); g.globalAlpha = a; g.beginPath(); g.arc(x, y, W < 700 ? 4 : 6, 0, 7); g.fill();
        }
      }
      var come = ease(span(p, 0.64, 0.7));
      var lap = mix(150, 130, span(p, 0.71, 0.93)); if (lap < 130.4) lap = 130;
      if (come > 0) {
        var m = W < 700 ? 20 : W * 0.036, w = W - 2 * m, top = H * (W < 700 ? 0.27 : 0.25), gap = Math.min(H * 0.058, 54), hit = lap === 130;
        g.globalAlpha = come * 0.22; g.fillStyle = '#eaf0f8'; for (i = 0; i < 8; i++) g.fillRect(m, top + i * gap, w, 1);
        D.starts.forEach(function (q) {
          var u = (((q[1] - D.phi + lap / 2) % lap) + lap) % lap / lap, e = Math.min(1, Math.min(u, 1 - u) * 30);
          g.globalAlpha = come * e; g.fillStyle = hit ? '#5fe3b4' : '#ffc24b'; g.beginPath(); g.arc(m + u * w, top + q[0] * gap, W < 700 ? 6 : Math.min(gap * 0.24, 12), 0, 7); g.fill();
        });
      }
      g.globalAlpha = 1;
      var c = p < 0.35 ? 0 : p < 0.58 ? 1 : p < 0.94 ? 2 : 3; caps.forEach(function (el, i) { el.classList.toggle('on', i === c); });
      if (p < 0.6) { num.textContent = seen.toLocaleString('en'); lab.textContent = say[0]; } else { num.textContent = lap.toFixed(lap === 130 ? 0 : 1); lab.textContent = say[2]; }
    });
  }

  // The pollution line stops where the numbers don't add up.
  var A = $('.line .a'), B = $('.line .b'), clipA = $('#ca rect'), now = $('.line .now b'), yr = $('.line .now span'), gapEl = $('.line .gap');
  var V = [[2013, 24], [2014, 23.6], [2015, 22], [2016, 20], [2017, 18.3], [2018, 17.5], [2019, 16.2], [2022, 12.4], [2023, 13.7], [2024, 12.8], [2025, 12.8]];
  scene('.line', function (p) {
    var t = mix(2013, 2025, span(p, 0.05, 0.9)); clipA.setAttribute('width', (t - 2013) / 12 * 1200 + (p > 0.9 ? 40 : 0));
    var y = Math.floor(t + 1e-6), v = V.filter(function (q) { return q[0] === y; })[0];
    yr.textContent = y; now.textContent = v ? v[1].toFixed(1) : '?'; gapEl.classList.toggle('on', t > 2019.4);
  });

  // Sill: night, dusk, morning. The page wakes up with it.
  var looks = all('.wake .pics img'), wh = $('.wake .hold');
  scene('.wake', function (p, el) {
    var a = ease(span(p, 0.14, 0.44)), b = ease(span(p, 0.56, 0.86));
    looks[1].style.clipPath = 'inset(0 ' + (1 - a) * 100 + '% 0 0)'; looks[2].style.clipPath = 'inset(0 ' + (1 - b) * 100 + '% 0 0)';
    var n = [16, 33, 63], d = [104, 66, 98], m = [230, 238, 246];
    wh.style.setProperty('--w', b > 0 ? rgb(d, m, b) : rgb(n, d, a)); var light = b > 0.52; wh.style.setProperty('--wf', light ? '#0d1a2b' : '#eaf0f8'); el._ground = light ? 'day' : 'night';
  });

  // Handy Arsenal: the picture takes over the screen.
  var game = $('.thirty img');
  scene('.thirty', function (p, el) {
    var q = ease(span(p, 0.1, 0.8)), s = small.matches;
    game.style.setProperty('--z', mix(s ? 0.7 : 0.4, 1, q)); game.style.setProperty('--x', mix(s ? -5 : -3.6, 0, q) + '%');
  });

  /* ---- one loop, asleep unless something is moving ---- */
  var running = false;
  function frame() {
    var busy = false, h = innerHeight;
    scenes.forEach(function (s) {
      var r = s.el.getBoundingClientRect(); s.to = clamp(-r.top / Math.max(1, r.height - h), 0, 1);
      if (r.bottom < -h || r.top > 2 * h) { if (s.p !== s.to) { s.p = s.to; s.draw(s.p, s.el); } return; }
      var next = s.p < 0 ? s.to : s.p + (s.to - s.p) * 0.2; if (Math.abs(s.to - next) < 0.0004) next = s.to;
      if (next !== s.p || s.force) { s.p = next; s.force = false; s.draw(next, s.el); }
      if (next !== s.to) busy = true;
    });
    header();
    if (busy) requestAnimationFrame(frame); else running = false;
  }
  function kick(force) { if (force === true) scenes.forEach(function (s) { s.force = true; }); if (!running) { running = true; requestAnimationFrame(frame); } }
  addEventListener('scroll', kick, { passive: true }); addEventListener('resize', function () { kick(true); });
  if (document.fonts) document.fonts.ready.then(function () { kick(true); });
  kick(true);
})();
