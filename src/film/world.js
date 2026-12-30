// Places and objects shared by several scenes: Earth, the city, the Himalayas, the temple, the village,
// the seven lights and the cosmos. Scene-specific sets live in the scene files.
import { H, TAU, W, backdrop, clamp, dot, glow, lerp, mix, motes, poly, rays, rng, smoke } from './draw.js';

const R = rng(7741);
const pick = (list) => list[Math.floor(R() * list.length)];

// ---- space and Earth ----

const STARS = Array.from({ length: 420 }, () => ({
  x: R(),
  y: R(),
  s: 0.4 + R() * 1.5,
  p: R() * TAU,
  warm: R() < 0.25,
}));

export function stars(ctx, T, a = 1, { n = 300, drift = 0 } = {}) {
  if (a <= 0.01) return;
  for (let i = 0; i < Math.min(n, STARS.length); i++) {
    const st = STARS[i];
    const tw = 0.55 + 0.45 * Math.sin(T * 1.6 + st.p);
    ctx.fillStyle = st.warm ? `rgba(255,232,196,${a * tw})` : `rgba(214,228,255,${a * tw})`;
    dot(ctx, ((st.x * (W + 200) + drift * st.s * 30) % (W + 200)) - 100, st.y * H, st.s);
  }
}

// Land outlines on a unit disc centred on India: [x, y] pairs, -1..1.
const LAND = [
  // India
  [
    -0.16, -0.3, 0.02, -0.4, 0.2, -0.32, 0.3, -0.16, 0.2, -0.1, 0.16, 0.04, 0.06, 0.22, 0, 0.42, -0.06, 0.24, -0.16,
    0.06, -0.26, -0.04, -0.22, -0.18,
  ],
  // Central Asia, China, Siberia
  [
    -0.5, -0.52, -0.2, -0.62, 0.2, -0.7, 0.6, -0.62, 0.86, -0.4, 0.8, -0.2, 0.6, -0.1, 0.44, -0.2, 0.3, -0.34, 0.1,
    -0.44, -0.16, -0.36, -0.4, -0.38,
  ],
  // South-East Asia
  [0.34, -0.12, 0.48, -0.06, 0.52, 0.12, 0.44, 0.3, 0.38, 0.14, 0.32, 0.02],
  // Arabia and East Africa
  [-0.7, -0.3, -0.46, -0.3, -0.36, -0.1, -0.5, 0.04, -0.64, -0.06],
  [-0.98, -0.1, -0.74, -0.04, -0.62, 0.2, -0.7, 0.5, -0.86, 0.66, -0.98, 0.5],
  // Indonesia, Sri Lanka
  [0.46, 0.4, 0.66, 0.44, 0.78, 0.54, 0.6, 0.52],
  [0.07, 0.46, 0.11, 0.5, 0.08, 0.56, 0.04, 0.5],
];
const CITY_LIGHTS = Array.from({ length: 150 }, () => {
  const shape = LAND[Math.floor(R() * R() * LAND.length)];
  const i = Math.floor(R() * (shape.length / 2)) * 2;
  const j = Math.floor(R() * (shape.length / 2)) * 2;
  const k = R();
  const m = R() * 0.7;
  // a point between two outline points, pulled toward the middle of the landmass
  const cx = shape.reduce((s, v, n) => (n % 2 ? s : s + v), 0) / (shape.length / 2);
  const cy = shape.reduce((s, v, n) => (n % 2 ? s + v : s), 0) / (shape.length / 2);
  return { x: lerp(lerp(shape[i], shape[j], k), cx, m), y: lerp(lerp(shape[i + 1], shape[j + 1], k), cy, m), p: R() };
});

/**
 * The planet, centred on India.
 * o: dark 0..1 (smoke of Kaal covering it), lights 0..1 (golden lights of kindness), dawn 0..1
 */
export function earth(ctx, cx, cy, r, T, o = {}) {
  const q = { dark: 0, lights: 0, dawn: 0, ...o };
  glow(ctx, cx, cy, r * 1.32, q.lights > 0.3 ? '255,206,120' : '90,150,255', 0.3 + 0.3 * q.lights - 0.2 * q.dark);
  ctx.save();
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, TAU);
  ctx.clip();
  const ocean = ctx.createRadialGradient(cx - r * 0.35, cy - r * 0.35, r * 0.1, cx, cy, r * 1.05);
  ocean.addColorStop(0, mix([44, 96, 170], [70, 110, 150], q.dawn));
  ocean.addColorStop(0.7, '#12305e');
  ocean.addColorStop(1, '#050c1c');
  ctx.fillStyle = ocean;
  ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
  ctx.fillStyle = mix([58, 102, 62], [48, 54, 50], q.dark * 0.8);
  for (const shape of LAND)
    poly(
      ctx,
      shape.map((v, i) => (i % 2 ? cy + v * r : cx + v * r)),
    );
  ctx.fillStyle = mix([150, 126, 84], [60, 58, 54], q.dark * 0.8, 0.55);
  poly(
    ctx,
    [-0.14, -0.26, 0.02, -0.34, 0.16, -0.28, 0.1, -0.18, -0.08, -0.16].map((v, i) => (i % 2 ? cy + v * r : cx + v * r)),
  );
  // weather
  for (let i = 0; i < 9; i++) {
    const a = i * 2.4 + T * 0.02;
    glow(
      ctx,
      cx + Math.cos(a) * r * (0.3 + (i % 3) * 0.24),
      cy + Math.sin(a * 1.3) * r * 0.62,
      r * 0.3,
      '235,240,248',
      0.2 * (1 - q.dark),
    );
  }
  // Kaal's smoke spreading across the continents
  if (q.dark > 0.01) {
    for (let i = 0; i < 16; i++) {
      const a = i * 1.7 + T * 0.05;
      const reach = clamp(q.dark * 1.6 - (i % 5) * 0.12);
      glow(
        ctx,
        cx + Math.cos(a) * r * (0.16 + (i % 4) * 0.22),
        cy + Math.sin(a * 0.8) * r * 0.66,
        r * (0.3 + 0.2 * reach),
        '8,6,12',
        0.85 * reach,
      );
    }
  }
  // golden lights, each joined to its neighbours as humanity links up
  if (q.lights > 0.01) {
    const shown = Math.floor(CITY_LIGHTS.length * clamp(q.lights * 1.15));
    ctx.lineWidth = Math.max(0.6, r * 0.004);
    for (let i = 0; i < shown; i++) {
      const p = CITY_LIGHTS[i];
      const px = cx + p.x * r;
      const py = cy + p.y * r;
      const tw = 0.7 + 0.3 * Math.sin(T * 3 + p.p * 20);
      if (i > 2 && q.lights > 0.35) {
        const o2 = CITY_LIGHTS[(i * 7) % i];
        ctx.strokeStyle = `rgba(255,214,130,${0.28 * clamp((q.lights - 0.35) * 2.5)})`;
        ctx.beginPath();
        ctx.moveTo(px, py);
        ctx.quadraticCurveTo(
          (px + cx + o2.x * r) / 2,
          (py + cy + o2.y * r) / 2 - r * 0.06,
          cx + o2.x * r,
          cy + o2.y * r,
        );
        ctx.stroke();
      }
      glow(ctx, px, py, r * 0.05, '255,214,130', 0.8 * tw);
      ctx.fillStyle = `rgba(255,246,214,${tw})`;
      dot(ctx, px, py, Math.max(0.8, r * 0.007));
    }
  }
  // night side
  const night = ctx.createLinearGradient(cx - r, cy - r * 0.4, cx + r, cy + r * 0.5);
  night.addColorStop(0.35, 'rgba(2,4,12,0)');
  night.addColorStop(1, `rgba(2,4,12,${0.9 - 0.5 * q.dawn})`);
  ctx.fillStyle = night;
  ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
  ctx.restore();
  ctx.strokeStyle = q.lights > 0.3 ? 'rgba(255,220,150,0.5)' : 'rgba(130,180,255,0.4)';
  ctx.lineWidth = Math.max(1, r * 0.012);
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, TAU);
  ctx.stroke();
}

