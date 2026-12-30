// Scene 1 – The World Has Forgotten God (0:00–0:50)
import { H, W, backdrop, cam, clamp, dot, ease, glow, lerp, motes, poly, ramp, wash } from '../draw.js';
import { FACES, GIRL, MOTHER, crowd, person, portrait } from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { city, earth, river, stars, street, tree } from '../world.js';

// A forest cut down, and a temple nobody visits any more.
function ruins(ctx, T) {
  backdrop(ctx, [
    [0, '#2b3038'],
    [0.6, '#5a5c5e'],
    [1, '#77705f'],
  ]);
  glow(ctx, W * 0.3, H * 0.4, 420, '190,180,160', 0.3);
  const ground = ctx.createLinearGradient(0, H * 0.6, 0, H);
  ground.addColorStop(0, '#5c5446');
  ground.addColorStop(1, '#2c2822');
  ctx.fillStyle = ground;
  ctx.fillRect(-500, H * 0.6, W + 1000, H);
  // the temple: a cracked tower, a porch with fallen pillars
  const tx = W * 0.66;
  const base = H * 0.66;
  ctx.fillStyle = '#3c3832';
  ctx.fillRect(tx - 150, base - 150, 300, 150);
  let w = 190;
  let y = base - 150;
  for (let i = 0; i < 7; i++) {
    const h = 34 - i * 2;
    ctx.fillStyle = i % 2 ? '#39352f' : '#433e37';
    ctx.fillRect(tx - w / 2 + (i > 4 ? 8 : 0), y - h, w, h);
    y -= h;
    w *= 0.8;
  }
  ctx.fillStyle = '#2a2723';
  poly(ctx, [tx - 14, y, tx + 26, y, tx + 20, y - 26, tx + 2, y - 12]); // broken finial
  ctx.fillStyle = '#16140f';
  ctx.fillRect(tx - 34, base - 104, 68, 104);
  ctx.strokeStyle = '#1a1814';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(tx + 40, y + 20);
  for (const [dx, dy] of [
    [26, 60],
    [44, 100],
    [30, 150],
    [52, 210],
  ])
    ctx.lineTo(tx + dx, y + dy);
  ctx.stroke();
  for (const [px, tall, fallen] of [
    [-230, 150, 0],
    [-196, 96, 0],
    [200, 130, 0],
    [250, 70, 0],
    [-90, 0, 1],
  ]) {
    ctx.fillStyle = '#4a453d';
    if (fallen) {
      ctx.save();
      ctx.translate(tx + px, base + 40);
      ctx.rotate(-0.12);
      ctx.fillRect(-90, -16, 180, 32);
      ctx.restore();
    } else {
      ctx.fillRect(tx + px - 15, base - tall, 30, tall);
      ctx.fillStyle = '#3a362f';
      poly(ctx, [
        tx + px - 15,
        base - tall,
        tx + px + 15,
        base - tall + 12,
        tx + px + 15,
        base - tall + 24,
        tx + px - 15,
        base - tall + 14,
      ]);
    }
  }
  // stumps of the forest, and the last dead trees
  for (let i = 0; i < 16; i++) {
    const x = ((i * 173) % 1400) - 60;
    const depth = 0.4 + ((i * 37) % 60) / 100;
    const sy = H * 0.64 + depth * 210;
    ctx.fillStyle = '#3a2e22';
    ctx.fillRect(x - 13 * depth, sy - 26 * depth, 26 * depth, 26 * depth);
    ctx.fillStyle = '#8a7658';
    dot(ctx, x, sy - 26 * depth, 13 * depth, 5 * depth);
  }
  tree(ctx, W * 0.12, H * 0.76, 1.5, 0, T);
  tree(ctx, W * 0.34, H * 0.7, 1.0, 0, T, 2);
  tree(ctx, W * 0.93, H * 0.8, 1.7, 0, T, 4);
  // wind carrying dust through the pillars
  motes(ctx, T * 3, { n: 70, color: '200,190,170', size: 2.2, speed: 0.04, dir: 1, sway: 300, a: 0.45, seed: 8 });
  wash(ctx, '20,26,40', 0.22);
}

