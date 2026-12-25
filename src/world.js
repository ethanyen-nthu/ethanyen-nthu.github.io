// One set of about 14,000 solid blocks sits behind the page and rebuilds itself into a new thing for each scene.
// All movement happens in the vertex shader; this file works out where the page is and what to build.
// Everything it shows is also in the HTML, so the page reads the same if this never runs.
import {
  WebGLRenderer, Scene, PerspectiveCamera, InstancedBufferGeometry, InstancedBufferAttribute, BoxGeometry, Mesh, ShaderMaterial,
  DataTexture, RGBAFormat, FloatType, UnsignedByteType, NearestFilter, Matrix3, Matrix4, Vector3, Vector2, Color, ColorManagement, Euler,
} from 'three';

ColorManagement.enabled = false;                    // colours are written as they should look
const N = 14000, W = 256, ROWS = Math.ceil(N / W);
const NAMES = ['void', 'name', 'record', 'dagger', 'taiwan', 'cup', 'first', 'globe', 'hello', 'nihao', 'ahoj'];
const SLOT = Object.fromEntries(NAMES.map((n, i) => [n, i]));
const $ = s => document.querySelector(s);
const still = matchMedia('(prefers-reduced-motion: reduce)');
const PAL = { lemon: [243, 238, 98], coral: [255, 112, 84], mint: [124, 236, 184], amber: [255, 168, 64], sky: [126, 212, 250], cream: [250, 246, 232], ink: [16, 40, 45] };

// ---------- what to build in each scene, and where (fractions of the screen: x, y from the middle, width, height)
const KEYS = [
  { el: '.hero',              shape: 'name',   bg: '#052e34', L: [0, .2, .9, .46],     P: [0, .27, .88, .36], rot: [-.1, 0, 0] },
  { el: '#lyricbar .cover',   shape: 'record', bg: '#4a1016', L: [0, .1, .7, .74],     P: [0, .1, .95, .5],   rot: [-.75, .35, 0] },
  { el: '#lyricbar .card',    shape: 'record', bg: '#4a1016', L: [-.26, 0, .42, .8],   P: [0, .3, .8, .34],   rot: [-.35, .55, 0] },
  { el: '#arsenal .cover',    shape: 'dagger', bg: '#ff9d3c', L: [0, .09, .9, .98],     P: [0, .12, .9, .62],  rot: [.1, .5, -.95] },
  { el: '#arsenal .card',     shape: 'dagger', bg: '#ff9d3c', L: [.27, 0, .4, .92],    P: [0, .28, .8, .4],   rot: [0, -.6, .2] },
  { el: '#ecoatlas .cover',   shape: 'taiwan', bg: '#aee9ff', L: [0, .1, .8, .84],     P: [0, .13, .9, .6],   rot: [-.75, 0, -.35] },
  { el: '#ecoatlas .card',    shape: 'taiwan', bg: '#aee9ff', L: [-.27, 0, .4, .9],    P: [0, .3, .8, .38],   rot: [-.25, .35, 0] },
  { el: '#transform3d .cover', shape: 'cup',   bg: '#17151c', L: [0, .08, .7, .66],    P: [0, .13, .9, .56],  rot: [.35, -.4, .12] },
  { el: '#transform3d .card', shape: 'cup',    bg: '#17151c', L: [.27, 0, .4, .84],    P: [0, .3, .8, .38],   rot: [.2, 2.4, -.1] },
  { el: '#leading .cover',    shape: 'first',  bg: '#c4271d', L: [0, .12, .8, .5],     P: [0, .13, .9, .5],   rot: [-.15, .3, 0] },
  { el: '#story .open',       shape: 'globe',  bg: '#f0ec62', L: [.24, -.08, .46, .8], P: [0, -.2, .86, .46], rot: null },
  { el: '#places',            shape: 'globe',  bg: '#f0ec62', L: [.24, -.03, .48, .82], P: [0, .2, .86, .46], rot: null },
  { el: '#contact .cover',    shape: 'hello',  bg: '#052e34', L: [0, .1, .9, .56],     P: [0, .1, .88, .4],   rot: [-.12, 0, 0] },
  { el: '#contact .last',     shape: 'hello',  bg: '#052e34', L: [0, .72, .9, .56],    P: [0, .72, .88, .4],  rot: [-.5, 0, 0] },
];

