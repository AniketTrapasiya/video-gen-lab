// Scene 12 – The Last Light (9:10–10:00)
import { H, W, backdrop, cam, ease, glow, lerp, motes, ramp, rays, wash } from '../draw.js';
import { AARAV, kaal, kaalFace, person, shakti, silhouette } from '../people.js';
import { makeScene } from '../scene.js';
import { cosmos, earth, templeHall } from '../world.js';

export default makeScene('s12', {
  note: 'THE LAST LIGHT, scene 12: the light of humanity reaches Kaal. He cracks, and smiles. Six more gates are yet to open.',
  shots: [
    {
      dur: 8, // Kaal's dark dimension; golden light begins to reach it
      draw(ctx, s) {
        const gold = ramp(s.lt, 1.5, 8);
        cam(ctx, 1.06, W / 2, H * 0.5);
        backdrop(ctx, [
          [0, '#0a060a'],
          [1, '#020103'],
        ]);
        glow(ctx, W / 2, -100, 1000, '255,214,130', 0.5 * gold);
        rays(ctx, W / 2, -140, 18, 1200, 0.2 * gold, s.T, '255,226,160', Math.PI * 0.8, Math.PI * 0.1);
        kaal(ctx, W / 2, H * 1.06, 1.75, { gold: gold * 0.8 }, s.T);
        motes(ctx, s.T, { n: 90, color: '255,224,150', size: 2.6, speed: 0.07, dir: 1, a: gold, seed: 4 });
      },
    },
    {
      dur: 10, // his armour cracks; the smoke tears away from him
      draw(ctx, s) {
        const crack = ramp(s.lt, 0.3, 7);
        const shake = 5 * crack * (1 - ramp(s.lt, 8, 10));
        cam(ctx, 1.12 + 0.1 * s.k, W / 2 + Math.sin(s.T * 41) * shake, H * 0.46 + Math.cos(s.T * 37) * shake);
        backdrop(ctx, [
          [0, '#1c1208'],
          [1, '#050304'],
        ]);
        glow(ctx, W / 2, -100, 1100, '255,214,130', 0.6);
        rays(ctx, W / 2, -140, 18, 1200, 0.24, s.T, '255,226,160', Math.PI * 0.8, Math.PI * 0.1);
        kaal(ctx, W / 2, H * 1.06, 1.75, { gold: 0.8, crack, dissolve: ramp(s.lt, 3, 10) * 0.55 }, s.T);
        motes(ctx, s.T, {
          n: 60,
          color: '255,90,40',
          size: 2.4,
          speed: 0.12,
          box: [W * 0.25, 0, W * 0.5, H],
          a: 0.8 * crack,
          seed: 9,
        });
        motes(ctx, s.T, { n: 110, color: '255,224,150', size: 2.6, speed: 0.07, dir: 1, a: 1, seed: 4 });
      },
    },
    {
      dur: 8, // and then he smiles
      draw(ctx, s) {
        backdrop(ctx, [
          [0, '#150d08'],
          [1, '#030203'],
        ]);
        glow(ctx, W / 2, -80, 900, '255,214,130', 0.3);
        kaalFace(
          ctx,
          W / 2,
          H * 0.54,
          1.0 + 0.25 * ease(s.k),
          { crack: 1, gold: 0.5 * (1 - s.k), smile: ramp(s.lt, 0.6, 2.4), squint: 0.45, talk: s.talk('kaal') },
          s.T,
        );
        wash(ctx, '120,0,0', 0.1 * s.k);
      },
    },
    {
      dur: 8, // in the temple: seven symbols, and only one of them alight
      draw(ctx, s) {
        cam(ctx, 1.9 - 0.3 * ease(s.k), W / 2, lerp(H * 0.36, H * 0.44, ease(s.k)));
        templeHall(ctx, s.T, { awake: 0.4, warm: 0.4, only: 1, lit: ramp(s.lt, 0.4, 2.2) });
        // six pulses: the six that are still dark
        for (let i = 0; i < 6; i++) {
          const k = (s.lt - 1.2 - i * 0.8) / 0.9;
          if (k > 0 && k < 1) glow(ctx, W / 2, H * 0.36, 260, '120,20,20', 0.22 * (1 - k));
        }
        person(ctx, W / 2 - 30, H * 0.71, 0.5, silhouette('#080706', AARAV), { headTilt: -0.4 }, s.T);
        ctx.globalAlpha = ramp(s.lt, 2.6, 4.4);
        shakti(ctx, W / 2 + 46, H * 0.71, 0.42, { talk: s.talk('shakti'), aura: 0.8 }, s.T);
        ctx.globalAlpha = 1;
      },
    },
    {
      dur: 9, // out past the Earth: seven realms, one for each light
      draw(ctx, s) {
        cosmos(ctx, s.T, { realms: ramp(s.lt, 1, 7.5), drift: s.lt * 0.6 });
        const r = lerp(150, 46, ease(s.k));
        earth(ctx, W / 2, lerp(H * 0.56, H * 0.6, s.k), r, s.T, { lights: 1, dawn: 0.6 });
      },
    },
    {
      dur: 7, // something vast moves behind the stars. Black. The title
      draw(ctx, s) {
        const cut = 3.6;
        if (s.lt < cut) {
          cosmos(ctx, s.T, { realms: 1, drift: 5.4 + s.lt * 0.6, shadow: ramp(s.lt, 0.2, 3.2) });
          earth(ctx, W / 2, H * 0.6, 46, s.T, { lights: 1, dawn: 0.6 });
        } else {
          ctx.fillStyle = '#000';
          ctx.fillRect(0, 0, W, H);
          const a = ramp(s.lt, cut + 0.5, cut + 1.3);
          ctx.globalAlpha = a;
          ctx.textAlign = 'center';
          ctx.fillStyle = '#f4dfae';
          ctx.font = '600 76px "Noto Serif", Georgia, serif';
          ctx.fillText('THE LAST LIGHT', W / 2, H * 0.44);
          ctx.fillStyle = '#c9a25a';
          ctx.font = '34px "Noto Sans Devanagari", "Noto Sans", system-ui, sans-serif';
          ctx.fillText('जब संसार अंधकार में डूब गया', W / 2, H * 0.44 + 64);
          ctx.fillStyle = '#8a7a5a';
          ctx.font = '24px "Noto Sans", system-ui, sans-serif';
          ctx.fillText('END OF EPISODE 1', W / 2, H * 0.44 + 130);
          ctx.globalAlpha = 1;
        }
      },
      from: 'cut',
    },
  ],

  score(m) {
    m.drone(0, 26, [36.7, 55, 58.3], 0.13, 190);
    m.choir(1, 18, [196, 246.9, 293.7], 0.04); // the light arriving
    m.sweep(8.2, 9, 0.1, 300, 1800, 0.8); // armour breaking
    for (const t of [8.5, 10.4, 12.1, 13.3, 14.6, 15.4]) m.sweep(t, 0.3, 0.16, 3000, 900, 5);
    m.impact(8.3, 0.6);
    m.pad(18, 26, [55, 58.3, 82.4], 0.06, 1);
    m.bell(26.4, 392, 0.14, 5); // the one symbol alight
    for (let i = 0; i < 6; i++) m.drum(27.2 + i * 0.8, 0.5, 52, 30, 0.7); // six low pulses
    m.pad(26, 43, [98, 146.8, 196, 293.7], 0.05, 3);
    m.choir(34, 43, [293.7, 392, 493.9], 0.03, [900, 1300]);
    m.theme('bell', 34.4, { root: 392, beat: 0.62, gain: 0.03, notes: 7 }); // the theme, far away and unfinished
    m.riser(40, 43, 55, 110, 0.07);
    m.impact(43.1, 1); // the shadow
    m.choir(43.2, 47.6, [146.8, 220, 293.7, 440], 0.09); // one held choral note
    m.pad(43.2, 47.4, [36.7, 55], 0.1, 0.4);
    // nothing after 48: the last two seconds are silent
  },
});
