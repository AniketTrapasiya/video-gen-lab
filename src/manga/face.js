// The anime head: an angular jaw and chin, large eyes under a heavy lash line, a small nose, and hair
// built from pointed locks. One painter serves the manga pages (black, white and screentone) and the
// animation (flat colour with cel shading), so a character looks the same in both.
import { clamp, lerp, rng } from '../film/draw.js';
import { hairBack, hairFront, hairShadow } from './hair.js';
import { INK, PAPER, Pen, curve, ellipse, pathOf, rounded } from './pen.js';

// w: width; jaw: how wide the face still is at the jaw corner; jawY: how far down from the eyes that corner
// sits; chin: half-width of the chin; len: length of the lower face; soft: 0 hard corners … 1 one smooth curve
const FACE_SHAPES = {
  oval: { w: 1, jaw: 0.74, jawY: 0.64, chin: 15, len: 1, soft: 0.5 },
  round: { w: 1.05, jaw: 0.84, jawY: 0.62, chin: 20, len: 0.93, soft: 0.9 },
  square: { w: 1.03, jaw: 0.9, jawY: 0.72, chin: 32, len: 1.02, soft: 0.12 },
  long: { w: 0.94, jaw: 0.7, jawY: 0.66, chin: 14, len: 1.1, soft: 0.42 },
  heart: { w: 1.02, jaw: 0.66, jawY: 0.58, chin: 7, len: 0.98, soft: 0.6 },
};
// w, h scale the eye; tilt raises (+) or lowers (-) the outer corner
const EYE_SHAPES = {
  normal: { w: 1, h: 1, tilt: 0.25 },
  round: { w: 0.94, h: 1.25, tilt: 0 },
  narrow: { w: 1.08, h: 0.66, tilt: 0.5 },
  sharp: { w: 1.08, h: 0.84, tilt: 1 },
  droopy: { w: 1, h: 0.94, tilt: -0.8 },
};

const shadeOf = ([r, g, b], k) => [r, g, b].map((v, i) => Math.round(clamp(v * (1 - k * (i === 0 ? 0.75 : 1)), 0, 255)));
const hexToRgb = (hex) => [1, 3, 5].map((i) => parseInt(String(hex).slice(i, i + 2), 16) || 0);
const mixRgb = (a, b, k) => a.map((v, i) => Math.round(lerp(v, b[i], k)));
const through = (a, mid, b) => [a, [2 * mid[0] - (a[0] + b[0]) / 2, 2 * mid[1] - (a[1] + b[1]) / 2], b];

/** Everything about the head that the painters share: sizes, landmarks and the turn of the face. */
function model(look, e, detail) {
  const age = look.age || (look.wrinkles ? 'elder' : (look.eyes || 1) >= 1.25 ? 'child' : 'adult');
  const child = age === 'child';
  const teen = age === 'teen';
  const female = Boolean(look.female);
  const shape = FACE_SHAPES[look.shape] || FACE_SHAPES.oval;
  const eyeShape = EYE_SHAPES[look.eyeShape] || EYE_SHAPES.normal;
  const t = clamp(e.turn, -1, 1);
  const at = Math.abs(t);
  const fw = (child ? 104 : female ? 99 : 106) * shape.w;
  const top = -152;
  const eyeY = child ? 10 : teen ? 2 : female ? -1 : -6;
  const chinY = eyeY + ((child ? 98 : teen ? 110 : female ? 114 : 126) - eyeY) * shape.len;
  const soft = clamp(shape.soft + (child ? 0.4 : female ? 0.18 : 0) + (teen ? 0.1 : 0));
  const far = (sgn) => at > 0.05 && Math.sign(t) === sgn;
  const side = (sgn) => fw * (far(sgn) ? 1 - 0.14 * at : 1 + 0.03 * at);
  const ew = (child ? 34 : female ? 33 : 31) * eyeShape.w;
  // an open eye's full height: the largest single difference between a man's face, a woman's and a child's
  const ehFull = ew * (child ? 1.5 : female ? 1.28 : teen ? 1.12 : 0.98) * eyeShape.h * (age === 'elder' ? 0.84 : 1);
  const noseY = eyeY + (chinY - eyeY) * (child ? 0.42 : 0.46);
  const mouthY = noseY + (chinY - noseY) * (child ? 0.42 : 0.4);
  const browGap = (child ? 20 : female ? 17 : 10) + (eyeShape.h < 0.8 ? 3 : 0);
  return {
    age,
    child,
    teen,
    female,
    elder: age === 'elder',
    shape,
    eyeShape,
    t,
    at,
    tx: t * 22,
    fw,
    top,
    eyeY,
    chinY,
    soft,
    far,
    side,
    wL: side(-1),
    wR: side(1),
    jawY: eyeY + (chinY - eyeY) * shape.jawY,
    jawK: shape.jaw * (female ? 0.93 : 1) * (child ? 1.05 : 1),
    chinW: shape.chin * (female ? 0.55 : child ? 0.75 : 1),
    chinX: t * 13,
    ew,
    ehFull,
    eyeX: (sgn) => sgn * 50 * (far(sgn) ? 1 - 0.14 * at : 1 + 0.02 * at) + t * 22,
    browY: eyeY - ehFull * 0.58 - browGap,
    noseY,
    mouthY,
    detail, // close enough for the small touches: shadows, creases, strands
    seed: look.seed ?? 7,
  };
}

/** How far the chin comes down as the mouth opens. */
const jawDrop = (M, e) => clamp(e.mouth) * (M.child ? 7 : M.female ? 10 : 14);