// ---------- shapes
const pos = new Float32Array(W * ROWS * NAMES.length * 4), col = new Uint8Array(W * ROWS * NAMES.length * 4);
const info = NAMES.map(() => ({ size: 0, hw: 1, hh: 1, ready: false }));
let texP, texC;
function put(name, pts, size) {                     // pts: [x, y, z, r, g, b, extra]
  const s = SLOT[name], o = s * W * ROWS * 4; let hw = 0, hh = 0;
  col.fill(0, o, o + W * ROWS * 4);
  for (let i = pts.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [pts[i], pts[j]] = [pts[j], pts[i]]; }
  for (let i = 0; i < Math.min(N, pts.length); i++) {
    const p = pts[i], k = o + i * 4;
    pos[k] = p[0]; pos[k + 1] = p[1]; pos[k + 2] = p[2]; pos[k + 3] = p[6] || 0;
    col[k] = p[3]; col[k + 1] = p[4]; col[k + 2] = p[5]; col[k + 3] = 255;
    hw = Math.max(hw, Math.abs(p[0])); hh = Math.max(hh, Math.abs(p[1]));
  }
  // blocks this shape does not need shrink away where a used block sits
  for (let i = pts.length; i < N; i++) { const a = o + (i % pts.length) * 4, k = o + i * 4; for (let c = 0; c < 4; c++) pos[k + c] = pos[a + c]; for (let c = 0; c < 3; c++) col[k + c] = col[a + c]; }
  info[s] = { size, hw: hw + size / 2, hh: hh + size / 2, ready: true };
  if (texP) texP.needsUpdate = texC.needsUpdate = true;
}
function words(name, lines, colors, depth = 6, most = 52) {
  for (let rows = most; rows > 8; rows -= 2) {
    const c = document.createElement('canvas'), x = c.getContext('2d', { willReadFrequently: true }), font = `${rows}px "Dela Gothic One"`;
    x.font = font; const w = Math.ceil(Math.max(...lines.map(l => x.measureText(l).width))) + 4, lh = Math.ceil(rows * .98), h = lh * lines.length + 6;
    c.width = w; c.height = h; x.font = font; x.textBaseline = 'alphabetic'; x.fillStyle = '#000';
    const who = new Int16Array(w * h).fill(-1); let n = 0;
    lines.forEach((l, li) => { const base = lh * li + rows * .88; let left = (w - x.measureText(l).width) / 2;
      for (const ch of l) { x.clearRect(0, 0, w, h); x.fillText(ch, left, base); const d = x.getImageData(0, 0, w, h).data; for (let i = 0; i < w * h; i++) if (d[i * 4 + 3] > 120) who[i] = n; left += x.measureText(ch).width; n++; } });
    let y0 = h, y1 = 0, x0 = w, x1 = 0; for (let i = 0; i < w * h; i++) if (who[i] >= 0) { const a = i % w, b = Math.floor(i / w); y0 = Math.min(y0, b); y1 = Math.max(y1, b); x0 = Math.min(x0, a); x1 = Math.max(x1, a); }
    const at = (a, b) => a < 0 || b < 0 || a >= w || b >= h ? -1 : who[b * w + a], size = 2 / (x1 - x0 + 1), pts = [];
    for (let b = y0; b <= y1; b++) for (let a = x0; a <= x1; a++) { const v = at(a, b); if (v < 0) continue;
      const edge = at(a - 1, b) < 0 || at(a + 1, b) < 0 || at(a, b - 1) < 0 || at(a, b + 1) < 0, k = colors[v % colors.length];
      for (let z = 0; z < depth; z++) if (z === depth - 1 || edge) { const f = z === depth - 1 ? 1 : .62; pts.push([(a - (x0 + x1) / 2) * size, ((y0 + y1) / 2 - b) * size, (z - (depth - 1) / 2) * size, k[0] * f, k[1] * f, k[2] * f]); } }
    if (pts.length <= N) { put(name, pts, size); return; }
  }
}
function record() {                                 // LyricBar: a record in its album colours, with sound bars round the rim
  const size = .031, pts = [], sun = [[255, 178, 66], [255, 104, 92], [92, 52, 150]];
  for (let y = -1; y <= 1; y += size) for (let x = -1; x <= 1; x += size) {
    const r = Math.hypot(x, y); if (r > 1 || r < .05) continue;
    const g = (x + y) / 2.4 + .5, c = r < .36 ? sun[0].map((v, i) => { const a = g < .5 ? sun[0][i] : sun[1][i], b = g < .5 ? sun[1][i] : sun[2][i], t = (g * 2) % 1; return a + (b - a) * t; }) : (Math.floor(r / size / 1.5) % 3 ? [36, 22, 40] : [92, 62, 96]);
    pts.push([x, y, r < .36 ? size : 0, ...c]); pts.push([x, y, -size, 30, 16, 30]); }
  const bars = 84, tall = 26, P = [PAL.lemon, PAL.amber, PAL.coral, PAL.sky, PAL.mint];
  for (let b = 0; b < bars; b++) for (let k = 0; k < tall; k++) for (let w = 0; w < 2; w++) { const a = b / bars * Math.PI * 2 + (w - .5) * .03, r = 1.08 + k * size; pts.push([Math.cos(a) * r, Math.sin(a) * r, 0, ...P[Math.min(4, Math.floor(k / 5))], 1 + b + k / tall * .98]); }
  put('record', pts, size); info[SLOT.record].hw = info[SLOT.record].hh = 1.55;
}
async function baked(name) {
  if (info[SLOT[name]].ready || info[SLOT[name]].wait) return; info[SLOT[name]].wait = true;
  try {
    const b = await (await fetch(`/models/${name}.blocks`)).arrayBuffer(), d = new DataView(b), n = d.getUint32(0, true), pts = [];
    for (let i = 0; i < n; i++) { const o = 16 + i * 12; pts.push([d.getInt16(o, true) / 12000, d.getInt16(o + 2, true) / 12000, d.getInt16(o + 4, true) / 12000, d.getUint8(o + 8), d.getUint8(o + 9), d.getUint8(o + 10), d.getUint16(o + 6, true) / 4096]); }
    put(name, pts, d.getFloat32(4, true));
  } catch (e) { info[SLOT[name]].wait = false; }
}

