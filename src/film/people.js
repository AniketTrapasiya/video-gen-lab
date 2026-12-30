// Characters. One figure painter draws every human in the film from a "look" (who they are) and a
// "pose" (what they are doing), so a character is identical in every shot.
import { TAU, clamp, dot, glow, lerp, limb, poly } from './draw.js';
import { animeHead } from '../manga/face.js';

// ---- looks ----

export const AARAV = {
  skin: '#b9794a',
  hair: '#15100c',
  hairStyle: 'shoulder',
  kind: 'kurta',
  top: '#4e3423',
  bottom: '#33241a',
  accent: '#8a5a2e',
};
export const GIRL = {
  skin: '#c08552',
  hair: '#17110d',
  hairStyle: 'pigtails',
  kind: 'frock',
  top: '#b8475a',
  bottom: '#b8475a',
  accent: '#f0c050',
  h: 0.56,
  head: 1.32,
};
export const MOTHER = {
  skin: '#b9794a',
  hair: '#17110d',
  hairStyle: 'bun',
  kind: 'sari',
  top: '#3f5f8a',
  bottom: '#4b74a6',
  accent: '#d9b35c',
};
export const OLD_WOMAN = {
  skin: '#a8703f',
  hair: '#d8d2c8',
  hairStyle: 'cover',
  kind: 'sari',
  top: '#6e3328',
  bottom: '#cdb08a',
  accent: '#8a3a2a',
  h: 0.92,
  stoop: 0.22,
};
export const OLD_MAN = {
  skin: '#a8703f',
  hair: '#e6e0d6',
  hairStyle: 'turban',
  kind: 'dhoti',
  top: '#e8e0cc',
  bottom: '#efe8d6',
  accent: '#c96a2a',
  h: 0.95,
  stoop: 0.16,
};
export const FARMER = {
  skin: '#a96c3c',
  hair: '#17110d',
  hairStyle: 'turban',
  kind: 'dhoti',
  top: '#d9cfb8',
  bottom: '#e6dcc4',
  accent: '#b8402a',
};
export const VILLAGE_WOMAN = {
  skin: '#b57945',
  hair: '#17110d',
  hairStyle: 'cover',
  kind: 'sari',
  top: '#2f7a5a',
  bottom: '#3c9a70',
  accent: '#e8c15a',
};
export const VILLAGE_CHILD = {
  skin: '#b9794a',
  hair: '#17110d',
  hairStyle: 'pigtails',
  kind: 'frock',
  top: '#e0a030',
  bottom: '#e0a030',
  accent: '#fff',
  h: 0.52,
  head: 1.34,
};
export const BOY = {
  skin: '#b57945',
  hair: '#17110d',
  hairStyle: 'short',
  kind: 'kurta',
  top: '#4f8f8a',
  bottom: '#6a5a44',
  h: 0.58,
  head: 1.3,
};
export const CITIZEN = {
  skin: '#b9794a',
  hair: '#17110d',
  hairStyle: 'short',
  kind: 'suit',
  top: '#3a4254',
  bottom: '#262b38',
};
export const DOCTOR = {
  skin: '#c08552',
  hair: '#17110d',
  hairStyle: 'bun',
  kind: 'suit',
  top: '#f2f4f6',
  bottom: '#5a6a7a',
  accent: '#d94a4a',
};
export const SAGE = {
  skin: '#a8703f',
  hair: '#ece6da',
  hairStyle: 'bun',
  kind: 'robe',
  top: '#d9772b',
  bottom: '#e08a2e',
  accent: '#b8521a',
  stoop: 0.1,
};
/** A flat dark figure for crowds and distance. */
export const silhouette = (color = '#0b0d14', base = CITIZEN) => ({ ...base, sil: color });

const ARMS = {
  down: [16, 52],
  forward: [52, 4],
  offer: [50, 22],
  up: [26, -78],
  chest: [14, 26],
  face: [18, -26],
  phone: [26, 14],
  dig: [40, 48],
  pray: [20, 22],
};

/**
 * Draws a person standing on (x, y), facing right unless pose.flip.
 * pose: walk (phase), kneel 0..1, sit 0..1, lean (radians, forward), armR / armL (name from ARMS or [dx, dy]
 * from the shoulder), headTilt, flip, prop ('phone' | 'torch' | 'bottle' | 'pot' | 'stone' | 'sapling' | 'staff' | 'pendant')
 * @returns {{head: number[], hand: number[], chest: number[]}} stage positions, for lights and props
 */