/** The outline of the face from temple to temple around the chin, and the skull above it. */
function faceOutline(M, drop = 0) {
  const { eyeY, chinX, chinW, soft, at, t, fw, jawK } = M;
  const chinY = M.chinY + drop;
  const jawY = M.jawY + drop * 0.5;
  const pts = [];
  const radii = [];
  const add = (p, r) => {
    pts.push(p);
    radii.push(r);
  };
  const sideOf = (sgn) => {
    const w = M.side(sgn);
    const far = M.far(sgn);
    const jaw = [sgn * fw * jawK * (far ? 1 - 0.22 * at : 1 + 0.08 * at) + t * 5, jawY];
    const chin = [chinX + sgn * chinW, chinY - (chinW > 12 ? 3 : 6)];
    const list = [];
    if (far && at > 0.3) {
      // three-quarter view: the far cheek dips at the eye socket and swells again at the cheekbone
      list.push([[sgn * w * 0.96, eyeY - 30], 0]);
      list.push([[sgn * w * (0.94 - at * 0.05), eyeY + 2], 26]);
      list.push([[sgn * w * 0.975, eyeY + 38], 30]);
    } else {
      list.push([[sgn * w, eyeY - 28], 0]);
      list.push([[sgn * w * 0.985, eyeY + 30], 44]);
    }
    list.push([jaw, lerp(22, 96, soft)]);
    list.push([chin, lerp(5, 26, soft)]);
    return list;
  };
  for (const [p, r] of sideOf(-1)) add(p, r);
  add([chinX, chinY], chinW < 12 ? 7 : 16);
  for (const [p, r] of sideOf(1).reverse()) add(p, r);
  radii[0] = radii[radii.length - 1] = 0;
  const jawLine = rounded(pts, radii);
  const [left, right] = [pts[0], pts[pts.length - 1]];
  const cp = left[1] + (M.top - left[1]) / 0.75;
  const skull = curve([right, [right[0] * 1.04, cp], [left[0] * 1.04, cp], left], 22);
  return { jawLine, skull, all: [...jawLine, ...skull.slice(1, -1)] };
}

function drawEars(pen, M, C) {
  for (const sgn of [-1, 1]) {
    if (M.far(sgn) && M.at > 0.22) continue; // hidden behind the turned head
    const near = M.at > 0.05 && !M.far(sgn);
    const w = M.side(sgn) - (near ? 10 * M.at : 0);
    const size = M.child ? 1.08 : 1;
    const y0 = M.eyeY - 10;
    const y1 = M.noseY - 2;
    const pts = rounded(
      [
        [sgn * (w - 8), y0 + 6],
        [sgn * (w + 9 * size), y0 - 12],
        [sgn * (w + 17 * size), y0 + 6],
        [sgn * (w + 11 * size), y0 + 30],
        [sgn * (w + 3 * size), y1 + 2],
        [sgn * (w - 9), y1 - 10],
      ],
      [0, 10, 12, 16, 8, 0],
    );
    pen.fill(pathOf(pts), C.skin);
    pen.brush(pts, [1.6, 2.6, 1.6]);
    // the fold inside the ear
    pen.brush(curve([[sgn * (w + 3), y0 + 4], [sgn * (w + 12), y0 + 10], [sgn * (w + 5), y1 - 14]], 8), [0.4, 1.5, 0.4]);
  }
}

function drawNeck(pen, M, C, body) {
  const { nw, nb } = body;
  const x = M.t * -3;
  const neck = pathOf([
    [x - nw, M.chinY - 40],
    [x + nw, M.chinY - 40],
    [x + nw * 1.14, nb + 14],
    [x - nw * 1.14, nb + 14],
  ]);
  pen.fill(neck, C.skin);
  // the chin's shadow falls across the throat
  pen.save();
  pen.clip(neck);
  const drop = M.child ? 34 : 52;
  pen.tone(
    pathOf([
      [x - nw * 1.3, M.jawY],
      [x + nw * 1.3, M.jawY],
      ...curve([[x + nw * 1.3, M.chinY + 2], [M.chinX * 0.8 + 4, M.chinY + drop], [x - nw * 1.3, M.chinY + 8]], 12),
    ]),
    pen.mono ? 0.3 : 0.34,
    C.wash,
  );
  pen.restore();
  for (const sgn of [-1, 1]) {
    pen.brush(
      [
        [x + sgn * nw, M.chinY - 30],
        [x + sgn * nw * 1.04, (M.chinY + nb) / 2],
        [x + sgn * nw * 1.14, nb + 10],
      ],
      [1.4, 2.4, 2],
    );
  }
  if (M.detail && !M.female && !M.child) {
    // a man's throat: one short line
    pen.brush(curve([[x + 5, M.chinY + 26], [x + 9, M.chinY + 36], [x + 4, M.chinY + 46]], 6), [0.4, 1.4, 0.4]);
  }
}

