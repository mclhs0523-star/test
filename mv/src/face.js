// Anime face textures drawn on canvas, one per expression (+ blink variant).
import * as THREE from 'three';

const W = 512, H = 512;
const EYE_Y = 236, EYE_DX = 108, CX = 256;

function eye(ctx, x, y, side, o) {
  // side: -1 viewer-left (character's right eye), +1 viewer-right
  const w = 112, h = 132 * o.open;
  ctx.save();
  ctx.translate(x, y);
  if (o.open < 0.15) {
    // closed eye: curved lash line
    ctx.strokeStyle = '#141a3a'; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath();
    if (o.happy) { ctx.moveTo(-w / 2, 10); ctx.quadraticCurveTo(0, -26, w / 2, 10); }
    else { ctx.moveTo(-w / 2, -4); ctx.quadraticCurveTo(0, 22, w / 2, -4); }
    ctx.stroke();
    ctx.restore();
    return;
  }
  // sclera
  ctx.fillStyle = '#ffffff';
  ctx.beginPath(); ctx.ellipse(0, 6, w / 2, h / 2, 0, 0, Math.PI * 2); ctx.fill();
  // iris
  const ir = 48, ih = Math.min(60, h / 2 + 4);
  const g = ctx.createLinearGradient(0, -ih, 0, ih);
  g.addColorStop(0, '#0b1f8a'); g.addColorStop(0.55, '#2457e6'); g.addColorStop(1, '#8fc4ff');
  ctx.save();
  ctx.beginPath(); ctx.ellipse(0, 6, w / 2, h / 2, 0, 0, Math.PI * 2); ctx.clip();
  const px = (o.lookX || 0) * 10, py = (o.lookY || 0) * 8;
  ctx.fillStyle = g;
  ctx.beginPath(); ctx.ellipse(px, 10 + py, ir, ih, 0, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = '#0a1450'; ctx.lineWidth = 4; ctx.stroke();
  ctx.fillStyle = '#050a30';
  ctx.beginPath(); ctx.ellipse(px, 12 + py, 20 * (o.pupil || 1), 28 * (o.pupil || 1), 0, 0, Math.PI * 2); ctx.fill();
  // highlights
  ctx.fillStyle = 'rgba(255,255,255,0.95)';
  ctx.beginPath(); ctx.ellipse(px - 14, py - 10, 11, 13, 0, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.ellipse(px + 14, py + 30, 5, 5, 0, 0, Math.PI * 2); ctx.fill();
  if (o.teary) {
    ctx.fillStyle = 'rgba(200,235,255,0.55)';
    ctx.beginPath(); ctx.ellipse(0, h / 2 - 6, w / 2, 16, 0, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
  // upper lash
  ctx.strokeStyle = '#121735'; ctx.lineCap = 'round';
  ctx.lineWidth = 11;
  ctx.beginPath();
  ctx.ellipse(0, 6, w / 2 + 2, h / 2 + 2, 0, Math.PI * 1.08, Math.PI * 1.92);
  ctx.stroke();
  ctx.lineWidth = 5;
  ctx.beginPath(); // outer flick
  ctx.moveTo(side * (w / 2 - 2), -h / 2 + 18); ctx.lineTo(side * (w / 2 + 10), -h / 2 + 8);
  ctx.stroke();
  // lower lash hint
  ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(30,30,70,0.6)';
  ctx.beginPath(); ctx.ellipse(0, 6, w / 2 - 4, h / 2, 0, Math.PI * 0.3, Math.PI * 0.7); ctx.stroke();
  ctx.restore();
}

function brow(ctx, x, y, side, o) {
  ctx.save(); ctx.translate(x, y - 96 - (o.browUp || 0));
  // tilt: positive = inner end raised (sad), negative = inner end lowered (angry)
  const tilt = o.browTilt || 0;
  ctx.rotate(-side * tilt);
  ctx.strokeStyle = '#13207a'; ctx.lineWidth = 9; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-44, 4); ctx.quadraticCurveTo(0, -8, 44, 4); ctx.stroke();
  ctx.restore();
}

function mouth(ctx, o) {
  const y = 418;
  ctx.save(); ctx.translate(CX, y);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.strokeStyle = '#5a2a2a'; ctx.lineWidth = 6;
  switch (o.mouth) {
    case 'open': // shout
      ctx.fillStyle = '#6b1d24';
      ctx.beginPath(); ctx.moveTo(-34, -6); ctx.quadraticCurveTo(0, -16, 34, -6);
      ctx.quadraticCurveTo(28, 44, 0, 48); ctx.quadraticCurveTo(-28, 44, -34, -6); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#ffffff';
      ctx.beginPath(); ctx.moveTo(-28, -6); ctx.quadraticCurveTo(0, -13, 28, -6); ctx.lineTo(24, 4); ctx.quadraticCurveTo(0, 0, -24, 4); ctx.fill();
      ctx.fillStyle = '#d0505a';
      ctx.beginPath(); ctx.ellipse(0, 34, 16, 9, 0, 0, Math.PI * 2); ctx.fill();
      break;
    case 'sing':
      ctx.fillStyle = '#6b1d24';
      ctx.beginPath(); ctx.ellipse(0, 6, 18, 16, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      break;
    case 'sad':
      ctx.beginPath(); ctx.moveTo(-22, 8); ctx.quadraticCurveTo(0, -8, 22, 8); ctx.stroke();
      break;
    case 'wail':
      ctx.fillStyle = '#6b1d24';
      ctx.beginPath(); ctx.moveTo(-30, 14); ctx.quadraticCurveTo(0, -14, 30, 14); ctx.quadraticCurveTo(0, 36, -30, 14); ctx.fill(); ctx.stroke();
      break;
    case 'smile':
      ctx.beginPath(); ctx.moveTo(-24, -2); ctx.quadraticCurveTo(0, 18, 24, -2); ctx.stroke();
      break;
    case 'grin':
      ctx.fillStyle = '#6b1d24';
      ctx.beginPath(); ctx.moveTo(-30, -4); ctx.quadraticCurveTo(0, -2, 30, -4); ctx.quadraticCurveTo(0, 34, -30, -4); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#fff'; ctx.fillRect(-24, -4, 48, 7);
      break;
    case 'grit':
      ctx.fillStyle = '#ffffff';
      ctx.beginPath(); ctx.roundRect(-26, -8, 52, 18, 6); ctx.fill(); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-26, 1); ctx.lineTo(26, 1); ctx.stroke();
      break;
    default: // neutral
      ctx.beginPath(); ctx.moveTo(-16, 0); ctx.lineTo(16, 0); ctx.stroke();
  }
  ctx.restore();
}

function tears(ctx, amount) {
  if (!amount) return;
  for (const side of [-1, 1]) {
    const x = CX + side * EYE_DX;
    const g = ctx.createLinearGradient(0, EYE_Y + 50, 0, 512);
    g.addColorStop(0, 'rgba(190,230,255,0.95)'); g.addColorStop(1, 'rgba(190,230,255,0.15)');
    ctx.strokeStyle = g; ctx.lineCap = 'round';
    for (const dx of [-22, 4, 26]) {
      ctx.lineWidth = 10;
      ctx.beginPath(); ctx.moveTo(x + dx * side, EYE_Y + 50);
      ctx.bezierCurveTo(x + dx * side + 4, EYE_Y + 120, x + dx * side - 6, EYE_Y + 200, x + dx * side + side * 10, 470 + amount * 30);
      ctx.stroke();
      ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(255,255,255,0.9)';
      ctx.beginPath(); ctx.moveTo(x + dx * side - 2, EYE_Y + 60); ctx.lineTo(x + dx * side - 1, EYE_Y + 140); ctx.stroke();
      ctx.strokeStyle = g;
    }
  }
}

function nose(ctx) {
  ctx.strokeStyle = 'rgba(160,100,90,0.7)'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(CX + 4, 328); ctx.lineTo(CX - 2, 340); ctx.stroke();
}

const EXPR = {
  neutral: { open: 1, mouth: 'neutral' },
  sad: { open: 0.82, mouth: 'sad', browTilt: 0.28, browUp: 6, lookY: 0.6, teary: true },
  cry: { open: 0.7, mouth: 'wail', browTilt: 0.35, browUp: 8, teary: true, tears: 1 },
  shock: { open: 1.08, mouth: 'sing', browUp: 14, pupil: 0.6 },
  shout: { open: 0.95, mouth: 'open', browTilt: -0.3 },
  sing: { open: 0.95, mouth: 'sing', browTilt: -0.12 },
  angry: { open: 0.85, mouth: 'grit', browTilt: -0.35 },
  determined: { open: 0.92, mouth: 'smile', browTilt: -0.2 },
  smile: { open: 0, happy: true, mouth: 'grin', browUp: 6 },
  smileTear: { open: 0.9, mouth: 'smile', browTilt: 0.12, teary: true, tears: 0.6 },
};

export function makeFaceTextures() {
  const tex = {};
  for (const [name, o] of Object.entries(EXPR)) {
    for (const blink of [false, true]) {
      const c = document.createElement('canvas'); c.width = W; c.height = H;
      const ctx = c.getContext('2d');
      ctx.clearRect(0, 0, W, H);
      // blush
      const bl = ctx.createRadialGradient(0, 0, 0, 0, 0, 40);
      bl.addColorStop(0, 'rgba(255,140,140,0.25)'); bl.addColorStop(1, 'rgba(255,140,140,0)');
      for (const s of [-1, 1]) { ctx.save(); ctx.translate(CX + s * 120, 330); ctx.fillStyle = bl; ctx.fillRect(-40, -40, 80, 80); ctx.restore(); }
      const oo = { ...o, open: blink ? 0 : o.open };
      for (const s of [-1, 1]) { brow(ctx, CX + s * EYE_DX, EYE_Y, s, oo); eye(ctx, CX + s * EYE_DX, EYE_Y, s, oo); }
      nose(ctx);
      mouth(ctx, oo);
      tears(ctx, o.tears || 0);
      const t = new THREE.CanvasTexture(c);
      t.colorSpace = THREE.SRGBColorSpace;
      t.anisotropy = 4;
      tex[name + (blink ? '_b' : '')] = t;
    }
  }
  return tex;
}
