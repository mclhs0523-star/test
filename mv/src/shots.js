// Shot list + procedural poses, all as pure functions of time.
const PI = Math.PI;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
const L3 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
const orbit = (c, r, ang, h) => [c[0] + Math.sin(ang) * r, h, c[2] + Math.cos(ang) * r];

export function mixPose(a, b, k) {
  const o = {}; const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  for (const key of keys) {
    const va = a[key], vb = b[key];
    if (Array.isArray(va) || Array.isArray(vb)) { const x = va || [0, 0, 0], y = vb || [0, 0, 0]; o[key] = [lerp(x[0] || 0, y[0] || 0, k), lerp(x[1] || 0, y[1] || 0, k), lerp(x[2] || 0, y[2] || 0, k)]; }
    else { const def = (key === 'wingSpread' || key === 'flare') ? 1 : 0; o[key] = lerp(va ?? def, vb ?? def, k); }
  }
  return o;
}

// ---------------- poses ----------------
const P = {
  stand: (t) => ({ chest: [0.02 * Math.sin(t * 2), 0, 0], head: [0.03 * Math.sin(t * 0.9), 0.05 * Math.sin(t * 0.5), 0], lSh: [0.05, 0, 0.12], rSh: [0.05, 0, -0.12], lEl: [-0.18, 0, 0], rEl: [-0.18, 0, 0], lHip: [0, 0, 0.03], rHip: [0, 0, -0.03], wingSpread: 0.75, wingFlap: 0.1 * Math.sin(t * 1.5) }),
  sad: (t) => ({ spine: [0.12, 0, 0], chest: [0.1 + 0.015 * Math.sin(t * 1.6), 0, 0], neck: [0.15, 0, 0], head: [0.3, 0, 0.05], lSh: [0.12, 0, 0.06], rSh: [0.12, 0, -0.06], lEl: [-0.1, 0, 0], rEl: [-0.1, 0, 0], lHip: [0, 0, 0.02], rHip: [0, 0, -0.02], wingSpread: 0.3 }),
  sitWrite: (t) => ({ hipsY: -0.47, lHip: [-1.5, 0, 0.06], rHip: [-1.5, 0, -0.06], lKn: [1.45, 0, 0], rKn: [1.45, 0, 0], lAn: [0.05, 0, 0], rAn: [0.05, 0, 0],
    spine: [0.2, 0, 0], chest: [0.1, 0, 0], neck: [0.05, 0, 0], head: [0.15 + 0.03 * Math.sin(t * 1.3), 0.05 * Math.sin(t * 0.7), 0],
    rSh: [-0.85, 0, -0.12], rEl: [-1.05, 0.2, 0], rWr: [0.25 + 0.12 * Math.sin(t * 13), 0, 0.12 * Math.sin(t * 9)],
    lSh: [-0.7, 0, 0.22], lEl: [-1.2, -0.3, 0], lWr: [0.3, 0, 0], skirtX: -0.5, skirtLen: 0.6, flare: 1.0, wingSpread: 0.25 }),
  sitUp: (t) => ({ hipsY: -0.47, lHip: [-1.5, 0, 0.06], rHip: [-1.5, 0, -0.06], lKn: [1.45, 0, 0], rKn: [1.45, 0, 0],
    spine: [0.05, 0, 0], chest: [0.0, 0, 0], head: [-0.12 + 0.02 * Math.sin(t), 0.15 * Math.sin(t * 0.4), 0],
    rSh: [-0.7, 0, -0.15], rEl: [-1.2, 0.3, 0], lSh: [-0.7, 0, 0.15], lEl: [-1.2, -0.3, 0], skirtX: -0.5, skirtLen: 0.6, flare: 1.0, wingSpread: 0.35 }),
  holdPhone: (t) => ({ ...P.stand(t), spine: [0.06, 0, 0], neck: [0.1, 0, 0], head: [0.35, 0, 0], rSh: [-0.55, 0.3, -0.05], rEl: [-1.55, 0.2, 0], rWr: [0.2, 0, 0], lSh: [-0.3, 0, 0.15], lEl: [-1.3, -0.2, 0], wingSpread: 0.3 }),
  shocked: (t) => ({ ...P.holdPhone(t), spine: [-0.08, 0, 0], chest: [-0.05, 0, 0], head: [0.05, 0, 0.02 * Math.sin(t * 40)], lSh: [0.1, 0, 0.35], lEl: [-0.4, 0, 0], hipsY: -0.03, lKn: [0.1, 0, 0], rKn: [0.1, 0, 0] }),
  kneel: (t) => ({ hipsY: -0.5, lHip: [0.05, 0, 0.06], rHip: [0.05, 0, -0.06], lKn: [1.6, 0, 0], rKn: [1.6, 0, 0], lAn: [-0.6, 0, 0], rAn: [-0.6, 0, 0],
    spine: [0.35, 0, 0], chest: [0.2 + 0.03 * Math.sin(t * 3), 0, 0], neck: [0.2, 0, 0], head: [0.35, 0, 0],
    lSh: [-1.25, 0, 0.32], lEl: [-1.95, 0, 0], rSh: [-1.25, 0, -0.32], rEl: [-1.95, 0, 0], skirtX: 0.2, flare: 1.25, wingSpread: 0.15 }),
  shout: (t, A) => { const b = A ? A.beatPulse : 0; return { hipsY: -0.04 - 0.04 * b, lHip: [0, 0, 0.16], rHip: [0, 0, -0.16], lKn: [0.1 + 0.1 * b, 0, 0], rKn: [0.1 + 0.1 * b, 0, 0], lAn: [0, 0, -0.16], rAn: [0, 0, 0.16],
    spine: [0.12, 0, 0], chest: [-0.05, 0, 0], head: [-0.1 + 0.06 * b, 0, 0], lSh: [0.25, 0, 0.75], rSh: [0.25, 0, -0.75], lEl: [-0.5, 0, 0], rEl: [-0.5, 0, 0], wingSpread: 1, wingFlap: 0.2 * b }; },
  point: (t, A) => { const b = A ? A.beatPulse : 0; return { ...P.shout(t, A), spine: [0.08, -0.25, 0], chest: [0.05, -0.1, 0], head: [-0.05, 0.3, 0], rSh: [-1.45 + 0.1 * b, 0.25, -0.1], rEl: [-0.05, 0, 0], rWr: [0.1, 0, 0], lSh: [0.2, 0, 0.5], lEl: [-1.4, -0.6, 0] }; },
  pump: (t, A) => { const side = (A.beatIndex % 2) ? 1 : -1; const up = Math.exp(-A.beatPh * 3); const b = A.beatPulse;
    const base = P.shout(t, A);
    return { ...base, head: [0.15 * b - 0.05, 0.1 * side, 0], lSh: side > 0 ? [-0.2, 0, 2.2 + 0.4 * up] : [0.2, 0, 0.5], lEl: side > 0 ? [-0.3 * (1 - up), 0, 0] : [-1.2, 0, 0],
      rSh: side < 0 ? [-0.2, 0, -2.2 - 0.4 * up] : [0.2, 0, -0.5], rEl: side < 0 ? [-0.3 * (1 - up), 0, 0] : [-1.2, 0, 0], spine: [0.05, 0.12 * side, 0.06 * side] }; },
  step: (t, A) => { const s = Math.sin(A.beatPos * PI); const b = A.beatPulse;
    return { hipsX: 0.12 * s, hipsY: -0.05 - 0.04 * b, hips: [0, 0.15 * s, -0.08 * s], lHip: [-0.1, 0, 0.12 - 0.12 * s], rHip: [-0.1, 0, -0.12 - 0.12 * s], lKn: [0.2 + 0.1 * b, 0, 0], rKn: [0.2 + 0.1 * b, 0, 0],
      spine: [0.08, -0.1 * s, 0.05 * s], head: [0.12 * b, 0.1 * s, -0.08 * s], lSh: [0.5 * s, 0, 0.35], rSh: [-0.5 * s, 0, -0.35], lEl: [-1.3, 0, 0], rEl: [-1.3, 0, 0], skirtZ: -0.1 * s, wingSpread: 1, wingFlap: 0.25 * Math.sin(A.beatPos * PI * 2) }; },
  hero: (t, A) => ({ hipsY: -0.02, lHip: [0, 0, 0.12], rHip: [0, 0, -0.12], spine: [-0.08, 0, 0], chest: [-0.12, 0, 0], head: [-0.3, 0, 0], lSh: [-0.2, 0, 2.0], rSh: [-0.2, 0, -2.0], lEl: [-0.15, 0, 0], rEl: [-0.15, 0, 0], wingSpread: 1, wingGrow: 1, wingFlap: 0.3 * Math.sin(t * 4) }),
  fly: (t) => ({ hips: [0.25, 0, 0], lHip: [0.15, 0, 0.04], rHip: [0.35, 0, -0.04], lKn: [0.4 + 0.1 * Math.sin(t * 3), 0, 0], rKn: [0.7, 0, 0], lAn: [0.5, 0, 0], rAn: [0.5, 0, 0], spine: [-0.1, 0, 0], chest: [-0.1, 0, 0], head: [-0.35, 0, 0],
    lSh: [0.5, 0, 0.5], rSh: [0.5, 0, -0.5], lEl: [-0.2, 0, 0], rEl: [-0.2, 0, 0], flare: 1.2, skirtX: 0.35, wingSpread: 1, wingGrow: 1, wingFlap: 0.6 * Math.sin(t * 7) }),
  reach: (t, k) => mixPose(P.stand(t), { ...P.stand(t), chest: [-0.12, 0, 0], head: [-0.35, 0, 0], rSh: [-2.5, 0, -0.15], rEl: [-0.15, 0, 0], lSh: [0.1, 0, 0.25], wingSpread: 1, wingGrow: 0.5 }, k),
  punch: (t, k) => mixPose({ ...P.stand(t), lHip: [-0.35, 0, 0.12], rHip: [0.2, 0, -0.12], lKn: [0.3, 0, 0], rKn: [0.1, 0, 0], hipsY: -0.05, spine: [0, 0.4, 0], rSh: [-0.6, 0, -0.2], rEl: [-2.2, 0.3, 0], lSh: [-0.9, 0, 0.3], lEl: [-0.8, 0, 0], wingSpread: 1 },
    { ...P.stand(t), lHip: [-0.4, 0, 0.12], rHip: [0.25, 0, -0.12], lKn: [0.35, 0, 0], rKn: [0.05, 0, 0], hipsY: -0.06, spine: [0.05, -0.35, 0], chest: [0, -0.1, 0], rSh: [-1.55, 0.1, 0], rEl: [-0.02, 0, 0], lSh: [0.3, 0, 0.35], lEl: [-1.9, 0, 0], wingSpread: 1, wingGrow: 1 }, ease(k)),
  determined: (t) => ({ ...P.stand(t), head: [-0.05, 0, 0], chest: [-0.05, 0, 0], rSh: [-0.75, 0.1, -0.1], rEl: [-2.0, 0.6, 0], wingSpread: 0.9 }),
  walk: (t, spd = 5) => { const s = Math.sin(t * spd); return { ...P.stand(t), hipsY: -0.02 - 0.02 * Math.abs(Math.cos(t * spd)), lHip: [-0.45 * s, 0, 0.03], rHip: [0.45 * s, 0, -0.03], lKn: [Math.max(0, 0.6 * Math.sin(t * spd + 1.2)), 0, 0], rKn: [Math.max(0, -0.6 * Math.sin(t * spd + 1.2)), 0, 0], lSh: [0.4 * s, 0, 0.1], rSh: [-0.4 * s, 0, -0.1], lEl: [-0.4, 0, 0], rEl: [-0.4, 0, 0], skirtX: 0.05 * Math.abs(s) }; },
  crouch: (t) => ({ hipsY: -0.3, lHip: [-1.0, 0, 0.1], rHip: [-1.0, 0, -0.1], lKn: [1.6, 0, 0], rKn: [1.6, 0, 0], lAn: [-0.5, 0, 0], rAn: [-0.5, 0, 0], spine: [0.5, 0, 0], chest: [0.2, 0, 0], head: [-0.4, 0, 0], lSh: [0.8, 0, 0.3], rSh: [0.8, 0, -0.3], lEl: [-0.2, 0, 0], rEl: [-0.2, 0, 0], wingSpread: 1, wingGrow: 1, flare: 1.2 }),
  sitBed: (t) => ({ hipsY: -0.5, lHip: [-1.45, 0, 0.08], rHip: [-1.45, 0, -0.08], lKn: [1.4, 0, 0], rKn: [1.4, 0, 0], spine: [0.25, 0, 0], chest: [0.12, 0, 0], neck: [0.15, 0, 0], head: [0.35, 0, 0.04 * Math.sin(t * 0.6)],
    rSh: [-0.55, 0.2, -0.05], rEl: [-1.35, 0.2, 0], lSh: [-0.55, -0.2, 0.05], lEl: [-1.35, -0.2, 0], skirtX: -0.5, skirtLen: 0.6, flare: 1.0, wingSpread: 0.2 }),
  sitDesk: (t, press) => ({ ...P.sitUp(t), spine: [0.15, 0, 0], head: [0.05, 0, 0], rSh: [-0.9, 0, -0.18], rEl: [-0.8, 0.2, 0], rWr: [0.3 + 0.35 * press, 0, 0], lSh: [-0.6, 0, 0.2], lEl: [-1.4, -0.3, 0] }),
};

