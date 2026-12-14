// Stylized toon 3D model of the protagonist (blue hair, long blue coat, crystal wings).
import * as THREE from 'three';

export const toonGrad = (() => {
  const d = new Uint8Array([110, 110, 110, 255, 185, 185, 185, 255, 255, 255, 255, 255]);
  const t = new THREE.DataTexture(d, 3, 1);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();

export const toon = (color, o = {}) => new THREE.MeshToonMaterial({ color, gradientMap: toonGrad, ...o });

const olCache = new Map();
export function outlineMat(th = 0.005, color = 0x0b0d24) {
  const k = th + ':' + color;
  if (!olCache.has(k)) {
    olCache.set(k, new THREE.ShaderMaterial({
      uniforms: { th: { value: th }, col: { value: new THREE.Color(color) } },
      vertexShader: `uniform float th; void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position + normalize(normal) * th, 1.0); }`,
      fragmentShader: `uniform vec3 col; void main(){ gl_FragColor = vec4(col, 1.0); }`,
      side: THREE.BackSide,
    }));
  }
  return olCache.get(k);
}

export function M(geo, mat, parent, { p, r, ol = 0.005, olc } = {}) {
  const m = new THREE.Mesh(geo, mat);
  if (p) m.position.set(...p);
  if (r) m.rotation.set(...r);
  if (ol) m.add(new THREE.Mesh(geo, outlineMat(ol, olc)));
  parent.add(m);
  return m;
}

const G = (parent, p = [0, 0, 0]) => { const g = new THREE.Group(); g.position.set(...p); parent.add(g); return g; };

function coatTexture(kind, pal = {}) {
  const P = { a: '#2f33d6', b: '#2226c4', trim: '#eef3ff', trim2: '#5a6cff', hem: '#1a1c9a', stripes: true, ...pal };
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 512);
  g.addColorStop(0, P.a); g.addColorStop(1, P.b);
  x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  // front-edge piping (u≈0 and u≈1 are the front opening edges)
  x.fillStyle = P.trim; x.fillRect(0, 0, 9, 512); x.fillRect(503, 0, 9, 512);
  x.fillStyle = P.trim2; x.fillRect(9, 0, 10, 512); x.fillRect(493, 0, 10, 512);
  if (kind === 'skirt' && P.stripes) {
    x.strokeStyle = '#f4f7ff'; x.lineCap = 'round';
    for (const [w, off] of [[9, 0], [6, 34]]) {
      x.lineWidth = w;
      x.beginPath(); x.moveTo(0, 360 + off); x.quadraticCurveTo(70, 470 + off * 0.3, 190, 478 + off * 0.4); x.stroke();
      x.beginPath(); x.moveTo(512, 360 + off); x.quadraticCurveTo(442, 470 + off * 0.3, 322, 478 + off * 0.4); x.stroke();
    }
    x.fillStyle = P.hem; x.fillRect(0, 500, 512, 12);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function wingTexture() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 64;
  const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 256, 0);
  g.addColorStop(0, '#7b7cff'); g.addColorStop(0.6, '#9aa4ff'); g.addColorStop(1, '#bfe6ff');
  x.fillStyle = g; x.fillRect(0, 0, 256, 64);
  x.fillStyle = 'rgba(255,255,255,0.85)'; x.fillRect(20, 26, 220, 7);
  x.fillStyle = 'rgba(70,60,200,0.8)'; x.fillRect(0, 0, 256, 5); x.fillRect(0, 59, 256, 5);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// Head sphere with a narrowed anime chin.
function headGeo(r, segW = 40, segH = 30, phiS, phiL, thS, thL) {
  const g = new THREE.SphereGeometry(r, segW, segH, phiS, phiL, thS, thL);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    let x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    if (y < 0) {
      const k = -y / r;
      x *= 1 - 0.32 * k * k;
      z *= 1 - 0.12 * k;
      if (z > 0) z *= 1 + 0.08 * k; // chin forward a touch
    }
    p.setXYZ(i, x, y * 1.12, z * 1.02);
  }
  g.computeVertexNormals();
  return g;
}

// O.outfit: 'coat' (hero) | 'hoodie' | 'suit'; O.hair: 'spiky' | 'short' | 'prof'; O.col overrides colors.
export function buildCharacter(faceTex, O = {}) {
  O = { outfit: 'coat', hair: 'spiky', wings: true, headW: 1, bodyW: 1, ...O };
  const K = { skin: 0xf7dccb, shirt: 0xeef1f8, pants: 0x161b3c, shoes: 0x16161c, hair: 0x1a2fb0, hairD: 0x13238a, tie: 0x2830c4, sleeve: 0x2b2fd0, cuff: 0x10124a, collar: 0x2a2ec8, ...(O.col || {}) };
  const C = { faceTex, O };
  const skin = toon(K.skin), shirt = toon(K.shirt), navy = toon(K.pants), black = toon(K.shoes);
  const hairM = toon(K.hair), hairD = toon(K.hairD), gray = toon(0x8a93a3), tieM = toon(K.tie), belt = toon(0x4a2a1e);
  const coatUp = toon(0xffffff, { map: coatTexture('upper', O.pal), side: THREE.DoubleSide });
  const coatLo = toon(0xffffff, { map: coatTexture('skirt', O.pal), side: THREE.DoubleSide });
  const sleeve = toon(K.sleeve);
  const isCoat = O.outfit === 'coat', isHood = O.outfit === 'hoodie', isSuit = O.outfit === 'suit';
  C.mats = { coatUp, coatLo };

  const root = new THREE.Group(); C.root = root;
  const hips = G(root, [0, 0.95, 0]); C.hips = hips;
  const spine = G(hips); C.spine = spine;
  const chest = G(spine, [0, 0.22, 0]); C.chest = chest;

  // ---- torso
  const belly = new THREE.CylinderGeometry(0.135, 0.13, 0.24, 20); belly.scale(O.bodyW, 1, 0.72 * O.bodyW); belly.translate(0, 0.1, 0);
  M(belly, shirt, spine);
  const ch = new THREE.CylinderGeometry(0.16, 0.135, 0.3, 20); ch.scale(O.bodyW, 1, 0.72 * O.bodyW); ch.translate(0, 0.13, 0);
  M(ch, shirt, chest);
  const beltG = new THREE.CylinderGeometry(0.138, 0.138, 0.03, 20); beltG.scale(1, 1, 0.74);
  M(beltG, belt, spine, { p: [0, -0.005, 0], ol: 0.003 });
  const pelvis = new THREE.CylinderGeometry(0.135, 0.15, 0.16, 20); pelvis.scale(1, 1, 0.74);
  M(pelvis, navy, hips, { p: [0, -0.09, 0] });
  if (!isHood) {
  // tie
  const tie = new THREE.BoxGeometry(0.045, 0.36, 0.012);
  const tieMesh = M(tie, tieM, chest, { p: [0, 0.07, 0.105], r: [-0.08, 0, 0], ol: 0.003 });
  M(new THREE.BoxGeometry(0.07, 0.008, 0.008), gray, tieMesh, { p: [0, -0.06, 0.009], ol: 0 });
  M(new THREE.ConeGeometry(0.032, 0.05, 4), tieM, tieMesh, { p: [0, -0.2, 0], r: [Math.PI, Math.PI / 4, 0], ol: 0.003 });
  M(new THREE.BoxGeometry(0.05, 0.035, 0.02), tieM, chest, { p: [0, 0.255, 0.11], ol: 0.003 }); // knot
  // collar
  const col = new THREE.CylinderGeometry(0.062, 0.075, 0.06, 16, 1, true);
  M(col, toon(0xf4f6fc, { side: THREE.DoubleSide }), chest, { p: [0, 0.29, 0.0], ol: 0.003 });
  }

  // upper coat (open front)
  const gapU = isHood ? 0.3 : isSuit ? 0.7 : 0.62;
  const cu = new THREE.CylinderGeometry(0.17, 0.155, 0.5, 28, 1, true, gapU / 2, Math.PI * 2 - gapU);
  cu.scale(O.bodyW, 1, 0.8 * O.bodyW);
  M(cu, coatUp, chest, { p: [0, 0.03, 0] });
  if (isHood && O.hood !== false) { const hood = new THREE.TorusGeometry(0.1, 0.035, 8, 20); hood.scale(1, 1, 0.8); M(hood, toon(K.sleeve), chest, { p: [0, 0.3, -0.04], r: [Math.PI / 2 + 0.4, 0, 0] }); }
  // yoke / pauldrons
  if (isCoat) for (const s of [-1, 1]) {
    const pd = new THREE.SphereGeometry(0.085, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2); pd.scale(1.25, 0.42, 1.05);
    M(pd, gray, chest, { p: [s * 0.15, 0.265, -0.01], r: [0, 0, -s * 0.25] });
  }
  // coat collar stand
  if (isCoat || isSuit) {
  const cc = new THREE.CylinderGeometry(0.1, 0.13, 0.07, 20, 1, true, 0.5, Math.PI * 2 - 1.0);
  M(cc, toon(K.collar, { side: THREE.DoubleSide }), chest, { p: [0, 0.3, -0.005] });
  }
  // badges
  const badgeCols = [0xffd23a, 0x2a7bff, 0xf2f2f2, 0x222222, 0xffe08a, 0x9ad0ff];
  const bpos = [[0.09, 0.15], [0.115, 0.05], [0.1, -0.03], [-0.1, 0.13], [-0.12, 0.02], [-0.1, -0.06]];
  if (isCoat) bpos.forEach(([bx, by], i) => {
    const ang = Math.atan2(bx, 0.135);
    M(new THREE.CylinderGeometry(0.016, 0.016, 0.006, 12), toon(badgeCols[i]), chest,
      { p: [bx, by, 0.125 * Math.cos(ang) + 0.005], r: [Math.PI / 2, 0, -ang], ol: 0.002 });
  });

  // lower coat (skirt) on hips
  const gapL = isHood ? 0.3 : 0.72, skLen = isCoat ? 0.84 : isSuit ? 0.26 : 0.14, skBot = isCoat ? 0.31 : isSuit ? 0.175 : 0.16;
  const sk = new THREE.CylinderGeometry(0.155, skBot, skLen, 32, 4, true, gapL / 2, Math.PI * 2 - gapL);
  sk.scale(O.bodyW, 1, 0.82 * O.bodyW); sk.translate(0, -skLen / 2, 0);
  const skirtPivot = G(hips, [0, 0.03, 0]);
  M(sk, coatLo, skirtPivot);
  C.skirt = skirtPivot;

  // ---- neck & head
  M(new THREE.CylinderGeometry(0.042, 0.048, 0.1, 12), skin, chest, { p: [0, 0.32, 0] });
  const neck = G(chest, [0, 0.34, 0]); C.neck = neck;
  const head = G(neck, [0, 0.12, 0.005]); C.head = head;
  const R = 0.118;
  head.scale.x = O.headW;
  M(headGeo(R), skin, head);
  // ears
  for (const s of [-1, 1]) {
    const e = new THREE.SphereGeometry(0.025, 10, 8); e.scale(0.5, 1, 0.8);
    M(e, skin, head, { p: [s * 0.112, -0.01, 0], ol: 0.003 });
  }
  // face decal
  const faceGeo = headGeo(R * 1.004, 40, 30, Math.PI / 2 - 0.95, 1.9, 0.95, 1.5);
  C.faceMat = new THREE.MeshBasicMaterial({ map: faceTex.neutral, transparent: true, depthWrite: false });
  const face = new THREE.Mesh(faceGeo, C.faceMat); face.renderOrder = 2; head.add(face);

  // hair
  const spike = (len, rad, pos, rot, m = hairM, flat = 0.5) => {
    const g = new THREE.ConeGeometry(rad, len, 4); g.rotateY(Math.PI / 4); g.scale(1, 1, flat); g.rotateX(Math.PI); g.translate(0, -len / 2, 0);
    return M(g, m, head, { p: pos, r: rot, ol: 0.004 });
  };
  if (O.hair === 'spiky') {
  // cap tilted back so its front edge sits above the brows
  const hairCap = new THREE.SphereGeometry(R * 1.1, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.5);
  hairCap.scale(1.04, 1.12, 1.08);
  M(hairCap, hairM, head, { p: [0, 0.008, -0.012], r: [-0.38, 0, 0] });
  const back = new THREE.SphereGeometry(R * 1.02, 24, 16); back.scale(1.06, 1.04, 0.95);
  M(back, hairM, head, { p: [0, -0.004, -0.04] });
  // bangs over the forehead
  const bangs = [[-0.09, 0.08, 0.085], [-0.055, 0.095, 0.085], [-0.018, 0.095, 0.078], [0.02, 0.098, 0.09], [0.056, 0.092, 0.08], [0.09, 0.078, 0.08]];
  bangs.forEach(([bx, by, len]) => { const zf = Math.sqrt(Math.max(0, (R * 1.12) ** 2 - bx * bx - (by * 0.8) ** 2));
    spike(len, 0.034, [bx, by, zf * 0.98], [-0.32, 0, -bx * 2.2]); });
  // sides (over the ears)
  for (const s of [-1, 1]) {
    spike(0.13, 0.036, [s * 0.112, 0.05, 0.035], [-0.12, 0, s * 0.2]);
    spike(0.12, 0.036, [s * 0.118, 0.04, -0.03], [0.1, 0, s * 0.35]);
    spike(0.11, 0.034, [s * 0.1, 0.06, -0.085], [0.5, 0, s * 0.5], hairD);
  }
  // back and crown spikes for an anime silhouette
  for (let i = 0; i < 5; i++) {
    const a = -0.9 + i * 0.45;
    spike(0.11, 0.038, [Math.sin(a) * 0.085, -0.03 + (i % 2) * 0.03, -0.1], [0.55, 0, a * 0.5], hairD);
  }
  for (let i = 0; i < 4; i++) {
    const a = -0.6 + i * 0.4;
    spike(0.1, 0.04, [Math.sin(a) * 0.07, 0.11, -0.06], [1.9, 0, a * 0.8]);
  }
  const ah = new THREE.TorusGeometry(0.04, 0.007, 6, 12, Math.PI * 1.1);
  if (O.ahoge !== false) M(ah, hairM, head, { p: [0.0, 0.17, 0.0], r: [0, Math.PI / 2, 0.4], ol: 0.003 });

  } else if (O.hair === 'mohawk') {
    // shaved dark sides, tall blue spikes swept up and back on top
    const sides = new THREE.SphereGeometry(R * 1.04, 28, 16, 0, Math.PI * 2, 0, Math.PI * 0.55); sides.scale(1.03, 1.05, 1.06);
    M(sides, hairD, head, { p: [0, 0.0, -0.01], r: [-0.25, 0, 0] });
    const top = new THREE.SphereGeometry(R * 0.95, 20, 10, 0, Math.PI * 2, 0, Math.PI * 0.35); top.scale(0.8, 1.2, 1.1);
    M(top, hairM, head, { p: [0, 0.035, 0.0] });
    for (let i = 0; i < 9; i++) { const z = 0.09 - (i % 5) * 0.045, x = (Math.floor(i / 5) ? 0.03 : -0.03) * (i % 2 ? 1 : -0.4);
      spike(0.12 + 0.03 * Math.sin(i * 2.1), 0.04, [x, 0.1, z], [Math.PI - 0.5 - (0.09 - z) * 6, 0, x * 6], hairM, 0.6); }
  } else if (O.hair === 'short') {
    // black short cut with a straight fringe
    const cap = new THREE.SphereGeometry(R * 1.1, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.52); cap.scale(1.05, 1.08, 1.08);
    M(cap, hairM, head, { p: [0, 0.0, -0.008], r: [-0.22, 0, 0] });
    const back = new THREE.SphereGeometry(R * 1.03, 24, 16); back.scale(1.06, 1.0, 0.95);
    M(back, hairM, head, { p: [0, -0.01, -0.04] });
    for (let i = 0; i < 8; i++) { const bx = -0.1 + i * 0.0285; const zf = Math.sqrt(Math.max(0, (R * 1.1) ** 2 - bx * bx - 0.06 ** 2));
      spike(0.07 + (i % 2) * 0.012, 0.03, [bx, 0.085, zf * 0.98], [-0.28, 0, -bx * 1.2], hairM, 0.4); }
    for (const s of [-1, 1]) spike(0.09, 0.034, [s * 0.11, 0.05, 0.02], [-0.05, 0, s * 0.12], hairM, 0.4);
  } else if (O.hair === 'prof') {
    // balding: grey fringe around the sides and back, grey beard
    const ring = new THREE.SphereGeometry(R * 1.06, 28, 16, Math.PI * 0.05, Math.PI * 0.9, Math.PI * 0.32, Math.PI * 0.4); ring.scale(1.04, 1.1, 1.06);
    M(ring, hairM, head, { p: [0, 0.0, -0.01], r: [0, Math.PI, 0] });
    for (const s of [-1, 1]) spike(0.07, 0.03, [s * 0.112, 0.05, 0.0], [0, 0, s * 0.3], hairM, 0.6);
    const beard = new THREE.SphereGeometry(R * 1.03, 24, 10, Math.PI * 0.1, Math.PI * 0.8, Math.PI * 0.74, Math.PI * 0.2);
    { const p = beard.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y < 0) { const k = -y / R; p.setX(i, p.getX(i) * (1 - 0.32 * k * k)); } p.setY(i, p.getY(i) * 1.12); } beard.computeVertexNormals(); }
    M(beard, hairM, head, { p: [0, -0.012, 0.004], r: [0, 0, 0] });
  }
  // ---- arms
  C.sh = {}; C.el = {}; C.wr = {}; C.hand = {};
  for (const s of [1, -1]) {
    const k = s > 0 ? 'L' : 'R';
    const sh = G(chest, [s * 0.19, 0.235, 0]); C.sh[k] = sh;
    const ua = new THREE.CylinderGeometry(0.056, 0.052, 0.3, 14); ua.translate(0, -0.14, 0);
    M(ua, sleeve, sh);
    M(new THREE.SphereGeometry(0.058, 14, 10), sleeve, sh, { ol: 0 });
    const el = G(sh, [0, -0.29, 0]); C.el[k] = el;
    const fa = new THREE.CylinderGeometry(0.051, 0.06, 0.27, 14); fa.translate(0, -0.13, 0);
    M(fa, sleeve, el);
    M(new THREE.SphereGeometry(0.052, 12, 8), sleeve, el, { ol: 0 });
    M(new THREE.CylinderGeometry(0.062, 0.062, 0.014, 14), shirt, el, { p: [0, -0.215, 0], ol: 0.002 });
    M(new THREE.CylinderGeometry(0.061, 0.061, 0.03, 14), toon(K.cuff), el, { p: [0, -0.25, 0], ol: 0.002 });
    const wr = G(el, [0, -0.275, 0]); C.wr[k] = wr;
    const hg = new THREE.SphereGeometry(0.04, 14, 10); hg.scale(0.75, 1.25, 0.55);
    const hand = M(hg, skin, wr, { p: [0, -0.045, 0], ol: 0.003 });
    const th = new THREE.CapsuleGeometry(0.011, 0.03, 4, 6);
    M(th, skin, wr, { p: [-s * 0.0, -0.03, 0.025], r: [0.5, 0, s * 0.2], ol: 0.002 });
    C.hand[k] = hand;
  }

  // ---- legs
  C.hip = {}; C.kn = {}; C.an = {};
  for (const s of [1, -1]) {
    const k = s > 0 ? 'L' : 'R';
    const hp = G(hips, [s * 0.075, -0.06, 0]); C.hip[k] = hp;
    const th = new THREE.CylinderGeometry(0.075, 0.064, 0.44, 14); th.translate(0, -0.21, 0);
    M(th, navy, hp);
    const kn = G(hp, [0, -0.43, 0]); C.kn[k] = kn;
    M(new THREE.SphereGeometry(0.064, 12, 8), navy, kn, { ol: 0 });
    const sn = new THREE.CylinderGeometry(0.063, 0.07, 0.42, 14); sn.translate(0, -0.21, 0);
    M(sn, navy, kn);
    const an = G(kn, [0, -0.41, 0]); C.an[k] = an;
    const shoe = new THREE.CapsuleGeometry(0.05, 0.12, 4, 10); shoe.rotateX(Math.PI / 2); shoe.scale(1, 0.75, 1);
    M(shoe, black, an, { p: [0, -0.012, 0.04] });
  }

  // ---- wings (crystal blades)
  C.wingSides = {};
  if (O.wings) {
  const wingMat = new THREE.MeshBasicMaterial({ map: wingTexture(), color: 0xd8d8f0, transparent: true, opacity: 0.9, side: THREE.DoubleSide, toneMapped: false });
  C.wingMat = wingMat;
  const wings = G(chest, [0, 0.18, -0.16]); C.wings = wings;
  const bladeGeo = (L, w) => {
    const s = new THREE.Shape();
    s.moveTo(0, 0); s.lineTo(L, w * 0.55); s.lineTo(L - w * 0.5, w * 1.35); s.lineTo(-w * 0.2, w);
    s.closePath();
    const g = new THREE.ShapeGeometry(s);
    // remap uv to 0..1 along length
    const uv = g.attributes.uv, p = g.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + w * 0.2) / (L + w * 0.2), (p.getY(i)) / (w * 1.35));
    return g;
  };
  const blades = [[0.5, 0.07, 0.42, 0.12, 0.05], [0.36, 0.06, 0.12, 0.0, 0.03], [0.24, 0.05, -0.12, -0.11, 0.0]];
  for (const s of [1, -1]) {
    const side = G(wings, [s * 0.1, 0, 0]);
    side.scale.x = s;
    C.wingSides[s > 0 ? 'L' : 'R'] = side;
    side.userData.blades = blades.map(([L, w, ang, y, z]) => {
      const b = new THREE.Mesh(bladeGeo(L, w), wingMat);
      b.position.set(0.04, y, z - 0.02); b.rotation.z = ang;
      side.add(b);
      const edge = new THREE.LineSegments(new THREE.EdgesGeometry(b.geometry), new THREE.LineBasicMaterial({ color: 0x3d2fb8 }));
      b.add(edge);
      return b;
    });
  }
  }

  // ---- props
  const phone = new THREE.Group();
  M(new THREE.BoxGeometry(0.075, 0.15, 0.01), black, phone, { ol: 0.002 });
  C.phoneScreenMat = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.066, 0.135), C.phoneScreenMat);
  scr.position.z = 0.0055; phone.add(scr);
  phone.position.set(0, -0.08, 0.035); phone.rotation.set(-0.2, 0, 0);
  C.wr.R.add(phone); C.phone = phone; phone.visible = false;

  const pencil = new THREE.Group();
  M(new THREE.CylinderGeometry(0.005, 0.005, 0.14, 6), toon(0xffc83a), pencil, { ol: 0.002 });
  M(new THREE.ConeGeometry(0.005, 0.02, 6), toon(0x3a2a1a), pencil, { p: [0, -0.08, 0], r: [Math.PI, 0, 0], ol: 0 });
  pencil.position.set(0, -0.07, 0.03); pencil.rotation.set(1.1, 0, 0);
  C.wr.R.add(pencil); C.pencil = pencil; pencil.visible = false;

  // sword (blade along the hand's local +z)
  C.sword = makeSword(O.swordColor || 0x7ab8ff); C.sword.position.set(0, -0.055, 0.0); C.wr.R.add(C.sword); C.sword.visible = false;

  // blob shadow
  const sc = document.createElement('canvas'); sc.width = sc.height = 128;
  const sx = sc.getContext('2d'); const sg = sx.createRadialGradient(64, 64, 0, 64, 64, 64);
  sg.addColorStop(0, 'rgba(0,0,0,0.55)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); sx.fillStyle = sg; sx.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.9), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.003; root.add(shadow); C.shadow = shadow;

  return C;
}

