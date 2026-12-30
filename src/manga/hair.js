// Hair for the anime head, built the way it is drawn by hand: a mass that sits above the skull, and a
// fringe of pointed locks falling from it. Black hair is solid ink with white shine; light hair is paper
// with pen lines; anything between is screentone.
import { clamp, lerp, rng } from '../film/draw.js';
import { INK, PAPER, curve, ellipse, luminance, pathOf, rounded } from './pen.js';

const hexToRgb = (hex) => [1, 3, 5].map((i) => parseInt(String(hex).slice(i, i + 2), 16) || 0);
const mixRgb = (a, b, k) => a.map((v, i) => Math.round(lerp(v, b[i], k)));

/** How this hair colour is drawn: `dark` (solid), `light` (outlined) or `tone`. */
function palette(pen, look) {
  const lum = luminance(look.hair || '#15100c');
  if (pen.mono) {
    if (lum < 64) return { kind: 'dark', fill: INK, line: PAPER, shine: PAPER };
    if (lum > 166) return { kind: 'light', fill: PAPER, line: INK, shine: null };
    return { kind: 'tone', fill: '#8e8e8e', line: INK, shine: PAPER };
  }
  const rgb = hexToRgb(look.hair || '#15100c');
  return {
    kind: lum < 64 ? 'dark' : 'colour',
    fill: rgb,
    line: lum < 64 ? mixRgb(rgb, [150, 150, 170], 0.5) : INK,
    shine: mixRgb(rgb, [255, 255, 255], lum < 64 ? 0.38 : 0.5),
    colour: true,
  };
}

const cutOf = (look) => {
  const cut = look.cut || look.style || 'short';
  return cut === 'turban' ? 'short' : cut;
};

// A grown man's "short" hair is one of these, by character, so a cast does not share one haircut.
const MALE_SHORT = ['messy', 'swept', 'curtain', 'quiff'];

/** Which fringe a cut wears. */
function fringeOf(cut, M) {
  if (cut === 'spiky') return 'spiky';
  if (cut === 'side') return 'swept';
  if (cut === 'child' || cut === 'pigtails') return 'blunt-short';
  if (cut === 'bob') return 'blunt';
  if (cut === 'curly') return 'curls';
  if (cut === 'cover') return 'part';
  if (cut === 'bald') return 'none';
  if (cut === 'short') return M.female ? 'swept' : M.child || M.hatted ? 'messy' : MALE_SHORT[M.seed % MALE_SHORT.length];
  // long, shoulder, ponytail, braid, bun: by character, so two long-haired girls do not match
  return M.female ? (M.seed % 3 === 0 ? 'blunt' : M.seed % 3 === 1 ? 'curtain' : 'swept') : 'curtain';
}

// Fringe locks: [base from, base to, tip x] as fractions of the face's half-width, then the tip's height
// relative to the brows (+ is lower) and how far the lock bows sideways.
const FRINGES = {
  messy: [
    [-1.03, -0.6, -0.95, 20, -6],
    [-0.78, -0.3, -0.52, 0, -9],
    [-0.44, 0.02, -0.14, 9, -6],
    [-0.12, 0.38, 0.3, -5, 9],
    [0.24, 0.72, 0.64, 6, 9],
    [0.6, 1.03, 0.96, 22, 6],
  ],
  spiky: [
    [-1.05, -0.6, -1.06, 34, -12],
    [-0.84, -0.3, -0.52, -6, -4],
    [-0.62, 0.08, 0.02, 40, 18],
    [-0.22, 0.34, 0.36, 4, 15],
    [0.08, 0.7, 0.72, 24, 20],
    [0.48, 0.92, 0.94, 0, 12],
    [0.74, 1.05, 1.04, 40, 8],
  ],
  // swept up off the forehead, one loose lock falling back over it
  quiff: [
    [-1.03, -0.8, -1.0, 10, -5],
    [0.0, 0.34, -0.2, 6, -22],
    [0.82, 1.03, 1.0, 18, 5],
  ],
  swept: [
    [-1.02, -0.62, -0.98, 18, -4],
    [-0.72, -0.1, 0.1, -8, 18],
    [-0.5, 0.3, 0.52, 0, 22],
    [-0.2, 0.72, 0.88, 10, 18],
    [0.4, 1.03, 1.0, 30, 8],
  ],
  curtain: [
    [-1.03, -0.46, -1.02, 44, -14],
    [-0.74, -0.06, -0.76, 8, -20],
    [0.06, 0.74, 0.76, 8, 20],
    [0.46, 1.03, 1.02, 44, 14],
  ],
};
const blunt = (drop) =>
  Array.from({ length: 7 }, (_, i) => {
    const from = -1.05 + i * 0.29;
    // a straight fringe is still cut into locks: alternate long and short, longest at the temples
    return [from, from + 0.38, from + 0.19 + (i - 3) * 0.02, drop + [16, -6, 4, -8, 5, -5, 16][i], (i - 3) * 2];
  });