/** Shoulders and the top of the clothes. */
function drawTorso(pen, M, C, look, body) {
  const { nw, nb, sw, drop } = body;
  const outfit = look.outfit || {};
  const kind = outfit.kind || (M.female ? 'frock' : 'suit');
  const top = look.top || '#55607a';
  const accent = outfit.accent || '#b8402a';
  const shoulder = (sgn) => [
    [sgn * nw * 1.5, nb + 2],
    [sgn * sw * 0.84, nb + drop - 10],
    [sgn * sw, nb + drop + 30],
    [sgn * sw * 1.07, 470],
  ];
  const outline = rounded([...shoulder(-1).reverse(), ...shoulder(1)], [0, 30, 34, 16, 16, 34, 30, 0]);
  const torso = pathOf(outline);
  const bare = kind === 'suit' && outfit.bareArms; // a T-shirt
  pen.fill(torso, top);

  const skinPatch = (pts) => {
    pen.fill(pathOf(pts), C.skin);
    pen.brush(pts.slice(1, -1), [1.6, 2.4, 1.6]);
  };
  const line = (pts, w = [0.8, 2, 0.8]) => pen.brush(pts, w);

  if (outfit.armor) {
    // plate armour: a gorget round the neck, a ridge down the chest and a guard on each shoulder
    for (const sgn of [-1, 1]) {
      const guard = rounded(
        [[sgn * nw * 1.9, nb + 2], [sgn * sw * 0.9, nb + drop - 22], [sgn * sw * 1.12, nb + drop + 44], [sgn * sw * 0.72, nb + drop + 62], [sgn * nw * 2.2, nb + 40]],
        [10, 34, 26, 20, 14],
      );
      pen.fill(pathOf(guard), '#eeeeee');
      pen.stroke(pathOf(guard), 2.8);
      line(curve([[sgn * nw * 2.3, nb + 26], [sgn * sw * 0.74, nb + drop + 12], [sgn * sw * 1.06, nb + drop + 30]], 10));
      pen.brush([[sgn * sw * 0.5, nb + drop - 2], [sgn * sw * 0.78, nb + drop + 2]], [0.4, 3, 0.4], PAPER);
    }
    const gorget = pathOf(rounded([[-nw * 1.7, nb - 6], [nw * 1.7, nb - 6], [nw * 1.3, nb + 34], [0, nb + 52], [-nw * 1.3, nb + 34]], [6, 6, 10, 10, 10]));
    pen.fill(gorget, '#e8e8ec');
    pen.stroke(gorget, 2.6);
    line([[0, nb + 52], [0, 470]], [2.4, 2, 1.6]);
    line(curve([[-sw * 0.5, nb + 120], [0, nb + 150], [sw * 0.5, nb + 120]], 12));
  } else if (kind === 'suit' && outfit.hood) {
    // a hoodie: the hood lies round the neck, with two drawstrings
    const roll = pathOf(rounded([[-nw * 2.5, nb - 16], [0, nb - 30], [nw * 2.5, nb - 16], [nw * 2.1, nb + 34], [0, nb + 56], [-nw * 2.1, nb + 34]], [20, 30, 20, 26, 30, 26]));
    pen.fill(roll, top);
    pen.stroke(roll, 2.6);
    skinPatch(curve([[-nw * 1.25, nb - 12], [0, nb + 44], [nw * 1.25, nb - 12]], 12));
    for (const sgn of [-1, 1]) {
      line([[sgn * 16, nb + 40], [sgn * 20, nb + 120]], [1.6, 1.6, 1.6]);
      pen.ink(ellipse(sgn * 20, nb + 124, 3.2, 6));
    }
  } else if (bare) {
    skinPatch(curve([[-nw * 1.6, nb], [0, nb + 54], [nw * 1.6, nb]], 14));
    line(curve([[-nw * 1.9, nb + 6], [0, nb + 70], [nw * 1.9, nb + 6]], 14), [0.6, 1.5, 0.6]);
    if (M.detail) for (const sgn of [-1, 1]) line(curve([[sgn * nw * 0.5, nb + 22], [sgn * nw * 1.4, nb + 14], [sgn * nw * 2.3, nb + 22]], 8), [0.4, 1.3, 0.4]);
  } else if (kind === 'suit') {
    // jacket, shirt collar and (for a uniform) a tie
    const shirt = [[-nw * 1.35, nb - 6], [nw * 1.35, nb - 6], [0, nb + 130]];
    pen.paper(pathOf(shirt));
    for (const sgn of [-1, 1]) {
      const wing = [[sgn * nw * 1.3, nb - 16], [sgn * 5, nb + 30], [sgn * nw * 0.9, nb + 56], [sgn * nw * 1.75, nb + 12]];
      pen.paper(pathOf(wing));
      pen.stroke(pathOf(wing), 2.2);
      // lapel
      line([[sgn * nw * 1.7, nb + 8], [sgn * nw * 2.2, nb + 96], [0, nb + 132]], [2.2, 2.2, 2.2]);
      line([[sgn * nw * 2.2, nb + 96], [sgn * nw * 1.5, nb + 84]], [1.8, 1.4, 0.6]);
    }
    if (outfit.tie) {
      pen.fill(pathOf([[-9, nb + 30], [9, nb + 30], [6, nb + 48], [-6, nb + 48]]), accent);
      pen.fill(pathOf([[-6, nb + 48], [6, nb + 48], [13, nb + 122], [0, nb + 134], [-13, nb + 122]]), accent);
      pen.stroke(pathOf([[-9, nb + 30], [9, nb + 30], [6, nb + 48], [13, nb + 122], [0, nb + 134], [-13, nb + 122], [-6, nb + 48]]), 1.8);
    } else {
      line([[0, nb + 34], [0, nb + 126]], [1, 1.4, 1]);
    }
  } else if (kind === 'sari' || kind === 'frock') {
    skinPatch(curve([[-nw * 2.1, nb + 2], [0, nb + 66], [nw * 2.1, nb + 2]], 14));
    if (M.detail) for (const sgn of [-1, 1]) line(curve([[sgn * nw * 0.45, nb + 24], [sgn * nw * 1.3, nb + 16], [sgn * nw * 2.0, nb + 22]], 8), [0.4, 1.3, 0.4]);
    if (kind === 'sari') {
      // the drape crosses the chest from one shoulder
      const fall = [[-sw * 0.9, nb + drop - 6], [-nw * 1.2, nb + 8], [sw * 0.5, 470], [-sw * 0.2, 470]];
      pen.fill(pathOf(fall), look.cover || outfit.bottom || top);
      pen.stroke(pathOf(fall), 2.2);
      for (const k of [0.3, 0.55, 0.8]) line([[lerp(-sw * 0.9, -nw * 1.2, k), lerp(nb + drop - 6, nb + 8, k)], [lerp(-sw * 0.2, sw * 0.5, k), 470]], [0.5, 1.4, 0.8]);
    } else {
      for (const sgn of [-1, 1]) {
        const collar = pathOf(rounded([[sgn * nw * 2.1, nb + 2], [sgn * nw * 2.9, nb + 40], [sgn * nw * 1.3, nb + 70], [sgn * 4, nb + 62]], [0, 16, 16, 0]));
        pen.paper(collar);
        pen.stroke(collar, 2);
      }
    }
  } else {
    // kurta, robe, dhoti, cloak: a band collar, or a wrapped front
    if (kind === 'robe' || outfit.cape) {
      line([[-nw * 1.5, nb - 4], [nw * 0.5, nb + 150]], [2.4, 2.4, 1.6]);
      line([[nw * 1.5, nb - 4], [-4, nb + 78]], [2.4, 2.2, 1.4]);
      skinPatch([[-nw * 1.3, nb - 6], [-nw * 1.2, nb - 4], [0, nb + 50], [nw * 1.2, nb - 4], [nw * 1.3, nb - 6]]);
    } else {
      const band = pathOf([[-nw * 1.3, nb - 22], [-3, nb - 8], [-3, nb + 16], [-nw * 1.6, nb + 8]]);
      const band2 = pathOf([[nw * 1.3, nb - 22], [3, nb - 8], [3, nb + 16], [nw * 1.6, nb + 8]]);
      for (const b of [band, band2]) {
        pen.fill(b, top);
        pen.stroke(b, 2.2);
      }
      line([[0, nb + 16], [0, nb + 140]], [1.8, 1.6, 1]);
      for (const y of [44, 78, 112]) pen.ink(ellipse(7, nb + y, 3.4));
    }
  }
  if (outfit.cape) {
    // a clasp where the cloak closes
    const clasp = ellipse(0, nb + 14, 11);
    pen.paper(clasp);
    pen.stroke(clasp, 2.4);
  }
  // the outline of the shoulders, heaviest where they turn down into the arms
  pen.brush(outline.slice(0, Math.ceil(outline.length / 2)), [2.2, 3.6, 2.2]);
  pen.brush(outline.slice(Math.floor(outline.length / 2)), [2.2, 3.6, 2.2]);
  if (M.detail) {
    // folds pulled from the armpits
    for (const sgn of [-1, 1]) {
      line(curve([[sgn * sw * 0.74, nb + drop + 70], [sgn * sw * 0.62, nb + drop + 110], [sgn * sw * 0.66, 470]], 8), [0.4, 1.6, 0.6]);
    }
  }
}