// ---- the futuristic city ----

const TOWERS = [0, 1, 2].map((layer) =>
  Array.from({ length: 26 - layer * 5 }, (_, i) => ({
    x: (i + R() * 0.7) / (26 - layer * 5),
    w: (40 + R() * 60) * (1 + layer * 0.5),
    h: (120 + R() * 260) * (0.7 + layer * 0.35),
    top: pick(['flat', 'spire', 'step', 'dome', 'flat']),
    lit: R(),
    sign: R() < 0.22 ? pick(['90,220,255', '255,80,160', '255,190,70']) : null,
    stack: layer < 2 && R() < 0.2,
  })),
);

/**
 * Skyline seen from above the rooftops.
 * o: mood 0 = smog blue, 1 = red (Kaal), dawn 0..1 (golden morning), power 0..1 (lights on),
 * flicker (lights failing), pan (pixels), baseY
 */
export function city(ctx, T, o = {}) {
  const q = { mood: 0, dawn: 0, power: 1, flicker: 0, pan: 0, baseY: H * 0.92, smokeAmount: 1, ...o };
  const sky = (a, b, c) => mix(mix(a, b, q.mood).match(/\d+/g).slice(0, 3).map(Number), c, q.dawn);
  backdrop(ctx, [
    [0, sky([10, 14, 26], [30, 4, 8], [70, 110, 170])],
    [0.6, sky([34, 44, 62], [96, 14, 14], [236, 180, 120])],
    [1, sky([70, 78, 88], [150, 40, 24], [255, 226, 170])],
  ]);
  glow(
    ctx,
    W * 0.5,
    q.baseY - 120,
    560,
    q.dawn > 0.4 ? '255,220,150' : q.mood > 0.5 ? '255,60,30' : '120,140,170',
    0.3 + 0.3 * q.dawn,
  );
  TOWERS.forEach((towers, layer) => {
    const depth = (layer + 1) / 3;
    const span = W + 400;
    const body = sky(
      [22 + layer * 10, 28 + layer * 10, 42 + layer * 10].map((v) => v * (1.5 - depth * 0.8)),
      [30, 8, 10],
      [90 - layer * 22, 80 - layer * 22, 84 - layer * 20],
    );
    for (const tw of towers) {
      const x = ((((tw.x * span - q.pan * depth) % span) + span) % span) - 200;
      const base = q.baseY + layer * 26;
      const h = tw.h;
      ctx.fillStyle = body;
      ctx.fillRect(x, base - h, tw.w, h + 200);
      if (tw.top === 'spire')
        poly(ctx, [x + tw.w * 0.35, base - h, x + tw.w * 0.5, base - h - 70, x + tw.w * 0.65, base - h]);
      else if (tw.top === 'step') ctx.fillRect(x + tw.w * 0.2, base - h - 26, tw.w * 0.6, 26);
      else if (tw.top === 'dome') {
        ctx.beginPath();
        ctx.arc(x + tw.w / 2, base - h, tw.w * 0.42, Math.PI, 0);
        ctx.fill();
        ctx.fillRect(x + tw.w / 2 - 1.5, base - h - tw.w * 0.42 - 22, 3, 22);
      }
      // windows
      const on =
        q.power * (q.flicker ? (Math.sin(T * (9 + tw.lit * 20) + tw.lit * 40) > q.flicker * 1.6 - 0.9 ? 1 : 0.1) : 1);
      if (on > 0.05 && layer > 0) {
        ctx.fillStyle =
          q.mood > 0.5
            ? `rgba(255,90,60,${0.55 * on})`
            : tw.lit > 0.5
              ? `rgba(255,214,140,${0.6 * on})`
              : `rgba(140,210,255,${0.55 * on})`;
        const cols = Math.max(2, Math.floor(tw.w / 16));
        for (let c = 0; c < cols; c++) {
          for (let rIdx = 0; rIdx < Math.floor(h / 24); rIdx++) {
            if ((Math.sin(c * 12.9 + rIdx * 78.2 + tw.lit * 300) * 43758.5) % 1 > 0.25) continue;
            ctx.fillRect(x + 6 + c * ((tw.w - 12) / cols), base - h + 12 + rIdx * 24, 7, 10);
          }
        }
      }
      if (tw.sign && layer === 2 && q.power > 0.2) {
        const flick = q.flicker ? (Math.sin(T * 17 + tw.lit * 9) > 0 ? 1 : 0.15) : 1;
        ctx.fillStyle = `rgba(${q.mood > 0.5 ? '10,6,8' : tw.sign},${0.75 * q.power * flick})`;
        ctx.fillRect(x + 8, base - h + 30, tw.w - 16, 54);
        if (q.mood <= 0.5) glow(ctx, x + tw.w / 2, base - h + 57, 90, tw.sign, 0.28 * q.power * flick);
      }
      if (tw.stack && q.smokeAmount > 0) {
        ctx.fillStyle = body;
        ctx.fillRect(x + tw.w * 0.4, base - h - 60, tw.w * 0.22, 60);
        smoke(ctx, x + tw.w * 0.5, base - h - 60, T, {
          height: 300,
          width: 1 + layer * 0.5,
          a: 0.75 * q.smokeAmount,
          seed: tw.lit * 9,
          color: q.mood > 0.5 ? '10,4,6' : '34,32,38',
        });
      }
    }
    // haze between layers
    ctx.fillStyle = sky([60, 68, 82], [110, 20, 16], [255, 214, 150]).replace(',1)', `,${0.16 - q.dawn * 0.06})`);
    ctx.fillRect(-500, 0, W + 1000, H + 500);
  });
  // air traffic: small lights crossing between the towers, each leaving a short trail
  for (let i = 0; i < 16; i++) {
    const r = Math.abs(Math.sin(i * 17.31) * 9973.7) % 1;
    const dir = i % 2 ? 1 : -1;
    const span = W + 300;
    const x = ((((r * span * 3 + dir * T * (46 + r * 70)) % span) + span) % span) - 150;
    const y = 70 + ((i * 97) % 300);
    const colour = q.mood > 0.5 ? '255,90,60' : i % 3 ? '160,220,255' : '255,214,150';
    const blink = 0.6 + 0.4 * Math.sin(T * 6 + i);
    const trail = ctx.createLinearGradient(x, y, x - dir * 46, y);
    trail.addColorStop(0, `rgba(${colour},${0.5 * q.power})`);
    trail.addColorStop(1, `rgba(${colour},0)`);
    ctx.fillStyle = trail;
    ctx.fillRect(Math.min(x, x - dir * 46), y - 1, 46, 2);
    glow(ctx, x, y, 9, colour, 0.8 * blink * q.power);
  }
}

/** A loose flock crossing the sky, wings beating. */
export function birds(ctx, T, { n = 7, y = H * 0.2, colour = '40,30,30', speed = 40, a = 1 } = {}) {
  ctx.strokeStyle = `rgba(${colour},${a})`;
  ctx.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const r = Math.abs(Math.sin(i * 23.7) * 7919.3) % 1;
    const span = W + 240;
    const x = ((((r * span + T * speed * (0.8 + r * 0.5)) % span) + span) % span) - 120;
    const by = y + ((i * 53) % 110) + Math.sin(T * 0.9 + i) * 10;
    const size = 9 + r * 8;
    const flap = Math.sin(T * (7 + r * 3) + i * 2) * size * 0.7;
    ctx.lineWidth = 1.5 + r * 1.5;
    ctx.beginPath();
    ctx.moveTo(x - size, by - flap);
    ctx.quadraticCurveTo(x - size * 0.4, by - flap * 0.2 - 2, x, by);
    ctx.quadraticCurveTo(x + size * 0.4, by - flap * 0.2 - 2, x + size, by - flap);
    ctx.stroke();
  }
}

/**
 * Street level, looking down an avenue toward a giant screen.
 * o: mood 0..1 (red), power 0..1, flicker, dawn 0..1, screen(ctx, x, y, w, h) draws the screen's picture
 */
