// Scene 9 – Kaal Enters the Human World (6:30–7:20)
import { H, W, backdrop, cam, ease, glow, lerp, motes, ramp, smoke, wash } from '../draw.js';
import { crowd, kaal, kaalFace } from '../people.js';
import { makeScene } from '../scene.js';
import { city, street } from '../world.js';

/** Black smoke rolling down the avenue toward us. */
function streetSmoke(ctx, T, amount) {
  for (let i = 0; i < 9; i++) {
    smoke(ctx, W * (0.08 + i * 0.105), H * (0.72 + (i % 3) * 0.08), T, {
      height: 420,
      width: 1.6 + (i % 2),
      a: 0.9 * amount,
      color: '6,4,8',
      seed: i,
      speed: 0.07,
      drift: i % 2 ? 60 : -60,
    });
  }
  wash(ctx, '10,4,6', 0.16 * amount);
}

export default makeScene('s09', {
  note: 'THE LAST LIGHT, scene 9: the first light has woken, and so has the darkness. Kaal steps into the city and speaks to humanity.',
  shots: [
    {
      dur: 8, // a void; two red eyes, slowly
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#030205'],
          [1, '#010002'],
        ]);
        ctx.globalAlpha = ramp(s.lt, 2.2, 7);
        kaalFace(ctx, W / 2, H * 0.52, 0.5 + 0.16 * s.k, { eyes: ramp(s.lt, 2.6, 6.5), squint: 0.35 }, s.T);
        ctx.globalAlpha = 1;
      },
    },
    {
      dur: 10, // he rises out of black smoke, taller than the towers; the sky turns red
      draw(ctx, s) {
        const form = ramp(s.lt, 0.5, 8);
        cam(ctx, 1.12 - 0.1 * s.k, W / 2, H * 0.48);
        city(ctx, s.T, { mood: form, pan: s.lt * 10, power: 1 - 0.3 * form, smokeAmount: 1 });
        glow(ctx, W / 2, H * 0.36, 520, '200,20,16', 0.4 * form);
        kaal(ctx, W / 2, H * 1.2, 2.5, { form, eyes: ramp(s.lt, 5, 8) }, s.T);
        motes(ctx, s.T, { n: 70, color: '255,70,30', size: 2.4, speed: 0.1, a: 0.8 * form, seed: 9 });
        // lightning inside the red cloud
        const strike = Math.max(0, 1 - ((s.lt * 0.9) % 2.3) * 6) * form;
        glow(ctx, W * (0.2 + 0.6 * (Math.floor(s.lt * 0.39) % 2)), H * 0.14, 520, '255,170,150', 0.45 * strike);
        // the nearest rooftops stay in front of him
        ctx.fillStyle = '#07050a';
        for (let i = 0; i < 12; i++) ctx.fillRect(i * 120 - 60, H * 0.86 - ((i * 53) % 90), 100, 400);
      },
    },
    {
      dur: 10, // smoke pours through the streets; the lights begin to fail
      draw(ctx, s) {
        const fail = ramp(s.lt, 1, 9);
        cam(ctx, 1.02 + 0.06 * s.k, W / 2, H * 0.54);
        street(ctx, s.T, { mood: 0.4 + 0.6 * fail, power: 1 - 0.55 * fail, flicker: fail });
        crowd(ctx, s.T, { n: 16, y: H * 0.88, scale: 1, phones: 0.6 * (1 - fail), seed: 3, walk: fail < 0.5 });
        streetSmoke(ctx, s.T, fail * 0.8);
      },
    },
    {
      dur: 10, // panic; every screen goes black
      draw(ctx, s) {
        const shake = 3;
        cam(ctx, 1.08, W / 2 + Math.sin(s.T * 31) * shake, H * 0.55 + Math.cos(s.T * 27) * shake);
        street(ctx, s.T, { mood: 1, power: 0.14, flicker: 1 });
        crowd(ctx, s.T, { n: 20, y: H * 0.88, scale: 1, seed: 5, panic: 1 });
        crowd(ctx, s.T, { n: 6, y: H * 1.04, scale: 1.5, seed: 8, panic: 1 });
        streetSmoke(ctx, s.T, 1);
      },
    },
    {
      dur: 12, // his face fills the great screen, then everything
      draw(ctx, s) {
        const push = ease(ramp(s.lt, 2, 9.5));
        const talk = s.talk('kaal');
        cam(ctx, lerp(1, 4.2, push), W / 2, lerp(H * 0.5, H * 0.345, push));
        street(ctx, s.T, {
          mood: 1,
          power: 1,
          screen: (c, x, y, w, h) => {
            c.fillStyle = '#050206';
            c.fillRect(x, y, w, h);
            kaalFace(c, x + w / 2, y + h * 0.56, 0.36, { talk, squint: 0.2 }, s.T);
          },
        });
        crowd(ctx, s.T, { n: 16, y: H * 0.88, scale: 1, seed: 3, walk: false });
        wash(ctx, '90,0,0', 0.12 + 0.1 * talk);
      },
    },
  ],

  score(m) {
    m.drone(0, 49, [36.7, 38.9, 55], 0.17, 170);
    m.heartbeat(2.4, 0.5);
    m.heartbeat(4.6, 0.6);
    m.impact(8.1, 0.9); // he appears
    m.pad(8, 49, [55, 65.4, 77.8], 0.07, 3); // dark brass
    m.sweep(8.2, 5, 0.12, 200, 1400, 0.8);
    // dark percussion under his words
    for (let t = 18; t < 48; t += 1.5) {
      m.drum(t, 0.4, 70, 34, 0.5);
      m.drum(t + 0.75, 0.22, 110, 60, 0.25);
      m.drum(t + 1.125, 0.14, 150, 90, 0.15);
    }
    // electricity failing
    for (const t of [19.2, 20.7, 21.1, 23.4, 24.9, 26.2, 27.6, 29.1, 30.4, 33.8]) m.sweep(t, 0.12, 0.13, 5200, 2600, 7);
    // far-off cries
    for (const t of [28.6, 30.2, 32.5, 34.9, 36.3]) m.sweep(t, 0.9, 0.05, 1500, 800, 9);
    m.impact(38.1, 0.75);
    m.riser(41, 46.6, 55, 110, 0.07);
    m.impact(46.7, 0.9);
  },
});
