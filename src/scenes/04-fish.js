import { rng } from '../util.js';

const rand = rng(3);
const BUBBLES = Array.from({ length: 40 }, () => ({
  x: rand(),
  speed: 0.05 + rand() * 0.1,
  r: 2 + rand() * 6,
  off: rand(),
}));
const SEGMENTS = 24;

// Body half-width along the spine (0 = head, 1 = tail).
const width = (u) => (u < 0.2 ? Math.sin(((u / 0.2) * Math.PI) / 2) : 1 - (u - 0.2) / 0.95) * 55;

function drawFish(ctx, x, y, t, length, color) {
  // Traveling wave along the spine; amplitude grows toward the tail (carangiform swimming).
  const spine = [];
  for (let i = 0; i <= SEGMENTS; i++) {
    const u = i / SEGMENTS;
    const amp = 6 + 40 * u * u;
    spine.push([x - u * length, y + Math.sin(t * 6 - u * 5) * amp]);
  }
  const left = [],
    right = [];
  for (let i = 0; i <= SEGMENTS; i++) {
    const [px, py] = spine[i];
    const [nx, ny] = spine[Math.min(i + 1, SEGMENTS)];
    const [qx, qy] = spine[Math.max(i - 1, 0)];
    let dx = nx - qx,
      dy = ny - qy;
    const len = Math.hypot(dx, dy) || 1;
    dx /= len;
    dy /= len;
    const w = width(i / SEGMENTS) * (length / 320);
    left.push([px - dy * w, py + dx * w]);
    right.push([px + dy * w, py - dx * w]);
  }

  // tail fin
  const [tx, ty] = spine[SEGMENTS];
  const [px, py] = spine[SEGMENTS - 2];
  const ang = Math.atan2(ty - py, tx - px);
  ctx.save();
  ctx.translate(tx, ty);
  ctx.rotate(ang);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(-5, 0);
  ctx.quadraticCurveTo(30, -10, 55, -45);
  ctx.quadraticCurveTo(35, 0, 55, 45);
  ctx.quadraticCurveTo(30, 10, -5, 0);
  ctx.fill();
  ctx.restore();

  const body = ctx.createLinearGradient(x, y - 60, x, y + 60);
  body.addColorStop(0, color);
  body.addColorStop(1, '#fff3d6');
  ctx.fillStyle = body;
  ctx.beginPath();
  ctx.moveTo(...left[0]);
  for (const p of left) ctx.lineTo(...p);
  for (const p of right.reverse()) ctx.lineTo(...p);
  ctx.closePath();
  ctx.fill();

  // eye
  const [hx, hy] = spine[2];
  ctx.fillStyle = '#fff';
  ctx.beginPath();
  ctx.arc(hx + 4, hy - 10, 9, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = '#111';
  ctx.beginPath();
  ctx.arc(hx + 6, hy - 10, 5, 0, Math.PI * 2);
  ctx.fill();
}

export default {
  id: 'fish',
  title: '4. Animal movement (fish)',
  duration: 10,
  note: 'Level 4: an animal body. A fish swims with a wave travelling down its spine; the body outline is rebuilt around that spine every frame.',
  render(ctx, t, W, H) {
    const water = ctx.createLinearGradient(0, 0, 0, H);
    water.addColorStop(0, '#0c5c8a');
    water.addColorStop(1, '#03203a');
    ctx.fillStyle = water;
    ctx.fillRect(0, 0, W, H);

    // light rays
    ctx.fillStyle = 'rgba(255,255,255,0.05)';
    for (let i = 0; i < 6; i++) {
      const x = ((i * 260 + t * 15) % (W + 400)) - 200;
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x + 80, 0);
      ctx.lineTo(x + 260, H);
      ctx.lineTo(x + 140, H);
      ctx.fill();
    }

    for (const b of BUBBLES) {
      const y = H - ((b.off + t * b.speed) % 1) * (H + 40);
      ctx.strokeStyle = 'rgba(255,255,255,0.4)';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.arc(b.x * W + Math.sin(t * 2 + b.off * 10) * 8, y, b.r, 0, Math.PI * 2);
      ctx.stroke();
    }

    const travel = (t / this.duration) * (W + 700);
    drawFish(ctx, travel - 200, H * 0.6 + Math.sin(t * 0.8) * 40, t, 180, '#2a9d8f');
    drawFish(ctx, travel + 100, H * 0.42 + Math.sin(t * 0.9 + 1) * 50, t * 1.1 + 2, 320, '#f4a261');
  },
};
