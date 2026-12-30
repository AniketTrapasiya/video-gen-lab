// Cat chases mouse: IK legs driven by distance-locked gait cycles, travelling-wave tails, scripted story beats.
const TAU = Math.PI * 2;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, u) => a + (b - a) * u;
const ease = (u) => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };
const ramp = (t, a, b) => ease((t - a) / (b - a));
const pulse = (t, a, b, c, d) => ramp(t, a, b) * (1 - ramp(t, c, d));

function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const R = rng(11);
const STARS = Array.from({ length: 26 }, () => ({ x: R(), y: R(), r: 0.6 + R() * 1.3, p: R() * TAU }));
const SEAMS = Array.from({ length: 12 }, () => R());
const GRAIN = Array.from({ length: 50 }, () => ({ x: R(), y: R(), w: 30 + R() * 90 }));
const STREAKS = Array.from({ length: 6 }, () => ({ dy: -20 - R() * 70, len: 40 + R() * 60, o: R() }));

const GW = 480, CAT_Y = 578, MOUSE_Y = 490, HOLE_X = 1090;
const BODY = '#e38b3d', FAR = '#b0612a', DARK = '#9c4d1c', BELLY = '#f7d8ae', PINK = '#e8828c';

// cat run path
const C_T0 = 0.6, C_X0 = -260, C_V = 480, C_STOP = 920, C_DEC = 0.6;
const C_XA = C_STOP - (C_V * C_DEC) / 2;
const C_TA = C_T0 + (C_XA - C_X0) / C_V;
const C_TS = C_TA + C_DEC;
const W_T0 = 7.6, W_V = 330, W_ACC = 0.5;

function catRunX(t) {
  if (t < C_TA) return C_X0 + C_V * (t - C_T0);
  if (t < C_TS) { const u = t - C_TA; return C_XA + C_V * u - (C_V / (2 * C_DEC)) * u * u; }
  return C_STOP;
}
function catRunSpeed(t) { if (t < C_TA) return C_V; if (t < C_TS) return C_V * (1 - (t - C_TA) / C_DEC); return 0; }
function walkDist(t) { const u = t - W_T0; if (u <= 0) return 0; if (u < W_ACC) return (W_V * u * u) / (2 * W_ACC); return (W_V * W_ACC) / 2 + W_V * (u - W_ACC); }
function walkSpeed(t) { const u = t - W_T0; if (u <= 0) return 0; return u < W_ACC ? (W_V * u) / W_ACC : W_V; }

const BLINKS = [1.9, 4.35, 8.4, 9.9];
function blink(t) { let b = 0; for (const bt of BLINKS) { const d = Math.abs(t - bt); if (d < 0.09) b = Math.max(b, 1 - d / 0.09); } return b; }

function footOff(u, S, L, duty) {
  u = ((u % 1) + 1) % 1;
  if (u < duty) { const s = u / duty; return [S / 2 - S * s, 0]; }
  const s = (u - duty) / (1 - duty);
  return [-S / 2 + S * ease(s), -L * Math.sin(Math.PI * s)];
}

function ik(hx, hy, fx, fy, l1, l2) {
  let dx = fx - hx, dy = fy - hy, d = Math.hypot(dx, dy);
  if (d < 1e-3) { dx = 0; dy = 1; d = 1e-3; }
  const maxD = l1 + l2 - 0.5;
  if (d > maxD) { fx = hx + (dx / d) * maxD; fy = hy + (dy / d) * maxD; d = maxD; }
  d = Math.max(d, Math.abs(l1 - l2) + 1);
  const base = Math.atan2(dy, dx);
  const a = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const ang = base + a; // joint points backward
  return { kx: hx + Math.cos(ang) * l1, ky: hy + Math.sin(ang) * l1, fx, fy };
}