// ---------- pose application ----------
const Z3 = [0, 0, 0];
function setR(obj, v) { v = v || Z3; obj.rotation.set(v[0] || 0, v[1] || 0, v[2] || 0); }

export function applyPose(C, P) {
  C.hips.position.y = 0.95 + (P.hipsY || 0);
  C.hips.position.x = P.hipsX || 0;
  C.hips.position.z = P.hipsZ || 0;
  setR(C.hips, P.hips); setR(C.spine, P.spine); setR(C.chest, P.chest);
  setR(C.neck, P.neck); setR(C.head, P.head);
  setR(C.sh.L, P.lSh); setR(C.sh.R, P.rSh);
  setR(C.el.L, P.lEl); setR(C.el.R, P.rEl);
  setR(C.wr.L, P.lWr); setR(C.wr.R, P.rWr);
  setR(C.hip.L, P.lHip); setR(C.hip.R, P.rHip);
  setR(C.kn.L, P.lKn); setR(C.kn.R, P.rKn);
  setR(C.an.L, P.lAn); setR(C.an.R, P.rAn);
  // skirt follows thighs a bit
  const lx = (P.lHip || Z3)[0] || 0, rx = (P.rHip || Z3)[0] || 0;
  C.skirt.rotation.set(Math.min(lx, rx) * 0.35 + (P.skirtX || 0), 0, (P.skirtZ || 0));
  const fl = P.flare || 1;
  C.skirt.scale.set(fl, (P.skirtLen ?? 1) * (1 - (fl - 1) * 0.3), fl);
  // wings
  const spread = P.wingSpread ?? 1, flap = P.wingFlap || 0;
  if (C.wings) for (const k of ['L', 'R']) {
    const s = C.wingSides[k];
    s.rotation.set(0, -0.35 * (1 - spread) + flap * 0.35, flap * 0.15);
    s.scale.y = 0.4 + 0.6 * spread;
    s.userData.blades.forEach((b, i) => { b.scale.x = 0.35 + 0.65 * spread * (1 + (P.wingGrow || 0) * (0.25 + i * 0.1)); });
  }
  if (C.wings) C.wings.visible = spread > 0.02;
  // spin: extra turn around the hips
  if (P.spin) C.hips.rotation.y += P.spin;
}