export function street(ctx, T, o = {}) {
  const q = { mood: 0, power: 1, flicker: 0, dawn: 0, screen: null, ...o };
  const tone = (a, b, c) => mix(mix(a, b, q.mood).match(/\d+/g).slice(0, 3).map(Number), c, q.dawn);
  backdrop(ctx, [
    [0, tone([8, 12, 22], [40, 4, 8], [90, 130, 190])],
    [0.62, tone([40, 50, 68], [120, 22, 16], [250, 200, 140])],
    [1, tone([14, 16, 22], [30, 6, 8], [80, 66, 56])],
  ]);
  const vx = W / 2;
  const vy = H * 0.5;
  // far skyline
  ctx.fillStyle = tone([20, 26, 40], [40, 8, 10], [120, 104, 110]);
  for (let i = 0; i < 16; i++) {
    const hgt = 60 + ((i * 73) % 140);
    ctx.fillRect(vx - 330 + i * 42, vy + 40 - hgt, 36, hgt + 40);
  }
  // the screen building
  const sw = 330;
  const sh = 190;
  const sx = vx - sw / 2;
  const sy = vy - 160;
  ctx.fillStyle = tone([12, 16, 26], [22, 4, 6], [70, 60, 66]);
  ctx.fillRect(sx - 26, sy - 20, sw + 52, sh + 280);
  const flick = q.flicker ? (Math.sin(T * 23) * Math.sin(T * 7.3) > q.flicker - 1.1 ? 1 : 0.2) : 1;
  ctx.save();
  ctx.beginPath();
  ctx.rect(sx, sy, sw, sh);
  ctx.clip();
  ctx.fillStyle = q.power > 0.1 ? tone([30, 60, 90], [20, 2, 4], [40, 50, 70]) : '#040406';
  ctx.fillRect(sx, sy, sw, sh);
  if (q.screen) q.screen(ctx, sx, sy, sw, sh);
  ctx.restore();
  glow(
    ctx,
    vx,
    sy + sh / 2,
    380,
    q.mood > 0.5 ? '255,40,24' : q.dawn > 0.4 ? '255,214,140' : '120,190,255',
    0.3 * q.power * flick,
  );
  // avenue walls in perspective
  for (const side of [-1, 1]) {
    for (let i = 0; i < 4; i++) {
      const near = 1 - i / 4;
      const x0 = vx + side * (240 + near * 520);
      const x1 = vx + side * (240 + (near - 0.25) * 520);
      const top0 = vy - 300 - near * 330;
      const top1 = vy - 300 - (near - 0.25) * 330;
      ctx.fillStyle = tone(
        [14 + i * 5, 18 + i * 5, 30 + i * 6],
        [26 + i * 6, 5, 7],
        [86 + i * 10, 74 + i * 9, 78 + i * 8],
      );
      poly(ctx, [x0, top0, x1, top1, x1, H * 0.7 + (near - 0.25) * 150, x0, H * 0.7 + near * 150]);
      const lit = q.power * (q.flicker ? (Math.sin(T * (11 + i * 5) + side * 3) > q.flicker * 1.5 - 0.8 ? 1 : 0.1) : 1);
      const sign = ['90,220,255', '255,80,160', '255,190,70', '120,255,180'][(i + (side > 0 ? 2 : 0)) % 4];
      ctx.fillStyle = `rgba(${q.mood > 0.5 ? '255,60,40' : sign},${0.75 * lit})`;
      const mx = (x0 + x1) / 2;
      ctx.fillRect(Math.min(mx, mx - side * 40 * near), vy - 130 - near * 150, 46 * near + 12, 70 * near + 20);
      glow(ctx, mx, vy - 100 - near * 110, 130 * near + 40, q.mood > 0.5 ? '255,60,40' : sign, 0.22 * lit);
    }
  }
  // road with a wet shine
  const road = ctx.createLinearGradient(0, H * 0.62, 0, H);
  road.addColorStop(0, tone([26, 30, 42], [50, 10, 10], [130, 110, 100]));
  road.addColorStop(1, tone([6, 8, 12], [14, 3, 4], [50, 42, 40]));
  ctx.fillStyle = road;
  poly(ctx, [vx - 250, H * 0.64, vx + 250, H * 0.64, W + 500, H + 300, -500, H + 300]);
  glow(
    ctx,
    vx,
    H * 0.84,
    300,
    q.mood > 0.5 ? '255,40,24' : q.dawn > 0.4 ? '255,214,140' : '120,190,255',
    0.14 * q.power * flick,
  );
}

// ---- water ----

const FLOAT = Array.from({ length: 46 }, () => ({
  x: R(),
  y: R(),
  s: 0.6 + R() * 0.9,
  kind: Math.floor(R() * 3),
  p: R() * TAU,
  rot: R() * 3,
}));

/**
 * A stretch of river filling the box [y0, y1]. dirty 1 = polluted with floating waste, 0 = clean.
 */
export function river(ctx, T, { y0 = H * 0.5, y1 = H, dirty = 1, flow = 1, sparkle = 0 } = {}) {
  const g = ctx.createLinearGradient(0, y0, 0, y1);
  g.addColorStop(0, mix([70, 150, 190], [70, 76, 58], dirty));
  g.addColorStop(1, mix([24, 70, 120], [28, 30, 24], dirty));
  ctx.fillStyle = g;
  ctx.fillRect(-500, y0, W + 1000, y1 - y0 + 400);
  const h = y1 - y0;
  for (let i = 0; i < 26; i++) {
    const depth = (i + 0.5) / 26;
    const y = y0 + depth * depth * h;
    const x = ((((i * 211 + T * 36 * flow * (0.4 + depth)) % (W + 400)) + W + 400) % (W + 400)) - 200;
    ctx.strokeStyle = `rgba(${dirty > 0.5 ? '150,150,120' : '220,240,255'},${0.1 + 0.2 * depth})`;
    ctx.lineWidth = 1 + depth * 2.5;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.quadraticCurveTo(x + 60 * depth + 20, y - 4 * depth, x + 130 * depth + 40, y);
    ctx.stroke();
  }
  if (dirty > 0.05) {
    const n = Math.floor(FLOAT.length * dirty);
    for (let i = 0; i < n; i++) {
      const f = FLOAT[i];
      const depth = 0.15 + f.y * 0.85;
      const x = ((((f.x * (W + 300) + T * 22 * flow * depth) % (W + 300)) + W + 300) % (W + 300)) - 150;
      const y = y0 + depth * depth * h + Math.sin(T * 1.6 + f.p) * 3 * depth;
      const s = f.s * (0.5 + depth * 1.6);
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(f.rot + Math.sin(T * 0.8 + f.p) * 0.15);
      if (f.kind === 0) {
        ctx.fillStyle = 'rgba(200,220,235,0.7)'; // plastic bottle
        ctx.fillRect(-12 * s, -4 * s, 24 * s, 8 * s);
        ctx.fillStyle = 'rgba(60,110,170,0.8)';
        ctx.fillRect(10 * s, -2.5 * s, 5 * s, 5 * s);
      } else if (f.kind === 1) {
        ctx.fillStyle = 'rgba(230,230,224,0.55)'; // bag
        dot(ctx, 0, 0, 13 * s, 7 * s);
      } else {
        ctx.fillStyle = 'rgba(90,60,40,0.7)'; // scum
        dot(ctx, 0, 0, 18 * s, 4 * s);
      }
      ctx.restore();
    }
    ctx.fillStyle = `rgba(40,36,20,${0.22 * dirty})`;
    ctx.fillRect(-500, y0, W + 1000, h + 400);
  }
  if (sparkle > 0)
    motes(ctx, T, {
      n: 50,
      color: '255,250,220',
      size: 2.2,
      speed: 0.4,
      dir: 1,
      sway: 5,
      box: [0, y0, W, h],
      a: sparkle,
      seed: 5,
    });
}

// ---- the Himalayas ----

