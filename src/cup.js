// Transform3D scene: once the flat picture has turned edge-on, the real 3D cup carries on turning in its place.
import { WebGLRenderer, Scene, PerspectiveCamera, Group, Box3, Vector3 } from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';

const canvas = document.getElementById('cup');
(async () => {
  let gl;
  try { gl = new WebGLRenderer({ canvas, alpha: true, antialias: true }); } catch (e) { return; }
  const scene = new Scene(), cam = new PerspectiveCamera(24, 1, .1, 20), hold = new Group();
  cam.position.set(0, .12, 4.75); cam.lookAt(0, 0, 0); scene.add(hold);
  const o = (await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/models/cup.glb')).scene;
  const b = new Box3().setFromObject(o), s = b.getSize(new Vector3()); o.position.sub(b.getCenter(new Vector3())); hold.add(o); hold.scale.setScalar(2 / Math.max(s.x, s.y, s.z));
  let turn = -90, asked = false;
  const draw = () => { asked = false; hold.rotation.y = turn * Math.PI / 180; gl.render(scene, cam); };
  const ask = () => { if (!asked) { asked = true; requestAnimationFrame(draw); } };
  const fit = () => { const w = canvas.clientWidth, h = canvas.clientHeight; if (!w) return; gl.setPixelRatio(Math.min(devicePixelRatio, 2)); gl.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); ask(); };
  addEventListener('cup', e => { turn = e.detail; ask(); });
  new ResizeObserver(fit).observe(canvas); fit();
  document.documentElement.classList.add('has-cup'); dispatchEvent(new Event('scroll'));
})();