// ---------- shader
const vertexShader = `
precision highp float; precision highp sampler2D;
uniform sampler2D tP, tC; uniform float uA, uB, uMix, uSizeA, uSizeB, uFitA, uFitB, uTime, uTrip, uBurst, uHold, uShock, uShockAmp, uPush;
uniform mat3 uRA, uRB; uniform vec3 uAt, uHoldAt, uShockAt; uniform vec2 uPtr; uniform vec2 uModeA, uModeB;
attribute float aId; attribute vec4 aRnd;
varying vec3 vC; varying vec3 vN;
ivec2 cell(float s){ int i = int(aId + .5); return ivec2(i % ${W}, i / ${W} + int(s + .5) * ${ROWS}); }
mat3 spin(vec3 a, float t){ float c = cos(t), s = sin(t), o = 1. - c; return mat3(o*a.x*a.x+c, o*a.x*a.y+a.z*s, o*a.z*a.x-a.y*s, o*a.x*a.y-a.z*s, o*a.y*a.y+c, o*a.y*a.z+a.x*s, o*a.z*a.x+a.y*s, o*a.y*a.z-a.x*s, o*a.z*a.z+c); }
float shown(vec2 mode, float w){                       // mode.x: sound bars, mode.y: globe
  if (mode.x > .5 && w > .5) { float b = floor(w) - 1., k = fract(w); float l = .16 + .5 * abs(sin(uTime * 2.1 + b * .47)) * (.45 + .55 * abs(sin(uTime * 3.3 + b * 1.31))) + .22 * abs(sin(uTime * 5.7 + b * 2.7)); return smoothstep(-.02, .03, l - k); }
  if (mode.y > .5 && w > .5) return smoothstep(-.004, .02, uTrip - (w - 1.));
  return 1.; }
mat3 facing(vec2 mode, vec3 p){ if (mode.y < .5) return mat3(1.); vec3 n = normalize(p), u = normalize(cross(vec3(0., 1., .001), n)); return mat3(u, cross(n, u), n); }
void main(){
  vec4 a = texelFetch(tP, cell(uA), 0), b = texelFetch(tP, cell(uB), 0), ca = texelFetch(tC, cell(uA), 0), cb = texelFetch(tC, cell(uB), 0);
  float late = aRnd.w * .5, m = smoothstep(late, late + .5, uMix), fly = sin(3.14159 * m) * uBurst;
  vec3 dir = normalize(aRnd.xyz - .5 + 1e-4);
  vec3 p = mix(uRA * a.xyz * uFitA, uRB * b.xyz * uFitB, m) + uAt;
  p += fly * (dir * (2.2 + 4.5 * aRnd.w) + vec3(-p.y, p.x, 0.) * .5 + vec3(0., 0., 3.2 + 5. * aRnd.x));
  // the pointer pushes blocks aside
  vec2 away = p.xy - uPtr; float near = uPush * exp(-dot(away, away) / 1.1);
  p += vec3(normalize(away + 1e-4) * near * .95, near * 1.7 * (.4 + aRnd.y));
  // holding crushes everything into a ball; letting go blows it apart
  float pull = smoothstep(aRnd.w * .45, aRnd.w * .45 + .55, uHold);
  vec3 ball = uHoldAt + dir * (.95 * pow(aRnd.x, .34) + .06 * sin(uTime * 40. + aRnd.y * 50.) * uHold);
  p = mix(p, ball, pull);
  vec3 out3 = p - uShockAt; float far = length(out3), t = max(0., uShock - far * .035), kick = uShockAmp * 6. * t * exp(-2.7 * t);
  p += (normalize(out3 + dir * 1.6) + vec3(0., 0., .9 * aRnd.y)) * kick * (.6 + 1.6 * aRnd.w) * exp(-far * .06);
  float s = mix(uSizeA * uFitA * step(.5, ca.a) * shown(uModeA, a.w), uSizeB * uFitB * step(.5, cb.a) * shown(uModeB, b.w), m);
  s = mix(s, max(s, .075), clamp(fly * .6, 0., 1.)) * (1. + fly * .5);
  mat3 R = m < .5 ? uRA * facing(uModeA, a.xyz) : uRB * facing(uModeB, b.xyz);
  R = spin(dir, (fly * 7. + kick * 2.4 + near * 2.2 + pull * 5.) * (.4 + aRnd.z)) * R;
  vN = R * normal; vC = mix(ca.rgb, cb.rgb, m);
  gl_Position = projectionMatrix * viewMatrix * vec4(p + R * position * s, 1.);
}`;
const fragmentShader = `
precision highp float; varying vec3 vC; varying vec3 vN;
void main(){ vec3 n = normalize(vN); float key = max(0., dot(n, normalize(vec3(-.35, .75, .65)))), side = max(0., dot(n, normalize(vec3(.9, -.1, .3))));
  gl_FragColor = vec4(vC * (.5 + .62 * key) + vC * side * .1, 1.); }`;