export default makeScene('s01', {
  note: 'THE LAST LIGHT, scene 1: a world that has lost its stars. Earth from space, the smog city, the dying river, the abandoned temple, and a child asking why the sky is empty.',
  shots: [
    {
      dur: 7, // black, a heartbeat, then Earth under dark clouds as we fall toward India
      draw(ctx, s) {
        stars(ctx, s.T, ramp(s.lt, 1.5, 4));
        const r = lerp(120, 380, ease(s.k));
        ctx.globalAlpha = ramp(s.lt, 1.8, 4.5);
        earth(ctx, W / 2, H / 2 + 20 * s.k, r, s.T, { dark: 0.3 + 0.25 * s.k });
        ctx.globalAlpha = 1;
        // heartbeat: a faint red pulse in the dark
        const beat = Math.max(0, 1 - ((s.lt + 1) % 1.5) * 3);
        glow(ctx, W / 2, H / 2, 300, '160,20,20', 0.16 * beat * (1 - s.k));
      },
    },
    {
      dur: 8, // the futuristic city from the air, factories pouring smoke
      draw(ctx, s) {
        cam(ctx, 1.12 - 0.08 * s.k, W / 2, H / 2 + 10);
        city(ctx, s.T, { pan: s.lt * 22 });
        wash(ctx, '20,30,48', 0.2);
      },
    },
    {
      dur: 8, // the river: one drop falls, and waste drifts past
      draw(ctx, s) {
        cam(ctx, 1 + 0.07 * s.k, W / 2, H / 2);
        backdrop(ctx, [
          [0, '#3a4048'],
          [1, '#4a4a42'],
        ]);
        // dead reeds on the far bank
        ctx.fillStyle = '#3a3428';
        ctx.fillRect(-500, 0, W + 1000, 150);
        ctx.strokeStyle = '#5a5038';
        ctx.lineWidth = 3;
        for (let i = 0; i < 60; i++) {
          const x = i * 23 - 30;
          ctx.beginPath();
          ctx.moveTo(x, 150);
          ctx.lineTo(x + Math.sin(i * 3 + s.T * 0.8) * 14, 86 - ((i * 31) % 40));
          ctx.stroke();
        }
        river(ctx, s.T, { y0: 140, dirty: 1, flow: 0.7 });
        // the drop and its rings
        const hit = 1.1;
        if (s.lt < hit) {
          ctx.fillStyle = 'rgba(210,225,235,0.9)';
          dot(ctx, W * 0.5, lerp(-40, H * 0.56, (s.lt / hit) ** 2), 6, 13);
        } else {
          for (let i = 0; i < 3; i++) {
            const k = (s.lt - hit - i * 0.4) / 2.6;
            if (k <= 0 || k >= 1) continue;
            ctx.strokeStyle = `rgba(215,225,225,${0.6 * (1 - k)})`;
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.ellipse(W * 0.5, H * 0.56, 20 + k * 230, 6 + k * 62, 0, 0, Math.PI * 2);
            ctx.stroke();
          }
        }
        wash(ctx, '16,22,34', 0.25);
      },
    },
    {
      dur: 9, // stumps where the forest stood, and the abandoned temple
      draw(ctx, s) {
        cam(ctx, 1.02 + 0.1 * s.k, lerp(W * 0.42, W * 0.6, ease(s.k)), H * 0.52);
        ruins(ctx, s.T);
      },
    },
    {
      dur: 10, // a street of people lost in their screens; a girl looks up
      draw(ctx, s) {
        const close = ramp(s.lt, 3.4, 4.2);
        if (close < 1) {
          cam(ctx, 1 + 0.12 * ease(s.lt / 4), W * 0.5, H * 0.56);
          street(ctx, s.T, { power: 0.9 });
          crowd(ctx, s.T, { n: 16, y: H * 0.86, scale: 0.95, phones: 0.8, seed: 3 });
          person(
            ctx,
            W * 0.56,
            H * 0.97,
            1.5,
            MOTHER,
            { flip: true, armR: 'phone', prop: 'phone', headTilt: 0.3 },
            s.T,
          );
          person(ctx, W * 0.46, H * 0.97, 1.5, GIRL, { headTilt: -0.5 }, s.T);
          crowd(ctx, s.T, { n: 5, y: H * 1.06, scale: 1.5, phones: 1, seed: 9 });
          wash(ctx, '14,20,34', 0.25);
        }
        if (close > 0) {
          ctx.globalAlpha = close;
          backdrop(ctx, [
            [0, '#0d1220'],
            [1, '#232a3a'],
          ]);
          glow(ctx, W * 0.5, H * 0.2, 520, '90,130,190', 0.25);
          portrait(
            ctx,
            W / 2,
            H * 0.5,
            1.5 + 0.08 * s.k,
            FACES.girl,
            {
              gaze: [0.1, -0.9],
              raise: 0.7,
              brow: -0.7,
              mouth: s.talk('child') * 0.8,
              light: ['120,170,230', 0.16, 0, -120],
            },
            s.T,
          );
          ctx.globalAlpha = 1;
        }
      },
    },
    {
      dur: 8, // into her eyes, where there are no stars, and down into darkness
      from: 'cut',
      draw(ctx, s) {
        const z = lerp(1.6, 6.2, ease(s.k));
        backdrop(ctx, [
          [0, '#0d1220'],
          [1, '#232a3a'],
        ]);
        // keep her left eye in the middle of the frame as we close in
        portrait(
          ctx,
          W / 2 + 44 * z,
          H * 0.5 + (22 - 60 * (1 - s.k)) * z * 0.4 + 60 * (1 - s.k),
          z,
          FACES.girl,
          { gaze: [0.1 * (1 - s.k), -0.9 * (1 - s.k)], raise: 0.7, brow: -0.7, open: 1.1 },
          s.T,
        );
        wash(ctx, '2,3,8', clamp(ramp(s.lt, 3.5, 7.4)));
      },
    },
  ],

  score(m) {
    for (const t of [0.4, 1.9, 3.4, 4.9, 6.4]) m.heartbeat(t, 0.7);
    m.drone(1.5, 49, [55, 55.3, 82.4], 0.13, 240);
    m.air(6.5, 32, 0.05, 420);
    m.thunder(7.2, 0.4);
    m.thunder(23.4, 0.3);
    m.sweep(16.05, 0.5, 0.2, 1800, 500, 4); // the drop
    // bansuri: a slow, falling phrase in Bhairav
    const phrase = [
      [0, 11, 3],
      [3.5, 10, 1.5],
      [5, 8, 4],
      [10, 7, 2],
      [12, 8, 1],
      [13, 5, 5],
      [20, 4, 2],
      [22, 5, 1.5],
      [24, 3, 6],
      [32, 4, 2],
      [34, 1, 2],
      [36, 0, 7],
    ];
    m.melody('flute', 10, phrase, { root: 196, scale: SCALES.bhairav, beat: 0.8, gain: 0.085 });
    m.pad(22, 48, [98, 146.8, 196], 0.05, 4); // cello
    m.pad(32, 48.5, [73.4, 110, 174.6], 0.045, 5);
    m.bell(42.2, 196, 0.1, 5);
  },
});
