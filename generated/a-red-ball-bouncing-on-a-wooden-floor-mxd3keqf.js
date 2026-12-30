// Red ball bouncing across a polished wooden floor.
// Bounce schedule is solved analytically (gravity + restitution) at module level,
// so render(t) is a pure lookup.

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(1337);

// ---------- physics ----------
const G = 2200;          // px/s^2
const E = 0.68;          // restitution
const R = 42;            // ball radius
const FLOOR = 565;       // contact line on floor
const REST = FLOOR - R;  // ball centre when resting
const Y0 = -90;          // start height (above frame)
const VX = 195;          // horizontal speed px/s
const X0 = -90;

const impacts = [];
let T_SETTLE;
{
  let tt = Math.sqrt((2 * (REST - Y0)) / G);
  let vin = G * tt;
  while (vin > 40) {
    const vout = vin * E;
    impacts.push({ t: tt, vin, vout });
    tt += (2 * vout) / G;
    vin = vout;
  }
  T_SETTLE = tt;
}

function ballY(t) {
  if (t < impacts[0].t) return { y: Y0 + 0.5 * G * t * t, vy: G * t };
  if (t >= T_SETTLE) return { y: REST, vy: 0 };
  let i = 0;
  while (i + 1 < impacts.length && impacts[i + 1].t <= t) i++;
  const imp = impacts[i];
  const tau = t - imp.t;
  return { y: REST - (imp.vout * tau - 0.5 * G * tau * tau), vy: -(imp.vout - G * tau) };
}

// ---------- floor geometry ----------
const VPX = 640, VPY = -260, FT = 440, FB = 720;
const PLANK_W = 120;
const planks = [];
for (let k = -14; k <= 14; k++) {
  const r = rnd();
  const joints = [];
  let z = 1 + rnd() * 0.18;
  while (z < 1.55) { joints.push(z); z += 0.16 + rnd() * 0.06; }
  const grains = [];
  for (let g = 0; g < 4; g++) grains.push({ u: 0.1 + rnd() * 0.8, a: 0.05 + rnd() * 0.08 });
  planks.push({
    k,
    color: `hsl(${24 + r * 10}, ${48 + rnd() * 14}%, ${34 + rnd() * 12}%)`,
    joints, grains,
  });
}
const motes = [];
for (let i = 0; i < 40; i++) motes.push({ x: rnd(), y: rnd(), s: 0.6 + rnd() * 1.6, p: rnd() * 6.28, sp: 0.2 + rnd() * 0.5 });

// x on floor row y for a seam whose bottom-x is xb
function seamX(xb, y) { return VPX + (xb - VPX) * (y - VPY) / (FB - VPY); }
// depth z -> screen y
function zY(z) { return VPY + (FB - VPY) / z; }

function drawFloor(ctx, W) {
  for (const p of planks) {
    const xb0 = VPX + p.k * PLANK_W - PLANK_W / 2, xb1 = xb0 + PLANK_W;
    ctx.fillStyle = p.color;
    ctx.beginPath();
    ctx.moveTo(seamX(xb0, FT), FT); ctx.lineTo(seamX(xb1, FT), FT);
    ctx.lineTo(xb1, FB); ctx.lineTo(xb0, FB); ctx.closePath(); ctx.fill();
    // grain
    for (const g of p.grains) {
      const xb = xb0 + g.u * PLANK_W;
      ctx.strokeStyle = `rgba(60,30,10,${g.a})`;
      ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(seamX(xb, FT), FT); ctx.lineTo(xb, FB); ctx.stroke();
    }
    // end joints
    ctx.strokeStyle = 'rgba(40,20,8,0.55)';
    ctx.lineWidth = 1.5;
    for (const z of p.joints) {
      const y = zY(z);
      if (y < FT || y > FB) continue;
      ctx.beginPath(); ctx.moveTo(seamX(xb0, y), y); ctx.lineTo(seamX(xb1, y), y); ctx.stroke();
    }
    // seam
    ctx.strokeStyle = 'rgba(35,18,6,0.7)';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(seamX(xb0, FT), FT); ctx.lineTo(xb0, FB); ctx.stroke();
  }
  // depth shading: darker far away, varnish sheen
  const sh = ctx.createLinearGradient(0, FT, 0, FB);
  sh.addColorStop(0, 'rgba(20,8,0,0.45)');
  sh.addColorStop(0.35, 'rgba(255,220,170,0.06)');
  sh.addColorStop(1, 'rgba(10,4,0,0.35)');
  ctx.fillStyle = sh;
  ctx.fillRect(0, FT, W, FB - FT);
}

