// Scene 7 – The First Test: Saving the Innocent (4:50–5:40)
import { H, W, backdrop, cam, clamp, ease, glow, lerp, motes, ramp, wash } from '../draw.js';
import { AARAV, BOY, FACES, FARMER, OLD_MAN, VILLAGE_CHILD, VILLAGE_WOMAN, person, portrait } from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { palm, portal, village } from '../world.js';

const GROUND = H * 0.76; // where people stand, just above the riverbank

export default makeScene('s07', {
  note: 'THE LAST LIGHT, scene 7: a poisoned river, a thirsty village, and a child who gives away her last water. Aarav learns what compassion is.',
  shots: [
    {
      dur: 8, // a golden portal opens at the edge of the village; Aarav steps through
      draw(ctx, s) {
        cam(ctx, 1.12 - 0.1 * s.k, W * 0.46, H * 0.52);
        village(ctx, s.T, { pan: 40 - s.lt * 5 });
        const open = ramp(s.lt, 0.3, 1.8) * (1 - ramp(s.lt, 5.6, 7.4));
        portal(ctx, W * 0.24, GROUND - 130, 150, s.T, open);
        const out = ramp(s.lt, 2, 5.2);
        ctx.globalAlpha = ramp(s.lt, 1.8, 2.6);
        person(ctx, lerp(W * 0.24, W * 0.42, out), GROUND, 1.25, AARAV, { walk: out < 1 ? s.lt * 4 : undefined }, s.T);
        ctx.globalAlpha = 1;
        wash(ctx, '90,70,40', 0.14);
      },
    },
    {
      dur: 8, // the poisoned river; people struggling for a little water
      draw(ctx, s) {
        cam(ctx, 1.02 + 0.06 * s.k, W * 0.52, H * 0.56);
        village(ctx, s.T, { pan: s.lt * 8, riverY: H * 0.74 });
        person(
          ctx,
          W * 0.56,
          H * 0.74,
          1.15,
          VILLAGE_WOMAN,
          { lean: 0.5 + 0.08 * Math.sin(s.T * 1.5), armR: 'dig', prop: 'pot' },
          s.T,
        );
        person(ctx, W * 0.72, H * 0.73, 1.1, FARMER, { armR: 'face', headTilt: 0.3 }, s.T);
        person(ctx, W * 0.83, H * 0.74, 1.1, BOY, { sit: 1 }, s.T);
        person(ctx, W * 0.93, H * 0.735, 1.1, OLD_MAN, { sit: 1, flip: true }, s.T);
        person(
          ctx,
          W * 0.24,
          H * 0.74,
          1.4,
          AARAV,
          { armR: s.speaking('aarav') ? 'offer' : 'down', headTilt: 0.1 },
          s.T,
        );
        wash(ctx, '90,70,40', 0.16);
      },
    },
    {
      dur: 8, // an old woman beside her empty pot
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#9a8c70'],
          [0.6, '#b8a480'],
          [1, '#8a6e48'],
        ]);
        glow(ctx, W * 0.75, H * 0.2, 600, '255,236,196', 0.4);
        // the dry pot, out of focus beside her
        ctx.fillStyle = 'rgba(120,62,34,0.85)';
        ctx.beginPath();
        ctx.ellipse(W * 0.88, H * 0.82, 130, 120, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = 'rgba(40,22,12,0.9)';
        ctx.beginPath();
        ctx.ellipse(W * 0.88, H * 0.7, 70, 20, 0, 0, Math.PI * 2);
        ctx.fill();
        portrait(
          ctx,
          W * 0.46,
          H * 0.55,
          1.45 + 0.04 * s.k,
          FACES.oldwoman,
          {
            brow: -0.85,
            gaze: [0.3, 0.3],
            open: 0.8,
            mouth: s.talk('oldwoman') * 0.75,
            smile: -0.3,
            tear: ramp(s.lt, 4, 8) * 0.7,
          },
          s.T,
        );
        wash(ctx, '90,70,40', 0.1);
      },
    },
    {
      dur: 10, // a small girl gives her last clean water to an old man; Aarav kneels beside her
      draw(ctx, s) {
        cam(ctx, 1.5 + 0.08 * s.k, W * 0.52, H * 0.6);
        village(ctx, s.T, { pan: 120, riverY: H * 0.84 });
        const reach = ramp(s.lt, 0.8, 2.6);
        person(ctx, W * 0.64, GROUND, 1.2, OLD_MAN, { sit: 1, flip: true, armR: reach > 0.9 ? 'offer' : 'down' }, s.T);
        const cx = lerp(W * 0.44, W * 0.55, ease(clamp(s.lt / 2)));
        person(
          ctx,
          cx,
          GROUND,
          1.2,
          VILLAGE_CHILD,
          { walk: s.lt < 2 ? s.lt * 6 : undefined, armR: reach > 0.3 ? 'offer' : 'chest', prop: 'bottle' },
          s.T,
        );
        const arrive = ramp(s.lt, 3.4, 5.4);
        if (arrive > 0) {
          person(
            ctx,
            lerp(W * 0.2, W * 0.44, ease(arrive)),
            GROUND,
            1.2,
            AARAV,
            {
              walk: arrive < 1 ? s.lt * 4 : undefined,
              kneel: ramp(s.lt, 5.4, 6.4),
              armR: s.lt > 6.4 ? 'offer' : 'down',
            },
            s.T,
          );
        }
        glow(ctx, W * 0.58, GROUND - 90, 150, '255,236,190', 0.25 * reach);
        wash(ctx, '90,70,40', 0.1);
      },
    },
    {
      dur: 16, // he is moved; a golden mark wakes in his right palm
      draw(ctx, s) {
        const hand = 4; // cut from his face to his hand
        if (s.lt < hand) {
          backdrop(ctx, [
            [0, '#9a8c70'],
            [1, '#7a6040'],
          ]);
          glow(ctx, W * 0.7, H * 0.25, 620, '255,236,196', 0.4);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.03 * s.lt,
            FACES.aarav,
            { brow: -0.8, gaze: [0.2, 0.5], open: 0.85, tear: ramp(s.lt, 0.5, 3.5) * 0.8, smile: -0.2 },
            s.T,
          );
        } else {
          const lt = s.lt - hand;
          const lit = ramp(lt, 1.5, 7);
          backdrop(ctx, [
            [0, '#6a5a40'],
            [1, '#3a2c1c'],
          ]);
          cam(ctx, 1 + 0.05 * (lt / 12), W / 2, H / 2);
          glow(ctx, W / 2, H * 0.52, 620, '255,200,110', 0.45 * lit);
          palm(ctx, W / 2, H * 0.56, 1.25, lit, s.T);
          motes(ctx, s.T, { n: 80, color: '255,224,150', size: 2.8, speed: 0.06, a: lit, seed: 5 });
        }
      },
    },
  ],

  score(m) {
    m.air(0, 34, 0.09, 380); // dry wind
    m.sweep(0.4, 1.6, 0.14, 500, 3000, 1); // the portal
    m.bell(0.5, 587.3, 0.07, 3);
    m.drone(6, 49, [73.4, 110], 0.07, 220);
    for (const t of [11.8, 12.3, 20.4]) m.sweep(t, 0.22, 0.05, 420, 260, 3); // someone coughing, far off
    const piano = [
      [0, 0, 2],
      [2, 2, 2],
      [4, 4, 4],
      [8, 3, 2],
      [10, 2, 2],
      [12, 0, 4],
      [16, -2, 2],
      [18, 0, 2],
      [20, 2, 6],
    ];
    m.melody('piano', 8, piano, { root: 220, scale: SCALES.minor, beat: 0.75, gain: 0.1 });
    for (let i = 0; i < 6; i++) m.drum(24.3 + i * 0.3, 0.05, 240, 170, 0.07); // the child's footsteps
    const flute = [
      [0, 7, 3],
      [3.5, 6, 1.5],
      [5, 4, 4],
      [10, 5, 2],
      [12, 4, 2],
      [14, 2, 6],
    ];
    m.melody('flute', 24.5, flute, { root: 220, scale: SCALES.minor, beat: 0.8, gain: 0.07 });
    m.pad(24, 49, [110, 164.8, 220, 261.6], 0.045, 4);
    // the light wakes
    m.bell(39.6, 880, 0.08, 5);
    m.bell(39.9, 1108.7, 0.05, 4);
    m.pad(39.5, 49, [440, 554.4, 659.3], 0.03, 3);
    m.melody(
      'piano',
      43,
      [
        [0, 7],
        [1.5, 9],
        [3, 11, 4],
      ],
      { root: 220, scale: SCALES.yaman, beat: 0.8, gain: 0.08 },
    );
  },
});
