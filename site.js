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
  var end = t, pos = 0, last = 0, running = false;
  function draw() {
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