/** One pointed lock from its two base points: two curved edges that meet at the tip. */
function lockShape(p0, p1, tip, bow) {
  const left = curve([p0, [lerp(p0[0], tip[0], 0.45) + bow, lerp(p0[1], tip[1], 0.6)], tip], 10);
  const right = curve([tip, [lerp(p1[0], tip[0], 0.45) + bow, lerp(p1[1], tip[1], 0.5)], p1], 10);
  return { left, right, pts: [...left, ...right.slice(1)] };
}

/** Height of a point just inside the top of the hair at x, so fringe locks start under the hair, not beside it. */
function underCrown(M, x) {
  const cy = M.eyeY - 44;
  const ry = cy - M.top;
  const k = clamp(Math.abs(x - M.tx * 0.2) / (M.fw + 4), 0, 0.985);
  return Math.max(M.top + 30, cy - ry * Math.sqrt(1 - k * k) + 22);
}

function fringeLocks(M, look, extra = 0) {
  const kind = fringeOf(cutOf(look), M);
  const spec = kind === 'blunt' ? blunt(4) : kind === 'blunt-short' ? blunt(-16) : FRINGES[kind];
  if (!spec) return [];
  const r = rng(M.seed * 13 + 1);
  const flip = ['swept', 'spiky', 'quiff', 'messy'].includes(kind) && M.seed % 2 === 1 ? -1 : 1; // swept to either side
  const shift = M.tx * 0.5;
  const eyeLine = M.eyeY - M.ehFull * 0.5;
  const split = !kind.startsWith('blunt');
  return spec.flatMap(([b0, b1, tx, dy, bow], i) => {
    const [f0, f1] = flip === 1 ? [b0, b1] : [-b1, -b0];
    // a lock may cross the brow but stops short of the eye, except the long one in the middle of a spiky fringe
    const y = Math.min(M.browY + dy + (r() - 0.5) * 8, kind === 'spiky' && Math.abs(tx) < 0.2 ? M.eyeY + 4 : eyeLine + 2);
    const tip = [flip * tx * M.fw + shift + (r() - 0.5) * 8, y + extra];
    const [x0, x1] = [f0 * M.fw + shift, f1 * M.fw + shift];
    const lock = lockShape([x0, underCrown(M, x0) + extra], [x1, underCrown(M, x1) + extra], tip, bow * flip);
    if (!split || i % 2) return [lock];
    // a thinner point breaking away beside the lock, so the fringe ends in many tips instead of a few
    const side = Math.sign(bow * flip) || 1;
    const stray = [tip[0] - side * (9 + r() * 7), tip[1] - 10 - r() * 9];
    const at = lerp(x0, x1, side > 0 ? 0.3 : 0.7);
    return [lockShape([at - 9, underCrown(M, at) + extra], [at + 9, underCrown(M, at) + extra], stray, bow * flip * 1.5), lock];
  });
}

/** A hair mass: solid for dark hair, filled and outlined otherwise. */
function mass(pen, pal, pts, width = 2.4) {
  const shape = pathOf(pts);
  if (pal.kind === 'dark' && !pal.colour) return pen.ink(shape);
  pen.fill(shape, pal.fill);
  if ((pal.kind !== 'dark' || pen.flat) && width) pen.stroke(shape, width);
}

const css = (c) => (Array.isArray(c) ? `rgb(${c.join(',')})` : c);

function drawLock(pen, pal, lock, gap) {
  const shape = pathOf(lock.pts);
  if (pen.rich) {
    // three layers: the lock, its shaded half, then a clean outline
    pen.fill(shape, pal.fill);
    const middle = lock.left.map((p, i) => lerp2(p, lock.right[lock.right.length - 1 - i], 0.42));
    pen.ink(pathOf([...lock.right, ...middle.slice().reverse()]), css(mixRgb(pal.fill, [10, 6, 24], 0.38)));
    pen.brush(lock.left, [0.5, 2, 1]);
    pen.brush(lock.right, [1, 2.2, 0.5]);
    return;
  }
  if (pen.flat) {
    pen.fill(shape, pal.fill);
    pen.brush(lock.left, [0.5, 1.9, 1]);
    pen.brush(lock.right, [1, 1.9, 0.5]);
    return;
  }
  if (pal.kind === 'dark') {
    pen.ink(shape, pal.colour ? pal.fill : INK);
    // a sliver of light between two locks, so black hair still shows its shape
    if (gap) pen.brush(lock.left.slice(3, 10), [0.3, 1.7, 0.4], pal.colour ? `rgb(${pal.line.join(',')})` : PAPER);
    return;
  }
  pen.fill(shape, pal.fill);
  pen.brush(lock.left, [0.9, 2.3, 1.3]);
  pen.brush(lock.right, [1.3, 2.3, 0.9]);
}

