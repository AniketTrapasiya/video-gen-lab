// Scene 5 – The Truth About Kaal (3:10–4:00)
import { H, W, backdrop, cam, ease, glow, lerp, motes, ramp, rays, wash } from '../draw.js';
import { AARAV, FACES, kaal, kaalFace, person, portrait, shakti } from '../people.js';
import { makeScene } from '../scene.js';
import { CHAMBER_FLOOR_Y, chamber, cosmos, earth } from '../world.js';

const FY = CHAMBER_FLOOR_Y;

export default makeScene('s05', {
  note: 'THE LAST LIGHT, scene 5: Adi Shakti shows Aarav the darkness born of human deeds, and its name: Kaal.',
  shots: [
    {
      dur: 8, // she raises her hand, and the chamber walls give way to a vision
      draw(ctx, s) {
        const vision = ramp(s.lt, 3, 8);
        cam(ctx, 1.04 + 0.06 * s.k, W / 2, H * 0.5);
        chamber(ctx, s.T, { light: 0.8 - 0.6 * vision, mandalaA: 1 });
        ctx.globalAlpha = vision * 0.85;
        cosmos(ctx, s.T);
        ctx.globalAlpha = 1;
        rays(ctx, W / 2, FY - 270, 18, 600, 0.16 * (1 - vision), s.T);
        shakti(ctx, W * 0.62, FY - 24, 1.5, { bless: ramp(s.lt, 0.5, 2.6), talk: s.talk('shakti') }, s.T);
        person(ctx, W * 0.3, FY + 96, 1.05, AARAV, { kneel: 1, headTilt: -0.35 }, s.T);
      },
    },
    {
      dur: 10, // Earth, and black smoke crossing the continents
      draw(ctx, s) {
        cosmos(ctx, s.T, { drift: s.lt * 0.3 });
        earth(ctx, W / 2, H / 2, lerp(210, 290, ease(s.k)), s.T, { dark: ramp(s.lt, 0.5, 9.5) });
        wash(ctx, '6,4,12', 0.2 * s.k);
      },
    },
    {
      dur: 10, // the smoke gathers into a figure; armour closes around it
      draw(ctx, s) {
        cam(ctx, 1 + 0.1 * s.k, W * 0.52, H * 0.5);
        cosmos(ctx, s.T, { drift: 3 + s.lt * 0.3 });
        earth(ctx, W * 0.22, H * 0.74, 150, s.T, { dark: 1 });
        // strands of smoke streaming from the planet into the figure
        for (let i = 0; i < 12; i++) {
          const k = (s.lt * 0.14 + i / 12) % 1;
          glow(
            ctx,
            lerp(W * 0.24, W * 0.62, k),
            lerp(H * 0.72, H * 0.4, k) + Math.sin(k * 7 + i) * 50,
            60 + 50 * k,
            '8,6,12',
            0.6 * (1 - s.k * 0.5),
          );
        }
        glow(ctx, W * 0.64, H * 0.5, 520, '150,16,20', 0.3 * ramp(s.lt, 1, 9)); // so the dark figure reads against the dark
        kaal(ctx, W * 0.64, H * 1.08, 1.9, { form: ramp(s.lt, 1, 9), eyes: 0 }, s.T);
        motes(ctx, s.T, {
          n: 50,
          color: '255,70,30',
          size: 2.2,
          speed: 0.09,
          box: [W * 0.4, 0, W * 0.5, H],
          a: 0.7 * ramp(s.lt, 3, 9),
          seed: 9,
        });
      },
    },
    {
      dur: 7, // silence. Two red eyes open and find us
      draw(ctx, s) {
        const open = ramp(s.lt, 2.4, 3.3);
        backdrop(ctx, [
          [0, '#07050a'],
          [1, '#020104'],
        ]);
        kaalFace(ctx, W / 2, H * 0.52, 0.9 + 0.3 * ease(s.k), { eyes: open, squint: 0.3 * (1 - open) }, s.T);
        wash(ctx, '120,0,0', 0.1 * open);
      },
    },
    {
      dur: 15, // Aarav has seen it. Can it be fought? Not with a weapon
      draw(ctx, s) {
        const answer = 5; // Shakti replies from here
        if (s.lt < answer) {
          backdrop(ctx, [
            [0, '#10080c'],
            [1, '#1a100e'],
          ]);
          glow(ctx, W * 0.7, H * 0.3, 620, '160,20,20', 0.25);
          portrait(
            ctx,
            W * 0.5,
            H * 0.54,
            1.5 + 0.02 * s.lt,
            FACES.aarav,
            {
              open: 1.3,
              raise: 0.9,
              brow: -0.7,
              gaze: [0.3, -0.5],
              mouth: s.talk('aarav') * 0.85,
              light: ['200,40,30', 0.14, 90, -40],
            },
            s.T,
          );
        } else {
          backdrop(ctx, [
            [0, '#3a2a14'],
            [1, '#1c140c'],
          ]);
          rays(ctx, W / 2, H * 0.42, 26, 900, 0.2, s.T);
          glow(ctx, W / 2, H * 0.4, 620, '255,220,150', 0.5);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.015 * (s.lt - answer),
            FACES.shakti,
            { gaze: [-0.2, 0.3], brow: -0.15, mouth: s.talk('shakti') * 0.7 },
            s.T,
          );
          motes(ctx, s.T, { n: 60, color: '255,224,150', size: 2.6, speed: 0.04, a: 0.7, seed: 7 });
        }
      },
    },
  ],

  score(m) {
    m.drone(0, 49, [41.2, 43.7, 61.7], 0.14, 190); // two low notes a semitone apart: unease
    m.sweep(3, 3, 0.1, 3000, 300, 1); // the vision opens
    m.pad(8, 35, [55, 65.4, 82.4], 0.07, 4); // dark brass
    m.pad(18, 35, [110, 130.8, 155.6], 0.05, 5);
    for (const t of [8.2, 18.1, 24.5]) m.impact(t, 0.55);
    // whispers: breaths of noise falling in pitch
    for (const t of [10, 13.4, 16.2, 20.5, 23, 26]) m.sweep(t, 1.6, 0.06, 2600, 500, 5);
    m.air(8, 35, 0.07, 160, 2); // breathing
    // silence before the eyes: nothing new from 35 to 37.4
    m.impact(37.4, 0.85);
    m.pad(37.4, 42, [55, 58.3, 82.4], 0.06, 0.5);
    m.pad(40.5, 48.6, [196, 246.9, 293.7], 0.045, 3);
    m.bell(40.6, 196, 0.12, 6);
    m.bell(47.9, 98, 0.16, 5);
  },
});