const RANGES = [0, 1, 2].map(() =>
  Array.from({ length: 40 }, (_, i) => ({
    x: i / 39,
    y: R() * (0.5 + (i % 5 === 0 ? 0.5 : 0)) + (i % 7 === 3 ? 0.35 : 0),
  })),
);

/** o: storm 0..1, flash 0..1 (lightning), dawn 0..1, pan, snowfall 0..1, horizon (y of the nearest ridge base) */
export function himalaya(ctx, T, o = {}) {
  const q = { storm: 0, flash: 0, dawn: 0, pan: 0, snowfall: 0, horizon: H * 0.82, ...o };
  backdrop(ctx, [
    [0, mix(mix([36, 54, 96], [12, 14, 26], q.storm).match(/\d+/g).slice(0, 3).map(Number), [90, 130, 190], q.dawn)],
    [
      0.7,
      mix(mix([150, 170, 200], [44, 48, 66], q.storm).match(/\d+/g).slice(0, 3).map(Number), [250, 196, 140], q.dawn),
    ],
    [1, mix([200, 206, 216], [60, 62, 76], q.storm)],
  ]);
  if (q.flash > 0.01) {
    glow(ctx, W * 0.62, H * 0.2, 700, '220,230,255', 0.75 * q.flash);
    ctx.strokeStyle = `rgba(240,244,255,${q.flash})`;
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(W * 0.64, -10);
    for (const [dx, dy] of [
      [-30, 70],
      [14, 130],
      [-40, 200],
      [-6, 250],
      [-50, 330],
    ])
      ctx.lineTo(W * 0.64 + dx, dy);
    ctx.stroke();
  }
  RANGES.forEach((pts, layer) => {
    const depth = (layer + 1) / 3;
    const base = q.horizon - (2 - layer) * 70;
    const height = 330 - layer * 50;
    const span = W + 600;
    const off = q.pan * depth;
    const xy = pts.map((p) => [p.x * span - 300 - off, base - 60 - p.y * height]);
    const rock = mix(
      mix(
        [120 - layer * 34, 132 - layer * 36, 160 - layer * 36],
        [40 - layer * 8, 42 - layer * 8, 58 - layer * 10],
        q.storm,
      )
        .match(/\d+/g)
        .slice(0, 3)
        .map(Number),
      [150 - layer * 40, 120 - layer * 32, 130 - layer * 30],
      q.dawn,
    );
    ctx.fillStyle = rock;
    ctx.beginPath();
    ctx.moveTo(-600, H + 400);
    for (const [px, py] of xy) ctx.lineTo(px, py);
    ctx.lineTo(W + 600, H + 400);
    ctx.fill();
    // snow caps on every peak
    ctx.fillStyle = mix(
      mix([244, 248, 255], [130, 136, 160], q.storm).match(/\d+/g).slice(0, 3).map(Number),
      [255, 226, 200],
      q.dawn,
      0.92 - layer * 0.12,
    );
    for (let i = 1; i < xy.length - 1; i++) {
      const [px, py] = xy[i];
      if (py > xy[i - 1][1] || py > xy[i + 1][1]) continue;
      const drop = Math.min(70, (base - py) * 0.3);
      poly(ctx, [
        px,
        py,
        lerp(px, xy[i + 1][0], 0.55),
        py + drop,
        px + 8,
        py + drop * 0.6,
        px - 6,
        py + drop * 0.9,
        lerp(px, xy[i - 1][0], 0.55),
        py + drop,
      ]);
    }
    glow(ctx, W / 2, base, 900, q.storm > 0.5 ? '60,64,84' : '220,228,240', 0.16);
  });
  if (q.snowfall > 0)
    motes(ctx, T, {
      n: Math.floor(160 * q.snowfall),
      color: '245,248,255',
      size: 2.6,
      speed: 0.16,
      dir: 1,
      sway: 60,
      a: 0.9,
      twinkle: false,
      seed: 3,
    });
}

// ---- the seven lights ----

export const LIGHTS = [
  { name: 'Satya', meaning: 'Truth', color: '255,206,90' },
  { name: 'Karuna', meaning: 'Compassion', color: '255,150,170' },
  { name: 'Sahas', meaning: 'Courage', color: '255,120,50' },
  { name: 'Gyaan', meaning: 'Wisdom', color: '110,170,255' },
  { name: 'Seva', meaning: 'Service', color: '255,224,140' },
  { name: 'Prakriti', meaning: 'Nature', color: '120,220,120' },
  { name: 'Dharma', meaning: 'Righteousness', color: '240,244,255' },
];

/** The picture inside each light: sun, lotus, flame, eye, hands, tree, wheel. Drawn with the current stroke/fill. */
function lightIcon(ctx, i, r, T) {
  ctx.lineWidth = Math.max(1.2, r * 0.09);
  ctx.lineCap = 'round';
  if (i === 0) {
    dot(ctx, 0, 0, r * 0.34);
    for (let k = 0; k < 12; k++) {
      const a = (k / 12) * TAU + T * 0.3;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * r * 0.48, Math.sin(a) * r * 0.48);
      ctx.lineTo(Math.cos(a) * r * (k % 2 ? 0.68 : 0.8), Math.sin(a) * r * (k % 2 ? 0.68 : 0.8));
      ctx.stroke();
    }
  } else if (i === 1) {
    for (const [a, len] of [
      [-1.2, 0.62],
      [-0.6, 0.76],
      [0, 0.84],
      [0.6, 0.76],
      [1.2, 0.62],
    ]) {
      ctx.save();
      ctx.rotate(a);
      dot(ctx, 0, -r * len * 0.5 + r * 0.2, r * 0.17, r * len * 0.5);
      ctx.restore();
    }
    ctx.beginPath();
    ctx.moveTo(-r * 0.6, r * 0.42);
    ctx.quadraticCurveTo(0, r * 0.62, r * 0.6, r * 0.42);
    ctx.stroke();
  } else if (i === 2) {
    const f = Math.sin(T * 9) * r * 0.05;
    ctx.beginPath();
    ctx.moveTo(0, r * 0.62);
    ctx.bezierCurveTo(-r * 0.62, r * 0.3, -r * 0.24, -r * 0.2, f, -r * 0.78);
    ctx.bezierCurveTo(r * 0.3, -r * 0.2, r * 0.62, r * 0.3, 0, r * 0.62);
    ctx.fill();
  } else if (i === 3) {
    ctx.beginPath();
    ctx.moveTo(-r * 0.78, 0);
    ctx.quadraticCurveTo(0, -r * 0.6, r * 0.78, 0);
    ctx.quadraticCurveTo(0, r * 0.6, -r * 0.78, 0);
    ctx.stroke();
    dot(ctx, 0, 0, r * 0.24);
  } else if (i === 4) {
    for (const side of [-1, 1]) {
      ctx.beginPath();
      ctx.moveTo(side * r * 0.08, r * 0.6);
      ctx.quadraticCurveTo(side * r * 0.7, r * 0.3, side * r * 0.5, -r * 0.3);
      ctx.quadraticCurveTo(side * r * 0.3, -r * 0.5, side * r * 0.16, -r * 0.1);
      ctx.stroke();
    }
    dot(ctx, 0, -r * 0.36, r * 0.13);
  } else if (i === 5) {
    ctx.beginPath();
    ctx.moveTo(0, r * 0.72);
    ctx.lineTo(0, -r * 0.05);
    ctx.stroke();
    dot(ctx, 0, -r * 0.32, r * 0.44, r * 0.4);
    dot(ctx, -r * 0.34, -r * 0.06, r * 0.26);
    dot(ctx, r * 0.34, -r * 0.06, r * 0.26);
  } else {
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.7, 0, TAU);
    ctx.stroke();
    for (let k = 0; k < 8; k++) {
      const a = (k / 8) * TAU + T * 0.4;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(Math.cos(a) * r * 0.7, Math.sin(a) * r * 0.7);
      ctx.stroke();
    }
    dot(ctx, 0, 0, r * 0.14);
  }
}