// ---------- set up
const canvas = $('#world');
let gl, cam, scene, mat, dpr = 1, vw = 0, vh = 0, tall = false, keys = [];
const ptr = new Vector2(99, 99), ptrTo = new Vector2(99, 99), tmp = new Color(), bgA = new Color(), bgB = new Color();
let k = 0, last = 0, clock = 0, paused = still.matches, running = false, dirty = true, visible = true;
let hold = 0, holding = false, shock = 9, slow = 0, frames = 0, greet = 'hello', trip = 0, push = 0;
let swap = { from: 'void', to: 'name', t: 0, on: !still.matches, secs: 2.3 };

const root = document.documentElement;
function start() {
  gl = new WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  gl.outputColorSpace = 'srgb-linear';
  scene = new Scene(); cam = new PerspectiveCamera(34, 1, .5, 60);
  const make = (d, type, C) => { const t = new DataTexture(d, W, ROWS * NAMES.length, RGBAFormat, type); t.minFilter = t.magFilter = NearestFilter; t.needsUpdate = true; return t; };
  texP = make(pos, FloatType); texC = make(col, UnsignedByteType);
  const box = new BoxGeometry(.94, .94, .94), g = new InstancedBufferGeometry(); g.index = box.index; g.setAttribute('position', box.attributes.position); g.setAttribute('normal', box.attributes.normal);
  const id = new Float32Array(N), rnd = new Float32Array(N * 4); for (let i = 0; i < N; i++) { id[i] = i; for (let c = 0; c < 4; c++) rnd[i * 4 + c] = Math.random(); }
  g.setAttribute('aId', new InstancedBufferAttribute(id, 1)); g.setAttribute('aRnd', new InstancedBufferAttribute(rnd, 4)); g.instanceCount = N;
  const f = v => ({ value: v });
  mat = new ShaderMaterial({ vertexShader, fragmentShader, uniforms: { tP: f(texP), tC: f(texC), uA: f(0), uB: f(1), uMix: f(0), uSizeA: f(0), uSizeB: f(0), uFitA: f(1), uFitB: f(1), uTime: f(0), uTrip: f(0), uBurst: f(1), uHold: f(0), uShock: f(9), uShockAmp: f(0), uPush: f(0), uRA: f(new Matrix3()), uRB: f(new Matrix3()), uAt: f(new Vector3()), uHoldAt: f(new Vector3()), uShockAt: f(new Vector3()), uPtr: f(ptr), uModeA: f(new Vector2()), uModeB: f(new Vector2()) } });
  const mesh = new Mesh(g, mat); mesh.frustumCulled = false; scene.add(mesh);
}
const H = 10;                                       // the screen is 10 units tall where the blocks stand
function measure() {
  vw = innerWidth; vh = innerHeight; tall = vw < 821;
  const h = canvas.clientHeight || vh; gl.setPixelRatio(Math.min(devicePixelRatio || 1, tall ? 1.75 : 1.75) * dprScale); gl.setSize(vw, h, false);
  cam.aspect = vw / h; cam.position.set(0, 0, H * (h / vh) / 2 / Math.tan(17 * Math.PI / 180)); cam.position.y = -(h / vh - 1) * H / 2; cam.updateProjectionMatrix();
  const end = Math.max(1, document.documentElement.scrollHeight - vh);
  keys = KEYS.map(q => { const r = $(q.el).getBoundingClientRect(), top = r.top + scrollY, part = Math.min(r.height, vh) / 2; return { ...q, a: Math.min(end, top + part - vh / 2), b: Math.min(end, top + r.height - part - vh / 2) }; });
  dirty = true;
}
let dprScale = 1;
const smooth = t => t * t * (3 - 2 * t), clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
function target() {
  const y = scrollY; if (y <= keys[0].b) return 0;
  for (let i = 1; i < keys.length; i++) { if (y < keys[i].a) return i - 1 + clamp((y - keys[i - 1].b) / Math.max(1, keys[i].a - keys[i - 1].b)); if (y <= keys[i].b) return i; }
  return keys.length - 1;
}

