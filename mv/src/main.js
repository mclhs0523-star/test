// "360번의 절규" 3D music video — scene graph, shot timeline, and deterministic renderAt(t).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { buildCharacter, applyPose, setFace, buildBall, applyBallPose, makeSword } from './character.js';
import { makeFaceTextures } from './face.js';
import { makeSky, buildVoid, buildHall, buildReveal, buildStage, buildBedroom, buildSky, canvasTex, glowTex, rng } from './env.js';
import { SHOTS, FLASHES, FADES } from './shots.js';
import { singingAt } from './lyrics.js';

window.__TG = { TextGeometry };
const params = new URLSearchParams(location.search);
const RENDER = params.has('render');
const W = +(params.get('w') || 1280), H = +(params.get('h') || 720);

const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: RENDER });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 600);
const ctx = { camera };

const hemi = new THREE.HemisphereLight(0xffffff, 0x444466, 1.2); scene.add(hemi);
const key = new THREE.DirectionalLight(0xffffff, 2.0); key.position.set(3, 5, 4); scene.add(key); scene.add(key.target);
const rimL = new THREE.DirectionalLight(0x88aaff, 0.0); rimL.position.set(-3, 3, -4); scene.add(rimL);

const composer = new EffectComposer(renderer);
composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.9, 0.55, 0.82);
composer.addPass(bloom);
composer.addPass(new OutputPass());
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, fade: { value: 0 }, flash: { value: 0 }, vig: { value: 0.35 }, ab: { value: 0 }, time: { value: 0 }, tint: { value: new THREE.Vector3(1, 1, 1) }, grain: { value: 0.035 }, bars: { value: 0.0 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float fade, flash, vig, ab, time, grain, bars; uniform vec3 tint; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + time*7.0) * 43758.5453); }
    void main(){ vec2 d = vUv - 0.5; vec3 c;
      c.r = texture2D(tDiffuse, vUv + d*ab).r; c.g = texture2D(tDiffuse, vUv).g; c.b = texture2D(tDiffuse, vUv - d*ab).b;
      c *= tint; c *= 1.0 - vig * dot(d,d) * 2.2; c += (h(vUv*vec2(1280.,720.)) - 0.5) * grain;
      c = mix(c, vec3(1.0), flash); c *= 1.0 - fade;
      if (abs(d.y) > 0.5 - bars) c = vec3(0.0);
      gl_FragColor = vec4(c, 1.0); }`,
});
composer.addPass(grade);

let sets = {}, C, audio, sky, beats = [], CAST = {}, sparks, flySword;

async function init() {
  await Promise.all([document.fonts.load(`bold 60px "Noto Sans CJK KR"`), document.fonts.load(`italic 40px "Noto Serif CJK KR"`)]).catch(() => {});
  const [font, aj] = await Promise.all([
    new FontLoader().loadAsync('./node_modules/three/examples/fonts/helvetiker_bold.typeface.json'),
    fetch('./audio.json').then(r => r.json()),
  ]);
  audio = aj; beats = aj.beats; ctx.font = font;
  sky = makeSky(); scene.add(sky);
  sets.void = buildVoid(ctx); sets.hall = buildHall(ctx); sets.reveal = buildReveal(ctx);
  sets.stage = buildStage(ctx); sets.bedroom = buildBedroom(ctx); sets.sky = buildSky(ctx);
  for (const s of Object.values(sets)) { s.visible = false; scene.add(s); }
  C = buildCharacter(makeFaceTextures(), { swordColor: 0x7ab8ff });
  scene.add(C.root);
  CAST.prof = buildCharacter(makeFaceTextures({ glasses: true, mustache: true, wrinkles: true, iris: ['#2a1a10', '#5a3a22', '#8a6040'], eyeW: 92, eyeH: 92, brow: '#8a8a8a', browW: 13, lash: '#2a2a2a', flick: false, blush: 0.08 }),
    { outfit: 'suit', hair: 'prof', wings: false, swordColor: 0xff4a5a, col: { hair: 0xbdbdbd, hairD: 0x9a9a9a, skin: 0xf0cdb6, shirt: 0xf4f4f4, pants: 0x3b3028, shoes: 0x1a1a1a, tie: 0x9a2030, sleeve: 0x6b4a32, cuff: 0xf4f4f4, collar: 0x5a3c28 },
      pal: { a: '#6e4c33', b: '#5e3f2a', trim: '#5a3c28', trim2: '#5a3c28', stripes: false, hem: '#4a3020' } });
  CAST.blue = buildCharacter(makeFaceTextures({ iris: ['#3a2410', '#6b4422', '#a07040'], eyeW: 100, eyeH: 108, brow: '#1a2a60', stubble: true, lash: '#1a1a1a', flick: false, blush: 0.12 }),
    { outfit: 'hoodie', hood: false, hair: 'mohawk', wings: false, col: { hair: 0x2f86e0, hairD: 0x2a2f3a, skin: 0xf1c9b0, shirt: 0x1e3a66, pants: 0x1c2030, shoes: 0x222222, sleeve: 0x2e5a96, cuff: 0x2e5a96 },
      pal: { a: '#356aa8', b: '#2c5890', trim: '#1e3d66', trim2: '#2e5a96', stripes: false, hem: '#22487a' } });
  CAST.gray = buildCharacter(makeFaceTextures({ iris: ['#1a1210', '#3a2a20', '#5a4434'], eyeW: 86, eyeH: 70, brow: '#1a1a1a', browW: 12, lash: '#111111', flick: false, blush: 0.15 }),
    { outfit: 'hoodie', hair: 'short', wings: false, headW: 1.1, bodyW: 1.12, col: { hair: 0x17171a, hairD: 0x101012, skin: 0xeac7ad, shirt: 0x9a9ca2, pants: 0x2a2d35, shoes: 0xeeeeee, sleeve: 0xb9bcc4, cuff: 0xa5a8b0 },
      pal: { a: '#bcbfc6', b: '#aeb1b9', trim: '#d9dbe0', trim2: '#8a8d96', stripes: false, hem: '#9a9da5' } });
  CAST.ball = buildBall(makeFaceTextures({ iris: ['#1a1210', '#3a2a20', '#5a4434'], eyeW: 70, eyeH: 46, brow: '#1a1a1a', browW: 11, lash: '#1a1a1a', flick: false, blush: 0.4 }));
  for (const c of Object.values(CAST)) { c.root.visible = false; scene.add(c.root); }
  // clash sparks + a free-flying sword
  const SP = 240; const spPos = new Float32Array(SP * 3); const spGeo = new THREE.BufferGeometry(); spGeo.setAttribute('position', new THREE.BufferAttribute(spPos, 3));
  sparks = new THREE.Points(spGeo, new THREE.PointsMaterial({ map: glowTex, color: new THREE.Color(0xffd890).multiplyScalar(2), size: 0.07, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  sparks.frustumCulled = false; scene.add(sparks); sparks.userData.pos = spPos;
  flySword = makeSword(0xff4a5a); scene.add(flySword); flySword.visible = false;
  C.phoneScreenMat.map = canvasTex(256, 512, (x, w, h) => {
    x.fillStyle = '#0d1030'; x.fillRect(0, 0, w, h); x.textAlign = 'center';
    x.fillStyle = '#9fb4ff'; x.font = `bold 26px "Noto Sans CJK KR"`; x.fillText('합격자 발표', w / 2, 90);
    x.fillStyle = '#fff'; x.font = `22px "Noto Sans CJK KR"`; x.fillText('결과 확인', w / 2, 150);
    x.fillStyle = '#ff4a5e'; x.font = `bold 46px "Noto Sans CJK KR"`; x.fillText('예비', w / 2, 270); x.font = `bold 72px "Noto Sans CJK KR"`; x.fillText('360번', w / 2, 350);
  });
  C.phoneScreenMat.needsUpdate = true;
  // warm-up compile
  renderAt(0.1); renderAt(20); renderAt(50); renderAt(100);
  window.mvReady = true;
}

// ---------- audio features ----------
function audioAt(t) {
  const i = Math.max(0, Math.min(audio.rms.length - 1, Math.floor(t * audio.fps)));
  const bands = audio.bands.map(b => b[i]);
  let lo = 0, hi = beats.length - 1;
  if (t < beats[0]) { lo = -1; } else { while (lo < hi) { const m = (lo + hi + 1) >> 1; if (beats[m] <= t) lo = m; else hi = m - 1; } }
  const b0 = lo >= 0 ? beats[lo] : beats[0] - 0.395, b1 = beats[lo + 1] ?? b0 + 0.395;
  const ph = Math.min(1, (t - b0) / (b1 - b0));
  const beatIndex = Math.max(0, lo);
  const vocal = (bands[6] + bands[7] + bands[8] + bands[9]) / 4;
  return { t, rms: audio.rms[i], onset: Math.min(1, audio.onset[i]), bands, beatIndex, beatPh: ph, beatPos: beatIndex + ph, beatPulse: Math.exp(-ph * 5), vocal };
}

// ---------- render one frame at time t ----------
const tmpV = new THREE.Vector3();
export function renderAt(t) {
  const A = audioAt(t);
  let si = 0; while (si + 1 < SHOTS.length && SHOTS[si + 1].t0 <= t) si++;
  const S = SHOTS[si]; const t1 = SHOTS[si + 1]?.t0 ?? 999; const lt = t - S.t0; const d = t1 - S.t0; const k = Math.min(1, lt / d);
  const X = { t, lt, d, k, A, beatAt: (tt) => audioAt(tt).beatPos };

  // set + environment
  for (const [name, s] of Object.entries(sets)) s.visible = name === S.env;
  const envOpt = S.envOpt ? S.envOpt(X) : {};
  sets[S.env].userData.update(t, envOpt, A);
  const L = S.look(X);
  sky.set(...L.sky);
  scene.fog = L.fog ? new THREE.Fog(L.fog[0], L.fog[1], L.fog[2]) : null;
  hemi.color.set(L.hemi[0]); hemi.groundColor.set(L.hemi[1]); hemi.intensity = L.hemi[2];
  key.color.set(L.key[0]); key.intensity = L.key[1]; key.position.set(...L.key[2]);
  rimL.color.set(L.rim?.[0] ?? 0xffffff); rimL.intensity = L.rim?.[1] ?? 0; if (L.rim) rimL.position.set(...L.rim[2]);
  bloom.strength = L.bloom ?? 0.9; bloom.threshold = L.bloomT ?? 0.82;

  // character
  const ch = S.char ? S.char(X) : { pos: [0, 0, 0], rotY: 0 };
  C.root.visible = ch.visible !== false;
  C.root.position.set(...(ch.pos || [0, 0, 0]));
  C.root.rotation.set(ch.rotX || 0, ch.rotY || 0, ch.rotZ || 0);
  C.shadow.visible = ch.shadow !== false;
  applyPose(C, S.pose(X));
  const blink = ((t + 0.37) % 3.3) < 0.12;
  let face = S.face ? S.face(X) : 'neutral';
  // lip flap on 8th notes while a lyric line is on, with a hashed skip pattern so it doesn't look mechanical
  const n8 = Math.floor(A.beatPos * 2), h8 = Math.sin(n8 * 12.9898) * 43758.5453 % 1;
  if (S.sing && singingAt(t) && !blink && Math.abs(h8) > 0.25 && (A.beatPos * 2) % 1 < 0.6) face = typeof S.sing === 'function' ? S.sing(X) : S.sing;
  setFace(C, face, blink);
  C.phone.visible = !!ch.phone; C.pencil.visible = !!ch.pencil; C.sword.visible = !!ch.sword;

  // supporting cast
  for (const c of Object.values(CAST)) c.root.visible = false;
  for (const e of (S.cast ? S.cast(X) : [])) {
    const c = CAST[e.id]; if (!c) continue;
    c.root.visible = true; c.root.position.set(...(e.pos || [0, 0, 0])); c.root.rotation.set(0, e.rotY || 0, e.rotZ || 0);
    if (c.ball) applyBallPose(c, e.pose, t); else applyPose(c, e.pose);
    const bl = ((t + 1.1 + (e.pos?.[0] || 0)) % 3.7) < 0.12 && !c.ball;
    setFace(c, e.face || 'neutral', bl);
    if (c.sword) c.sword.visible = !!e.sword;
  }
  // effects
  const fx = S.fx ? S.fx(X) : {};
  sparks.visible = !!fx.sparks;
  if (fx.sparks) { const sp = sparks.userData.pos; let n = 0;
    for (const s of fx.sparks) { const r = rng(s.seed * 7919 + 13); for (let i = 0; i < 80 && n < 240; i++, n++) {
      const u = r() * 2 - 1, a = r() * 6.283, q = Math.sqrt(1 - u * u), v = 2 + r() * 4, age = s.age;
      sp[n * 3] = s.p[0] + q * Math.cos(a) * v * age; sp[n * 3 + 1] = s.p[1] + u * v * age - 4.9 * age * age; sp[n * 3 + 2] = s.p[2] + q * Math.sin(a) * v * age; } }
    for (; n < 240; n++) sp[n * 3 + 1] = -100;
    sparks.geometry.attributes.position.needsUpdate = true;
    sparks.material.opacity = Math.max(0, 1 - Math.max(...fx.sparks.map(s => s.age)) * 2.2); }
  flySword.visible = !!fx.flySword;
  if (fx.flySword) { flySword.position.set(...fx.flySword.p); flySword.rotation.set(...fx.flySword.r); }

  // camera
  const cam = S.cam(X);
  camera.position.set(...cam.p);
  camera.fov = cam.fov || 40; camera.updateProjectionMatrix();
  tmpV.set(...cam.l);
  const shake = (cam.shake || 0) * (A.onset * 0.6 + A.beatPulse * 0.4);
  if (shake) { camera.position.x += Math.sin(t * 91.3) * shake * 0.03; camera.position.y += Math.sin(t * 77.1) * shake * 0.03; }
  camera.lookAt(tmpV);
  if (cam.roll) camera.rotateZ(cam.roll);

  // post
  let flash = 0; for (const f of FLASHES) { if (t >= f[0]) flash = Math.max(flash, f[1] * Math.exp(-(t - f[0]) * (f[2] || 6))); }
  let fade = 0; for (const [a, b, dir] of FADES) { if (t >= a && t <= b) { const q = (t - a) / (b - a); fade = Math.max(fade, dir > 0 ? q : 1 - q); } }
  grade.uniforms.flash.value = Math.min(1, flash + (L.flash || 0));
  grade.uniforms.fade.value = fade;
  grade.uniforms.time.value = t;
  grade.uniforms.ab.value = (L.ab || 0.002) + A.beatPulse * (L.abBeat || 0);
  grade.uniforms.vig.value = L.vig ?? 0.35;
  grade.uniforms.tint.value.set(...(L.tint || [1, 1, 1]));
  grade.uniforms.bars.value = L.bars ?? 0.0;
  composer.render();
}

window.renderAt = renderAt;
window.renderFrame = (t, mime = 'image/jpeg') => { renderAt(t); return renderer.domElement.toDataURL(mime, 0.93).split(',')[1]; };
window.MV_DURATION = 130.1;

init().then(() => {
  if (RENDER) return;
  const ui = document.getElementById('ui');
  const el = new Audio('./song.m4a');
  const btn = document.createElement('button'); btn.textContent = '▶ 재생'; ui.appendChild(btn);
  btn.onclick = () => { el.play(); ui.style.display = 'none'; };
  renderer.domElement.onclick = () => { if (el.paused) el.play(); else el.pause(); };
  const loop = () => { renderAt(el.currentTime || 0.01); requestAnimationFrame(loop); };
  loop();
});
