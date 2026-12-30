// Scene 11 – Humanity Awakens (8:10–9:10)
import { H, W, backdrop, cam, clamp, dot, ease, glow, lerp, motes, poly, ramp, rays, wash } from '../draw.js';
import {
  BOY,
  CITIZEN,
  DOCTOR,
  FACES,
  FARMER,
  OLD_WOMAN,
  VILLAGE_CHILD,
  VILLAGE_WOMAN,
  crowd,
  kaalFace,
  person,
  portrait,
} from '../people.js';
import { makeScene } from '../scene.js';
import { SCALES } from '../sound.js';
import { city, cosmos, earth, river, street, tree, village } from '../world.js';

const ACT_START = 18; // the montage of kindness begins here
const ACT_LEN = 20 / 7;

/** A small dog, lying hurt or sitting up. */
function dog(ctx, x, y, s, up) {
  ctx.fillStyle = '#c9a36a';
  dot(ctx, x, y - 14 * s, 30 * s, 13 * s);
  dot(ctx, x + 28 * s, y - (20 + up * 16) * s, 12 * s, 11 * s);
  poly(ctx, [
    x + 34 * s,
    y - (30 + up * 16) * s,
    x + 42 * s,
    y - (40 + up * 16) * s,
    x + 40 * s,
    y - (26 + up * 16) * s,
  ]);
  ctx.strokeStyle = '#c9a36a';
  ctx.lineWidth = 6 * s;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(x - 28 * s, y - 14 * s);
  ctx.quadraticCurveTo(x - 46 * s, y - (20 + up * 26) * s, x - 40 * s, y - (34 + up * 20) * s);
  ctx.stroke();
  ctx.fillStyle = '#1a120c';
  dot(ctx, x + 33 * s, y - (22 + up * 16) * s, 2 * s);
}

/** The golden light an act of kindness makes: it starts at the hands and lifts away. */
function kindled(ctx, x, y, k, T) {
  const a = ramp(k, 0.3, 0.6);
  glow(ctx, x, y - k * 60, 150 + 120 * a, '255,206,110', 0.5 * a);
  glow(ctx, x, y - k * 60, 34, '255,250,226', 0.9 * a);
  motes(ctx, T, { n: 26, color: '255,224,150', size: 2.6, speed: 0.12, box: [x - 150, y - 220, 300, 260], a, seed: 6 });
}