/** A glowing orb carrying light number i. `a` fades it in. */
export function lightOrb(ctx, i, x, y, r, a, T) {
  if (a <= 0.01) return;
  const { color } = LIGHTS[i];
  const pulse = 1 + 0.07 * Math.sin(T * 2.4 + i);
  glow(ctx, x, y, r * 3.4 * pulse, color, 0.42 * a);
  glow(ctx, x, y, r * 1.5 * pulse, '255,250,236', 0.5 * a);
  ctx.save();
  ctx.translate(x, y);
  ctx.globalAlpha = a;
  ctx.fillStyle = `rgba(${color},0.3)`;
  dot(ctx, 0, 0, r);
  ctx.strokeStyle = `rgba(${color},0.95)`;
  ctx.lineWidth = Math.max(1.2, r * 0.07);
  ctx.beginPath();
  ctx.arc(0, 0, r, 0, TAU);
  ctx.stroke();
  ctx.fillStyle = ctx.strokeStyle = 'rgba(255,252,240,0.96)';
  lightIcon(ctx, i, r * 0.82, T);
  ctx.restore();
}

/** A circular symbol carved in stone. lit 0..1 fills it with the light's colour. */
export function symbolDisc(ctx, i, x, y, r, lit, T) {
  ctx.save();
  ctx.translate(x, y);
  ctx.fillStyle = '#2e2a26';
  dot(ctx, 0, 0, r * 1.14);
  ctx.fillStyle = '#463f37';
  dot(ctx, 0, 0, r);
  ctx.fillStyle = ctx.strokeStyle = '#1e1b18';
  lightIcon(ctx, i, r * 0.8, 0);
  if (lit > 0.01) {
    const { color } = LIGHTS[i];
    glow(ctx, 0, 0, r * 3, color, 0.45 * lit);
    ctx.globalAlpha = lit;
    ctx.fillStyle = `rgba(${color},0.25)`;
    dot(ctx, 0, 0, r);
    ctx.fillStyle = ctx.strokeStyle = `rgba(255,248,226,0.98)`;
    lightIcon(ctx, i, r * 0.8, T);
  }
  ctx.restore();
}

/** The film's emblem: a lamp flame in a ring with seven points around it. On the pendant, the palm, the door. */
export function emblem(ctx, x, y, r, lit, T, stone = '#6b6358') {
  ctx.save();
  ctx.translate(x, y);
  const color = lit > 0.02 ? `rgba(255,${Math.round(190 + 50 * lit)},${Math.round(90 + 90 * lit)},1)` : stone;
  if (lit > 0.02) {
    glow(ctx, 0, 0, r * 3.2, '255,200,100', 0.5 * lit * (0.85 + 0.15 * Math.sin(T * 4)));
    glow(ctx, 0, 0, r * 1.3, '255,244,210', 0.5 * lit);
  }
  ctx.strokeStyle = ctx.fillStyle = color;
  ctx.lineWidth = Math.max(1, r * 0.08);
  ctx.beginPath();
  ctx.arc(0, 0, r, 0, TAU);
  ctx.stroke();
  for (let k = 0; k < 7; k++) {
    const a = (k / 7) * TAU - Math.PI / 2;
    dot(ctx, Math.cos(a) * r * 0.78, Math.sin(a) * r * 0.78, r * 0.07);
  }
  ctx.beginPath();
  ctx.moveTo(0, r * 0.4);
  ctx.bezierCurveTo(-r * 0.42, r * 0.16, -r * 0.14, -r * 0.2, 0, -r * 0.56);
  ctx.bezierCurveTo(r * 0.14, -r * 0.2, r * 0.42, r * 0.16, 0, r * 0.4);
  ctx.fill();
  ctx.beginPath();
  ctx.moveTo(-r * 0.4, r * 0.5);
  ctx.quadraticCurveTo(0, r * 0.7, r * 0.4, r * 0.5);
  ctx.stroke();
  ctx.restore();
}

/** A golden mandala. `squash` < 1 lays it on the floor in perspective. */
export function mandala(ctx, cx, cy, r, T, a = 1, squash = 1) {
  if (a <= 0.01) return;
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(1, squash);
  glow(ctx, 0, 0, r * 1.5, '255,200,100', 0.3 * a);
  ctx.strokeStyle = `rgba(255,214,130,${0.9 * a})`;
  ctx.fillStyle = `rgba(255,236,180,${0.9 * a})`;
  for (const [k, ring] of [1, 0.78, 0.54, 0.3].entries()) {
    ctx.lineWidth = k === 0 ? 3 : 1.8;
    ctx.beginPath();
    ctx.arc(0, 0, r * ring, 0, TAU);
    ctx.stroke();
    const n = [28, 14, 7, 7][k];
    const spin = T * (k % 2 ? -0.12 : 0.09);
    for (let i = 0; i < n; i++) {
      const ang = (i / n) * TAU + spin;
      const inner = r * (ring - (k === 0 ? 0.11 : 0.12));
      ctx.beginPath();
      ctx.moveTo(Math.cos(ang - (0.5 / n) * TAU) * inner, Math.sin(ang - (0.5 / n) * TAU) * inner);
      ctx.quadraticCurveTo(
        Math.cos(ang) * r * (ring + 0.05),
        Math.sin(ang) * r * (ring + 0.05),
        Math.cos(ang + (0.5 / n) * TAU) * inner,
        Math.sin(ang + (0.5 / n) * TAU) * inner,
      );
      ctx.stroke();
      if (k === 2) dot(ctx, Math.cos(ang) * r * 0.66, Math.sin(ang) * r * 0.66, r * 0.022);
    }
  }
  ctx.restore();
}

// ---- the ancient temple ----

/**
 * The great hall, looking toward the sealed door.
 * o: awake 0..1 (golden lines running over the carvings), door 0..1 (opening), lit (how many of the seven
 * symbols above the door glow, fractional; with `only: i` just that one glows, by `lit` 0..1),
 * dolly (camera moving forward, 0..1), warm 0..1 (overall light)
 */
