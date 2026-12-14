// Environments (sets) for the MV. Every update() is a pure function of time so frames render deterministically.
import * as THREE from 'three';
import { toon, M } from './character.js';

const KR = '"Noto Sans CJK KR", "Noto Sans KR", sans-serif';
const SERIF = '"Noto Serif CJK KR", serif';

export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.userData.canvas = c;
  return t;
}
export function redraw(tex, draw) { const c = tex.userData.canvas; const x = c.getContext('2d'); x.clearRect(0, 0, c.width, c.height); draw(x, c.width, c.height); tex.needsUpdate = true; }

// seeded random
export function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

export const glowTex = canvasTex(128, 128, (x) => {
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.25, 'rgba(255,255,255,0.6)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 128, 128);
});

// ---------- sky dome ----------
export function makeSky() {
  const mat = new THREE.ShaderMaterial({
    uniforms: { top: { value: new THREE.Color() }, mid: { value: new THREE.Color() }, bot: { value: new THREE.Color() }, sun: { value: new THREE.Vector3(0, 0.05, -1) }, sunCol: { value: new THREE.Color(0) } },
    vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `uniform vec3 top, mid, bot, sun, sunCol; varying vec3 vP;
      void main(){ float y = vP.y; vec3 c = y > 0.0 ? mix(mid, top, pow(clamp(y,0.,1.), 0.6)) : mix(mid, bot, pow(clamp(-y,0.,1.), 0.5));
      float s = max(dot(normalize(vP), normalize(sun)), 0.0); c += sunCol * (pow(s, 8.0) * 0.3 + pow(s, 300.0) * 0.6);
      gl_FragColor = vec4(c, 1.0); }`,
    side: THREE.BackSide, depthWrite: false,
  });
  const m = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), mat);
  m.renderOrder = -10; m.frustumCulled = false;
  m.set = (top, mid, bot, sunCol = 0, sunDir) => {
    mat.uniforms.top.value.set(top); mat.uniforms.mid.value.set(mid); mat.uniforms.bot.value.set(bot); mat.uniforms.sunCol.value.set(sunCol);
    if (sunDir) mat.uniforms.sun.value.copy(sunDir);
  };
  return m;
}

// ---------- 3D "360" text ----------
export function make360(font, size = 1, mat) {
  const { TextGeometry } = window.__TG;
  const g = new TextGeometry('360', { font, size, depth: size * 0.25, curveSegments: 6, bevelEnabled: true, bevelThickness: size * 0.03, bevelSize: size * 0.025, bevelSegments: 2 });
  g.center();
  return new THREE.Mesh(g, mat);
}

// ---------- formula field ----------
const FORMULAS = ['x = −b ± √(b²−4ac) / 2a', 'V = 4/3 × πR³/360 × n', 'I = ∫₀^π/2 f(cos x) dx', 'Na + NaHCO₃ → …', 'T = 2π / ω', 'sin²θ + cos²θ = 1',
  'ax² + bx + c = 0', 'w = 2πf', '[H₃O⁺][OH⁻]', 'K = [H₂]²[O₂]', 'Σ 1/n²', 'lim (1 + 1/n)ⁿ', 'F = ma', 'E = mc²', 'y = log₂ x', '360°'];
export function makeFormulaField(count = 60, spread = 30) {
  const g = new THREE.Group();
  const texs = FORMULAS.map(s => {
    const t = canvasTex(512, 96, (x, w, h) => { x.font = `italic 52px ${SERIF}`; x.fillStyle = '#dfe8ff'; x.textBaseline = 'middle'; x.fillText(s, 10, h / 2); });
    return t;
  });
  const r = rng(7);
  const items = [];
  for (let i = 0; i < count; i++) {
    const m = new THREE.SpriteMaterial({ map: texs[i % texs.length], transparent: true, opacity: 0.35 + r() * 0.4, blending: THREE.AdditiveBlending, depthWrite: false, color: 0xa8c0ff });
    const s = new THREE.Sprite(m);
    const sc = 1 + r() * 2.2; s.scale.set(sc * 5.3, sc, 1);
    const base = new THREE.Vector3((r() - 0.5) * spread, (r() - 0.3) * spread * 0.5, (r() - 0.5) * spread);
    items.push({ s, base, sp: 0.2 + r() * 0.5, ph: r() * 10 });
    g.add(s);
  }
  g.userData.update = (t) => { for (const it of items) { it.s.position.copy(it.base); it.s.position.y += Math.sin(t * it.sp + it.ph) * 0.6; it.s.position.x += Math.cos(t * it.sp * 0.7 + it.ph) * 0.4; } };
  return g;
}

// ---------- particles ----------
export function makeSparkles(n = 400, box = [20, 10, 20], color = 0x9fc0ff, size = 0.08, seed = 3) {
  const r = rng(seed); const pos = new Float32Array(n * 3); const base = [];
  for (let i = 0; i < n; i++) base.push([(r() - 0.5) * box[0], r() * box[1], (r() - 0.5) * box[2], r() * 6.28, 0.2 + r()]);
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ map: glowTex, color, size, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true, toneMapped: false });
  const p = new THREE.Points(geo, mat); p.frustumCulled = false;
  p.userData.update = (t, rise = 0.3) => {
    for (let i = 0; i < n; i++) { const b = base[i]; pos[i * 3] = b[0] + Math.sin(t * 0.3 * b[4] + b[3]) * 0.5; pos[i * 3 + 1] = ((b[1] + t * rise * b[4]) % box[1]); pos[i * 3 + 2] = b[2] + Math.cos(t * 0.25 * b[4] + b[3]) * 0.5; }
    geo.attributes.position.needsUpdate = true;
  };
  return p;
}

