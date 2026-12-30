// Scene 2 – The First Warning (0:50–1:35)
import { H, TAU, W, backdrop, cam, clamp, dot, ease, glow, lerp, motes, poly, ramp, wash } from '../draw.js';
import { AARAV, FACES, person, portrait } from '../people.js';
import { makeScene } from '../scene.js';
import { emblem, himalaya } from '../world.js';

// Aarav's research room at night: books, relics, two glowing screens.
function room(ctx, T) {
  backdrop(ctx, [
    [0, '#0e1016'],
    [1, '#1a1612'],
  ]);
  // back wall shelves
  for (let shelf = 0; shelf < 4; shelf++) {
    const y = 90 + shelf * 108;
    ctx.fillStyle = '#241c14';
    ctx.fillRect(40, y + 84, 560, 10);
    for (let i = 0; i < 26; i++) {
      const r = Math.abs(Math.sin(i * 12.9 + shelf * 7.3) * 43758.5) % 1;
      const h = 54 + r * 26;
      ctx.fillStyle = ['#5a2e22', '#2e4a3a', '#3a3250', '#6a5228', '#44484e', '#5a3a2a'][Math.floor(r * 6)];
      ctx.fillRect(48 + i * 21, y + 84 - h, 17, h);
      ctx.fillStyle = 'rgba(230,200,140,0.35)';
      ctx.fillRect(48 + i * 21, y + 84 - h + 10, 17, 3);
    }
  }
  // relics: a clay pot, a small stone figure, a brass lamp
  ctx.fillStyle = '#7a4a2a';
  dot(ctx, 700, 250, 34, 40);
  ctx.fillStyle = '#4a4a44';
  poly(ctx, [770, 290, 830, 290, 822, 200, 800, 176, 778, 200]);
  ctx.fillStyle = '#241c14';
  ctx.fillRect(640, 290, 240, 10);
  // window onto the city night
  ctx.fillStyle = '#16202e';
  ctx.fillRect(940, 80, 250, 230);
  for (let i = 0; i < 9; i++) {
    ctx.fillStyle = '#0c121c';
    ctx.fillRect(950 + i * 26, 310 - 60 - ((i * 37) % 110), 20, 200);
    ctx.fillStyle = 'rgba(255,210,140,0.5)';
    ctx.fillRect(954 + i * 26, 250 - ((i * 37) % 110) + 20, 4, 5);
  }
  ctx.strokeStyle = '#2e241a';
  ctx.lineWidth = 10;
  ctx.strokeRect(940, 80, 250, 230);
  ctx.beginPath();
  ctx.moveTo(1065, 80);
  ctx.lineTo(1065, 310);
  ctx.stroke();
  // a warm lamp, and the cold light of the screens
  glow(ctx, 330, 60, 420, '255,180,100', 0.22 + 0.02 * Math.sin(T * 9));
  ctx.fillStyle = '#3a2c18';
  poly(ctx, [290, 30, 370, 30, 400, 84, 260, 84]);
}

function desk(ctx, T) {
  // screens on the right of the desk
  for (const [x, y, w, h] of [
    [760, 330, 250, 160],
    [1030, 350, 200, 140],
  ]) {
    ctx.fillStyle = '#0a0c10';
    ctx.fillRect(x - 8, y - 8, w + 16, h + 16);
    const screen = ctx.createLinearGradient(x, y, x, y + h);
    screen.addColorStop(0, '#2a6a88');
    screen.addColorStop(1, '#123a52');
    ctx.fillStyle = screen;
    ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = 'rgba(170,230,255,0.55)';
    ctx.lineWidth = 2;
    for (let i = 0; i < 6; i++) {
      ctx.beginPath();
      ctx.moveTo(x + 14, y + 20 + i * 20);
      ctx.lineTo(x + 14 + (0.3 + 0.6 * Math.abs(Math.sin(i * 3.1 + Math.floor(T * 0.7)))) * (w - 28), y + 20 + i * 20);
      ctx.stroke();
    }
    ctx.fillStyle = '#0a0c10';
    ctx.fillRect(x + w / 2 - 8, y + h + 8, 16, 40);
    glow(ctx, x + w / 2, y + h / 2, 330, '120,200,240', 0.2);
  }
  ctx.fillStyle = '#2a1e14';
  ctx.fillRect(-500, 536, W + 1000, 400);
  ctx.fillStyle = '#3a2a1c';
  ctx.fillRect(-500, 528, W + 1000, 14);
  // books and the rolled map on the desk
  ctx.fillStyle = '#5a2e22';
  ctx.fillRect(120, 494, 150, 22);
  ctx.fillStyle = '#2e4a3a';
  ctx.fillRect(134, 474, 130, 20);
  ctx.fillStyle = '#d9c49a';
  poly(ctx, [330, 520, 660, 500, 668, 528, 336, 548]);
  ctx.fillStyle = '#b89a6a';
  dot(ctx, 333, 534, 9, 14);
}