export function templeHall(ctx, T, o = {}) {
  const q = { awake: 0, door: 0, lit: 0, dolly: 0, warm: 0.25, ...o };
  const vx = W / 2;
  const vy = H * 0.47;
  backdrop(ctx, [
    [0, '#060508'],
    [0.5, mix([20, 16, 16], [58, 40, 22], q.warm)],
    [1, mix([10, 8, 9], [34, 24, 14], q.warm)],
  ]);
  const zoom = 1 + q.dolly * 0.35;
  ctx.save();
  ctx.translate(vx, vy);
  ctx.scale(zoom, zoom);
  ctx.translate(-vx, -vy);

  // back wall and the door
  const ww = 250;
  const wh = 290;
  ctx.fillStyle = mix([34, 29, 27], [72, 54, 34], q.warm);
  ctx.fillRect(vx - ww, vy - wh * 0.62, ww * 2, wh);
  const dw = 104;
  const dh = 196;
  const dy = vy - 66;
  if (q.door > 0.01) {
    glow(ctx, vx, dy + dh / 2, 420, '255,220,150', 0.55 * q.door);
    ctx.fillStyle = `rgba(255,240,200,${q.door})`;
    ctx.fillRect(vx - dw, dy, dw * 2, dh);
    rays(ctx, vx, dy + dh * 0.45, 12, 520, 0.2 * q.door, T, '255,230,170', Math.PI, 0);
  }
  for (const side of [-1, 1]) {
    const slide = q.door * dw * 0.94;
    ctx.fillStyle = '#4a4138';
    ctx.fillRect(side > 0 ? vx + slide : vx - dw - slide, dy, dw, dh);
    ctx.strokeStyle =
      q.awake > 0
        ? `rgba(255,${200 + 30 * q.awake},${120 + 60 * q.awake},${0.3 + 0.7 * q.awake})`
        : 'rgba(20,17,15,0.9)';
    ctx.lineWidth = 2;
    for (let i = 1; i < 4; i++) {
      const x = (side > 0 ? vx + slide : vx - dw - slide) + (dw / 4) * i;
      ctx.beginPath();
      ctx.moveTo(x, dy + 12);
      ctx.lineTo(x, dy + dh - 12);
      ctx.stroke();
    }
  }
  // lintel and the arc of seven symbols
  ctx.fillStyle = '#3a332d';
  ctx.fillRect(vx - dw - 22, dy - 20, (dw + 22) * 2, 20);
  for (let i = 0; i < 7; i++) {
    const a = Math.PI * (1.12 + (i / 6) * 0.76);
    symbolDisc(
      ctx,
      i,
      vx + Math.cos(a) * 196,
      dy + 96 + Math.sin(a) * 178,
      19,
      q.only === undefined ? clamp(q.lit - i) : i === q.only ? q.lit : 0,
      T,
    );
  }
  if (q.door < 0.6) emblem(ctx, vx, dy + dh * 0.5, 22, q.awake, T, '#2a2622');

  // floor
  const floor = ctx.createLinearGradient(0, vy + wh * 0.38, 0, H);
  floor.addColorStop(0, mix([40, 34, 30], [96, 70, 40], q.warm));
  floor.addColorStop(1, mix([14, 12, 11], [40, 28, 18], q.warm));
  ctx.fillStyle = floor;
  poly(ctx, [vx - ww, vy + wh * 0.38, vx + ww, vy + wh * 0.38, W + 700, H + 500, -700, H + 500]);
  ctx.strokeStyle = 'rgba(0,0,0,0.3)';
  ctx.lineWidth = 2;
  for (let i = -5; i <= 5; i++) {
    ctx.beginPath();
    ctx.moveTo(vx + i * 50, vy + wh * 0.38);
    ctx.lineTo(vx + i * 330, H + 300);
    ctx.stroke();
  }
  for (let i = 1; i < 6; i++) {
    const y = vy + wh * 0.38 + (i * i * (H - vy)) / 26;
    ctx.beginPath();
    ctx.moveTo(-700, y);
    ctx.lineTo(W + 700, y);
    ctx.stroke();
  }
  if (q.door > 0.2) glow(ctx, vx, vy + 190, 360, '255,220,150', 0.3 * q.door);

  // pillars, far to near, with carvings that wake up
  for (let i = 4; i >= 0; i--) {
    const near = 1 / (0.42 + i * 0.36);
    for (const side of [-1, 1]) {
      const x = vx + side * 250 * near * 1.25;
      const w = 34 * near;
      const top = vy - 300 * near;
      const bottom = vy + 106 * near;
      const stone = ctx.createLinearGradient(x - w, 0, x + w, 0);
      stone.addColorStop(0, mix([20, 17, 16], [50, 36, 22], q.warm));
      stone.addColorStop(0.5, mix([56, 49, 44], [126, 96, 60], q.warm));
      stone.addColorStop(1, mix([16, 14, 13], [40, 28, 18], q.warm));
      ctx.fillStyle = stone;
      ctx.fillRect(x - w, top, w * 2, bottom - top);
      ctx.fillRect(x - w * 1.35, bottom - 16 * near, w * 2.7, 16 * near);
      ctx.fillRect(x - w * 1.35, top, w * 2.7, 18 * near);
      const wake = clamp(q.awake * 6 - (4 - i));
      ctx.strokeStyle = wake > 0 ? `rgba(255,214,130,${0.85 * wake})` : 'rgba(0,0,0,0.35)';
      ctx.lineWidth = Math.max(1, 2 * near);
      for (let band = 1; band < 5; band++) {
        const y = lerp(top, bottom, band / 5);
        ctx.beginPath();
        ctx.moveTo(x - w * 0.8, y);
        ctx.lineTo(x - w * 0.3, y - 9 * near);
        ctx.lineTo(x + w * 0.3, y + 9 * near);
        ctx.lineTo(x + w * 0.8, y);
        ctx.stroke();
      }
      if (wake > 0) glow(ctx, x, (top + bottom) / 2, 150 * near, '255,200,100', 0.16 * wake);
    }
  }
  ctx.restore();
  motes(ctx, T, {
    n: 50,
    color: q.awake > 0.3 ? '255,220,150' : '200,190,170',
    size: 2,
    speed: 0.025,
    a: 0.5 + 0.4 * q.awake,
    seed: 2,
  });
}

// ---- the village ----

const HUTS = [
  { x: 0.1, y: 0.02, s: 1.05 },
  { x: 0.3, y: -0.03, s: 0.85 },
  { x: 0.7, y: -0.02, s: 0.9 },
  { x: 0.9, y: 0.03, s: 1.1 },
];
const TREES = Array.from({ length: 9 }, (_, i) => ({
  x: (i + R() * 0.6) / 9,
  s: 0.7 + R() * 0.6,
  p: R() * TAU,
  near: R(),
}));

export function tree(ctx, x, y, s, green, T, p = 0) {
  ctx.strokeStyle = '#3a2a1c';
  ctx.lineWidth = 9 * s;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.quadraticCurveTo(x + 4 * s, y - 50 * s, x - 2 * s, y - 92 * s);
  ctx.stroke();
  ctx.lineWidth = 4 * s;
  for (const [dx, dy] of [
    [-34, -30],
    [30, -34],
    [-16, -52],
    [18, -56],
  ]) {
    ctx.beginPath();
    ctx.moveTo(x, y - 76 * s);
    ctx.lineTo(x + dx * s, y + (dy - 92) * s);
    ctx.stroke();
  }
  if (green > 0.02) {
    const sway = Math.sin(T * 1.3 + p) * 3 * s;
    ctx.fillStyle = mix([88, 110, 60], [70, 150, 70], green, clamp(green * 1.5));
    for (const [dx, dy, r] of [
      [0, -128, 40],
      [-34, -112, 30],
      [34, -116, 32],
      [-12, -150, 26],
      [18, -148, 24],
    ]) {
      dot(ctx, x + dx * s * green + sway, y + dy * s, r * s * (0.4 + 0.6 * green));
    }
  }
}

/**
 * o: green 0..1 (dry → alive), water 0..1 (poisoned river → clean), sunset 0..1, pan
 * The river runs across the foreground from riverY down.
 */
