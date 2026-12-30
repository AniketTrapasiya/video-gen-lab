// Scene 6 – The Seven Forgotten Lights (4:00–4:50)
import { H, TAU, W, backdrop, cam, clamp, ease, glow, lerp, motes, ramp, rays } from '../draw.js';
import {
  AARAV,
  BOY,
  FACES,
  FARMER,
  OLD_MAN,
  OLD_WOMAN,
  SAGE,
  VILLAGE_WOMAN,
  kaal,
  person,
  portrait,
  shakti,
  silhouette,
} from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { CHAMBER_FLOOR_Y, LIGHTS, chamber, diya, lightOrb, mandala, tree } from '../world.js';

const FY = CHAMBER_FLOOR_Y;
// when Adi Shakti names each light (seconds into the scene)
const NAMED = [7.7, 11.5, 15.5, 19.5, 23.5, 27.5, 31.5];

/** The seven orbs circling a point. `part` draws the half behind (-1) or in front (+1) of whoever stands there. */
function orbit(ctx, T, cx, cy, rx, ry, r, shown, part, featured = -1) {
  for (let i = 0; i < 7; i++) {
    const a = (i / 7) * TAU + T * 0.45;
    if (Math.sign(Math.sin(a) || 1) !== part) continue;
    const depth = 1 + Math.sin(a) * 0.18;
    lightOrb(
      ctx,
      i,
      cx + Math.cos(a) * rx,
      cy + Math.sin(a) * ry,
      r * depth * (i === featured ? 1.35 : 1),
      clamp(shown - i),
      T,
    );
  }
}

/** What each light looks like when people live by it, seen inside a circle of its colour. */
function vision(ctx, i, cx, cy, r, T, a) {
  if (a <= 0.01) return;
  const { color } = LIGHTS[i];
  ctx.save();
  ctx.globalAlpha = a;
  glow(ctx, cx, cy, r * 1.7, color, 0.4);
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, TAU);
  ctx.clip();
  const sky = ctx.createLinearGradient(0, cy - r, 0, cy + r);
  sky.addColorStop(0, `rgba(${color},0.95)`);
  sky.addColorStop(1, 'rgba(40,28,20,1)');
  ctx.fillStyle = sky;
  ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
  ctx.fillStyle = 'rgba(30,22,16,0.9)';
  ctx.fillRect(cx - r, cy + r * 0.56, r * 2, r);
  const g = cy + r * 0.6; // ground line
  const k = r / 190;
  const dark = (look) => silhouette('#1c130c', look);
  if (i === 0) {
    // Satya: one person speaks the truth to many
    glow(ctx, cx, cy - r * 0.5, r * 0.6, '255,250,220', 0.8);
    person(ctx, cx - 70 * k, g, 1.0 * k, AARAV, { armR: 'chest' }, T);
    for (let n = 0; n < 4; n++)
      person(ctx, cx + (30 + n * 36) * k, g + (n % 2) * 8, 0.92 * k, dark(), { flip: true }, T);
  } else if (i === 1) {
    // Karuna: kneeling to give water
    person(ctx, cx + 62 * k, g, 1.0 * k, OLD_WOMAN, { sit: 1, flip: true }, T);
    person(ctx, cx - 54 * k, g, 1.0 * k, VILLAGE_WOMAN, { kneel: 1, armR: 'offer', prop: 'pot' }, T);
  } else if (i === 2) {
    // Sahas: standing before something far larger
    kaal(ctx, cx + 70 * k, g + 20, 0.72 * k, { eyes: 1 }, T);
    person(ctx, cx - 90 * k, g, 0.9 * k, AARAV, { armR: 'forward' }, T);
  } else if (i === 3) {
    // Gyaan: a teacher, a child, a lamp between them
    person(ctx, cx - 62 * k, g, 1.0 * k, SAGE, { sit: 1, armR: 'forward' }, T);
    person(ctx, cx + 70 * k, g, 1.0 * k, BOY, { sit: 1, flip: true }, T);
    diya(ctx, cx, g - 8 * k, 0.42 * k, T);
  } else if (i === 4) {
    // Seva: carrying water to someone who cannot
    person(ctx, cx + 76 * k, g, 1.0 * k, OLD_MAN, { sit: 1, flip: true }, T);
    person(
      ctx,
      cx - 50 * k + Math.sin(T) * 4,
      g,
      1.0 * k,
      VILLAGE_WOMAN,
      { walk: T * 3, armR: 'chest', prop: 'pot' },
      T,
    );
  } else if (i === 5) {
    // Prakriti: planting, with a grown tree behind
    tree(ctx, cx + 86 * k, g, 0.9 * k, 1, T);
    person(ctx, cx - 40 * k, g, 1.0 * k, FARMER, { kneel: 1, armR: 'dig', prop: 'sapling' }, T);
  } else {
    // Dharma: the right path, walked alone if need be
    ctx.fillStyle = 'rgba(255,250,236,0.28)';
    ctx.beginPath();
    ctx.moveTo(cx - 50 * k, cy + r);
    ctx.lineTo(cx + 34 * k, g - 20 * k);
    ctx.lineTo(cx + 52 * k, g - 20 * k);
    ctx.lineTo(cx + 70 * k, cy + r);
    ctx.fill();
    lightOrb(ctx, 6, cx + 44 * k, g - 86 * k, 30 * k, 1, T);
    person(ctx, cx - 12 * k, g + 30 * k, 0.9 * k, dark(AARAV), { walk: T * 3.2 }, T);
  }
  ctx.restore();
  ctx.strokeStyle = `rgba(${color},${a})`;
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, TAU);
  ctx.stroke();
}