/** The top of the hair from ear to ear: smooth, or broken into spikes. */
function crownLine(M, vol, teeth) {
  const cy = M.eyeY - 44;
  const ry = cy - (M.top - vol);
  const lift = vol * 0.5;
  const base = (a) => {
    const c = Math.cos(a);
    return [M.tx * 0.2 + ((c < 0 ? M.wL : M.wR) + lift) * c, cy + ry * Math.sin(a)];
  };
  const from = Math.PI * 0.97;
  const to = Math.PI * 2.03;
  if (!teeth) {
    const pts = [];
    for (let i = 0; i <= 36; i++) pts.push(base(lerp(from, to, i / 36)));
    return pts;
  }
  const pts = [base(from)];
  teeth.forEach((tooth, i) => {
    const next = teeth[i + 1];
    const valley = base(next ? (tooth.a + next.a) / 2 : to);
    const b = base(tooth.a);
    const out = [Math.cos(tooth.a), Math.sin(tooth.a)];
    const along = [-out[1], out[0]];
    const tip = [b[0] + out[0] * tooth.len + along[0] * tooth.lean * tooth.len, b[1] + out[1] * tooth.len * 0.92 + along[1] * tooth.lean * tooth.len];
    const start = pts[pts.length - 1];
    // the leading edge of a spike bows out, the trailing edge is hollow: that is what makes it look swept
    const bow = tooth.len * 0.2 * (tooth.lean >= 0 ? 1 : -1);
    pts.push(...curve([start, [lerp(start[0], tip[0], 0.5) + out[0] * bow, lerp(start[1], tip[1], 0.5) + out[1] * bow], tip], 7).slice(1));
    pts.push(...curve([tip, [lerp(valley[0], tip[0], 0.5) - out[0] * bow, lerp(valley[1], tip[1], 0.5) - out[1] * bow], valley], 7).slice(1));
  });
  return pts;
}

function teethFor(cut, M) {
  const r = rng(M.seed * 7 + 3);
  const sweep = M.seed % 2 === 1 ? -1 : 1;
  const row = (lengths, lean, jitter) =>
    lengths.map((len, i) => {
      // listed in the direction of the sweep, so the long spikes trail on the far side
      const k = sweep > 0 ? i : lengths.length - 1 - i;
      return {
        a: Math.PI * (1.05 + (k + 0.5) * (0.9 / lengths.length) + (r() - 0.5) * 0.03),
        len: len * (0.85 + r() * 0.3),
        lean: sweep * (lean + (r() - 0.5) * jitter) + (k - (lengths.length - 1) / 2) * 0.05,
      };
    }).sort((p, q) => p.a - q.a);
  if (M.hatted) return null;
  if (cut === 'spiky') return row([30, 54, 38, 82, 48, 90, 42, 66, 34], 0.34, 0.2);
  const kind = fringeOf(cut, M);
  // a man's longer styles are broken into soft swept tufts; a woman's stay smooth
  if (!M.female && (['long', 'shoulder', 'side'].includes(cut) || (cut === 'short' && kind === 'curtain'))) {
    return row([9, 16, 22, 15, 20, 11], 0.7, 0.2);
  }
  if (cut !== 'short') return null;
  if (kind === 'quiff') return row([12, 22, 40, 62, 52, 28, 16], 0.55, 0.15);
  if (kind === 'swept') return row([8, 14, 20, 28, 22, 16, 10], 0.6, 0.2);
  if (kind === 'messy') return row([12, 24, 14, 30, 16, 26, 12, 18], 0.35, 0.4);
  return null;
}

const volumeOf = (cut, kind) => (kind === 'quiff' ? 28 : cut === 'spiky' ? 22 : cut === 'curly' ? 30 : cut === 'bun' || cut === 'ponytail' ? 12 : 18);

/** Shine on dark hair: a broken ring of fine strokes running the way the hair grows, brightest on the lit side. */
function shine(pen, M, pal, vol) {
  if (!pal.shine || pen.flat || pen.rich) return; // the other styles have their own light
  const cy = M.eyeY - 44;
  const ry = (cy - (M.top - vol)) * 0.64;
  const rx = (M.fw + vol * 0.5) * 0.8;
  const colour = Array.isArray(pal.shine) ? `rgb(${pal.shine.join(',')})` : pal.shine;
  const r = rng(M.seed * 3 + 11);
  const root = [M.tx * 0.3 + (M.seed % 2 === 1 ? 16 : -16), M.top - vol * 0.6];
  const count = 30;
  // two breaks in the ring, in a different place for every character
  const gaps = [8 + (M.seed % 5), 19 + ((M.seed >> 2) % 5)];
  for (let i = 0; i < count; i++) {
    const lit = 1 - (i / count) * 0.62;
    const jitter = r();
    const length = r();
    if (gaps.some((g) => Math.abs(i - g) < 2)) continue;
    const a = Math.PI * (1.14 + (i / count) * 0.72);
    const lift = (i % 2 ? 5 : -3) + (jitter - 0.5) * 6; // a jagged edge
    const mid = [M.tx * 0.3 + (rx + lift) * Math.cos(a), cy + (ry + lift) * Math.sin(a)];
    const len = (13 + 24 * length) * lit + 4;
    const d = Math.hypot(mid[0] - root[0], mid[1] - root[1]) || 1;
    const [ux, uy] = [(mid[0] - root[0]) / d, (mid[1] - root[1]) / d];
    pen.brush(
      [
        [mid[0] - ux * len * 0.45, mid[1] - uy * len * 0.45],
        mid,
        [mid[0] + ux * len * 0.55, mid[1] + uy * len * 0.55],
      ],
      [0.2, (1.1 + 3.4 * jitter) * lit, 0.2],
      colour,
    );
  }
}