export function village(ctx, T, o = {}) {
  const q = { green: 0, water: 0, sunset: 0, pan: 0, riverY: H * 0.8, ...o };
  const hz = H * 0.52;
  backdrop(
    ctx,
    [
      [
        0,
        mix(
          mix([150, 150, 140], [110, 170, 220], q.green).match(/\d+/g).slice(0, 3).map(Number),
          [80, 70, 120],
          q.sunset,
        ),
      ],
      [
        0.5,
        mix(
          mix([206, 190, 160], [200, 226, 240], q.green).match(/\d+/g).slice(0, 3).map(Number),
          [255, 170, 110],
          q.sunset,
        ),
      ],
      [1, '#d8c9a8'],
    ],
    0,
    hz,
  );
  glow(ctx, W * 0.72 - q.pan * 0.05, hz - 60 + q.sunset * 40, 300, q.sunset > 0.4 ? '255,190,120' : '255,244,214', 0.6);
  // far hills
  ctx.fillStyle = mix([150, 140, 116], [110, 150, 110], q.green);
  ctx.beginPath();
  ctx.moveTo(-500, hz + 6);
  for (let x = -500; x <= W + 500; x += 40)
    ctx.lineTo(x, hz - 40 - Math.sin((x + q.pan * 0.2) * 0.006) * 34 - Math.sin((x + q.pan * 0.2) * 0.017) * 14);
  ctx.lineTo(W + 500, hz + 6);
  ctx.fill();
  // ground
  const ground = ctx.createLinearGradient(0, hz, 0, H);
  ground.addColorStop(0, mix([176, 150, 104], [120, 166, 90], q.green));
  ground.addColorStop(1, mix([120, 96, 66], [70, 112, 60], q.green));
  ctx.fillStyle = ground;
  ctx.fillRect(-500, hz, W + 1000, H - hz + 400);
  // cracked earth while dry
  if (q.green < 0.7) {
    ctx.strokeStyle = `rgba(90,66,44,${0.5 * (1 - q.green)})`;
    ctx.lineWidth = 1.5;
    for (let i = 0; i < 26; i++) {
      const x = ((((i * 157 - q.pan * 0.8) % (W + 200)) + W + 200) % (W + 200)) - 100;
      const y = hz + 30 + ((i * 53) % 150);
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + 26, y + 9);
      ctx.lineTo(x + 40, y - 4);
      ctx.moveTo(x + 26, y + 9);
      ctx.lineTo(x + 30, y + 26);
      ctx.stroke();
    }
  }
  for (const t of TREES.filter((tr) => tr.near < 0.5))
    tree(ctx, t.x * (W + 300) - 150 - q.pan * 0.5, hz + 34, t.s * 0.75, q.green, T, t.p);
  // huts
  for (const hut of HUTS) {
    const x = hut.x * W - q.pan * 0.7;
    const y = hz + 96 + hut.y * H;
    const s = hut.s;
    ctx.fillStyle = '#b08a60';
    ctx.fillRect(x - 64 * s, y - 70 * s, 128 * s, 70 * s);
    ctx.fillStyle = '#8a6a44';
    ctx.fillRect(x - 64 * s, y - 14 * s, 128 * s, 14 * s);
    ctx.fillStyle = '#3a2a1c';
    ctx.fillRect(x - 14 * s, y - 46 * s, 28 * s, 46 * s);
    ctx.fillStyle = '#5a4630';
    ctx.fillRect(x + 28 * s, y - 52 * s, 20 * s, 18 * s);
    ctx.fillStyle = '#8f7a4a';
    poly(ctx, [x - 84 * s, y - 66 * s, x, y - 128 * s, x + 84 * s, y - 66 * s]);
    ctx.strokeStyle = 'rgba(70,56,30,0.5)';
    ctx.lineWidth = 2;
    for (let i = -3; i <= 3; i++) {
      ctx.beginPath();
      ctx.moveTo(x, y - 128 * s);
      ctx.lineTo(x + i * 26 * s, y - 66 * s);
      ctx.stroke();
    }
  }
  for (const t of TREES.filter((tr) => tr.near >= 0.5))
    tree(ctx, t.x * (W + 300) - 150 - q.pan * 0.9, hz + 150, t.s * 1.15, q.green, T, t.p);
  river(ctx, T, { y0: q.riverY, y1: H, dirty: 1 - q.water, flow: 0.3 + q.water * 0.9, sparkle: q.water * 0.6 });
  // riverbank
  ctx.fillStyle = mix([110, 88, 60], [84, 120, 62], q.green);
  ctx.beginPath();
  ctx.moveTo(-500, q.riverY + 10);
  for (let x = -500; x <= W + 500; x += 60) ctx.lineTo(x, q.riverY + 4 + Math.sin((x + q.pan) * 0.02) * 5);
  ctx.lineTo(W + 500, q.riverY - 16);
  ctx.lineTo(-500, q.riverY - 16);
  ctx.fill();
  if (q.sunset > 0.02) {
    ctx.fillStyle = `rgba(255,140,70,${0.16 * q.sunset})`;
    ctx.fillRect(-500, -500, W + 1000, H + 1000);
  }
}

// ---- other shared pieces ----

/** A doorway of golden light. */
export function portal(ctx, x, y, r, T, a = 1) {
  if (a <= 0.01) return;
  glow(ctx, x, y, r * 2.4, '255,206,110', 0.45 * a);
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(0.62, 1);
  for (let i = 0; i < 4; i++) {
    ctx.strokeStyle = `rgba(255,${220 - i * 16},${150 - i * 22},${(0.9 - i * 0.18) * a})`;
    ctx.lineWidth = 7 - i * 1.4;
    ctx.beginPath();
    ctx.arc(0, 0, r * (1 - i * 0.13), T * (1.2 + i * 0.5) + i, T * (1.2 + i * 0.5) + i + Math.PI * 1.55);
    ctx.stroke();
  }
  const core = ctx.createRadialGradient(0, 0, 0, 0, 0, r * 0.9);
  core.addColorStop(0, `rgba(255,250,230,${0.95 * a})`);
  core.addColorStop(1, 'rgba(255,214,130,0)');
  ctx.fillStyle = core;
  dot(ctx, 0, 0, r * 0.9);
  ctx.restore();
}

/** A small clay lamp with a living flame. */
export function diya(ctx, x, y, s, T, lit = 1) {
  ctx.fillStyle = '#9a4f26';
  ctx.beginPath();
  ctx.moveTo(x - 30 * s, y - 8 * s);
  ctx.quadraticCurveTo(x, y + 22 * s, x + 38 * s, y - 10 * s);
  ctx.quadraticCurveTo(x, y - 2 * s, x - 30 * s, y - 8 * s);
  ctx.fill();
  if (lit <= 0.01) return;
  const f = 0.88 + 0.12 * Math.sin(T * 11) * Math.sin(T * 6.3);
  glow(ctx, x + 28 * s, y - 34 * s, 190 * s * f * lit, '255,180,80', 0.5 * lit);
  ctx.fillStyle = `rgba(255,170,60,${lit})`;
  ctx.beginPath();
  ctx.moveTo(x + 22 * s, y - 10 * s);
  ctx.bezierCurveTo(
    x + 8 * s,
    y - 30 * s,
    x + 26 * s,
    y - 44 * s,
    x + 30 * s + Math.sin(T * 8) * 3 * s,
    y - 68 * s * f,
  );
  ctx.bezierCurveTo(x + 40 * s, y - 40 * s, x + 44 * s, y - 24 * s, x + 30 * s, y - 10 * s);
  ctx.fill();
  ctx.fillStyle = `rgba(255,246,200,${lit})`;
  dot(ctx, x + 28 * s, y - 24 * s, 5 * s, 12 * s * f);
}

/** An open right hand seen close, palm toward us, with the emblem on it. */
export function palm(ctx, x, y, s, lit, T, skin = [185, 121, 74]) {
  const [r, g, b] = skin;
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  const fill = ctx.createLinearGradient(-90, 0, 90, 0);
  fill.addColorStop(0, `rgb(${r + 14},${g + 12},${b + 10})`);
  fill.addColorStop(1, `rgb(${r - 34},${g - 32},${b - 26})`);
  ctx.fillStyle = fill;
  ctx.strokeStyle = fill;
  ctx.lineCap = 'round';
  // forearm, palm, thumb and four fingers
  poly(ctx, [-58, 110, 58, 110, 78, 420, -78, 420]);
  ctx.beginPath();
  ctx.moveTo(-88, -20);
  ctx.quadraticCurveTo(-96, 120, -50, 150);
  ctx.lineTo(56, 150);
  ctx.quadraticCurveTo(96, 110, 90, -24);
  ctx.quadraticCurveTo(0, -56, -88, -20);
  ctx.fill();
  ctx.lineWidth = 38;
  const curl = Math.sin(T * 0.8) * 3;
  for (const [fx, len, lean] of [
    [-66, 124, -0.1],
    [-22, 150, -0.03],
    [22, 142, 0.04],
    [64, 112, 0.12],
  ]) {
    ctx.beginPath();
    ctx.moveTo(fx, -20);
    ctx.lineTo(fx + Math.sin(lean) * len + curl * lean * 4, -20 - len);
    ctx.stroke();
  }
  ctx.lineWidth = 44;
  ctx.beginPath();
  ctx.moveTo(-84, 70);
  ctx.lineTo(-150, -6);
  ctx.stroke();
  ctx.strokeStyle = `rgba(${r - 60},${g - 54},${b - 44},0.55)`;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(-70, 20);
  ctx.quadraticCurveTo(-10, 46, 70, 4);
  ctx.moveTo(-64, 62);
  ctx.quadraticCurveTo(0, 86, 60, 52);
  ctx.moveTo(-30, 10);
  ctx.quadraticCurveTo(-52, 80, -14, 136);
  ctx.stroke();
  ctx.restore();
  emblem(ctx, x + 4 * s, y + 54 * s, 46 * s, lit, T, `rgba(${r - 46},${g - 42},${b - 34},0.9)`);
}