export function makeRain(n = 1800) {
  const r = rng(11); const pos = new Float32Array(n * 6); const base = [];
  for (let i = 0; i < n; i++) base.push([(r() - 0.5) * 16, r() * 12, (r() - 0.5) * 16, 7 + r() * 3]);
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.LineBasicMaterial({ color: 0x9fb4e8, transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending, depthWrite: false });
  const l = new THREE.LineSegments(geo, mat); l.frustumCulled = false;
  l.userData.update = (t, amt = 1) => {
    const m = Math.floor(n * amt);
    for (let i = 0; i < n; i++) {
      const b = base[i]; let y = 12 - ((t * b[3] + b[1] * 10) % 12);
      if (i >= m) y = -100;
      pos.set([b[0], y, b[2], b[0] + 0.02, y - 0.35, b[2]], i * 6);
    }
    geo.attributes.position.needsUpdate = true;
  };
  return l;
}

// ---------- light beam ----------
export function beamMat(color) {
  return new THREE.ShaderMaterial({
    uniforms: { col: { value: new THREE.Color(color) }, inten: { value: 1 } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ vUv = uv; vec4 mv = modelViewMatrix*vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 col; uniform float inten; varying vec2 vUv; varying vec3 vN; varying vec3 vV;
      void main(){ float f = pow(abs(dot(vN, vV)), 2.0); float a = pow(vUv.y, 1.6) * f * inten * 0.55; gl_FragColor = vec4(col * a, a); }`,
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false,
  });
}
export function makeBeam(color, len = 9, rad = 1.2) {
  const g = new THREE.ConeGeometry(rad, len, 24, 1, true); g.translate(0, -len / 2, 0);
  const m = new THREE.Mesh(g, beamMat(color)); m.renderOrder = 5; return m;
}

// ================= SETS =================

export function buildVoid(ctx) {
  const g = new THREE.Group();
  const field = makeFormulaField(80, 34); g.add(field);
  const sp = makeSparkles(500, [30, 14, 30], 0x8fb0ff, 0.07, 5); sp.position.y = -3; g.add(sp);
  const mat = new THREE.MeshBasicMaterial({ color: new THREE.Color(0x9cc4ff).multiplyScalar(0.95), toneMapped: false });
  const big = make360(ctx.font, 3, mat); big.position.set(0, 2.2, -14); g.add(big);
  const ringM = new THREE.MeshBasicMaterial({ color: 0x5f7dff, toneMapped: false, transparent: true, opacity: 0.8 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(2.4, 0.03, 8, 96), ringM); ring.position.set(0, 1.2, -2.5); g.add(ring);
  // dark mirror floor
  const floor = new THREE.Mesh(new THREE.CircleGeometry(8, 48), new THREE.MeshBasicMaterial({ map: canvasTex(512, 512, (x, w, h) => {
    const gr = x.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(70,100,255,0.55)'); gr.addColorStop(0.4, 'rgba(30,40,140,0.3)'); gr.addColorStop(1, 'rgba(0,0,30,0)');
    x.fillStyle = gr; x.fillRect(0, 0, w, h);
    x.strokeStyle = 'rgba(150,180,255,0.5)'; x.lineWidth = 2; for (let r = 40; r < 256; r += 36) { x.beginPath(); x.arc(w / 2, h / 2, r, 0, 7); x.stroke(); }
  }), transparent: true, depthWrite: false, toneMapped: false }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = 0.002; g.add(floor);
  const rain = makeRain(); g.add(rain);
  const spot = makeBeam(0xcfe0ff, 8, 1.4); spot.position.set(0, 8, 0); g.add(spot);
  g.userData = { field, sp, big, ring, rain, spot, floor, update(t, o = {}) {
    field.userData.update(t); sp.userData.update(t, 0.25);
    big.rotation.y = Math.sin(t * 0.3) * 0.25; big.position.y = 2.2 + Math.sin(t * 0.7) * 0.2;
    ring.rotation.z = t * 0.2; ring.rotation.x = Math.sin(t * 0.4) * 0.2;
    rain.visible = !!o.rain; if (o.rain) rain.userData.update(t, o.rain);
    spot.visible = !!o.spot; if (o.spot) spot.material.uniforms.inten.value = o.spot;
    field.visible = o.field !== false; big.visible = o.big !== false; ring.visible = o.ring !== false;
  } };
  return g;
}

export function buildHall(ctx) {
  const g = new THREE.Group();
  const floorT = canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#b98a5a'; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#ad7f52' : '#c39463'; x.fillRect(0, i * 32, w, 30); x.fillStyle = '#8a643f'; x.fillRect(((i * 97) % 400), i * 32, 3, 32); } });
  floorT.wrapS = floorT.wrapT = THREE.RepeatWrapping; floorT.repeat.set(4, 4);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(16, 18), toon(0xffffff, { map: floorT })); floor.rotation.x = -Math.PI / 2; floor.position.z = -1; g.add(floor);
  const wallM = toon(0xe9e4d6);
  const front = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), wallM); front.position.set(0, 2.5, 5.5); front.rotation.y = Math.PI; g.add(front);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(16, 5), wallM); back.position.set(0, 2.5, -9); g.add(back);
  const left = new THREE.Mesh(new THREE.PlaneGeometry(18, 5), wallM); left.position.set(-7, 2.5, -1); left.rotation.y = Math.PI / 2; g.add(left);
  const right = new THREE.Mesh(new THREE.PlaneGeometry(18, 5), wallM); right.position.set(7, 2.5, -1); right.rotation.y = -Math.PI / 2; g.add(right);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(16, 18), toon(0xf4f2ea)); ceil.position.set(0, 4.2, -1); ceil.rotation.x = Math.PI / 2; g.add(ceil);
  // chalkboard on the front wall (students face +z)
  const boardT = canvasTex(1024, 384, (x, w, h) => {
    x.fillStyle = '#23402f'; x.fillRect(0, 0, w, h); x.strokeStyle = '#6b4a2a'; x.lineWidth = 18; x.strokeRect(0, 0, w, h);
    x.fillStyle = 'rgba(240,240,230,0.92)'; x.font = `bold 66px ${KR}`; x.textAlign = 'center';
    x.fillText('2027학년도 대학수학능력시험', w / 2, 150); x.font = `52px ${KR}`; x.fillText('1교시  국어영역   08:40 ~ 10:00', w / 2, 250);
    x.font = `40px ${KR}`; x.fillText('휴대전화 반입 금지', w / 2, 330);
  });
  const board = new THREE.Mesh(new THREE.PlaneGeometry(6, 2.25), new THREE.MeshBasicMaterial({ map: boardT })); board.position.set(0, 2.1, 5.45); board.rotation.y = Math.PI; g.add(board);
  // wall clock
  const clock = new THREE.Group(); clock.position.set(-4.2, 3.0, 5.44); clock.rotation.y = Math.PI; g.add(clock);
  M(new THREE.CylinderGeometry(0.45, 0.45, 0.06, 32), toon(0xffffff), clock, { r: [Math.PI / 2, 0, 0], ol: 0.02 });
  const hh = M(new THREE.BoxGeometry(0.04, 0.26, 0.02), toon(0x111111), clock, { ol: 0 }); hh.geometry.translate(0, 0.12, 0); hh.position.z = 0.05;
  const mh = M(new THREE.BoxGeometry(0.025, 0.38, 0.02), toon(0x111111), clock, { ol: 0 }); mh.geometry.translate(0, 0.17, 0); mh.position.z = 0.06;
  // windows with light shafts on right wall
  const winM = new THREE.MeshBasicMaterial({ color: 0xeaf6ff, toneMapped: false });
  const shaftM = new THREE.MeshBasicMaterial({ color: 0xfff2d0, transparent: true, opacity: 0.09, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  for (let i = 0; i < 4; i++) {
    const z = 3 - i * 3.4;
    const w = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.8), winM); w.position.set(6.98, 2.4, z); w.rotation.y = -Math.PI / 2; g.add(w);
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 7), shaftM); sh.position.set(4, 1.6, z); sh.rotation.set(0, -Math.PI / 2, -1.0); g.add(sh);
  }
  // desks & students (instanced)
  const deskTop = new THREE.InstancedMesh(new THREE.BoxGeometry(0.75, 0.04, 0.5), toon(0xd8b48a), 40);
  const deskLeg = new THREE.InstancedMesh(new THREE.BoxGeometry(0.65, 0.7, 0.4), toon(0x6d7480), 40);
  const body = new THREE.InstancedMesh(new THREE.CapsuleGeometry(0.17, 0.35, 4, 10), toon(0x2c3550), 40);
  const head = new THREE.InstancedMesh(new THREE.SphereGeometry(0.12, 14, 10), toon(0xf0d2bf), 40);
  const hair = new THREE.InstancedMesh(new THREE.SphereGeometry(0.13, 14, 10, 0, Math.PI * 2, 0, Math.PI * 0.55).translate(0, 0.01, -0.02), toon(0x1b1b24), 40);
  const paper = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.3, 0.4), new THREE.MeshBasicMaterial({ color: 0xf8f8f2 }), 40);
  g.add(deskTop, deskLeg, body, head, hair, paper);
  const slots = []; const r = rng(21);
  for (let row = -3; row <= 2; row++) for (let col = -3; col <= 3; col++) {
    if (slots.length >= 40) break;
    slots.push({ x: col * 1.6, z: row * 1.5, ph: r() * 6, me: row === 0 && col === 0 });
  }
  const mtx = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), sv = new THREE.Vector3(1, 1, 1), v = new THREE.Vector3();
  g.userData = { update(t) {
    slots.forEach((s, i) => {
      v.set(s.x, 0.74, s.z + 0.45); mtx.compose(v, q.identity(), sv); deskTop.setMatrixAt(i, mtx);
      v.set(s.x, 0.37, s.z + 0.45); mtx.compose(v, q, sv); deskLeg.setMatrixAt(i, mtx);
      e.set(-Math.PI / 2, 0, 0.1 * Math.sin(s.ph)); q.setFromEuler(e); v.set(s.x + 0.05, 0.765, s.z + 0.42); mtx.compose(v, q, sv); paper.setMatrixAt(i, mtx);
      const hide = s.me ? 0.0001 : 1; sv.set(hide, hide, hide);
      e.set(0.25, 0, 0); q.setFromEuler(e); v.set(s.x, 0.85, s.z); mtx.compose(v, q, sv); body.setMatrixAt(i, mtx);
      e.set(0.5 + Math.sin(t * 1.3 + s.ph) * 0.08, Math.sin(t * 0.5 + s.ph) * 0.15, 0); q.setFromEuler(e); v.set(s.x, 1.33, s.z + 0.14); mtx.compose(v, q, sv); head.setMatrixAt(i, mtx); hair.setMatrixAt(i, mtx);
      sv.set(1, 1, 1); q.identity();
    });
    for (const im of [deskTop, deskLeg, body, head, hair, paper]) im.instanceMatrix.needsUpdate = true;
    // clock runs fast
    mh.rotation.z = -t * 1.2; hh.rotation.z = -t * 0.1 - 1.2;
  } };
  return g;
}

function screenText(x, w, h, lines) {
  for (const [txt, y, size, col, bold] of lines) { x.font = `${bold ? 'bold ' : ''}${size}px ${KR}`; x.fillStyle = col; x.textAlign = 'center'; x.fillText(txt, w / 2, y); }
}

export function buildReveal(ctx) {
  const g = new THREE.Group();
  const holoT = canvasTex(1024, 576, (x, w, h) => {
    x.fillStyle = 'rgba(10,20,60,0.85)'; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#7fb0ff'; x.lineWidth = 6; x.strokeRect(12, 12, w - 24, h - 24);
    screenText(x, w, h, [['2027학년도 합격자 발표', 90, 50, '#cfe0ff', true], ['수험번호  2027 - 0360', 170, 40, '#cfe0ff'],
      ['결과 : 불합격', 290, 72, '#ff5a6e', true], ['예비 360번', 450, 150, '#ff3a52', true]]);
  });
  const holo = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 3.6), new THREE.MeshBasicMaterial({ map: holoT, transparent: true, opacity: 0.9, toneMapped: false, side: THREE.DoubleSide, depthWrite: false }));
  holo.position.set(0, 3.1, -3.2); g.add(holo);
  const scan = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 0.08), new THREE.MeshBasicMaterial({ color: 0xff8090, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, toneMapped: false }));
  scan.position.set(0, 3.1, -3.18); g.add(scan);
  const floor = new THREE.Mesh(new THREE.CircleGeometry(10, 48), toon(0x0b0e1e)); floor.rotation.x = -Math.PI / 2; g.add(floor);
  // floating red "360"s
  const nums = [];
  const r = rng(33);
  const numT = canvasTex(256, 128, (x, w, h) => { x.font = `bold 100px ${KR}`; x.fillStyle = '#ff5466'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('360', w / 2, h / 2); });
  for (let i = 0; i < 18; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: numT, transparent: true, opacity: 0.35, blending: THREE.AdditiveBlending, depthWrite: false }));
    const sc = 0.4 + r() * 0.8; s.scale.set(sc * 2, sc, 1);
    nums.push({ s, b: [(r() < 0.5 ? -1 : 1) * (3.5 + r() * 5), r() * 6, -3 - r() * 8], sp: 0.2 + r() * 0.6 }); g.add(s);
  }
  g.userData = { update(t, o = {}) {
    const glitch = (Math.sin(t * 37.0) > 0.93) ? 1 : 0;
    holo.position.x = glitch * 0.12; holo.material.opacity = 0.75 + 0.2 * Math.sin(t * 20) * glitch + 0.1;
    scan.position.y = 1.4 + ((t * 0.9) % 1) * 3.4;
    nums.forEach(n => { n.s.position.set(n.b[0], (n.b[1] + t * n.sp) % 7, n.b[2]); });
  } };
  return g;
}

export function buildStage(ctx) {
  const g = new THREE.Group();
  const gridT = canvasTex(1024, 1024, (x, w, h) => {
    x.fillStyle = '#05061a'; x.fillRect(0, 0, w, h);
    x.strokeStyle = 'rgba(90,130,255,0.9)'; x.lineWidth = 3;
    for (let i = 0; i <= 16; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, h); x.stroke(); x.beginPath(); x.moveTo(0, i * 64); x.lineTo(w, i * 64); x.stroke(); }
    const gr = x.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(120,150,255,0.35)'); gr.addColorStop(1, 'rgba(0,0,0,0.6)');
    x.fillStyle = gr; x.fillRect(0, 0, w, h);
  });
  const floorM = new THREE.MeshBasicMaterial({ map: gridT, color: 0xffffff });
  const floor = new THREE.Mesh(new THREE.CircleGeometry(14, 64), floorM); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const rimM = new THREE.MeshBasicMaterial({ color: 0x7aa2ff, toneMapped: false });
  const rim = new THREE.Mesh(new THREE.TorusGeometry(3.6, 0.03, 6, 96), rimM); rim.rotation.x = -Math.PI / 2; rim.position.y = 0.02; g.add(rim);
  const neonM = new THREE.MeshBasicMaterial({ color: 0x9fc0ff, toneMapped: false });
  const big = make360(ctx.font, 3.2, neonM); big.position.set(0, 4.6, -11); g.add(big);
  const zeroM = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false, transparent: true, opacity: 0.85 });
  const zero = new THREE.Mesh(new THREE.TorusGeometry(2.2, 0.06, 8, 96), zeroM); zero.scale.set(0.75, 1, 1); zero.position.set(0, 2.0, -3.5); g.add(zero);
  // spectrum ring
  const N = 64;
  const barM = new THREE.MeshBasicMaterial({ color: 0x7aa2ff, toneMapped: false });
  const bars = new THREE.InstancedMesh(new THREE.BoxGeometry(0.07, 1, 0.07).translate(0, 0.5, 0), barM, N); g.add(bars);
  // beams
  const beams = []; const beamCols = [0x6f8cff, 0xffffff, 0x9a6bff, 0x6f8cff, 0xffffff, 0x9a6bff, 0x6f8cff, 0xffffff];
  for (let i = 0; i < 8; i++) { const b = makeBeam(beamCols[i], 11, 1.0); const a = (i / 8) * Math.PI * 2; b.position.set(Math.cos(a) * 5, 9, Math.sin(a) * 5 - 2); g.add(b); beams.push(b); }
  const sp = makeSparkles(400, [16, 8, 16], 0xaac4ff, 0.07, 9); sp.position.y = 0; g.add(sp);
  // falling numbers
  const numT = canvasTex(256, 128, (x, w, h) => { x.font = `bold 100px ${KR}`; x.fillStyle = '#ffffff'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('360', w / 2, h / 2); });
  const fall = []; const r = rng(44);
  for (let i = 0; i < 50; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: numT, color: 0xff6070, transparent: true, opacity: 0.8, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    const sc = 0.3 + r() * 0.6; s.scale.set(sc * 2, sc, 1); fall.push({ s, b: [(r() - 0.5) * 14, r() * 9, -1 - r() * 9], sp: 1 + r() * 2, rot: r() }); g.add(s);
  }
  const palettes = {
    blue: { neon: 0x9fc0ff, rim: 0x7aa2ff, bar: 0x7aa2ff, beams: [0x6f8cff, 0xffffff, 0x9a6bff], floor: 0xffffff },
    red: { neon: 0xff6a7a, rim: 0xff4d6d, bar: 0xff5a5a, beams: [0xff3355, 0xffffff, 0xff9a3a], floor: 0xffb0b8 },
    gold: { neon: 0xffd27a, rim: 0xffc24a, bar: 0xffd27a, beams: [0xffd27a, 0xffffff, 0x9fc0ff], floor: 0xffe6b0 },
  };
  const mtx = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sv = new THREE.Vector3();
  g.userData = { big, zero, update(t, o = {}, A) {
    const P = palettes[o.palette || 'blue'];
    neonM.color.set(P.neon).multiplyScalar(0.95 + A.onset * 0.35); rimM.color.set(P.rim).multiplyScalar(1.3); barM.color.set(P.bar).multiplyScalar(1.1); floorM.color.set(P.floor);
    big.position.y = 4.6 + Math.sin(t * 1.1) * 0.1; big.rotation.y = Math.sin(t * 0.5) * 0.15;
    const pulse = 1 + A.beatPulse * 0.08; big.scale.setScalar(pulse);
    zero.rotation.y = t * 0.8; zero.visible = o.zero !== false; zeroM.color.set(P.rim).multiplyScalar(1.0);
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2; const bi = Math.floor((i % (N / 2)) / (N / 2) * 14) + 1; const hgt = 0.03 + Math.pow(A.bands[bi], 3) * 1.1 * (o.bars ?? 1);
      v.set(Math.cos(a) * 3.6, 0, Math.sin(a) * 3.6); q.setFromAxisAngle(v.clone().set(0, 1, 0), -a); sv.set(1, hgt, 1); mtx.compose(v, q, sv); bars.setMatrixAt(i, mtx);
    }
    bars.instanceMatrix.needsUpdate = true;
    beams.forEach((b, i) => {
      b.material.uniforms.col.value.set(P.beams[i % 3]);
      b.rotation.set(0.45 * Math.sin(t * 0.9 + i * 1.3 + A.beatIndex * 0.25), 0, 0.45 * Math.cos(t * 0.7 + i));
      b.material.uniforms.inten.value = (o.beams ?? 1) * (0.5 + 0.7 * (A.beatIndex % 8 === i ? 1 : 0.4) * (0.5 + A.rms));
    });
    sp.userData.update(t, 0.6);
    fall.forEach(f => { f.s.visible = !!o.fall; f.s.position.set(f.b[0], 9 - ((f.b[1] + t * f.sp) % 9), f.b[2]); });
  } };
  return g;
}

export function buildBedroom(ctx) {
  const g = new THREE.Group();
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(7, 7), toon(0x6b5a7a)); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wallM = toon(0x3d4a78);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(7, 3.2), wallM); back.position.set(0, 1.6, -2.2); g.add(back);
  const left = new THREE.Mesh(new THREE.PlaneGeometry(7, 3.2), wallM); left.position.set(-3, 1.6, 0); left.rotation.y = Math.PI / 2; g.add(left);
  const right = new THREE.Mesh(new THREE.PlaneGeometry(7, 3.2), wallM); right.position.set(3.4, 1.6, 0); right.rotation.y = -Math.PI / 2; g.add(right);
  // window w/ night sky + moon
  const winT = canvasTex(512, 384, (x, w, h) => {
    const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0b1240'); gr.addColorStop(1, '#25306e'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    const r = rng(5); x.fillStyle = '#fff'; for (let i = 0; i < 80; i++) x.fillRect(r() * w, r() * h * 0.7, 2, 2);
    const mg = x.createRadialGradient(370, 100, 0, 370, 100, 90); mg.addColorStop(0, '#fffbe8'); mg.addColorStop(0.35, '#fff4c8'); mg.addColorStop(0.4, 'rgba(255,240,200,0.35)'); mg.addColorStop(1, 'rgba(255,240,200,0)');
    x.fillStyle = mg; x.fillRect(0, 0, w, h);
    x.fillStyle = '#0a0f2c'; for (let i = 0; i < 14; i++) { const bw = 20 + r() * 40, bh = 40 + r() * 120; x.fillRect(i * 38, h - bh, bw, bh); }
    x.fillStyle = '#ffd86a'; for (let i = 0; i < 40; i++) x.fillRect(r() * w, h - r() * 120, 4, 5);
    x.strokeStyle = '#d9d4c8'; x.lineWidth = 14; x.strokeRect(0, 0, w, h); x.beginPath(); x.moveTo(w / 2, 0); x.lineTo(w / 2, h); x.stroke();
  });
  const win = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.35), new THREE.MeshBasicMaterial({ map: winT })); win.position.set(-0.6, 1.75, -2.19); g.add(win);
  // bed (char sits on front edge at origin, facing +z)
  const bed = new THREE.Group(); bed.position.set(0, 0, -0.75); g.add(bed);
  M(new THREE.BoxGeometry(2.1, 0.3, 1.5), toon(0x8a6a4a), bed, { p: [0, 0.15, 0], ol: 0.01 });
  M(new THREE.BoxGeometry(2.0, 0.16, 1.45), toon(0xdfe6f5), bed, { p: [0, 0.38, 0], ol: 0.01 });
  M(new THREE.BoxGeometry(1.6, 0.06, 1.2), toon(0x7d90d8), bed, { p: [0.15, 0.48, 0.05], ol: 0.008 });
  M(new THREE.BoxGeometry(0.4, 0.12, 0.7), toon(0xffffff), bed, { p: [-0.82, 0.52, 0], ol: 0.008 });
  // desk + monitor + chair (char sits here in another shot: desk position)
  const desk = new THREE.Group(); desk.position.set(2.2, 0, -1.4); g.add(desk);
  M(new THREE.BoxGeometry(1.4, 0.05, 0.7), toon(0xc9a27a), desk, { p: [0, 0.76, 0], ol: 0.008 });
  for (const [dx, dz] of [[-0.62, -0.3], [0.62, -0.3], [-0.62, 0.3], [0.62, 0.3]]) M(new THREE.BoxGeometry(0.05, 0.76, 0.05), toon(0x5a4a3a), desk, { p: [dx, 0.38, dz], ol: 0 });
  M(new THREE.BoxGeometry(0.75, 0.45, 0.04), toon(0x15151c), desk, { p: [0, 1.12, -0.18], ol: 0.006 });
  M(new THREE.BoxGeometry(0.06, 0.15, 0.06), toon(0x15151c), desk, { p: [0, 0.85, -0.18], ol: 0 });
  const scrState = { day: -1, press: -1 };
  const scrT = canvasTex(768, 448, () => {});
  const drawScreen = (press, tries) => redraw(scrT, (x, w, h) => {
    x.fillStyle = '#f2f5fb'; x.fillRect(0, 0, w, h); x.fillStyle = '#2b2fd0'; x.fillRect(0, 0, w, 64);
    screenText(x, w, h, [['○○대학교 추가 합격자 조회', 44, 32, '#ffffff', true], ['수험번호 2027-0360', 130, 34, '#333'], ['현재 예비번호', 200, 30, '#666'], ['360', 290, 92, '#e0263f', true], [`조회 ${tries}회 · 변동 없음`, 350, 26, '#888']]);
    x.fillStyle = press ? '#1a1fa0' : '#2b2fd0'; x.beginPath(); x.roundRect(w / 2 - 130, 375, 260, 56, 28); x.fill();
    screenText(x, w, h, [['↻ 새로고침', 414, 30, '#fff', true]]);
  });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.71, 0.41), new THREE.MeshBasicMaterial({ map: scrT, toneMapped: false })); scr.position.set(0, 1.12, -0.157); desk.add(scr);
  const chair = new THREE.Group(); chair.position.set(2.2, 0, -0.75); g.add(chair);
  M(new THREE.BoxGeometry(0.5, 0.06, 0.5), toon(0x2a2a36), chair, { p: [0, 0.46, 0], ol: 0.006 });
  M(new THREE.CylinderGeometry(0.04, 0.04, 0.44), toon(0x2a2a36), chair, { p: [0, 0.22, 0], ol: 0 });
  M(new THREE.BoxGeometry(0.5, 0.55, 0.06), toon(0x2a2a36), chair, { p: [0, 0.78, 0.26], ol: 0.006 });
  // calendar
  const calT = canvasTex(256, 320, () => {});
  const drawCal = (d) => redraw(calT, (x, w, h) => {
    x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.fillStyle = '#d62a3c'; x.fillRect(0, 0, w, 70);
    x.fillStyle = '#fff'; x.font = `bold 40px ${KR}`; x.textAlign = 'center'; x.fillText(d < 32 ? '2월' : '3월', w / 2, 50);
    x.fillStyle = '#222'; x.font = `bold 150px ${KR}`; x.fillText(String(((d - 1) % 28) + 1), w / 2, 230);
    x.font = `28px ${KR}`; x.fillStyle = '#777'; x.fillText('추가합격 기다림…', w / 2, 290);
  });
  const cal = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 0.56), new THREE.MeshBasicMaterial({ map: calT, color: 0xb0b0c0 })); cal.position.set(1.2, 1.7, -2.18); g.add(cal);
  // lamp
  const lamp = new THREE.PointLight(0xffc27a, 2.2, 6, 1.5); lamp.position.set(2.75, 1.65, -1.55); g.add(lamp);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffd9a0, toneMapped: false })); bulb.position.copy(lamp.position); g.add(bulb);
  g.userData = { desk, chair, update(t, o = {}) {
    const day = Math.max(1, Math.floor(o.day || 1));
    if (day !== scrState.day) { scrState.day = day; drawCal(day); }
    const press = o.press ? 1 : 0; const tries = Math.floor(o.tries || 1);
    if (press * 10000 + tries !== scrState.press) { scrState.press = press * 10000 + tries; drawScreen(press, tries); }
  } };
  return g;
}

export function buildSky(ctx) {
  const g = new THREE.Group();
  // clouds
  const cloudT = canvasTex(256, 256, (x, w, h) => {
    const r = rng(9);
    for (let i = 0; i < 26; i++) { const cx = 40 + r() * 176, cy = 90 + r() * 90, rad = 30 + r() * 50; const gr = x.createRadialGradient(cx, cy, 0, cx, cy, rad); gr.addColorStop(0, 'rgba(255,255,255,0.9)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, w, h); }
  });
  const clouds = []; const r = rng(17);
  const cloudM = new THREE.SpriteMaterial({ map: cloudT, color: 0xffe1cc, transparent: true, depthWrite: false, fog: true });
  for (let i = 0; i < 70; i++) {
    const s = new THREE.Sprite(cloudM); const sc = 6 + r() * 10; s.scale.set(sc, sc * 0.55, 1);
    const b = [(r() - 0.5) * 80, -2.6 - r() * 3, -r() * 70 + 12]; clouds.push({ s, b, sp: 0.3 + r() * 0.5 }); g.add(s);
  }
  // rock pillar under the hero
  const rockG = new THREE.CylinderGeometry(1.4, 0.5, 4, 9, 3); const p = rockG.attributes.position; const rr = rng(4);
  for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y < 1.99) { p.setX(i, p.getX(i) * (0.85 + rr() * 0.3)); p.setZ(i, p.getZ(i) * (0.85 + rr() * 0.3)); } }
  rockG.computeVertexNormals(); rockG.translate(0, -2, 0);
  const rock = M(rockG, toon(0x5a5f86), g, { ol: 0.02 });
  const grass = M(new THREE.CylinderGeometry(1.42, 1.42, 0.06, 9), toon(0x7cc79a), g, { p: [0, -0.02, 0], ol: 0.015 });
  // floating gold platform (final chorus)
  const plat = new THREE.Group(); g.add(plat);
  M(new THREE.CylinderGeometry(2.6, 2.2, 0.3, 6), toon(0x2a2f6a), plat, { p: [0, -0.15, 0], ol: 0.02 });
  const platRimM = new THREE.MeshBasicMaterial({ color: 0xffd27a, toneMapped: false });
  const prim = new THREE.Mesh(new THREE.TorusGeometry(2.45, 0.035, 6, 6), platRimM); prim.rotation.x = -Math.PI / 2; prim.rotation.z = Math.PI / 6; prim.position.y = 0.01; plat.add(prim);
  for (let i = 0; i < 3; i++) { const ring = new THREE.Mesh(new THREE.TorusGeometry(3.2 + i * 0.6, 0.02, 6, 80), platRimM); ring.rotation.x = -Math.PI / 2; ring.position.y = -0.4 - i * 0.25; plat.add(ring); ring.userData.i = i; }
  // sun glow sprite
  const sun = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0x8a6a40, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  sun.scale.set(34, 34, 1); sun.position.set(0, 4, -120); g.add(sun);
  // certificate
  const certT = canvasTex(600, 800, (x, w, h) => {
    x.fillStyle = '#fff8e6'; x.fillRect(0, 0, w, h);
    x.strokeStyle = '#c9952a'; x.lineWidth = 22; x.strokeRect(24, 24, w - 48, h - 48); x.lineWidth = 4; x.strokeRect(54, 54, w - 108, h - 108);
    screenText(x, w, h, [['합 격 증', 200, 96, '#8a5a10', true], ['수험번호 2028-0001', 330, 36, '#5a4020'], ['위 학생은 본교의', 460, 38, '#5a4020'], ['최종 합격자임을 증명합니다', 520, 38, '#5a4020'], ['2028. 2.', 640, 34, '#5a4020']]);
    x.fillStyle = '#d4362a'; x.beginPath(); x.arc(w - 150, h - 150, 48, 0, 7); x.fill();
  });
  const cert = new THREE.Group(); g.add(cert);
  const certMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.75, 1.0), new THREE.MeshBasicMaterial({ map: certT, side: THREE.DoubleSide, toneMapped: false })); cert.add(certMesh);
  const certGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0x806030, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); certGlow.scale.set(2.2, 2.2, 1); certGlow.position.z = -0.05; cert.add(certGlow);
  // shattering 360 (points sampled from text geometry)
  const { TextGeometry } = window.__TG;
  const tg = new TextGeometry('360', { font: ctx.font, size: 1.6, depth: 0.3, curveSegments: 8, bevelEnabled: false }); tg.center();
  const surf = sampleSurface(tg, 3500, 77);
  const shPos = new Float32Array(surf.length); const shGeo = new THREE.BufferGeometry(); shGeo.setAttribute('position', new THREE.BufferAttribute(shPos, 3));
  const dirs = []; const rd = rng(88); for (let i = 0; i < surf.length / 3; i++) dirs.push([(rd() - 0.5) * 2, (rd() - 0.2) * 2, rd() * 2 + 0.5, rd()]);
  const shatter = new THREE.Points(shGeo, new THREE.PointsMaterial({ map: glowTex, color: 0xff6a7a, size: 0.06, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  shatter.frustumCulled = false; shatter.position.set(0, 1.6, -2.2); g.add(shatter);
  // fireworks
  const FW = 14, FP = 90; const fwPos = new Float32Array(FW * FP * 3), fwCol = new Float32Array(FW * FP * 3);
  const fwGeo = new THREE.BufferGeometry(); fwGeo.setAttribute('position', new THREE.BufferAttribute(fwPos, 3)); fwGeo.setAttribute('color', new THREE.BufferAttribute(fwCol, 3));
  const fw = new THREE.Points(fwGeo, new THREE.PointsMaterial({ map: glowTex, size: 0.32, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  fw.frustumCulled = false; g.add(fw);
  const fwR = rng(55); const fwDirs = []; for (let i = 0; i < FP; i++) { const u = fwR() * 2 - 1, a = fwR() * 6.283; const s = Math.sqrt(1 - u * u); fwDirs.push([s * Math.cos(a), u, s * Math.sin(a), 0.8 + fwR() * 0.4]); }
  const fwInfo = []; const palette = [[1, 0.8, 0.4], [0.5, 0.7, 1], [1, 0.4, 0.6], [0.7, 1, 0.8], [1, 1, 1], [0.7, 0.5, 1]];
  for (let i = 0; i < FW; i++) fwInfo.push({ x: (fwR() - 0.5) * 36, y: 8 + fwR() * 8, z: -20 - fwR() * 16, off: fwR() * 2.4, col: palette[i % palette.length] });
  // confetti
  const CN = 260; const conf = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.06, 0.1), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, toneMapped: false }), CN); conf.frustumCulled = false; g.add(conf);
  const cR = rng(66); const cInfo = []; const cc = new THREE.Color(); const cPal = [0xffd27a, 0x7aa2ff, 0xff7a9a, 0xffffff, 0x9affc8, 0xb08aff];
  for (let i = 0; i < CN; i++) { cInfo.push([(cR() - 0.5) * 10, cR() * 8, (cR() - 0.5) * 8, cR() * 6, 0.6 + cR() * 0.8]); conf.setColorAt(i, cc.set(cPal[i % cPal.length])); }
  // speed streaks for flying
  const SN = 160; const stPos = new Float32Array(SN * 6); const stGeo = new THREE.BufferGeometry(); stGeo.setAttribute('position', new THREE.BufferAttribute(stPos, 3));
  const streaks = new THREE.LineSegments(stGeo, new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.6, blending: THREE.AdditiveBlending, depthWrite: false })); streaks.frustumCulled = false; g.add(streaks);
  const sR = rng(99); const sInfo = []; for (let i = 0; i < SN; i++) sInfo.push([(sR() - 0.5) * 8, (sR() - 0.5) * 8, sR(), 0.5 + sR()]);

  const mtx = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1);
  g.userData = { rock, grass, plat, cert, shatter, update(t, o = {}, A) {
    clouds.forEach(c => { c.s.position.set(((c.b[0] + t * c.sp + 40) % 80) - 40, c.b[1] + (o.cloudY || 0), c.b[2]); });
    cloudM.color.set(o.cloudCol || 0xffe1cc);
    rock.visible = grass.visible = !!o.rock; plat.visible = !!o.plat;
    plat.children.forEach(ch => { if (ch.userData.i !== undefined) ch.rotation.z = t * (0.2 + ch.userData.i * 0.15) * (ch.userData.i % 2 ? -1 : 1); });
    platRimM.color.set(0xffd27a).multiplyScalar(0.8 + A.beatPulse * 0.8);
    sun.material.opacity = o.sun ?? 0.8; sun.position.y = o.sunY ?? 4;
    // certificate
    cert.visible = !!o.cert; if (o.cert) { cert.position.set(...(o.certPos || [0, 1.5, 1])); cert.rotation.y = o.certSpin ?? Math.sin(t) * 0.3; cert.scale.setScalar(o.cert); }
    // shatter: o.shatter = 0 (intact) .. 1+ (exploded)
    shatter.visible = o.shatter !== undefined;
    if (shatter.visible) {
      const k = Math.max(0, o.shatter); const ease = k * k;
      for (let i = 0; i < dirs.length; i++) { const d = dirs[i]; const kk = Math.max(0, ease * (0.6 + d[3] * 0.8));
        shPos[i * 3] = surf[i * 3] + d[0] * kk * 5; shPos[i * 3 + 1] = surf[i * 3 + 1] + d[1] * kk * 4 + kk * kk * 0.5; shPos[i * 3 + 2] = surf[i * 3 + 2] + d[2] * kk * 4; }
      shGeo.attributes.position.needsUpdate = true;
      shatter.material.color.set(k > 0.05 ? 0xffd9a0 : 0xff6a7a); shatter.material.opacity = Math.max(0, 1 - Math.max(0, k - 0.8) * 1.5);
    }
    // fireworks
    fw.visible = !!o.fireworks;
    if (fw.visible) {
      const period = 2.4;
      fwInfo.forEach((f, i) => { const age = ((t + f.off) % period); const cycle = Math.floor((t + f.off) / period); const rr2 = rng(i * 1000 + cycle); const cx = f.x + (rr2() - 0.5) * 8, cy = f.y + (rr2() - 0.5) * 3;
        const fade = 0.75 * Math.max(0, 1 - age / 1.6); const col = palette[(i + cycle) % palette.length];
        for (let j = 0; j < FP; j++) { const d = fwDirs[j]; const k = (1 - Math.exp(-age * 3)) * 3.2 * d[3]; const idx = (i * FP + j) * 3;
          fwPos[idx] = cx + d[0] * k; fwPos[idx + 1] = cy + d[1] * k - age * age * 0.8; fwPos[idx + 2] = f.z + d[2] * k;
          fwCol[idx] = col[0] * fade; fwCol[idx + 1] = col[1] * fade; fwCol[idx + 2] = col[2] * fade; } });
      fwGeo.attributes.position.needsUpdate = true; fwGeo.attributes.color.needsUpdate = true;
    }
    conf.visible = !!o.confetti;
    if (conf.visible) { for (let i = 0; i < CN; i++) { const c = cInfo[i]; v.set(c[0] + Math.sin(t * c[4] + c[3]) * 0.4, 7 - ((c[1] + t * 0.9 * c[4]) % 8), c[2]); e.set(t * 3 * c[4] + c[3], t * 2 + c[3], 0); q.setFromEuler(e); mtx.compose(v, q, one); conf.setMatrixAt(i, mtx); } conf.instanceMatrix.needsUpdate = true; }
    streaks.visible = !!o.streaks;
    if (streaks.visible && ctx.camera) {
      const cam = ctx.camera; const fwd = new THREE.Vector3(); cam.getWorldDirection(fwd); const up = new THREE.Vector3(0, 1, 0); const right = new THREE.Vector3().crossVectors(fwd, up).normalize(); const up2 = new THREE.Vector3().crossVectors(right, fwd);
      const dir = o.streakDir || fwd;
      sInfo.forEach((s, i) => { const d = 2 + ((s[2] * 20 - t * 14 * s[3]) % 20 + 20) % 20; const base = cam.position.clone().addScaledVector(fwd, d).addScaledVector(right, s[0]).addScaledVector(up2, s[1]);
        const end = base.clone().addScaledVector(dir, 1.2 * s[3]); stPos.set([base.x, base.y, base.z, end.x, end.y, end.z], i * 6); });
      stGeo.attributes.position.needsUpdate = true;
    }
  } };
  return g;
}

function sampleSurface(geo, n, seed) {
  const g = geo.index ? geo.toNonIndexed() : geo; const p = g.attributes.position; const tris = p.count / 3; const areas = []; let tot = 0;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let i = 0; i < tris; i++) { a.fromBufferAttribute(p, i * 3); b.fromBufferAttribute(p, i * 3 + 1); c.fromBufferAttribute(p, i * 3 + 2); tot += b.clone().sub(a).cross(c.clone().sub(a)).length() / 2; areas.push(tot); }
  const r = rng(seed); const out = new Float32Array(n * 3);
  for (let k = 0; k < n; k++) { const x = r() * tot; let lo = 0, hi = tris - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (areas[m] < x) lo = m + 1; else hi = m; }
    a.fromBufferAttribute(p, lo * 3); b.fromBufferAttribute(p, lo * 3 + 1); c.fromBufferAttribute(p, lo * 3 + 2); let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; }
    const q = a.clone().addScaledVector(b.clone().sub(a), u).addScaledVector(c.clone().sub(a), v); out.set([q.x, q.y, q.z], k * 3); }
  return out;
}
