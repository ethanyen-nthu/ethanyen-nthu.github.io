// The Story globe: turns from one home to the next as the page scrolls.
// The list beside it holds all the words, so the page reads the same without this file.
import { geoOrthographic, geoPath, geoInterpolate, geoDistance, geoGraticule10 } from 'd3-geo';
import land from './land.json';

const list = document.getElementById('places');
const canvas = document.getElementById('globe');
const items = [...list.children];
const at = items.map(li => [Number(li.dataset.lon), Number(li.dataset.lat)]);
const names = items.map(li => li.querySelector('.place').textContent);
const legs = at.slice(1).map((p, i) => geoInterpolate(at[i], p));
const still = matchMedia('(prefers-reduced-motion: reduce)');
const css = getComputedStyle(document.documentElement);
const color = n => css.getPropertyValue(n).trim();
const C = { sea: color('--deep'), land: color('--globe-land'), grid: color('--globe-grid'), route: color('--lemon'), text: color('--on-deep') };
const ctx = canvas.getContext('2d');
const projection = geoOrthographic().clipAngle(90).precision(0.6);
const path = geoPath(projection, ctx);
const grid = geoGraticule10();
let size = 0, dpr = 1, queued = false, seen = false, lastPos = -1, active = -1;

document.getElementById('story').classList.add('with-globe');

function resize() {
  size = canvas.clientWidth; dpr = Math.min(devicePixelRatio || 1, 2);
  canvas.width = canvas.height = Math.round(size * dpr);
  lastPos = -1; ask();
}
// Where we are in the trip: 2.4 means 40% of the way from stop 2 to stop 3.
function position() {
  const line = innerHeight * (innerWidth <= 820 ? 0.72 : 0.5);
  const mid = items.map(li => { const r = li.getBoundingClientRect(); return r.top + r.height / 2; });
  if (line <= mid[0]) return 0;
  for (let i = 1; i < mid.length; i++) if (line <= mid[i]) return i - 1 + (line - mid[i - 1]) / (mid[i] - mid[i - 1]);
  return mid.length - 1;
}
const ease = t => { t = Math.min(1, Math.max(0, (t - 0.15) / 0.7)); return t * t * (3 - 2 * t); };

function draw() {
  queued = false;
  if (!seen || !size) return;
  const raw = position();
  const now = Math.round(raw);
  if (now !== active) {
    active = now;
    items.forEach((li, i) => li.classList.toggle('here', i === now));
  }
  let i = Math.min(Math.floor(raw), legs.length - 1), t = ease(raw - i);
  if (still.matches) { i = Math.max(0, now - 1); t = now === 0 ? 0 : 1; }
  const pos = i + t;
  if (Math.abs(pos - lastPos) < 0.0005) return;
  lastPos = pos;

  const here = legs[i](t), far = geoDistance(at[i], at[i + 1]) / Math.PI;
  const R = size * 0.47 * (1 - 0.16 * Math.sin(Math.PI * t) * Math.min(1, far * 2));
  projection.rotate([-here[0], -here[1] * 0.75, 0]).scale(R).translate([size / 2, size / 2]);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, size, size);
  ctx.lineJoin = ctx.lineCap = 'round';
  ctx.beginPath(); path({ type: 'Sphere' }); ctx.fillStyle = C.sea; ctx.fill();
  ctx.beginPath(); path(grid); ctx.strokeStyle = C.grid; ctx.lineWidth = 0.75; ctx.stroke();
  ctx.beginPath(); path(land); ctx.fillStyle = C.land; ctx.fill();
  legs.forEach((leg, n) => {
    if (n > i) return;
    const end = n < i ? 1 : t, pts = [];
    if (end <= 0) return;
    for (let k = 0; k <= 48; k++) pts.push(leg(end * k / 48));
    ctx.beginPath(); path({ type: 'LineString', coordinates: pts });
    ctx.globalAlpha = n === i ? 1 : 0.45; ctx.strokeStyle = C.route; ctx.lineWidth = Math.max(2.5, size / 170); ctx.stroke(); ctx.globalAlpha = 1;
  });
  const dot = (p, r) => { const q = projection(p); ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 7); ctx.fillStyle = C.route; ctx.fill(); return q; };
  at.forEach((p, n) => { if (n <= i && geoDistance(p, here) < 1.45) dot(p, size / 130); });
  const q = dot(here, size / 62);
  if (t < 0.02 || t > 0.98) {
    ctx.font = `700 ${Math.max(17, size / 24)}px "Familjen Grotesk", sans-serif`;
    ctx.fillStyle = C.text; ctx.strokeStyle = C.sea; ctx.lineWidth = 6; ctx.textBaseline = 'middle';
    const label = names[t < 0.5 ? i : i + 1], x = q[0] + size / 38;
    ctx.strokeText(label, x, q[1]); ctx.fillText(label, x, q[1]);
  }
}
function ask() { if (!queued) { queued = true; requestAnimationFrame(draw); } }
new IntersectionObserver(e => { seen = e[0].isIntersecting; ask(); }, { rootMargin: '200px' }).observe(document.getElementById('story'));
new ResizeObserver(resize).observe(canvas);
addEventListener('scroll', ask, { passive: true });
still.addEventListener('change', () => { lastPos = -1; ask(); });
document.fonts.ready.then(() => { lastPos = -1; ask(); });