export function person(ctx, x, y, s, look, pose = {}, T = 0) {
  const L = {
    skin: '#b9794a',
    hair: '#17110d',
    hairStyle: 'short',
    kind: 'kurta',
    top: '#555',
    bottom: '#333',
    h: 1,
    head: 1,
    stoop: 0,
    ...look,
  };
  const flat = L.sil;
  const c = (color) => flat || color;
  const dir = pose.flip ? -1 : 1;
  const k = s * L.h;
  const kneel = pose.kneel || 0;
  const sit = pose.sit || 0;
  const walking = pose.walk !== undefined;
  const phase = pose.walk || 0;
  const lean = (pose.lean || 0) + L.stoop;

  ctx.save();
  ctx.translate(x, y);
  ctx.scale(k * dir, k);
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';

  // a soft shadow where the figure meets the ground (crowd silhouettes are dark already)
  if (!flat && pose.shadow !== false) {
    const reach = 30 + sit * 24 + kneel * 22;
    const shadow = ctx.createRadialGradient(4, 0, 2, 4, 0, reach);
    shadow.addColorStop(0, 'rgba(0,0,0,0.34)');
    shadow.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.save();
    ctx.scale(1, 0.26);
    ctx.fillStyle = shadow;
    ctx.fillRect(4 - reach, -reach, reach * 2, reach * 2);
    ctx.restore();
  }

  const hipY = -96 + kneel * 44 + sit * 64 - (walking ? Math.abs(Math.cos(phase)) * 3 : 0);
  const breath = walking ? 0 : Math.sin(T * 1.7 + x * 0.013) * 1.1; // chest rises and falls
  const shX = Math.sin(lean) * 58;
  const shY = hipY - 58 * Math.cos(lean) - breath;
  const headX = shX + Math.sin(lean + (pose.headTilt || 0)) * 26;
  const headY = shY - 25;
  const long = L.kind === 'sari' || L.kind === 'robe';

  // a cape or cloak hangs behind the whole figure
  if (L.cape) {
    ctx.fillStyle = c(L.capeColor || L.accent || shade(L.bottom, -20));
    ctx.beginPath();
    ctx.moveTo(shX - 20, shY);
    ctx.lineTo(shX + 14, shY);
    for (let i = 0; i <= 6; i++) ctx.lineTo(lerp(16, -52, i / 6) + Math.sin(T * 2.4 + i) * 3, hipY + 62 + (i % 2) * 8);
    ctx.closePath();
    ctx.fill();
  }

  // far arm first, so the body covers its shoulder
  const armTarget = (name, swing) => {
    const t = Array.isArray(name) ? name : ARMS[name || 'down'];
    const sway = name ? 0 : swing;
    return [shX + t[0] + sway, shY + 6 + t[1]];
  };
  const sleeve =
    L.bareArms || (L.kind === 'dhoti' && !L.vest) || L.kind === 'sari' || L.kind === 'frock' ? c(L.skin) : c(L.top);
  const far = armTarget(pose.armL, walking ? Math.sin(phase) * 16 : 0);
  limb(ctx, shX - 4, shY + 6, far[0] - 8, far[1], 34, 34, far[1] < shY ? 1 : -1, 9, flat || shade(sleeve, -18));
  ctx.fillStyle = c(shade(L.skin, -18));
  dot(ctx, far[0] - 8, far[1], 5);

  // legs
  if (sit > 0.5) {
    ctx.fillStyle = c(L.bottom);
    dot(ctx, 8, -15, 46, 15);
    ctx.fillStyle = c(shade(L.skin, -10));
    dot(ctx, 46, -9, 9, 5);
  } else if (!long) {
    const legColor = L.kind === 'dhoti' || L.kind === 'frock' ? c(L.skin) : c(L.bottom);
    const foot = (p, base) => (walking ? [Math.sin(p) * 26, -Math.max(0, Math.cos(p)) * 9] : [base, 0]);
    // kneeling: back knee on the ground under the hip, front knee raised
    const back = kneel > 0.5 ? [-58, -4] : foot(phase + Math.PI, -8);
    const front = kneel > 0.5 ? [26, 0] : foot(phase, 10);
    limb(ctx, -5, hipY, back[0], back[1], 50, 50, -1, 13, flat || shade(legColor, -16));
    limb(ctx, 5, hipY, front[0], front[1], 50, 50, -1, 13, legColor);
    ctx.fillStyle = c('#2a1c12');
    dot(ctx, back[0] + 5, back[1] - 1, 10, 4.5);
    dot(ctx, front[0] + 5, front[1] - 1, 10, 4.5);
  }

  // clothes on the body
  const sway = walking ? Math.sin(phase * 2) * 3 : Math.sin(T * 1.6 + x * 0.01) * 1.5;
  ctx.fillStyle = c(L.bottom);
  if (long) {
    const floor = sit > 0.5 ? -6 : 0;
    poly(ctx, [-17, hipY - 8, 17, hipY - 8, 25 + sway, floor - 2, -25 + sway, floor - 2]);
    if (!flat) {
      ctx.strokeStyle = 'rgba(0,0,0,0.16)';
      ctx.lineWidth = 1.5;
      for (const fx of [-10, 0, 10]) {
        ctx.beginPath();
        ctx.moveTo(fx * 0.6, hipY);
        ctx.lineTo(fx * 1.5 + sway, floor - 6);
        ctx.stroke();
      }
      if (L.accent) {
        ctx.fillStyle = L.accent;
        poly(ctx, [-25 + sway, floor - 10, 25 + sway, floor - 10, 25 + sway, floor - 2, -25 + sway, floor - 2]);
      }
    }
  } else if (L.kind === 'dhoti' || L.kind === 'frock') {
    const hem = hipY + (L.kind === 'frock' ? 40 : 44) * (1 - kneel * 0.4);
    poly(ctx, [-16, hipY - 8, 16, hipY - 8, 24 + sway, hem, -24 + sway, hem]);
  }
  ctx.fillStyle = c(L.kind === 'dhoti' && !L.vest ? L.skin : L.top);
  const hem = L.kind === 'kurta' ? hipY + (L.long ? 62 : 34) * (1 - sit) : hipY + 4;
  if (L.kind === 'frock') {
    poly(ctx, [shX - 15, shY, shX + 15, shY, 17, hipY - 6, -17, hipY - 6]);
  } else {
    ctx.beginPath();
    ctx.moveTo(shX - 19, shY + 2);
    ctx.quadraticCurveTo(shX, shY - 7, shX + 19, shY + 2);
    ctx.lineTo(21 + (L.kind === 'kurta' ? sway * 0.5 : 0), hem);
    ctx.lineTo(-21 + (L.kind === 'kurta' ? sway * 0.5 : 0), hem);
    ctx.closePath();
    ctx.fill();
  }
  if (!flat && !L.plain && (L.kind === 'sari' || L.kind === 'robe')) {
    // pallu: the drape across the body and over the shoulder
    ctx.fillStyle = L.bottom;
    poly(ctx, [shX - 19, shY + 2, shX - 6, shY - 4, 21, hipY - 4, 8, hipY + 2]);
    ctx.fillStyle = L.accent || L.bottom;
    poly(ctx, [shX - 19, shY + 2, shX - 15, shY - 1, 11, hipY, 8, hipY + 2]);
  }
  if (!flat && L.kind === 'kurta' && L.accent) {
    ctx.strokeStyle = L.accent;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(shX + 2, shY - 2);
    ctx.lineTo(3, hipY - 12);
    ctx.stroke();
  }
  if (!flat && L.kind === 'dhoti' && L.accent) {
    ctx.fillStyle = L.accent;
    poly(ctx, [-17, hipY - 12, 17, hipY - 12, 17, hipY - 5, -17, hipY - 5]);
  }

  // head
  const hr = 13.5 * L.head;
  ctx.fillStyle = c(L.skin);
  poly(ctx, [headX - 5, headY + 8, headX + 5, headY + 8, shX + 6, shY, shX - 6, shY]);
  if (!flat && L.tie) {
    ctx.fillStyle = L.accent || '#a02a2a';
    poly(ctx, [shX - 3, shY + 2, shX + 5, shY + 2, shX + 4, shY + 30, shX + 1, shY + 36, shX - 2, shY + 30]);
  }
  if (!flat && L.armor) {
    // breastplate bands and shoulder guards
    ctx.strokeStyle = 'rgba(255,255,255,0.4)';
    ctx.lineWidth = 2.5;
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      ctx.moveTo(shX - 17 + i * 1.5, shY + 14 + i * 12);
      ctx.quadraticCurveTo(shX, shY + 21 + i * 12, shX + 17 - i * 1.5, shY + 14 + i * 12);
      ctx.stroke();
    }
    ctx.fillStyle = shade(L.top, 40);
    dot(ctx, shX - 16, shY + 4, 9, 6);
    dot(ctx, shX + 17, shY + 4, 9, 6);
  }
  if (L.hood) {
    ctx.fillStyle = c(L.top);
    dot(ctx, headX - 3, headY + 2, 13.5 * L.head * 1.34, 13.5 * L.head * 1.4);
  }
  const style = L.hairStyle;
  ctx.fillStyle = c(style === 'cover' ? L.bottom : L.hair);
  if (style === 'shoulder' || style === 'long' || style === 'cover') {
    const len = style === 'shoulder' ? 34 : style === 'long' ? 62 : 48;
    ctx.beginPath();
    ctx.moveTo(headX - hr * 0.9, headY - hr * 0.6);
    ctx.quadraticCurveTo(headX - hr * 1.7, headY + len * 0.5, headX - hr * 0.9 + sway * 0.6, headY + len);
    ctx.lineTo(headX + 3, headY + len * 0.8);
    ctx.lineTo(headX + 2, headY - hr);
    ctx.closePath();
    ctx.fill();
  }
  if (style === 'bun') dot(ctx, headX - hr * 1.05, headY - hr * 0.1, hr * 0.55);
  if (style === 'ponytail') {
    ctx.beginPath();
    ctx.moveTo(headX - hr * 0.8, headY - hr * 0.5);
    ctx.quadraticCurveTo(headX - hr * 2.3, headY - hr * 0.2, headX - hr * 1.6 + sway, headY + hr * 2.4);
    ctx.quadraticCurveTo(headX - hr * 1.2, headY + hr * 0.6, headX - hr * 0.6, headY + hr * 0.2);
    ctx.fill();
  }
  if (style === 'spiky') {
    for (let i = 0; i < 6; i++) {
      const a = Math.PI * (1.0 + i * 0.17);
      poly(ctx, [
        headX + Math.cos(a - 0.14) * hr * 0.9,
        headY + Math.sin(a - 0.14) * hr * 0.9,
        headX + Math.cos(a) * hr * 1.7,
        headY + Math.sin(a) * hr * 1.6 - 2,
        headX + Math.cos(a + 0.14) * hr * 0.9,
        headY + Math.sin(a + 0.14) * hr * 0.9,
      ]);
    }
  }
  if (style === 'curly')
    for (let i = 0; i < 7; i++)
      dot(
        ctx,
        headX - hr * 0.1 + Math.cos(Math.PI * (0.95 + i * 0.16)) * hr * 1.05,
        headY - hr * 0.2 + Math.sin(Math.PI * (0.95 + i * 0.16)) * hr * 1.05,
        hr * 0.42,
      );
  if (style === 'pigtails') {
    dot(ctx, headX - hr * 1.05, headY + hr * 0.5, hr * 0.38, hr * 0.6, 0.3);
    if (!flat && L.accent) {
      ctx.fillStyle = L.accent;
      dot(ctx, headX - hr * 0.95, headY + hr * 0.1, hr * 0.2);
      ctx.fillStyle = c(L.hair);
    }
  }
  ctx.fillStyle = c(L.skin);
  dot(ctx, headX + 1, headY, hr * 0.93, hr * 1.05);
  ctx.fillStyle = c(style === 'cover' ? L.bottom : style === 'turban' ? L.accent || '#ddd' : L.hair);
  if (style === 'turban') {
    dot(ctx, headX, headY - hr * 0.62, hr * 1.12, hr * 0.62);
    dot(ctx, headX - hr * 0.3, headY - hr * 1.05, hr * 0.5, hr * 0.32);
  } else if (style !== 'bald') {
    ctx.beginPath();
    ctx.ellipse(headX - hr * 0.12, headY - hr * 0.2, hr * 1.02, hr * 1.08, 0, Math.PI * 0.82, Math.PI * 1.88);
    ctx.quadraticCurveTo(headX + hr * 0.3, headY - hr * 0.45, headX - hr * 0.55, headY - hr * 0.1);
    ctx.closePath();
    ctx.fill();
  }
  if (L.headwear === 'cap' || L.headwear === 'hat') {
    ctx.fillStyle = c(L.headwearColor || L.accent || L.top);
    ctx.beginPath();
    ctx.ellipse(headX, headY - hr * 0.5, hr * 1.04, hr * 0.74, 0, Math.PI, 0);
    ctx.fill();
    if (L.headwear === 'cap')
      poly(ctx, [
        headX,
        headY - hr * 0.56,
        headX + hr * 1.8,
        headY - hr * 0.42,
        headX + hr * 1.7,
        headY - hr * 0.28,
        headX,
        headY - hr * 0.36,
      ]);
    else dot(ctx, headX, headY - hr * 0.52, hr * 1.8, hr * 0.2);
  }
  if (!flat && k > 0.75) {
    ctx.fillStyle = '#1a120c';
    dot(ctx, headX + hr * 0.5, headY - hr * 0.1, hr * 0.1, hr * 0.13);
    ctx.strokeStyle = '#1a120c';
    ctx.lineWidth = hr * 0.09;
    ctx.beginPath();
    ctx.moveTo(headX + hr * 0.3, headY - hr * 0.36);
    ctx.lineTo(headX + hr * 0.75, headY - hr * 0.34);
    ctx.stroke();
    ctx.lineWidth = hr * 0.07;
    ctx.beginPath();
    ctx.moveTo(headX + hr * 0.42, headY + hr * 0.5);
    ctx.lineTo(headX + hr * 0.74, headY + hr * 0.48);
    ctx.stroke();
  }

  // near arm, hand and prop
  const near = armTarget(pose.armR, walking ? -Math.sin(phase) * 16 : 0);
  limb(ctx, shX + 6, shY + 6, near[0], near[1], 34, 34, near[1] < shY ? 1 : -1, 9.5, sleeve);
  ctx.fillStyle = c(L.skin);
  dot(ctx, near[0], near[1], 5.2);
  drawProp(ctx, pose.prop, near[0], near[1], headX, headY, hr, T, flat);

  ctx.restore();
  const at = (px, py) => [x + px * k * dir, y + py * k];
  return { head: at(headX, headY), hand: at(near[0], near[1]), chest: at(shX, shY + 26) };
}