export function setFace(C, name, blink) {
  const t = C.faceTex[name + (blink ? '_b' : '')] || C.faceTex.neutral;
  if (C.faceMat.map !== t) { C.faceMat.map = t; C.faceMat.needsUpdate = true; }
}

export function makeSword(glow) {
  const g = new THREE.Group();
  const inner = new THREE.Group(); inner.rotation.x = Math.PI / 2; g.add(inner); // +y -> +z
  M(new THREE.CylinderGeometry(0.014, 0.014, 0.17, 8), toon(0x2a1a14), inner, { p: [0, -0.02, 0], ol: 0.002 });
  M(new THREE.BoxGeometry(0.11, 0.018, 0.035), toon(0xd8b04a), inner, { p: [0, 0.07, 0], ol: 0.002 });
  const blade = new THREE.BoxGeometry(0.03, 0.8, 0.006); blade.translate(0, 0.48, 0);
  M(blade, new THREE.MeshBasicMaterial({ color: 0xe8eef8 }), inner, { ol: 0.002 });
  const glowM = new THREE.MeshBasicMaterial({ color: new THREE.Color(glow).multiplyScalar(1.6), transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
  const gb = new THREE.BoxGeometry(0.05, 0.8, 0.02); gb.translate(0, 0.48, 0);
  inner.add(new THREE.Mesh(gb, glowM));
  g.userData.tipLocal = new THREE.Vector3(0, 0, 0.85);
  return g;
}

// The round "ball" dancer: one big head-body with a giant ear, stubby feet and floating hands.
export function buildBall(faceTex) {
  const C = { faceTex, ball: true };
  const skin = toon(0xf2cfae), hairM = toon(0x1c1816), shoe = toon(0x1a1a1a), earIn = toon(0xd99a80);
  const root = new THREE.Group(); C.root = root;
  const rig = G(root); rig.scale.setScalar(1.3);
  const body = G(rig, [0, 0.46, 0]); C.body = body;
  const Rb = 0.42;
  const bg = new THREE.SphereGeometry(Rb, 40, 30); bg.scale(1.05, 0.95, 1.0);
  M(bg, skin, body, { ol: 0.008 });
  const fg = new THREE.SphereGeometry(Rb * 1.004, 40, 30, Math.PI / 2 - 0.85, 1.7, 0.9, 1.35); fg.scale(1.05, 0.95, 1.0);
  C.faceMat = new THREE.MeshBasicMaterial({ map: faceTex.smug, transparent: true, depthWrite: false });
  const face = new THREE.Mesh(fg, C.faceMat); face.renderOrder = 2; body.add(face);
  // bowl haircut
  const cap = new THREE.SphereGeometry(Rb * 1.03, 36, 16, 0, Math.PI * 2, 0, Math.PI * 0.3); cap.scale(1.05, 0.98, 1.02);
  M(cap, hairM, body, { p: [0, 0.0, -0.02], r: [-0.18, 0, 0], ol: 0.006 });
  for (let i = 0; i < 9; i++) { const a = -0.75 + i * 0.19; const g = new THREE.ConeGeometry(0.05, 0.1, 4); g.scale(1, 1, 0.4); g.rotateX(Math.PI); g.translate(0, -0.05, 0);
    M(g, hairM, body, { p: [Math.sin(a) * Rb * 0.95, 0.3, Math.cos(a) * Rb * 0.66], r: [-0.5, a, 0], ol: 0.004 }); }
  // the giant ear (character's right side)
  const ear = G(body, [-Rb * 0.98, 0.08, -0.02]); ear.rotation.set(0, -0.35, 0.15); C.ear = ear;
  const eo = new THREE.SphereGeometry(0.2, 24, 16); eo.scale(0.35, 1.25, 0.95); M(eo, skin, ear, { ol: 0.006 });
  const ei = new THREE.SphereGeometry(0.15, 20, 12); ei.scale(0.25, 1.05, 0.75); M(ei, earIn, ear, { p: [-0.04, 0.0, 0.01], ol: 0 });
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowSprite(), color: 0xffc860, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  glow.scale.set(0.5, 0.6, 1); glow.position.set(-0.08, 0, 0.02); ear.add(glow); C.earGlow = glow;
  // floating mitten hands and stubby feet
  C.handL = M(new THREE.SphereGeometry(0.07, 14, 10), skin, rig, { ol: 0.004 });
  C.handR = M(new THREE.SphereGeometry(0.07, 14, 10), skin, rig, { ol: 0.004 });
  const fgeo = new THREE.CapsuleGeometry(0.06, 0.1, 4, 10); fgeo.rotateX(Math.PI / 2); fgeo.scale(1, 0.7, 1);
  C.footL = M(fgeo, shoe, rig, { ol: 0.004 }); C.footR = M(fgeo, shoe, rig, { ol: 0.004 });
  const sc = document.createElement('canvas'); sc.width = sc.height = 64; const sx = sc.getContext('2d'); const sg = sx.createRadialGradient(32, 32, 0, 32, 32, 32);
  sg.addColorStop(0, 'rgba(0,0,0,0.5)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); sx.fillStyle = sg; sx.fillRect(0, 0, 64, 64);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 1.0), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.004; root.add(shadow); C.shadow = shadow;
  return C;
}
let _gs; function glowSprite() { if (_gs) return _gs; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.4, 'rgba(255,220,150,0.5)'); g.addColorStop(1, 'rgba(255,200,100,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return (_gs = new THREE.CanvasTexture(c)); }

// Map a humanoid pose onto the ball: bounce from hipsY, tilt from spine/chest, hands from shoulder angles, feet from hips.
export function applyBallPose(C, P, t) {
  const g = (k, i) => ((P[k] || [0, 0, 0])[i] || 0);
  const crouch = Math.min(0, P.hipsY || 0), air = Math.max(0, P.hipsY || 0);
  C.body.position.set(P.hipsX || 0, 0.46 + crouch * 0.35 + air * 1.2, 0);
  C.body.scale.set(1 - crouch * 0.25, 1 + crouch * 0.35, 1 - crouch * 0.25);
  C.body.rotation.set(0.5 * (g('spine', 0) + g('chest', 0) * 0.5 + g('head', 0) * 0.4), g('hips', 1) + g('spine', 1) + g('head', 1) * 0.5 + (P.spin || 0), g('hips', 2) + g('spine', 2) - (P.hipsX || 0) * 1.5);
  for (const [k, s, hand] of [['lSh', 1, C.handL], ['rSh', -1, C.handR]]) {
    const ax = g(k, 0), az = g(k, 2) * s; // raise forward / sideways
    const dir = new THREE.Vector3(s * Math.sin(Math.min(az, 2.9)) * 0.9, -Math.cos(Math.min(az, 2.9)) * Math.cos(ax), -Math.sin(ax));
    hand.position.copy(C.body.position).add(new THREE.Vector3(s * 0.4, 0.05, 0.05)).addScaledVector(dir.normalize(), 0.28);
  }
  for (const [k, s, foot] of [['lHip', 1, C.footL], ['rHip', -1, C.footR]]) {
    const kick = -g(k, 0); foot.position.set(s * 0.16 + (P.hipsX || 0) + g(k, 2) * 0.3 * s, 0.045 + Math.max(0, kick) * 0.12 + air * 0.6, 0.05 + kick * 0.18);
    foot.rotation.set(-kick * 0.6, 0, 0);
  }
  C.ear.rotation.z = 0.15 + Math.sin(t * 9) * 0.06;
  C.earGlow.material.opacity = 0.6 + 0.4 * Math.sin(t * 5);
}
