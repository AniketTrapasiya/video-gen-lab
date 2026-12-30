import { clamp, lerp } from '../util.js';

// A face is a handful of numbers (like FACS action units / blendshapes).
// Expression: browY, browTilt, eyeOpen, smile. Mouth: jaw, mouthW, round, teeth, bite, tongue.
export const NEUTRAL = {
  browY: 0,
  browTilt: 0,
  eyeOpen: 1,
  smile: 0,
  jaw: 0,
  mouthW: 1,
  round: 0,
  teeth: 0,
  bite: 0,
  tongue: 0,
};

export function drawFace(ctx, W, H, params, t) {
  const p = { ...NEUTRAL, ...params };
  ctx.fillStyle = '#20232a';
  ctx.fillRect(0, 0, W, H);

  // blink every ~3.1s, lasting 0.15s; idle gaze and head sway
  const bt = t % 3.1;
  const blink = bt < 0.15 ? Math.sin((bt / 0.15) * Math.PI) : 0;
  const eyeOpen = p.eyeOpen * (1 - blink);
  const gazeX = Math.sin(t * 0.7) * 6,
    gazeY = Math.sin(t * 0.45) * 3;

  ctx.save();
  ctx.translate(W / 2, H / 2 + 10);
  ctx.rotate(Math.sin(t * 0.6) * 0.04);

  ctx.fillStyle = '#f1c27d';
  ctx.beginPath();
  ctx.ellipse(0, 0, 190, 235, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = '#3b2a20';
  ctx.beginPath();
  ctx.ellipse(0, -150, 200, 110, 0, Math.PI, Math.PI * 2);
  ctx.fill();

  for (const side of [-1, 1]) {
    const ex = side * 72,
      ey = -30;
    ctx.save();
    ctx.beginPath();
    ctx.ellipse(ex, ey, 38, Math.max(0.5, 24 * eyeOpen), 0, 0, Math.PI * 2);
    ctx.fillStyle = '#fff';
    ctx.fill();
    ctx.clip();
    ctx.fillStyle = '#4a3222';
    ctx.beginPath();
    ctx.arc(ex + gazeX, ey + gazeY, 16, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#000';
    ctx.beginPath();
    ctx.arc(ex + gazeX, ey + gazeY, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
    if (p.smile > 0.3) {
      ctx.fillStyle = `rgba(230,120,110,${clamp((p.smile - 0.3) * 0.5)})`;
      ctx.beginPath();
      ctx.ellipse(side * 110, 50, 35, 20, 0, 0, Math.PI * 2);
      ctx.fill();
    }
    // brow: inner end moves by browTilt (positive = angry, negative = sad)
    const by = ey - 50 + p.browY;
    ctx.strokeStyle = '#3b2a20';
    ctx.lineWidth = 12;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(ex - side * 40, by + p.browTilt * 0.7);
    ctx.quadraticCurveTo(ex, by - 8, ex + side * 40, by - p.browTilt * 0.3);
    ctx.stroke();
  }

  ctx.strokeStyle = '#c9965a';
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.quadraticCurveTo(-18, 50, 0, 60);
  ctx.stroke();

  drawMouth(ctx, p);
  ctx.restore();
}

function mouthPath(ctx, m) {
  ctx.beginPath();
  ctx.moveTo(-m.w, m.y + m.corner);
  ctx.quadraticCurveTo(0, m.upY, m.w, m.y + m.corner);
  ctx.quadraticCurveTo(0, m.loY, -m.w, m.y + m.corner);
  ctx.closePath();
}

// Upper teeth: a band that follows the upper lip curve.
function teethBand(ctx, m, h) {
  const w = m.w * 0.85,
    cy = m.y + m.corner * 0.85;
  ctx.fillStyle = '#f5f5f0';
  ctx.beginPath();
  ctx.moveTo(-w, cy);
  ctx.quadraticCurveTo(0, m.upY, w, cy);
  ctx.lineTo(w, cy + h);
  ctx.quadraticCurveTo(0, m.upY + h, -w, cy + h);
  ctx.closePath();
  ctx.fill();
}

function drawMouth(ctx, p) {
  const open = p.jaw * 55;
  const m = {
    y: 120,
    w: 70 * p.mouthW * (1 - 0.35 * p.round),
    corner: -p.smile * 25,
  };
  m.upY = m.y - 8 + p.smile * 6 - p.round * open * 0.8; // rounding arches the upper lip
  m.loY = m.y + open * 1.6 + p.smile * 25;

  mouthPath(ctx, m);
  ctx.fillStyle = '#5a1e1e';
  ctx.fill();

  ctx.save();
  mouthPath(ctx, m);
  ctx.clip();
  if (open > 4) {
    const tongueY = lerp(m.loY - 8 - open * 0.2, m.upY + 18, p.tongue);
    ctx.fillStyle = '#c4545a';
    ctx.beginPath();
    ctx.ellipse(0, tongueY, m.w * 0.55, 6 + open * 0.35, 0, 0, Math.PI * 2);
    ctx.fill();
  }
  if (p.teeth > 0) teethBand(ctx, m, 16 * p.teeth);
  ctx.restore();

  mouthPath(ctx, m);
  ctx.strokeStyle = '#a0463c';
  ctx.lineWidth = 5;
  ctx.stroke();

  // F/V: lower lip tucks under the upper teeth, so the teeth show over it
  if (p.bite > 0.05) {
    ctx.globalAlpha = clamp(p.bite);
    teethBand(ctx, m, 10);
    ctx.globalAlpha = 1;
  }
}