export function drawProp(ctx, prop, hx, hy, headX, headY, hr, T, flat) {
  if (!prop) return;
  if (prop === 'phone') {
    ctx.fillStyle = '#9fd8ff';
    poly(ctx, [hx - 3, hy - 9, hx + 5, hy - 9, hx + 5, hy + 3, hx - 3, hy + 3]);
    glow(ctx, hx + 1, hy - 3, 30, '140,205,255', 0.55);
    glow(ctx, headX + 4, headY, 24, '140,205,255', 0.3);
  } else if (prop === 'torch') {
    ctx.strokeStyle = flat || '#5a3a1a';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(hx, hy + 12);
    ctx.lineTo(hx + 4, hy - 20);
    ctx.stroke();
    const f = 0.8 + 0.2 * Math.sin(T * 13) * Math.sin(T * 7.1);
    glow(ctx, hx + 5, hy - 28, 110 * f, '255,170,70', 0.42);
    glow(ctx, hx + 5, hy - 28, 26 * f, '255,235,170', 0.9);
  } else if (prop === 'bottle') {
    ctx.fillStyle = 'rgba(150,215,255,0.9)';
    poly(ctx, [hx - 4, hy - 16, hx + 4, hy - 16, hx + 4, hy + 2, hx - 4, hy + 2]);
    ctx.fillStyle = '#3a6ea8';
    poly(ctx, [hx - 2, hy - 20, hx + 2, hy - 20, hx + 2, hy - 16, hx - 2, hy - 16]);
  } else if (prop === 'pot') {
    ctx.fillStyle = flat || '#a8552e';
    dot(ctx, hx + 2, hy - 12, 13, 12);
    ctx.fillStyle = flat || '#7a3a1c';
    dot(ctx, hx + 2, hy - 23, 7, 2.5);
  } else if (prop === 'stone') {
    ctx.fillStyle = flat || '#8a8478';
    dot(ctx, hx + 2, hy - 8, 15, 11, 0.2);
  } else if (prop === 'sapling') {
    ctx.strokeStyle = '#5a3a1a';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(hx, hy + 6);
    ctx.lineTo(hx + 1, hy - 26);
    ctx.stroke();
    ctx.fillStyle = '#5fae4a';
    dot(ctx, hx - 6, hy - 24, 8, 4.5, -0.6);
    dot(ctx, hx + 8, hy - 30, 8, 4.5, 0.6);
    dot(ctx, hx + 1, hy - 36, 6, 4);
  } else if (prop === 'staff') {
    ctx.strokeStyle = flat || '#6a4a2a';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(hx + 2, hy - 70);
    ctx.lineTo(hx - 4, hy + 70);
    ctx.stroke();
  } else if (prop === 'pendant') {
    ctx.fillStyle = '#7a7468';
    dot(ctx, hx + 2, hy - 8, 8, 9);
    glow(ctx, hx + 2, hy - 8, 26, '255,205,110', 0.6);
  } else if (prop === 'umbrella') {
    ctx.strokeStyle = flat || '#3a3a44';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(hx, hy + 6);
    ctx.lineTo(hx + 2, hy - 96);
    ctx.stroke();
    ctx.fillStyle = flat || '#c0392b';
    ctx.beginPath();
    ctx.moveTo(hx - 62, hy - 84);
    ctx.quadraticCurveTo(hx + 2, hy - 150, hx + 66, hy - 84);
    for (let i = 3; i >= 0; i--) ctx.quadraticCurveTo(hx - 62 + (i + 0.5) * 32, hy - 96, hx - 62 + i * 32, hy - 84);
    ctx.fill();
  } else if (prop === 'book') {
    ctx.fillStyle = flat || '#7a3a2a';
    poly(ctx, [hx - 12, hy - 20, hx + 12, hy - 22, hx + 13, hy + 2, hx - 11, hy + 4]);
    ctx.fillStyle = flat || '#f4ecd8';
    poly(ctx, [hx - 9, hy - 17, hx + 10, hy - 19, hx + 10, hy - 14, hx - 9, hy - 12]);
  } else if (prop === 'sword') {
    ctx.strokeStyle = flat || '#d8dce4';
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(hx + 2, hy - 6);
    ctx.lineTo(hx + 26, hy - 96);
    ctx.stroke();
    ctx.strokeStyle = flat || '#c9a23a';
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(hx - 10, hy - 12);
    ctx.lineTo(hx + 16, hy - 4);
    ctx.moveTo(hx + 2, hy - 6);
    ctx.lineTo(hx - 2, hy + 10);
    ctx.stroke();
  } else if (prop === 'shield') {
    ctx.fillStyle = flat || '#8a5a2a';
    dot(ctx, hx + 8, hy - 6, 22, 28);
    ctx.fillStyle = flat || '#d8b45a';
    dot(ctx, hx + 8, hy - 6, 8);
  } else if (prop === 'bag') {
    ctx.fillStyle = flat || '#5a4a3a';
    ctx.beginPath();
    ctx.roundRect(hx - 12, hy + 2, 26, 26, 5);
    ctx.fill();
    ctx.strokeStyle = flat || '#3a2e24';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(hx + 1, hy + 2, 8, Math.PI, 0);
    ctx.stroke();
  } else if (prop === 'box') {
    ctx.fillStyle = flat || '#b08a5a';
    poly(ctx, [hx - 18, hy - 22, hx + 20, hy - 22, hx + 20, hy + 6, hx - 18, hy + 6]);
    ctx.strokeStyle = flat || '#7a5a34';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(hx - 18, hy - 10);
    ctx.lineTo(hx + 20, hy - 10);
    ctx.stroke();
  } else if (prop === 'flower') {
    ctx.strokeStyle = '#3a7a3a';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(hx, hy + 6);
    ctx.lineTo(hx + 2, hy - 22);
    ctx.stroke();
    ctx.fillStyle = flat || '#e0507a';
    for (let i = 0; i < 5; i++)
      dot(ctx, hx + 2 + Math.cos((i / 5) * TAU) * 6, hy - 26 + Math.sin((i / 5) * TAU) * 6, 5);
    ctx.fillStyle = '#f0c040';
    dot(ctx, hx + 2, hy - 26, 3.4);
  } else if (prop === 'cup') {
    ctx.fillStyle = flat || '#e8e4dc';
    poly(ctx, [hx - 7, hy - 16, hx + 9, hy - 16, hx + 7, hy, hx - 5, hy]);
  } else if (prop === 'letter') {
    ctx.fillStyle = flat || '#f4ecd8';
    poly(ctx, [hx - 12, hy - 18, hx + 14, hy - 20, hx + 15, hy - 2, hx - 11, hy]);
    ctx.strokeStyle = '#8a7a5a';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(hx - 12, hy - 18);
    ctx.lineTo(hx + 2, hy - 8);
    ctx.lineTo(hx + 14, hy - 20);
    ctx.stroke();
  } else if (prop === 'ball') {
    ctx.fillStyle = flat || '#e06a2a';
    dot(ctx, hx + 4, hy - 10, 12);
  } else if (prop === 'lantern') {
    ctx.strokeStyle = flat || '#3a2e24';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(hx, hy);
    ctx.lineTo(hx, hy + 12);
    ctx.stroke();
    ctx.fillStyle = '#ffe9a0';
    ctx.beginPath();
    ctx.roundRect(hx - 8, hy + 12, 16, 22, 4);
    ctx.fill();
    glow(ctx, hx, hy + 22, 80, '255,200,110', 0.5);
  } else if (prop === 'bow') {
    ctx.strokeStyle = flat || '#8a5a12';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(hx - 14, hy - 60);
    ctx.quadraticCurveTo(hx + 24, hy, hx - 14, hy + 60);
    ctx.stroke();
    ctx.strokeStyle = 'rgba(255,250,230,0.9)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(hx - 14, hy - 60);
    ctx.lineTo(hx - 14, hy + 60);
    ctx.stroke();
  }
}

/** Lightens (+) or darkens (-) a #rrggbb colour. */
export function shade(hex, amount) {
  if (!hex || hex[0] !== '#') return hex;
  const n = parseInt(hex.slice(1), 16);
  const ch = (v) => clamp(Math.round(v + amount), 0, 255);
  return `rgb(${ch(n >> 16)},${ch((n >> 8) & 255)},${ch(n & 255)})`;
}

/** A row of flat figures at different depths: street crowds, armies of villagers in the distance. */
export function crowd(
  ctx,
  T,
  { n = 14, x0 = 0, x1 = 1280, y = 600, scale = 1, color = '#0b0d14', phones = 0, walk = true, seed = 1, panic = 0 },
) {
  for (let i = 0; i < n; i++) {
    const r = Math.abs(Math.sin(i * 12.9898 + seed * 78.233) * 43758.5453) % 1;
    const r2 = Math.abs(Math.sin(i * 39.346 + seed * 11.135) * 24634.6345) % 1;
    const dir = r2 > 0.5 ? 1 : -1;
    const speed = walk ? (18 + r * 22) * (1 + panic * 3) : 0;
    const span = x1 - x0 + 160;
    const px = x0 - 80 + ((((r * span + dir * T * speed) % span) + span) % span);
    const depth = 0.75 + r2 * 0.5;
    person(
      ctx,
      px,
      y + (depth - 1) * 60,
      scale * depth,
      { ...silhouette(color), h: 0.92 + r * 0.16 },
      {
        walk: walk ? T * (3.4 + r) * (1 + panic) + i : undefined,
        flip: dir < 0,
        armR: i < n * phones ? 'phone' : panic > 0.5 && i % 3 === 0 ? 'up' : undefined,
        prop: i < n * phones ? 'phone' : undefined,
      },
      T,
    );
  }
}

// ---- close-up portraits ----

export const FACES = {
  aarav: { skin: [185, 121, 74], hair: '#15100c', style: 'shoulder', top: '#4e3423', iris: '#5a3418' },
  girl: {
    skin: [196, 136, 86],
    hair: '#17110d',
    style: 'child',
    top: '#b8475a',
    iris: '#3a2412',
    eyes: 1.28,
    round: 1.1,
    bindi: '#b8242a',
  },
  shakti: {
    skin: [222, 170, 120],
    hair: '#120c0a',
    style: 'long',
    top: '#b01e24',
    iris: '#4a2a12',
    female: true,
    crown: true,
    eyes: 1.1,
  },
  oldwoman: {
    skin: [168, 112, 63],
    hair: '#d8d2c8',
    style: 'cover',
    cover: '#cdb08a',
    top: '#6e3328',
    iris: '#3a2412',
    wrinkles: true,
    bindi: '#8a2a22',
  },
  child: {
    skin: [185, 121, 74],
    hair: '#17110d',
    style: 'child',
    top: '#e0a030',
    iris: '#3a2412',
    eyes: 1.3,
    round: 1.1,
  },
};

// w, h: width and height of the face; jaw: how wide it stays near the chin; cheek: how low the cheeks carry
const FACE_SHAPES = {
  oval: { w: 1, h: 1, jaw: 52, cheek: 62 },
  round: { w: 1.1, h: 0.94, jaw: 70, cheek: 78 },
  square: { w: 1.04, h: 0.98, jaw: 88, cheek: 92 },
  long: { w: 0.92, h: 1.1, jaw: 46, cheek: 66 },
  heart: { w: 1.03, h: 1.0, jaw: 30, cheek: 44 },
};
// w, h scale the eye; tilt raises (+) or lowers (-) the outer corner
const EYE_SHAPES = {
  normal: { w: 1, h: 1, tilt: 0 },
  round: { w: 0.92, h: 1.3, tilt: 0 },
  narrow: { w: 1.05, h: 0.6, tilt: 0.2 },
  sharp: { w: 1.06, h: 0.82, tilt: 1 },
  droopy: { w: 1, h: 0.9, tilt: -1 },
};
// hair behind the head: [length below the eyes, width as a multiple of the face]
const BACK_HAIR = {
  long: [330, 1.26],
  shoulder: [215, 1.26],
  cover: [300, 1.42],
  child: [150, 1.26],
  bob: [118, 1.3],
  curly: [150, 1.24],
  braid: [120, 1.2],
};

