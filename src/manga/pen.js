// A pen for character line art. Characters drawn with it sit on a layer above the inked panel, so their
// lines stay smooth (the ink pass turns everything under it into hard black and white) and their
// screentone is the same in every panel, whatever the background.

export const INK = '#0b0a0c';
export const PAPER = '#ffffff';

const lerp = (a, b, k) => a + (b - a) * k;

/** Points along a quadratic ([p0, c, p1]) or cubic ([p0, c1, c2, p1]) Bézier curve. */
export function curve(p, n = 16) {
  const out = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const v = 1 - u;
    if (p.length === 3) {
      out.push([
        v * v * p[0][0] + 2 * v * u * p[1][0] + u * u * p[2][0],
        v * v * p[0][1] + 2 * v * u * p[1][1] + u * u * p[2][1],
      ]);
    } else {
      out.push([
        v * v * v * p[0][0] + 3 * v * v * u * p[1][0] + 3 * v * u * u * p[2][0] + u * u * u * p[3][0],
        v * v * v * p[0][1] + 3 * v * v * u * p[1][1] + 3 * v * u * u * p[2][1] + u * u * u * p[3][1],
      ]);
    }
  }
  return out;
}

/**
 * A polyline with its corners rounded: a manga contour is straight runs joined by tight curves.
 * @param {number[][]} pts corner points
 * @param {number[]} radii how far from each corner the curve starts (0 keeps the corner sharp)
 */
export function rounded(pts, radii) {
  const out = [pts[0]];
  for (let i = 1; i < pts.length - 1; i++) {
    const [a, b, c] = [pts[i - 1], pts[i], pts[i + 1]];
    const ab = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1;
    const cb = Math.hypot(c[0] - b[0], c[1] - b[1]) || 1;
    const r = Math.min(radii[i] || 0, ab * 0.48, cb * 0.48);
    if (r < 0.5) {
      out.push(b);
      continue;
    }
    const p0 = [b[0] + ((a[0] - b[0]) / ab) * r, b[1] + ((a[1] - b[1]) / ab) * r];
    const p1 = [b[0] + ((c[0] - b[0]) / cb) * r, b[1] + ((c[1] - b[1]) / cb) * r];
    out.push(...curve([p0, b, p1], 7));
  }
  out.push(pts[pts.length - 1]);
  return out;
}

/**
 * Shapes are plain data (not Path2D), so the same drawing code runs in the browser, in export workers
 * and under the unit tests' recording context.
 */
export function pathOf(pts, close = true) {
  return { pts, close };
}

export function ellipse(x, y, rx, ry = rx, rot = 0) {
  return { ell: [x, y, Math.abs(rx), Math.abs(ry), rot] };
}

/** Starts a path on ctx that follows a shape, or several shapes at once. */
function trace(ctx, shape) {
  ctx.beginPath();
  for (const part of Array.isArray(shape) ? shape : [shape]) {
    if (part.ell) {
      ctx.moveTo(part.ell[0] + part.ell[2] * Math.cos(part.ell[4]), part.ell[1] + part.ell[2] * Math.sin(part.ell[4]));
      ctx.ellipse(...part.ell, 0, Math.PI * 2);
      continue;
    }
    ctx.moveTo(part.pts[0][0], part.pts[0][1]);
    for (let i = 1; i < part.pts.length; i++) ctx.lineTo(part.pts[i][0], part.pts[i][1]);
    if (part.close) ctx.closePath();
  }
}

const luminance = (colour) => {
  if (Array.isArray(colour)) return 0.299 * colour[0] + 0.587 * colour[1] + 0.114 * colour[2];
  const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(colour || '');
  if (!m) return 128;
  return 0.299 * parseInt(m[1], 16) + 0.587 * parseInt(m[2], 16) + 0.114 * parseInt(m[3], 16);
};
export { luminance };

// Screentone tiles: dots on a 45-degree grid, drawn four times too large and scaled down so they stay round.
const TILE = 8;
const SUPER = 4;
const tiles = new Map();
function toneTile(level) {
  const key = Math.round(level * 40);
  if (tiles.has(key)) return tiles.get(key);
  const size = TILE * SUPER;
  const canvas = new OffscreenCanvas(size, size);
  const c = canvas.getContext('2d');
  const pitch = TILE / Math.SQRT2;
  // coverage → dot radius; past half coverage the dots would merge, so the screen is capped below that
  const radius = pitch * Math.sqrt(Math.min(0.62, key / 40) / Math.PI) * SUPER;
  c.fillStyle = INK;
  for (const [x, y] of [
    [0, 0],
    [size, 0],
    [0, size],
    [size, size],
    [size / 2, size / 2],
  ]) {
    c.beginPath();
    c.arc(x, y, radius, 0, Math.PI * 2);
    c.fill();
  }
  tiles.set(key, canvas);
  return canvas;
}

export class Pen {
  /**
   * @param {CanvasRenderingContext2D} ctx the layer the character is drawn on
   * @param {{mono?: boolean}} [options] mono: black, white and screentone only; otherwise flat colour with ink lines
   */
  constructor(ctx, { mono = true } = {}) {
    this.ctx = ctx;
    this.mono = mono;
    this.halo = false; // true while the white edge behind the figure is drawn
    this.sil = null; // a colour: draw only a flat silhouette
  }

  /** Device pixels per unit of the current coordinate system. */
  get unit() {
    const m = this.ctx.getTransform?.();
    return m ? Math.hypot(m.a, m.b) || 1 : 1;
  }

  /** A line width that never gets thinner than `min` device pixels. */
  w(width, min = 1.15) {
    return Math.max(width, min / this.unit);
  }