/** Seven people, seven small good deeds. `k` runs 0..1 through each. */
function act(ctx, i, k, T) {
  const g = H * 0.8;
  cam(ctx, 1.25 + 0.06 * k, W / 2, H * 0.6);
  if (i === 0) {
    // a businessman shares his food with a hungry family
    street(ctx, T, { power: 0.7, dawn: 0.25 });
    person(ctx, W * 0.6, g, 1.3, VILLAGE_WOMAN, { sit: 1, flip: true }, T);
    person(ctx, W * 0.67, g + 4, 1.3, VILLAGE_CHILD, { sit: 1, flip: true }, T);
    person(
      ctx,
      lerp(W * 0.3, W * 0.46, ease(clamp(k * 2))),
      g,
      1.3,
      CITIZEN,
      { walk: k < 0.5 ? T * 4 : undefined, kneel: ramp(k, 0.5, 0.7), armR: 'offer', prop: 'pot' },
      T,
    );
    kindled(ctx, W * 0.54, g - 90, k, T);
  } else if (i === 1) {
    // a young man lifts an injured animal out of the road
    street(ctx, T, { power: 0.6, dawn: 0.15 });
    dog(ctx, W * 0.56, g, 1.5, ramp(k, 0.6, 0.9));
    person(
      ctx,
      lerp(W * 0.3, W * 0.47, ease(clamp(k * 2.2))),
      g,
      1.3,
      BOY.h ? { ...BOY, h: 0.86, head: 1.1 } : BOY,
      { walk: k < 0.45 ? T * 5 : undefined, kneel: ramp(k, 0.45, 0.62), armR: 'offer' },
      T,
    );
    kindled(ctx, W * 0.54, g - 60, k, T);
  } else if (i === 2) {
    // flood: villagers carry the children through the water
    backdrop(ctx, [
      [0, '#3a4654'],
      [1, '#5a6a72'],
    ]);
    for (let n = 0; n < 3; n++) tree(ctx, W * (0.18 + n * 0.34), H * 0.56, 1.2, 0.6, T, n);
    const x = lerp(W * 0.3, W * 0.58, k);
    person(ctx, x, H * 0.9, 1.35, FARMER, { walk: T * 2.6, armR: [22, -30], armL: [14, -26] }, T);
    person(ctx, x + 12, H * 0.9 - 190, 0.9, VILLAGE_CHILD, { sit: 1 }, T);
    person(ctx, x - 190, H * 0.9, 1.3, VILLAGE_WOMAN, { walk: T * 2.6 + 1, armR: [22, -30], prop: 'pot' }, T);
    river(ctx, T, { y0: H * 0.66, dirty: 0.5, flow: 1.6 });
    motes(ctx, T * 4, {
      n: 90,
      color: '200,214,230',
      size: 1.8,
      speed: 0.3,
      dir: 1,
      sway: 6,
      a: 0.6,
      twinkle: false,
      seed: 2,
    }); // rain
    kindled(ctx, x + 10, H * 0.5, k, T);
  } else if (i === 3) {
    // a farmer plants trees
    village(ctx, T, { green: 0.35 + 0.4 * k, water: 1, pan: 260, riverY: H * 0.9 });
    for (let n = 0; n < 4; n++) tree(ctx, W * (0.56 + n * 0.1), g - 6, 0.34, 1, T, n);
    person(ctx, W * 0.42, g, 1.3, FARMER, { kneel: 1, armR: 'dig', prop: 'sapling' }, T);
    kindled(ctx, W * 0.48, g - 40, k, T);
  } else if (i === 4) {
    // a doctor treats those who cannot pay
    backdrop(ctx, [
      [0, '#cfd8d6'],
      [1, '#9aa8a2'],
    ]);
    ctx.fillStyle = '#b8c4be';
    ctx.fillRect(-500, g, W + 1000, 500);
    ctx.fillStyle = '#e8ecea';
    ctx.fillRect(W * 0.62, H * 0.2, 240, 200); // a window of daylight
    glow(ctx, W * 0.72, H * 0.34, 420, '255,255,246', 0.4);
    person(ctx, W * 0.58, g, 1.3, OLD_WOMAN, { sit: 1, flip: true }, T);
    person(ctx, W * 0.44, g, 1.3, DOCTOR, { kneel: ramp(k, 0.1, 0.3), armR: 'forward' }, T);
    kindled(ctx, W * 0.53, g - 110, k, T);
  } else if (i === 5) {
    // two enemies put it down and take each other's hand
    street(ctx, T, { power: 0.6, mood: 0.5 * (1 - k), dawn: 0.3 * k });
    const meet = ease(clamp(k * 1.8));
    person(
      ctx,
      lerp(W * 0.3, W * 0.445, meet),
      g,
      1.35,
      { ...CITIZEN, top: '#6a2a2a' },
      { walk: meet < 1 ? T * 3 : undefined, armR: meet >= 1 ? 'forward' : 'down' },
      T,
    );
    person(
      ctx,
      lerp(W * 0.7, W * 0.555, meet),
      g,
      1.35,
      { ...CITIZEN, top: '#2a4a6a' },
      { flip: true, walk: meet < 1 ? T * 3 : undefined, armR: meet >= 1 ? 'forward' : 'down' },
      T,
    );
    kindled(ctx, W * 0.5, g - 190, k, T);
  } else {
    // a stranger stops for an old woman who is alone
    village(ctx, T, { green: 0.4, water: 1, pan: 40, riverY: H * 0.92, sunset: 0.4 });
    person(ctx, W * 0.56, g, 1.3, OLD_WOMAN, { flip: true, prop: 'staff', armR: 'forward' }, T);
    person(
      ctx,
      lerp(W * 0.28, W * 0.46, ease(clamp(k * 2))),
      g,
      1.3,
      CITIZEN,
      { walk: k < 0.5 ? T * 4 : undefined, armR: 'offer' },
      T,
    );
    kindled(ctx, W * 0.51, g - 150, k, T);
  }
}