// ---------- the trip round the world
const homes = [...document.querySelectorAll('#places li')], at = homes.map(li => [Number(li.dataset.lon) * Math.PI / 180, Number(li.dataset.lat) * Math.PI / 180]);
const ball = ([a, b]) => new Vector3(Math.cos(b) * Math.sin(a), Math.sin(b), Math.cos(b) * Math.cos(a));
let here = -1;
function tripTo() {
  const line = vh * (tall ? .7 : .52), mid = homes.map(li => { const r = li.getBoundingClientRect(); return r.top + r.height / 2; });
  let v = mid.length - 1; if (line <= mid[0]) v = 0; else for (let i = 1; i < mid.length; i++) if (line <= mid[i]) { v = i - 1 + smooth(clamp(((line - mid[i - 1]) / (mid[i] - mid[i - 1]) - .12) / .76)); break; }
  const n = Math.round(v); if (n !== here) { here = n; homes.forEach((li, i) => li.classList.toggle('here', i === n)); }
  return still.matches ? n : v;
}
function globeTurn(out) {
  const i = Math.min(Math.floor(trip), at.length - 2), t = trip - i, a = ball(at[i]), b = ball(at[i + 1]), w = Math.acos(clamp(a.dot(b), -1, 1)) || 1e-4;
  const p = a.multiplyScalar(Math.sin((1 - t) * w) / Math.sin(w)).add(b.multiplyScalar(Math.sin(t * w) / Math.sin(w))), lon = Math.atan2(p.x, p.z), lat = Math.asin(clamp(p.y, -1, 1));
  return out.makeRotationFromEuler(new Euler(lat * .8, 0, 0)).multiply(new Matrix4().makeRotationY(-lon));
}