/** Aarav among the orbs, with the light being named shown large beside him. `side` puts the vision right (+1) or left (-1). */
function naming(ctx, s, side) {
  const featured = NAMED.filter((t) => s.T >= t).length - 1;
  const since = s.T - NAMED[Math.max(0, featured)];
  cam(ctx, 1.04 + 0.04 * s.k, W / 2, H * 0.5);
  chamber(ctx, s.T, { light: 0.5, mandalaA: 0.8 });
  const ax = W * (0.5 - side * 0.22);
  const ay = FY + 70;
  shakti(ctx, W * (0.5 - side * 0.42), FY - 10, 1.0, { talk: s.talk('shakti'), bless: 0.6 }, s.T);
  orbit(ctx, s.T, ax, ay - 170, 190, 54, 26, 7, -1, featured);
  person(ctx, ax, ay, 1.35, AARAV, { headTilt: -0.2, flip: side < 0 }, s.T);
  orbit(ctx, s.T, ax, ay - 170, 190, 54, 26, 7, 1, featured);
  if (featured >= 0) {
    const a = ramp(since, 0, 0.6) * (1 - ramp(since, 3.5, 4));
    vision(ctx, featured, W * (0.5 + side * 0.22), H * 0.42, 200, s.T, a);
    lightOrb(ctx, featured, W * (0.5 + side * 0.22) - side * 200, H * 0.42 - 150, 44, a, s.T);
  }
}