// The grandfather's map: mountains, a dotted path, and one mark that matters.
function map(ctx, T, lit) {
  ctx.fillStyle = '#1a140e';
  ctx.fillRect(-600, -600, 3200, 2200);
  const paper = ctx.createRadialGradient(900, 500, 100, 900, 500, 1300);
  paper.addColorStop(0, '#e2cc9c');
  paper.addColorStop(1, '#a8885a');
  ctx.fillStyle = paper;
  poly(ctx, [-60, 40, 1960, 0, 2000, 1040, -20, 1090]);
  ctx.strokeStyle = 'rgba(90,60,30,0.75)';
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  // ink mountains
  for (let i = 0; i < 15; i++) {
    const r = Math.abs(Math.sin(i * 7.77) * 9871.3) % 1;
    const x = 120 + i * 122;
    const y = 520 + Math.sin(i * 1.7) * 150;
    const h = 120 + r * 150;
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(x - h * 0.7, y);
    ctx.lineTo(x, y - h);
    ctx.lineTo(x + h * 0.7, y);
    ctx.moveTo(x - h * 0.22, y - h * 0.68);
    ctx.lineTo(x - h * 0.05, y - h * 0.5);
    ctx.lineTo(x + h * 0.12, y - h * 0.7);
    ctx.stroke();
    ctx.lineWidth = 1.5;
    for (let k = 1; k < 5; k++) {
      ctx.beginPath();
      ctx.moveTo(x + k * h * 0.12, y - h + k * h * 0.2);
      ctx.lineTo(x + k * h * 0.12 + 16, y - h + k * h * 0.2 + 46);
      ctx.stroke();
    }
  }
  // a river, a dotted path, a compass
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(60, 860);
  ctx.bezierCurveTo(500, 760, 800, 960, 1900, 800);
  ctx.stroke();
  ctx.setLineDash([14, 14]);
  ctx.lineWidth = 4;
  ctx.strokeStyle = 'rgba(130,40,24,0.8)';
  ctx.beginPath();
  ctx.moveTo(160, 960);
  ctx.bezierCurveTo(500, 700, 900, 880, 1180, 560);
  ctx.quadraticCurveTo(1300, 420, 1470, 380);
  ctx.stroke();
  ctx.setLineDash([]);
  ctx.strokeStyle = 'rgba(90,60,30,0.75)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.arc(320, 260, 80, 0, TAU);
  ctx.stroke();
  for (let k = 0; k < 8; k++) {
    const a = (k / 8) * TAU;
    ctx.beginPath();
    ctx.moveTo(320, 260);
    ctx.lineTo(320 + Math.cos(a) * (k % 2 ? 60 : 104), 260 + Math.sin(a) * (k % 2 ? 60 : 104));
    ctx.stroke();
  }
  // the hidden temple's mark, high in the mountains
  emblem(ctx, 1500, 350, 58, lit, T, 'rgba(120,40,24,0.9)');
}

// The stone pendant on its cord.
function pendant(ctx, x, y, r, lit, T) {
  ctx.strokeStyle = '#3a2a1c';
  ctx.lineWidth = r * 0.07;
  ctx.beginPath();
  ctx.moveTo(x - r * 0.5, y - r * 2.6);
  ctx.lineTo(x, y - r * 0.95);
  ctx.lineTo(x + r * 0.5, y - r * 2.6);
  ctx.stroke();
  const stone = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r);
  stone.addColorStop(0, '#8e877a');
  stone.addColorStop(1, '#4a453d');
  ctx.fillStyle = stone;
  dot(ctx, x, y, r);
  ctx.strokeStyle = 'rgba(30,26,22,0.6)';
  ctx.lineWidth = r * 0.04;
  ctx.beginPath();
  ctx.arc(x, y, r * 0.9, 0, TAU);
  ctx.stroke();
  emblem(ctx, x, y, r * 0.62, lit, T, '#2e2a25');
}

