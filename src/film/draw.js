// Drawing helpers shared by every film scene. Everything is deterministic: no Math.random at render time.

export const TAU = Math.PI * 2;
export const W = 1280;
export const H = 720;

export function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
  };
}

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, k) => a + (b - a) * k;
/** Smooth 0→1 as x goes from a to b. */
export const ramp = (x, a, b) => {
  const k = clamp((x - a) / (b - a));
  return k * k * (3 - 2 * k);
};
export const ease = (x) => ramp(x, 0, 1);
export const easeOut = (x) => 1 - (1 - clamp(x)) ** 3;
export const easeIn = (x) => clamp(x) ** 2;
/** Blends two [r, g, b] colours into a CSS colour. */
export const mix = (c1, c2, k, a = 1) =>
  `rgba(${c1.map((v, i) => Math.round(lerp(v, c2[i], clamp(k)))).join(',')},${a})`;
export const rgba = (c, a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

const fx = rng(90210);
const PARTICLES = Array.from({ length: 500 }, () => ({
  x: fx(),
  y: fx(),
  v: 0.3 + fx() * 0.7,
  d: fx() - 0.5,
  s: fx(),
  p: fx() * TAU,
}));

/** Soft round light. `color` is "r,g,b". */
export function glow(ctx, x, y, r, color, a = 1) {
  if (r <= 0.5 || a <= 0.003) return;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${color},${Math.min(1, a)})`);
  g.addColorStop(1, `rgba(${color},0)`);
  ctx.fillStyle = g;
  ctx.fillRect(x - r, y - r, r * 2, r * 2);
}

export function dot(ctx, x, y, rx, ry = rx, rot = 0) {
  ctx.beginPath();
  ctx.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, TAU);
  ctx.fill();
}

/** Closed polygon from a flat list of points. */
export function poly(ctx, points) {
  ctx.beginPath();
  ctx.moveTo(points[0], points[1]);
  for (let i = 2; i < points.length; i += 2) ctx.lineTo(points[i], points[i + 1]);
  ctx.closePath();
  ctx.fill();
}

/** Camera: zoom about the point (cx, cy) of the 1280x720 stage. */
export function cam(ctx, zoom, cx = W / 2, cy = H / 2) {
  ctx.translate(W / 2, H / 2);
  ctx.scale(zoom, zoom);
  ctx.translate(-cx, -cy);
}

/** Vertical gradient over the whole frame (with overscan so camera moves never show an edge). */
export function backdrop(ctx, stops, y0 = 0, y1 = H) {
  const g = ctx.createLinearGradient(0, y0, 0, y1);
  for (const [at, color] of stops) g.addColorStop(at, color);
  ctx.fillStyle = g;
  ctx.fillRect(-500, y0 - 500, W + 1000, y1 - y0 + 1000);
}

export function rays(ctx, x, y, n, len, a, T, color = '255,236,170', spread = TAU, base = 0) {
  if (a <= 0.003) return;
  ctx.save();
  ctx.translate(x, y);
  for (let i = 0; i < n; i++) {
    const ang = base + (i / n) * spread + Math.sin(T * 0.3 + i) * 0.03;
    const w = 0.035 + 0.02 * Math.sin(i * 7.1);
    const al = a * (0.55 + 0.45 * Math.sin(T * 0.9 + i * 2.3));
    const g = ctx.createLinearGradient(0, 0, Math.cos(ang) * len, Math.sin(ang) * len);
    g.addColorStop(0, `rgba(${color},${Math.max(0, al)})`);
    g.addColorStop(1, `rgba(${color},0)`);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(Math.cos(ang - w) * len, Math.sin(ang - w) * len);
    ctx.lineTo(Math.cos(ang + w) * len, Math.sin(ang + w) * len);
    ctx.closePath();
    ctx.fill();
  }
  ctx.restore();
}

/** Two-bone limb from (ax, ay) to (bx, by). `bend` is +1 or -1. Returns the joint position. */
export function limb(ctx, ax, ay, bx, by, l1, l2, bend, width, style) {
  const dx = bx - ax;
  const dy = by - ay;
  const d = Math.max(1, Math.min(Math.hypot(dx, dy), l1 + l2 - 0.01));
  const a = Math.atan2(dy, dx) + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const jx = ax + Math.cos(a) * l1;
  const jy = ay + Math.sin(a) * l1;
  const ex = ax + (dx / Math.hypot(dx, dy || 1e-6)) * d;
  const ey = ay + (dy / Math.hypot(dx || 1e-6, dy)) * d;
  ctx.strokeStyle = style;
  ctx.lineWidth = width;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.beginPath();
  ctx.moveTo(ax, ay);
  ctx.lineTo(jx, jy);
  ctx.lineTo(Math.hypot(dx, dy) > l1 + l2 ? ex : bx, Math.hypot(dx, dy) > l1 + l2 ? ey : by);
  ctx.stroke();
  return [jx, jy];
}

/**
 * Drifting specks: dust, embers, golden particles, snow.
 * dir: -1 rises, +1 falls. `box` = [x, y, w, h] region.
 */
export function motes(
  ctx,
  T,
  {
    n = 60,
    color = '255,220,150',
    size = 2.5,
    speed = 0.05,
    dir = -1,
    sway = 30,
    box = [0, 0, W, H],
    a = 1,
    seed = 0,
    twinkle = true,
  },
) {
  if (a <= 0.003) return;
  for (let i = 0; i < n; i++) {
    const p = PARTICLES[(i * 7 + seed * 31) % PARTICLES.length];
    const k = (T * speed * p.v + p.y) % 1;
    const x =
      box[0] + ((((p.x * box[2] + Math.sin(T * 0.7 + p.p) * sway + k * p.d * sway * 2) % box[2]) + box[2]) % box[2]);
    const y = box[1] + (dir < 0 ? 1 - k : k) * box[3];
    const fade = Math.sin(k * Math.PI) * (twinkle ? 0.55 + 0.45 * Math.sin(T * 5 + p.p * 3) : 1);
    ctx.fillStyle = `rgba(${color},${Math.max(0, fade * a).toFixed(3)})`;
    dot(ctx, x, y, size * (0.4 + p.s * 0.8));
  }
}

/** A rising column of soft puffs. */
export function smoke(
  ctx,
  x,
  y,
  T,
  { height = 300, width = 1, a = 0.7, color = '30,26,30', seed = 0, speed = 0.05, drift = 80, n = 8 } = {},
) {
  if (a <= 0.01) return;
  for (let i = 0; i < n; i++) {
    const k = (T * speed + i / n + seed * 0.37) % 1;
    glow(
      ctx,
      x + Math.sin(k * 5 + seed * 3) * 24 * width + k * drift,
      y - k * height,
      (22 + k * 95) * width,
      color,
      a * (1 - k) * 0.8,
    );
  }
}

export function vignette(ctx, a = 0.6) {
  const v = ctx.createRadialGradient(W / 2, H / 2, H * 0.42, W / 2, H / 2, H * 0.98);
  v.addColorStop(0, 'rgba(0,0,0,0)');
  v.addColorStop(1, `rgba(0,0,0,${a})`);
  ctx.fillStyle = v;
  ctx.fillRect(0, 0, W, H);
}

/** Flat colour wash over everything drawn so far (colour grading, fades). */
export function wash(ctx, color, a) {
  if (a <= 0.003) return;
  ctx.fillStyle = `rgba(${color},${Math.min(1, a)})`;
  ctx.fillRect(-500, -500, W + 1000, H + 1000);
}

/** English subtitle, bottom centre, wrapped to at most two lines. */
export function subtitle(ctx, text, a = 1) {
  if (!text || a <= 0.01) return;
  ctx.save();
  ctx.font = '500 30px "Noto Sans", system-ui, sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'alphabetic';
  const words = text.split(' ');
  const lines = [''];
  for (const word of words) {
    const candidate = lines[lines.length - 1] ? `${lines[lines.length - 1]} ${word}` : word;
    if (ctx.measureText(candidate).width > W - 260 && lines[lines.length - 1]) lines.push(word);
    else lines[lines.length - 1] = candidate;
  }
  ctx.globalAlpha = a;
  ctx.lineJoin = 'round';
  lines.forEach((line, i) => {
    const y = H - 46 - (lines.length - 1 - i) * 38;
    ctx.lineWidth = 6;
    ctx.strokeStyle = 'rgba(0,0,0,0.85)';
    ctx.strokeText(line, W / 2, y);
    ctx.fillStyle = '#fff8e8';
    ctx.fillText(line, W / 2, y);
  });
  ctx.restore();
}