export default makeScene('s06', {
  note: 'THE LAST LIGHT, scene 6: seven lights humanity has forgotten: truth, compassion, courage, wisdom, service, nature and dharma.',
  shots: [
    {
      dur: 8, // seven orbs appear, one by one, around Aarav
      draw(ctx, s) {
        cam(ctx, 1.1 - 0.06 * s.k, W / 2, H * 0.5);
        chamber(ctx, s.T, { light: 0.45, mandalaA: 0.8 });
        shakti(ctx, W * 0.76, FY - 10, 1.25, { talk: s.talk('shakti'), bless: ramp(s.lt, 0.5, 2.5) }, s.T);
        const shown = ramp(s.lt, 1, 7.4) * 7;
        orbit(ctx, s.T, W * 0.42, FY - 100, 250, 70, 30, shown, -1);
        person(ctx, W * 0.42, FY + 70, 1.35, AARAV, { headTilt: -0.25 }, s.T);
        orbit(ctx, s.T, W * 0.42, FY - 100, 250, 70, 30, shown, 1);
      },
    },
    { dur: 12, draw: (ctx, s) => naming(ctx, s, 1) }, // truth, compassion, courage
    { dur: 16, draw: (ctx, s) => naming(ctx, s, -1) }, // wisdom, service, nature, dharma
    {
      dur: 6, // the lights join into one mandala. And if I fail?
      draw(ctx, s) {
        const join = ease(s.k);
        cam(ctx, 1.04, W / 2, H * 0.5);
        chamber(ctx, s.T, { light: 0.55 + 0.2 * join, mandalaA: 1 });
        mandala(ctx, W / 2, H * 0.4, 250, s.T, join * 0.9);
        const pts = Array.from({ length: 7 }, (_, i) => {
          const a = (i / 7) * TAU - Math.PI / 2 + s.T * 0.2;
          return [W / 2 + Math.cos(a) * 250, H * 0.4 + Math.sin(a) * 250];
        });
        ctx.strokeStyle = `rgba(255,232,170,${0.8 * join})`;
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        for (let i = 0; i <= 7; i++) ctx.lineTo(...pts[(i * 3) % 7]); // a seven-pointed star
        ctx.stroke();
        pts.forEach(([x, y], i) => lightOrb(ctx, i, x, y, 30, 1, s.T));
        person(ctx, W / 2, FY + 70, 1.35, AARAV, { headTilt: -0.3, armR: s.speaking('aarav') ? 'chest' : 'down' }, s.T);
      },
    },
    {
      dur: 8, // her warning, and his resolve
      draw(ctx, s) {
        const resolve = 4.6;
        backdrop(ctx, [
          [0, '#3a2a14'],
          [1, '#1c140c'],
        ]);
        if (s.lt < resolve) {
          rays(ctx, W / 2, H * 0.42, 26, 900, 0.2, s.T);
          glow(ctx, W / 2, H * 0.4, 620, '255,220,150', 0.5);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.02 * s.lt,
            FACES.shakti,
            { brow: 0.25, gaze: [0.2, 0.2], mouth: s.talk('shakti') * 0.7 },
            s.T,
          );
        } else {
          const lt = s.lt - resolve;
          glow(ctx, W / 2, H * 0.44, 640, '255,214,140', 0.35);
          portrait(
            ctx,
            W / 2,
            H * 0.54,
            1.5 + 0.04 * lt,
            FACES.aarav,
            { brow: 0.55, gaze: [0, -0.15], smile: 0.1, light: ['255,214,140', 0.2, 0, -30] },
            s.T,
          );
          // the seven lights settle around him
          for (let i = 0; i < 7; i++) {
            const a = (i / 7) * TAU + s.T * 0.35;
            const rad = lerp(520, 330, ease(clamp(lt / 3)));
            lightOrb(ctx, i, W / 2 + Math.cos(a) * rad, H * 0.5 + Math.sin(a) * rad * 0.72, 30, 1, s.T);
          }
        }
        motes(ctx, s.T, { n: 60, color: '255,224,150', size: 2.6, speed: 0.04, a: 0.7, seed: 7 });
      },
    },
  ],

  score(m) {
    m.tanpura(0, 44, 98, 0.045);
    m.pad(0, 49, [98, 146.8, 196], 0.04, 3);
    m.choir(2, 49, [196, 246.9, 293.7], 0.035);
    // each light has its own note, climbing the scale as they are named
    NAMED.forEach((t, i) => {
      const f = 392 * 2 ** (SCALES.yaman[i] / 12);
      m.bell(t, f, 0.11, 4.5);
      m.flute(t + 0.3, f, 2.2, 0.06);
      m.pluck(t + 1.4, f / 2, 0.06, 2);
      m.drum(t, 0.14, 130, 90, 0.18); // mridangam
      m.drum(t + 0.3, 0.09, 190, 150, 0.12);
    });
    m.pad(36, 49, [196, 246.9, 293.7, 392, 493.9], 0.045, 2.5);
    m.riser(36, 41.8, 196, 392, 0.035);
    m.theme('flute', 36.2, { root: 392, beat: 0.55, gain: 0.045 });
    m.bell(44.2, 98, 0.3, 8); // the lights unite
    m.bell(44.25, 392, 0.1, 6);
  },
});