/** The light round the head: a few uneven patches in a paler shade of the hair, brightest on the lit side. */
function ring(pen, M, pal, vol) {
  const cy = M.eyeY - 44;
  const ry = (cy - (M.top - vol)) * 0.66;
  const rx = (M.fw + vol * 0.5) * 0.8;
  const r = rng(M.seed * 17 + 5);
  const colour = css(mixRgb(pal.fill, [255, 246, 240], 0.24));
  // [from, to] along the arc, with the breaks in a different place for every character
  const break1 = 0.3 + r() * 0.14;
  for (const [from, to, depth] of [[0.02, break1, 9], [break1 + 0.09, 0.66, 7], [0.76, 0.9, 5]]) {
    const upper = [];
    const under = [];
    const steps = 8;
    for (let i = 0; i <= steps; i++) {
      const u = i / steps;
      const a = Math.PI * (1.12 + (from + (to - from) * u) * 0.76);
      const [c, s] = [Math.cos(a), Math.sin(a)];
      const p = [M.tx * 0.3 + rx * c, cy + ry * s];
      const swell = Math.sin(u * Math.PI);
      const up = swell * (i % 2 ? depth * 0.7 : 1.5);
      const down = swell * (i % 2 ? 2 : depth * (0.8 + r() * 0.9));
      upper.push([p[0] + c * up, p[1] + s * up]);
      under.push([p[0] - c * down, p[1] - s * down]);
    }
    pen.ink(pathOf([...upper, ...under.reverse()]), colour);
  }
}

/** Long fine lines from the parting into the spikes and the fringe: they give a black mass its direction. */
function flow(pen, M, pal, vol, teeth, locks) {
  if (!pal.shine || pen.flat || pen.unit < 0.55) return;
  const colour = pen.rich ? css(mixRgb(pal.fill, [255, 246, 240], 0.2)) : Array.isArray(pal.line) ? `rgb(${pal.line.join(',')})` : PAPER;
  const root = [M.tx * 0.3 + (M.seed % 2 === 1 ? 16 : -16), M.top - vol * 0.3];
  const line = (end, lift, width) => {
    const from = lerp2(root, end, 0.42);
    pen.brush(curve([from, [lerp(from[0], end[0], 0.5), lerp(from[1], end[1], 0.5) - lift], end], 10), [0.2, width, 0.2], colour);
  };
  const cy = M.eyeY - 44;
  for (const tooth of teeth || []) {
    if (tooth.len < 34) continue;
    const reach = (M.fw + tooth.len * 0.55) / (M.fw + vol);
    const end = [
      M.tx * 0.2 + Math.cos(tooth.a) * (M.fw + vol * 0.5) * reach - Math.sin(tooth.a) * tooth.lean * tooth.len * 0.45,
      cy + Math.sin(tooth.a) * (cy - (M.top - vol)) * reach + Math.cos(tooth.a) * tooth.lean * tooth.len * 0.45,
    ];
    line(end, 8, 1.5);
  }
  for (const lock of locks) {
    // down the middle of each lock, stopping short of the point
    const tip = lock.left[lock.left.length - 1];
    const base = lerp2(lock.left[0], lock.right[lock.right.length - 1], 0.5);
    pen.brush(curve([lerp2(base, tip, 0.05), [lock.left[5][0] + 3, lock.left[5][1] - 4], lerp2(base, tip, 0.7)], 8), [0.2, 1.1, 0.2], colour);
  }
}

/** Pen lines through light hair, from the crown outward. */
function strands(pen, M, vol) {
  const r = rng(M.seed * 5 + 2);
  const root = [M.tx * 0.3 - M.fw * 0.1, M.top - vol * 0.3];
  for (let i = 0; i < 4; i++) {
    const a = Math.PI * (1.16 + i * 0.2 + r() * 0.04);
    const end = [M.tx * 0.2 + Math.cos(a) * (M.fw + 4), M.eyeY - 44 + Math.sin(a) * (M.eyeY - 44 - M.top) * 0.7];
    pen.brush(curve([lerp2(root, end, 0.35), [lerp(root[0], end[0], 0.7), lerp(root[1], end[1], 0.5) - 10], end], 8), [0.3, 1.3, 0.3]);
  }
}
const lerp2 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

