(function () {
  'use strict';
  var root = document.documentElement, zh = root.lang.indexOf('zh') === 0;
  var all = function (s, el) { return [].slice.call((el || document).querySelectorAll(s)); };

  // Light and dark. Follows the system until someone chooses.
  var theme = document.querySelector('.theme'), dark = matchMedia('(prefers-color-scheme: dark)');
  function isDark() { return root.dataset.theme ? root.dataset.theme === 'dark' : dark.matches; }
  function label() { theme.setAttribute('aria-label', isDark() ? (zh ? '切換成淺色' : 'Use light theme') : (zh ? '切換成深色' : 'Use dark theme')); }
  if (theme) {
    theme.hidden = false; label(); dark.addEventListener('change', label);
    theme.addEventListener('click', function () {
      root.dataset.theme = isDark() ? 'light' : 'dark'; label();
      try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
    });
  }

  // Screens: click a name, or use the arrow keys, to see another one.
  all('.shots').forEach(function (fig) {
    var list = fig.querySelector('.tabs'); if (!list) return;
    var tabs = all('button', list), imgs = all('.stage img', fig);
    list.hidden = false;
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

  // Copy the email address.
  var copy = document.querySelector('#copy'), said = document.querySelector('#copied');
  if (copy && navigator.clipboard) {
    copy.hidden = false;
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText('ethanyen@gapp.nthu.edu.tw').then(function () { said.textContent = zh ? '已複製' : 'Copied'; }, function () { said.textContent = zh ? '無法複製，請直接選取上面的地址' : 'Couldn’t copy. Select the address above instead.'; });
    });
  }

  // Mark the part of the page you are reading.
  var links = all('.bar nav a[href^="#"]'), waiting = false;
  if (!links.length) return;
  var spots = links.map(function (a) { return document.querySelector(a.getAttribute('href')); });
  function mark() {
    waiting = false; var on = -1;
    spots.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < innerHeight * 0.4) on = i; });
    if (innerHeight + scrollY >= root.scrollHeight - 4) on = links.length - 1;
    links.forEach(function (a, i) { if (i === on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  addEventListener('scroll', function () { if (!waiting) { waiting = true; requestAnimationFrame(mark); } }, { passive: true });
  mark();
})();