const m4 = new Matrix4(), e = new Euler();
function turn(key, name, uni) {
  if (name === 'globe') globeTurn(m4);
  else { const r = key.rot || [0, 0, 0], s = paused ? 0 : Math.sin(clock * .5) * .07;
    m4.makeRotationFromEuler(e.set(r[0] - look.y * .16, r[1] + look.x * .3 + s, r[2]));
    if (name === 'record') m4.multiply(new Matrix4().makeRotationZ(-clock * .55)); }
  uni.value.setFromMatrix4(m4);
}
const look = new Vector2(), lookTo = new Vector2();
function box(key) { const r = tall ? key.P : key.L, aspect = vw / vh; return { x: r[0] * H * aspect, y: r[1] * H, w: r[2] * H * aspect, h: r[3] * H }; }
const fit = (b, name) => { const s = info[SLOT[name]]; return Math.min(b.w / 2 / s.hw, b.h / 2 / s.hh); };

function frame(now) {
  if (!running) return;
  const dt = clamp((now - last) / 1000, .001, .05); last = now;
  if (!paused) clock += dt;
  const calm = still.matches, want = target();
  const k0 = k; k = calm ? Math.round(want) : k + (want - k) * (1 - Math.exp(-dt * 6.5)); if (Math.abs(want - k) < .0004) k = want;
  const tr = tripTo(), t0 = trip; trip = calm ? tr : trip + (tr - trip) * (1 - Math.exp(-dt * 8));
  look.lerp(lookTo, 1 - Math.exp(-dt * 5)); ptr.lerp(ptrTo, 1 - Math.exp(-dt * 14));
  push += ((ptrTo.x < 90 && !calm ? 1 : 0) - push) * (1 - Math.exp(-dt * 6));
  hold += holding ? dt / 1.1 * (1 - hold * .55) : -hold * (1 - Math.exp(-dt * 16)); hold = clamp(hold); shock += dt;

  const i = Math.min(Math.floor(k), keys.length - 2), t = k - i, A = keys[i], B = keys[i + 1], ease = smooth(clamp((t - .08) / .84));
  let a = A.shape === 'hello' ? greet : A.shape, b = B.shape === 'hello' ? greet : B.shape, mix = a === b ? 0 : ease;
  let KA = A, KB = B;
  if (swap.on) { swap.t += dt / swap.secs; a = swap.from; b = swap.to; mix = clamp(swap.t); KA = KB = ease > .5 ? B : A; if (swap.t >= 1) swap.on = false; }
  [a, b, (keys[i + 2] || B).shape].forEach(n => { if (['dagger', 'taiwan', 'cup', 'globe'].includes(n)) baked(n); });
  if (!info[SLOT[a]].ready) a = b; if (!info[SLOT[b]].ready) b = a;
  const ba = box(A), bb = box(B), u = mat.uniforms;
  u.uA.value = SLOT[a]; u.uB.value = SLOT[b]; u.uMix.value = mix; u.uSizeA.value = info[SLOT[a]].size; u.uSizeB.value = info[SLOT[b]].size;
  const fa = fit(swap.on ? (ease > .5 ? bb : ba) : ba, a), fb = fit(swap.on ? (ease > .5 ? bb : ba) : bb, b);
  if (a === b && !swap.on) u.uFitA.value = u.uFitB.value = fa + (fb - fa) * ease; else { u.uFitA.value = fa; u.uFitB.value = fb; }
  if (a === 'void') u.uFitA.value = 1;
  turn(KA, a, u.uRA); turn(KB, b, u.uRB);
  if (a === b && !swap.on && a !== 'globe') { const ra = A.rot || B.rot || [0, 0, 0], rb = B.rot || ra; turn({ rot: ra.map((v, n) => v + (rb[n] - v) * ease) }, a, u.uRA); u.uRB.value.copy(u.uRA.value); }
  u.uAt.value.set(ba.x + (bb.x - ba.x) * ease, ba.y + (bb.y - ba.y) * ease, 0);
  u.uModeA.value.set(+(a === 'record'), +(a === 'globe')); u.uModeB.value.set(+(b === 'record'), +(b === 'globe'));
  u.uTrip.value = trip; u.uTime.value = clock; u.uBurst.value = calm ? 0 : 1; u.uHold.value = hold; u.uShock.value = shock; u.uPush.value = push * (1 - hold);
  tmp.lerpColors(bgA.set(A.bg), bgB.set(B.bg), ease); gl.setClearColor(tmp, 1); gl.render(scene, cam);

  // slower machines get fewer pixels, not fewer frames
  if (dt < .05 || frames > 8) { slow = slow * .94 + dt * .06; if (++frames > 50 && slow > .026 && dprScale > .5) { dprScale *= .75; frames = 0; measure(); } }
  const busy = !paused || holding || swap.on || hold > .001 || shock < 4 || Math.abs(k - k0) > 1e-5 || Math.abs(trip - t0) > 1e-5 || dirty; dirty = false;
  if (visible && !document.hidden && busy) requestAnimationFrame(frame); else running = false;
}
function wake() { if (!running && visible && !document.hidden) { running = true; last = performance.now(); requestAnimationFrame(frame); } }