/** Everything behind the face: the back of the hair, a ponytail, a bun, a veil. */
export function hairBack(pen, M, C, look, body) {
  const cut = cutOf(look);
  const pal = palette(pen, look);
  const { fw, eyeY, chinY, jawY, wL } = M;
  const mirror = (pts) => [...pts, ...pts.map(([x, y]) => [-x, y]).reverse()];

  if (look.headwear === 'hood' || look.outfit?.hoodUp) {
    const hood = rounded(mirror([[-body.sw * 0.7, 470], [-fw - 54, chinY + 30], [-fw - 46, eyeY - 60], [-fw * 0.6, M.top - 52]]), [0, 50, 70, 60, 60, 70, 50, 0]);
    pen.fill(pathOf(hood), look.headwearColor || look.top || '#666');
    pen.stroke(pathOf(hood), 2.6);
  }
  if (cut === 'cover') {
    // the end of a sari drawn over the head
    const veil = rounded(mirror([[-body.sw * 0.92, 470], [-fw - 52, chinY + 30], [-fw - 42, eyeY - 50], [-fw * 0.62, M.top - 50]]), [0, 60, 70, 60, 60, 70, 60, 0]);
    pen.fill(pathOf(veil), look.cover || '#b9a27e');
    pen.stroke(pathOf(veil), 2.6);
    return;
  }
  if (cut === 'bald') return;

  if (cut === 'long' || cut === 'braid') {
    const fall = rounded(mirror([[-fw - 30, 470], [-fw - 40, chinY + 50], [-wL - 20, eyeY - 44], [-fw * 0.5, M.top - 16]]), [0, 60, 60, 40, 40, 60, 60, 0]);
    mass(pen, pal, fall);
    if (pal.kind !== 'dark' || pal.colour) {
      for (const sgn of [-1, 1]) for (const k of [0.3, 0.62]) pen.brush(curve([[sgn * (fw + 10 - k * 30), eyeY + 30], [sgn * (fw + 34 - k * 30), chinY + 60], [sgn * (fw + 24 - k * 34), 470]], 10), [0.4, 1.5, 0.6]);
    }
  } else if (cut === 'shoulder') {
    const r = rng(M.seed + 21);
    const half = [
      [-wL - 16, eyeY - 44],
      [-fw - 32, chinY - 14],
      [-fw - 50 - r() * 8, chinY + 44], // a tip that flicks outward
      [-fw - 16, chinY + 30],
      [-fw - 22, chinY + 62],
      [-body.nw - 12, chinY + 40],
      [-10, chinY + 54],
    ];
    mass(pen, pal, rounded(mirror(half), [0, 40, 0, 16, 0, 12, 0, 0, 12, 0, 16, 0, 40, 0]));
  } else if (cut === 'bob') {
    const half = [
      [-wL - 18, eyeY - 44],
      [-fw - 34, jawY - 36],
      [-fw - 22, jawY + 16],
      [-fw + 10, jawY + 44],
      [-fw * 0.56, jawY + 24],
      [-fw * 0.3, jawY + 36],
    ];
    const radii = [0, 48, 34, 4, 12, 0];
    mass(pen, pal, rounded(mirror(half), [...radii, ...[...radii].reverse()]));
  } else if (cut === 'curly') {
    for (let i = 0; i < 15; i++) {
      const a = Math.PI * (0.78 + i * 0.103);
      const curl = ellipse(Math.cos(a) * (fw + 22), eyeY - 30 + Math.sin(a) * (eyeY - 30 - M.top + 20), 38);
      if (pal.kind === 'dark' && !pal.colour) pen.ink(curl);
      else {
        pen.fill(curl, pal.fill);
        pen.stroke(curl, 2.2);
      }
    }
  } else {
    // short hair shows behind the ears and at the nape as a few pointed tufts
    if (cut !== 'bun' && cut !== 'ponytail') {
      const r = rng(M.seed + 31);
      const out = cut === 'spiky' ? 1 : 0.4;
      for (const sgn of [-1, 1]) {
        const w = M.side(sgn);
        const back = pathOf([[sgn * (w + 3), eyeY - 34], [sgn * (w + 4), M.noseY - 20], [sgn * w * 0.7, jawY - 6], [0, jawY - 10], [0, eyeY - 34]]);
        if (pal.kind === 'dark' && !pal.colour) pen.ink(back);
        else pen.fill(back, pal.fill);
        for (const [x0, x1, tx, ty] of [
          [w + 5, w - 26, w + 8 + out * 12, M.noseY + 4 + r() * 8],
          [w - 10, w - 46, w - 14 + out * 6, jawY + 6 + r() * 10],
        ]) {
          drawLock(pen, pal, lockShape([sgn * x0, M.noseY - 34], [sgn * x1, M.noseY - 34], [sgn * tx, ty], sgn * 4), false);
        }
      }
    }
  }

  if (cut === 'pigtails') {
    for (const sgn of [-1, 1]) {
      for (const [dx, dy, len] of [[30, -6, 0.8], [52, 4, 1], [40, 18, 0.9]]) {
        const lock = lockShape([sgn * (M.side(sgn) + 2), eyeY - 34], [sgn * (M.side(sgn) + 34), eyeY - 34], [sgn * (M.side(sgn) + dx + 14), eyeY + 40 + (chinY - eyeY) * len + dy], sgn * 22);
        drawLock(pen, pal, lock, true);
      }
      const band = ellipse(sgn * (M.side(sgn) + 16), eyeY - 30, 13, 9);
      pen.paper(band, pen.mono ? PAPER : '#e0503a');
      pen.stroke(band, 2.2);
    }
  }
  if (cut === 'ponytail') {
    const sgn = M.t > 0.05 ? -1 : 1;
    const tail = [
      ...curve([[sgn * fw * 0.5, M.top + 26], [sgn * (fw + 50), M.top - 6], [sgn * (fw + 86), eyeY + 10], [sgn * (fw + 64), chinY + 46]], 14),
      ...curve([[sgn * (fw + 64), chinY + 46], [sgn * (fw + 62), eyeY + 50], [sgn * (fw + 40), eyeY], [sgn * fw * 0.86, eyeY - 40]], 12).slice(1),
    ];
    mass(pen, pal, tail);
    if (pen.flat) {
      // the outline is enough
    } else if (pal.kind === 'dark' && !pal.colour) pen.brush(curve([[sgn * (fw + 22), M.top + 26], [sgn * (fw + 52), eyeY - 8], [sgn * (fw + 53), chinY - 22]], 10), [0.3, 1.8, 0.3], PAPER);
    else pen.brush(curve([[sgn * (fw + 22), M.top + 26], [sgn * (fw + 52), eyeY - 8], [sgn * (fw + 53), chinY - 22]], 10), [0.3, 1.5, 0.3]);
  }
  if (cut === 'bun') {
    const bun = ellipse(M.tx * 0.2, M.top - 30, 46, 42);
    if (pal.kind === 'dark' && !pal.colour) pen.ink(bun);
    else {
      pen.fill(bun, pal.fill);
      pen.stroke(bun, 2.4);
    }
    for (const k of [-1, 0, 1]) {
      pen.brush(curve([[M.tx * 0.2 - 30 + k * 6, M.top - 22 + k * 10], [M.tx * 0.2, M.top - 60 + k * 14], [M.tx * 0.2 + 30 - k * 4, M.top - 26 + k * 10]], 8), [0.3, 1.6, 0.3], pal.kind === 'dark' && !pal.colour ? PAPER : INK);
    }
  }
}

