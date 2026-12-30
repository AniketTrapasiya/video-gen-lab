// Forward kinematics walk cycle: each joint angle is a periodic function of the gait phase.
const deg = (d) => (d * Math.PI) / 180;

function limb(ctx, x, y, a1, l1, a2, l2) {
  const kx = x + Math.sin(a1) * l1,
    ky = y + Math.cos(a1) * l1;
  const ex = kx + Math.sin(a1 + a2) * l2,
    ey = ky + Math.cos(a1 + a2) * l2;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(kx, ky);
  ctx.lineTo(ex, ey);
  ctx.stroke();
  return [ex, ey];
}

function drawPerson(ctx, x, groundY, phase, scale, colors) {
  const s = scale;
  const bob = Math.abs(Math.cos(phase)) * 6 * s; // hips rise at mid-stance
  const hipX = x,
    hipY = groundY - 190 * s + bob;
  const shoulderY = hipY - 120 * s;

  const legs = (p) => {
    const thigh = deg(28) * Math.sin(p);
    // knee bends most while the leg swings forward
    const knee = -deg(10) - deg(50) * Math.max(0, Math.sin(p + deg(70)));
    return [thigh, knee];
  };
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';

  const side = (p, color, back) => {
    ctx.strokeStyle = color;
    ctx.lineWidth = 22 * s;
    const [th, kn] = legs(p);
    limb(ctx, hipX, hipY, th, 95 * s, kn, 95 * s);
    ctx.lineWidth = 16 * s;
    const arm = -deg(30) * Math.sin(p);
    limb(
      ctx,
      hipX + (back ? -4 : 4) * s,
      shoulderY + 10 * s,
      arm,
      70 * s,
      -deg(20) - deg(15) * Math.max(0, -Math.sin(p)),
      65 * s,
    );
  };

  side(phase + Math.PI, colors.back, true); // far side
  ctx.strokeStyle = colors.body;
  ctx.lineWidth = 34 * s;
  ctx.beginPath();
  ctx.moveTo(hipX, hipY);
  ctx.lineTo(hipX + 6 * s, shoulderY);
  ctx.stroke();
  ctx.fillStyle = colors.skin;
  ctx.beginPath();
  ctx.arc(hipX + 10 * s, shoulderY - 40 * s, 28 * s, 0, Math.PI * 2);
  ctx.fill();
  side(phase, colors.front, false); // near side
}

export default {
  id: 'walk',
  title: '5. Human walking',
  duration: 8,
  note: 'Level 5: a human body as a skeleton. Hips, knees and arms follow phase-shifted sine waves; the ground scrolls at the speed the feet push, so the feet do not slide.',
  render(ctx, t, W, H) {
    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#cfe8ff');
    sky.addColorStop(1, '#f7f1e3');
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, W, H);

    const groundY = H * 0.82;
    const stride = 2 * 95 * Math.sin(deg(28)) * 2; // ground covered per gait cycle (approx.)
    const cadence = 1.0; // cycles per second
    const phase = t * cadence * Math.PI * 2;
    const scroll = t * cadence * stride;

    // parallax background
    ctx.fillStyle = '#b8c9b0';
    for (let i = -1; i < 8; i++) {
      const x = i * 220 - ((scroll * 0.3) % 220);
      ctx.beginPath();
      ctx.moveTo(x, groundY);
      ctx.lineTo(x + 110, groundY - 160);
      ctx.lineTo(x + 220, groundY);
      ctx.fill();
    }
    ctx.fillStyle = '#6b8f5e';
    ctx.fillRect(0, groundY, W, H - groundY);
    ctx.fillStyle = '#577a4b';
    for (let i = -1; i < 30; i++) {
      const x = i * 60 - (scroll % 60);
      ctx.fillRect(x, groundY + 10, 30, 6);
    }

    drawPerson(ctx, W * 0.45, groundY, phase, 1, {
      body: '#3a5ba0',
      front: '#2b2d42',
      back: '#4a4e69',
      skin: '#e0ac69',
    });
  },
};