// ---------------- looks ----------------
const LK = {
  void: (o = {}) => ({ sky: [0x0b1550, 0x18237a, 0x050820, 0], fog: [0x0e1748, 10, 45], hemi: [0xb8c8ff, 0x20244a, 1.3], key: [0xdde6ff, 1.9, [2, 4, 5]], rim: [0x7f9fff, 1.5, [-3, 3, -4]], bloom: 1.0, ...o }),
  hall: (o = {}) => ({ sky: [0xdfe8f0, 0xdfe8f0, 0xdfe8f0, 0], fog: [0xe8eef4, 8, 30], hemi: [0xffffff, 0x9a8a70, 1.6], key: [0xfff2dd, 1.8, [6, 5, 1]], bloom: 0.5, bloomT: 0.95, vig: 0.3, ...o }),
  reveal: (o = {}) => ({ sky: [0x050612, 0x0a0c22, 0x020208, 0], fog: [0x05060f, 6, 22], hemi: [0x8090c0, 0x101020, 0.6], key: [0xff8a9a, 1.4, [0, 2.5, -3]], rim: [0xffffff, 1.3, [0, 3, 4]], bloom: 1.1, bloomT: 0.7, vig: 0.55, ...o }),
  stage: (o = {}) => ({ sky: [0x02030e, 0x070a2a, 0x010108, 0], fog: [0x050720, 12, 40], hemi: [0x99aaff, 0x1a1a40, 1.0], key: [0xffffff, 2.0, [1, 4, 5]], rim: [0x7f9fff, 2.4, [-2, 3, -4]], bloom: 0.85, bloomT: 0.8, abBeat: 0.004, vig: 0.45, ...o }),
  stageRed: (o = {}) => LK.stage({ rim: [0xff4d6d, 2.6, [-2, 3, -4]], hemi: [0xffb0b8, 0x301020, 0.9], ...o }),
  bed: (o = {}) => ({ sky: [0x0a0f30, 0x0a0f30, 0x0a0f30, 0], fog: null, hemi: [0x6f7fd0, 0x302040, 0.9], key: [0x9fb4ff, 1.2, [-1, 3, -3]], rim: [0xffc27a, 1.2, [3, 2, -1]], bloom: 0.8, bloomT: 0.92, vig: 0.5, tint: [0.92, 0.95, 1.08], ...o }),
  dawn: (o = {}) => ({ sky: [0x3b62c8, 0xffb27a, 0xffd9b8, 0xff9a50], fog: [0xffcfae, 25, 140], hemi: [0xfff0e0, 0x7a6a9a, 1.3], key: [0xffd2a0, 1.9, [0, 3, -6]], rim: [0xffe0b0, 1.2, [0, 2, -8]], bloom: 0.55, bloomT: 0.93, vig: 0.3, ...o }),
};