function drawEye(pen, M, C, sgn, e, look) {
  const far = M.far(sgn);
  const ew = M.ew * (far ? 1 - 0.24 * M.at : 1);
  const x = M.eyeX(sgn);
  const y = M.eyeY;
  const sh = M.eyeShape;
  const anger = clamp(e.brow, 0, 1);
  const sorrow = clamp(-e.brow, 0, 1);
  const open = e.open;
  const lash = (M.female ? 7.4 : M.child ? 6.2 : 5.2) + anger * 1.2;

  if (open < 0.22) {
    // closed: an upward arc is a smile, a downward one is sleep or sorrow
    if (e.smile > 0.35) {
      pen.brush(curve([[x - sgn * ew * 0.95, y + 6], [x, y - M.ehFull * 0.62], [x + sgn * ew, y + 6]], 14), [1.6, lash, 2.6]);
    } else {
      const arc = curve([[x - sgn * ew * 0.95, y - 1], [x, y + 11], [x + sgn * ew, y - 3]], 14);
      pen.brush(arc, [1.6, lash * 0.9, 3]);
      if (M.female || M.child) {
        for (const i of [10, 12]) pen.brush([arc[i], [arc[i][0] + sgn * 6, arc[i][1] + 7]], [2, 1.2, 0.3]);
      }
    }
    return;
  }

  const eh = M.ehFull * Math.min(open, 1.12);
  const hu = eh * 0.58;
  const hd = eh * 0.42;
  const inner = [x - sgn * ew, y + 3 + sh.tilt * 2.5 + anger * 3];
  const outer = [x + sgn * ew * (1 + 0.05 * Math.max(0, sh.tilt)), y + 1 - sh.tilt * 7 + sorrow * 5 - anger * 2];
  // anger presses the inner half of the lid down; sorrow lets the outer half fall
  const upper = curve(
    [inner, [x - sgn * ew * 0.58, y - hu * (1.34 - anger * 0.8)], [x + sgn * ew * 0.42, y - hu * (1.36 - sorrow * 0.65)], outer],
    18,
  );
  const lower = curve([outer, [x + sgn * ew * 0.62, y + hd * 1.28], [x - sgn * ew * 0.42, y + hd * 1.22], inner], 14);
  const opening = pathOf([...upper, ...lower.slice(1, -1)]);
  pen.paper(opening, pen.mono ? PAPER : '#fbf8f2');

  // the iris: tall, cut off by the upper lid, with a light crescent below and a highlight above
  const shock = clamp((open - 1.15) / 0.3);
  const rx = ew * (M.child ? 0.56 : M.female ? 0.52 : 0.47) * (1 - 0.3 * shock) * (far ? 0.92 : 1);
  const ry = Math.min(eh * 0.6, rx * 1.34) * (1 - 0.2 * shock);
  const gx = x + e.gaze[0] * ew * 0.3 + (far ? -sgn * 1.5 : 0);
  const gy = lerp(y - hu + ry * 0.8, y, shock) + e.gaze[1] * eh * 0.2;
  pen.save();
  pen.clip(opening);
  if (pen.mono) {
    pen.ink(ellipse(gx, gy, rx, ry));
    if (rx * pen.unit > 9) {
      // room for detail: a pale lower half with the pupil standing in it
      const lowerHalf = ellipse(gx, gy + ry * 0.42, rx * 0.74, ry * 0.5);
      pen.paper(lowerHalf);
      pen.tone(lowerHalf, 0.22);
      pen.ink(ellipse(gx, gy + ry * 0.1, rx * 0.34, ry * 0.38));
    }
  } else if (pen.rich) {
    richIris(pen, hexToRgb(look.iris || '#5a3418'), gx, gy, rx, ry);
    // the lid's shadow across the top of the eye, in two steps
    for (const [depth, level] of [[0.62, 0.22], [0.34, 0.26]]) {
      pen.tone(pathOf([...upper, ...upper.map(([px, py]) => [px, py + hu * depth]).reverse()]), level, '28,14,48');
    }
  } else {
    const iris = hexToRgb(look.iris || '#5a3418');
    pen.ink(ellipse(gx, gy, rx, ry), mixRgb(iris, [8, 6, 10], 0.72));
    pen.ink(ellipse(gx, gy + ry * 0.04, rx * 0.86, ry * 0.9), iris);
    pen.ink(ellipse(gx, gy + ry * 0.46, rx * 0.66, ry * 0.42), mixRgb(iris, [255, 236, 200], 0.42));
    pen.ink(ellipse(gx, gy + ry * 0.04, rx * 0.4, ry * 0.44), [14, 9, 10]);
    // the lid's shadow across the top of the eye
    pen.tone(pathOf([...upper, ...upper.map(([px, py]) => [px, py + hu * 0.5]).reverse()]), 0.3, '20,10,30');
  }
  if (shock < 0.6) {
    pen.paper(ellipse(gx - rx * 0.36, gy - ry * 0.4, rx * 0.38, ry * 0.3, -0.5));
    pen.paper(ellipse(gx + rx * 0.42, gy + ry * 0.46, rx * 0.16));
  } else {
    pen.paper(ellipse(gx - rx * 0.3, gy - ry * 0.3, rx * 0.3));
  }
  if (pen.rich && shock < 0.6) {
    // a four-pointed sparkle beside the main highlight
    const [sx, sy, r] = [gx + rx * 0.16, gy - ry * 0.12, rx * 0.2];
    pen.paper(pathOf([[sx - r, sy], [sx - r * 0.2, sy - r * 0.2], [sx, sy - r], [sx + r * 0.2, sy - r * 0.2], [sx + r, sy], [sx + r * 0.2, sy + r * 0.2], [sx, sy + r], [sx - r * 0.2, sy + r * 0.2]]));
  }
  pen.restore();

  // the upper lash line swells toward the outer corner
  const swell = (u) => lerp(1.4, lash, clamp(u / 0.5) ** 0.8);
  pen.brush(upper, swell);
  if (M.female || sh.tilt > 0.7) {
    pen.brush([outer, [outer[0] + sgn * 6, outer[1] - 2.5], [outer[0] + sgn * 12, outer[1] - 7]], [lash, lash * 0.5, 0.4]);
  }
  if (M.female && M.detail) {
    for (const i of [13, 15]) pen.brush([upper[i], [upper[i][0] + sgn * 7, upper[i][1] - 8]], [2.4, 1.2, 0.3]);
  }
  pen.brush(lower.slice(1, 6), [0.6, 1.7, 0.4]);
  if (pen.rich) {
    // separate lashes: two flicking up at the outer corner, two short ones below
    for (const [i, len] of [[14, 11], [16, 8]]) pen.brush([upper[i], [upper[i][0] + sgn * len * 0.8, upper[i][1] - len]], [3.2, 1.6, 0.3]);
    for (const i of [2, 4]) pen.brush([lower[i], [lower[i][0] + sgn * 3.5, lower[i][1] + 5]], [1.8, 1, 0.3]);
  }
  if (!M.child && eh > 13) {
    // the fold of the eyelid
    const lift = hu * 0.3 + 3;
    pen.brush(upper.slice(4, 15).map(([px, py]) => [px, py - lift]), [0.3, 1.4, 0.3]);
  }
  if (look.wrinkles || e.name === 'tired') {
    pen.brush(curve([[x - sgn * ew * 0.6, y + hd + 7], [x, y + hd + 11], [x + sgn * ew * 0.7, y + hd + 6]], 8), [0.3, 1.3, 0.3]);
  }
}

