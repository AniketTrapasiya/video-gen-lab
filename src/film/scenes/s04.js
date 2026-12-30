// Scene 4 – The Arrival of Adi Shakti (2:20–3:10)
import { H, TAU, W, backdrop, cam, clamp, ease, glow, lerp, motes, ramp, rays, wash } from '../draw.js';
import { AARAV, FACES, person, portrait, shakti, silhouette } from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { CHAMBER_FLOOR_Y, chamber } from '../world.js';

const FY = CHAMBER_FLOOR_Y;

export default makeScene('s04', {
  note: 'THE LAST LIGHT, scene 4: in the inner chamber a mandala wakes, seven beams rise, and Adi Shakti appears before Aarav.',
  shots: [
    {
      dur: 8, // the inner chamber; the great symbol on the floor begins to glow
      draw(ctx, s) {
        cam(ctx, 1.12 - 0.1 * s.k, W / 2, H * 0.52);
        chamber(ctx, s.T, { light: 0.12 + 0.12 * s.k, mandalaA: ramp(s.lt, 2, 7) });
        person(
          ctx,
          lerp(W * 0.08, W * 0.2, ease(s.k)),
          FY + 96,
          1.05,
          silhouette('#080706', AARAV),
          { walk: s.lt < 6.5 ? s.lt * 3.4 : undefined },
          s.T,
        );
      },
    },
    {
      dur: 10, // golden particles rise; seven beams form the mandala of light
      draw(ctx, s) {
        cam(ctx, 1 + 0.1 * s.k, W / 2, H * 0.5);
        const beams = ramp(s.lt, 2.5, 8);
        chamber(ctx, s.T, { light: 0.25 + 0.25 * beams, mandalaA: 1, beams });
        motes(ctx, s.T, {
          n: 160,
          color: '255,224,150',
          size: 3,
          speed: 0.07,
          sway: 20,
          box: [W * 0.18, 60, W * 0.64, FY - 40],
          a: 0.4 + 0.6 * s.k,
          seed: 7,
        });
        person(ctx, W * 0.2, FY + 96, 1.05, AARAV, { headTilt: -0.3 }, s.T);
        // the air goes still, then light gathers where she will stand
        glow(ctx, W / 2, FY - 230, 260 * ramp(s.lt, 6.5, 10), '255,240,200', 0.5 * ramp(s.lt, 6.5, 10));
      },
    },
    {
      dur: 10, // a figure of light: red and white garments, golden ornaments
      draw(ctx, s) {
        cam(ctx, 1.1 + 0.12 * s.k, W * 0.5, H * 0.46);
        chamber(ctx, s.T, { light: 0.5 + 0.2 * s.k, mandalaA: 1, beams: 1 - 0.5 * s.k });
        rays(ctx, W / 2, FY - 270, 22, 620, 0.16, s.T);
        shakti(ctx, W / 2, FY - 24, 1.55, { reveal: ramp(s.lt, 0.5, 9), aura: 1, talk: s.talk('shakti') }, s.T);
        person(ctx, W * 0.22, FY + 96, 1.05, AARAV, { headTilt: -0.35, armR: 'chest' }, s.T);
        motes(ctx, s.T, { n: 110, color: '255,224,150', size: 2.6, speed: 0.05, a: 0.8, seed: 7 });
      },
    },
    {
      dur: 10, // her eyes open, and a wave of golden light crosses the temple; Aarav kneels
      draw(ctx, s) {
        const opened = 1.3;
        if (s.lt < 4) {
          backdrop(ctx, [
            [0, '#3a2a14'],
            [1, '#1c140c'],
          ]);
          rays(ctx, W / 2, H * 0.42, 26, 900, 0.2, s.T);
          glow(ctx, W / 2, H * 0.4, 620, '255,220,150', 0.45);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.05 * s.lt,
            FACES.shakti,
            { open: ramp(s.lt, opened, opened + 0.9) * 1.05 + 0.02, smile: 0.35, mouth: s.talk('shakti') * 0.7 },
            s.T,
          );
          wash(ctx, '255,236,180', Math.max(0, 0.75 - Math.abs(s.lt - (opened + 0.6)) * 1.1));
        } else {
          const lt = s.lt - 4;
          cam(ctx, 1.06, W / 2, H * 0.5);
          chamber(ctx, s.T, { light: 0.85, mandalaA: 1, beams: 0.4 });
          // the wave: a ring of light spreading over the floor and walls
          const k = clamp(lt / 3.2);
          ctx.strokeStyle = `rgba(255,232,170,${0.9 * (1 - k)})`;
          ctx.lineWidth = 14 * (1 - k) + 2;
          ctx.beginPath();
          ctx.ellipse(W / 2, FY - 60, 80 + k * 1100, 30 + k * 520, 0, 0, TAU);
          ctx.stroke();
          rays(ctx, W / 2, FY - 270, 22, 700, 0.2, s.T);
          shakti(ctx, W / 2, FY - 24, 1.55, { bless: ramp(lt, 2.5, 5), talk: s.talk('shakti') }, s.T);
          person(
            ctx,
            W * 0.24,
            FY + 96,
            1.05,
            AARAV,
            { kneel: ramp(lt, 0.4, 1.6), headTilt: -0.35, armR: lt > 1.5 ? 'pray' : 'chest' },
            s.T,
          );
          motes(ctx, s.T, { n: 110, color: '255,224,150', size: 2.6, speed: 0.05, a: 0.8, seed: 7 });
        }
      },
    },
    {
      dur: 12, // the two of them: his question, her answer
      draw(ctx, s) {
        const answer = 6.9; // Aarav speaks until then
        backdrop(ctx, [
          [0, '#3a2a14'],
          [1, '#1c140c'],
        ]);
        if (s.lt < answer) {
          glow(ctx, W * 0.8, H * 0.3, 700, '255,214,140', 0.4);
          portrait(
            ctx,
            W * 0.46,
            H * 0.54,
            1.5 + 0.02 * s.lt,
            FACES.aarav,
            {
              gaze: [0.5, -0.7],
              raise: 0.6,
              brow: -0.6,
              mouth: s.talk('aarav') * 0.85,
              turn: 0.4,
              light: ['255,214,140', 0.2, 120, -40],
            },
            s.T,
          );
        } else {
          rays(ctx, W / 2, H * 0.42, 26, 900, 0.22, s.T);
          glow(ctx, W / 2, H * 0.4, 620, '255,220,150', 0.5);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.03 * (s.lt - answer),
            FACES.shakti,
            { gaze: [-0.3, 0.3], smile: 0.5, mouth: s.talk('shakti') * 0.7 },
            s.T,
          );
        }
        motes(ctx, s.T, { n: 60, color: '255,224,150', size: 2.6, speed: 0.04, a: 0.7, seed: 7 });
      },
    },
  ],

  score(m) {
    m.bell(0.6, 98, 0.24, 8);
    m.bell(8.2, 130.8, 0.2, 8);
    m.drone(0, 30, [49, 73.4], 0.07, 200);
    m.choir(5, 48, [196, 246.9, 293.7], 0.05);
    m.choir(10, 48, [392, 493.9, 587.3], 0.022, [900, 1300]);
    for (let i = 0; i < 7; i++) m.bell(10.5 + i * 0.75, 523.3 * 2 ** (SCALES.yaman[i] / 12), 0.04, 3); // the seven beams
    m.theme('pluck', 19, { root: 196, beat: 0.78, gain: 0.075 }); // veena under her words: the theme, stated in full
    m.sweep(29.2, 2.4, 0.2, 300, 4000, 0.9); // the wave of light
    m.bell(29.3, 196, 0.2, 7);
    m.pad(29, 48.2, [196, 246.9, 293.7, 392], 0.05, 3);
    m.melody(
      'flute',
      39,
      [
        [0, 4, 3],
        [3.5, 5, 2],
        [6, 7, 5],
      ],
      { root: 392, scale: SCALES.yaman, beat: 0.8, gain: 0.05 },
    );
    m.bell(45.2, 392, 0.1, 4);
  },
});