function drawHeadwear(ctx, look, fw, fh, tx) {
  const colour = look.headwearColor || look.top;
  ctx.fillStyle = colour;
  if (look.headwear === 'turban') {
    dot(ctx, 0, -fh * 0.92, fw * 1.2, fh * 0.52);
    dot(ctx, -fw * 0.3, -fh * 1.3, fw * 0.5, fh * 0.26);
    ctx.strokeStyle = 'rgba(0,0,0,0.3)';
    ctx.lineWidth = 4;
    for (let i = -2; i <= 2; i++) {
      ctx.beginPath();
      ctx.moveTo(-fw * 1.1, -fh * (0.86 + i * 0.1));
      ctx.quadraticCurveTo(0, -fh * (1.2 + i * 0.12), fw * 1.1, -fh * (0.86 - i * 0.08));
      ctx.stroke();
    }
  } else if (look.headwear === 'cap') {
    ctx.beginPath();
    ctx.ellipse(0, -fh * 0.72, fw * 1.08, fh * 0.56, 0, Math.PI, 0);
    ctx.fill();
    poly(ctx, [
      -fw * 0.2 + tx * 2,
      -fh * 0.74,
      fw * 1.5 + tx * 2,
      -fh * 0.66,
      fw * 1.42 + tx * 2,
      -fh * 0.56,
      -fw * 0.2 + tx * 2,
      -fh * 0.62,
    ]);
  } else if (look.headwear === 'hat') {
    dot(ctx, 0, -fh * 0.78, fw * 1.7, fh * 0.16);
    ctx.beginPath();
    ctx.ellipse(0, -fh * 0.8, fw * 0.96, fh * 0.62, 0, Math.PI, 0);
    ctx.fill();
  } else if (look.headwear === 'headband') {
    ctx.strokeStyle = colour;
    ctx.lineWidth = 16;
    ctx.beginPath();
    ctx.moveTo(-fw - 2, -fh * 0.56);
    ctx.quadraticCurveTo(0, -fh * 0.76, fw + 2, -fh * 0.56);
    ctx.stroke();
  } else if (look.headwear === 'hood') {
    ctx.beginPath();
    ctx.moveTo(-fw * 1.5, 190);
    ctx.bezierCurveTo(-fw * 1.9, -fh * 1.9, fw * 1.9, -fh * 1.9, fw * 1.5, 190);
    ctx.lineTo(fw * 1.02, 150);
    ctx.bezierCurveTo(fw * 1.2, -fh * 1.3, -fw * 1.2, -fh * 1.3, -fw * 1.02, 150);
    ctx.closePath();
    ctx.fill();
  }
}

/** The small things that tell two faces apart: glasses, a scar, a mole, freckles. */
function drawFeatures(ctx, look, fw, fh, tx, flat) {
  const marks = look.marks || [];
  const ink = '#1a1410';
  if (marks.includes('freckles')) {
    ctx.fillStyle = flat ? ink : 'rgba(120,70,40,0.6)';
    for (const side of [-1, 1])
      for (const [dx, dy] of [
        [0, 0],
        [12, 6],
        [-11, 7],
        [4, 14],
        [-4, -8],
      ])
        dot(ctx, side * 56 + dx + tx, 30 + dy, 2.2);
  }
  if (marks.includes('mole')) {
    ctx.fillStyle = ink;
    dot(ctx, 50 + tx, 58, 3.4);
  }
  if (marks.includes('scar')) {
    ctx.strokeStyle = flat ? ink : 'rgba(110,40,40,0.85)';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(-70 + tx, -70);
    ctx.lineTo(-44 + tx, 30);
    ctx.stroke();
    ctx.lineWidth = 2;
    for (const k of [0.25, 0.5, 0.75]) {
      ctx.beginPath();
      ctx.moveTo(-70 + 26 * k - 8 + tx, -70 + 100 * k + 2);
      ctx.lineTo(-70 + 26 * k + 8 + tx, -70 + 100 * k - 2);
      ctx.stroke();
    }
  }
  if (marks.includes('glasses')) {
    ctx.strokeStyle = ink;
    ctx.lineWidth = 5;
    for (const side of [-1, 1]) {
      ctx.fillStyle = 'rgba(255,255,255,0.18)';
      ctx.beginPath();
      ctx.roundRect(side * 44 + tx - 34, -46, 68, 50, 16);
      ctx.fill();
      ctx.stroke();
    }
    ctx.beginPath();
    ctx.moveTo(-10 + tx, -24);
    ctx.lineTo(10 + tx, -24);
    ctx.moveTo(-78 + tx, -28);
    ctx.lineTo(-fw + 2, -34);
    ctx.moveTo(78 + tx, -28);
    ctx.lineTo(fw - 2, -34);
    ctx.stroke();
  }
  if (marks.includes('earrings')) {
    ctx.fillStyle = flat ? '#fff' : '#f0c95a';
    ctx.strokeStyle = ink;
    ctx.lineWidth = 2.5;
    for (const side of [-1, 1]) {
      ctx.beginPath();
      ctx.arc(side * (fw - 4) + tx * 0.4, 48, 9, 0, TAU);
      ctx.fill();
      ctx.stroke();
    }
  }
}

/**
 * The close-up in anime style (see ../manga/face.js): the same head the manga pages use, in flat colour.
 * Nobody holds their head still: it sways slowly, blinks every few seconds and nods as it speaks.
 */
function animePortrait(ctx, cx, cy, s, look, expr, T) {
  const blinkT = (T + (look.eyes || 1) * 1.7) % 4.6;
  const blink = blinkT < 0.16 ? Math.sin((blinkT / 0.16) * Math.PI) : 0;
  const mouth = expr.mouth || 0;
  animeHead(
    ctx,
    cx + Math.sin(T * 0.47 + 1) * 2.5 * s,
    cy + (mouth * 3.5 + Math.sin(T * 1.3)) * s,
    s,
    look,
    {
      ...expr,
      open: (expr.open ?? 1) * (1 - blink),
      tilt: Math.sin(T * 0.83 + 1) * 0.012 + Math.sin(T * 0.31) * 0.008,
    },
    { mono: false },
  );
  if (expr.light) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(s, s);
    glow(ctx, expr.light[2] ?? 0, expr.light[3] ?? 60, 360, expr.light[0], expr.light[1]);
    ctx.restore();
  }
}

/**
 * The earlier, softly shaded close-up; a look with `classic: true` still uses it.
 * Head-and-shoulders close-up, centred on (cx, cy). At scale 1 the head is about 270 px tall.
 * expr: gaze [x, y] in -1..1, open (eyes, 1 = normal), brow (-1 sad … +1 angry), raise (brows up 0..1),
 * mouth (open 0..1, usually talk()), smile (-1..1), tear 0..1, turn (-1 left … 1 right), light ["r,g,b", amount]
 */