/** An iris with depth: dark above and light below, fine rays, a rim, a deep pupil and light pooled underneath. */
function richIris(pen, iris, gx, gy, rx, ry) {
  const css = (c) => `rgb(${c.join(',')})`;
  const grade = pen.ctx.createLinearGradient(gx, gy - ry, gx, gy + ry);
  grade.addColorStop(0, css(mixRgb(iris, [6, 4, 14], 0.72)));
  grade.addColorStop(0.52, css(iris));
  grade.addColorStop(1, css(mixRgb(iris, [255, 244, 220], 0.55)));
  pen.ink(ellipse(gx, gy, rx, ry), grade);
  for (let i = 0; i <= 10; i++) {
    const a = Math.PI * (0.08 + i * 0.084);
    const at = (k) => [gx + Math.cos(a) * rx * k, gy + Math.sin(a) * ry * k];
    pen.brush([at(0.48), at(i % 2 ? 0.74 : 0.86)], [0.3, 1.5, 0.3], css(mixRgb(iris, [255, 250, 230], 0.7)));
  }
  pen.stroke(ellipse(gx, gy, rx * 0.97, ry * 0.97), 2.4, css(mixRgb(iris, [4, 2, 10], 0.8)));
  pen.ink(ellipse(gx, gy - ry * 0.02, rx * 0.4, ry * 0.44), [12, 8, 16]);
  pen.brush(curve([[gx - rx * 0.62, gy + ry * 0.42], [gx, gy + ry * 1.02], [gx + rx * 0.62, gy + ry * 0.42]], 12), [0.3, ry * 0.18, 0.3], css(mixRgb(iris, [255, 255, 255], 0.74)));
}

function drawBrow(pen, M, sgn, e, look, underlay) {
  const far = M.far(sgn);
  const ew = M.ew * (far ? 1 - 0.24 * M.at : 1);
  const x = M.eyeX(sgn);
  const anger = clamp(e.brow, 0, 1);
  const bw = (M.female ? 5 : M.child ? 4.6 : 8.2) * (look.brows === 'thick' ? 1.45 : look.brows === 'thin' ? 0.62 : 1);
  const y = M.browY - e.raise * 13 + anger * 5;
  const inner = [x - sgn * ew * 0.92, y + e.brow * 12 + 1];
  const mid = [x + sgn * ew * 0.2, y - 5 - (M.female ? 3 : 0) + e.brow * 2];
  const outer = [x + sgn * ew * 1.22, y + 4 - e.brow * 7];
  const pts = curve(through(inner, mid, outer), 14);
  const width = (u) => bw * (u < 0.12 ? lerp(0.62, 1, u / 0.12) : lerp(1, 0.14, ((u - 0.12) / 0.88) ** 1.3)) * (M.female ? 0.8 : 1);
  if (underlay) pen.brush(pts, (u) => width(u) + 2.6, PAPER); // so a brow still reads over black hair
  pen.brush(pts, width, look.wrinkles && !pen.mono ? '#a8a29a' : INK);
}

function drawNose(pen, M, C) {
  const { t, at, tx, noseY, eyeY } = M;
  const dir = at > 0.08 ? Math.sign(t) : 1; // which way the tip points; from the front it is drawn on the shadow side
  const nx = tx * 1.35 + t * 6;
  const tip = [nx + dir * (4 + at * 9), noseY];
  if (M.child) {
    pen.brush([[tip[0] - dir * 3, noseY - 5], tip], [0.5, 1.8, 1.2]);
    return;
  }
  const start = [tx * 1.15 + dir * (5 + at * 5), lerp(noseY - 22, eyeY + 12, clamp(at * 1.3 + (M.female ? 0 : 0.2)))];
  pen.brush(curve([start, [start[0] + dir * 1.5, (start[1] + noseY) / 2], tip], 10), [0.3, 1.5, 2.2]);
  pen.brush(curve([tip, [tip[0] - dir, noseY + 6], [nx - dir * 5, noseY + 5.5]], 8), [2.2, 1.6, 0.4]);
  if (at < 0.5 && !M.female) pen.brush([[nx - dir * 14, noseY + 2], [nx - dir * 9, noseY + 5]], [0.4, 1.3, 0.4]);
  if (M.detail && !M.female && !pen.flat) {
    // the side of the nose away from the light
    pen.tone(pathOf([start, [tip[0] + dir * 8, noseY - 5], [tip[0] + dir * 1, noseY + 4]]), pen.mono ? 0.2 : 0.22, C.wash);
  }
}