function line(ctx, x1, y1, x2, y2) { ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); }
function starShape(ctx, x, y, r) {
  ctx.beginPath();
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? r * 0.45 : r; const px = x + Math.cos(a) * rr, py = y + Math.sin(a) * rr; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
  ctx.closePath(); ctx.fill();
}
function spiral(ctx, x, y, r, rot) {
  ctx.beginPath();
  for (let i = 0; i <= 30; i++) { const a = rot + i * 0.42, rr = (r * i) / 30; const px = x + Math.cos(a) * rr, py = y + Math.sin(a) * rr; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
  ctx.stroke();
}

function drawRoom(ctx, t, W, H) {
  const g = ctx.createLinearGradient(0, 0, 0, GW);
  g.addColorStop(0, '#523b4c'); g.addColorStop(1, '#b4876a');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, GW);
  ctx.fillStyle = 'rgba(255,230,200,0.05)';
  for (let x = 0; x < W; x += 56) ctx.fillRect(x, 0, 22, GW);
  const lg = ctx.createRadialGradient(1000, 40, 20, 1000, 40, 720);
  lg.addColorStop(0, 'rgba(255,205,130,0.38)'); lg.addColorStop(1, 'rgba(255,205,130,0)');
  ctx.fillStyle = lg; ctx.fillRect(0, 0, W, GW);

  // window
  const wx = 150, wy = 80, ww = 240, wh = 220;
  const sky = ctx.createLinearGradient(0, wy, 0, wy + wh);
  sky.addColorStop(0, '#16203f'); sky.addColorStop(1, '#3c4e86');
  ctx.fillStyle = sky; ctx.fillRect(wx, wy, ww, wh);
  for (const s of STARS) {
    ctx.fillStyle = `rgba(255,250,220,${0.5 + 0.5 * Math.sin(t * 2 + s.p)})`;
    ctx.beginPath(); ctx.arc(wx + s.x * ww, wy + s.y * wh * 0.8, s.r, 0, TAU); ctx.fill();
  }
  const mg = ctx.createRadialGradient(320, 140, 10, 320, 140, 80);
  mg.addColorStop(0, 'rgba(255,245,200,0.5)'); mg.addColorStop(1, 'rgba(255,245,200,0)');
  ctx.fillStyle = mg; ctx.fillRect(wx, wy, ww, wh);
  ctx.fillStyle = '#fff3c8'; ctx.beginPath(); ctx.arc(320, 140, 24, 0, TAU); ctx.fill();
  ctx.fillStyle = 'rgba(200,190,150,0.5)';
  ctx.beginPath(); ctx.arc(312, 134, 5, 0, TAU); ctx.arc(328, 148, 3.5, 0, TAU); ctx.fill();
  ctx.strokeStyle = '#e9dcc3'; ctx.lineWidth = 8;
  line(ctx, wx + ww / 2, wy, wx + ww / 2, wy + wh); line(ctx, wx, wy + wh / 2, wx + ww, wy + wh / 2);
  ctx.lineWidth = 14; ctx.strokeRect(wx, wy, ww, wh);
  ctx.fillStyle = '#e9dcc3'; ctx.fillRect(wx - 22, wy + wh + 4, ww + 44, 12);
  // curtains
  const sway = Math.sin(t * 1.3) * 6;
  ctx.fillStyle = '#7d2c3b';
  ctx.beginPath(); ctx.moveTo(wx - 46, wy - 24); ctx.lineTo(wx + 44, wy - 24);
  ctx.quadraticCurveTo(wx + 14 + sway, wy + wh * 0.5, wx + 34 + sway * 1.5, wy + wh + 50); ctx.lineTo(wx - 46, wy + wh + 50); ctx.fill();
  ctx.beginPath(); ctx.moveTo(wx + ww + 46, wy - 24); ctx.lineTo(wx + ww - 44, wy - 24);
  ctx.quadraticCurveTo(wx + ww - 14 - sway, wy + wh * 0.5, wx + ww - 34 - sway * 1.5, wy + wh + 50); ctx.lineTo(wx + ww + 46, wy + wh + 50); ctx.fill();
  ctx.strokeStyle = 'rgba(40,10,20,0.35)'; ctx.lineWidth = 3;
  for (let k = 0; k < 3; k++) {
    line(ctx, wx - 30 + k * 22, wy - 20, wx - 30 + k * 22 + sway * 0.5, wy + wh + 48);
    line(ctx, wx + ww + 30 - k * 22, wy - 20, wx + ww + 30 - k * 22 - sway * 0.5, wy + wh + 48);
  }
  ctx.strokeStyle = '#3a2418'; ctx.lineWidth = 6; line(ctx, wx - 60, wy - 26, wx + ww + 60, wy - 26);

  // picture of a fish
  ctx.fillStyle = '#c79a4a'; ctx.fillRect(612, 112, 146, 116);
  ctx.fillStyle = '#d9e6e0'; ctx.fillRect(624, 124, 122, 92);
  ctx.fillStyle = '#e07a3a'; ctx.beginPath(); ctx.ellipse(680, 170, 30, 16, 0, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.moveTo(706, 170); ctx.lineTo(728, 156); ctx.lineTo(728, 184); ctx.fill();
  ctx.fillStyle = '#222'; ctx.beginPath(); ctx.arc(664, 166, 3, 0, TAU); ctx.fill();

  // baseboard + hole
  ctx.fillStyle = '#4e2f22'; ctx.fillRect(0, GW - 34, W, 34);
  ctx.fillStyle = '#734a35'; ctx.fillRect(0, GW - 34, W, 5);
  ctx.beginPath(); ctx.moveTo(HOLE_X - 30, GW); ctx.lineTo(HOLE_X - 30, GW - 26); ctx.arc(HOLE_X, GW - 26, 30, Math.PI, 0); ctx.lineTo(HOLE_X + 30, GW); ctx.closePath();
  ctx.fillStyle = '#7a5440'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(HOLE_X - 26, GW); ctx.lineTo(HOLE_X - 26, GW - 26); ctx.arc(HOLE_X, GW - 26, 26, Math.PI, 0); ctx.lineTo(HOLE_X + 26, GW); ctx.closePath();
  const hg = ctx.createRadialGradient(HOLE_X, GW - 10, 2, HOLE_X, GW - 10, 40);
  hg.addColorStop(0, '#000'); hg.addColorStop(1, '#2a1610');
  ctx.fillStyle = hg; ctx.fill();

  // floor
  const fg = ctx.createLinearGradient(0, GW, 0, H);
  fg.addColorStop(0, '#875636'); fg.addColorStop(1, '#4a2b1a');
  ctx.fillStyle = fg; ctx.fillRect(0, GW, W, H - GW);
  const rows = 9; let prev = GW;
  ctx.strokeStyle = 'rgba(40,20,10,0.45)'; ctx.lineWidth = 2;
  for (let k = 1; k <= rows; k++) {
    const y = GW + (H - GW) * Math.pow(k / rows, 1.5);
    line(ctx, 0, y, W, y);
    const off = SEAMS[k] * 300, sp = 260 + k * 30;
    for (let x = off - sp; x < W + sp; x += sp) {
      const lean = ((x - 640) / 640) * (y - prev) * 0.6;
      line(ctx, x, prev, x + lean, y);
    }
    prev = y;
  }
  ctx.fillStyle = 'rgba(255,220,180,0.05)';
  for (const gr of GRAIN) ctx.fillRect(gr.x * W, GW + gr.y * (H - GW), gr.w, 2);
  ctx.fillStyle = 'rgba(170,190,255,0.08)';
  ctx.beginPath(); ctx.moveTo(150, GW); ctx.lineTo(390, GW); ctx.lineTo(500, H); ctx.lineTo(190, H); ctx.fill();
  const ws = ctx.createLinearGradient(0, GW, 0, GW + 30);
  ws.addColorStop(0, 'rgba(20,10,5,0.45)'); ws.addColorStop(1, 'rgba(20,10,5,0)');
  ctx.fillStyle = ws; ctx.fillRect(0, GW, W, 30);
}

function drawMouse(ctx, x, y, dir, cyc, amp, t, s) {
  ctx.save(); ctx.translate(x, y);
  ctx.fillStyle = 'rgba(20,10,5,0.3)'; ctx.beginPath(); ctx.ellipse(0, 1, 22 * s, 4 * s, 0, 0, TAU); ctx.fill();
  ctx.scale(dir * s, s);
  ctx.lineCap = 'round';
  const bob = -2.5 * Math.abs(Math.sin(TAU * cyc)) * amp;
  ctx.strokeStyle = '#c49393'; ctx.lineWidth = 2.2;
  ctx.beginPath(); ctx.moveTo(-16, -8 + bob);
  for (let i = 1; i <= 16; i++) ctx.lineTo(-16 - i * 3.4, -8 + bob - i * 0.5 + Math.sin(t * 16 - i * 0.55) * i * 0.3);
  ctx.stroke();
  const leg = (ax, u, far) => {
    const [ox, oy] = footOff(cyc + u, 22, 6, 0.5);
    ctx.strokeStyle = far ? '#7d6a6e' : '#b08c8c'; ctx.lineWidth = 2.6;
    line(ctx, ax, -7 + bob, ax + ox * amp * 0.6 - (far ? 2 : 0), oy * amp);
  };
  leg(-9, 0.5, true); leg(9, 0, true);
  ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.ellipse(0, -10 + bob, 18, 10.5, -0.08, 0, TAU); ctx.fill();
  ctx.fillStyle = '#b9b5c2'; ctx.beginPath(); ctx.ellipse(2, -5 + bob, 13, 5, 0, 0, TAU); ctx.fill();
  leg(-9, 0, false); leg(9, 0.5, false);
  ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.arc(10, -24 + bob, 7, 0, TAU); ctx.fill();
  ctx.fillStyle = '#e6a3aa'; ctx.beginPath(); ctx.arc(10, -24 + bob, 4.4, 0, TAU); ctx.fill();
  ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.arc(15, -13 + bob, 8.5, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.ellipse(22, -11 + bob, 8, 5, 0.1, 0, TAU); ctx.fill();
  ctx.fillStyle = PINK; ctx.beginPath(); ctx.arc(29.5, -11 + bob, 2.2, 0, TAU); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(18.5, -15 + bob, 3.2, 0, TAU); ctx.fill();
  ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(19.5, -15 + bob, 1.8, 0, TAU); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 0.8;
  line(ctx, 26, -10 + bob, 38, -14 + bob); line(ctx, 26, -9 + bob, 38, -7 + bob);
  ctx.restore();
}

function drawPeek(ctx, x, y, t, smug) {
  ctx.save(); ctx.translate(x, y); ctx.scale(-1, 1);
  const wig = Math.sin(t * 12) * 0.2;
  ctx.save(); ctx.translate(-2, -24); ctx.rotate(wig);
  ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.arc(0, 0, 7.5, 0, TAU); ctx.fill();
  ctx.fillStyle = '#e6a3aa'; ctx.beginPath(); ctx.arc(0, 0, 4.6, 0, TAU); ctx.fill();
  ctx.restore();
  ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.arc(4, -13, 9, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.ellipse(12, -11, 8.5, 5.5, 0.1, 0, TAU); ctx.fill();
  ctx.fillStyle = PINK; ctx.beginPath(); ctx.arc(20, -11, 2.3, 0, TAU); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(8, -16, 3.4, 0, TAU); ctx.fill();
  ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(9, -16, 2, 0, TAU); ctx.fill();
  if (smug) {
    ctx.fillStyle = '#8e8a99'; ctx.beginPath(); ctx.arc(8, -16, 3.8, Math.PI, TAU); ctx.fill();
    ctx.strokeStyle = '#2a2230'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(10, -6.5); ctx.quadraticCurveTo(14, -3.5, 18, -7); ctx.stroke();
    ctx.fillStyle = PINK; ctx.beginPath(); ctx.ellipse(15, -4.6, 2, 1.6 + Math.max(0, Math.sin(t * 5)) * 1.2, 0, 0, TAU); ctx.fill();
  }
  ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 0.8;
  line(ctx, 16, -10, 28, -14); line(ctx, 16, -9, 28, -6);
  ctx.restore();
}

function ear(ctx, bx, by, a, col) {
  ctx.save(); ctx.translate(bx, by); ctx.rotate(a);
  ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-11, 5); ctx.lineTo(1, -26); ctx.lineTo(12, 5); ctx.fill();
  ctx.fillStyle = '#e9a0a0'; ctx.beginPath(); ctx.moveTo(-5, 2); ctx.lineTo(1, -17); ctx.lineTo(7, 2); ctx.fill();
  ctx.restore();
}

function drawCat(ctx, o) {
  const A = o.amp, c = o.cycles, gal = o.gait === 'gallop';
  ctx.save();
  ctx.translate(o.x, o.y);
  ctx.fillStyle = 'rgba(25,12,6,0.32)';
  ctx.beginPath(); ctx.ellipse(0, 3, 100, 12, 0, 0, TAU); ctx.fill();
  ctx.scale(o.dir, 1);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';

  const flex = gal ? Math.cos(TAU * c) * A : 0;
  const bob = gal ? -8 * A * (0.5 + 0.5 * Math.sin(TAU * c - 0.6)) : -4 * A * Math.abs(Math.sin(TAU * c));
  const pitch = gal ? 5 * A * Math.sin(TAU * c) : 0;
  const hx = -52 - 9 * flex + o.wiggle + 14 * o.lunge, hy = -70 + o.crouch * 10 + bob + pitch;
  const sx = 48 + 9 * flex + 30 * o.lunge, sy = -74 + o.crouch * 26 + bob - pitch + o.brake * 10 - 6 * o.lunge;
  const ph = gal ? { bn: 0, bf: 0.12, fn: 0.5, ff: 0.62 } : { bn: 0, ff: 0.02, bf: 0.5, fn: 0.52 };
  const restB = -52, restF = 48;

  // tail (travelling wave)
  {
    let px = hx - 24, py = hy - 14; const n = 14, seg = 8.5;
    for (let i = 0; i < n; i++) {
      const f = i / (n - 1);
      const a = o.tailBase + o.tailCurl * f + o.tailAmp * Math.sin(o.t * o.tailFreq - i * 0.45) * f;
      const nx = px + Math.cos(a) * seg, ny = py + Math.sin(a) * seg;
      ctx.strokeStyle = i > n - 4 ? DARK : BODY; ctx.lineWidth = 13 - 6 * f;
      line(ctx, px, py, nx, ny); px = nx; py = ny;
    }
  }
  const leg = (ax, ay, restX, u, l1, l2, front, far) => {
    const [ox, oy] = footOff(c + u, o.S, o.L, o.duty);
    const k = ik(ax, ay, restX + ox * A, oy * A, l1, l2);
    ctx.strokeStyle = far ? FAR : BODY;
    ctx.lineWidth = front ? 14 : 18; line(ctx, ax, ay, k.kx, k.ky);
    ctx.lineWidth = front ? 12 : 11; line(ctx, k.kx, k.ky, k.fx, k.fy);
    ctx.fillStyle = far ? FAR : BELLY;
    ctx.beginPath(); ctx.ellipse(k.fx + 3, k.fy - 3, 9, 5.5, 0, 0, TAU); ctx.fill();
  };
  leg(hx + 4, hy + 2, restB + 10, ph.bf, 40, 42, false, true);
  leg(sx + 4, sy + 4, restF + 6, ph.ff, 38, 38, true, true);

  // torso
  {
    const mx = (hx + sx) / 2, my = (hy + sy) / 2, ang = Math.atan2(sy - hy, sx - hx), len = Math.hypot(sx - hx, sy - hy);
    ctx.save(); ctx.translate(mx, my); ctx.rotate(ang);
    ctx.beginPath(); ctx.ellipse(0, 0, len / 2 + 34, 31, 0, 0, TAU);
    ctx.fillStyle = BODY; ctx.fill(); ctx.clip();
    ctx.fillStyle = BELLY; ctx.beginPath(); ctx.ellipse(0, 28, len / 2 + 18, 16, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = DARK; ctx.lineWidth = 6;
    for (let k = 0; k < 4; k++) {
      const x = -len / 2 + 6 + k * 26;
      ctx.beginPath(); ctx.moveTo(x, -34); ctx.quadraticCurveTo(x + 9, -16, x - 1, -2); ctx.stroke();
    }
    const lit = ctx.createLinearGradient(0, -31, 0, 31);
    lit.addColorStop(0, 'rgba(255,230,170,0.25)'); lit.addColorStop(1, 'rgba(60,20,0,0.2)');
    ctx.fillStyle = lit; ctx.fillRect(-200, -40, 400, 80);
    ctx.restore();
  }
  ctx.fillStyle = BODY;
  ctx.beginPath(); ctx.arc(hx + 4, hy + 4, 26, 0, TAU); ctx.fill();
  ctx.strokeStyle = DARK; ctx.lineWidth = 5;
  ctx.beginPath(); ctx.arc(hx + 4, hy + 4, 15, -2.4, -0.9); ctx.stroke();
  leg(hx, hy + 4, restB + 2, ph.bn, 40, 42, false, false);
  ctx.fillStyle = BODY; ctx.beginPath(); ctx.arc(sx + 8, sy + 2, 24, 0, TAU); ctx.fill();

  // neck & head
  const hpx = sx + 30 + o.headDX, hpy = sy - 36 + o.headDY;
  ctx.strokeStyle = BODY; ctx.lineWidth = 32; line(ctx, sx - 2, sy - 4, hpx - 8, hpy + 8);
  leg(sx, sy + 6, restF - 2, ph.fn, 38, 38, true, false);

  ctx.save(); ctx.translate(hpx, hpy); ctx.scale(o.headSq, 2 - o.headSq);
  ear(ctx, 14, -17, 0.35 + o.ear * 0.4, FAR);
  ctx.fillStyle = BODY; ctx.beginPath(); ctx.ellipse(0, 0, 31, 27, 0, 0, TAU); ctx.fill();
  ctx.strokeStyle = DARK; ctx.lineWidth = 3.5;
  line(ctx, -2, -25, 0, -16); line(ctx, 6, -25, 6, -17); line(ctx, -10, -22, -7, -14);
  ear(ctx, -8, -19, 0.05 + o.ear * 0.4, BODY);
  ctx.fillStyle = BELLY;
  ctx.beginPath(); ctx.ellipse(-6, 12, 18, 11, 0, 0, TAU); ctx.fill();
  ctx.beginPath(); ctx.ellipse(19, 9, 14, 10, 0, 0, TAU); ctx.fill();
  const eye = (ex, ey, sxs, inner) => {
    if (o.dizzy > 0.5) {
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(ex, ey, 7.5 * sxs, 7.5, 0, 0, TAU); ctx.fill();
      ctx.strokeStyle = '#2a1408'; ctx.lineWidth = 1.6; spiral(ctx, ex, ey, 7, o.t * 9);
      return;
    }
    const op = o.open;
    if (op < 0.15) {
      ctx.strokeStyle = '#2a1408'; ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.moveTo(ex - 7 * sxs, ey - 2); ctx.lineTo(ex + 6 * sxs, ey + 1); ctx.lineTo(ex - 5 * sxs, ey + 4); ctx.stroke();
      return;
    }
    ctx.save(); ctx.translate(ex, ey); ctx.scale(sxs, 1);
    ctx.beginPath(); ctx.ellipse(0, 0, 7.5, 7.5 * op, 0, 0, TAU);
    ctx.fillStyle = '#d6e36a'; ctx.fill();
    ctx.save(); ctx.clip();
    ctx.fillStyle = '#1b1410'; ctx.beginPath(); ctx.ellipse(1.8, 0, o.pupil * 0.5, 7, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(3.2, -2.6 * op, 1.6, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = '#3a2010'; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.restore();
    const tilt = o.brow * 5, raise = Math.max(0, -o.brow) * 4;
    ctx.strokeStyle = DARK; ctx.lineWidth = 2.6;
    if (inner > 0) line(ctx, ex - 7 * sxs, ey - 11 - raise - tilt * 0.3, ex + 6 * sxs, ey - 11 - raise + tilt);
    else line(ctx, ex - 5 * sxs, ey - 11 - raise + tilt, ex + 5 * sxs, ey - 11 - raise - tilt * 0.3);
  };
  eye(9, -4, 1, 1);
  eye(24, -5, 0.7, -1);
  ctx.fillStyle = PINK; ctx.beginPath(); ctx.moveTo(26, 0); ctx.lineTo(33, 0); ctx.lineTo(30, 5); ctx.fill();
  if (o.mo > 0.05) { ctx.fillStyle = '#5a1e1e'; ctx.beginPath(); ctx.ellipse(27, 14, 3.6, 4.5 * o.mo, 0, 0, TAU); ctx.fill(); }
  const m = o.mouth;
  ctx.strokeStyle = '#4a2010'; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(30, 5); ctx.lineTo(29, 10);
  ctx.moveTo(21, 12 - m * 2); ctx.quadraticCurveTo(25, 12 + m * 3, 29, 10); ctx.quadraticCurveTo(32, 12 + m * 3, 35, 11 - m * 2); ctx.stroke();
  const ws = Math.sin(o.t * 3) * 1.5;
  ctx.strokeStyle = 'rgba(255,246,230,0.85)'; ctx.lineWidth = 1;
  line(ctx, 24, 8, 54, 1 + ws); line(ctx, 24, 10, 56, 9 + ws); line(ctx, 24, 12, 53, 17 + ws);
  ctx.restore();

  if (o.dizzy > 0.01) {
    ctx.fillStyle = `rgba(255,225,90,${o.dizzy})`;
    for (let k = 0; k < 3; k++) {
      const a = o.t * 5 + (k * TAU) / 3;
      starShape(ctx, hpx + Math.cos(a) * 34, hpy - 40 + Math.sin(a) * 8, 6);
    }
  }
  if (o.bonk > 0.01) {
    ctx.strokeStyle = `rgba(255,240,150,${o.bonk})`; ctx.lineWidth = 3;
    for (let k = 0; k < 6; k++) {
      const a = -1.2 + k * 0.45, r1 = 36 + (1 - o.bonk) * 10, r2 = r1 + 12;
      line(ctx, hpx + 20 + Math.cos(a) * r1, hpy + Math.sin(a) * r1, hpx + 20 + Math.cos(a) * r2, hpy + Math.sin(a) * r2);
    }
  }
  ctx.restore();
  return [o.x + o.dir * hpx, o.y + hpy];
}

export default {
  title: 'Cat Chasing Mouse',
  duration: 12,
  note: 'Legs use two-bone IK toward foot targets whose gait cycle is locked to distance travelled (no foot sliding); tails are travelling sine waves, and a timeline of eased beats drives the chase, skid, bonk and retreat.',
  render(ctx, t, W, H) {
    drawRoom(ctx, t, W, H);

    // running mouse
    if (t < 3.2) {
      const mx = -60 + 440 * (t - 0.3);
      if (mx > -120) {
        const near = ease((mx - (HOLE_X - 70)) / 60);
        ctx.save(); ctx.beginPath(); ctx.rect(-200, 0, HOLE_X + 200, H); ctx.clip();
        drawMouse(ctx, mx, MOUSE_Y - 8 * near, 1, ((mx + 60) * 0.5) / 22, 1, t, 1 - 0.1 * near);
        ctx.restore();
      }
    }
    // peeking mouse
    const e1 = pulse(t, 4.75, 4.95, 5.28, 5.36), e2 = pulse(t, 8.9, 9.25, 10.55, 10.85);
    const e = Math.max(e1, e2);
    if (e > 0.001) {
      ctx.save(); ctx.beginPath(); ctx.rect(HOLE_X - 200, 0, 204, H); ctx.clip();
      drawPeek(ctx, HOLE_X + 30 - 46 * e, MOUSE_Y - 2, t, e2 > e1);
      ctx.restore();
    }

    // cat state
    let cx, cyc, gait, amp, S, L, duty;
    if (t < W_T0) { gait = 'gallop'; S = 80; L = 26; duty = 0.4; cx = catRunX(t); cyc = ((cx - C_X0) * duty) / S; amp = catRunSpeed(t) / C_V; }
    else { gait = 'trot'; S = 60; L = 14; duty = 0.5; const d = walkDist(t); cx = C_STOP - d; cyc = (d * duty) / S; amp = walkSpeed(t) / W_V; }
    const te = ramp(t, 7.2, 7.6), cs = Math.cos(Math.PI * te);
    const dir = cs >= 0 ? Math.max(cs, 0.12) : Math.min(cs, -0.12);
    const lunge = ramp(t, 5.15, 5.4) - 1.25 * ramp(t, 5.45, 5.85) + 0.25 * ramp(t, 5.85, 6.3);
    const crouch = ramp(t, 3.4, 3.9) * (1 - ramp(t, 5.05, 5.3));
    const brake = pulse(t, C_TA, C_TA + 0.15, C_TS, C_TS + 0.3);
    const wiggle = Math.sin(t * 28) * 3 * pulse(t, 4.1, 4.2, 4.6, 4.75);
    const dizzy = pulse(t, 5.5, 5.6, 6.9, 7.05);
    const shake = Math.sin(t * 50) * 4 * pulse(t, 6.95, 7.0, 7.2, 7.25);
    let headDX = 8 * crouch + 12 * lunge + Math.sin(t * 6) * 4 * dizzy + shake;
    let headDY = 14 * crouch - 14 * lunge + Math.cos(t * 6) * 3 * dizzy;
    const headSq = 1 - 0.18 * pulse(t, 5.38, 5.42, 5.5, 5.65);
    const bonk = pulse(t, 5.4, 5.43, 5.5, 5.75);

    let open = 0.9, brow = 0.6, pupil = 3, earP = -0.4, mouth = -0.2, mo = 0;
    const sk = pulse(t, C_TA - 0.05, C_TA + 0.1, C_TS, C_TS + 0.3);
    open = lerp(open, 1.2, sk); brow = lerp(brow, -0.5, sk); mo = lerp(mo, 0.6, sk); earP = lerp(earP, 0.2, sk);
    const pe = pulse(t, 3.6, 3.9, 4.75, 4.85);
    open = lerp(open, 0.65, pe); brow = lerp(brow, 0.4, pe); pupil = lerp(pupil, 5, pe); earP = lerp(earP, 0.5, pe); mouth = lerp(mouth, 0, pe); mo = lerp(mo, 0, pe);
    const no = pulse(t, 4.8, 4.9, 5.4, 5.45);
    open = lerp(open, 1.25, no); pupil = lerp(pupil, 6.5, no); earP = lerp(earP, 0.7, no); brow = lerp(brow, -0.3, no); mo = lerp(mo, 0.3, no);
    const im = pulse(t, 5.42, 5.45, 5.55, 5.62);
    open = lerp(open, 0.05, im); brow = lerp(brow, 0.6, im); mouth = lerp(mouth, -0.6, im);
    earP = lerp(earP, -0.7, dizzy); mo = lerp(mo, 0.35 + 0.15 * Math.sin(t * 8), dizzy); mouth = lerp(mouth, Math.sin(t * 7) * 0.6, dizzy);
    const an = ramp(t, 7.05, 7.4);
    open = lerp(open, 0.55, an); brow = lerp(brow, 0.9, an); mouth = lerp(mouth, -0.7, an); earP = lerp(earP, -0.2, an); pupil = lerp(pupil, 3, an); mo = lerp(mo, 0, an);
    open *= 1 - blink(t);

    let tailBase = 3.38, tailCurl = 0.5, tailAmp = 0.25, tailFreq = 9;
    const st = Math.max(pe, no);
    tailBase = lerp(tailBase, 2.8, st); tailCurl = lerp(tailCurl, 0.9, st); tailAmp = lerp(tailAmp, 0.35 + 0.25 * no, st);
    tailBase = lerp(tailBase, 2.55, dizzy); tailCurl = lerp(tailCurl, 0.3, dizzy); tailAmp = lerp(tailAmp, 0.1, dizzy);
    tailBase = lerp(tailBase, 4.35, an); tailCurl = lerp(tailCurl, 0.7, an); tailAmp = lerp(tailAmp, 0.35, an);
    if (pe > 0 || no > 0) tailFreq = 7;
    if (an > 0.5) tailFreq = 5;

    // speed streaks behind galloping cat
    if (t < C_TS) {
      const a = 0.35 * clamp(catRunSpeed(t) / C_V, 0, 1);
      ctx.strokeStyle = `rgba(255,240,220,${a})`; ctx.lineWidth = 2;
      for (const s of STREAKS) {
        const off = ((t * 3 + s.o) % 1) * 40;
        line(ctx, cx - 130 - off, CAT_Y + s.dy, cx - 130 - off - s.len, CAT_Y + s.dy);
      }
    }

    const [hx, hy] = drawCat(ctx, {
      x: cx, y: CAT_Y, dir, cycles: cyc, gait, amp: clamp(amp, 0, 1), S, L, duty, t,
      crouch, brake, wiggle, lunge, headDX, headDY, headSq, open, pupil, brow, mouth, mo,
      ear: earP, tailBase, tailCurl, tailAmp, tailFreq, dizzy, bonk,
    });

    // skid dust
    for (let k = 0; k < 13; k++) {
      const tk = C_TA + k * 0.05;
      if (tk >= C_TS || t < tk) continue;
      const age = t - tk;
      if (age > 0.7) continue;
      const a = 0.35 * (1 - age / 0.7), r = 5 + age * 28;
      ctx.fillStyle = `rgba(225,195,155,${a})`;
      const bx = catRunX(tk);
      ctx.beginPath(); ctx.arc(bx + 50 + age * 25, CAT_Y - 4 - age * 18, r, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.arc(bx - 50 - age * 15, CAT_Y - 4 - age * 14, r * 0.8, 0, TAU); ctx.fill();
    }

    // "!" when the cat spots the mouse
    const ex = pulse(t, 4.82, 4.92, 5.1, 5.2);
    if (ex > 0.01) {
      const sc = ex * (1 + 0.25 * Math.sin(Math.min(1, (t - 4.82) / 0.2) * Math.PI));
      ctx.save(); ctx.translate(hx - 10, hy - 70); ctx.scale(sc, sc);
      ctx.fillStyle = '#ffe14d'; ctx.strokeStyle = '#5a3a00'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(-6, -26); ctx.lineTo(6, -26); ctx.lineTo(3, 4); ctx.lineTo(-3, 4); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(0, 13, 5, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.restore();
    }

    const vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.95);
    vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(10,0,10,0.45)');
    ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  },
};