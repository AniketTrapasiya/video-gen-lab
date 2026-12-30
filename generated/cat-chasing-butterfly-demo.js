// Prompt: "a cat chasing a butterfly through a meadow at sunset"
// Written by Claude following the same contract the /api/generate endpoint uses.

function seeded(seed) {
  return () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);
}
const rnd = seeded(11);
const GRASS = Array.from({ length: 220 }, () => ({ x: rnd(), h: 18 + rnd() * 30, ph: rnd() * 6.28, layer: rnd() < 0.5 ? 0 : 1 }));
const FLOWERS = Array.from({ length: 40 }, () => ({ x: rnd(), y: rnd(), c: ['#ff6b9a', '#ffd166', '#c77dff', '#fff'][Math.floor(rnd() * 4)] }));

const ease = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const lerp = (a, b, k) => a + (b - a) * k;

function butterflyPos(t, W, H) {
  // wandering flight: forward drift + figure-eight wobble; escapes upward at the end
  const escape = ease((t - 8) / 2);
  return {
    x: 200 + t * 95 + Math.sin(t * 2.1) * 60,
    y: H * 0.55 + Math.sin(t * 3.3) * 50 + Math.cos(t * 1.3) * 30 - escape * 380,
  };
}

function drawButterfly(ctx, x, y, t) {
  const flap = Math.abs(Math.sin(t * 18)); // wings seen edge-on at 0
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(Math.sin(t * 2) * 0.2);
  for (const side of [-1, 1]) {
    ctx.save();
    ctx.scale(side * (0.15 + 0.85 * flap), 1);
    ctx.fillStyle = '#ff8c42';
    ctx.beginPath(); ctx.ellipse(12, -8, 14, 11, -0.5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#ffb347';
    ctx.beginPath(); ctx.ellipse(9, 8, 9, 8, 0.4, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#3a1f04';
    ctx.beginPath(); ctx.arc(15, -9, 3, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  ctx.fillStyle = '#2b1a0a';
  ctx.fillRect(-1.5, -12, 3, 24);
  ctx.restore();
}

function leg(ctx, x, y, angle, len) {
  // two-segment leg; knee bends opposite to the swing
  const kx = x + Math.sin(angle) * len * 0.5, ky = y + Math.cos(angle) * len * 0.5;
  const a2 = angle - Math.max(0, Math.sin(angle * 2)) * 0.8;
  ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(kx, ky); ctx.lineTo(kx + Math.sin(a2) * len * 0.5, ky + Math.cos(a2) * len * 0.5); ctx.stroke();
}

function drawCat(ctx, x, groundY, t, run, leap) {
  // gallop: hind legs lead front legs by a quarter cycle; spine flexes with the stride
  const ph = t * 11;
  const bob = Math.abs(Math.sin(ph)) * 8 * run;
  const jump = Math.sin(Math.PI * leap) * 170;
  const stretch = 1 + 0.12 * Math.sin(ph) * run + 0.25 * Math.sin(Math.PI * leap);
  const y = groundY - 62 - bob - jump;
  const pitch = leap > 0 && leap < 1 ? -0.35 * Math.cos(Math.PI * leap) : 0;

  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(pitch);
  ctx.strokeStyle = '#2d2d3a';
  ctx.lineCap = 'round';

  // tail: travelling wave, lags behind the body
  ctx.lineWidth = 9;
  ctx.beginPath();
  ctx.moveTo(-48 * stretch, -6);
  for (let i = 1; i <= 10; i++) {
    const u = i / 10;
    ctx.lineTo(-48 * stretch - u * 60, -6 - u * 35 + Math.sin(t * 6 - u * 3) * 14 * u);
  }
  ctx.stroke();

  const swing = (o) => Math.sin(ph + o) * 0.9 * run + (leap > 0 && leap < 1 ? (o < 2 ? -1.1 : 1.1) : 0);
  ctx.lineWidth = 10;
  ctx.strokeStyle = '#1f1f2a';
  leg(ctx, -34 * stretch, 6, swing(Math.PI), 54);
  leg(ctx, 30 * stretch, 6, swing(Math.PI * 1.5), 52);

  ctx.fillStyle = '#2d2d3a';
  ctx.beginPath(); ctx.ellipse(0, 0, 52 * stretch, 22, 0, 0, Math.PI * 2); ctx.fill();

  ctx.strokeStyle = '#2d2d3a';
  leg(ctx, -34 * stretch, 6, swing(0), 54);
  leg(ctx, 30 * stretch, 6, swing(Math.PI * 0.5), 52);

  // head looks up toward the butterfly
  ctx.translate(52 * stretch, -18);
  ctx.rotate(-0.25 - 0.3 * leap);
  ctx.fillStyle = '#2d2d3a';
  ctx.beginPath(); ctx.arc(10, 0, 20, 0, Math.PI * 2); ctx.fill();
  for (const ex of [0, 16]) {
    ctx.beginPath(); ctx.moveTo(ex - 6, -14); ctx.lineTo(ex + 1, -32 + Math.sin(t * 9 + ex) * 2); ctx.lineTo(ex + 8, -12); ctx.fill();
  }
  ctx.fillStyle = '#9be564';
  ctx.beginPath(); ctx.ellipse(19, -3, 4, 5, 0, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#000';
  ctx.beginPath(); ctx.ellipse(20, -3, 1.5, 4, 0, 0, Math.PI * 2); ctx.fill();
  ctx.restore();

  // contact shadow shrinks as the cat leaves the ground
  ctx.fillStyle = `rgba(0,0,0,${0.25 * (1 - jump / 220)})`;
  ctx.beginPath(); ctx.ellipse(x, groundY + 2, 60 * (1 - jump / 400), 8, 0, 0, Math.PI * 2); ctx.fill();
}

export default {
  title: 'Cat chasing a butterfly',
  duration: 10,
  note: 'A galloping cat (phase-offset legs, flexing spine, wave-driven tail) follows a wandering butterfly, then leaps as it escapes upward.',
  render(ctx, t, W, H) {
    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#2b2d6e');
    sky.addColorStop(0.55, '#e86f51');
    sky.addColorStop(1, '#f9c46b');
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, W, H);

    // camera follows the action, so background layers scroll at different speeds
    const cam = Math.max(0, t * 95 - 300);
    const sunGlow = ctx.createRadialGradient(W * 0.7, H * 0.52, 20, W * 0.7, H * 0.52, 300);
    sunGlow.addColorStop(0, 'rgba(255,240,180,1)');
    sunGlow.addColorStop(0.2, 'rgba(255,200,120,0.8)');
    sunGlow.addColorStop(1, 'rgba(255,160,90,0)');
    ctx.fillStyle = sunGlow;
    ctx.fillRect(0, 0, W, H);

    const hills = [[0.1, '#6b3d5e', 0.62, 50], [0.3, '#4a2f4f', 0.7, 35]];
    for (const [speed, color, base, amp] of hills) {
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.moveTo(0, H);
      for (let x = 0; x <= W; x += 8) {
        const wx = x + cam * speed;
        ctx.lineTo(x, H * base + Math.sin(wx * 0.004) * amp + Math.sin(wx * 0.011) * amp * 0.4);
      }
      ctx.lineTo(W, H);
      ctx.fill();
    }

    const groundY = H * 0.86;
    const meadow = ctx.createLinearGradient(0, H * 0.74, 0, H);
    meadow.addColorStop(0, '#3e5a2b');
    meadow.addColorStop(1, '#1f3317');
    ctx.fillStyle = meadow;
    ctx.fillRect(0, H * 0.76, W, H);

    const wrap = (x, speed) => ((((x * (W + 100) - cam * speed) % (W + 100)) + W + 100) % (W + 100)) - 50;
    for (const f of FLOWERS) {
      ctx.fillStyle = f.c;
      ctx.beginPath(); ctx.arc(wrap(f.x, 0.8), H * 0.78 + f.y * H * 0.2, 3, 0, Math.PI * 2); ctx.fill();
    }

    const drawGrass = (layer) => {
      ctx.strokeStyle = layer ? '#2c4a1e' : '#4f7a32';
      ctx.lineWidth = 2;
      for (const g of GRASS) {
        if (g.layer !== layer) continue;
        const gx = wrap(g.x, layer ? 1.2 : 1);
        const gy = layer ? H : groundY + 8;
        const sway = Math.sin(t * 2 + g.ph + gx * 0.01) * 6;
        ctx.beginPath(); ctx.moveTo(gx, gy); ctx.quadraticCurveTo(gx + sway * 0.5, gy - g.h * 0.6, gx + sway, gy - g.h); ctx.stroke();
      }
    };
    drawGrass(0);

    // cat trails the butterfly, slows down, then leaps around t = 8
    const b = butterflyPos(t, W, H);
    const leap = Math.min(1, Math.max(0, (t - 7.8) / 1.2));
    const catWorldX = lerp(b.x - 260, b.x - 140, ease(t / 8)) - (leap >= 1 ? (t - 9) * 60 : 0);
    const run = 1 - ease((t - 9.2) / 0.8);
    drawCat(ctx, catWorldX - cam, groundY, t, run, leap);
    drawButterfly(ctx, b.x - cam, b.y, t);

    drawGrass(1);

    // warm sunset grade over everything
    ctx.fillStyle = 'rgba(255,140,60,0.08)';
    ctx.fillRect(0, 0, W, H);
  },
};