export function portrait(ctx, cx, cy, s, look, expr = {}, T = 0) {
  if (!look.classic) return animePortrait(ctx, cx, cy, s, look, expr, T);
  const e = { gaze: [0, 0], open: 1, brow: 0, raise: 0, mouth: 0, smile: 0, tear: 0, turn: 0, ...expr };
  const [r, g, b] = look.skin;
  const skin = (d, a = 1) => `rgba(${clamp(r + d, 0, 255)},${clamp(g + d, 0, 255)},${clamp(b + d * 0.9, 0, 255)},${a})`;
  // face shape: width, height, and how wide the jaw stays before it turns in to the chin
  const shape = FACE_SHAPES[look.shape] || FACE_SHAPES.oval;
  const fw = 104 * (look.round || 1) * shape.w;
  const fh = 134 * shape.h;
  const jaw = shape.jaw;
  const tx = e.turn * 16;
  const breathe = Math.sin(T * 1.3) * 2;

  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(s, s);
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';

  // shoulders and clothes, which stay put while the head moves above them
  ctx.fillStyle = look.top;
  ctx.beginPath();
  ctx.moveTo(-300, 420);
  ctx.quadraticCurveTo(-270, 190 + breathe, -70, 168 + breathe);
  ctx.quadraticCurveTo(0, 215 + breathe, 70, 168 + breathe);
  ctx.quadraticCurveTo(270, 190 + breathe, 300, 420);
  ctx.closePath();
  ctx.fill();

  // nobody holds their head still: a slow sway, and a small nod on each stressed syllable
  ctx.translate(0, 150);
  ctx.rotate(Math.sin(T * 0.83 + fw) * 0.014 + Math.sin(T * 0.31) * 0.01 + e.turn * 0.02);
  ctx.translate(Math.sin(T * 0.47 + 1) * 2.5, -150 + e.mouth * 3.5 + Math.sin(T * 1.3) * 1);

  // hair behind the shoulders
  ctx.fillStyle = look.style === 'cover' ? look.cover : look.hair;
  if (BACK_HAIR[look.style]) {
    const [len, wide] = BACK_HAIR[look.style];
    ctx.beginPath();
    ctx.moveTo(-fw * wide, -30);
    ctx.quadraticCurveTo(-fw * (wide + 0.25), len * 0.6, -fw * (wide - 0.1) + Math.sin(T * 1.1) * 4, len);
    ctx.lineTo(fw * (wide - 0.1) + Math.sin(T * 1.1 + 1) * 4, len);
    ctx.quadraticCurveTo(fw * (wide + 0.25), len * 0.6, fw * wide, -30);
    ctx.quadraticCurveTo(0, -fh * 1.55, -fw * wide, -30);
    ctx.fill();
    if (look.style === 'curly') {
      // a cloud of curls instead of a smooth outline
      for (let i = 0; i < 16; i++) {
        const a = Math.PI * (0.92 + (i / 15) * 1.16);
        dot(ctx, Math.cos(a) * fw * 1.22, -20 + Math.sin(a) * fh * 1.2, 34);
      }
      for (const side of [-1, 1]) for (let i = 0; i < 4; i++) dot(ctx, side * fw * (1.2 - i * 0.03), 10 + i * 36, 32);
    }
  }
  if (look.style === 'ponytail') {
    ctx.beginPath();
    ctx.moveTo(fw * 0.7, -fh * 0.8);
    ctx.bezierCurveTo(fw * 2.1, -fh * 0.9, fw * 2.0 + Math.sin(T * 1.2) * 6, 120, fw * 1.4, 190);
    ctx.bezierCurveTo(fw * 1.5, 60, fw * 1.3, -30, fw * 0.8, -40);
    ctx.fill();
  }
  if (look.style === 'bun') dot(ctx, 0, -fh * 1.28, 46, 40);

  // neck, in the shadow of the chin, and the collar over its base
  ctx.fillStyle = skin(-26);
  poly(ctx, [-46, 80, 46, 80, 56, 205 + breathe, -56, 205 + breathe]);
  const under = ctx.createLinearGradient(0, 104, 0, 176);
  under.addColorStop(0, 'rgba(0,0,0,0.36)');
  under.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = look.flat ? 'rgba(0,0,0,0.3)' : under;
  poly(ctx, look.flat ? [-46, 100, 46, 100, 30, 134, -34, 128] : [-46, 100, 46, 100, 54, 180, -54, 180]);
  ctx.fillStyle = look.top;
  ctx.beginPath();
  ctx.moveTo(-76, 172 + breathe);
  ctx.quadraticCurveTo(0, 216 + breathe, 76, 172 + breathe);
  ctx.lineTo(96, 230);
  ctx.lineTo(-96, 230);
  ctx.closePath();
  ctx.fill();
  if (look.crown) {
    // gold border and necklace
    ctx.strokeStyle = '#f0c95a';
    ctx.lineWidth = 9;
    ctx.beginPath();
    ctx.moveTo(-72, 170 + breathe);
    ctx.quadraticCurveTo(0, 222 + breathe, 72, 170 + breathe);
    ctx.stroke();
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-52, 128);
    ctx.quadraticCurveTo(0, 196, 52, 128);
    ctx.stroke();
    ctx.fillStyle = '#c0242a';
    dot(ctx, 0, 164, 9);
    ctx.fillStyle = '#f8e6b0';
    ctx.fillRect(-300, 330, 600, 12);
  }

  // ears
  ctx.fillStyle = skin(-18);
  dot(ctx, -fw + 4 + tx * 0.4, 6, 15, 26);
  dot(ctx, fw - 4 + tx * 0.4, 6, 15, 26);
  if (look.crown) {
    ctx.fillStyle = '#f0c95a';
    dot(ctx, -fw + 2 + tx * 0.4, 44, 11, 18);
    dot(ctx, fw - 2 + tx * 0.4, 44, 11, 18);
  }

  // face, lit from the upper left
  const flat = Boolean(look.flat); // manga line art: flat skin, drawn features, no soft shading
  const face = ctx.createRadialGradient(-34 + tx, -44, 20, 0, 0, fh * 1.25);
  face.addColorStop(0, skin(22));
  face.addColorStop(0.55, skin(0));
  face.addColorStop(1, skin(-46));
  ctx.fillStyle = flat ? skin(0) : face;
  ctx.beginPath();
  ctx.moveTo(-fw, -24);
  ctx.bezierCurveTo(-fw, -fh * 1.18, fw, -fh * 1.18, fw, -24);
  ctx.bezierCurveTo(fw, shape.cheek, jaw, fh * 0.98, 0, fh);
  ctx.bezierCurveTo(-jaw, fh * 0.98, -fw, shape.cheek, -fw, -24);
  ctx.fill();

  if (!flat) {
    glow(ctx, fw * 0.74, 20, 96, `${Math.max(0, r - 90)},${Math.max(0, g - 80)},${Math.max(0, b - 66)}`, 0.34);
    glow(ctx, -52 + tx, 34, 44, '214,96,80', look.female || look.eyes ? 0.2 : 0.1);
    glow(ctx, 52 + tx, 34, 44, '214,96,80', look.female || look.eyes ? 0.16 : 0.08);
  }
  if (look.wrinkles) {
    // line art keeps the lines few and solid; a faint line would turn to speckle
    ctx.strokeStyle = flat ? '#1a1410' : skin(-52, 0.7);
    ctx.lineWidth = 2.2;
    for (const [x0, y0, x1, y1, bend] of [
      ...(flat
        ? [[-30, -92, 30, -92, -5]]
        : [
            [-58, -84, 58, -84, -8],
            [-48, -100, 48, -100, -6],
          ]),
      [-74, 40, -52, 76, 6],
      [74, 40, 52, 76, -6],
      [-86, -12, -70, -2, 3],
      [86, -12, 70, -2, -3],
    ]) {
      ctx.beginPath();
      ctx.moveTo(x0 + tx, y0);
      ctx.quadraticCurveTo((x0 + x1) / 2 + tx + bend, (y0 + y1) / 2 + bend, x1 + tx, y1);
      ctx.stroke();
    }
  }

  // eyes
  const blinkT = (T + (look.eyes || 1) * 1.7) % 4.6;
  const blink = blinkT < 0.16 ? Math.sin((blinkT / 0.16) * Math.PI) : 0;
  const open = clamp(e.open * (1 - blink), 0.04, 1.5);
  const es = look.eyes || 1;
  for (const side of [-1, 1]) {
    const ex = side * 44 + tx;
    const ey = -22;
    const eye = EYE_SHAPES[look.eyeShape] || EYE_SHAPES.normal;
    const ew = 27 * es * eye.w;
    const eh = 15 * es * open * eye.h;
    // tilt lifts (sharp) or lowers (droopy) the outer corner; the inner corner moves a little the other way
    const outerY = ey + 2 - eye.tilt * 9;
    const innerY = ey + 2 + eye.tilt * 3;
    const leftY = side === 1 ? innerY : outerY;
    const rightY = side === 1 ? outerY : innerY;
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(ex - ew, leftY);
    ctx.quadraticCurveTo(ex, ey - eh * 1.25, ex + ew, rightY);
    ctx.quadraticCurveTo(ex, ey + eh * 0.95, ex - ew, leftY);
    ctx.closePath();
    ctx.fillStyle = '#f6f1e6';
    ctx.fill();
    ctx.clip();
    const ix = ex + e.gaze[0] * 10;
    const iy = ey + e.gaze[1] * 8;
    ctx.fillStyle = look.iris;
    dot(ctx, ix, iy, 13 * es);
    ctx.fillStyle = '#0c0806';
    dot(ctx, ix, iy, 6 * es);
    ctx.fillStyle = 'rgba(255,255,255,0.9)';
    dot(ctx, ix - 4 * es, iy - 5 * es, 3 * es);
    if (!flat) {
      ctx.fillStyle = 'rgba(0,0,0,0.22)';
      ctx.fillRect(ex - ew, ey - eh * 1.3, ew * 2, eh * 0.55);
    }
    ctx.restore();
    ctx.strokeStyle = '#140c08';
    ctx.lineWidth = look.female ? 4.5 : 3.2;
    ctx.beginPath();
    ctx.moveTo(ex - ew - (look.female ? 5 * side : 0), leftY);
    ctx.quadraticCurveTo(ex, ey - eh * 1.25, ex + ew + (look.female ? 7 * side : 0), rightY - (look.female ? 4 : 0));
    ctx.stroke();
    // brow: inner end moves with emotion
    const by = ey - 30 * es - e.raise * 14;
    const inner = e.brow * 11;
    ctx.strokeStyle = look.wrinkles && !flat ? '#b8b0a4' : '#18100a';
    ctx.lineWidth = (look.female ? 6 : 8.5) * (look.brows === 'thick' ? 1.5 : look.brows === 'thin' ? 0.6 : 1);
    ctx.beginPath();
    ctx.moveTo(ex - side * 30, by + inner);
    ctx.quadraticCurveTo(ex, by - 9 - inner * 0.2, ex + side * 32, by - inner * 0.5 + 3);
    ctx.stroke();
  }

  // nose
  if (flat) {
    // a manga nose: one short stroke
    ctx.strokeStyle = '#1a1410';
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(3 + tx * 1.5, 14);
    ctx.quadraticCurveTo(-6 + tx * 1.9, 32, 4 + tx * 1.6, 37);
    ctx.stroke();
  } else {
    ctx.strokeStyle = skin(-48, 0.75);
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(4 + tx * 1.4, -8);
    ctx.quadraticCurveTo(-10 + tx * 1.9, 30, 2 + tx * 1.6, 38);
    ctx.stroke();
    ctx.fillStyle = skin(-52, 0.5);
    dot(ctx, -9 + tx * 1.6, 38, 5, 3);
    dot(ctx, 11 + tx * 1.6, 38, 5, 3);
  }

  // mouth
  const mw = 34 + e.smile * 6;
  const my = 70;
  const corner = -e.smile * 9;
  const gap = e.mouth * 20;
  const mx = tx * 1.2;
  if (gap > 1.5) {
    ctx.fillStyle = '#3a1210';
    ctx.beginPath();
    ctx.moveTo(mx - mw, my + corner);
    ctx.quadraticCurveTo(mx, my - 3, mx + mw, my + corner);
    ctx.quadraticCurveTo(mx, my + gap * 1.7, mx - mw, my + corner);
    ctx.fill();
    ctx.fillStyle = '#f2ede2';
    ctx.beginPath();
    ctx.moveTo(mx - mw * 0.7, my + corner * 0.7);
    ctx.quadraticCurveTo(mx, my - 2, mx + mw * 0.7, my + corner * 0.7);
    ctx.quadraticCurveTo(mx, my + Math.min(7, gap * 0.5), mx - mw * 0.7, my + corner * 0.7);
    ctx.fill();
  }
  const lip = flat ? '#1a1410' : look.female ? '#a8323a' : `rgba(${r - 62},${g - 58},${b - 44},1)`;
  ctx.strokeStyle = lip;
  ctx.lineWidth = flat ? 3.4 : look.female ? 7 : 5;
  ctx.beginPath();
  ctx.moveTo(mx - mw, my + corner);
  ctx.quadraticCurveTo(mx, my - 5 + e.smile * 3, mx + mw, my + corner);
  ctx.stroke();
  ctx.lineWidth = flat ? (gap > 1.5 ? 3 : 0.01) : look.female ? 8 : 5;
  ctx.beginPath();
  ctx.moveTo(mx - mw * 0.82, my + corner * 0.8 + gap * 0.5 + 3);
  ctx.quadraticCurveTo(mx, my + 10 + gap * 1.5 + e.smile * 5, mx + mw * 0.82, my + corner * 0.8 + gap * 0.5 + 3);
  ctx.stroke();

  // hair in front, coverings and ornaments
  ctx.fillStyle = look.style === 'cover' ? look.hair : look.hair;
  ctx.beginPath();
  if (look.style === 'bald') {
    // no hair: nothing to draw
  } else if (look.style === 'spiky') {
    ctx.moveTo(-fw - 4, -10);
    const spikes = 9;
    for (let i = 0; i <= spikes; i++) {
      const u = i / spikes;
      const a = Math.PI * (1.04 + u * 0.92);
      const out = i % 2 ? 1.02 : 1.42 + 0.1 * Math.sin(i * 2.3);
      ctx.lineTo(Math.cos(a) * fw * 1.08 * out, -40 + Math.sin(a) * fh * 0.86 * out);
    }
    ctx.lineTo(fw + 4, -10);
    for (let i = 0; i <= 6; i++) ctx.lineTo(fw - 6 - (i / 6) * (fw * 2 - 12), i % 2 ? -52 : -84 - (i % 3) * 8); // jagged fringe
  } else if (look.style === 'side' || look.style === 'bob' || look.style === 'ponytail' || look.style === 'braid') {
    // parted on one side, sweeping across the forehead
    ctx.moveTo(-fw - 3, look.style === 'bob' ? 40 : -6);
    ctx.bezierCurveTo(-fw - 10, -fh * 1.36, fw + 10, -fh * 1.36, fw + 3, look.style === 'bob' ? 40 : -6);
    ctx.quadraticCurveTo(fw - 2, -70, fw * 0.5 + tx, -fh * 0.86);
    ctx.quadraticCurveTo(-fw * 0.2 + tx, -fh * 0.42, -fw + 4, -44);
    ctx.quadraticCurveTo(-fw, -20, -fw - 3, look.style === 'bob' ? 40 : -6);
  } else if (look.style === 'child') {
    ctx.moveTo(-fw - 4, 10);
    ctx.bezierCurveTo(-fw - 12, -fh * 1.38, fw + 12, -fh * 1.38, fw + 4, 10);
    ctx.quadraticCurveTo(fw - 6, -62, 30, -78);
    ctx.quadraticCurveTo(-10, -70, -40, -80);
    ctx.quadraticCurveTo(-fw + 8, -64, -fw - 4, 10);
  } else {
    ctx.moveTo(-fw - 3, -6);
    ctx.bezierCurveTo(-fw - 10, -fh * 1.36, fw + 10, -fh * 1.36, fw + 3, -6);
    ctx.quadraticCurveTo(fw - 4, -78, 26 + tx, -104);
    ctx.quadraticCurveTo(-18 + tx, -84, -fw + 2, -62);
    ctx.quadraticCurveTo(-fw, -40, -fw - 3, -6);
  }
  ctx.fill();
  if (look.style === 'curly')
    for (let i = 0; i < 9; i++)
      dot(ctx, -fw * 0.9 + (i / 8) * fw * 1.8, -fh * (0.78 + 0.16 * Math.sin((i / 8) * Math.PI)), 30);
  if (look.style === 'braid') {
    // a thick braid brought forward over the shoulder
    for (let i = 0; i < 9; i++)
      dot(ctx, -fw * 1.02 - Math.sin(i * 0.5) * 6 + i * 3, 40 + i * 32, 26 - i * 1.3, 22, i % 2 ? 0.5 : -0.5);
  }
  if (look.style !== 'cover' && look.style !== 'bald' && look.style !== 'spiky' && !(flat && look.style === 'child')) {
    // light catching the hair: one soft band following the crown of the head
    ctx.strokeStyle = flat ? 'rgba(255,255,255,0.92)' : 'rgba(255,255,255,0.12)';
    ctx.lineWidth = flat ? 6 : 8;
    ctx.beginPath();
    ctx.moveTo(-64 + tx, -fh * 0.78);
    ctx.quadraticCurveTo(-34 + tx, -fh * 0.98, 20 + tx, -fh * 0.95);
    ctx.stroke();
  }
  if (look.style === 'cover') {
    // sari drawn over the head, framing the face
    ctx.fillStyle = look.cover;
    ctx.beginPath();
    ctx.moveTo(-fw * 1.42, 60);
    ctx.bezierCurveTo(-fw * 1.5, -fh * 1.75, fw * 1.5, -fh * 1.75, fw * 1.42, 60);
    ctx.quadraticCurveTo(fw * 1.05, -fh * 1.05, 0, -fh * 1.08);
    ctx.quadraticCurveTo(-fw * 1.05, -fh * 1.05, -fw * 1.42, 60);
    ctx.fill();
  }
  if (look.bindi) {
    ctx.fillStyle = look.bindi;
    dot(ctx, tx, -58, 6);
  }
  if (look.crown) {
    const gold = ctx.createLinearGradient(-110, 0, 110, 0);
    gold.addColorStop(0, '#a8740e');
    gold.addColorStop(0.5, '#ffe07a');
    gold.addColorStop(1, '#c08a1e');
    ctx.fillStyle = gold;
    ctx.beginPath();
    ctx.moveTo(-fw - 8, -78);
    ctx.quadraticCurveTo(0, -116, fw + 8, -78);
    ctx.lineTo(fw - 4, -128);
    ctx.lineTo(62, -176);
    ctx.lineTo(34, -150);
    ctx.lineTo(0, -236);
    ctx.lineTo(-34, -150);
    ctx.lineTo(-62, -176);
    ctx.lineTo(-fw + 4, -128);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = '#c0242a';
    dot(ctx, 0, -140, 13);
    dot(ctx, -58, -116, 7);
    dot(ctx, 58, -116, 7);
    ctx.fillStyle = '#fff3c4';
    dot(ctx, 0, -236, 7);
    ctx.fillStyle = '#c0242a';
    dot(ctx, tx, -62, 8, 11);
    ctx.fillStyle = '#ffe07a';
    dot(ctx, tx, -82, 5);
    dot(ctx, 22 + tx * 1.6, 34, 4.5);
  }

  drawHeadwear(ctx, look, fw, fh, tx);
  drawFeatures(ctx, look, fw, fh, tx, flat);

  if (e.tear > 0.02) {
    for (const side of [-1, 1]) {
      const ty = -4 + e.tear * 74;
      ctx.fillStyle = 'rgba(210,235,255,0.75)';
      dot(ctx, side * 50 + tx, ty, 4.5, 8);
      ctx.strokeStyle = 'rgba(210,235,255,0.35)';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(side * 50 + tx, -6);
      ctx.lineTo(side * 50 + tx, ty);
      ctx.stroke();
    }
  }
  if (e.light) glow(ctx, e.light[2] ?? 0, e.light[3] ?? 60, 360, e.light[0], e.light[1]);
  ctx.restore();
}

