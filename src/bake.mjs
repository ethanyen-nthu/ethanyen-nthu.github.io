// Turns the real things on the page into blocks: two Transform3D models, Taiwan's land cover, and the globe.
// Usage: node bake.mjs <folder with dagger.glb and cup.glb> <landcover-2023.png>
// File: uint32 count, float32 block size, float32 half width, float32 half height,
// then per block int16 x,y,z (value / 12000), uint16 extra (value / 4096), uint8 r,g,b,a.
import fs from 'fs';
import sharp from 'sharp';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import { geoContains, geoInterpolate } from 'd3-geo';
import { feature } from 'topojson-client';
const [models, cover] = process.argv.slice(2), MAX = 14000;
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

function save(name, pts, size) {
  for (let i = pts.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [pts[i], pts[j]] = [pts[j], pts[i]]; }
  let hw = 0, hh = 0; pts.forEach(p => { hw = Math.max(hw, Math.abs(p[0])); hh = Math.max(hh, Math.abs(p[1])); });
  const b = Buffer.alloc(16 + pts.length * 12);
  b.writeUInt32LE(pts.length, 0); b.writeFloatLE(size, 4); b.writeFloatLE(hw + size / 2, 8); b.writeFloatLE(hh + size / 2, 12);
  pts.forEach((p, i) => { const o = 16 + i * 12;
    for (let k = 0; k < 3; k++) b.writeInt16LE(Math.round(p[k] * 12000), o + k * 2);
    b.writeUInt16LE(Math.round((p[6] || 0) * 4096), o + 6);
    b[o + 8] = p[3]; b[o + 9] = p[4]; b[o + 10] = p[5]; b[o + 11] = 255; });
  fs.writeFileSync(`../models/${name}.blocks`, b); console.log(name, pts.length, size.toFixed(4), hw.toFixed(2), hh.toFixed(2), b.length);
}
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
async function model(name) {
  const doc = await io.read(`${models}/${name}.glb`), pts = [];
  for (const node of doc.getRoot().listNodes()) {
    if (!node.getMesh() || /outline/i.test(node.getMesh().getName())) continue; const M = node.getWorldMatrix();
    for (const prim of node.getMesh().listPrimitives()) {
      const P = prim.getAttribute('POSITION'), U = prim.getAttribute('TEXCOORD_0'), I = prim.getIndices(), mat = prim.getMaterial();
      const tex = mat && mat.getBaseColorTexture();
      const img = tex ? await sharp(Buffer.from(tex.getImage())).ensureAlpha().raw().toBuffer({ resolveWithObject: true }) : null;
      const n = I ? I.getCount() : P.getCount(), tri = [], v = k => { const e = P.getElement(I ? I.getScalar(k) : k, []); return [0, 1, 2].map(r => M[r] * e[0] + M[4 + r] * e[1] + M[8 + r] * e[2] + M[12 + r]); };
      const u = k => U ? U.getElement(I ? I.getScalar(k) : k, []) : [0, 0]; let sum = 0;
      for (let k = 0; k < n; k += 3) { const a = v(k), b = v(k + 1), c = v(k + 2), e = b.map((x, i) => x - a[i]), f = c.map((x, i) => x - a[i]);
        sum += Math.hypot(e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]); tri.push([sum, a, e, f, u(k), u(k + 1), u(k + 2)]); }
      const N = 700000; let t = 0;
      for (let s = 0; s < N; s++) { const at = (s + rnd()) / N * sum; while (tri[t][0] < at && t < tri.length - 1) t++;
        let a = rnd(), b = rnd(); if (a + b > 1) { a = 1 - a; b = 1 - b; } const T = tri[t];
        const q = T[1].map((x, i) => x + a * T[2][i] + b * T[3][i]); let c = [200, 200, 200];
        if (img) { const x = T[4][0] + a * (T[5][0] - T[4][0]) + b * (T[6][0] - T[4][0]), y = T[4][1] + a * (T[5][1] - T[4][1]) + b * (T[6][1] - T[4][1]), W = img.info.width, H = img.info.height;
          const o = (Math.min(H - 1, Math.max(0, Math.floor((y - Math.floor(y)) * H))) * W + Math.min(W - 1, Math.max(0, Math.floor((x - Math.floor(x)) * W)))) * 4; c = [img.data[o], img.data[o + 1], img.data[o + 2]]; }
        pts.push([...q, ...c]); }
    }
  }
  const lo = [0, 1, 2].map(k => pts.reduce((m, p) => Math.min(m, p[k]), 1e9)), hi = [0, 1, 2].map(k => pts.reduce((m, p) => Math.max(m, p[k]), -1e9));
  const S = 2 / Math.max(...hi.map((h, k) => h - lo[k])); let size = 0.012, cells;
  for (;; size *= 1.04) { cells = new Map();
    for (const p of pts) { const g = [0, 1, 2].map(k => Math.round((p[k] - (lo[k] + hi[k]) / 2) * S / size)), key = g.join(); let c = cells.get(key); if (!c) cells.set(key, c = [g, 0, 0, 0, 0]); c[1] += p[3]; c[2] += p[4]; c[3] += p[5]; c[4]++; }
    if (cells.size <= MAX) break; }
  save(name, [...cells.values()].map(c => [...c[0].map(x => x * size), c[1] / c[4], c[2] / c[4], c[3] / c[4]]), size);
}
await model('dagger'); await model('cup');