/** The fringe's shadow on the forehead (the caller clips it to the face). */
export function hairShadow(pen, M, C, look) {
  M.hatted = look.headwear === 'cap' || look.headwear === 'hat';
  if (look.headwear === 'turban' || look.headwear === 'cap' || look.headwear === 'hat') {
    pen.tone(pathOf([[-M.fw * 1.2, M.top], [M.fw * 1.2, M.top], [M.fw * 1.2, M.browY - 26], [-M.fw * 1.2, M.browY - 20]]), pen.mono ? 0.22 : 0.26, C.wash);
    return;
  }
  for (const lock of fringeLocks(M, look, 9)) pen.tone(pathOf(lock.pts), pen.mono ? 0.2 : 0.24, C.wash);
}

function headwear(pen, M, look) {
  const colour = look.headwearColor || look.top || '#888';
  const { fw, top, eyeY } = M;
  const x = M.tx * 0.25;
  if (look.headwear === 'turban') {
    const wrap = rounded([[x - fw - 18, eyeY - 62], [x - fw - 30, top - 4], [x - fw * 0.5, top - 62], [x + fw * 0.5, top - 62], [x + fw + 30, top - 4], [x + fw + 18, eyeY - 62], [x, eyeY - 96]], [14, 50, 50, 50, 50, 14, 60]);
    pen.fill(pathOf(wrap), colour);
    pen.stroke(pathOf(wrap), 2.8);
    pen.save();
    pen.clip(pathOf(wrap));
    for (let i = 0; i < 5; i++) {
      pen.brush(curve([[x - fw - 20 + i * 8, eyeY - 66 - i * 4], [x - 10 + i * 12, top - 50 - i * 9], [x + fw + 22 - i * 4, top + 30 - i * 26]], 12), [0.6, 2, 0.6]);
    }
    pen.restore();
    const knot = ellipse(x - fw * 0.34, top - 58, 30, 20, -0.3);
    pen.fill(knot, colour);
    pen.stroke(knot, 2.4);
  } else if (look.headwear === 'cap') {
    const dome = [...curve([[x - fw - 12, eyeY - 66], [x - fw - 16, top - 60], [x + fw + 16, top - 60], [x + fw + 12, eyeY - 66]], 20), [x, eyeY - 82]];
    pen.fill(pathOf(dome), colour);
    pen.stroke(pathOf(dome), 2.8);
    const dir = M.t < -0.05 ? -1 : 1;
    const brim = rounded([[x - dir * fw * 0.5, eyeY - 80], [x + dir * (fw + 70), eyeY - 70], [x + dir * (fw + 62), eyeY - 50], [x - dir * fw * 0.6, eyeY - 62]], [0, 12, 12, 0]);
    pen.fill(pathOf(brim), colour);
    pen.stroke(pathOf(brim), 2.6);
    pen.brush(curve([[x, top - 22], [x + dir * 8, top + 8], [x + dir * 4, eyeY - 82]], 8), [0.4, 1.6, 0.4]);
  } else if (look.headwear === 'hat') {
    const crown = [...curve([[x - fw * 0.86, eyeY - 76], [x - fw * 0.9, top - 76], [x + fw * 0.9, top - 76], [x + fw * 0.86, eyeY - 76]], 18)];
    pen.fill(pathOf(crown), colour);
    pen.stroke(pathOf(crown), 2.8);
    const brim = ellipse(x, eyeY - 76, fw * 1.7, 22);
    pen.fill(brim, colour);
    pen.stroke(brim, 2.8);
    pen.brush(curve([[x - fw * 0.86, eyeY - 92], [x, eyeY - 82], [x + fw * 0.86, eyeY - 92]], 10), [1.4, 3.2, 1.4]);
  } else if (look.headwear === 'headband') {
    const band = [...curve([[x - fw - 8, eyeY - 66], [x, eyeY - 96], [x + fw + 8, eyeY - 66]], 14), ...curve([[x + fw + 8, eyeY - 48], [x, eyeY - 78], [x - fw - 8, eyeY - 48]], 14)];
    pen.fill(pathOf(band), colour);
    pen.stroke(pathOf(band), 2.4);
  } else if (look.headwear === 'hood') {
    // the hood's front edge, framing the face
    const edge = curve([[-fw - 26, M.chinY + 10], [-fw - 50, top - 60], [fw + 50, top - 60], [fw + 26, M.chinY + 10]], 24);
    const inner = curve([[fw + 4, M.chinY - 10], [fw + 22, top - 20], [-fw - 22, top - 20], [-fw - 4, M.chinY - 10]], 24);
    pen.fill(pathOf([...edge, ...inner]), colour);
    pen.brush(edge, [2.2, 3, 2.2]);
    pen.brush(inner, [1.4, 2.2, 1.4]);
  }
}

