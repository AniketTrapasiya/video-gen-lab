// Scene 10 – The Hero Loses Hope (7:20–8:10)
import { H, W, backdrop, cam, clamp, ease, glow, lerp, motes, ramp, rays, wash } from '../draw.js';
import { AARAV, FACES, person, portrait, shakti } from '../people.js';
import { makeScene } from '../scene.js';
import { CHAMBER_FLOOR_Y, chamber, diya, palm, portal } from '../world.js';

const FY = CHAMBER_FLOOR_Y;
const DIM = [
  [0, '#14100e'],
  [1, '#0a0807'],
];
const WARM = [
  [0, '#3a2a14'],
  [1, '#1c140c'],
];

export default makeScene('s10', {
  note: 'THE LAST LIGHT, scene 10: Aarav returns beaten. Adi Shakti gives him no weapon, only the image of a single lamp.',
  shots: [
    {
      dur: 8, // back through the portal into the silent temple; he sinks to his knees
      draw(ctx, s) {
        cam(ctx, 1.06, W / 2, H * 0.52);
        chamber(ctx, s.T, { light: 0.12, mandalaA: 0.25 });
        portal(ctx, W * 0.24, FY - 100, 140, s.T, ramp(s.lt, 0, 1) * (1 - ramp(s.lt, 4, 6)));
        const x = lerp(W * 0.24, W * 0.46, ease(clamp(s.lt / 5)));
        person(
          ctx,
          x,
          FY + 70,
          1.3,
          AARAV,
          { walk: s.lt < 5 ? s.lt * 2.2 : undefined, lean: 0.22, headTilt: 0.35, kneel: ramp(s.lt, 5.2, 6.6) },
          s.T,
        );
        wash(ctx, '4,4,10', 0.25);
      },
    },
    {
      dur: 8, // his face: tired, doubting
      draw(ctx, s) {
        backdrop(ctx, DIM);
        glow(ctx, W * 0.3, H * 0.3, 560, '90,80,110', 0.2);
        portrait(
          ctx,
          W / 2,
          H * 0.54,
          1.5 + 0.04 * s.k,
          FACES.aarav,
          {
            brow: -0.9,
            gaze: [0.1, 0.9],
            open: 0.72,
            smile: -0.5,
            mouth: s.talk('aarav') * 0.8,
            tear: ramp(s.lt, 3.5, 7.5) * 0.7,
          },
          s.T,
        );
      },
    },
    {
      dur: 6, // the golden mark fading from his palm
      draw(ctx, s) {
        const lit = lerp(0.85, 0.08, ease(s.k));
        backdrop(ctx, DIM);
        glow(ctx, W / 2, H * 0.52, 560, '255,200,110', 0.4 * lit);
        // her light arrives from the right as she speaks
        glow(ctx, W * 1.05, H * 0.4, 620, '255,220,150', 0.4 * ramp(s.lt, 1.6, 5));
        palm(ctx, W / 2, H * 0.56, 1.25, lit, s.T);
      },
    },
    {
      dur: 4, // she has sat down beside him. No weapon, no power. A question
      draw(ctx, s) {
        cam(ctx, 1.5, W * 0.52, H * 0.66);
        chamber(ctx, s.T, { light: 0.35, mandalaA: 0.4 });
        shakti(ctx, W * 0.6, FY + 60, 1.2, { sit: 1, talk: s.talk('shakti'), gaze: -1, aura: 0.7 }, s.T);
        person(ctx, W * 0.42, FY + 76, 1.25, AARAV, { sit: 1, headTilt: 0.1 }, s.T);
      },
    },
    {
      dur: 8, // one lamp. It does not fight the dark; the dark just leaves
      draw(ctx, s) {
        const lit = ramp(s.lt, 0.6, 5.5);
        backdrop(ctx, [
          [0, '#040304'],
          [1, '#080605'],
        ]);
        cam(ctx, 1.1 - 0.1 * s.k, W / 2, H * 0.55);
        // the chamber, seen only as far as the flame reaches
        ctx.globalAlpha = 0.12 + 0.6 * lit;
        chamber(ctx, s.T, { light: 0.3 * lit, mandalaA: 0.3 });
        ctx.globalAlpha = 1;
        const dark = ctx.createRadialGradient(W * 0.53, H * 0.5, 60 + 520 * lit, W * 0.53, H * 0.5, 240 + 900 * lit);
        dark.addColorStop(0, 'rgba(4,3,4,0)');
        dark.addColorStop(1, 'rgba(4,3,4,0.96)');
        ctx.fillStyle = dark;
        ctx.fillRect(-500, -500, W + 1000, H + 1000);
        diya(ctx, W * 0.5, H * 0.62, 2.6, s.T, 0.25 + 0.75 * lit);
      },
    },
    {
      dur: 16, // their faces: you only have to light the first lamp
      draw(ctx, s) {
        const T = s.T; // 34–50
        const aaravTurn = T >= 39.7 && T < 43.2;
        const hope = ramp(T, 39.5, 49); // gold comes back into the room
        if (aaravTurn) {
          backdrop(ctx, [
            [0, '#1c1612'],
            [1, '#12100c'],
          ]);
          glow(ctx, W * 0.75, H * 0.3, 640, '255,214,140', 0.2 + 0.2 * hope);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.52,
            FACES.aarav,
            {
              brow: -0.55,
              gaze: [0.6, -0.3],
              open: 0.95,
              mouth: s.talk('aarav') * 0.8,
              turn: 0.5,
              light: ['255,214,140', 0.12 + 0.1 * hope, 140, -30],
            },
            T,
          );
        } else {
          backdrop(ctx, WARM);
          rays(ctx, W / 2, H * 0.42, 26, 900, 0.12 + 0.12 * hope, T);
          glow(ctx, W / 2, H * 0.4, 620, '255,220,150', 0.35 + 0.2 * hope);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.004 * (T - 34),
            FACES.shakti,
            { gaze: [-0.4, 0.25], smile: 0.35 + 0.2 * hope, brow: -0.2, mouth: s.talk('shakti') * 0.7, turn: -0.3 },
            T,
          );
          motes(ctx, T, { n: 60, color: '255,224,150', size: 2.6, speed: 0.04, a: 0.3 + 0.6 * hope, seed: 7 });
        }
      },
    },
  ],

  score(m) {
    // almost nothing: single piano notes with room around them
    m.sweep(0.2, 1.2, 0.08, 2600, 500, 1);
    for (const [t, f] of [
      [3, 196],
      [6.5, 174.6],
      [10, 146.8],
      [14.5, 130.8],
      [17, 146.8],
    ])
      m.piano(t, f, 0.09, 4);
    m.drone(0, 40, [49, 73.4], 0.035, 180);
    m.choir(17.5, 48.5, [392, 493.9], 0.016, [900, 1300]); // a soft voice in the air
    for (const [t, f] of [
      [22, 196],
      [24.5, 246.9],
      [27, 293.7],
      [30, 329.6],
      [33.5, 293.7],
      [36.5, 246.9],
      [40, 293.7],
      [43.5, 329.6],
    ])
      m.piano(t, f, 0.08, 4);
    m.pad(26, 34.5, [196, 293.7], 0.02, 3); // the lamp
    // hope gathers toward the next scene
    m.pad(42, 49.6, [98, 146.8, 196, 246.9, 293.7], 0.05, 5);
    m.theme('piano', 43.6, { root: 196, beat: 0.85, gain: 0.07, notes: 4 }); // an echo of the theme: hope
    m.bell(47.6, 98, 0.26, 6);
  },
});