{ // Taiwan: every block is the most common 2023 land cover class under it. Towns stand taller.
  const { data, info } = await sharp(cover).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  const rows = 172, step = info.height / rows, cols = Math.round(info.width / step), size = 2 / rows, pts = [];
  const paint = { '67,156,110': [38, 150, 98], '153,173,80': [150, 186, 62], '240,216,110': [250, 214, 74], '232,109,95': [240, 84, 66], '153,153,153': [205, 196, 180], '139,210,232': [66, 150, 220] };
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const n = {}; let all = 0;
    for (let y = Math.floor(r * step); y < (r + 1) * step && y < info.height; y += 2) for (let x = Math.floor(c * step); x < (c + 1) * step && x < info.width; x += 2) { all++; const o = (y * info.width + x) * 4; if (data[o + 3]) { const k = `${data[o]},${data[o + 1]},${data[o + 2]}`; n[k] = (n[k] || 0) + 1; } }
    const best = Object.entries(n).sort((a, b) => b[1] - a[1])[0]; if (!best || Object.values(n).reduce((a, b) => a + b, 0) < all / 2) continue;
    const town = best[0] === '232,109,95', X = (c - cols / 2 + 0.5) * size, Y = (rows / 2 - r - 0.5) * size;
    for (let z = 0; z < (town ? 3 : 1); z++) pts.push([X, Y, z * size, ...(paint[best[0]] || [200, 200, 200])]); }
  save('taiwan', pts, size); }

{ // Globe: sea and land blocks, then the trips (extra = 1 + leg + how far along) and a tower for each home.
  const w = JSON.parse(fs.readFileSync('node_modules/world-atlas/land-50m.json')), land = feature(w, w.objects.land), pts = [], N = 12000, size = 0.034;
  const xyz = (lon, lat, r) => { const a = lon * Math.PI / 180, b = lat * Math.PI / 180; return [Math.cos(b) * Math.sin(a) * r, Math.sin(b) * r, Math.cos(b) * Math.cos(a) * r]; };
  for (let i = 0; i < N; i++) { const y = 1 - 2 * (i + 0.5) / N, lat = Math.asin(y) * 180 / Math.PI, lon = ((i * 137.50776405) % 360) - 180;
    const on = geoContains(land, [lon, lat]), ice = on && (lat < -62 || (lat > 62 && lon > -56 && lon < -20)), j = (rnd() - 0.5) * 18;
    pts.push([...xyz(lon, lat, on ? 1.012 : 0.985), ...(ice ? [240, 246, 244] : on ? [70 + j, 190 + j, 140 + j] : [10 + j / 3, 74 + j / 2, 88 + j / 2]).map(v => Math.max(0, Math.min(255, v)))]); }
  const homes = [[120.68, 24.15], [-82.46, 27.95], [14.42, 50.09], [120.97, 24.8], [-121.96, 37.35], [120.97, 24.8]];
  for (let i = 0; i < 5; i++) { const g = geoInterpolate(homes[i], homes[i + 1]); for (let k = 0; k < 330; k++) { const t = (k + 0.5) / 330; pts.push([...xyz(...g(t), 1.03 + 0.16 * Math.sin(Math.PI * t)), 255, 122, 84, 1 + i + t]); } }
  homes.forEach((h, i) => { for (let k = 0; k < 7; k++) pts.push([...xyz(...h, 1.03 + k * 0.03), 255, 250, 235, 1 + Math.max(0, i - 0.01)]); });
  save('globe', pts, size); }