// ---------- hands
const spot = (x, y) => new Vector2((x / vw - .5) * H * vw / vh, (.5 - y / vh) * H);
const inert = t => t.closest && t.closest('a,button,input,label,.card,.solid,.bar');
function boom(p, amp) { const u = mat.uniforms; u.uShockAt.value.set(p.x, p.y, 0); u.uShockAmp.value = amp; shock = 0; wake(); }
const nextHello = () => { const l = ['hello', 'nihao', 'ahoj'], n = l[(l.indexOf(greet) + 1) % 3]; swap = { from: greet, to: n, t: 0, on: !still.matches, secs: 1.5 }; greet = n; dirty = true; wake(); };
const atEnd = () => k > keys.length - 2.4;
function hands() {
  addEventListener('pointermove', ev => { if (ev.pointerType !== 'mouse') return; ptrTo.copy(spot(ev.clientX, ev.clientY)); if (ptr.x > 90) ptr.copy(ptrTo); lookTo.set(ev.clientX / vw * 2 - 1, 1 - ev.clientY / vh * 2); if (holding) mat.uniforms.uHoldAt.value.set(ptrTo.x, ptrTo.y, 1.5); wake(); }, { passive: true });
  document.addEventListener('pointerleave', () => { ptrTo.set(99, 99); ptr.set(99, 99); lookTo.set(0, 0); });
  addEventListener('pointerdown', ev => { if (ev.button || inert(ev.target) || still.matches) return; const p = spot(ev.clientX, ev.clientY); if (ev.pointerType === 'mouse') getSelection().removeAllRanges(), ev.preventDefault(); holding = true; mat.uniforms.uHoldAt.value.set(p.x, p.y, 1.5); wake(); });
  const drop = ev => { if (!holding) return; holding = false; if (ev.type === 'pointercancel') return; boom(spot(ev.clientX, ev.clientY), .9 + hold * 2.6); if (atEnd()) nextHello(); };
  addEventListener('pointerup', drop); addEventListener('pointercancel', drop);
  document.addEventListener('selectstart', ev => { if (holding) ev.preventDefault(); });
  const smash = $('#smash'), again = $('#again');
  smash.hidden = again.hidden = false;
  smash.addEventListener('click', () => { if (still.matches) return; const b = box(keys[0]); mat.uniforms.uHoldAt.value.set(b.x, b.y, 1.5); holding = true; wake(); setTimeout(() => { holding = false; boom({ x: b.x, y: b.y }, 3); }, 750); });
  if (still.matches) smash.hidden = true;
  again.addEventListener('click', nextHello);
  addEventListener('motion', ev => { paused = ev.detail; wake(); });
  addEventListener('scroll', wake, { passive: true }); addEventListener('visibilitychange', wake);
  const on = new Set(), io = new IntersectionObserver(l => { l.forEach(x => x.isIntersecting ? on.add(x.target) : on.delete(x.target)); visible = on.size > 0; wake(); }, { rootMargin: '10%' });
  document.querySelectorAll('.scene').forEach(s => io.observe(s));
}