// ---- Adi Shakti: the divine guide. Red and white sari, golden ornaments, crown, radiant aura. ----

/**
 * Full figure, facing the viewer, standing (or floating) on (x, y). About 270 units tall with the crown.
 * p: reveal 0..1 (0 = a figure of pure light, 1 = fully seen), bless 0..1 (right hand raised), sit 0..1,
 * aura 0..1, talk 0..1, gaze -1..1 (head turn)
 */
export function shakti(ctx, x, y, s, p = {}, T = 0) {
  const q = { reveal: 1, bless: 0, sit: 0, aura: 1, talk: 0, gaze: 0, ...p };
  ctx.save();
  ctx.translate(x, y + Math.sin(T * 0.9) * 3 * s);
  ctx.scale(s, s);
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  const waistY = -128 + q.sit * 74;
  const shY = waistY - 62;
  const headY = shY - 30;

  if (q.aura > 0) {
    const pulse = 1 + 0.05 * Math.sin(T * 1.7);
    glow(ctx, 0, waistY - 20, 330 * pulse, '255,206,110', 0.34 * q.aura);
    glow(ctx, 0, headY, 150 * pulse, '255,240,196', 0.5 * q.aura);
    // halo: a disc of fine rays behind the head
    ctx.strokeStyle = `rgba(255,226,150,${0.55 * q.aura})`;
    ctx.lineWidth = 1.6;
    for (let i = 0; i < 36; i++) {
      const a = (i / 36) * TAU + T * 0.12;
      const r1 = 50 + (i % 2) * 6;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * 40, headY + Math.sin(a) * 40);
      ctx.lineTo(Math.cos(a) * r1 * 1.25, headY + Math.sin(a) * r1 * 1.25);
      ctx.stroke();
    }
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.arc(0, headY, 40, 0, TAU);
    ctx.stroke();
  }

  const body = (flat) => {
    const c = (color) => flat || color;
    const sway = Math.sin(T * 1.2) * 4;
    // hair
    ctx.fillStyle = c('#120c0a');
    ctx.beginPath();
    ctx.moveTo(-22, headY - 10);
    ctx.quadraticCurveTo(-46, waistY - 40, -34 + sway * 0.5, waistY + 10);
    ctx.lineTo(34 + sway * 0.5, waistY + 10);
    ctx.quadraticCurveTo(46, waistY - 40, 22, headY - 10);
    ctx.closePath();
    ctx.fill();

    // sari skirt (or a seated lap)
    const red = flat || ctx.createLinearGradient(-60, 0, 60, 0);
    if (!flat) {
      red.addColorStop(0, '#7e1218');
      red.addColorStop(0.5, '#cf2a30');
      red.addColorStop(1, '#8e161c');
    }
    ctx.fillStyle = red;
    if (q.sit > 0.5) {
      dot(ctx, 0, -22, 96, 26);
      poly(ctx, [-30, waistY, 30, waistY, 60, -24, -60, -24]);
    } else {
      ctx.beginPath();
      ctx.moveTo(-27, waistY);
      ctx.lineTo(27, waistY);
      ctx.bezierCurveTo(40, waistY + 60, 58 + sway, -30, 62 + sway, 0);
      ctx.quadraticCurveTo(0, 10, -62 + sway, 0);
      ctx.bezierCurveTo(-58 + sway, -30, -40, waistY + 60, -27, waistY);
      ctx.fill();
      if (!flat) {
        ctx.strokeStyle = 'rgba(70,6,10,0.4)';
        ctx.lineWidth = 2;
        for (const fx of [-16, -5, 6, 17]) {
          ctx.beginPath();
          ctx.moveTo(fx * 0.7, waistY + 6);
          ctx.quadraticCurveTo(fx * 1.6, -60, fx * 2.6 + sway, -6);
          ctx.stroke();
        }
        ctx.strokeStyle = '#f6efe0';
        ctx.lineWidth = 9;
        ctx.beginPath();
        ctx.moveTo(-61 + sway, -3);
        ctx.quadraticCurveTo(0, 8, 61 + sway, -3);
        ctx.stroke();
        ctx.strokeStyle = '#f0c95a';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(-61 + sway, -9);
        ctx.quadraticCurveTo(0, 2, 61 + sway, -9);
        ctx.stroke();
      }
    }

    // torso, white drape with gold edge, belt
    ctx.fillStyle = c('#deaa78');
    poly(ctx, [-24, waistY, 24, waistY, 26, shY + 26, -26, shY + 26]);
    ctx.fillStyle = c('#b01e24');
    ctx.beginPath();
    ctx.moveTo(-31, shY + 4);
    ctx.quadraticCurveTo(0, shY - 8, 31, shY + 4);
    ctx.lineTo(27, shY + 34);
    ctx.lineTo(-27, shY + 34);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = c('#f6efe0');
    poly(ctx, [-31, shY + 2, -16, shY - 4, 28, waistY - 4, 22, waistY + 4, -14, shY + 30]);
    if (!flat) {
      ctx.strokeStyle = '#f0c95a';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(-16, shY - 4);
      ctx.lineTo(28, waistY - 4);
      ctx.stroke();
      ctx.fillStyle = '#f0c95a';
      poly(ctx, [-27, waistY - 5, 27, waistY - 5, 27, waistY + 4, -27, waistY + 4]);
      ctx.fillStyle = '#c0242a';
      dot(ctx, 0, waistY, 6);
    }

    // left hand lowered, palm open in giving; right hand raised in blessing
    const armColor = c('#deaa78');
    limb(ctx, -29, shY + 8, -50, waistY + 6 - q.sit * 6, 36, 34, 1, 11, armColor);
    ctx.fillStyle = armColor;
    dot(ctx, -52, waistY + 10 - q.sit * 6, 7, 9);
    const handX = lerp(48, 44, q.bless);
    const handY = lerp(waistY + 6, shY - 4, q.bless);
    limb(ctx, 29, shY + 8, handX, handY, 36, 34, -1, 11, armColor);
    ctx.fillStyle = armColor;
    dot(ctx, handX + 1, handY - 6 * q.bless, 8, 11);
    if (!flat) {
      ctx.fillStyle = '#f0c95a';
      for (const [bx, by] of [
        [-40, shY + 34],
        [40, lerp(shY + 34, shY + 22, q.bless)],
        [-50, waistY - 2 - q.sit * 6],
        [handX - 1, handY + 6],
      ])
        dot(ctx, bx, by, 6.5, 4);
      if (q.bless > 0.4) glow(ctx, handX + 1, handY - 8, 46, '255,236,180', (0.55 * (q.bless - 0.4)) / 0.6);
    }

    // neck and head
    ctx.fillStyle = c('#d19a66');
    poly(ctx, [-8, shY + 2, 8, shY + 2, 7, headY + 16, -7, headY + 16]);
    const hx = q.gaze * 4;
    ctx.fillStyle = c('#e2b07e');
    dot(ctx, hx, headY, 23, 27);
    ctx.fillStyle = c('#120c0a');
    ctx.beginPath();
    ctx.ellipse(hx, headY - 5, 25, 26, 0, Math.PI * 1.02, Math.PI * 1.98);
    ctx.quadraticCurveTo(hx, headY - 22, hx - 25, headY - 6);
    ctx.fill();
    if (!flat) {
      for (const side of [-1, 1]) {
        ctx.fillStyle = '#f4ecdc';
        dot(ctx, hx + side * 9 + q.gaze * 2, headY - 0.5, 4.8, 2.3);
        ctx.fillStyle = '#2a1608';
        dot(ctx, hx + side * 9 + q.gaze * 4, headY - 0.5, 2.2);
        ctx.strokeStyle = '#120c0a';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(hx + side * 3.8, headY - 0.6);
        ctx.quadraticCurveTo(hx + side * 9, headY - 4.6, hx + side * 15, headY - 1.4);
        ctx.stroke();
        ctx.strokeStyle = '#120c0a';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(hx + side * 3.5, headY - 8);
        ctx.quadraticCurveTo(hx + side * 9, headY - 11, hx + side * 15.5, headY - 8);
        ctx.stroke();
        ctx.fillStyle = '#f0c95a';
        dot(ctx, hx + side * 23, headY + 8, 4, 7);
      }
      ctx.fillStyle = '#c0242a';
      dot(ctx, hx, headY - 12, 2.6, 3.4);
      ctx.strokeStyle = '#a8323a';
      ctx.lineWidth = 2.6 + q.talk * 2.4;
      ctx.beginPath();
      ctx.moveTo(hx - 6.5, headY + 13);
      ctx.quadraticCurveTo(hx, headY + 16.5 + q.talk * 2, hx + 6.5, headY + 13);
      ctx.stroke();
      ctx.strokeStyle = '#f0c95a';
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      ctx.moveTo(-15, shY + 6);
      ctx.quadraticCurveTo(0, shY + 30, 15, shY + 6);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-11, shY + 4);
      ctx.quadraticCurveTo(0, shY + 16, 11, shY + 4);
      ctx.stroke();
    }
    // crown
    const gold = flat || ctx.createLinearGradient(-26, 0, 26, 0);
    if (!flat) {
      gold.addColorStop(0, '#a8740e');
      gold.addColorStop(0.5, '#ffe07a');
      gold.addColorStop(1, '#c08a1e');
    }
    ctx.fillStyle = gold;
    poly(ctx, [
      hx - 24,
      headY - 14,
      hx + 24,
      headY - 14,
      hx + 21,
      headY - 28,
      hx + 12,
      headY - 40,
      hx + 7,
      headY - 33,
      hx,
      headY - 60,
      hx - 7,
      headY - 33,
      hx - 12,
      headY - 40,
      hx - 21,
      headY - 28,
    ]);
    if (!flat) {
      ctx.fillStyle = '#c0242a';
      dot(ctx, hx, headY - 27, 3.6);
      ctx.fillStyle = '#fff3c4';
      dot(ctx, hx, headY - 60, 2.6);
    }
  };

  body(null);
  if (q.reveal < 1) {
    // overlay the same figure as pure light; it thins out as she is revealed
    ctx.globalAlpha = 1 - q.reveal;
    body('#fff3cf');
    ctx.globalAlpha = 1;
    glow(ctx, 0, waistY - 30, 260, '255,240,200', 0.6 * (1 - q.reveal));
  }
  ctx.restore();
}

