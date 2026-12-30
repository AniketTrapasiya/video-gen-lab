// Scene 8 – The Power of Human Action (5:40–6:30)
import { H, W, backdrop, cam, clamp, dot, ease, glow, lerp, motes, poly, ramp, rays, wash } from '../draw.js';
import {
  AARAV,
  BOY,
  FACES,
  FARMER,
  OLD_MAN,
  OLD_WOMAN,
  VILLAGE_CHILD,
  VILLAGE_WOMAN,
  person,
  portrait,
} from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { birds, lightOrb, river, village } from '../world.js';

const GROUND = H * 0.76;
const bend = (T, phase = 0) => 0.42 + 0.22 * Math.sin(T * 2.6 + phase);

export default makeScene('s08', {
  note: 'THE LAST LIGHT, scene 8: no weapons. The village digs a channel from a clean spring, the river runs clear, and the first light, Karuna, rises.',
  shots: [
    {
      dur: 8, // Aarav speaks to the villagers; they gather round
      draw(ctx, s) {
        cam(ctx, 1.25 + 0.08 * s.k, W * 0.5, H * 0.6);
        village(ctx, s.T, { pan: 60, riverY: H * 0.86, green: 0.05 });
        const gather = ease(clamp(s.lt / 3));
        person(
          ctx,
          lerp(W * 0.86, W * 0.7, gather),
          GROUND,
          1.15,
          FARMER,
          { flip: true, walk: gather < 1 ? s.lt * 4 : undefined },
          s.T,
        );
        person(
          ctx,
          lerp(W * 0.9, W * 0.78, gather),
          GROUND + 6,
          1.15,
          VILLAGE_WOMAN,
          { flip: true, walk: gather < 1 ? s.lt * 4 + 1 : undefined },
          s.T,
        );
        person(ctx, W * 0.6, GROUND + 4, 1.15, OLD_MAN, { flip: true, prop: 'staff', armR: 'forward' }, s.T);
        person(ctx, W * 0.64, GROUND + 10, 1.15, VILLAGE_CHILD, { flip: true, headTilt: -0.3 }, s.T);
        person(
          ctx,
          lerp(W * 0.08, W * 0.22, gather),
          GROUND + 2,
          1.15,
          OLD_WOMAN,
          { walk: gather < 1 ? s.lt * 3 : undefined },
          s.T,
        );
        const talking = s.talk('aarav');
        person(
          ctx,
          W * 0.4,
          GROUND,
          1.3,
          AARAV,
          { armR: talking > 0.15 ? [48, -6 - talking * 16] : 'offer', armL: 'chest' },
          s.T,
        );
        wash(ctx, '90,70,40', 0.08);
      },
    },
    {
      dur: 10, // work: clearing the bank, digging the channel, carrying stone
      draw(ctx, s) {
        const part = Math.min(2, Math.floor(s.lt / 3.34));
        const lt = s.lt - part * 3.34;
        if (part === 0) {
          cam(ctx, 1.3 + 0.03 * lt, W * 0.5, H * 0.64);
          village(ctx, s.T, { pan: 200, riverY: H * 0.8, water: 0.15, green: 0.1 });
          for (const [x, look, ph] of [
            [0.3, VILLAGE_WOMAN, 0],
            [0.46, BOY, 1.4],
            [0.6, FARMER, 2.6],
            [0.74, OLD_WOMAN, 4],
          ]) {
            person(
              ctx,
              W * x,
              H * 0.79,
              1.15,
              look,
              { lean: bend(s.T, ph), armR: 'dig', prop: ph === 1.4 ? 'bottle' : undefined },
              s.T,
            );
          }
        } else if (part === 1) {
          cam(ctx, 1.35 + 0.03 * lt, W * 0.5, H * 0.62);
          village(ctx, s.T, { pan: 320, riverY: H * 0.9, green: 0.15 });
          // the channel being cut: a dark trench with fresh earth piled beside it
          ctx.fillStyle = '#4a3422';
          poly(ctx, [W * 0.2, H * 0.74, W * 0.86, H * 0.7, W * 0.88, H * 0.735, W * 0.2, H * 0.78]);
          ctx.fillStyle = '#8a6a44';
          for (let i = 0; i < 8; i++) dot(ctx, W * (0.24 + i * 0.08), H * 0.725 - (i % 2) * 4, 34, 12);
          person(ctx, W * 0.36, GROUND, 1.2, FARMER, { lean: bend(s.T), armR: 'dig', prop: 'staff' }, s.T);
          person(ctx, W * 0.52, GROUND - 4, 1.2, AARAV, { lean: bend(s.T, 1.6), armR: 'dig', prop: 'staff' }, s.T);
          person(ctx, W * 0.68, GROUND - 8, 1.2, VILLAGE_WOMAN, { lean: bend(s.T, 3), armR: 'dig' }, s.T);
        } else {
          cam(ctx, 1.25 + 0.03 * lt, W * 0.5, H * 0.6);
          village(ctx, s.T, { pan: 430, riverY: H * 0.88, green: 0.2 });
          for (let i = 0; i < 5; i++) {
            const x = ((W * 0.16 + i * 230 + s.lt * 60) % (W * 1.1)) - 40;
            person(
              ctx,
              x,
              GROUND + (i % 2) * 8,
              1.15,
              [AARAV, FARMER, VILLAGE_WOMAN, BOY, OLD_MAN][i],
              { walk: s.T * 4 + i * 1.3, armR: 'chest', armL: 'chest', prop: 'stone' },
              s.T,
            );
          }
        }
        wash(ctx, '255,190,110', 0.06);
      },
    },
    {
      dur: 10, // clean water runs down the new channel and into the river
      draw(ctx, s) {
        const flow = ramp(s.lt, 0.8, 5);
        cam(ctx, 1.08 + 0.08 * s.k, W * 0.5, H * 0.56);
        backdrop(ctx, [
          [0, '#b9d2e2'],
          [1, '#d8c9a0'],
        ]);
        // hillside with the spring, the channel coming toward us
        ctx.fillStyle = '#8a9a6a';
        poly(ctx, [-500, 300, 500, 150, W + 500, 280, W + 500, H, -500, H]);
        ctx.fillStyle = '#6e5238';
        poly(ctx, [600, 190, 680, 190, 900, H * 0.62, 380, H * 0.62]);
        river(ctx, s.T, {
          y0: H * 0.6,
          y1: H,
          dirty: 1 - ramp(s.lt, 3, 9.5),
          flow: 0.5 + flow,
          sparkle: ramp(s.lt, 4, 9) * 0.8,
        });
        // the stream itself, arriving
        const head = lerp(190, H * 0.62, flow);
        const water = ctx.createLinearGradient(0, 190, 0, H * 0.62);
        water.addColorStop(0, '#bfe6f6');
        water.addColorStop(1, '#5aaad6');
        ctx.fillStyle = water;
        const wAt = (y) => 30 + ((y - 190) / (H * 0.62 - 190)) * 190;
        poly(ctx, [640 - wAt(190), 190, 640 + wAt(190), 190, 640 + wAt(head), head, 640 - wAt(head), head]);
        for (let i = 0; i < 14; i++) {
          const y = 190 + ((s.lt * 0.9 + i / 14) % 1) * (head - 190);
          ctx.strokeStyle = 'rgba(255,255,255,0.6)';
          ctx.lineWidth = 2 + (y - 190) / 90;
          ctx.beginPath();
          ctx.moveTo(640 - wAt(y) * 0.6 + Math.sin(i * 3) * wAt(y) * 0.3, y);
          ctx.lineTo(640 - wAt(y) * 0.6 + Math.sin(i * 3) * wAt(y) * 0.3 + wAt(y) * 0.5, y + 3);
          ctx.stroke();
        }
        glow(ctx, 640, 180, 150, '255,255,255', 0.5);
        if (flow > 0.95) glow(ctx, 640, H * 0.64, 320, '200,240,255', 0.3);
        person(ctx, W * 0.14, H * 0.62, 1.2, FARMER, { armR: 'up' }, s.T);
        person(ctx, W * 0.86, H * 0.62, 1.2, VILLAGE_WOMAN, { flip: true, armR: 'up' }, s.T);
      },
    },
    {
      dur: 10, // a child's question, and his promise
      draw(ctx, s) {
        const reply = 4.6;
        backdrop(ctx, [
          [0, '#a8cbe0'],
          [0.6, '#cfe0c0'],
          [1, '#8aa86a'],
        ]);
        glow(ctx, W * 0.75, H * 0.2, 640, '255,246,214', 0.5);
        if (s.lt < reply) {
          portrait(
            ctx,
            W / 2,
            H * 0.56,
            1.5 + 0.03 * s.lt,
            FACES.child,
            { gaze: [-0.3, -0.8], raise: 0.6, smile: 0.5, mouth: s.talk('child') * 0.8 },
            s.T,
          );
        } else {
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.02 * (s.lt - reply),
            FACES.aarav,
            { gaze: [0.2, 0.6], smile: 0.75, brow: -0.1, mouth: s.talk('aarav') * 0.8 },
            s.T,
          );
        }
      },
    },
    {
      dur: 12, // an old man plants a tree; the light of Karuna rises over the village at sunset
      draw(ctx, s) {
        const rise = ramp(s.lt, 2.5, 10);
        cam(ctx, 1.22 - 0.2 * ease(s.k), W * 0.5, lerp(H * 0.6, H * 0.5, ease(s.k)));
        village(ctx, s.T, { pan: 100, riverY: H * 0.84, water: 1, green: 0.5 + 0.5 * s.k, sunset: 0.75 });
        person(ctx, W * 0.66, GROUND, 1.2, OLD_MAN, { kneel: 1, flip: true, armR: 'dig', prop: 'sapling' }, s.T);
        person(ctx, W * 0.36, GROUND, 1.2, AARAV, { armR: rise > 0.3 ? 'up' : 'down', headTilt: -0.3 }, s.T);
        person(ctx, W * 0.45, GROUND + 6, 1.2, VILLAGE_CHILD, { armR: 'up', headTilt: -0.4 }, s.T);
        person(ctx, W * 0.24, GROUND + 4, 1.2, VILLAGE_WOMAN, { headTilt: -0.3 }, s.T);
        birds(ctx, s.T, { n: 9, y: H * 0.16, colour: '60,30,40', speed: 46 });
        const oy = lerp(GROUND - 80, H * 0.18, ease(rise));
        rays(ctx, W * 0.5, oy, 20, 640, 0.18 * rise, s.T, '255,190,190');
        lightOrb(ctx, 1, W * 0.5, oy, 46 + 20 * rise, ramp(s.lt, 2, 4), s.T);
        motes(ctx, s.T, { n: 90, color: '255,200,190', size: 2.8, speed: 0.06, a: rise, seed: 11 });
      },
    },
  ],

  score(m) {
    m.pad(0, 49, [146.8, 220, 293.7], 0.05, 3);
    m.pad(18, 49, [146.8, 185, 220, 293.7, 370], 0.04, 4);
    m.tanpura(0, 38, 146.8, 0.04);
    // work rhythm through the montage
    for (let t = 8; t < 18; t += 0.5) m.drum(t, t % 1 === 0 ? 0.16 : 0.09, t % 1 === 0 ? 120 : 190, 80, 0.16);
    const flute = [
      [0, 0, 1],
      [1, 2, 1],
      [2, 4, 2],
      [4, 5, 1],
      [5, 4, 1],
      [6, 2, 2],
      [8, 4, 1],
      [9, 5, 1],
      [10, 7, 3],
      [13, 5, 1],
      [14, 4, 1],
      [15, 2, 3],
    ];
    m.melody('flute', 8.5, flute, { root: 293.7, scale: SCALES.yaman, beat: 0.55, gain: 0.07 });
    m.air(18.8, 38, 0.07, 2400, 1.2); // water
    m.sweep(18.8, 1.4, 0.14, 800, 3600, 1);
    for (let i = 0; i < 9; i++) m.bell(22 + i * 0.5, 1174.7 * 2 ** (SCALES.yaman[(i * 3) % 7] / 12), 0.022, 1.6); // sparkle, laughter
    m.melody(
      'flute',
      28.5,
      [
        [0, 7, 2],
        [2, 9, 2],
        [4, 8, 4],
        [9, 7, 2],
        [11, 5, 5],
      ],
      { root: 293.7, scale: SCALES.yaman, beat: 0.7, gain: 0.05 },
    );
    // the light rises
    m.theme('flute', 39.5, { root: 293.7, beat: 0.52, gain: 0.06 }); // Karuna rises on the theme
    m.riser(40, 46, 146.8, 293.7, 0.04);
    m.choir(40, 49, [293.7, 370, 440], 0.045);
    m.bell(42, 587.3, 0.1, 6);
    m.bell(46, 293.7, 0.16, 5);
  },
});