export default makeScene('s11', {
  note: 'THE LAST LIGHT, scene 11: Aarav does not fight Kaal. He speaks to everyone, and small acts of kindness light up the Earth.',
  shots: [
    {
      dur: 8, // Aarav in the square, speaking straight to us
      draw(ctx, s) {
        cam(ctx, 1.04 + 0.05 * s.k, W / 2, H * 0.52);
        street(ctx, s.T, { mood: 0.5, power: 0.5, dawn: 0.1 });
        crowd(ctx, s.T, { n: 14, y: H * 0.86, scale: 0.95, seed: 3, walk: false });
        portrait(
          ctx,
          W / 2,
          H * 0.62,
          1.06,
          FACES.aarav,
          { brow: 0.3, mouth: s.talk('aarav') * 0.85, raise: 0.2, light: ['255,214,140', 0.12, 0, -40] },
          s.T,
        );
      },
    },
    {
      dur: 10, // his message on every screen: the avenue, then the whole skyline
      draw(ctx, s) {
        const talk = s.talk('aarav') * 0.85;
        if (s.lt < 5) {
          cam(ctx, 1 + 0.5 * ease(s.lt / 5), W / 2, lerp(H * 0.5, H * 0.38, ease(s.lt / 5)));
          street(ctx, s.T, {
            mood: 0.4,
            power: 1,
            dawn: 0.15,
            screen: (c, x, y, w, h) => {
              c.fillStyle = '#2a2018';
              c.fillRect(x, y, w, h);
              portrait(c, x + w / 2, y + h * 0.56, 0.44, FACES.aarav, { brow: 0.3, mouth: talk }, s.T);
            },
          });
          crowd(ctx, s.T, { n: 16, y: H * 0.88, scale: 1, seed: 3, walk: false });
        } else {
          cam(ctx, 1.08 - 0.06 * ((s.lt - 5) / 5), W / 2, H * 0.5);
          city(ctx, s.T, { mood: 0.3, dawn: 0.15, pan: s.lt * 10, smokeAmount: 0.4 });
          // the same face, in light, above the towers of many cities
          ctx.globalAlpha = 0.82;
          glow(ctx, W / 2, H * 0.36, 460, '255,214,140', 0.4);
          portrait(ctx, W / 2, H * 0.4, 0.9, FACES.aarav, { brow: 0.3, mouth: talk }, s.T);
          ctx.globalAlpha = 1;
          wash(ctx, '255,200,120', 0.08);
        }
      },
    },
    {
      dur: 10, // the first acts of kindness
      draw(ctx, s) {
        const at = (s.T - ACT_START) / ACT_LEN;
        act(ctx, Math.min(6, Math.floor(at)), at % 1, s.T);
      },
      from: 'cut',
    },
    {
      dur: 10, // and more; each one makes a light
      draw(ctx, s) {
        const at = (s.T - ACT_START) / ACT_LEN;
        act(ctx, Math.min(6, Math.floor(at)), at % 1, s.T);
      },
      from: 'cut',
    },
    {
      dur: 12, // from above: millions of lights finding each other; the grey sky turns to sunrise
      from: 'gold',
      draw(ctx, s) {
        const lights = ramp(s.lt, 0.5, 9);
        cosmos(ctx, s.T, { drift: s.lt * 0.2 });
        rays(ctx, W / 2, H / 2, 24, 900, 0.12 * lights, s.T);
        earth(ctx, W / 2, H / 2 + 10, lerp(330, 250, ease(s.k)), s.T, {
          lights,
          dawn: lights,
          dark: 0.5 * (1 - lights),
        });
        wash(ctx, '255,200,120', 0.06 * lights);
      },
    },
    {
      dur: 10, // Kaal looks up. For the first time, his eyes hold someone else's light
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#0c070a'],
          [1, '#030205'],
        ]);
        const gold = ramp(s.lt, 1.5, 7);
        glow(ctx, W / 2, -80, 900, '255,214,130', 0.35 * gold);
        rays(ctx, W / 2, -120, 16, 1100, 0.14 * gold, s.T, '255,226,160', Math.PI * 0.7, Math.PI * 0.15);
        kaalFace(ctx, W / 2, H * 0.54 + 10 * gold, 0.95 + 0.12 * s.k, { gold, squint: 0, eyes: 1 }, s.T);
      },
    },
  ],

  score(m) {
    // starts alone at the piano, and gathers instruments as people answer
    const piano = [
      [0, 0, 2],
      [2, 2, 2],
      [4, 4, 3],
      [8, 2, 2],
      [10, 4, 2],
      [12, 5, 3],
      [16, 4, 2],
      [18, 7, 4],
    ];
    m.melody('piano', 1, piano, { root: 196, scale: SCALES.yaman, beat: 0.7, gain: 0.09 });
    m.pad(6, 38, [98, 146.8, 196], 0.04, 4);
    m.tanpura(8, 38, 98, 0.04);
    const flute = [
      [0, 7, 2],
      [2, 9, 2],
      [4, 8, 4],
      [9, 9, 2],
      [11, 11, 2],
      [13, 12, 4],
      [18, 11, 2],
      [20, 9, 5],
    ];
    m.melody('flute', 10, flute, { root: 196, scale: SCALES.yaman, beat: 0.6, gain: 0.06 });
    m.pad(18, 38, [196, 246.9, 293.7, 392], 0.04, 5);
    m.choir(24, 50, [196, 246.9, 293.7], 0.04);
    // every act of kindness: a bell and a rising pluck; the drums quicken
    for (let i = 0; i < 7; i++) {
      const t = ACT_START + i * ACT_LEN + ACT_LEN * 0.4;
      const f = 392 * 2 ** (SCALES.yaman[i] / 12);
      m.bell(t, f * 2, 0.07, 3);
      m.pluck(t, f, 0.07, 2);
      m.pluck(t + 0.25, f * 1.5, 0.05, 2);
    }
    for (let t = 18; t < 38; t += 0.5)
      m.drum(t, (t % 1 === 0 ? 0.13 : 0.07) * (0.5 + (t - 18) / 28), t % 1 === 0 ? 120 : 190, 80, 0.16);
    m.riser(33, 37.9, 196, 392, 0.05);
    // the Earth: everything at once
    m.impact(38.1, 0.7);
    m.pad(38, 50, [98, 146.8, 196, 246.9, 293.7, 392, 493.9], 0.06, 1.2);
    m.choir(38, 50, [392, 493.9, 587.3], 0.035, [900, 1300]);
    for (let t = 38.1; t < 49; t += 1) {
      m.drum(t, 0.3, 90, 48, 0.4);
      m.drum(t + 0.5, 0.14, 150, 100, 0.2);
    }
    m.theme('flute', 38.6, { root: 392, beat: 0.58, gain: 0.065 }); // the theme in full: flute over plucked strings
    m.theme('pluck', 38.6, { root: 196, beat: 0.58, gain: 0.06 });
    m.bell(48.2, 196, 0.16, 6);
    // Kaal: a low unease under the warmth
    m.drone(49, 59.2, [36.7, 55, 58.3], 0.12, 180);
    m.sweep(51.5, 5.5, 0.07, 2600, 300, 2);
    m.bell(57, 98, 0.12, 3);
  },
});
