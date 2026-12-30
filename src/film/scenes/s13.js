// Epilogue – The Light Within. The film's closing message: one lamp, then a family, a society, the world.
import { H, TAU, W, backdrop, cam, clamp, ease, glow, lerp, ramp, rays } from '../draw.js';
import { makeScene } from '../scene.js';
import { cosmos, diya, earth, emblem } from '../world.js';

// Lamps in widening rings around the first one. Each ring lights as the narration reaches it.
const RINGS = [
  { n: 1, r: 0, at: 0.8 },
  { n: 5, r: 250, at: 10.4 },
  { n: 14, r: 540, at: 16.4 },
  { n: 30, r: 900, at: 19 },
  { n: 54, r: 1340, at: 21 },
];
const LAMPS = RINGS.flatMap((ring, ri) =>
  Array.from({ length: ring.n }, (_, i) => {
    const jitter = Math.abs(Math.sin((ri * 31 + i) * 12.9898) * 43758.5453) % 1;
    const a = (i / ring.n) * TAU + ri * 0.7 + jitter * 0.25;
    return {
      x: Math.cos(a) * ring.r * (0.9 + jitter * 0.2),
      y: Math.sin(a) * ring.r * 0.56 * (0.9 + jitter * 0.2),
      at: ring.at + (i / ring.n) * 1.6 + jitter * 0.3,
    };
  }),
).sort((p, q) => p.y - q.y);

export default makeScene('s13', {
  note: 'THE LAST LIGHT, epilogue: the film’s closing message. One lamp lights another, until the whole world is lit.',
  shots: [
    {
      dur: 23, // one lamp in the dark; then the lamps nearest it; then more than can be counted
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#050404'],
          [1, '#0a0705'],
        ]);
        // the camera lifts away as the light spreads
        const zoom = lerp(1.9, 0.42, ease(clamp((s.lt - 6) / 16)));
        cam(ctx, 1, W / 2, H / 2);
        ctx.translate(W / 2, H * 0.56);
        ctx.scale(zoom, zoom);
        const lit = LAMPS.filter((lamp) => s.lt > lamp.at).length;
        glow(ctx, 0, -20, 300 + lit * 14, '255,170,70', 0.2 + 0.1 * ease(lit / LAMPS.length));
        for (const lamp of LAMPS) {
          // a lamp is not there until it is lit
          const lit = ramp(s.lt, lamp.at, lamp.at + 1.2);
          if (lit <= 0) continue;
          ctx.globalAlpha = clamp(lit * 2.5);
          diya(ctx, lamp.x - 4, lamp.y, 1, s.T + lamp.x, lit);
        }
        ctx.globalAlpha = 1;
      },
    },
    {
      dur: 6, // and the whole world
      draw(ctx, s) {
        cosmos(ctx, s.T, { drift: s.lt * 0.2 });
        rays(ctx, W / 2, H / 2, 24, 900, 0.14, s.T);
        earth(ctx, W / 2, H / 2 + 6, lerp(240, 280, ease(s.k)), s.T, { lights: 1, dawn: 0.8 });
      },
    },
    {
      dur: 5, // the tagline
      from: 'black',
      draw(ctx, s) {
        ctx.fillStyle = '#000';
        ctx.fillRect(-20, -20, W + 40, H + 40);
        emblem(ctx, W / 2, H * 0.3, 34, ramp(s.lt, 0.3, 1.8), s.T);
        ctx.textAlign = 'center';
        ctx.globalAlpha = ramp(s.lt, 0.8, 1.8);
        ctx.fillStyle = '#f4dfae';
        ctx.font = '500 40px "Noto Serif", Georgia, serif';
        ctx.fillText('One human. Seven forgotten lights.', W / 2, H * 0.52);
        ctx.globalAlpha = ramp(s.lt, 1.6, 2.6);
        ctx.fillText('One universe waiting to be saved.', W / 2, H * 0.52 + 58);
        ctx.globalAlpha = 1;
      },
    },
  ],

  score(m) {
    m.tanpura(0, 27, 98, 0.045);
    m.pad(0, 28.5, [98, 146.8, 196], 0.04, 4);
    m.theme('flute', 2.5, { root: 196, beat: 1.0, gain: 0.06 }); // the theme, slow and complete
    m.theme('pluck', 20.5, { root: 196, beat: 0.42, gain: 0.05 });
    m.choir(16, 28.6, [196, 246.9, 293.7, 392], 0.04);
    m.bell(23.1, 196, 0.16, 6);
    m.bell(29.4, 98, 0.2, 4);
  },
});
