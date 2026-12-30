// Scene 3 – The Forgotten Temple (1:35–2:20)
import { H, W, backdrop, cam, clamp, dot, ease, glow, lerp, motes, ramp, wash } from '../draw.js';
import { AARAV, person, silhouette } from '../people.js';
import { makeScene } from '../scene.js';
import { emblem, himalaya, symbolDisc, templeHall } from '../world.js';

// A narrow cave whose walls are carved; only the torch shows them.
function cave(ctx, T, torchX) {
  backdrop(ctx, [
    [0, '#060507'],
    [1, '#0d0b0a'],
  ]);
  // carvings on the back wall
  for (let i = 0; i < 7; i++) symbolDisc(ctx, i, 150 + i * 170, 250 + Math.sin(i * 2.1) * 40, 44, 0, T);
  ctx.strokeStyle = '#2a2622';
  ctx.lineWidth = 4;
  for (let row = 0; row < 2; row++) {
    ctx.beginPath();
    for (let x = 0; x <= W; x += 40) ctx.lineTo(x, 400 + row * 34 + (Math.floor(x / 40) % 2 ? 14 : 0));
    ctx.stroke();
  }
  // the torch lights a pool of the wall; the rest stays dark
  const dark = ctx.createRadialGradient(torchX, 300, 60, torchX, 300, 520);
  dark.addColorStop(0, 'rgba(60,34,10,0.0)');
  dark.addColorStop(0.5, 'rgba(8,6,5,0.55)');
  dark.addColorStop(1, 'rgba(4,3,4,0.97)');
  ctx.fillStyle = dark;
  ctx.fillRect(-500, -500, W + 1000, H + 1000);
  glow(ctx, torchX, 300, 380, '255,170,80', 0.2);
  // rock: floor, roof and the jagged mouth of the passage
  ctx.fillStyle = '#050405';
  ctx.beginPath();
  ctx.moveTo(-500, -500);
  ctx.lineTo(W + 500, -500);
  ctx.lineTo(W + 500, 90);
  for (let x = W + 40; x >= -40; x -= 80) ctx.lineTo(x, 70 + ((x * 7) % 90) + (Math.floor(x / 80) % 2 ? 60 : 0));
  ctx.lineTo(-500, 90);
  ctx.fill();
  ctx.fillStyle = '#0a0808';
  ctx.beginPath();
  ctx.moveTo(-500, H + 500);
  ctx.lineTo(-500, 590);
  for (let x = -40; x <= W + 40; x += 90) ctx.lineTo(x, 600 - ((x * 5) % 34));
  ctx.lineTo(W + 500, 590);
  ctx.lineTo(W + 500, H + 500);
  ctx.fill();
}

