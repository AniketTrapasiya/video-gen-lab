// Prompt: the final battle of the Ramayana between Lord Rama and Ravana in ancient Lanka (cinematic, seven shots).
// Stylized painted look: this engine draws with code, it cannot produce photoreal footage.
// Shots: 1 battlefield · 2 Rama · 3 Ravana · 4 drawing the Brahmastra · 5 arrow in slow motion · 6 the strike · 7 victory and flowers.

const TAU = Math.PI * 2;
const DURATION = 38;

function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
  };
}
const R = rng(1947);
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const mix = (c1, c2, k) => `rgb(${c1.map((v, i) => Math.round(lerp(v, c2[i], k))).join(',')})`;

// ---- world data, built once so every frame is a pure function of time ----
const TOWERS = Array.from({ length: 17 }, (_, i) => {
  const x = (i / 16) * 2 - 1;
  return { x: x + (R() - 0.5) * 0.06, w: 26 + R() * 22, h: 60 + R() * 70 + (1 - Math.abs(x)) * 90, tiers: 2 + Math.floor(R() * 4) };
}).sort((a, b) => Math.abs(b.x) - Math.abs(a.x));
const EMBERS = Array.from({ length: 130 }, () => ({ x: R(), speed: 0.05 + R() * 0.09, drift: R() - 0.5, size: 1.5 + R() * 2.5, ph: R() }));
const COLUMNS = Array.from({ length: 7 }, (_, i) => ({ x: 0.06 + i * 0.15 + R() * 0.05, w: 0.7 + R() * 0.7, ph: R() }));
const FIRES = Array.from({ length: 8 }, () => ({ x: 0.04 + R() * 0.92, d: 0.12 + R() * 0.8, s: 0.5 + R() * 0.8, ph: R() * 9 }));
const SOLDIERS = Array.from({ length: 150 }, (_, i) => {
  const left = i % 2 === 0;
  return { left, x: left ? 0.01 + R() * 0.36 : 0.63 + R() * 0.36, d: R(), ph: R() * TAU, spear: R() < 0.7, flag: R() < 0.06 };
}).sort((a, b) => a.d - b.d);
const VOLLEY = Array.from({ length: 30 }, () => {
  const dir = R() < 0.5 ? 1 : -1;
  return { x0: dir > 0 ? 0.05 + R() * 0.3 : 0.65 + R() * 0.3, span: dir * (0.35 + R() * 0.3), peak: 0.1 + R() * 0.16, off: R(), dur: 1.6 + R() * 1.4, fire: R() < 0.3 };
});
const PETALS = Array.from({ length: 170 }, () => ({
  x: R(), speed: 0.1 + R() * 0.1, sway: 0.8 + R() * 1.2, ph: R(), size: 4 + R() * 5, rot: (R() - 0.5) * 3,
  color: ['#ff8fb0', '#ffb347', '#fff1c4', '#ff6f6f', '#ffd166'][Math.floor(R() * 5)],
}));
const STREAKS = Array.from({ length: 70 }, () => ({ y: R(), len: 60 + R() * 260, speed: 0.5 + R() * 1.2, off: R(), a: 0.05 + R() * 0.2 }));
const SPARKS = Array.from({ length: 60 }, () => ({ u: R(), v: R() - 0.5, ph: R() * TAU, s: 1 + R() * 2.5 }));