// ---- Kaal: the darkness. A towering figure of black armour and living smoke, with red eyes. ----

const KAAL_CRACKS = [
  [0, -196, -14, -168, 8, -140, -10, -108],
  [8, -140, 40, -150, 62, -126],
  [-14, -168, -44, -178, -66, -150],
  [-10, -108, -30, -76, -18, -40],
  [-10, -108, 22, -86, 30, -44],
  [-4, -256, 8, -232, -6, -214],
];

/**
 * Full figure standing on (x, y), about 330 units tall with the horns.
 * p: form 0..1 (gathering out of smoke), eyes 0..1, crack 0..1 (golden light breaking the armour),
 * dissolve 0..1 (breaking apart), gold 0..1 (lit by golden light from in front)
 */
export function kaal(ctx, x, y, s, p = {}, T = 0) {
  const q = { form: 1, eyes: 1, crack: 0, dissolve: 0, gold: 0, ...p };
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  const solid = clamp(q.form) * (1 - q.dissolve * 0.75);

  // living smoke around and behind him: thick before he forms and again as he breaks apart
  const haze = 0.5 + (1 - q.form) * 0.5 + q.dissolve * 0.4;
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * TAU + T * 0.25 + Math.sin(T * 0.6 + i) * 0.3;
    const rad = 96 + 40 * Math.sin(T * 0.8 + i * 1.7) + (1 - q.form) * 90 + q.dissolve * 150;
    glow(ctx, Math.cos(a) * rad * 0.82, -150 + Math.sin(a) * rad * 1.25, 78 + (i % 4) * 16, '6,4,10', 0.5 * haze);
  }
  for (let i = 0; i < 9; i++) {
    const k = (T * 0.11 + i / 9) % 1;
    glow(ctx, (i - 4) * 30 + Math.sin(k * 6 + i) * 24, -k * 400, 34 + k * 80, '8,5,12', 0.55 * (1 - k) * haze);
  }

  ctx.globalAlpha = solid;
  const steel = ctx.createLinearGradient(-90, 0, 90, 0);
  steel.addColorStop(0, '#050408');
  steel.addColorStop(
    0.5,
    q.gold > 0
      ? `rgb(${Math.round(34 + q.gold * 90)},${Math.round(30 + q.gold * 60)},${Math.round(42 - q.gold * 10)})`
      : '#22202c',
  );
  steel.addColorStop(1, '#07060b');

  // cape of ragged shadow
  ctx.fillStyle = '#050308';
  ctx.beginPath();
  ctx.moveTo(-58, -214);
  ctx.lineTo(58, -214);
  for (let i = 0; i <= 10; i++) {
    const u = i / 10;
    ctx.lineTo(lerp(96, -96, u) + Math.sin(T * 2 + u * 9) * 8, 8 + (i % 2) * 16 + Math.sin(T * 3 + i) * 5);
  }
  ctx.closePath();
  ctx.fill();

  // legs and boots
  ctx.fillStyle = steel;
  poly(ctx, [-40, -116, -6, -116, -10, -6, -44, -6]);
  poly(ctx, [6, -116, 40, -116, 44, -6, 10, -6]);
  ctx.fillStyle = '#030206';
  poly(ctx, [-50, -8, -4, -8, -2, 6, -56, 6]);
  poly(ctx, [4, -8, 50, -8, 56, 6, 2, 6]);

  // armoured torso tapering to the waist, layered plates
  ctx.fillStyle = steel;
  ctx.beginPath();
  ctx.moveTo(-70, -216);
  ctx.quadraticCurveTo(0, -238, 70, -216);
  ctx.lineTo(42, -112);
  ctx.lineTo(-42, -112);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = 'rgba(0,0,0,0.75)';
  ctx.lineWidth = 3;
  for (let i = 1; i <= 3; i++) {
    ctx.beginPath();
    ctx.moveTo(-64 + i * 6, -206 + i * 24);
    ctx.quadraticCurveTo(0, -190 + i * 24, 64 - i * 6, -206 + i * 24);
    ctx.stroke();
  }
  ctx.fillStyle = '#060509';
  poly(ctx, [-46, -122, 46, -122, 40, -104, 0, -92, -40, -104]);

  // spiked pauldrons and arms
  for (const side of [-1, 1]) {
    ctx.fillStyle = steel;
    ctx.beginPath();
    ctx.ellipse(side * 80, -214, 34, 22, side * 0.25, 0, TAU);
    ctx.fill();
    ctx.fillStyle = '#060509';
    poly(ctx, [side * 82, -234, side * 118, -262, side * 100, -222]);
    poly(ctx, [side * 62, -234, side * 78, -270, side * 86, -230]);
    limb(ctx, side * 84, -204, side * 96, -92 + Math.sin(T * 1.1 + side) * 3, 60, 58, side, 24, '#100e16');
    ctx.fillStyle = '#060509';
    poly(ctx, [side * 84, -98, side * 108, -98, side * 112, -72, side * 100, -58, side * 88, -66]);
  }

  // horned helm
  ctx.fillStyle = steel;
  ctx.beginPath();
  ctx.moveTo(-30, -226);
  ctx.bezierCurveTo(-36, -280, 36, -280, 30, -226);
  ctx.lineTo(18, -206);
  ctx.lineTo(0, -196);
  ctx.lineTo(-18, -206);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#060509';
  for (const side of [-1, 1]) {
    ctx.beginPath();
    ctx.moveTo(side * 22, -262);
    ctx.quadraticCurveTo(side * 64, -280, side * 58, -332);
    ctx.quadraticCurveTo(side * 44, -292, side * 26, -246);
    ctx.fill();
  }
  poly(ctx, [-6, -278, 6, -278, 0, -308]);
  ctx.fillStyle = '#020104';
  poly(ctx, [-24, -250, 24, -250, 19, -224, 0, -212, -19, -224]);
  ctx.globalAlpha = 1;

  // eyes and the dim sigil in his chest
  if (q.eyes > 0.01) {
    const e = q.eyes * (0.85 + 0.15 * Math.sin(T * 7));
    for (const side of [-1, 1]) {
      glow(ctx, side * 11, -240, 34, '255,30,20', 0.75 * e);
      ctx.fillStyle = `rgba(255,${Math.round(70 + 120 * e)},${Math.round(40 + 60 * e)},${e})`;
      poly(ctx, [side * 4, -238, side * 18, -246, side * 19, -240, side * 5, -234]);
    }
    glow(ctx, 0, -168, 26, '200,20,16', 0.35 * e * solid);
  }

  // golden light breaking through the armour
  if (q.crack > 0.01) {
    const shown = q.crack * KAAL_CRACKS.length;
    ctx.strokeStyle = '#ffe9a8';
    KAAL_CRACKS.forEach((line, i) => {
      const part = clamp(shown - i);
      if (part <= 0) return;
      const points = Math.max(2, Math.round((line.length / 2) * part));
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(line[0], line[1]);
      for (let j = 1; j < points; j++) ctx.lineTo(line[j * 2], line[j * 2 + 1]);
      ctx.stroke();
      for (let j = 0; j < points; j++) glow(ctx, line[j * 2], line[j * 2 + 1], 30, '255,214,120', 0.5 * part);
    });
  }
  if (q.dissolve > 0.01) {
    // flakes of armour lifting away as ash; separate hashes so they scatter instead of lining up
    for (let i = 0; i < 46; i++) {
      const rx = Math.abs(Math.sin(i * 12.9898) * 43758.5453) % 1;
      const ry = Math.abs(Math.sin(i * 78.233) * 12543.123) % 1;
      const k = clamp(q.dissolve * 1.5 - rx * 0.5);
      if (k <= 0) continue;
      ctx.fillStyle = `rgba(14,11,18,${(1 - k * 0.8) * 0.7})`;
      ctx.save();
      ctx.translate(
        (rx - 0.5) * 190 + (rx - 0.5) * 300 * k + Math.sin(T * 1.3 + i) * 10,
        -ry * 300 - k * (130 + ry * 180),
      );
      ctx.rotate(T * (rx - 0.5) * 3 + i);
      ctx.fillRect(-2 - ry * 3, -1 - rx * 2, 4 + ry * 6, 2 + rx * 4);
      ctx.restore();
    }
  }
  ctx.restore();
}