/**
 * Everything in front of the face: the mass over the skull, the fringe, side locks, a braid, headwear.
 * @returns {boolean} true when the hair is solid dark, so brows drawn over it need a light edge
 */
export function hairFront(pen, M, C, look) {
  const cut = cutOf(look);
  const pal = palette(pen, look);
  const { fw, eyeY, chinY, jawY, top, wL, wR } = M;
  const covered = look.headwear === 'turban' || look.headwear === 'hood';

  M.hatted = look.headwear === 'cap' || look.headwear === 'hat';
  if (cut !== 'bald' && !covered) {
    const kind = fringeOf(cut, M);
    const vol = volumeOf(cut, kind);
    const teeth = teethFor(cut, M);
    const longSides = ['long', 'shoulder', 'bob', 'braid'].includes(cut) || (M.female && cut !== 'pigtails' && cut !== 'child');
    const sideburn = eyeY + (longSides ? 4 : M.female || M.child ? 10 : 18);
    const hl = top + (kind === 'none' ? 40 : 58) + (M.elder && !M.female ? -14 : 0); // the hairline
    const shift = M.tx * 0.4;
    const crown = crownLine(M, vol, teeth);
    const lift = vol * 0.5;
    const outerEdge = [
      [-wL + 4, sideburn],
      [-wL - lift * 0.6, sideburn - 24],
      ...crown,
      [wR + lift * 0.6, sideburn - 24],
      [wR - 4, sideburn],
    ];
    const cap = [
      ...outerEdge,
      [wR - 13, eyeY - 30],
      // fine points of hair along the hairline, so it is never a ruled edge
      ...curve([[wR * 0.82 + shift, hl + 20], [shift, hl - 22], [-wL * 0.82 + shift, hl + 20]], 14).map(([x, y], i) => [x, y + (i % 2) * 8]),
      [-wL + 13, eyeY - 30],
    ];
    if (cut === 'curly') {
      for (let i = 0; i < 11; i++) {
        const a = Math.PI * (1.02 + i * 0.096);
        const curl = ellipse(M.tx * 0.2 + Math.cos(a) * (fw + 6), eyeY - 40 + Math.sin(a) * (eyeY - 40 - top + 6), 34);
        if (pal.kind === 'dark' && !pal.colour) pen.ink(curl);
        else {
          pen.fill(curl, pal.fill);
          pen.stroke(curl, 2.2);
        }
      }
      for (let i = 0; i < 6; i++) {
        const cx = shift - fw * 0.8 + i * fw * 0.32;
        const curl = ellipse(cx, hl + 2 + (i % 2) * 8, 26);
        if (pal.kind === 'dark' && !pal.colour) pen.ink(curl);
        else {
          pen.fill(curl, pal.fill);
          pen.stroke(curl, 2.2);
        }
        // the turn of each curl
        pen.brush(curve([[cx - 12, hl + 6], [cx, hl - 12], [cx + 12, hl + 4]], 8), [0.3, 1.6, 0.3], pal.kind === 'dark' && !pal.colour ? PAPER : INK);
      }
    } else {
      mass(pen, pal, cap, 0);
      if (pal.kind !== 'dark' || pal.colour) pen.brush(outerEdge, [1.8, 2.8, 1.8]);
      if (cut === 'cover') {
        // only a parted band of hair shows under the veil
        pen.brush([[shift, hl - 26], [shift, hl + 2]], [0.4, 1.8, 0.4], pal.kind === 'dark' && !pal.colour ? PAPER : INK);
      }
      const locks = fringeLocks(M, look);
      locks.forEach((lock, i) => drawLock(pen, pal, lock, i % 2 === 0));
      if (kind === 'curtain' || kind === 'swept') {
        // the parting
        const px = kind === 'curtain' ? shift : shift - (M.seed % 2 === 1 ? -1 : 1) * fw * 0.62;
        // it starts just inside the top of the hair, wherever on the head it lies
        const cy = eyeY - 44;
        const k = clamp(Math.abs(px - M.tx * 0.2) / (fw + lift), 0, 0.98);
        const py = cy - (cy - (top - vol)) * Math.sqrt(1 - k * k) + 8;
        pen.brush([[px, py], [px + 2, Math.max(py + 6, hl - 10)]], [0.3, 1.6, 0.3], pal.kind === 'dark' && !pal.colour ? PAPER : INK);
      }
      if (cut !== 'cover') {
        if (pen.rich) ring(pen, M, pal, vol);
        flow(pen, M, pal, vol, teeth, locks);
        shine(pen, M, pal, vol);
        if (pal.kind !== 'dark' && M.detail && !pen.flat) strands(pen, M, vol);
      }
      if (cut === 'child' || cut === 'pigtails') {
        // one stray lock standing up
        const sprout = lockShape([shift - 10, top - vol + 8], [shift + 12, top - vol + 8], [shift + 34, top - vol - 40], 16);
        drawLock(pen, pal, sprout, false);
      }
    }

    // locks in front of the ears
    if (longSides && cut !== 'curly') {
      for (const sgn of [-1, 1]) {
        const w = M.side(sgn);
        const reach = cut === 'long' || cut === 'braid' ? chinY + 96 : cut === 'bob' ? jawY + 26 : cut === 'shoulder' ? chinY + 8 : M.noseY + 10;
        const wide = cut === 'bob' ? 30 : 22;
        const lock = lockShape([sgn * (w - wide * 0.7), eyeY - 52], [sgn * (w + 14), eyeY - 52], [sgn * (w + (cut === 'bob' ? -4 : 17)), reach], sgn * (cut === 'bob' ? 16 : 9));
        drawLock(pen, pal, lock, true);
        if (cut === 'long' || cut === 'shoulder') {
          drawLock(pen, pal, lockShape([sgn * (w - 6), eyeY - 46], [sgn * (w + 14), eyeY - 46], [sgn * (w - 8), M.mouthY - 6], sgn * 16), true);
        }
      }
    }
    if (cut === 'braid') {
      // plaited over one shoulder
      for (let i = 0; i < 8; i++) {
        const bx = -wL - 10 + Math.sin(i * 0.5) * 8 + i * 4;
        const by = jawY + 6 + i * 40;
        const knot = ellipse(bx, by, 25 - i * 1.4, 24, i % 2 ? 0.5 : -0.5);
        if (pal.kind === 'dark' && !pal.colour) {
          pen.ink(knot);
          pen.brush([[bx - 12, by - 8], [bx + 10, by + 8]], [0.3, 1.8, 0.3], PAPER);
        } else {
          pen.fill(knot, pal.fill);
          pen.stroke(knot, 2.2);
        }
      }
    }
  }

  if (cut === 'cover') {
    // the veil's edge over the top of the head
    const outer = curve([[-fw - 44, chinY + 20], [-fw - 56, top - 96], [fw + 56, top - 96], [fw + 44, chinY + 20]], 26);
    const inner = curve([[fw + 6, eyeY + 20], [fw + 12, top - 34], [-fw - 12, top - 34], [-fw - 6, eyeY + 20]], 26);
    pen.fill(pathOf([...outer, ...inner]), look.cover || '#b9a27e');
    pen.brush(outer, [2.2, 3, 2.2]);
    pen.brush(inner, [1.4, 2.4, 1.4]);
    if (M.detail) for (const sgn of [-1, 1]) pen.brush(curve([[sgn * (fw + 30), top - 10], [sgn * (fw + 40), eyeY], [sgn * (fw + 30), chinY]], 8), [0.3, 1.5, 0.3]);
  }
  headwear(pen, M, look);
  if (look.crown) {
    // a diadem: a band with three points and a jewel
    const y = top + 46;
    const gold = pen.mono ? '#ffffff' : '#f2c84a';
    const pts = [[-fw * 0.94, y + 16], [-fw * 0.9, y - 22], [-fw * 0.52, y - 10], [-fw * 0.3, y - 52], [-fw * 0.13, y - 22], [0, y - 92], [fw * 0.13, y - 22], [fw * 0.3, y - 52], [fw * 0.52, y - 10], [fw * 0.9, y - 22], [fw * 0.94, y + 16], [0, y - 2]];
    pen.paper(pathOf(pts), gold);
    pen.stroke(pathOf(pts), 2.6);
    const jewel = ellipse(0, y - 34, 10, 13);
    pen.ink(jewel, pen.mono ? INK : '#c0242a');
    pen.paper(ellipse(-3, y - 38, 3, 4));
  }
  return pal.kind === 'dark' && cut !== 'bald' && !covered && !pal.colour;
}
