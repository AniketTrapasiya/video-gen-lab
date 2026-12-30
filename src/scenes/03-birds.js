import { rng } from '../util.js';

const rand = rng(42);
const FLOCK = Array.from({ length: 14 }, () => ({
  depth: 0.4 + rand() * 0.6, // 1 = near, bigger and faster
  y: 0.15 + rand() * 0.5,
  offset: rand(),
  flapSpeed: 7 + rand() * 3,
  phase: rand() * Math.PI * 2,
}));
const CLOUDS = Array.from({ length: 8 }, () => ({
  x: rand(),
  y: rand() * 0.4,
  s: 0.6 + rand() * 0.8,
  depth: 0.2 + rand() * 0.3,
}));

function drawBird(ctx, x, y, size, flap) {
  // flap in [-1, 1]: wing tips go up and down, body bobs opposite to the wing stroke
  const tipY = -flap * size * 0.9;
  const midY = -flap * size * 0.3;
  ctx.save();
  ctx.translate(x, y + flap * size * 0.08);
  ctx.fillStyle = '#1b1f2a';
  ctx.beginPath();
  ctx.moveTo(-size * 1.2, tipY);
  ctx.quadraticCurveTo(-size * 0.5, midY - size * 0.15, 0, 0);
  ctx.quadraticCurveTo(size * 0.5, midY - size * 0.15, size * 1.2, tipY);
  ctx.quadraticCurveTo(size * 0.5, midY + size * 0.12, 0, size * 0.18);
  ctx.quadraticCurveTo(-size * 0.5, midY + size * 0.12, -size * 1.2, tipY);
  ctx.fill();
  ctx.beginPath();
  ctx.ellipse(0, size * 0.08, size * 0.35, size * 0.14, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawCloud(ctx, x, y, s) {
  ctx.fillStyle = 'rgba(255,255,255,0.85)';
  for (const [dx, dy, r] of [
    [0, 0, 40],
    [45, -15, 50],
    [95, 0, 38],
    [50, 15, 42],
  ]) {
    ctx.beginPath();
    ctx.arc(x + dx * s, y + dy * s, r * s, 0, Math.PI * 2);
    ctx.fill();
  }
}

export default {
  id: 'birds',
  title: '3. Birds flying',
  duration: 10,
  note: 'Level 3: periodic motion. A wing flap is just sin(t); depth controls size, speed and parallax, which sells the 3D feel.',
  render(ctx, t, W, H) {
    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#6fb1ff');
    sky.addColorStop(1, '#ffd9b0');
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, W, H);

    for (const c of CLOUDS) {
      const x = (((c.x - t * 0.01 * c.depth) % 1) + 1) % 1;
      drawCloud(ctx, x * (W + 300) - 150, c.y * H + 40, c.s);
    }

    const sorted = [...FLOCK].sort((a, b) => a.depth - b.depth);
    for (const b of sorted) {
      const speed = 0.05 + b.depth * 0.07;
      const x = ((b.offset + t * speed) % 1) * (W + 200) - 100;
      const y = b.y * H + Math.sin(t * 1.3 + b.phase) * 20 * b.depth;
      const flap = Math.sin(t * b.flapSpeed + b.phase);
      drawBird(ctx, x, y, 14 + 30 * b.depth, flap);
    }

    ctx.fillStyle = '#3d5a3a';
    ctx.beginPath();
    ctx.moveTo(0, H);
    for (let x = 0; x <= W; x += 10) ctx.lineTo(x, H * 0.88 + Math.sin(x * 0.01 + 1) * 15);
    ctx.lineTo(W, H);
    ctx.fill();
  },
};