function drawMouth(pen, M, C, e) {
  const mx = M.tx * 1.3;
  const y = M.mouthY;
  const mw = (M.child ? 19 : M.female ? 22 : 27) + e.smile * 6;
  const gap = e.mouth;
  const anger = clamp(e.brow, 0, 1);
  const smug = e.name === 'smug';
  const cornerL = smug ? 3 : -e.smile * 9;
  const cornerR = smug ? -11 : -e.smile * 9;
  const L = [mx - mw, y + cornerL];
  const R = [mx + mw, y + cornerR];

  if (gap < 0.12) {
    if (e.name === 'afraid') {
      // a wavering line
      const pts = [];
      for (let i = 0; i <= 16; i++) pts.push([mx - mw + (i / 16) * mw * 2, y + Math.sin(i * 1.5) * 3.2]);
      pen.brush(pts, [0.8, 2.2, 0.8]);
      return;
    }
    pen.brush(curve(through(L, [mx, y + 2 + e.smile * 6], R), 14), [1, 3.4, 1]);
    // the corners, and the shadow under the lower lip
    if (Math.abs(e.smile) > 0.3 && !smug) {
      for (const [p, sgn] of [[L, -1], [R, 1]]) pen.brush([[p[0] - sgn * 1, p[1] - 3], [p[0] + sgn * 2, p[1] + 3]], [0.4, 1.4, 0.4]);
    }
    if (!M.child) pen.brush(curve([[mx - 9, y + 13], [mx, y + 16], [mx + 9, y + 13]], 6), [0.3, M.female ? 1.8 : 1.3, 0.3]);
    return;
  }

  // open: the shape says what kind of voice it is
  let pts;
  let teethTop = false;
  let teethBottom = false;
  const shouting = anger > 0.5 || e.name === 'shouting';
  // however wide it opens, the mouth stays inside the (dropped) jaw
  const room = M.chinY + jawDrop(M, e) - 12 - y;
  const reach = shouting ? 0.94 : e.smile > 0.45 ? 1.13 : 0.98; // how far each shape hangs below the lips, per h
  const h = Math.min(8 + gap * (M.child ? 22 : 30), room / reach);
  if (shouting) {
    // a shout: wide at the top, square, both rows of teeth
    const w = mw * (1.05 + gap * 0.3);
    pts = [
      ...curve([[mx - w, y - 1], [mx, y - 9], [mx + w, y - 1]], 10),
      ...curve([[mx + w, y - 1], [mx + w * 0.74, y + h * 1.25], [mx - w * 0.74, y + h * 1.25], [mx - w, y - 1]], 14).slice(1, -1),
    ];
    teethTop = true;
    teethBottom = gap > 0.6;
  } else if (e.smile > 0.45) {
    // a laugh: flat on top, a deep curve below
    pts = [...curve([L, [mx, y + 4], R], 10), ...curve([R, [mx + mw * 0.8, y + h * 1.5], [mx - mw * 0.8, y + h * 1.5], L], 14).slice(1, -1)];
    teethTop = true;
  } else if (e.raise > 0.5) {
    // surprise: a small round O
    const o = ellipse(mx, y + 5, 7 + gap * 5, 6 + gap * 10);
    pen.ink(o, pen.mono ? INK : '#4a1a1c');
    pen.stroke(o, 2.2);
    return;
  } else {
    const w = mw * 0.8;
    pts = [
      ...curve([[mx - w, y + cornerL * 0.5], [mx, y - 4], [mx + w, y + cornerR * 0.5]], 10),
      ...curve([[mx + w, y + cornerR * 0.5], [mx + w * 0.7, y + h * 1.3], [mx - w * 0.7, y + h * 1.3], [mx - w, y + cornerL * 0.5]], 12).slice(1, -1),
    ];
    teethTop = gap > 0.5;
  }
  const mouth = pathOf(pts);
  pen.ink(mouth, pen.mono ? INK : '#4a1a1c');
  pen.save();
  pen.clip(mouth);
  const ys = pts.map((p) => p[1]);
  const [y0, y1] = [Math.min(...ys), Math.max(...ys)];
  // the tongue, then the teeth over it
  const tongue = ellipse(mx + 2, y1 + 3, mw * 0.6, (y1 - y0) * 0.4);
  if (y1 - y0 > 16) {
    pen.paper(tongue, pen.mono ? PAPER : '#d8716c');
    pen.stroke(tongue, 1.6);
  }
  if (teethTop) pen.paper(pathOf([[mx - mw * 1.5, y0 - 8], [mx + mw * 1.5, y0 - 8], [mx + mw * 1.5, y0 + (y1 - y0) * 0.2 + 5], [mx - mw * 1.5, y0 + (y1 - y0) * 0.2 + 5]]));
  if (teethBottom) pen.paper(pathOf([[mx - mw, y1 - (y1 - y0) * 0.2], [mx + mw, y1 - (y1 - y0) * 0.2], [mx + mw, y1 + 2], [mx - mw, y1 + 2]]));
  pen.restore();
  pen.stroke(mouth, 2.4);
}