// ---- drawing helpers ----
function glow(ctx, x, y, r, color, a = 1) {
  if (r <= 0 || a <= 0) return;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${color},${Math.min(1, a)})`);
  g.addColorStop(1, `rgba(${color},0)`);
  ctx.fillStyle = g;
  ctx.fillRect(x - r, y - r, r * 2, r * 2);
}
function dot(ctx, x, y, rx, ry = rx, rot = 0) {
  ctx.beginPath();
  ctx.ellipse(x, y, rx, ry, rot, 0, TAU);
  ctx.fill();
}
function cam(ctx, W, H, zoom, cx, cy) {
  ctx.translate(W / 2, H / 2);
  ctx.scale(zoom, zoom);
  ctx.translate(-cx, -cy);
}
function rays(ctx, x, y, n, len, a, t, color = '255,236,170', spread = TAU, base = 0) {
  ctx.save();
  ctx.translate(x, y);
  for (let i = 0; i < n; i++) {
    const ang = base + (i / n) * spread + Math.sin(t * 0.3 + i) * 0.03;
    const w = 0.035 + 0.02 * Math.sin(i * 7.1);
    const al = a * (0.55 + 0.45 * Math.sin(t * 0.9 + i * 2.3));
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
// two-bone arm: shoulder → elbow → hand
function limb(ctx, ax, ay, bx, by, l1, l2, bend, w, style) {
  const dx = bx - ax, dy = by - ay;
  const d = Math.max(1, Math.min(Math.hypot(dx, dy), l1 + l2 - 0.01));
  const a = Math.atan2(dy, dx);
  const ea = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const ex = ax + Math.cos(ea) * l1, ey = ay + Math.sin(ea) * l1;
  ctx.strokeStyle = style;
  ctx.lineWidth = w;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.beginPath();
  ctx.moveTo(ax, ay);
  ctx.lineTo(ex, ey);
  ctx.lineTo(bx, by);
  ctx.stroke();
  return [ex, ey];
}

function arrow(ctx, x, y, ang, len, power) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(ang);
  if (power > 0) {
    glow(ctx, 0, 0, 70 * power + 8, '255,205,110', 0.6 * power);
    glow(ctx, 0, 0, 24 * power + 4, '255,255,235', 0.95 * power);
  }
  ctx.strokeStyle = power > 0.3 ? '#ffeab0' : '#b89255';
  ctx.lineWidth = 2.2;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(-len, 0);
  ctx.lineTo(0, 0);
  ctx.stroke();
  ctx.fillStyle = power > 0.3 ? '#fff8d8' : '#d0d0d0';
  ctx.beginPath();
  ctx.moveTo(9, 0); ctx.lineTo(-5, -4.5); ctx.lineTo(-2, 0); ctx.lineTo(-5, 4.5);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#b8402a';
  for (const sgn of [-1, 1]) {
    ctx.beginPath();
    ctx.moveTo(-len + 12, 0); ctx.lineTo(-len - 2, sgn * 5); ctx.lineTo(-len - 6, sgn * 5); ctx.lineTo(-len, 0);
    ctx.closePath();
    ctx.fill();
  }
  ctx.restore();
}

function lanka(ctx, cx, baseY, s, lit) {
  glow(ctx, cx, baseY - 190 * s, 460 * s, '255,190,90', 0.22 + 0.3 * lit);
  ctx.fillStyle = mix([26, 16, 14], [92, 84, 52], lit);
  ctx.beginPath();
  ctx.moveTo(cx - 460 * s, baseY + 4);
  ctx.quadraticCurveTo(cx - 170 * s, baseY - 120 * s, cx, baseY - 128 * s);
  ctx.quadraticCurveTo(cx + 180 * s, baseY - 120 * s, cx + 460 * s, baseY + 4);
  ctx.fill();
  for (const tw of TOWERS) {
    const x = cx + tw.x * 300 * s, w = tw.w * s, h = tw.h * s;
    const by = baseY - (124 - tw.x * tw.x * 104) * s;
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    g.addColorStop(0, mix([112, 74, 18], [196, 146, 48], lit));
    g.addColorStop(0.5, mix([226, 166, 58], [255, 226, 132], lit));
    g.addColorStop(1, mix([84, 50, 12], [168, 118, 38], lit));
    ctx.fillStyle = g;
    ctx.fillRect(x - w / 2, by - h, w, h + 24 * s);
    let tw2 = w, ty = by - h;
    for (let k = 0; k < tw.tiers; k++) {
      tw2 *= 0.78;
      ctx.fillRect(x - tw2 / 2, ty - 10 * s, tw2, 10 * s + 1);
      ty -= 10 * s;
    }
    ctx.beginPath();
    ctx.arc(x, ty, tw2 / 2, Math.PI, 0);
    ctx.fill();
    ctx.fillRect(x - s, ty - tw2 / 2 - 14 * s, 2 * s, 14 * s);
    ctx.fillStyle = 'rgba(60,25,5,0.5)';
    for (let r = 0; r < Math.floor(tw.h / 28); r++) {
      for (const c of [-1, 1]) ctx.fillRect(x + c * w * 0.22 - 2 * s, by - h + 10 * s + r * 28 * s, 4 * s, 10 * s);
    }
  }
  // outer wall with battlements
  ctx.fillStyle = mix([70, 44, 12], [176, 132, 46], lit);
  ctx.fillRect(cx - 330 * s, baseY - 26 * s, 660 * s, 30 * s);
  for (let i = 0; i < 34; i++) ctx.fillRect(cx - 330 * s + i * 19.6 * s, baseY - 33 * s, 10 * s, 8 * s);
}

function smokeColumn(ctx, x, baseY, t, col, height, a) {
  if (a <= 0.01) return;
  for (let i = 0; i < 9; i++) {
    const k = (t * 0.06 + i / 9 + col.ph) % 1;
    glow(ctx, x + Math.sin(k * 5 + col.ph * 9) * 30 + k * 90, baseY - k * height, (30 + k * 120) * col.w, '30,22,24', a * (1 - k) * 0.75);
  }
}

function fire(ctx, x, y, s, t, ph) {
  const f = 0.78 + 0.22 * Math.sin(t * 11 + ph) * Math.sin(t * 7.3 + ph * 2);
  glow(ctx, x, y - 10 * s, 95 * s * f, '255,120,30', 0.5);
  glow(ctx, x, y - 6 * s, 40 * s * f, '255,220,120', 0.75);
  for (let i = 0; i < 4; i++) {
    const w = (12 + i * 5) * s;
    const hh = (58 - i * 9) * s * f * (0.8 + 0.2 * Math.sin(t * 13 + i + ph));
    const ox = (i - 1.5) * 9 * s + Math.sin(t * 9 + i * 2 + ph) * 3 * s;
    const tipX = x + ox + Math.sin(t * 6 + i + ph) * 5 * s;
    ctx.fillStyle = i < 2 ? 'rgba(255,96,24,0.6)' : 'rgba(255,188,70,0.7)';
    ctx.beginPath();
    ctx.moveTo(x + ox - w / 2, y);
    ctx.bezierCurveTo(x + ox - w * 0.75, y - hh * 0.45, x + ox - w * 0.1, y - hh * 0.6, tipX, y - hh);
    ctx.bezierCurveTo(x + ox + w * 0.1, y - hh * 0.6, x + ox + w * 0.75, y - hh * 0.45, x + ox + w / 2, y);
    ctx.quadraticCurveTo(x + ox, y + w * 0.35, x + ox - w / 2, y);
    ctx.fill();
  }
}

function embers(ctx, W, H, t, n, speed = 1) {
  for (let i = 0; i < Math.min(n, EMBERS.length); i++) {
    const e = EMBERS[i];
    const k = (t * e.speed * speed + e.ph) % 1;
    const x = (((e.x * W + Math.sin(t * 0.8 + e.ph * 20) * 30 + k * e.drift * 200) % W) + W) % W;
    const a = Math.sin(k * Math.PI) * (0.5 + 0.5 * Math.sin(t * 9 + i));
    ctx.fillStyle = `rgba(255,170,70,${Math.max(0, a).toFixed(3)})`;
    ctx.fillRect(x, H * (1.05 - k * 1.1), e.size, e.size);
  }
}

function armies(ctx, W, H, hz, t, a) {
  ctx.globalAlpha = a;
  ctx.lineWidth = 1.4;
  for (const s of SOLDIERS) {
    const h = 13 + s.d * 24;
    const x = s.x * W + Math.sin(t * 1.3 + s.ph) * 3;
    const y = hz + H * (0.03 + s.d * 0.15) + Math.abs(Math.sin(t * 3 + s.ph)) * 1.5;
    const dir = s.left ? 1 : -1;
    ctx.fillStyle = ctx.strokeStyle = s.left ? '#1d1410' : '#120b0c';
    dot(ctx, x, y - h * 0.5, h * 0.17, h * 0.5, dir * 0.12);
    dot(ctx, x + dir * h * 0.07, y - h * 1.08, h * 0.15);
    if (s.spear) {
      ctx.beginPath();
      ctx.moveTo(x + dir * h * 0.22, y);
      ctx.lineTo(x + dir * h * 0.5, y - h * 1.95);
      ctx.stroke();
    }
    if (s.flag) {
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x, y - h * 3.2);
      ctx.stroke();
      ctx.fillStyle = s.left ? '#d9772b' : '#7a1712';
      ctx.beginPath();
      ctx.moveTo(x, y - h * 3.2);
      for (let i = 1; i <= 5; i++) ctx.lineTo(x + dir * i * h * 0.3, y - h * 3.2 + Math.sin(t * 5 - i + s.ph) * h * 0.12 + i * h * 0.04);
      for (let i = 5; i >= 0; i--) ctx.lineTo(x + dir * i * h * 0.3, y - h * 2.6 + Math.sin(t * 5 - i + s.ph) * h * 0.12 - i * h * 0.05);
      ctx.fill();
    }
  }
  ctx.globalAlpha = 1;
}

function volley(ctx, W, H, t, speed) {
  for (const v of VOLLEY) {
    const k = ((t * speed) / v.dur + v.off) % 1;
    const x = (v.x0 + v.span * k) * W;
    const y = H * (0.56 - v.peak * 4 * k * (1 - k));
    const ang = Math.atan2(-H * v.peak * 4 * (1 - 2 * k), v.span * W);
    if (v.fire) glow(ctx, x, y, 14, '255,150,50', 0.7);
    arrow(ctx, x, y, ang, 24, 0);
  }
}

// mood 0 = war (smoke, fire, red sky) → 1 = peace (clear golden dawn)
function backdrop(ctx, W, H, T, o) {
  const m = o.mood || 0, hz = H * 0.62;
  const sky = ctx.createLinearGradient(0, 0, 0, hz);
  sky.addColorStop(0, mix([18, 11, 18], [74, 128, 196], m));
  sky.addColorStop(0.6, mix([96, 38, 24], [240, 196, 132], m));
  sky.addColorStop(1, mix([226, 124, 48], [255, 238, 188], m));
  ctx.fillStyle = sky;
  ctx.fillRect(-300, -300, W + 600, hz + 302);
  glow(ctx, W * 0.5, hz - 40, 440, m > 0.5 ? '255,240,190' : '255,150,60', 0.5 + 0.3 * m);
  for (const col of COLUMNS.slice(0, 4)) smokeColumn(ctx, W * col.x * 1.4, hz + 10, T, col, 430, 1 - m);
  lanka(ctx, W * o.lankaX, hz + 8, o.lankaS, m);
  const ground = ctx.createLinearGradient(0, hz, 0, H);
  ground.addColorStop(0, mix([64, 34, 20], [150, 128, 72], m));
  ground.addColorStop(1, mix([12, 7, 8], [58, 52, 32], m));
  ctx.fillStyle = ground;
  ctx.fillRect(-300, hz, W + 600, H - hz + 300);
  const haze = ctx.createLinearGradient(0, hz - 40, 0, hz + 70);
  haze.addColorStop(0, 'rgba(255,170,90,0)');
  haze.addColorStop(0.45, `rgba(255,${Math.round(lerp(170, 235, m))},${Math.round(lerp(90, 190, m))},0.28)`);
  haze.addColorStop(1, 'rgba(255,170,90,0)');
  ctx.fillStyle = haze;
  ctx.fillRect(-300, hz - 40, W + 600, 110);
  if (o.armies) armies(ctx, W, H, hz, T, 1 - m * 0.6);
  if (m < 0.9) for (const f of FIRES) fire(ctx, W * f.x, hz + f.d * H * 0.34, f.s * (0.5 + f.d) * (1 - m), T, f.ph);
  for (const col of COLUMNS.slice(4)) smokeColumn(ctx, W * (col.x - 0.5), H * 0.92, T, col, 540, (1 - m) * 0.8);
  if (o.dim) {
    ctx.fillStyle = `rgba(${o.tint || '10,5,8'},${o.dim})`;
    ctx.fillRect(-300, -300, W + 600, H + 600);
  }
  embers(ctx, W, H, T, Math.floor(120 * (1 - m)), o.slow || 1);
}

function foreground(ctx, W, H) {
  ctx.fillStyle = ctx.strokeStyle = '#070405';
  ctx.beginPath();
  ctx.moveTo(-50, H + 50); ctx.lineTo(-50, H * 0.9);
  ctx.quadraticCurveTo(W * 0.12, H * 0.84, W * 0.26, H * 0.95);
  ctx.lineTo(W * 0.3, H + 50);
  ctx.fill();
  ctx.beginPath();
  ctx.moveTo(W + 50, H + 50); ctx.lineTo(W + 50, H * 0.88);
  ctx.quadraticCurveTo(W * 0.9, H * 0.86, W * 0.78, H * 0.97);
  ctx.lineTo(W * 0.74, H + 50);
  ctx.fill();
  ctx.lineWidth = 3;
  for (const [x, lean, len] of [[0.06, 0.25, 150], [0.11, -0.12, 120], [0.93, -0.3, 160], [0.88, 0.1, 110]]) {
    ctx.beginPath();
    ctx.moveTo(W * x, H * 0.93);
    ctx.lineTo(W * x + lean * len, H * 0.93 - len);
    ctx.stroke();
  }
  // broken chariot wheel
  ctx.lineWidth = 5;
  ctx.beginPath(); ctx.arc(W * 0.17, H * 0.93, 42, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
  ctx.lineWidth = 3;
  for (let i = 0; i < 5; i++) {
    const a = Math.PI * (1.1 + i * 0.2);
    ctx.beginPath(); ctx.moveTo(W * 0.17, H * 0.93); ctx.lineTo(W * 0.17 + Math.cos(a) * 42, H * 0.93 + Math.sin(a) * 42); ctx.stroke();
  }
}

// ---- Lord Rama: blue complexion, golden crown, yellow dhoti, garland, great bow. Faces right. ----
// p: draw 0..1 (string pulled), lower 0..1 (bow lowered to his side), aura, arrow, charge (Brahmastra glow)
function rama(ctx, x, y, s, p, t) {
  const draw = p.draw || 0, lower = p.lower || 0, aura = p.aura ?? 0.6;
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  if (aura > 0) {
    const pulse = 1 + 0.06 * Math.sin(t * 2.2);
    glow(ctx, 0, -115, 200 * pulse, '255,214,120', 0.4 * aura);
    glow(ctx, 0, -150, 95 * pulse, '255,244,200', 0.45 * aura);
    glow(ctx, 0, -182, 44, '255,236,170', 0.6 * aura);
    ctx.strokeStyle = `rgba(255,232,160,${Math.min(1, 0.55 * aura)})`;
    ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.arc(0, -182, 27, 0, TAU); ctx.stroke();
  }
  const skin = ctx.createLinearGradient(-26, 0, 30, 0);
  skin.addColorStop(0, '#2c5896'); skin.addColorStop(0.6, '#5a8fd2'); skin.addColorStop(1, '#93c0f2');
  const gold = ctx.createLinearGradient(-14, 0, 18, 0);
  gold.addColorStop(0, '#a8740e'); gold.addColorStop(0.5, '#ffd95a'); gold.addColorStop(1, '#fff2b0');

  // quiver on the back
  ctx.save();
  ctx.translate(-17, -150); ctx.rotate(-0.35);
  ctx.fillStyle = '#6b3a1a'; ctx.fillRect(-5, -28, 10, 52);
  ctx.fillStyle = '#e0b040'; ctx.fillRect(-5, -28, 10, 4);
  ctx.strokeStyle = '#d9b36a'; ctx.lineWidth = 1.2;
  for (let i = -1; i <= 1; i++) { ctx.beginPath(); ctx.moveTo(i * 3, -28); ctx.lineTo(i * 3.5, -44); ctx.stroke(); }
  ctx.fillStyle = '#c0392b';
  for (let i = -1; i <= 1; i++) ctx.fillRect(i * 3.5 - 1.5, -48, 3, 7);
  ctx.restore();

  // saffron sash fluttering behind
  ctx.fillStyle = '#d9772b';
  ctx.beginPath();
  ctx.moveTo(-8, -160);
  for (let i = 0; i <= 8; i++) { const u = i / 8; ctx.lineTo(-8 - u * 72, -152 + u * 30 + Math.sin(t * 4 - u * 5) * 8 * u); }
  for (let i = 8; i >= 0; i--) { const u = i / 8; ctx.lineTo(-8 - u * 68, -138 + u * 36 + Math.sin(t * 4 - u * 5 + 0.6) * 8 * u); }
  ctx.closePath();
  ctx.fill();

  // legs, feet, yellow dhoti
  ctx.fillStyle = skin;
  ctx.fillRect(-19, -32, 10, 30); ctx.fillRect(10, -32, 10, 30);
  dot(ctx, -11, -2, 11, 4.5); dot(ctx, 19, -2, 11, 4.5);
  const dh = ctx.createLinearGradient(-24, 0, 26, 0);
  dh.addColorStop(0, '#b0760f'); dh.addColorStop(0.55, '#f2c230'); dh.addColorStop(1, '#ffe27a');
  ctx.fillStyle = dh;
  ctx.beginPath();
  ctx.moveTo(-17, -102); ctx.lineTo(17, -102);
  ctx.quadraticCurveTo(28, -62, 25, -26);
  ctx.lineTo(7, -26); ctx.lineTo(1, -56 + Math.sin(t * 3) * 1.5); ctx.lineTo(-6, -26); ctx.lineTo(-24, -26);
  ctx.quadraticCurveTo(-26, -62, -17, -102);
  ctx.fill();
  ctx.strokeStyle = 'rgba(120,70,5,0.45)'; ctx.lineWidth = 1;
  for (const fx of [-16, -9, 12, 19]) { ctx.beginPath(); ctx.moveTo(fx * 0.55, -98); ctx.lineTo(fx, -30); ctx.stroke(); }
  ctx.fillStyle = '#a3271c'; ctx.fillRect(-18, -108, 36, 9);
  ctx.fillStyle = '#f0c040'; ctx.fillRect(-18, -101, 36, 2.5);

  // torso, garland, necklace
  ctx.fillStyle = skin;
  ctx.beginPath();
  ctx.moveTo(-16, -106); ctx.lineTo(16, -106);
  ctx.quadraticCurveTo(25, -136, 23, -161);
  ctx.quadraticCurveTo(0, -169, -23, -161);
  ctx.quadraticCurveTo(-25, -136, -16, -106);
  ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,240,0.7)'; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(-14, -161); ctx.lineTo(13, -110); ctx.stroke();
  ctx.strokeStyle = '#f6f2dc'; ctx.lineWidth = 3.2; ctx.setLineDash([2.5, 2]);
  ctx.beginPath(); ctx.moveTo(-13, -161); ctx.quadraticCurveTo(0, -100, 13, -161); ctx.stroke();
  ctx.setLineDash([]);
  ctx.strokeStyle = '#f0c040'; ctx.lineWidth = 2.2;
  ctx.beginPath(); ctx.moveTo(-10, -162); ctx.quadraticCurveTo(0, -146, 10, -162); ctx.stroke();

  // head: long dark hair, serene face in three-quarter view, tilak, tall golden crown
  ctx.fillStyle = skin; ctx.fillRect(-5, -171, 10, 11);
  ctx.fillStyle = '#14100e';
  dot(ctx, -5, -178, 15, 18, 0.2);
  ctx.beginPath(); ctx.moveTo(-19, -178); ctx.quadraticCurveTo(-25, -156, -15, -148); ctx.lineTo(-5, -162); ctx.fill();
  ctx.fillStyle = skin;
  dot(ctx, 2, -182, 12.5, 14.5);
  ctx.fillStyle = '#f4f8ff'; dot(ctx, 7.2, -184, 3.2, 1.7);
  ctx.fillStyle = '#0e1626'; dot(ctx, 8, -184, 1.5, 1.5);
  ctx.strokeStyle = '#0e1626'; ctx.lineWidth = 1; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(3, -188.5); ctx.quadraticCurveTo(7.5, -190.5, 12, -188); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(7.5, -174.5); ctx.quadraticCurveTo(10, -173.2, 12, -175); ctx.stroke();
  ctx.fillStyle = '#c0392b'; ctx.fillRect(8.4, -194, 1.7, 4.5);
  ctx.fillStyle = '#f0c040'; dot(ctx, -7, -178, 2.6);
  ctx.fillStyle = gold;
  ctx.beginPath();
  ctx.moveTo(-11.5, -191); ctx.lineTo(15, -193); ctx.lineTo(11, -205);
  ctx.quadraticCurveTo(6, -226, 2, -235);
  ctx.quadraticCurveTo(-3, -224, -8.5, -205);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#c0392b'; dot(ctx, 2, -200, 2.6);
  ctx.fillStyle = '#fff2b0'; dot(ctx, 2, -236, 2.6);

  // bow and arms
  const gx = lerp(62, 36, lower), gy = lerp(-152, -82, lower);
  const tipX = gx - 20 - draw * 8, tipDY = 76 - draw * 5;
  const nocked = !!p.arrow;
  const sx = nocked ? gx - 18 - draw * 48 : tipX, sy = gy;
  const hx = lerp(sx, -22, lower), hy = lerp(sy, -98, lower);
  limb(ctx, -14, -156, hx, hy, 34, 34, lower > 0.5 ? 1 : -1, 9, skin);
  ctx.strokeStyle = '#8a5a12'; ctx.lineWidth = 5.4; ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(tipX, gy - tipDY); ctx.quadraticCurveTo(gx + 16, gy - 36, gx, gy); ctx.quadraticCurveTo(gx + 16, gy + 36, tipX, gy + tipDY);
  ctx.stroke();
  ctx.strokeStyle = '#f2c654'; ctx.lineWidth = 2.6;
  ctx.stroke();
  ctx.strokeStyle = 'rgba(255,250,230,0.9)'; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(tipX, gy - tipDY); ctx.lineTo(sx, sy); ctx.lineTo(tipX, gy + tipDY); ctx.stroke();
  const tip = [gx + 62 - 48 * draw, gy];
  if (nocked) arrow(ctx, tip[0], tip[1], 0, tip[0] - sx, p.charge || 0);
  limb(ctx, 15, -156, gx, gy, 34, 34, 1, 9, skin);
  ctx.fillStyle = skin; dot(ctx, gx, gy, 5.5); dot(ctx, hx, hy, 5);
  ctx.fillStyle = '#f0c040';
  dot(ctx, 15, -156, 5.5); dot(ctx, -14, -156, 5.5);
  ctx.restore();
  return [x + tip[0] * s, y + tip[1] * s];
}

// ---- Ravana: ten crowned heads, golden armour, many arms with weapons. Drawn facing right, mirrored to face left. ----
function ravanaHead(ctx, hx, hy, r) {
  const sk = ctx.createLinearGradient(hx - r, 0, hx + r, 0);
  sk.addColorStop(0, '#6e3d22'); sk.addColorStop(1, '#c98a55');
  ctx.fillStyle = sk;
  dot(ctx, hx, hy, r * 0.9, r);
  const cg = ctx.createLinearGradient(hx - r, 0, hx + r, 0);
  cg.addColorStop(0, '#8a5a0a'); cg.addColorStop(0.6, '#f5c542'); cg.addColorStop(1, '#fff0a8');
  ctx.fillStyle = cg;
  ctx.beginPath();
  ctx.moveTo(hx - r * 0.98, hy - r * 0.42); ctx.lineTo(hx + r * 0.98, hy - r * 0.42);
  ctx.lineTo(hx + r * 0.72, hy - r * 1.25); ctx.lineTo(hx + r * 0.25, hy - r * 1.38);
  ctx.lineTo(hx, hy - r * 2.3);
  ctx.lineTo(hx - r * 0.25, hy - r * 1.38); ctx.lineTo(hx - r * 0.72, hy - r * 1.25);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#b0241a'; dot(ctx, hx, hy - r * 0.85, r * 0.17);
  ctx.fillStyle = '#fff4dc';
  dot(ctx, hx + r * 0.4, hy - r * 0.06, r * 0.2, r * 0.11); dot(ctx, hx - r * 0.18, hy - r * 0.06, r * 0.18, r * 0.11);
  ctx.fillStyle = '#1a0a05';
  dot(ctx, hx + r * 0.45, hy - r * 0.06, r * 0.085); dot(ctx, hx - r * 0.13, hy - r * 0.06, r * 0.085);
  ctx.strokeStyle = '#1a0a05'; ctx.lineWidth = Math.max(0.8, r * 0.14); ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(hx + r * 0.14, hy - r * 0.2); ctx.lineTo(hx + r * 0.66, hy - r * 0.36);
  ctx.moveTo(hx + r * 0.04, hy - r * 0.2); ctx.lineTo(hx - r * 0.42, hy - r * 0.33);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(hx + r * 0.12, hy + r * 0.4); ctx.quadraticCurveTo(hx + r * 0.5, hy + r * 0.3, hx + r * 0.78, hy + r * 0.58);
  ctx.moveTo(hx + r * 0.12, hy + r * 0.4); ctx.quadraticCurveTo(hx - r * 0.3, hy + r * 0.3, hx - r * 0.55, hy + r * 0.58);
  ctx.stroke();
}

function ravana(ctx, x, y, s, p, t) {
  const fall = p.fall || 0, hit = p.hit || 0;
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(-s, s);
  ctx.rotate(-fall * 1.42);
  const gold = ctx.createLinearGradient(-44, 0, 44, 0);
  gold.addColorStop(0, '#7a4e08'); gold.addColorStop(0.55, '#f0be3c'); gold.addColorStop(1, '#fff0a0');
  const arm = '#a8683c';
  const sway = Math.sin(t * 1.4) * 2;

  // crimson cape
  ctx.fillStyle = '#5c0f10';
  ctx.beginPath();
  ctx.moveTo(-30, -178); ctx.lineTo(24, -178);
  for (let i = 0; i <= 8; i++) { const u = i / 8; ctx.lineTo(30 - u * 30 + Math.sin(t * 3 - u * 6) * 6 * u, -178 + u * 170); }
  for (let i = 8; i >= 0; i--) { const u = i / 8; ctx.lineTo(-40 - u * 95 + Math.sin(t * 3 - u * 6 + 0.8) * 10 * u, -178 + u * 172); }
  ctx.closePath();
  ctx.fill();

  // rear arms: trident, spinning chakra, fist
  const fl = fall * 26;
  const rear = [[-66 + fl, -218 + fl * 1.4], [-84 + fl, -150 + fl], [-50, -110]];
  for (const [hx, hy] of rear) limb(ctx, -34, -172, hx + sway, hy, 44, 44, -1, 13, arm);
  ctx.save();
  ctx.translate(rear[0][0] + sway, rear[0][1]); ctx.rotate(-0.22 - fall);
  ctx.strokeStyle = '#d8d8e0'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(0, 40); ctx.lineTo(0, -78); ctx.moveTo(-12, -62); ctx.quadraticCurveTo(-12, -78, -12, -96); ctx.moveTo(12, -62); ctx.lineTo(12, -96); ctx.moveTo(-12, -64); ctx.lineTo(12, -64); ctx.moveTo(0, -78); ctx.lineTo(0, -104); ctx.stroke();
  ctx.restore();
  ctx.save();
  ctx.translate(rear[1][0] + sway, rear[1][1]); ctx.rotate(t * 5);
  ctx.strokeStyle = '#f0c040'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.arc(0, 0, 16, 0, TAU); ctx.stroke();
  ctx.lineWidth = 1.5;
  for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(i * TAU / 6) * 16, Math.sin(i * TAU / 6) * 16); ctx.stroke(); }
  ctx.restore();

  // legs: dark red cloth and golden greaves
  ctx.fillStyle = '#5a1410';
  ctx.beginPath(); ctx.moveTo(-28, -108); ctx.lineTo(28, -108); ctx.lineTo(46, -40); ctx.lineTo(14, -40); ctx.lineTo(3, -78); ctx.lineTo(-12, -40); ctx.lineTo(-44, -40); ctx.closePath(); ctx.fill();
  ctx.fillStyle = gold;
  ctx.fillRect(-43, -44, 30, 40); ctx.fillRect(15, -44, 30, 40);
  ctx.fillStyle = '#7a4e08'; ctx.fillRect(-43, -44, 30, 4); ctx.fillRect(15, -44, 30, 4);
  ctx.fillStyle = '#2a1408'; dot(ctx, -26, -3, 20, 6); dot(ctx, 33, -3, 20, 6);

  // golden armour
  ctx.fillStyle = gold;
  ctx.beginPath();
  ctx.moveTo(-24, -106); ctx.lineTo(24, -106);
  ctx.quadraticCurveTo(44, -150, 42, -180);
  ctx.quadraticCurveTo(0, -192, -42, -180);
  ctx.quadraticCurveTo(-44, -150, -24, -106);
  ctx.fill();
  ctx.strokeStyle = 'rgba(90,50,5,0.6)'; ctx.lineWidth = 1.4;
  for (let i = 1; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(-26 - i * 3, -106 - i * 17); ctx.quadraticCurveTo(0, -98 - i * 17, 26 + i * 3, -106 - i * 17); ctx.stroke(); }
  ctx.fillStyle = '#b0241a'; dot(ctx, 4, -152, 9);
  ctx.fillStyle = '#fff0a0'; dot(ctx, 4, -152, 4.5);
  ctx.fillStyle = '#7a1712'; ctx.fillRect(-27, -114, 54, 10);
  ctx.fillStyle = gold; dot(ctx, 0, -109, 8, 7);
  dot(ctx, -40, -176, 16, 11, -0.3); dot(ctx, 40, -176, 16, 11, 0.3);
  if (hit > 0) glow(ctx, 5, -150, 150 * hit, '255,240,190', hit);

  // ten heads: outermost first so the central head sits in front
  ctx.fillStyle = arm; ctx.fillRect(-9, -192, 18, 14);
  const order = [-5, 4, -4, 3, -3, 2, -2, 1, -1, 0];
  for (const i of order) {
    const a = Math.abs(i);
    ravanaHead(ctx, i * 19.5 + Math.sin(t * 1.4 + i) * (0.6 + fall * 3), -203 + a * a * 0.95, 15 - a * 0.95);
  }

  // front arms: raised sword, mace, fist
  const front = [[66 - fl, -222 + fl * 1.6], [86 - fl, -150 + fl], [50, -110]];
  for (const [hx, hy] of front) limb(ctx, 34, -172, hx + sway, hy, 44, 44, 1, 13, arm);
  ctx.save();
  ctx.translate(front[0][0] + sway, front[0][1]); ctx.rotate(0.28 + fall * 1.2);
  const blade = ctx.createLinearGradient(-4, 0, 4, 0);
  blade.addColorStop(0, '#8a8f9c'); blade.addColorStop(0.5, '#f4f6fa'); blade.addColorStop(1, '#a8adb8');
  ctx.fillStyle = blade;
  ctx.beginPath(); ctx.moveTo(-4, 0); ctx.lineTo(-5, -62); ctx.lineTo(0, -76); ctx.lineTo(5, -62); ctx.lineTo(4, 0); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#f0c040'; ctx.fillRect(-11, -2, 22, 5); ctx.fillRect(-3, 3, 6, 14);
  ctx.restore();
  ctx.save();
  ctx.translate(front[1][0] + sway, front[1][1]); ctx.rotate(0.9 + fall);
  ctx.strokeStyle = '#8a5a12'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, 16); ctx.lineTo(0, -44); ctx.stroke();
  ctx.fillStyle = gold; dot(ctx, 0, -56, 15, 17);
  ctx.fillStyle = '#7a4e08'; for (let i = -1; i <= 1; i++) ctx.fillRect(-15, -58 + i * 9, 30, 2);
  ctx.restore();
  ctx.fillStyle = '#f0c040';
  for (const [hx, hy] of [...rear, ...front]) dot(ctx, hx + sway, hy, 7);
  ctx.restore();
}

function petals(ctx, W, H, t, amount) {
  const n = Math.floor(PETALS.length * amount);
  for (let i = 0; i < n; i++) {
    const p = PETALS[i];
    const k = (t * p.speed + p.ph) % 1;
    if (k / p.speed > t) continue; // not released yet: every petal starts from the top of the sky
    ctx.save();
    ctx.translate(p.x * W + Math.sin(t * p.sway + p.ph * 30) * 40, -20 + k * (H + 40));
    ctx.rotate(t * p.rot + p.ph * 10);
    ctx.scale(1, 0.55 + 0.45 * Math.sin(t * 3 + i));
    ctx.fillStyle = p.color;
    dot(ctx, 0, 0, p.size, p.size * 0.6);
    ctx.restore();
  }
}

function lightTrail(ctx, x, y, len, w, a, t) {
  const g = ctx.createLinearGradient(x - len, 0, x, 0);
  g.addColorStop(0, 'rgba(255,200,90,0)');
  g.addColorStop(0.7, `rgba(255,214,120,${0.5 * a})`);
  g.addColorStop(1, `rgba(255,250,225,${a})`);
  for (const [ww, aa] of [[w * 2.6, 0.22], [w, 0.55], [w * 0.35, 1]]) {
    ctx.globalAlpha = aa;
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(x + ww * 2, y);
    ctx.quadraticCurveTo(x, y - ww, x - len * 0.25, y - ww * 0.55);
    ctx.quadraticCurveTo(x - len * 0.7, y - ww * 0.12, x - len, y);
    ctx.quadraticCurveTo(x - len * 0.7, y + ww * 0.12, x - len * 0.25, y + ww * 0.55);
    ctx.quadraticCurveTo(x, y + ww, x + ww * 2, y);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
  for (const sp of SPARKS) {
    const u = (sp.u + t * 0.35) % 1;
    const tw = 0.5 + 0.5 * Math.sin(t * 12 + sp.ph);
    ctx.fillStyle = `rgba(255,240,190,${(1 - u) * tw * a})`;
    dot(ctx, x - u * len, y + sp.v * w * 5 * (0.3 + u), sp.s * (1 - u * 0.5));
  }
}

// ---- the seven shots ----
function shotWide(ctx, lt, W, H, T) {
  const k = lt / 6;
  cam(ctx, W, H, 1.05 + 0.1 * ease(k), W * (0.5 + 0.015 * k), H * (0.52 - 0.02 * k));
  backdrop(ctx, W, H, T, { mood: 0, lankaX: 0.5, lankaS: 0.92, armies: true });
  rama(ctx, W * 0.21, H * 0.84, 0.52, { lower: 0.5, aura: 0.8 }, T);
  ravana(ctx, W * 0.8, H * 0.84, 0.54, {}, T);
  volley(ctx, W, H, T, 1);
  foreground(ctx, W, H);
}

function shotRama(ctx, lt, W, H, T) {
  const k = lt / 5;
  cam(ctx, W, H, 1 + 0.08 * ease(k), W * 0.5, H * (0.5 - 0.02 * k));
  backdrop(ctx, W, H, T, { mood: 0.12, lankaX: 0.9, lankaS: 0.7, dim: 0.34 });
  rays(ctx, W * 0.42, H * 0.42, 18, 760, 0.1, T);
  rama(ctx, W * 0.42, H * 0.9, 2.3, { lower: 0.5, aura: 1 }, T);
}

function shotRavana(ctx, lt, W, H, T) {
  const k = lt / 5;
  cam(ctx, W, H, 1 + 0.1 * ease(k), W * 0.5 + Math.sin(T * 31) * 1.5, H * (0.5 + 0.015 * k) + Math.cos(T * 27) * 1.2);
  backdrop(ctx, W, H, T, { mood: 0, lankaX: 0.2, lankaS: 0.8, dim: 0.3, tint: '40,4,4' });
  glow(ctx, W * 0.56, H * 0.42, 460, '210,50,20', 0.4);
  fire(ctx, W * 0.14, H * 0.93, 2.3, T, 1);
  fire(ctx, W * 0.92, H * 0.95, 2.7, T, 4);
  ravana(ctx, W * 0.56, H * 0.97, 2.1, {}, T);
}

function shotDraw(ctx, lt, W, H, T) {
  const release = 3.9, armed = lt < release;
  const draw = armed ? ease(lt / 3) : 0, charge = ease(lt / 3.4);
  cam(ctx, W, H, 1 + 0.06 * ease(lt / 4.5), W * 0.5, H * 0.5);
  backdrop(ctx, W, H, T, { mood: 0.15, lankaX: 0.97, lankaS: 0.6, dim: 0.46 });
  rays(ctx, W * 0.36, H * 0.55, 16, 800, 0.07 + 0.08 * charge, T);
  const [tx, ty] = rama(ctx, W * 0.36, H * 1.38, 3.3, { draw, aura: 0.8 + 0.5 * charge, arrow: armed, charge }, T);
  if (armed) {
    // celestial energy spiralling into the arrowhead
    for (let i = 0; i < 46; i++) {
      const k = (lt * 0.5 + i / 46) % 1;
      const ang = i * 2.4 + lt * 2.2, r = (1 - k) * (90 + 190 * charge);
      ctx.fillStyle = `rgba(255,${200 + Math.round(40 * k)},${120 + Math.round(100 * k)},${k * charge})`;
      dot(ctx, tx + Math.cos(ang) * r, ty + Math.sin(ang) * r * 0.8, 1.5 + 3 * k);
    }
    glow(ctx, tx, ty, 150 * charge, '255,220,140', 0.5 * charge);
  } else {
    const d = lt - release;
    lightTrail(ctx, tx + d * 3600, ty, 500, 9, 1, T);
    glow(ctx, tx, ty, 360, '255,244,210', Math.max(0, 1 - d * 3));
  }
}

function shotFlight(ctx, lt, W, H, T) {
  const k = lt / 5;
  const sky = ctx.createLinearGradient(0, 0, 0, H);
  sky.addColorStop(0, '#150d18'); sky.addColorStop(0.55, '#5a2618'); sky.addColorStop(1, '#c9682a');
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, W, H);
  lanka(ctx, W * (1.25 - 0.4 * k), H * 0.84, 0.8, 0.1);
  const gr = ctx.createLinearGradient(0, H * 0.82, 0, H);
  gr.addColorStop(0, '#3a1f14'); gr.addColorStop(1, '#0c0708');
  ctx.fillStyle = gr;
  ctx.fillRect(0, H * 0.835, W, H * 0.2);
  glow(ctx, W * 0.5, H * 0.84, 500, '255,140,60', 0.25);
  // the world slides past slowly: everything else is in slow motion
  for (let i = 0; i < 9; i++) {
    const u = (((i / 9 - lt * 0.035 * (1 + (i % 3) * 0.4)) % 1) + 1) % 1;
    glow(ctx, u * (W + 600) - 300, H * (0.2 + ((i * 37) % 60) / 100), 220 + (i % 4) * 60, '28,20,24', 0.55);
  }
  for (const s of STREAKS) {
    const u = (((s.off - lt * s.speed * 0.5) % 1) + 1) % 1;
    const g = ctx.createLinearGradient(u * (W + 400) - 200, 0, u * (W + 400) - 200 + s.len, 0);
    g.addColorStop(0, `rgba(255,225,170,${s.a})`);
    g.addColorStop(1, 'rgba(255,225,170,0)');
    ctx.fillStyle = g;
    ctx.fillRect(u * (W + 400) - 200, s.y * H, s.len, 1.5);
  }
  embers(ctx, W, H, T, 90, 0.25);
  const ax = W * (0.36 + 0.27 * ease(k)), ay = H * (0.47 + 0.012 * Math.sin(lt * 1.7));
  lightTrail(ctx, ax - 250, ay, 700, 12, 0.95, T);
  rays(ctx, ax, ay, 12, 240, 0.16, T * 3);
  ctx.save();
  ctx.translate(ax, ay);
  ctx.scale(3.3, 3.3);
  arrow(ctx, 0, 0, 0, 84, 1);
  ctx.restore();
}

function shotStrike(ctx, lt, W, H, T) {
  const impact = 0.75, after = Math.max(0, lt - impact);
  const rx = W * 0.62, ry = H * 0.96, rs = 1.9;
  const cx = rx - 5 * rs, cy = ry - 150 * rs;
  const shake = Math.exp(-after * 3) * (lt > impact ? 9 : 0);
  cam(ctx, W, H, 1.04, W * 0.5 + Math.sin(T * 47) * shake, H * 0.5 + Math.cos(T * 41) * shake);
  backdrop(ctx, W, H, T, { mood: 0.4 * ease(after / 3), lankaX: 0.22, lankaS: 0.8, dim: 0.25 });
  if (lt > impact) rays(ctx, W * 0.5, -120, 14, 1100, 0.2 * ease(after / 2), T, '255,244,205', Math.PI * 0.7, Math.PI * 0.15);
  ravana(ctx, rx, ry, rs, { fall: ease((lt - 1) / 2.3), hit: lt > impact ? Math.max(0, 1 - after / 2.6) : 0 }, T);
  if (lt <= impact) {
    const ax = lerp(-260, cx, (lt / impact) ** 1.6);
    lightTrail(ctx, ax - 20, cy, 620, 10, 1, T);
    ctx.save(); ctx.translate(ax, cy); ctx.scale(2.2, 2.2); arrow(ctx, 0, 0, 0, 84, 1); ctx.restore();
  } else {
    glow(ctx, cx, cy, 520, '255,246,215', Math.exp(-after * 2.4));
    rays(ctx, cx, cy, 20, 520 * Math.min(1, after * 2.5), 0.5 * Math.exp(-after * 1.3), T * 2);
    ctx.strokeStyle = `rgba(255,236,180,${Math.max(0, 0.8 - after * 0.75)})`;
    ctx.lineWidth = 7 * Math.max(0, 1 - after * 0.8);
    if (ctx.lineWidth > 0.2) { ctx.beginPath(); ctx.arc(cx, cy, 30 + after * 560, 0, TAU); ctx.stroke(); }
  }
  const white = clamp((lt - 2.5) / 1.5) * 0.92;
  if (white > 0) { ctx.fillStyle = `rgba(255,246,220,${white})`; ctx.fillRect(-300, -300, W + 600, H + 600); }
}

function shotVictory(ctx, lt, W, H, T) {
  const mood = lerp(0.55, 1, ease(lt / 3.5));
  cam(ctx, W, H, 1.13 - 0.12 * ease(lt / 8.5), W * 0.5, H * 0.5);
  backdrop(ctx, W, H, T, { mood, lankaX: 0.72, lankaS: 1 });
  rays(ctx, W * 0.5, -140, 18, 1150, 0.2, T, '255,246,210', Math.PI * 0.76, Math.PI * 0.12);
  rama(ctx, W * 0.34, H * 0.9, 1.9, { lower: 1, aura: 0.9 }, T);
  petals(ctx, W, H, lt, clamp(lt / 2.5, 0.25, 1));
}

const SHOTS = [
  { end: 6, draw: shotWide, from: 'black' },
  { end: 11, draw: shotRama, from: 'black' },
  { end: 16, draw: shotRavana, from: 'black' },
  { end: 20.5, draw: shotDraw, from: 'black' },
  { end: 25.5, draw: shotFlight, from: 'white' },
  { end: 29.5, draw: shotStrike, from: 'black' },
  { end: DURATION, draw: shotVictory, from: 'white' },
];
const FADE = { black: '0,0,0', white: '255,246,220' };

// ---- score: drone, war drums, a rising tone as the bow is drawn, the impact, then a calm major chord with bells ----
function score(ac, out, at) {
  const live = [];
  const master = ac.createGain();
  master.gain.value = 0.68;
  master.connect(out);
  const osc = (type, freq, t0, t1) => {
    const o = ac.createOscillator();
    o.type = type; o.frequency.value = freq;
    o.start(at + t0); o.stop(at + t1);
    live.push(o);
    return o;
  };
  const env = (points) => {
    const g = ac.createGain();
    g.gain.setValueAtTime(0, at);
    for (const [tt, v] of points) g.gain.linearRampToValueAtTime(v, at + tt);
    return g;
  };
  const lowpass = (f) => { const b = ac.createBiquadFilter(); b.type = 'lowpass'; b.frequency.value = f; return b; };
  const buf = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate);
  const nd = buf.getChannelData(0);
  const nr = rng(7);
  for (let i = 0; i < nd.length; i++) nd[i] = nr() * 2 - 1;
  const noise = (t0, t1) => { const n = ac.createBufferSource(); n.buffer = buf; n.loop = true; n.start(at + t0); n.stop(at + t1); live.push(n); return n; };

  const drone = env([[2, 0.16], [16, 0.16], [20.4, 0.26], [21, 0.08], [25.5, 0.1], [26.3, 0.28], [29.5, 0.05], [31, 0]]);
  const droneLp = lowpass(260);
  for (const f of [55, 55.4, 82.5, 110]) osc('sawtooth', f, 0, 31).connect(droneLp);
  droneLp.connect(drone).connect(master);

  const drum = (tt, v, f0 = 95, f1 = 42, len = 0.35) => {
    const o = osc('sine', f0, tt, tt + len + 0.05);
    o.frequency.setValueAtTime(f0, at + tt);
    o.frequency.exponentialRampToValueAtTime(f1, at + tt + len * 0.5);
    const g = ac.createGain();
    g.gain.setValueAtTime(v, at + tt);
    g.gain.exponentialRampToValueAtTime(0.0005, at + tt + len);
    o.connect(g).connect(master);
  };
  for (let b = 0.5; b < 16; b += 1.5) { drum(b, 0.55); drum(b + 0.375, 0.22); drum(b + 0.75, 0.4); }
  for (let b = 16; b < 20.3; b += 0.375) drum(b, 0.3 + 0.35 * ((b - 16) / 4.3));
  drum(26.25, 0.95, 70, 22, 2.2);

  const riser = osc('sawtooth', 110, 16, 20.6);
  riser.frequency.setValueAtTime(110, at + 16);
  riser.frequency.exponentialRampToValueAtTime(330, at + 20.4);
  riser.connect(lowpass(900)).connect(env([[16, 0], [20.3, 0.12], [20.5, 0]])).connect(master);

  for (const [tt, f0, f1, v, len] of [[20.45, 400, 3200, 0.35, 1.1], [26.25, 2400, 200, 0.5, 1.6]]) {
    const bp = ac.createBiquadFilter();
    bp.type = 'bandpass'; bp.Q.value = 1.2;
    bp.frequency.setValueAtTime(f0, at + tt);
    bp.frequency.exponentialRampToValueAtTime(f1, at + tt + len * 0.6);
    noise(tt, tt + len + 0.1).connect(bp).connect(env([[tt, 0], [tt + 0.12, v], [tt + len, 0]])).connect(master);
  }

  const shimmer = env([[20.6, 0], [21.5, 0.05], [26, 0.07], [26.3, 0]]);
  for (const f of [880, 1318.5, 1760]) osc('sine', f, 20.5, 26.4).connect(shimmer);
  shimmer.connect(master);

  const pad = env([[28.5, 0], [31.5, 0.1], [36.5, 0.1], [DURATION, 0]]);
  const padLp = lowpass(1800);
  for (const f of [110, 220, 277.18, 329.63, 440]) osc('triangle', f, 28.5, DURATION).connect(padLp);
  padLp.connect(pad).connect(master);
  [880, 1108.73, 1318.51, 1760, 1318.51, 1108.73, 880, 1318.51, 1760].forEach((f, i) => {
    const tt = 30.5 + i * 0.75;
    const g = ac.createGain();
    g.gain.setValueAtTime(0.09, at + tt);
    g.gain.exponentialRampToValueAtTime(0.0005, at + tt + 1.4);
    osc('sine', f, tt, tt + 1.5).connect(g).connect(master);
  });

  return () => {
    for (const n of live) { try { n.stop(); } catch {} }
    master.disconnect();
  };
}
let stopScore = null;

export default {
  title: 'Rama and Ravana: the final battle',
  duration: DURATION,
  note: 'Seven shots: the battlefield before golden Lanka, Lord Rama, ten-headed Ravana, the Brahmastra drawn, the arrow in slow motion, the strike, and victory as flowers fall. Stylized and drawn in code, with a synthesized score.',

  start({ ac, out, startAt }) {
    stopScore?.();
    stopScore = score(ac, out, startAt);
  },
  stop() {
    stopScore?.();
    stopScore = null;
  },
  async renderAudio() {
    const ac = new OfflineAudioContext(1, DURATION * 48000, 48000);
    score(ac, ac.destination, 0);
    return ac.startRendering();
  },

  render(ctx, t, W, H) {
    t = clamp(t, 0, DURATION - 0.001);
    let start = 0;
    for (let i = 0; i < SHOTS.length; i++) {
      const s = SHOTS[i];
      if (t < s.end) {
        const lt = t - start, len = s.end - start;
        ctx.fillStyle = '#000';
        ctx.fillRect(0, 0, W, H);
        ctx.save();
        s.draw(ctx, lt, W, H, t);
        ctx.restore();
        const fadeIn = 1 - clamp(lt / 0.45);
        if (fadeIn > 0) { ctx.fillStyle = `rgba(${FADE[s.from]},${fadeIn})`; ctx.fillRect(0, 0, W, H); }
        const next = SHOTS[i + 1];
        const outLen = next ? 0.25 : 1.3;
        const fadeOut = clamp((lt - (len - outLen)) / outLen);
        if (fadeOut > 0) { ctx.fillStyle = `rgba(${FADE[next ? next.from : 'black']},${fadeOut})`; ctx.fillRect(0, 0, W, H); }
        break;
      }
      start = s.end;
    }
    // lens vignette and cinema bars
    const v = ctx.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 0.95);
    v.addColorStop(0, 'rgba(0,0,0,0)');
    v.addColorStop(1, 'rgba(0,0,0,0.6)');
    ctx.fillStyle = v;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#000';
    ctx.fillRect(0, 0, W, 40);
    ctx.fillRect(0, H - 40, W, 40);
  },
};
