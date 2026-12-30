export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => {
  t = clamp(t);
  return t * t * (3 - 2 * t);
};
export const easeOutCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);

export function lerpColor(c1, c2, t) {
  return [0, 1, 2].map((i) => Math.round(lerp(c1[i], c2[i], t)));
}
export const rgb = (c, a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// Deterministic pseudo-random so every render of frame N is identical.
export function rng(seed) {
  return () => {
    seed = (seed * 1664525 + 1013904223) % 4294967296;
    return seed / 4294967296;
  };
}

// Interpolate through keyframes [{t, ...numbers}] at time t.
export function keyframes(frames, t) {
  if (t <= frames[0].t) return frames[0];
  for (let i = 0; i < frames.length - 1; i++) {
    const a = frames[i],
      b = frames[i + 1];
    if (t < b.t) {
      const k = smooth((t - a.t) / (b.t - a.t));
      const out = { t };
      for (const key in b) if (key !== 't' && typeof b[key] === 'number') out[key] = lerp(a[key], b[key], k);
      out.label = k < 0.5 ? a.label : b.label;
      return out;
    }
  }
  return frames[frames.length - 1];
}