/** Lines that only some faces have: age, a blush, tears. Faces are always clean: no beard or moustache. */
function drawSkinMarks(pen, M, C, e, look) {
  const { tx, eyeY, noseY, mouthY } = M;
  if (look.wrinkles) {
    for (const sgn of [-1, 1]) {
      const x = M.eyeX(sgn);
      // crow's feet, the fold from nose to mouth, a hollow cheek
      pen.brush([[x + sgn * M.ew * 1.25, eyeY + 2], [x + sgn * M.ew * 1.6, eyeY - 3]], [0.4, 1.3, 0.3]);
      pen.brush([[x + sgn * M.ew * 1.25, eyeY + 7], [x + sgn * M.ew * 1.6, eyeY + 10]], [0.4, 1.3, 0.3]);
      pen.brush(curve([[tx * 1.3 + sgn * 20, noseY - 2], [tx * 1.3 + sgn * 34, noseY + 16], [tx * 1.3 + sgn * 34, mouthY + 6]], 8), [0.4, 1.6, 0.4]);
      pen.brush(curve([[sgn * M.side(sgn) * 0.78, eyeY + 34], [sgn * M.side(sgn) * 0.7, eyeY + 56], [sgn * M.side(sgn) * 0.62, eyeY + 70]], 6), [0.3, 1.3, 0.3]);
    }
    for (const [dy, w] of [[0, 46], [-13, 36]]) {
      pen.brush(curve([[tx - w, M.browY - 26 + dy], [tx, M.browY - 31 + dy], [tx + w, M.browY - 26 + dy]], 10), [0.3, 1.3, 0.3]);
    }
  }
  const blush = e.name === 'happy' || e.name === 'laughing' ? (M.female || M.child ? 1 : 0) : e.blush || 0;
  if (blush > 0) {
    for (const sgn of [-1, 1]) {
      const bx = M.eyeX(sgn) + sgn * 8;
      const by = eyeY + M.ehFull * 0.42 + 20;
      if (!pen.mono) pen.tone(ellipse(bx, by, 22, 11), 0.28, '225,90,90');
      for (let i = -1; i <= 1; i++) pen.brush([[bx + i * 8 - 3, by + 6], [bx + i * 8 + 4, by - 6]], [0.4, 1.4, 0.4]);
    }
  }
  if (e.tear > 0.02) {
    for (const sgn of [-1, 1]) {
      const x = M.eyeX(sgn) + sgn * 4;
      const y0 = eyeY + M.ehFull * 0.4;
      const y1 = y0 + 8 + e.tear * 62;
      const stream = pathOf([[x - 3, y0], [x + 3, y0], [x + 4.5, y1], [x - 4.5, y1]]);
      pen.paper(stream, pen.mono ? PAPER : '#dcefff');
      pen.brush([[x - 3, y0], [x - 4.5, y1]], [0.6, 1.3, 1.3]);
      pen.brush([[x + 3, y0], [x + 4.5, y1]], [0.6, 1.3, 1.3]);
      const drop = ellipse(x, y1 + 5, 6.5, 8.5);
      pen.paper(drop, pen.mono ? PAPER : '#dcefff');
      pen.stroke(drop, 1.6);
    }
  }
}

function drawFeatures(pen, M, C, look) {
  const marks = look.marks || [];
  const { tx, eyeY } = M;
  if (marks.includes('freckles')) {
    for (const sgn of [-1, 1]) {
      for (const [dx, dy] of [[0, 0], [11, 5], [-10, 6], [3, 13], [-4, -7]]) {
        pen.ink(ellipse(M.eyeX(sgn) + sgn * 6 + dx, eyeY + M.ehFull * 0.42 + 22 + dy, 1.4));
      }
    }
  }
  if (marks.includes('mole')) pen.ink(ellipse(tx * 1.3 + 36, M.mouthY + 12, 3));
  if (marks.includes('scar')) {
    const x = M.eyeX(-1) - 6;
    pen.brush([[x - 8, M.browY - 16], [x + 2, eyeY], [x + 10, eyeY + 46]], [0.8, 2.6, 0.8]);
    for (const k of [0.2, 0.45, 0.72]) {
      const sx = lerp(x - 8, x + 10, k);
      const sy = lerp(M.browY - 16, eyeY + 46, k);
      pen.brush([[sx - 8, sy + 2], [sx + 8, sy - 2]], [0.5, 1.8, 0.5]);
    }
  }
  if (marks.includes('glasses')) {
    for (const sgn of [-1, 1]) {
      const x = M.eyeX(sgn);
      const w = M.ew * 1.42 * (M.far(sgn) ? 1 - 0.2 * M.at : 1);
      const h = Math.max(22, M.ehFull * 0.86);
      const lens = pathOf(rounded([[x - w, eyeY - h], [x + w, eyeY - h], [x + w * 0.92, eyeY + h], [x - w * 0.92, eyeY + h]], [12, 12, 14, 14]));
      if (!pen.mono) pen.tone(lens, 0.12, '255,255,255');
      pen.stroke(lens, 3.4);
      // light glancing off the lens
      pen.brush([[x - w * 0.5, eyeY + h * 0.5], [x - w * 0.1, eyeY - h * 0.6]], [0.4, 2.2, 0.4], PAPER);
      pen.brush([[x + sgn * w, eyeY - 4], [sgn * (M.side(sgn) + 2), eyeY - 10]], [3, 2.6, 2.2]);
    }
    pen.brush(curve([[M.eyeX(-1) + M.ew * 1.42, eyeY - 4], [tx, eyeY - 12], [M.eyeX(1) - M.ew * 1.42, eyeY - 4]], 8), [3, 2.6, 3]);
  }
  if (marks.includes('earrings')) {
    for (const sgn of [-1, 1]) {
      if (M.far(sgn) && M.at > 0.22) continue;
      const ring = ellipse(sgn * (M.side(sgn) + 8), M.noseY + 10, 7.5, 9);
      pen.paper(ring, pen.mono ? PAPER : '#f0c95a');
      pen.stroke(ring, 2.2);
    }
  }
  if (look.bindi) pen.ink(ellipse(tx, M.browY - 6, 5.2), pen.mono ? INK : look.bindi);
}