// ---------------- shot list ----------------
// cam returns {p, l, fov, shake}; char returns {pos, rotY, phone, pencil, visible}
const seat = { pos: [0, 0, 0], rotY: 0 };
export const SHOTS = [
  // INTRO — flight through formula space into the giant "360"
  { t0: 0, env: 'void', look: () => LK.void({ bloom: 1.2 }), envOpt: () => ({}), char: () => ({ visible: false }), pose: X => P.stand(X.t),
    cam: X => ({ p: L3([0.4, 3.2, 16], [2.15, 2.3, -11.5], ease(X.k) * 0.85 + X.k * 0.15), l: [2.2, 2.2, -14], fov: 50 }) },
  { t0: 3.2, env: 'void', look: () => LK.void(), envOpt: () => ({ big: true }), char: () => ({ pos: [0, 0, 0], rotY: PI }),
    pose: X => { const p = P.stand(X.t); p.wingSpread = 0.2 + 0.8 * ease((X.lt - 0.6) / 1.6); p.wingGrow = 0.4 * ease((X.lt - 1) / 1.5); p.head = [0, 0.55 * ease((X.lt - 1.8) / 0.7), 0]; return p; },
    cam: X => ({ p: L3([0.8, 0.8, 5.2], [0.35, 1.5, 2.3], ease(X.k)), l: L3([0, 1.3, 0], [0, 1.55, 0], X.k), fov: 42 }) },

  // VERSE 1 — exam hall
  { t0: 6.0, env: 'hall', look: () => LK.hall(), char: () => ({ ...seat, pencil: true }), pose: X => P.sitWrite(X.t), face: () => 'neutral',
    cam: X => ({ p: L3([-3.6, 3.3, 5.0], [-1.2, 2.1, 2.8], ease(X.k)), l: L3([0, 0.9, -1.5], [0, 1.0, 0], ease(X.k)), fov: 45 }) },
  { t0: 9.2, env: 'hall', look: () => LK.hall(), char: () => ({ ...seat, pencil: true }), pose: X => P.sitWrite(X.t), face: X => (X.lt > 1.6 ? 'sad' : 'neutral'), sing: 'sing',
    cam: X => ({ p: L3([0.7, 1.18, 1.3], [0.5, 1.16, 1.05], X.k), l: [0, 1.22, 0.12], fov: 38 }) },
  { t0: 12.4, env: 'hall', look: () => LK.hall(), char: () => ({ ...seat, pencil: true }), pose: X => mixPose(P.sitWrite(X.t), P.sitUp(X.t), ease((X.lt - 0.4) / 0.9)), face: X => (X.lt > 1.2 ? 'determined' : 'neutral'), sing: 'sing',
    cam: X => ({ p: L3([1.05, 1.42, 1.15], [0.85, 1.36, 0.95], ease(X.k)), l: [0, 1.15, 0.1], fov: 40 }) },
  { t0: 15.6, env: 'reveal', look: X => LK.reveal({ ab: X.lt > 2.0 ? 0.008 : 0.002 }), char: () => ({ pos: [0, 0, 0], rotY: 0, phone: true }),
    pose: X => mixPose(P.holdPhone(X.t), P.shocked(X.t), ease((X.lt - 1.9) / 0.25)), face: X => (X.lt > 1.9 ? 'shock' : 'neutral'), sing: X => (X.lt > 1.9 ? 'shock' : 'sing'),
    cam: X => { const z = ease((X.lt - 1.9) / 1.3); return { p: [0.25, lerp(1.4, 1.55, z), lerp(3.4, 1.15, z) - X.lt * 0.05], l: [0, lerp(1.35, 1.55, z), 0], fov: lerp(36, 62, z) }; } },

  // CHORUS 1 — neon stage
  { t0: 19.2, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue' }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.shout(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: orbit([0, 0, 0], 6.2, lerp(-0.45, 0.25, X.k), 2.0), l: [0, 1.4, 0], fov: 42, shake: 1 }) },
  { t0: 22.4, env: 'stage', look: () => LK.stageRed({ abBeat: 0.01 }), envOpt: () => ({ palette: 'red' }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.point(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: L3([0.45, 0.65, 2.6], [0.3, 0.75, 2.1], X.k), l: [0, 1.45, 0], fov: 48, shake: 2 }) },
  { t0: 25.5, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue' }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.pump(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: orbit([0, 0, 0], 3.4, lerp(0.9, -0.5, X.k), 1.5), l: [0, 1.3, 0], fov: 42, shake: 1 }) },
  { t0: 28.7, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue' }), char: () => ({ pos: [0, 0, 0] }), pose: X => mixPose(P.shout(X.t, X.A), P.hero(X.t, X.A), ease((X.lt - 1.6) / 0.6)), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: L3([0, 4.6, 4.6], [0, 1.6, 3.4], ease(X.k)), l: [0, 1.4, 0], fov: 44, shake: 1 }) },

  // INTERLUDE — wing dance break
  { t0: 32.0, env: 'stage', look: () => LK.stage({ bloom: 1.0 }), envOpt: () => ({ palette: 'blue', bars: 1.3 }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const p = P.hero(X.t, X.A); p.wingGrow = 0.5 + 0.5 * ease(X.k * 2); return p; }, face: () => 'determined',
    cam: X => ({ p: orbit([0, 0, 0], 4.2, lerp(PI, PI * 2, ease(X.k)), lerp(1.2, 2.2, X.k)), l: [0, 1.6, 0], fov: 42 }) },
  { t0: 35.2, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', bars: 1.3 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.step(X.t, X.A), face: () => 'determined',
    cam: X => ({ p: L3([-1.2, 1.3, 3.6], [1.2, 1.3, 3.4], X.k), l: [0, 1.2, 0], fov: 40, shake: 0.6 }) },
  { t0: 38.3, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', bars: 1.4 }), char: X => ({ pos: [0, 0, 0], rotY: spinAt(X.t, 39.9, 0.8) + spinAt(X.t, 41.0, 0.5) }), pose: X => { const p = P.pump(X.t, X.A); const s = spinAmt(X.t, 39.9, 0.8) + spinAmt(X.t, 41.0, 0.5); p.flare = 1 + 0.35 * s; return p; }, face: () => 'smile',
    cam: X => ({ p: orbit([0, 0, 0], 5, lerp(-0.6, 0.6, X.k), 0.5), l: [0, 1.5, 0], fov: 46, shake: 0.8 }) },
  { t0: 41.5, env: 'stage', look: X => LK.stage({ bloom: lerp(0.85, 0.5, X.k) }), envOpt: X => ({ palette: 'blue', beams: 1 - X.k, bars: 1 - X.k }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => mixPose(P.step(X.t, X.A), P.sad(X.t), ease((X.lt - 1.2) / 1.4)), face: X => (X.lt > 1.8 ? 'sad' : 'determined'),
    cam: X => ({ p: L3([0, 1.5, 3.0], [0, 3.5, 6.5], ease(X.k)), l: [0, 1.2, 0], fov: 40 }) },

  // VERSE 2 — bedroom at night
  { t0: 44.6, env: 'bedroom', look: () => LK.bed(), envOpt: () => ({ day: 1, tries: 12 }), char: () => ({ pos: [0, 0, 0.05], phone: true }), pose: X => P.sitBed(X.t), face: () => 'sad', sing: 'sing',
    cam: X => ({ p: L3([-1.3, 1.25, 2.4], [-0.75, 1.15, 1.7], X.k), l: [0, 0.85, 0], fov: 40 }) },
  { t0: 47.8, env: 'bedroom', look: () => LK.bed(), envOpt: X => { const n = Math.floor(X.A.beatPos / 2); return { day: 3, tries: 120 + n * 7, press: (X.A.beatIndex % 2 === 0) && X.A.beatPh < 0.3 }; },
    char: () => ({ pos: [2.2, 0, -0.68], rotY: PI }), pose: X => P.sitDesk(X.t, (X.A.beatIndex % 2 === 0) ? Math.exp(-X.A.beatPh * 6) : 0), face: () => 'sad',
    cam: X => ({ p: L3([2.75, 1.42, 0.15], [2.6, 1.36, -0.12], X.k), l: [2.15, 1.1, -1.6], fov: 40 }) },
  { t0: 51.0, env: 'bedroom', look: () => LK.bed(), envOpt: X => ({ day: 4 + Math.floor(X.lt * 7), tries: 700 + Math.floor(X.lt * 40) }),
    char: () => ({ pos: [2.2, 0, -0.68], rotY: PI }), pose: X => mixPose(P.sitDesk(X.t, 0), { ...P.sitUp(X.t), spine: [0.4, 0, 0], head: [0.5, 0, 0], rSh: [-0.9, 0, -0.2], rEl: [-1.6, 0.2, 0], lSh: [-0.9, 0, 0.2], lEl: [-1.6, -0.2, 0] }, ease((X.lt - 1) / 1.2)), face: () => 'sad',
    cam: X => ({ p: L3([-1.9, 2.3, 2.4], [-1.5, 2.1, 2.0], X.k), l: [1.1, 1.2, -1.3], fov: 44 }) },
  { t0: 54.2, env: 'bedroom', look: () => LK.bed({ bloom: 1.0 }), envOpt: () => ({ day: 28, tries: 999 }), char: () => ({ pos: [0, 0, 0.05], phone: true }), pose: X => ({ ...P.sitBed(X.t), spine: [0.1, 0, 0], chest: [0.05 + 0.03 * Math.sin(X.t * 5), 0, 0], neck: [0, 0, 0], head: [0.08, 0, 0.06] }), face: () => 'cry',
    cam: X => ({ p: L3([0.12, 1.12, 0.95], [0.05, 1.12, 0.72], X.k), l: [0, 1.12, 0.05], fov: 40 }) },

  // CHORUS 2 — red stage, falling numbers
  { t0: 58.0, env: 'stage', look: () => LK.stageRed(), envOpt: () => ({ palette: 'red', fall: true }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.shout(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: orbit([0, 0, 0], 6, lerp(0.5, -0.2, X.k), 1.8), l: [0, 1.4, 0], fov: 42, shake: 1.2 }) },
  { t0: 61.2, env: 'stage', look: () => LK.stageRed({ abBeat: 0.012 }), envOpt: () => ({ palette: 'red', fall: true }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.point(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: L3([-0.5, 0.7, 2.4], [-0.3, 0.8, 2.0], X.k), l: [0, 1.45, 0], fov: 48, shake: 2, roll: -0.08 }) },
  { t0: 64.3, env: 'stage', look: () => LK.stageRed(), envOpt: () => ({ palette: 'red', fall: true }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.pump(X.t, X.A), face: () => 'angry', sing: 'shout',
    cam: X => ({ p: orbit([0, 0, 0], 3.3, lerp(-0.9, 0.6, X.k), 1.4), l: [0, 1.3, 0], fov: 42, shake: 1 }) },
  { t0: 67.5, env: 'stage', look: X => LK.stageRed({ bloom: lerp(0.85, 0.5, ease((X.lt - 1.5) / 1)) }), envOpt: X => ({ palette: 'red', fall: true, beams: 1 - ease((X.lt - 1.6) / 0.8) }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => mixPose(P.shout(X.t, X.A), P.hero(X.t, X.A), ease((X.lt - 0.6) / 0.5)), face: () => 'shout',
    cam: X => ({ p: L3([0, 1.2, 3.2], [0, 6.5, 5.5], ease(X.k)), l: [0, 1.5, 0], fov: 42 }) },

  // BREAKDOWN — kneeling in the rain
  { t0: 70.0, env: 'void', look: () => LK.void({ sky: [0x02030a, 0x05081a, 0x010105, 0], fog: [0x03040c, 4, 20], hemi: [0x5a6a9a, 0x101018, 0.55], key: [0xcfe0ff, 1.6, [0, 6, 0.5]], rim: [0x6f8fff, 0.8, [0, 2, -4]], bloom: 0.6, vig: 0.65, tint: [0.85, 0.9, 1.1] }),
    envOpt: () => ({ rain: 1, spot: 1, field: true, big: false, ring: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.kneel(X.t), face: () => 'cry',
    cam: X => ({ p: orbit([0, 0, 0], lerp(4.2, 2.6, X.k), lerp(0.7, -0.4, X.k), lerp(1.8, 1.0, X.k)), l: [0, 0.75, 0], fov: 40 }) },

  // BRIDGE — rising
  { t0: 76.4, env: 'void', look: X => LK.void({ sky: [0x02030a, 0x0a1240, 0x010105, 0], fog: [0x03040c, 4, 20], hemi: [0x7a8aba, 0x101018, lerp(0.55, 1.1, X.k)], key: [0xfff0d0, lerp(1.6, 2.4, X.k), [0, 6, 2]], bloom: lerp(0.9, 1.4, X.k), vig: 0.55 }),
    envOpt: X => ({ rain: 1 - ease(X.k * 1.3), spot: 1 + X.k, field: true, big: false, ring: true }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const k1 = ease((X.lt - 0.3) / 1.2), k2 = ease((X.lt - 1.6) / 0.9); return mixPose(mixPose(P.kneel(X.t), P.stand(X.t), k1), P.determined(X.t), k2); }, face: X => (X.lt > 1.2 ? 'determined' : 'cry'), sing: 'sing',
    cam: X => ({ p: L3([0.3, 0.6, 2.6], [0.2, 1.2, 2.9], ease(X.k)), l: L3([0, 0.8, 0], [0, 1.45, 0], ease(X.k * 1.2)), fov: 42 }) },
  { t0: 79.6, env: 'sky', look: () => LK.dawn(), envOpt: () => ({ rock: true, sunY: 2.5 }), char: () => ({ pos: [0, 0, 0], rotY: PI }), pose: X => { const p = P.stand(X.t); p.skirtX = -0.08 - 0.05 * Math.sin(X.t * 2.3); p.head = [-0.12, 0, 0]; return p; }, face: () => 'smileTear', sing: 'sing',
    cam: X => ({ p: orbit([0, 0, 0], 4.2, lerp(0.75, -0.55, X.k), 1.5), l: [0, 1.2, -1], fov: 44 }) },
  { t0: 82.8, env: 'sky', look: () => LK.dawn(), envOpt: X => ({ rock: true, sunY: 3, cert: ease(X.lt / 0.8), certPos: [0, lerp(1.4, 2.05, ease(X.k)), -0.75], certSpin: PI + Math.sin(X.t * 1.5) * 0.15 }),
    char: () => ({ pos: [0, 0, 0], rotY: PI }), pose: X => P.reach(X.t, ease((X.lt - 0.8) / 1.2)), face: () => 'determined', sing: 'sing',
    cam: X => ({ p: L3([0.75, 1.65, 1.3], [0.55, 1.75, 0.9], X.k), l: [0, 1.85, -0.7], fov: 42 }) },
  { t0: 86.0, env: 'sky', look: X => LK.dawn({ flash: 0 }), envOpt: X => ({ rock: true, sunY: 3.4, shatter: Math.max(0, (X.t - 87.0) * 0.9) }),
    char: () => ({ pos: [0, 0, 0], rotY: PI }), pose: X => P.punch(X.t, (X.t - 86.6) / 0.4), face: X => (X.t > 86.8 ? 'shout' : 'angry'),
    cam: X => ({ p: L3([2.6, 1.3, -0.4], [2.9, 1.4, -0.8], X.k), l: [0, 1.4, -1.2], fov: 44, shake: X.t > 87 && X.t < 87.6 ? 3 : 0 }) },

  // QUIET — wings open at sunrise
  { t0: 88.5, env: 'sky', look: X => LK.dawn({ bloom: lerp(0.55, 0.8, X.k) }), envOpt: X => ({ rock: true, sunY: lerp(3.4, 7, X.k) }), char: () => ({ pos: [0, 0, 0], rotY: PI }),
    pose: X => { const k = ease((X.lt - 0.5) / 4.5); let p = P.stand(X.t); p.wingSpread = 0.3 + 0.7 * k; p.wingGrow = k; p.head = [-0.15, 0, 0]; p.lSh = [0, 0, 0.12 + 0.5 * k]; p.rSh = [0, 0, -0.12 - 0.5 * k];
      if (X.t > 94.4) p = mixPose(p, P.crouch(X.t), ease((X.t - 94.4) / 0.7)); return p; }, face: () => 'determined',
    cam: X => ({ p: L3([0.6, 0.5, 3.0], [1.2, 3.8, 6.5], ease(X.k)), l: L3([0, 1.5, 0], [0, 1.0, -3], ease(X.k)), fov: 46 }) },

  // FINAL CHORUS — flight, platform, fireworks
  { t0: 95.5, env: 'sky', look: () => LK.dawn({ bloom: 0.7, sky: [0x2f5ad8, 0xffb27a, 0xffd9b8, 0xffb070] }), envOpt: X => ({ streaks: true, cloudY: -X.lt * 5, sunY: 7, streakDir: { x: 0, y: -1, z: 0 } }),
    char: X => ({ pos: [0, X.lt * 1.2, 0], rotY: PI * 0.9, shadow: false }), pose: X => P.fly(X.t), face: () => 'determined', sing: 'sing',
    cam: X => ({ p: [2.2, X.lt * 1.2 - 0.6, 2.6], l: [0, X.lt * 1.2 + 1.3, 0], fov: 50 }) },
  { t0: 98.7, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, sunY: 7, cloudY: -2 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.pump(X.t, X.A), face: () => 'determined', sing: 'shout',
    cam: X => ({ p: orbit([0, 0, 0], 4.6, lerp(-0.5, 0.3, X.k), 1.9), l: [0, 1.4, 0], fov: 42, shake: 0.6 }) },
  { t0: 101.8, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, sunY: 7, cloudY: -2 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.point(X.t, X.A), face: () => 'determined', sing: 'shout',
    cam: X => ({ p: L3([0.5, 0.7, 2.5], [0.3, 0.8, 2.1], X.k), l: [0, 1.5, 0], fov: 50, shake: 1 }) },
  { t0: 105.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, confetti: true, sunY: 7, cloudY: -2 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.step(X.t, X.A), face: () => 'smile', sing: 'sing',
    cam: X => ({ p: orbit([0, 0, 0], 3.6, lerp(1.1, -1.0, X.k), 1.4), l: [0, 1.25, 0], fov: 42, shake: 0.6 }) },

  // OUTRO — celebration
  { t0: 110.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, confetti: true, sunY: 7, cloudY: -2 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.hero(X.t, X.A), face: () => 'smile',
    cam: X => ({ p: orbit([0, 0, 0], 4.6, lerp(-1.4, 1.2, X.k), lerp(0.6, 2.6, X.k)), l: [0, 1.6, 0], fov: 44 }) },
  { t0: 113.2, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, confetti: true, sunY: 7, cloudY: -2 }),
    char: X => ({ pos: [0, 0, 0], rotY: spinAt(X.t, 113.6, 0.8) + spinAt(X.t, 115.2, 0.8) }), pose: X => { const p = P.pump(X.t, X.A); p.flare = 1 + 0.35 * (spinAmt(X.t, 113.6, 0.8) + spinAmt(X.t, 115.2, 0.8)); return p; }, face: () => 'smile',
    cam: X => ({ p: L3([-2.2, 0.45, 3.4], [2.2, 0.45, 3.4], X.k), l: [0, 1.4, 0], fov: 46, shake: 0.6 }) },
  { t0: 116.4, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, sunY: 7, cloudY: -2 }),
    char: X => { const a = X.lt * 1.25; return { pos: [Math.sin(a) * 3.2, 1.6 + Math.sin(X.lt * 2) * 0.3, Math.cos(a) * 3.2], rotY: a + PI / 2, rotZ: -0.35, shadow: false }; }, pose: X => P.fly(X.t), face: () => 'smile',
    cam: X => { const a = X.lt * 1.25 - 0.55; return { p: [Math.sin(a) * 6.2, 2.6, Math.cos(a) * 6.2], l: [Math.sin(a + 0.55) * 3.2, 1.8, Math.cos(a + 0.55) * 3.2], fov: 46 }; } },

  // ENDING
  { t0: 122.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffd8a8, 2.0, [1, 3, 5]] }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const p = P.stand(X.t); p.head = [-0.08, 0, 0.05]; p.wingSpread = 1; p.wingGrow = 0.6; return p; }, face: X => (X.lt > 1.5 ? 'smileTear' : 'determined'),
    cam: X => ({ p: L3([0.1, 1.6, 0.75], [0.25, 1.55, 1.5], ease(X.k)), l: [0, 1.58, 0], fov: 38 }) },
  { t0: 126.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7 }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const p = P.hero(X.t); p.lSh = [-0.2, 0, lerp(0.3, 2.0, ease(X.lt / 1.2))]; p.rSh = [-0.2, 0, -lerp(0.3, 2.0, ease(X.lt / 1.2))]; return p; }, face: () => 'smile',
    cam: X => ({ p: L3([0, 1.4, 3.2], [0, 6.5, 13], ease(X.k)), l: L3([0, 1.4, 0], [0, 2.5, -6], ease(X.k)), fov: 46 }) },
];

function spinAmt(t, start, dur) { const k = (t - start) / dur; return k > 0 && k < 1 ? Math.sin(k * PI) : 0; }
function spinAt(t, start, dur) { return ease((t - start) / dur) * PI * 2; }

// [time, strength, decay]
export const FLASHES = [[3.2, 0.9, 5], [6.0, 0.6, 5], [15.6, 0.4, 6], [19.2, 0.9, 4], [32.0, 0.7, 4], [58.0, 0.9, 4], [76.4, 0.3, 3], [79.6, 0.8, 3], [87.0, 0.9, 4], [95.5, 1.0, 3], [110.0, 0.7, 4]];
// [start, end, dir(+1 = to black, -1 = from black)]
export const FADES = [[0, 0.8, -1], [44.2, 44.6, 1], [44.6, 45.1, -1], [69.6, 70.0, 1], [70.0, 70.8, -1], [128.4, 130.2, 1]];