  save() {
    this.ctx.save();
  }
  restore() {
    this.ctx.restore();
  }
  translate(x, y) {
    this.ctx.translate(x, y);
  }
  scale(x, y = x) {
    this.ctx.scale(x, y);
  }
  rotate(a) {
    this.ctx.rotate(a);
  }
  clip(path) {
    trace(this.ctx, path);
    this.ctx.clip();
  }

  /** How a colour is printed in black and white: [paper or ink, screentone coverage]. */
  tint(colour) {
    const lum = luminance(colour);
    if (lum >= 212) return [PAPER, 0];
    if (lum <= 46) return [INK, 0];
    return [PAPER, Math.min(0.56, Math.max(0.1, ((212 - lum) / 166) * 0.6))];
  }

  /** A flat area. In black and white a mid colour becomes white paper with screentone. */
  fill(path, colour) {
    const { ctx } = this;
    if (this.halo) {
      ctx.strokeStyle = PAPER;
      ctx.lineJoin = 'round';
      ctx.lineWidth = 9 / this.unit;
      trace(ctx, path);
      ctx.stroke();
      ctx.fillStyle = PAPER;
      ctx.fill();
      return;
    }
    trace(ctx, path);
    if (this.sil) {
      ctx.fillStyle = this.sil;
      ctx.fill();
      return;
    }
    if (!this.mono) {
      ctx.fillStyle = Array.isArray(colour) ? `rgb(${colour.join(',')})` : colour;
      ctx.fill();
      return;
    }
    const [base, level] = this.tint(colour);
    ctx.fillStyle = base;
    ctx.fill();
    if (level) this.tone(path, level);
  }

  /** Shading over what is already there: screentone in black and white, a soft dark wash in colour. */
  tone(path, level, wash = '30,18,40') {
    if (this.halo || this.sil || level <= 0) return;
    const { ctx } = this;
    trace(ctx, path);
    if (!this.mono) {
      ctx.fillStyle = `rgba(${wash},${Math.min(0.6, level * 0.75)})`;
      ctx.fill();
      return;
    }
    const pattern = ctx.createPattern(toneTile(level), 'repeat');
    // the dots are sized in device pixels: undo the current transform for the pattern only
    pattern.setTransform(ctx.getTransform().inverse().scale(1 / SUPER));
    ctx.fillStyle = pattern;
    ctx.fill();
  }

  /** Solid ink (or any flat colour that should not be screened). */
  ink(path, colour = INK) {
    if (this.halo || this.sil) return this.fill(path, colour);
    trace(this.ctx, path);
    this.ctx.fillStyle = Array.isArray(colour) ? `rgb(${colour.join(',')})` : colour;
    this.ctx.fill();
  }

  /** Solid white (or a given light colour): highlights, teeth, the whites of the eyes. */
  paper(path, colour = PAPER) {
    if (this.halo || this.sil) return;
    trace(this.ctx, path);
    this.ctx.fillStyle = colour;
    this.ctx.fill();
  }

  /** A line of even width. */
  stroke(path, width, colour = INK) {
    if (this.halo || this.sil) return;
    const { ctx } = this;
    ctx.strokeStyle = colour;
    ctx.lineWidth = this.w(width);
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    trace(ctx, path);
    ctx.stroke();
  }

  /**
   * A brush stroke whose width changes along its length, the way a pen line swells and tapers.
   * @param {number[][]} pts the stroke's centre line
   * @param {number | number[] | ((u: number) => number)} width one width, [start, middle, end], or a function of 0..1
   */
  brush(pts, width, colour = INK) {
    if (this.halo || this.sil || pts.length < 2) return;
    const at =
      typeof width === 'function'
        ? width
        : Array.isArray(width)
          ? (u) => (u < 0.5 ? lerp(width[0], width[1], u * 2) : lerp(width[1], width[2], u * 2 - 1))
          : () => width;
    const min = 0.9 / this.unit;
    const left = [];
    const right = [];
    for (let i = 0; i < pts.length; i++) {
      const a = pts[Math.max(0, i - 1)];
      const b = pts[Math.min(pts.length - 1, i + 1)];
      const len = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
      const nx = -(b[1] - a[1]) / len;
      const ny = (b[0] - a[0]) / len;
      const half = Math.max(at(i / (pts.length - 1)), min) / 2;
      left.push([pts[i][0] + nx * half, pts[i][1] + ny * half]);
      right.push([pts[i][0] - nx * half, pts[i][1] - ny * half]);
    }
    const { ctx } = this;
    ctx.fillStyle = colour;
    trace(ctx, pathOf([...left, ...right.reverse()]));
    ctx.fill();
  }

  /** Parallel pen lines inside an area: the hand-drawn kind of shading. */
  hatch(area, [x0, y0, x1, y1], { angle = -0.9, gap = 7, width = 1.3, colour = INK } = {}) {
    if (this.halo || this.sil) return;
    const { ctx } = this;
    ctx.save();
    trace(ctx, area);
    ctx.clip();
    const cx = (x0 + x1) / 2;
    const cy = (y0 + y1) / 2;
    const reach = Math.hypot(x1 - x0, y1 - y0) / 2 + gap;
    const [dx, dy] = [Math.cos(angle), Math.sin(angle)];
    ctx.strokeStyle = colour;
    ctx.lineWidth = this.w(width);
    ctx.lineCap = 'round';
    ctx.beginPath();
    for (let d = -reach; d <= reach; d += gap) {
      const px = cx - dy * d;
      const py = cy + dx * d;
      ctx.moveTo(px - dx * reach, py - dy * reach);
      ctx.lineTo(px + dx * reach, py + dy * reach);
    }
    ctx.stroke();
    ctx.restore();
  }
}