/** The whole head and shoulders, in the pen's current coordinates. */
function paint(pen, M, C, look, e, phase) {
  const body = {
    nw: M.child ? 25 : M.female ? 30 : 40,
    nb: M.chinY + (M.child ? 40 : M.female ? 58 : 60),
    sw: M.child ? 150 : M.female ? 182 : 222,
    drop: M.child ? 34 : M.female ? 44 : 40,
  };
  const outline = faceOutline(M, jawDrop(M, e));
  const face = pathOf(outline.all);

  // a head set on a full figure is drawn in two passes: the hair behind the body, then the rest over it
  if (phase !== 'front') hairBack(pen, M, C, look, body);
  if (phase === 'back') return;
  if (!look.headOnly) {
    drawNeck(pen, M, C, body);
    drawTorso(pen, M, C, look, body);
  }
  drawEars(pen, M, C);
  pen.fill(face, C.skin);

  if (!pen.mono && !pen.flat) {
    // cel shading: the side of the face away from the light
    pen.save();
    pen.clip(face);
    const edge = outline.jawLine.filter(([px]) => px > M.tx);
    pen.tone(pathOf([...edge, ...edge.map(([px, py]) => [px - 20 - (py - M.eyeY) * 0.06, py - 6]).reverse()]), 0.24, C.wash);
    pen.restore();
  }
  if (M.detail && !pen.flat) {
    // the fringe throws a shadow on the forehead
    pen.save();
    pen.clip(face);
    hairShadow(pen, M, C, look);
    pen.restore();
  }
  drawSkinMarks(pen, M, C, e, look);
  // the jaw is drawn heaviest under the chin and on the shadow side
  pen.brush(outline.jawLine, (u) => 1.6 + 2.2 * Math.sin(Math.PI * u) ** 0.7 + (u > 0.5 ? 0.6 : 0));
  if (look.style === 'bald' || look.cut === 'bald') pen.brush(outline.skull, [1.8, 2.6, 1.8]);

  for (const sgn of [-1, 1]) drawEye(pen, M, C, sgn, e, look);
  drawNose(pen, M, C);
  drawMouth(pen, M, C, e);
  if (pen.rich) {
    for (const sgn of [-1, 1]) {
      const bx = M.eyeX(sgn) + sgn * 10;
      const by = M.eyeY + M.ehFull * 0.42 + 19;
      const warm = pen.ctx.createRadialGradient(bx, by, 0, bx, by, 26);
      warm.addColorStop(0, 'rgba(232,84,96,0.26)');
      warm.addColorStop(1, 'rgba(232,84,96,0)');
      pen.paper(ellipse(bx, by, 26, 15), warm);
    }
    if (M.female && e.mouth < 0.12) pen.tone(ellipse(M.tx * 1.3, M.mouthY + 7, 13, 4.6), 0.34, '206,72,92');
  }
  const overHair = hairFront(pen, M, C, look);
  for (const sgn of [-1, 1]) drawBrow(pen, M, sgn, e, look, overHair);
  if (clamp(e.brow, 0, 1) > 0.6) {
    // the knot between angry brows
    for (const sgn of [-1, 1]) pen.brush([[M.tx + sgn * 6, M.browY + 4], [M.tx + sgn * 8, M.browY + 20]], [0.4, 1.6, 0.4]);
  }
  drawFeatures(pen, M, C, look);
  if (e.name === 'afraid' || e.name === 'tired') {
    // dread or exhaustion: short lines under the eyes
    const r = rng(M.seed + 3);
    for (const sgn of [-1, 1]) {
      const y0 = M.eyeY + M.ehFull * 0.42 * Math.min(e.open, 1.2) + 6;
      for (let i = -2; i <= 2; i++) {
        const gx = M.eyeX(sgn) + i * 7 + sgn * 3;
        pen.brush([[gx, y0], [gx - 1, y0 + 12 + r() * 9]], [0.3, 1.2, 0.2]);
      }
    }
  }
}

/**
 * Head and shoulders, centred on (cx, cy); at scale 1 the head is about 280 px tall.
 * @param {object} look skin [r, g, b], hair '#rrggbb', style/cut (hairstyle), shape, eyeShape, brows, female, age,
 *   marks [], headwear, top (clothes colour), outfit {kind, tie, hood, armor, bareArms, accent}, seed
 * @param {object} expr gaze [x, y], open (eyes, 1 = normal), brow (-1 sad … +1 angry), raise 0..1, mouth 0..1,
 *   smile -1..1, tear 0..1, turn (-1 left … 1 right), name (the expression's name, for its extra marks)
 * @param {object} [options] mono: black and white with screentone (default) or flat colour;
 *   flat: colour without shading or hair shine, lines only (the look of a hand-drawn animatic);
 *   rich: colour with layered irises, shaded hair locks, a shine ring and lips, for close-ups;
 *   shadow: draw only a dark shape with burning eyes; headOnly: no neck or shoulders;
 *   phase: 'back' (only the hair behind the head) or 'front' (everything else), for a head on a full figure
 */
export function animeHead(ctx, cx, cy, s, look, expr = {}, options = {}) {
  const e = { gaze: [0, 0], open: 1, brow: 0, raise: 0, mouth: 0, smile: 0, tear: 0, turn: 0, ...expr };
  e.open = clamp(e.open, 0.04, 1.5);
  const mono = options.mono !== false;
  const pen = new Pen(ctx, { mono });
  pen.flat = options.flat === true;
  pen.rich = options.rich === true && !mono; // extra layers for close colour shots
  const skin = Array.isArray(look.skin) ? look.skin : hexToRgb(look.skin || '#c8926a');
  const C = {
    skin: mono ? [255, 255, 255] : skin,
    shade: shadeOf(skin, 0.2),
    wash: mono ? '0,0,0' : shadeOf(skin, 0.62).join(','),
  };
  const who = options.headOnly ? { ...look, headOnly: true } : look;

  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(s, s);
  ctx.rotate((e.tilt || 0) + e.turn * 0.02);
  const M = model(who, e, pen.unit >= (options.detail ?? 0.95));
  if (options.shadow) {
    // a figure of darkness: one flat shape, and two eyes that burn through it
    pen.sil = mono ? INK : '#0c0a12';
    paint(pen, M, C, who, e, options.phase);
    pen.sil = null;
    // the burning eyes belong to the front pass only
    for (const sgn of options.phase === 'back' ? [] : [-1, 1]) {
      const x = M.eyeX(sgn);
      const slit = pathOf([[x - sgn * M.ew, M.eyeY + 5], [x + sgn * M.ew * 1.1, M.eyeY - 9], [x + sgn * M.ew * 0.7, M.eyeY + 7]]);
      pen.paper(slit, mono ? PAPER : '#ff3a2a');
    }
  } else {
    if (mono && options.halo !== false) {
      // a white edge keeps the figure clear of whatever tone lies behind it
      pen.halo = true;
      paint(pen, M, C, who, e, options.phase);
      pen.halo = false;
    }
    paint(pen, M, C, who, e, options.phase);
  }
  ctx.restore();
  return { top: cy + (M.top - 30) * s, chin: cy + M.chinY * s, mouth: [cx + M.tx * 1.3 * s, cy + M.mouthY * s] };
}
