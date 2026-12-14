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


// ---------------- choreography ----------------
const BASE = { lSh: [0.05, 0, 0.12], rSh: [0.05, 0, -0.12], lEl: [-0.2, 0, 0], rEl: [-0.2, 0, 0], lHip: [0, 0, 0.06], rHip: [0, 0, -0.06], lKn: [0.12, 0, 0], rKn: [0.12, 0, 0], hipsY: -0.02, wingSpread: 1 };
const K = (o) => ({ ...BASE, ...o });
const SWAP = { lSh: 'rSh', rSh: 'lSh', lEl: 'rEl', rEl: 'lEl', lWr: 'rWr', rWr: 'lWr', lHip: 'rHip', rHip: 'lHip', lKn: 'rKn', rKn: 'lKn', lAn: 'rAn', rAn: 'lAn' };
function mirror(p) {
  const o = {};
  for (const [k, v] of Object.entries(p)) {
    const key = SWAP[k] || k;
    if (Array.isArray(v)) o[key] = [v[0] || 0, -(v[1] || 0), -(v[2] || 0)];
    else o[key] = (k === 'hipsX' || k === 'skirtZ') ? -v : v;
  }
  return o;
}
const A1 = K({ lHip: [0, 0, 0.28], rHip: [0, 0, -0.28], hipsY: -0.07, lKn: [0.2], rKn: [0.2], hips: [0, 0, -0.08], rSh: [-0.3, 0, -2.4], rEl: [-0.05], lSh: [-2.0, 0, -0.45], lEl: [-0.2], head: [-0.25, -0.3, 0] });
const A3 = K({ hipsX: 0.1, hips: [0, 0, 0.12], lKn: [0.05], rKn: [0.35], rSh: [-1.65, 0.1, -0.1], rEl: [-0.02], lSh: [0.25, 0, 0.5], lEl: [-1.4], head: [0, -0.15, 0] });
const B1 = K({ hipsX: -0.06, rSh: [0, 0, -1.6], rEl: [-0.6], rWr: [0, 0, 0.5], lSh: [-1.0, 0, -0.3], lEl: [-1.7], head: [0, -0.3, 0] });
const B5 = K({ rHip: [-1.15, 0, -0.05], rKn: [0.15], lKn: [0.15], hipsY: -0.04, lSh: [0.4, 0, 0.7], rSh: [0.4, 0, -0.7], lEl: [-0.2], rEl: [-0.2], spine: [-0.12, 0, 0] });
const C3 = K({ lHip: [-0.9, 0, 0.05], lKn: [1.2], rKn: [0.1], lSh: [0.5, 0, 0.15], rSh: [-1.2, 0, -0.15], lEl: [-1.4], rEl: [-1.4], hipsY: 0.02 });
export const ROUTINE = {
  // "360": diagonal punch, cross, point-point, full arm circle, body roll, step-clap, freeze
  A: [A1,
    K({ hipsY: -0.16, lHip: [-0.4, 0, 0.22], rHip: [-0.4, 0, -0.22], lKn: [0.6], rKn: [0.6], spine: [0.3, 0, 0], head: [0.25, 0, 0], lSh: [-1.3, 0, -0.55], lEl: [-1.9], rSh: [-1.3, 0, 0.55], rEl: [-1.9] }),
    A3, mirror(A3),
    K({ lAn: [0.35], rAn: [0.35], lKn: [0], rKn: [0], hipsY: 0.0, chest: [-0.2, 0, 0], head: [-0.35, 0, 0], lSh: [-0.2, 0, 2.7], rSh: [-0.2, 0, -2.7], lEl: [-0.35], rEl: [-0.35] }),
    K({ hipsY: -0.13, lHip: [-0.45, 0, 0.1], rHip: [-0.45, 0, -0.1], lKn: [0.55], rKn: [0.55], spine: [0.5, 0, 0], chest: [0.3, 0, 0], head: [0.3, 0, 0], lSh: [0.7, 0, 0.25], rSh: [0.7, 0, -0.25], lEl: [-0.2], rEl: [-0.2] }),
    K({ hipsX: -0.16, lHip: [0, 0, 0.02], rHip: [0, 0, -0.32], rKn: [0.25], lSh: [-1.35, 0, -0.28], rSh: [-1.35, 0, 0.28], lEl: [-0.45], rEl: [-0.45], head: [0.1, 0.3, 0] }),
    K({ hips: [0, 0.35, 0], lHip: [-0.35, 0, 0.15], rHip: [0.1, 0, -0.12], lKn: [0.25], rSh: [0, 0, -2.95], rEl: [-0.25], lSh: [0.3, 0, 0.55], lEl: [-1.5], head: [-0.1, -0.35, 0] })],
  // "wave": arm waves, robot box, torso pop, front kicks, drop, spin up
  B: [B1, mirror(B1),
    K({ hipsY: -0.06, lSh: [0, 0, 1.5], lEl: [-1.57], rSh: [0, 0, -1.5], rEl: [-1.57], head: [0, 0.4, 0], lKn: [0.25], rKn: [0.25] }),
    K({ hipsY: -0.06, spine: [0, 0.6, 0], lSh: [0, 0, 1.5], lEl: [-1.57], rSh: [0, 0, -1.5], rEl: [-1.57], head: [0, -0.5, 0], lKn: [0.25], rKn: [0.25] }),
    B5, mirror(B5),
    K({ hipsY: -0.34, lHip: [-1.0, 0, 0.3], rHip: [-1.0, 0, -0.3], lKn: [1.55], rKn: [1.55], lAn: [-0.4], rAn: [-0.4], spine: [0.45, 0, 0], head: [0.3, 0, 0], lSh: [-0.7, 0, -0.35], rSh: [-0.7, 0, 0.35], lEl: [-0.3], rEl: [-0.3], flare: 1.2 }),
    K({ spinIn: 1, lSh: [-0.2, 0, 2.3], rSh: [-0.2, 0, -2.3], lEl: [-0.1], rEl: [-0.1], chest: [-0.15, 0, 0], head: [-0.3, 0, 0], flare: 1.35, lAn: [0.3], rAn: [0.3] })],
  // "rise": jump, land, run in place, crossed wrists up, wide sweep, sky point, fighting fists
  C: [K({ hipsY: 0.12, lKn: [0.7], rKn: [0.7], lHip: [-0.4, 0, 0.1], rHip: [-0.4, 0, -0.1], lSh: [-0.3, 0, 2.4], rSh: [-0.3, 0, -2.4], head: [-0.3, 0, 0] }),
    K({ hipsY: -0.2, lHip: [-0.6, 0, 0.25], rHip: [-0.6, 0, -0.25], lKn: [0.9], rKn: [0.9], spine: [0.3, 0, 0], lSh: [-1.2, 0, -0.5], rSh: [-1.2, 0, 0.5], lEl: [-1.6], rEl: [-1.6] }),
    C3, mirror(C3),
    K({ lSh: [-0.1, 0, 2.75], rSh: [-0.1, 0, -2.75], lEl: [-0.9], rEl: [-0.9], head: [-0.2, 0, 0], lAn: [0.3], rAn: [0.3] }),
    K({ hipsY: -0.1, lKn: [0.4], rKn: [0.4], lSh: [0.2, 0, 1.3], rSh: [0.2, 0, -1.3], lEl: [-0.1], rEl: [-0.1], spine: [0.15, 0, 0] }),
    K({ rSh: [-0.6, 0, -2.6], rEl: [0], lSh: [0.1, 0, 0.25], head: [-0.4, -0.2, 0], lHip: [0, 0, 0.2], hips: [0, -0.25, 0] }),
    K({ hipsY: -0.08, lKn: [0.3], rKn: [0.3], rSh: [-0.95, 0, -0.25], rEl: [-2.1], lSh: [-0.95, 0, 0.25], lEl: [-2.1], head: [0.12, 0, 0] })],
};
const strip = (k) => { const { spinIn, ...r } = k; return r; };
const backOut = (u) => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); };
// Moves land on the beat: each key is reached exactly on its beat after a short snap from the previous one.
export function dance(A, seq = 'AB', o = {}) {
  const lead = 0.32, bp = A.beatPos + (o.offset || 0);
  const key = (m) => ROUTINE[seq[Math.floor(m / 8) % seq.length]][((m % 8) + 8) % 8];
  const n = Math.floor(bp + lead), u = clamp((bp + lead - n) / lead);
  const p = mixPose(strip(key(n - 1)), strip(key(n)), backOut(u));
  const m = Math.ceil(bp);
  if (key(m).spinIn) p.spin = (p.spin || 0) + ease(bp - (m - 1)) * PI * 2;
  const f = bp % 1; const g = Math.sin(PI * f) ** 2;
  p.hipsY = (p.hipsY || 0) - 0.03 * g;
  p.head = [(p.head?.[0] || 0) + 0.06 * g, p.head?.[1] || 0, p.head?.[2] || 0];
  p.wingFlap = 0.2 * Math.sin(bp * PI);
  return p;
}
const FORM1 = { blue: [-2.15, 0, -0.7], ball: [-1.1, 0, -0.15], gray: [1.35, 0, -0.5] };
const FORM2 = { gray: [-1.35, 0, -0.5], ball: [1.1, 0, -0.15], blue: [2.15, 0, -0.7] };
const DFACE = (A, id) => id === 'ball' ? (A.beatPulse > 0.7 ? 'laugh' : 'smug') : id === 'blue' ? (A.beatPulse > 0.6 ? 'laugh' : 'smile') : (A.beatPulse > 0.75 ? 'determined' : 'neutral');
export function crew(X, form = FORM1, seq = 'AB', mod) {
  return Object.entries(form).map(([id, pos]) => { let pose = dance(X.A, seq); if (mod) pose = mod(pose, id); return { id, pos, pose, face: DFACE(X.A, id) }; });
}