function drawBall(ctx, ang, alpha) {
  ctx.save();
  ctx.globalAlpha *= alpha;
  ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.clip();
  ctx.fillStyle = '#d4161c';
  ctx.fillRect(-R, -R, 2 * R, 2 * R);
  // rotating pattern: white band + two yellow dots
  ctx.save();
  ctx.rotate(ang);
  ctx.fillStyle = '#f6efe2';
  ctx.fillRect(-R, -9, 2 * R, 18);
  ctx.fillStyle = '#ffcc2e';
  ctx.beginPath(); ctx.arc(0, -26, 7, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(0, 26, 7, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  // fixed lighting (window top-left)
  const sh = ctx.createRadialGradient(-14, -16, 4, 0, 0, R * 1.05);
  sh.addColorStop(0, 'rgba(255,230,210,0.35)');
  sh.addColorStop(0.5, 'rgba(0,0,0,0)');
  sh.addColorStop(1, 'rgba(40,0,0,0.6)');
  ctx.fillStyle = sh;
  ctx.fillRect(-R, -R, 2 * R, 2 * R);
  // rim bounce light from floor
  const rim = ctx.createLinearGradient(0, R * 0.4, 0, R);
  rim.addColorStop(0, 'rgba(255,150,80,0)');
  rim.addColorStop(1, 'rgba(255,150,80,0.22)');
  ctx.fillStyle = rim;
  ctx.fillRect(-R, -R, 2 * R, 2 * R);
  // specular
  ctx.fillStyle = 'rgba(255,255,255,0.85)';
  ctx.beginPath(); ctx.ellipse(-15, -18, 9, 5.5, -0.6, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}

export default {
  title: 'Red Ball on a Wooden Floor',
  duration: 8,
  note: 'The ball falls in under gravity, each bounce keeps 68% of its speed, it squashes on contact and stretches along its velocity, rolls with angle = distance / radius, and exits so the loop restarts on an empty room.',
  render(ctx, t, W, H) {
    // ---------- wall ----------
    const wall = ctx.createLinearGradient(0, 0, 0, FT);
    wall.addColorStop(0, '#d9c7a8');
    wall.addColorStop(1, '#b9a383');
    ctx.fillStyle = wall;
    ctx.fillRect(0, 0, W, FT);
    ctx.fillStyle = 'rgba(120,90,60,0.07)';
    for (let x = 0; x < W; x += 48) ctx.fillRect(x, 0, 18, FT);

    // window
    const wx = 110, wy = 70, ww = 230, wh = 250;
    const sky = ctx.createLinearGradient(0, wy, 0, wy + wh);
    sky.addColorStop(0, '#8fc4ef'); sky.addColorStop(1, '#e8f3fb');
    ctx.fillStyle = sky; ctx.fillRect(wx, wy, ww, wh);
    ctx.fillStyle = '#9cbf8a';
    ctx.beginPath(); ctx.ellipse(wx + 70, wy + wh, 90, 50, 0, Math.PI, 0); ctx.fill();
    ctx.beginPath(); ctx.ellipse(wx + 190, wy + wh, 80, 36, 0, Math.PI, 0); ctx.fill();
    ctx.strokeStyle = '#f2ead9'; ctx.lineWidth = 12;
    ctx.strokeRect(wx, wy, ww, wh);
    ctx.lineWidth = 7;
    ctx.beginPath(); ctx.moveTo(wx + ww / 2, wy); ctx.lineTo(wx + ww / 2, wy + wh);
    ctx.moveTo(wx, wy + wh / 2); ctx.lineTo(wx + ww, wy + wh / 2); ctx.stroke();
    ctx.fillStyle = '#e5dcc8'; ctx.fillRect(wx - 18, wy + wh + 4, ww + 36, 12);

    // ---------- floor ----------
    drawFloor(ctx, W);
    // baseboard
    ctx.fillStyle = '#efe6d4'; ctx.fillRect(0, FT - 26, W, 26);
    ctx.fillStyle = 'rgba(0,0,0,0.18)'; ctx.fillRect(0, FT - 2, W, 4);

    // window light patch on floor
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    const lp = ctx.createLinearGradient(380, 480, 760, 660);
    lp.addColorStop(0, 'rgba(255,210,140,0.16)');
    lp.addColorStop(1, 'rgba(255,210,140,0.04)');
    ctx.fillStyle = lp;
    ctx.beginPath();
    ctx.moveTo(400, 462); ctx.lineTo(610, 462); ctx.lineTo(820, 680); ctx.lineTo(520, 680); ctx.closePath(); ctx.fill();
    ctx.restore();
    // light shaft
    const beam = ctx.createLinearGradient(wx, wy, 700, 680);
    beam.addColorStop(0, 'rgba(255,240,200,0.16)');
    beam.addColorStop(1, 'rgba(255,240,200,0)');
    ctx.fillStyle = beam;
    ctx.beginPath();
    ctx.moveTo(wx, wy); ctx.lineTo(wx + ww, wy); ctx.lineTo(820, 680); ctx.lineTo(520, 680);
    ctx.lineTo(400, 462); ctx.closePath(); ctx.fill();
    // dust motes
    for (const m of motes) {
      const u = m.y, v = m.x;
      const bx = wx + (400 - wx) * u + ((wx + ww) + (820 - wx - ww) * u - (wx + (400 - wx) * u)) * v;
      const by = wy + (620 - wy) * u;
      const x = bx + Math.sin(t * m.sp * 2 + m.p) * 14;
      const y = by + Math.cos(t * m.sp * 1.3 + m.p) * 10;
      ctx.fillStyle = `rgba(255,245,220,${0.25 + 0.25 * Math.sin(t * 2 + m.p)})`;
      ctx.beginPath(); ctx.arc(x, y, m.s, 0, Math.PI * 2); ctx.fill();
    }

    // ---------- ball state ----------
    const x = X0 + VX * t;
    const { y, vy } = ballY(t);
    const ang = (x - X0) / R;
    const SW = 0.05;
    let sq = 0, env = 0;
    for (const imp of impacts) {
      const dt = t - imp.t;
      if (Math.abs(dt) < SW) {
        const e = 0.5 + 0.5 * Math.cos((Math.PI * dt) / SW);
        const a = Math.min(0.34, (imp.vin / 1500) * 0.34) * e;
        if (a > sq) { sq = a; env = e; }
      }
    }
    const st = Math.min(0.16, (Math.abs(vy) / 1600) * 0.16) * (1 - env);
    const def = sq - st;
    const sy = 1 - def;
    const sx = 1 + def * 0.9;
    let cy = y + (R - R * sy) * env;
    cy = Math.min(cy, FLOOR - R * sy);
    const h = FLOOR - (cy + R * sy); // gap above floor

    // impact rings
    for (const imp of impacts) {
      const dt = t - imp.t;
      if (dt > 0 && dt < 0.45 && imp.vin > 450) {
        const k = dt / 0.45;
        const ix = X0 + VX * imp.t;
        ctx.strokeStyle = `rgba(255,235,200,${0.35 * (1 - k) * Math.min(1, imp.vin / 1200)})`;
        ctx.lineWidth = 2;
        ctx.beginPath(); ctx.ellipse(ix, FLOOR, R * (0.8 + k * 1.6), R * (0.18 + k * 0.32), 0, 0, Math.PI * 2); ctx.stroke();
      }
    }

    if (x > -R * 2 && x < W + R * 2) {
      // reflection on varnish
      ctx.save();
      ctx.beginPath(); ctx.rect(0, FLOOR - 4, W, H); ctx.clip();
      const ry = FLOOR + (FLOOR - cy);
      ctx.translate(x, ry); ctx.scale(sx, -sy * 0.9);
      drawBall(ctx, ang, Math.max(0, 0.22 - h / 2500));
      ctx.restore();

      // contact shadow
      const k = Math.max(0, 1 - h / 650);
      ctx.save();
      ctx.translate(x + 6, FLOOR + 1);
      const sg = ctx.createRadialGradient(0, 0, 0, 0, 0, R * (1.3 - k * 0.3) * sx);
      sg.addColorStop(0, `rgba(25,10,0,${0.55 * k * k})`);
      sg.addColorStop(1, 'rgba(25,10,0,0)');
      ctx.scale(1, 0.22);
      ctx.fillStyle = sg;
      ctx.beginPath(); ctx.arc(0, 0, R * (1.3 - k * 0.3) * sx, 0, Math.PI * 2); ctx.fill();
      ctx.restore();

      // ball
      ctx.save();
      ctx.translate(x, cy);
      ctx.scale(sx, sy);
      drawBall(ctx, ang, 1);
      ctx.restore();
    }

    // vignette
    const vg = ctx.createRadialGradient(W / 2, H * 0.55, H * 0.35, W / 2, H * 0.55, H * 1.0);
    vg.addColorStop(0, 'rgba(0,0,0,0)');
    vg.addColorStop(1, 'rgba(20,8,0,0.45)');
    ctx.fillStyle = vg;
    ctx.fillRect(0, 0, W, H);
  },
};