(async () => {
  try {
    await Promise.all([document.fonts.load('40px "Dela Gothic One"', 'ETHAN'), document.fonts.load('40px "Dela Gothic One"', '你好')]);
    const five = [PAL.lemon, PAL.coral, PAL.mint, PAL.amber, PAL.sky];
    words('name', innerWidth < 821 ? ['ETHAN', 'YEN'] : ['ETHAN'], [...five, PAL.coral, PAL.lemon, PAL.mint]);
    const cloud = []; for (let i = 0; i < N; i++) { const p = five[i % 5], a = Math.random() * 6.283, r = 3 + Math.random() * 13; cloud.push([Math.cos(a) * r, Math.sin(a) * r, -14 + Math.random() * 30, ...p]); }
    put('void', cloud, .16); record(); words('first', ['1ST'], [PAL.amber, PAL.lemon, PAL.amber], 9);
    words('hello', ['HELLO'], five); words('nihao', ['你好'], [PAL.coral, PAL.lemon], 7, 84); words('ahoj', ['AHOJ'], [PAL.mint, PAL.sky, PAL.lemon, PAL.coral]);
    start();
  } catch (err) { root.classList.add('no-world'); return; }
  root.classList.add('has-world');
  if (!(navigator.connection && navigator.connection.saveData)) setTimeout(() => ['dagger', 'taiwan', 'cup', 'globe'].forEach(baked), 3500);
  measure(); k = target(); trip = tripTo(); if (k > .5) swap.on = false; hands(); wake();
  new ResizeObserver(() => { measure(); wake(); }).observe(document.body); addEventListener('resize', () => { measure(); wake(); });
  canvas.addEventListener('webglcontextlost', () => { root.classList.remove('has-world'); root.classList.add('no-world'); visible = false; });
  window.blocks = { state: () => ({ k, want: target(), trip, dprScale, slow, ready: info.map(x => x.ready) }), jump: () => { k = target(); trip = tripTo(); swap.on = false; wake(); } };
})();