const REALMS = Array.from({ length: 7 }, (_, i) => ({
  a: -2.5 + i * 0.52 + R() * 0.12,
  d: 0.58 + R() * 0.3,
  r: 26 + R() * 30,
}));

/**
 * Deep space. realms 0..1 reveals seven distant worlds, one for each light;
 * shadow 0..1 brings a colossal horned shape up behind the stars.
 */
export function cosmos(ctx, T, o = {}) {
  const q = { realms: 0, shadow: 0, drift: 0, ...o };
  backdrop(ctx, [
    [0, '#04050c'],
    [0.5, '#0a0d1e'],
    [1, '#05060e'],
  ]);
  for (const [nx, ny, color] of [
    [0.24, 0.3, '70,60,160'],
    [0.72, 0.66, '150,50,110'],
    [0.6, 0.24, '40,110,150'],
  ]) {
    glow(ctx, nx * W - q.drift * 20, ny * H, 420, color, 0.2);
  }
  stars(ctx, T, 1, { n: 420, drift: -q.drift });
  if (q.shadow > 0.01) {
    // a shape darker than the dark: it blots out the stars and two points of red wake inside it
    const cx = W * 0.5;
    const cy = H * 0.42 + (1 - q.shadow) * 160;
    ctx.fillStyle = `rgba(1,1,3,${0.92 * q.shadow})`;
    ctx.beginPath();
    ctx.moveTo(cx - 460, H + 200);
    ctx.quadraticCurveTo(cx - 420, cy + 60, cx - 190, cy - 20);
    ctx.quadraticCurveTo(cx - 330, cy - 130, cx - 300, cy - 330);
    ctx.quadraticCurveTo(cx - 210, cy - 190, cx - 96, cy - 150);
    ctx.quadraticCurveTo(cx, cy - 250, cx + 96, cy - 150);
    ctx.quadraticCurveTo(cx + 210, cy - 190, cx + 300, cy - 330);
    ctx.quadraticCurveTo(cx + 330, cy - 130, cx + 190, cy - 20);
    ctx.quadraticCurveTo(cx + 420, cy + 60, cx + 460, H + 200);
    ctx.fill();
    for (const side of [-1, 1]) {
      glow(ctx, cx + side * 60, cy - 70, 70, '255,30,20', 0.5 * clamp(q.shadow * 2 - 1));
      ctx.fillStyle = `rgba(255,70,40,${clamp(q.shadow * 2 - 1)})`;
      poly(ctx, [cx + side * 28, cy - 66, cx + side * 96, cy - 86, cx + side * 98, cy - 74, cx + side * 32, cy - 56]);
    }
  }
  if (q.realms > 0.01) {
    REALMS.forEach((realm, i) => {
      const show = clamp(q.realms * 8 - i);
      if (show <= 0) return;
      const x = W / 2 + Math.cos(realm.a) * W * 0.5 * realm.d;
      const y = H * 0.56 + Math.sin(realm.a) * H * 0.62 * realm.d;
      const { color } = LIGHTS[i];
      const dim = i === 1 ? 1 : 0.42; // only Karuna, the light already awake, shines fully
      glow(ctx, x, y, realm.r * 3.2, color, 0.45 * show * dim);
      const body = ctx.createRadialGradient(x - realm.r * 0.3, y - realm.r * 0.3, 2, x, y, realm.r);
      body.addColorStop(0, `rgba(${color},${show * dim})`);
      body.addColorStop(1, `rgba(10,10,24,${show})`);
      ctx.fillStyle = body;
      dot(ctx, x, y, realm.r);
      ctx.strokeStyle = `rgba(${color},${0.6 * show * dim})`;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.ellipse(x, y, realm.r * 1.7, realm.r * 0.42, 0.4 + i, 0, TAU);
      ctx.stroke();
    });
  }
}

/**
 * The inner chamber: a round hall with the great mandala on its floor.
 * o: light 0..1 (how bright the chamber is), mandalaA 0..1, beams 0..1 (seven shafts rising from the mandala)
 * The mandala's centre is at (W/2, floorY).
 */
export const CHAMBER_FLOOR_Y = H * 0.8;
export function chamber(ctx, T, o = {}) {
  const q = { light: 0.2, mandalaA: 0, beams: 0, ...o };
  backdrop(ctx, [
    [0, '#050406'],
    [0.55, mix([22, 18, 18], [70, 50, 28], q.light)],
    [1, mix([10, 8, 8], [40, 28, 16], q.light)],
  ]);
  glow(ctx, W / 2, H * 0.36, 560, '255,200,110', 0.1 + 0.2 * q.light);
  // the curved wall: pillars widen toward the edges, with a carved disc in each bay
  for (let i = -4; i <= 4; i++) {
    const u = i / 4;
    const x = W / 2 + Math.sin(u * 1.25) * 640;
    const w = 26 + Math.abs(u) * 34;
    const top = 60 - Math.abs(u) * 90;
    const bottom = H * 0.62 + Math.abs(u) * 80;
    const stone = ctx.createLinearGradient(x - w, 0, x + w, 0);
    stone.addColorStop(0, mix([18, 15, 14], [52, 38, 22], q.light));
    stone.addColorStop(0.5, mix([52, 45, 40], [130, 100, 62], q.light));
    stone.addColorStop(1, mix([14, 12, 11], [44, 32, 20], q.light));
    ctx.fillStyle = stone;
    ctx.fillRect(x - w, top, w * 2, bottom - top);
    ctx.fillRect(x - w * 1.3, bottom - 14, w * 2.6, 14);
    if (i < 4) {
      const nx = W / 2 + Math.sin((u + 0.125) * 1.25) * 640;
      const idx = (i + 4) % 7;
      symbolDisc(ctx, idx, nx, 250 + Math.abs(u + 0.125) * 30, 24 + Math.abs(u) * 6, 0, T);
    }
  }
  // floor
  const floor = ctx.createRadialGradient(W / 2, CHAMBER_FLOOR_Y, 40, W / 2, CHAMBER_FLOOR_Y, 760);
  floor.addColorStop(0, mix([46, 40, 35], [130, 98, 56], q.light));
  floor.addColorStop(1, mix([12, 10, 9], [36, 26, 16], q.light));
  ctx.fillStyle = floor;
  ctx.beginPath();
  ctx.ellipse(W / 2, CHAMBER_FLOOR_Y + 40, 1100, 250, 0, 0, TAU);
  ctx.fill();
  ctx.fillRect(-500, CHAMBER_FLOOR_Y + 40, W + 1000, 600);
  mandala(ctx, W / 2, CHAMBER_FLOOR_Y, 430, T, q.mandalaA, 0.26);
  if (q.beams > 0.01) {
    for (let i = 0; i < 7; i++) {
      const a = (i / 7) * TAU + T * 0.05;
      const x = W / 2 + Math.cos(a) * 400;
      const y = CHAMBER_FLOOR_Y + Math.sin(a) * 400 * 0.26;
      const { color } = LIGHTS[i];
      const beam = ctx.createLinearGradient(0, y, 0, y - 640);
      beam.addColorStop(0, `rgba(${color},${0.5 * q.beams})`);
      beam.addColorStop(1, `rgba(${color},0)`);
      ctx.fillStyle = beam;
      poly(ctx, [x - 16, y, x + 16, y, x + 44, y - 640, x - 44, y - 640]);
      glow(ctx, x, y, 70, color, 0.5 * q.beams);
    }
  }
  motes(ctx, T, {
    n: 60,
    color: '255,220,150',
    size: 2.2,
    speed: 0.03,
    a: 0.25 + 0.6 * Math.max(q.mandalaA, q.light),
    seed: 12,
  });
}