export default makeScene('s02', {
  note: 'THE LAST LIGHT, scene 2: Aarav finds the same symbol on his grandfather’s map and pendant. It wakes when he touches it.',
  shots: [
    {
      dur: 8, // Aarav alone at his desk, lit by his screens
      draw(ctx, s) {
        cam(ctx, 1.02 + 0.07 * s.k, W * 0.52, H * 0.52);
        room(ctx, s.T);
        person(ctx, 500, 700, 2.5, AARAV, { lean: 0.16, armR: [60, 44], armL: [40, 56], headTilt: 0.25 }, s.T);
        desk(ctx, s.T);
        glow(ctx, 610, 300, 260, '120,200,240', 0.2);
        wash(ctx, '8,10,18', 0.2);
      },
    },
    {
      dur: 9, // the hand-drawn map, east across the mountains to the mark
      draw(ctx, s) {
        const x = lerp(560, 1420, ease(s.k));
        ctx.translate(W / 2 - x * 0.82, H / 2 - lerp(560, 380, ease(s.k)) * 0.82);
        ctx.scale(0.82, 0.82);
        map(ctx, s.T, 0);
        glow(ctx, x, 460, 700, '255,190,110', 0.14);
      },
    },
    {
      dur: 8, // he lifts the pendant: the same symbol
      draw(ctx, s) {
        const seen = ramp(s.lt, 1.6, 2.6);
        backdrop(ctx, [
          [0, '#12141c'],
          [1, '#1e1812'],
        ]);
        glow(ctx, W * 0.2, H * 0.2, 500, '255,180,100', 0.14);
        glow(ctx, W * 0.9, H * 0.6, 460, '120,200,240', 0.14);
        portrait(
          ctx,
          W * 0.4,
          H * 0.5,
          1.5 + 0.06 * s.k,
          FACES.aarav,
          {
            gaze: [0.75, 0.45],
            raise: seen * 0.9,
            open: 1 + seen * 0.3,
            brow: -0.3 * seen,
            mouth: s.talk('aarav') * 0.85,
            turn: 0.5,
          },
          s.T,
        );
        const py = lerp(H * 1.2, H * 0.62, ease(clamp(s.lt / 1.6)));
        pendant(ctx, W * 0.78, py + Math.sin(s.T * 1.4) * 5, 86, 0, s.T);
      },
    },
    {
      dur: 10, // his finger touches the symbol, and it wakes
      draw(ctx, s) {
        const touch = 4.2;
        const lit = ramp(s.lt, touch, touch + 3.5);
        cam(ctx, 1 + 0.12 * s.k, W / 2, H / 2);
        backdrop(ctx, [
          [0, '#0c0d12'],
          [1, '#17130f'],
        ]);
        glow(ctx, W / 2, H / 2, 620, '255,196,110', 0.3 * lit);
        pendant(ctx, W / 2, H * 0.5, 210, lit, s.T);
        // the fingertip comes in from the lower right and rests on the stone
        const reach = ease(clamp(s.lt / touch));
        const fx = lerp(W * 1.1, W * 0.5 + 70, reach);
        const fy = lerp(H * 1.1, H * 0.5 + 60, reach);
        ctx.strokeStyle = '#b9794a';
        ctx.lineCap = 'round';
        ctx.lineWidth = 92;
        ctx.beginPath();
        ctx.moveTo(fx + 520, fy + 430);
        ctx.lineTo(fx + 46, fy + 40);
        ctx.stroke();
        ctx.fillStyle = 'rgba(240,206,170,0.5)';
        dot(ctx, fx + 30, fy + 16, 26, 20, 0.7);
        motes(ctx, s.T, { n: 70, color: '255,220,150', size: 2.6, speed: 0.05, a: 0.25 + 0.75 * lit, seed: 4 });
      },
    },
    {
      dur: 10, // far away, lightning over the Himalayas
      draw(ctx, s) {
        const strikes = [0.5, 3.4, 5.1, 7.6];
        const flash = Math.max(...strikes.map((t) => (s.lt >= t ? Math.exp(-(s.lt - t) * 5) : 0)));
        cam(ctx, 1.02 + 0.1 * s.k, W / 2, H * 0.48);
        himalaya(ctx, s.T, { storm: 1, flash, pan: s.lt * 6 });
        emblem(ctx, W * 0.5, H * 0.36, 16, 0.5 + 0.5 * Math.sin(s.T * 2), s.T);
      },
    },
  ],

  score(m) {
    for (let t = 0.3; t < 17; t += 1) m.drum(t, t % 2 < 1 ? 0.07 : 0.05, 1900, 1300, 0.03); // the clock
    m.tanpura(1, 34, 110, 0.06);
    m.drone(8, 44, [55, 82.4], 0.08, 220);
    m.sweep(8.2, 0.9, 0.08, 3000, 5000, 3); // paper
    m.pad(17, 36, [220, 261.6, 329.6], 0.04, 3);
    m.piano(18.2, 440, 0.07);
    m.piano(19.4, 392, 0.06);
    // the symbol wakes: a ringing metal tone
    m.bell(29.2, 880, 0.1, 5);
    m.bell(29.3, 1318.5, 0.05, 4);
    m.pad(29, 35.5, [880, 1108.7, 1320], 0.016, 2);
    m.riser(31, 35, 110, 330, 0.06);
    for (const t of [35.5, 38.4, 40.1, 42.6]) m.thunder(t, 0.45);
    for (let t = 36; t < 44; t += 0.75) m.drum(t, 0.2 + (t - 36) * 0.03, 80, 44, 0.3);
    m.pad(35, 44.2, [110, 164.8, 220, 261.6], 0.06, 3);
  },
});
