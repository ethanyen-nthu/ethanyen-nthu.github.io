// Transform3D: the real .glb files, to turn by hand. If anything fails the picture stays.
import { WebGLRenderer, Scene, PerspectiveCamera, Group, Box3, Vector3 } from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';

const stage = document.getElementById('stage'), canvas = document.getElementById('spin');
const range = document.getElementById('turn'), radios = [...stage.querySelectorAll('input[type=radio]')];
const still = matchMedia('(prefers-reduced-motion: reduce)');
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
const cache = {};
let renderer, scene, camera, holder, queued = false, angle = 25, byHand = false, extra = 0, wanted = '';

function load(name) {
  return cache[name] ||= loader.loadAsync(`/models/${name}.glb`).then(g => {
    const o = g.scene, b = new Box3().setFromObject(o), s = b.getSize(new Vector3()), c = b.getCenter(new Vector3());
    const k = 2 / Math.max(s.x, s.y, s.z), wrap = new Group();
    o.position.sub(c); wrap.add(o); wrap.scale.setScalar(k);
    return wrap;
  }).catch(e => { delete cache[name]; throw e; });
}
function render() { queued = false; holder.rotation.y = (angle + extra) * Math.PI / 180; renderer.render(scene, camera); }
function ask() { if (!queued) { queued = true; requestAnimationFrame(render); } }
function fit() {
  const w = canvas.clientWidth, h = canvas.clientHeight; if (!w) return;
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.updateProjectionMatrix(); ask();
}
let run = 0;
async function show(name) {
  wanted = name;
  const model = await load(name);
  if (wanted !== name) return;
  holder.clear(); holder.add(model);
  const me = ++run, t0 = performance.now();
  if (still.matches || !stage.classList.contains('ready')) { extra = 0; ask(); return; }
  (function turnIn(now) {                       // a new item swings round to face you
    if (me !== run) return;
    const t = Math.min(1, Math.max(0, (now - t0) / 520));
    extra = -110 * Math.pow(1 - t, 3); ask();
    if (t < 1) requestAnimationFrame(turnIn);
  })(t0);
}
function set(a) { angle = ((a + 180) % 360 + 360) % 360 - 180; range.value = Math.round(angle); ask(); }

(async () => {
  try {
    renderer = new WebGLRenderer({ canvas, alpha: true, antialias: true });
    scene = new Scene(); camera = new PerspectiveCamera(30, 1, 0.1, 20); camera.position.set(0, 0.35, 4.6); camera.lookAt(0, 0, 0);
    holder = new Group(); scene.add(holder);
    await show('dagger'); fit(); set(25); render();
  } catch (e) { return; }
  stage.classList.add('ready');
  new ResizeObserver(fit).observe(canvas);
  radios.forEach(r => r.addEventListener('change', () => show(r.value).catch(() => {})));
  range.addEventListener('input', () => { byHand = true; set(Number(range.value)); });
  let x = null;
  canvas.addEventListener('pointerdown', e => { x = e.clientX; byHand = true; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (x === null) return; set(angle + (e.clientX - x) * 0.6); x = e.clientX; });
  ['pointerup', 'pointercancel'].forEach(n => canvas.addEventListener(n, () => { x = null; }));
  // Until someone takes hold of it, it turns with the scroll.
  addEventListener('scroll', () => {
    if (byHand || still.matches) return;
    const r = stage.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) return;
    set(-75 + 150 * (1 - (r.top + r.height) / (innerHeight + r.height)));
  }, { passive: true });
})();