export default makeScene('s03', {
  note: 'THE LAST LIGHT, scene 3: Aarav crosses the Himalayas, finds the cave, and wakes the temple with his pendant.',
  shots: [
    {
      dur: 8, // the peaks in falling snow; one small figure crossing
      draw(ctx, s) {
        cam(ctx, 1.1 - 0.08 * s.k, W / 2, H * 0.5);
        himalaya(ctx, s.T, { snowfall: 1, pan: s.lt * 10, horizon: H * 0.74 });
        // the snow slope he walks along
        ctx.fillStyle = '#e8eef6';
        ctx.beginPath();
        ctx.moveTo(-500, H + 400);
        ctx.lineTo(-500, H * 0.86);
        ctx.quadraticCurveTo(W * 0.4, H * 0.7, W + 500, H * 0.84);
        ctx.lineTo(W + 500, H + 400);
        ctx.fill();
        const x = lerp(W * 0.2, W * 0.52, s.k);
        const y = H * 0.81 - Math.sin((x / W) * Math.PI) * 44;
        ctx.fillStyle = 'rgba(150,170,200,0.5)';
        for (let fx = W * 0.2; fx < x - 10; fx += 26) dot(ctx, fx, H * 0.815 - Math.sin((fx / W) * Math.PI) * 44, 5, 2);
        person(ctx, x, y, 0.62, AARAV, { walk: s.lt * 5.2, lean: 0.18, prop: 'staff', armR: 'forward' }, s.T);
        motes(ctx, s.T, {
          n: 120,
          color: '245,248,255',
          size: 3,
          speed: 0.2,
          dir: 1,
          sway: 80,
          a: 0.9,
          twinkle: false,
          seed: 6,
        });
        wash(ctx, '120,140,170', 0.12);
      },
    },
    {
      dur: 9, // into the cave: the torch finds carvings on the walls
      draw(ctx, s) {
        const x = lerp(W * 0.16, W * 0.7, s.k);
        cam(ctx, 1.06, lerp(W * 0.44, W * 0.56, s.k), H * 0.5);
        cave(ctx, s.T, x + 90);
        person(ctx, x, 600, 1.75, AARAV, { walk: s.lt * 4.2, armR: 'up', prop: 'torch' }, s.T);
        motes(ctx, s.T, { n: 30, color: '255,200,130', size: 2, speed: 0.03, a: 0.5, seed: 1 });
      },
    },
    {
      dur: 10, // the passage opens into an enormous hall
      draw(ctx, s) {
        cam(ctx, 1.25 - 0.25 * ease(s.k), W / 2, lerp(H * 0.62, H * 0.5, ease(s.k)));
        templeHall(ctx, s.T, { warm: 0.2 + 0.1 * s.k });
        person(
          ctx,
          W / 2 - 30 + s.lt * 5,
          H * 0.93,
          0.8,
          silhouette('#070606', AARAV),
          { walk: s.lt < 6 ? s.lt * 4 : undefined, armR: 'up', prop: 'torch' },
          s.T,
        );
        wash(ctx, '6,5,8', 0.25 * (1 - s.k));
      },
    },
    {
      dur: 10, // seven circles carved in the stone, one after another
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#1c1917'],
          [0.5, '#2e2924'],
          [1, '#161312'],
        ]);
        const pan = lerp(-120, 1040, ease(s.k));
        ctx.strokeStyle = 'rgba(0,0,0,0.35)';
        ctx.lineWidth = 3;
        for (let i = 0; i < 40; i++) {
          const x = i * 120 - pan * 1.0 - 400;
          ctx.strokeRect(x, 110 + (i % 2) * 40, 120, 250);
          ctx.strokeRect(x - 60, 400 + (i % 2) * 30, 120, 250);
        }
        for (let i = 0; i < 7; i++) {
          const x = 300 + i * 330 - pan;
          const near = clamp(1 - Math.abs(x - W / 2) / 520);
          symbolDisc(ctx, i, x, H * 0.5, 112, 0, s.T);
          glow(ctx, x, H * 0.5, 240, '255,200,110', 0.12 * near);
        }
        glow(ctx, W / 2, H / 2, 560, '255,180,90', 0.12);
        motes(ctx, s.T, {
          n: Math.floor(80 * ramp(s.lt, 2, 8)),
          color: '255,220,150',
          size: 2.6,
          speed: 0.05,
          a: 0.9,
          seed: 3,
        });
        wash(ctx, '6,5,8', 0.2);
      },
    },
    {
      dur: 8, // the pendant goes into the door; the temple wakes and opens
      draw(ctx, s) {
        const placed = 1.6;
        const awake = ramp(s.lt, placed, placed + 3.2);
        const door = ramp(s.lt, 4.6, 8);
        const shake = s.lt > placed ? (1 - door * 0.5) * 3.5 * Math.min(1, s.lt - placed) : 0;
        cam(ctx, 1.5 + 0.12 * s.k, W / 2 + Math.sin(s.T * 43) * shake, H * 0.5 + Math.cos(s.T * 37) * shake);
        templeHall(ctx, s.T, { awake, door, warm: 0.2 + 0.6 * awake, lit: 0 });
        if (s.lt < placed) emblem(ctx, W / 2, lerp(H * 0.66, H * 0.475, ease(s.lt / placed)), 12, 0.6, s.T);
        person(
          ctx,
          W / 2 - 46,
          H * 0.69,
          0.5,
          silhouette('#080706', AARAV),
          { armR: s.lt < placed + 0.6 ? 'up' : 'down' },
          s.T,
        );
        // dust shaken from the ceiling
        if (s.lt > placed)
          motes(ctx, s.T * 4, {
            n: 90,
            color: '190,170,140',
            size: 2.4,
            speed: 0.05,
            dir: 1,
            sway: 10,
            a: 0.7 * (1 - door * 0.6),
            twinkle: false,
            seed: 9,
          });
      },
    },
  ],

  score(m) {
    m.air(0, 18, 0.1, 520);
    m.air(0, 8.5, 0.05, 1400, 1.5);
    for (let t = 8.6; t < 16.6; t += 0.62) m.drum(t, 0.1, 150, 70, 0.12); // footsteps in the cave
    m.drone(7, 44, [49, 73.4, 98], 0.11, 220);
    m.bell(17.4, 98, 0.26, 7); // the hall
    m.bell(27.2, 130.8, 0.16, 6);
    m.choir(24, 44, [196, 246.9, 293.7], 0.045);
    m.choir(34, 44.2, [392, 493.9], 0.02, [900, 1300]);
    for (let i = 0; i < 7; i++) m.bell(28.2 + i * 1.15, 392 * 2 ** ([0, 2, 4, 5, 7, 9, 11][i] / 12), 0.045, 3);
    m.riser(34.5, 38.6, 82, 196, 0.07);
    m.impact(38.6, 0.7); // the pendant seats itself
    m.sweep(41.4, 3.4, 0.22, 140, 70, 0.7); // stone grinding
    m.drum(41.5, 0.6, 60, 24, 2.5);
    m.pad(38.6, 44.3, [98, 146.8, 196, 293.7], 0.07, 2);
  },
});
