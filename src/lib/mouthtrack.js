import { clamp, lerp } from '../util.js';

// Audio → per-frame mouth shapes. Works for any language because it reads the sound, not the spelling:
// loudness opens the jaw, energy in the 1–2.8 kHz band spreads the lips (EE/AE), energy above 4 kHz shows teeth (S/SH/CH),
// low-band-only voiced sound rounds the lips (OO/O).

function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) {
    let bit = n >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) {
      [re[i], re[j]] = [re[j], re[i]];
      [im[i], im[j]] = [im[j], im[i]];
    }
  }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = (-2 * Math.PI) / len;
    for (let i = 0; i < n; i += len) {
      for (let k = 0; k < len / 2; k++) {
        const wr = Math.cos(ang * k),
          wi = Math.sin(ang * k);
        const a = i + k,
          b = a + len / 2;
        const tr = re[b] * wr - im[b] * wi,
          ti = re[b] * wi + im[b] * wr;
        re[b] = re[a] - tr;
        im[b] = im[a] - ti;
        re[a] += tr;
        im[a] += ti;
      }
    }
  }
}

const percentile = (arr, p) => {
  const s = [...arr].sort((a, b) => a - b);
  return s[Math.min(s.length - 1, Math.floor(p * s.length))] || 0;
};

// Zero-phase smoothing (forward + backward pass), so the mouth anticipates as much as it lags.
function smoothSeries(xs, k) {
  const out = [...xs];
  for (let i = 1; i < out.length; i++) out[i] = lerp(out[i - 1], out[i], k);
  for (let i = out.length - 2; i >= 0; i--) out[i] = lerp(out[i + 1], out[i], k);
  return out;
}

export function analyseVoice(buffer, fps = 60) {
  const data = buffer.getChannelData(0);
  const sr = buffer.sampleRate;
  const N = 1024,
    hop = sr / fps;
  const win = Float32Array.from({ length: N }, (_, i) => 0.5 - 0.5 * Math.cos((2 * Math.PI * i) / (N - 1)));
  const bin = (hz) => Math.round((hz * N) / sr);
  const raw = { rms: [], low: [], mid: [], high: [] };
  const re = new Float32Array(N),
    im = new Float32Array(N);

  for (let f = 0; f * hop < data.length; f++) {
    const start = Math.round(f * hop - N / 2);
    let sq = 0;
    for (let i = 0; i < N; i++) {
      const v = data[start + i] || 0;
      sq += v * v;
      re[i] = v * win[i];
      im[i] = 0;
    }
    fft(re, im);
    const band = (lo, hi) => {
      let s = 0;
      for (let i = bin(lo); i < bin(hi); i++) s += re[i] * re[i] + im[i] * im[i];
      return s;
    };
    const low = band(200, 1000),
      mid = band(1000, 2800),
      high = band(4000, Math.min(9000, sr / 2 - 1));
    const total = low + mid + high + 1e-12;
    raw.rms.push(Math.sqrt(sq / N));
    raw.low.push(low / total);
    raw.mid.push(mid / total);
    raw.high.push(high / total);
  }

  // normalize against this clip so any voice / volume / language lands in the same range
  const loud = percentile(raw.rms, 0.95) || 1;
  const voiced = raw.rms.map((r) => r > loud * 0.12);
  const voicedOnly = (arr) => arr.filter((_, i) => voiced[i]);
  const range = (arr) => [percentile(voicedOnly(arr), 0.15), percentile(voicedOnly(arr), 0.85)];
  const [midLo, midHi] = range(raw.mid),
    [hiLo, hiHi] = range(raw.high);
  const norm = (v, [lo, hi]) => clamp((v - lo) / Math.max(1e-6, hi - lo));

  const jaw = smoothSeries(
    raw.rms.map((r) => clamp((r / loud - 0.1) * 1.45)),
    0.45,
  );
  const wide = smoothSeries(
    raw.mid.map((m) => norm(m, [midLo, midHi])),
    0.3,
  );
  const sib = smoothSeries(
    raw.high.map((h) => norm(h, [hiLo, hiHi])),
    0.4,
  );

  let cum = 0;
  const energy = raw.rms.map((r) => (cum += r * r));
  const frames = jaw.map((j, i) => ({
    jaw: j * (1 - 0.55 * sib[i]),
    mouthW: lerp(0.8, 1.3, wide[i]),
    round: clamp(1 - wide[i] * 1.6) * clamp(j * 2) * (1 - sib[i]),
    teeth: clamp(sib[i] * 1.2 + wide[i] * 0.4) * clamp(j * 4),
    bite: 0,
    tongue: 0,
    progress: energy[i] / (cum || 1), // share of speech said so far, for subtitles
  }));
  return { fps, frames, duration: buffer.duration };
}

export function mouthAt(track, t) {
  // mouth leads the sound by ~40 ms, which reads as natural
  const x = (t + 0.04) * track.fps;
  const i = Math.floor(x);
  const a = track.frames[Math.max(0, Math.min(track.frames.length - 1, i))];
  const b = track.frames[Math.max(0, Math.min(track.frames.length - 1, i + 1))];
  const k = x - i;
  const out = {};
  for (const key in a) out[key] = lerp(a[key], b[key], k);
  return out;
}