// ---------------- sword duel ----------------
const STANCE = { hipsY: -0.08, lHip: [0.25, 0, 0.12], rHip: [-0.45, 0, -0.1], lKn: [0.35, 0, 0], rKn: [0.3, 0, 0], spine: [0.1, 0.2, 0], head: [0, -0.15, 0], lSh: [0.3, 0, 0.4], lEl: [-0.8, 0, 0], wingSpread: 0.9 };
const LUNGE = { rHip: [-0.8, 0, -0.1], rKn: [0.65, 0, 0], lHip: [0.35, 0, 0.12], hipsY: -0.15 };
const S = (...o) => Object.assign({}, STANCE, ...o);
const SW = {
  guard: S({ rSh: [-0.5, 0, -0.15], rEl: [-1.0, 0, 0], rWr: [0.3, 0, 0] }),
  overWind: S({ rSh: [-2.8, 0, -0.1], rEl: [-0.6, 0, 0], rWr: [0.2, 0, 0], spine: [-0.15, 0.1, 0] }),
  overHit: S(LUNGE, { rSh: [-1.4, 0, -0.05], rEl: [-0.1, 0, 0], rWr: [1.1, 0, 0], spine: [0.25, -0.1, 0] }),
  highBlock: S({ rSh: [-2.3, 0, -0.3], rEl: [-0.8, 0, 0], rWr: [0, 1.57, 0], hipsY: -0.14, lKn: [0.5, 0, 0], rKn: [0.45, 0, 0] }),
  sideWind: S({ rSh: [-0.9, 0, -1.4], rEl: [-0.4, 0, 0], rWr: [1.0, 0, 0], spine: [0, 0.55, 0] }),
  sideHit: S(LUNGE, { rSh: [-1.4, 0, 0.6], rEl: [-0.1, 0, 0], rWr: [1.2, 0, 0], spine: [0.1, -0.5, 0] }),
  sideBlock: S({ rSh: [-0.7, 0, -0.6], rEl: [-1.1, 0, 0], rWr: [0.25, 0, 0] }),
  thrustWind: S({ rSh: [0.3, 0, -0.2], rEl: [-1.7, 0, 0], rWr: [1.4, 0, 0], spine: [0, 0.45, 0] }),
  thrustHit: S(LUNGE, { rSh: [-1.5, 0, 0], rEl: [0, 0, 0], rWr: [1.5, 0, 0], hipsY: -0.2, rHip: [-0.95, 0, -0.1], rKn: [0.85, 0, 0], spine: [0.2, -0.25, 0] }),
  parry: S({ rSh: [-0.9, 0, 0.35], rEl: [-0.9, 0, 0], rWr: [0.4, 0, 0], spine: [0.05, -0.2, 0] }),
};
const ATK = { over: ['overWind', 'overHit', 'highBlock', 1.85], side: ['sideWind', 'sideHit', 'sideBlock', 1.35], thrust: ['thrustWind', 'thrustHit', 'parry', 1.25] };
const SEQ = ['H_over', 'P_over', 'H_side', 'P_thrust', 'H_thrust', 'P_side', 'H_over', 'P_over', 'H_side', 'H_side', 'P_over', 'H_thrust', 'P_side', 'H_over'];
export const DUEL_START = 100.5, FINISH = 108.994;
function rolePose(e, who, phase) {
  if (!e) return SW.guard;
  const [w, h, block] = ATK[e.slice(2)];
  if (e[0] === who) return SW[phase === 'wind' ? w : h];
  return phase === 'wind' ? SW.guard : SW[block];
}
export function duel(X) {
  const { A, t } = X; const i = A.beatIndex, u = A.beatPh;
  const active = (j, tt) => tt >= DUEL_START && tt < FINISH - 0.5;
  const ev = (j, tt) => active(j, tt) ? SEQ[((j % SEQ.length) + SEQ.length) % SEQ.length] : null;
  const cur = ev(i, t), nxt = ev(i + 1, t + 0.4);
  const out = {};
  for (const who of ['H', 'P']) {
    const ch = rolePose(cur, who, 'hit'), wn = rolePose(nxt, who, 'wind'), hn = rolePose(nxt, who, 'hit');
    let p = u < 0.3 ? mixPose(ch, SW.guard, u * 0.4) : u < 0.8 ? mixPose(mixPose(ch, SW.guard, 0.12), wn, ease((u - 0.3) / 0.5)) : mixPose(wn, hn, ease((u - 0.8) / 0.2));
    if (!cur && !nxt) p = SW.guard;
    out[who] = p;
  }
  // footwork: attacker presses in on the hit, defender gives ground
  const push = cur ? (1 - ease(u / 0.6)) * 0.18 : 0;
  const hAdv = cur && cur[0] === 'H' ? push : cur ? -push * 0.6 : 0;
  const pAdv = cur && cur[0] === 'P' ? push : cur ? -push * 0.6 : 0;
  out.hx = -0.88 + hAdv; out.px = 0.88 - pAdv;
  out.spark = cur ? { p: [(out.hx + out.px) / 2, ATK[cur.slice(2)][3], cur.slice(2) === 'side' ? (cur[0] === 'H' ? 0.15 : -0.15) : 0], age: u * 0.4, seed: i } : null;
  out.cur = cur;
  return out;
}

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

  // CHORUS 1 — neon stage, hero + 3 backup dancers, routine A/B
  { t0: 19.2, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'AB'), face: () => 'determined', sing: 'shout', cast: X => crew(X, FORM1, 'AB'),
    cam: X => ({ p: orbit([-0.2, 0, -0.3], 6.6, lerp(-0.35, 0.2, X.k), 2.0), l: [-0.2, 1.05, -0.3], fov: 42, shake: 0.6 }) },
  { t0: 22.4, env: 'stage', look: () => LK.stageRed({ abBeat: 0.01 }), envOpt: () => ({ palette: 'red', zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'AB'), face: () => 'angry', sing: 'shout', cast: X => crew(X, FORM1, 'AB'),
    cam: X => ({ p: L3([0.5, 0.75, 3.2], [0.3, 0.85, 2.7], X.k), l: [0, 1.3, 0], fov: 50, shake: 1.5 }) },
  { t0: 25.5, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'AB'), face: () => 'determined', sing: 'shout', cast: X => crew(X, FORM1, 'AB'),
    cam: X => ({ p: orbit([-0.2, 0, -0.3], 4.6, lerp(1.0, -0.7, X.k), 1.4), l: [-0.2, 1.0, -0.3], fov: 44, shake: 0.6 }) },
  { t0: 28.7, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'AB'), face: () => 'angry', sing: 'shout', cast: X => crew(X, FORM1, 'AB'),
    cam: X => ({ p: L3([-0.2, 5.0, 5.0], [-0.2, 1.7, 4.2], ease(X.k)), l: [-0.2, 0.9, -0.3], fov: 46, shake: 0.6 }) },

  // INTERLUDE — wings open, then the crew's dance break (routine C/B)
  { t0: 32.0, env: 'stage', look: () => LK.stage({ bloom: 1.0 }), envOpt: () => ({ palette: 'blue', bars: 1.3 }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const p = P.hero(X.t, X.A); p.wingGrow = 0.5 + 0.5 * ease(X.k * 2); return p; }, face: () => 'determined', cast: X => crew(X, FORM1, 'C'),
    cam: X => ({ p: orbit([0, 0, 0], 4.6, lerp(PI, PI * 2, ease(X.k)), lerp(1.2, 2.2, X.k)), l: [0, 1.4, 0], fov: 44 }) },
  { t0: 35.2, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', bars: 1.3, zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'CB'), face: () => 'smile', cast: X => crew(X, FORM1, 'CB'),
    cam: X => ({ p: L3([-2.4, 1.2, 4.2], [1.6, 1.2, 4.0], X.k), l: [-0.2, 1.0, -0.3], fov: 44, shake: 0.5 }) },
  { t0: 38.3, env: 'stage', look: () => LK.stage(), envOpt: () => ({ palette: 'blue', bars: 0.45, zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'CB'), face: () => 'smile', cast: X => crew(X, FORM1, 'CB'),
    cam: X => ({ p: orbit([-0.2, 0, -0.3], 5.4, lerp(-0.7, 0.7, X.k), 0.45), l: [-0.2, 1.25, -0.3], fov: 48, shake: 0.6 }) },
  { t0: 41.5, env: 'stage', look: X => LK.stage({ bloom: lerp(0.85, 0.5, X.k) }), envOpt: X => ({ palette: 'blue', beams: 1 - X.k, bars: 1 - X.k, zero: false }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => mixPose(dance(X.A, 'CB'), P.sad(X.t), ease((X.lt - 1.2) / 1.4)), face: X => (X.lt > 1.8 ? 'sad' : 'determined'),
    cast: X => crew(X, FORM1, 'CB', (p) => mixPose(p, P.stand(X.t), ease((X.lt - 1.2) / 1.2))),
    cam: X => ({ p: L3([0, 1.5, 3.4], [0, 3.8, 7.0], ease(X.k)), l: [-0.2, 1.0, -0.3], fov: 42 }) },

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

  // CHORUS 2 — red stage, falling numbers, mirrored formation, routine B/A
  { t0: 58.0, env: 'stage', look: () => LK.stageRed(), envOpt: () => ({ palette: 'red', fall: true, zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'BA'), face: () => 'angry', sing: 'shout', cast: X => crew(X, FORM2, 'BA'),
    cam: X => ({ p: orbit([0.2, 0, -0.3], 6.4, lerp(0.45, -0.2, X.k), 1.9), l: [0.2, 1.05, -0.3], fov: 42, shake: 0.8 }) },
  { t0: 61.2, env: 'stage', look: () => LK.stageRed({ abBeat: 0.012 }), envOpt: () => ({ palette: 'red', fall: true, zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'BA'), face: () => 'angry', sing: 'shout', cast: X => crew(X, FORM2, 'BA'),
    cam: X => ({ p: L3([-0.6, 0.7, 3.0], [-0.4, 0.8, 2.6], X.k), l: [0.1, 1.3, 0], fov: 50, shake: 1.5, roll: -0.07 }) },
  { t0: 64.3, env: 'stage', look: () => LK.stageRed(), envOpt: () => ({ palette: 'red', fall: true, zero: false }), char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'BA'), face: () => 'angry', sing: 'shout', cast: X => crew(X, FORM2, 'BA'),
    cam: X => ({ p: orbit([0.2, 0, -0.3], 4.4, lerp(-1.0, 0.7, X.k), 1.3), l: [0.2, 1.0, -0.3], fov: 46, shake: 0.6 }) },
  { t0: 67.5, env: 'stage', look: X => LK.stageRed({ bloom: lerp(0.85, 0.5, ease((X.lt - 1.5) / 1)) }), envOpt: X => ({ palette: 'red', fall: true, zero: false, beams: 1 - ease((X.lt - 1.6) / 0.8) }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => mixPose(dance(X.A, 'BA'), P.hero(X.t, X.A), ease((X.lt - 0.6) / 0.5)), face: () => 'shout', cast: X => crew(X, FORM2, 'BA', (p) => mixPose(p, { ...P.stand(X.t), head: [0.4, 0, 0], spine: [0.2, 0, 0] }, ease((X.lt - 0.8) / 0.6))),
    cam: X => ({ p: L3([0, 1.3, 3.6], [0, 6.5, 6.0], ease(X.k)), l: [0, 1.3, -0.3], fov: 44 }) },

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

  // FINAL CHORUS — flight up, then a 1-on-1 sword duel with the professor on the floating platform
  { t0: 95.5, env: 'sky', look: () => LK.dawn({ bloom: 0.7, sky: [0x2f5ad8, 0xffb27a, 0xffd9b8, 0xffb070] }), envOpt: X => ({ streaks: true, cloudY: -X.lt * 5, sunY: 7, streakDir: { x: 0, y: -1, z: 0 } }),
    char: X => ({ pos: [0, X.lt * 1.2, 0], rotY: PI * 0.9, shadow: false }), pose: X => P.fly(X.t), face: () => 'determined', sing: 'sing',
    cam: X => ({ p: [2.2, X.lt * 1.2 - 0.6, 2.6], l: [0, X.lt * 1.2 + 1.3, 0], fov: 50 }) },
  { t0: 98.7, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, sun: 0.25 }),
    char: X => { const D = duel(X); const land = ease(X.lt / 0.5); return { pos: [lerp(-1.6, D.hx, land), (1 - land) * 2.2, 0], rotY: PI / 2, sword: true }; },
    pose: X => { const D = duel(X); return X.lt < 0.5 ? P.fly(X.t) : mixPose(P.crouch(X.t), D.H, ease((X.lt - 0.5) / 0.5)); }, face: () => 'angry', sing: 'shout',
    cast: X => { const D = duel(X); return [{ id: 'prof', pos: [D.px, 0, 0], rotY: -PI / 2, pose: X.lt < 1.2 ? { ...P.shout(X.t, X.A), rSh: [-0.5, 0, -0.15], rEl: [-1.0, 0, 0], rWr: [0.3, 0, 0] } : D.P, face: X.lt < 1.6 ? 'shout' : 'angry', sword: true }]; },
    fx: X => { const D = duel(X); return D.spark ? { sparks: [D.spark] } : {}; },
    cam: X => ({ p: orbit([0, 0, 0], lerp(5.2, 4.0, X.k), lerp(-0.4, 0.35, X.k), 1.6), l: [0, 1.3, 0], fov: 44, shake: 0.5 }) },
  { t0: 101.8, env: 'sky', look: () => LK.dawn({ bloom: 0.75, key: [0xffe0b0, 2.2, [2, 4, 4]], abBeat: 0.006 }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, sun: 0.25 }),
    char: X => ({ pos: [duel(X).hx, 0, 0], rotY: PI / 2, sword: true }), pose: X => duel(X).H, face: X => (duel(X).cur?.[0] === 'H' ? 'shout' : 'angry'),
    cast: X => { const D = duel(X); return [{ id: 'prof', pos: [D.px, 0, 0], rotY: -PI / 2, pose: D.P, face: D.cur?.[0] === 'P' ? 'shout' : 'angry', sword: true }]; },
    fx: X => { const D = duel(X); return D.spark ? { sparks: [D.spark] } : {}; },
    cam: X => ({ p: L3([2.0, 1.65, 1.35], [1.75, 1.55, 1.7], X.k), l: [-0.4, 1.35, 0], fov: 46, shake: 1.6 }) },
  { t0: 105.0, env: 'sky', look: () => LK.dawn({ bloom: 0.75, key: [0xffe0b0, 2.2, [2, 4, 4]], abBeat: 0.006 }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true, sun: 0.25 }),
    char: X => ({ pos: [duel(X).hx, 0, 0], rotY: PI / 2, sword: true }), pose: X => duel(X).H, face: X => (duel(X).cur?.[0] === 'H' ? 'shout' : 'angry'),
    cast: X => { const D = duel(X); return [{ id: 'prof', pos: [D.px, 0, 0], rotY: -PI / 2, pose: D.P, face: D.cur?.[0] === 'P' ? 'shout' : 'angry', sword: true }]; },
    fx: X => { const D = duel(X); return D.spark ? { sparks: [D.spark] } : {}; },
    cam: X => ({ p: L3([-2.0, 1.65, 1.35], [-1.75, 1.5, 1.75], X.k), l: [0.4, 1.35, 0], fov: 46, shake: 1.2 }) },
  { t0: 108.0, env: 'sky', look: () => LK.dawn({ bloom: 0.8, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true, sun: 0.25 }),
    char: X => ({ pos: [-0.88 + 0.3 * ease((X.t - 108.4) / 0.6), 0, 0], rotY: PI / 2, sword: true }),
    pose: X => { const a = X.t - FINISH; let p = X.t < 108.35 ? SW.guard : a < 0 ? { ...SW.sideWind, spin: ease((X.t - 108.35) / 0.64) * PI * 2, flare: 1.35 } : mixPose(SW.sideHit, SW.thrustHit, ease((a - 0.25) / 0.4)); return p; },
    face: X => (X.t > FINISH + 0.4 ? 'determined' : 'shout'),
    cast: X => { const a = X.t - FINISH; const pose = a < 0 ? SW.highBlock : mixPose({ ...P.stand(X.t), spine: [-0.3, 0, 0], head: [-0.3, 0, 0], lSh: [0, 0, 0.9], rSh: [0, 0, -0.9] }, P.kneel(X.t), ease((a - 0.35) / 0.5));
      return [{ id: 'prof', pos: [0.88 + 0.35 * ease(a / 0.3), 0, 0], rotY: -PI / 2, pose, face: a < 0 ? 'angry' : a < 0.6 ? 'shock' : 'cry', sword: a < 0 }]; },
    fx: X => { const a = X.t - FINISH; const o = {}; if (a > 0 && a < 0.6) o.sparks = [{ p: [0.1, 1.85, 0], age: a, seed: 999 }, { p: [0.2, 1.7, 0.1], age: a * 0.8, seed: 998 }];
      if (a > 0 && a < 1.6) o.flySword = { p: [1.0 + a * 1.4, 1.9 + a * 4.2 - 4.9 * a * a, -a * 0.8], r: [a * 14, 0, a * 9] }; return o; },
    cam: X => ({ p: L3([-0.4, 0.55, 2.4], [-1.0, 0.6, 2.9], ease(X.k)), l: [0.2, 1.3, 0], fov: 46, shake: X.t > FINISH && X.t < FINISH + 0.4 ? 3 : 0 }) },

  // OUTRO — celebration with the crew; the professor sulks in the back
  { t0: 110.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, confetti: true, sunY: 7, cloudY: -2 }), char: () => ({ pos: [0, 0, 0] }), pose: X => P.hero(X.t, X.A), face: () => 'smile',
    cast: X => [...crew(X, FORM1, 'C'), { id: 'prof', pos: [2.2, 0, -1.6], rotY: -0.6, pose: P.kneel(X.t), face: 'cry' }],
    cam: X => ({ p: orbit([0, 0, -0.3], 5.2, lerp(-1.3, 1.1, X.k), lerp(0.7, 2.6, X.k)), l: [0, 1.3, -0.3], fov: 46 }) },
  { t0: 113.2, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, confetti: true, sunY: 7, cloudY: -2 }),
    char: () => ({ pos: [0, 0, 0] }), pose: X => dance(X.A, 'BC'), face: () => 'smile', cast: X => [...crew(X, FORM1, 'BC'), { id: 'prof', pos: [2.2, 0, -1.6], rotY: -0.6, pose: P.kneel(X.t), face: 'cry' }],
    cam: X => ({ p: L3([-2.6, 0.5, 4.0], [2.2, 0.5, 4.0], X.k), l: [-0.2, 1.15, -0.3], fov: 48, shake: 0.5 }) },
  { t0: 116.4, env: 'sky', look: () => LK.dawn({ bloom: 0.75, key: [0xffe0b0, 2.2, [2, 4, 4]] }), envOpt: () => ({ plat: true, fireworks: true, sunY: 7, cloudY: -2 }),
    char: X => { const a = X.lt * 1.25; return { pos: [Math.sin(a) * 3.4, 1.9 + Math.sin(X.lt * 2) * 0.3, Math.cos(a) * 3.4], rotY: a + PI / 2, rotZ: -0.35, shadow: false }; }, pose: X => P.fly(X.t), face: () => 'smile',
    cast: X => [...crew(X, FORM1, 'CA'), { id: 'prof', pos: [2.2, 0, -1.6], rotY: -0.6, pose: P.kneel(X.t), face: 'cry' }],
    cam: X => { const a = X.lt * 1.25 - 0.55; return { p: [Math.sin(a) * 6.6, 2.8, Math.cos(a) * 6.6], l: [Math.sin(a + 0.55) * 2.6, 1.5, Math.cos(a + 0.55) * 2.6], fov: 48 }; } },

  // ENDING
  { t0: 122.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7, key: [0xffd8a8, 2.0, [1, 3, 5]] }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true }), char: () => ({ pos: [0, 0, 0] }),
    pose: X => { const p = P.stand(X.t); p.head = [-0.08, 0, 0.05]; p.wingSpread = 1; p.wingGrow = 0.6; return p; }, face: X => (X.lt > 1.5 ? 'smileTear' : 'determined'),
    cam: X => ({ p: L3([0.1, 1.6, 0.75], [0.25, 1.55, 1.5], ease(X.k)), l: [0, 1.58, 0], fov: 38 }) },
  { t0: 126.0, env: 'sky', look: () => LK.dawn({ bloom: 0.7 }), envOpt: () => ({ plat: true, sunY: 7, cloudY: -2, fireworks: true }), char: () => ({ pos: [0, 0, 0] }),
    cast: X => [...crew(X, FORM1, 'C', (p, id) => mixPose(p, { ...P.hero(X.t), lSh: [-0.2, 0, 2.0], rSh: [-0.2, 0, -2.0] }, ease(X.lt / 1.2))), { id: 'prof', pos: [2.2, 0, -1.6], rotY: -0.6, pose: P.kneel(X.t), face: 'cry' }],
    pose: X => { const p = P.hero(X.t); p.lSh = [-0.2, 0, lerp(0.3, 2.0, ease(X.lt / 1.2))]; p.rSh = [-0.2, 0, -lerp(0.3, 2.0, ease(X.lt / 1.2))]; return p; }, face: () => 'smile',
    cam: X => ({ p: L3([0, 1.4, 3.2], [0, 6.5, 13], ease(X.k)), l: L3([0, 1.4, 0], [0, 2.5, -6], ease(X.k)), fov: 46 }) },
];

function spinAmt(t, start, dur) { const k = (t - start) / dur; return k > 0 && k < 1 ? Math.sin(k * PI) : 0; }
function spinAt(t, start, dur) { return ease((t - start) / dur) * PI * 2; }

// [time, strength, decay]
export const FLASHES = [[98.7, 0.5, 5], [108.994, 1.0, 3], [3.2, 0.9, 5], [6.0, 0.6, 5], [15.6, 0.4, 6], [19.2, 0.9, 4], [32.0, 0.7, 4], [58.0, 0.9, 4], [76.4, 0.3, 3], [79.6, 0.8, 3], [87.0, 0.9, 4], [95.5, 1.0, 3], [110.0, 0.5, 4]];
// [start, end, dir(+1 = to black, -1 = from black)]
export const FADES = [[0, 0.8, -1], [44.2, 44.6, 1], [44.6, 45.1, -1], [69.6, 70.0, 1], [70.0, 70.8, -1], [128.4, 130.2, 1]];