/**
 * Kaal's face in close-up, centred on (cx, cy): the helm, the red eyes, a mouth of ember light.
 * p: eyes 0..1, squint 0..1, smile 0..1, talk 0..1, gold 0..1 (golden light reflected in the eyes), crack 0..1
 */
export function kaalFace(ctx, cx, cy, s, p = {}, T = 0) {
  const q = { eyes: 1, squint: 0, smile: 0, talk: 0, gold: 0, crack: 0, ...p };
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(s, s);
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * TAU + T * 0.2;
    glow(
      ctx,
      Math.cos(a) * (250 + 30 * Math.sin(T + i)),
      Math.sin(a) * (230 + 30 * Math.cos(T * 0.8 + i)),
      190,
      '6,4,10',
      0.6,
    );
  }
  const steel = ctx.createLinearGradient(-200, 0, 200, 0);
  steel.addColorStop(0, '#040307');
  steel.addColorStop(
    0.5,
    `rgb(${Math.round(36 + q.gold * 70)},${Math.round(33 + q.gold * 46)},${Math.round(46 - q.gold * 8)})`,
  );
  steel.addColorStop(1, '#060509');

  ctx.fillStyle = '#050308';
  for (const side of [-1, 1]) {
    ctx.beginPath();
    ctx.moveTo(side * 120, -150);
    ctx.quadraticCurveTo(side * 330, -200, side * 290, -430);
    ctx.quadraticCurveTo(side * 230, -250, side * 150, -90);
    ctx.fill();
  }
  ctx.fillStyle = steel;
  ctx.beginPath();
  ctx.moveTo(-170, 10);
  ctx.bezierCurveTo(-200, -300, 200, -300, 170, 10);
  ctx.lineTo(120, 150);
  ctx.lineTo(0, 215);
  ctx.lineTo(-120, 150);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#020104';
  ctx.beginPath();
  ctx.moveTo(-132, -84);
  ctx.quadraticCurveTo(0, -128, 132, -84);
  ctx.lineTo(108, 86);
  ctx.lineTo(0, 150);
  ctx.lineTo(-108, 86);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = steel;
  poly(ctx, [-13, -114, 13, -114, 9, 34, 0, 46, -9, 34]);
  poly(ctx, [-16, -250, 16, -250, 0, -330]);

  const e = q.eyes * (0.88 + 0.12 * Math.sin(T * 6));
  const eyeColor = q.gold > 0 ? `255,${Math.round(70 + q.gold * 150)},${Math.round(40 + q.gold * 80)}` : '255,40,24';
  for (const side of [-1, 1]) {
    const h = 30 * (1 - q.squint * 0.6);
    glow(ctx, side * 66, -30, 150, eyeColor, 0.55 * e);
    ctx.fillStyle = `rgba(${eyeColor},${e})`;
    poly(ctx, [side * 24, -22, side * 112, -30 - h, side * 118, -30, side * 30, -8 + h * 0.2]);
    ctx.fillStyle = `rgba(255,${q.gold > 0 ? 244 : 210},${q.gold > 0 ? 200 : 150},${e})`;
    dot(ctx, side * 70, -30 - h * 0.2, 13, 7);
    if (q.gold > 0) glow(ctx, side * 70, -30, 40, '255,236,170', q.gold * 0.8);
  }

  // mouth: a slit of ember light that opens when he speaks and curls when he smiles
  const open = 4 + q.talk * 26;
  const curl = q.smile * 26;
  glow(ctx, 0, 100, 90, '255,50,20', 0.25 + 0.3 * q.talk + 0.2 * q.smile);
  ctx.fillStyle = `rgba(255,${Math.round(90 + q.talk * 80)},40,${0.5 + 0.5 * Math.max(q.talk, q.smile)})`;
  ctx.beginPath();
  ctx.moveTo(-62, 96 - curl);
  ctx.quadraticCurveTo(0, 100 + curl * 0.4, 62, 96 - curl);
  ctx.quadraticCurveTo(0, 100 + open + curl * 0.8, -62, 96 - curl);
  ctx.fill();

  if (q.crack > 0.01) {
    ctx.strokeStyle = '#ffe9a8';
    ctx.lineWidth = 4;
    const lines = [
      [-150, -200, -110, -150, -134, -100, -96, -60],
      [130, -230, 100, -170, 128, -120],
      [-90, 150, -60, 110, -80, 70],
      [60, 180, 84, 130, 66, 96],
    ];
    lines.forEach((line, i) => {
      const part = clamp(q.crack * lines.length - i);
      if (part <= 0) return;
      ctx.beginPath();
      ctx.moveTo(line[0], line[1]);
      const n = Math.max(2, Math.round((line.length / 2) * part));
      for (let j = 1; j < n; j++) ctx.lineTo(line[j * 2], line[j * 2 + 1]);
      ctx.stroke();
      glow(ctx, line[2], line[3], 70, '255,214,120', 0.5 * part);
    });
  }
  ctx.restore();
}
