// Tiny text-to-speech: letters → phonemes → (mouth shapes + formant-synthesized audio).
// Both come from the same timeline, so lips and sound are in sync by construction.

// Mouth shape per viseme (parameters understood by drawFace).
export const VISEMES = {
  REST: { jaw: 0, mouthW: 1, round: 0, teeth: 0, bite: 0, tongue: 0 },
  MBP: { jaw: 0, mouthW: 0.95, round: 0, teeth: 0, bite: 0, tongue: 0 },
  FV: { jaw: 0.08, mouthW: 1, round: 0, teeth: 0.5, bite: 1, tongue: 0 },
  TH: { jaw: 0.2, mouthW: 1, round: 0, teeth: 0.6, bite: 0, tongue: 1 },
  L: { jaw: 0.35, mouthW: 1, round: 0, teeth: 0.5, bite: 0, tongue: 1 },
  AA: { jaw: 0.85, mouthW: 1.1, round: 0, teeth: 0.3, bite: 0, tongue: 0 },
  EH: { jaw: 0.5, mouthW: 1.2, round: 0, teeth: 0.6, bite: 0, tongue: 0 },
  IY: { jaw: 0.25, mouthW: 1.35, round: 0, teeth: 1, bite: 0, tongue: 0 },
  AO: { jaw: 0.65, mouthW: 0.85, round: 0.6, teeth: 0, bite: 0, tongue: 0 },
  UW: { jaw: 0.25, mouthW: 0.6, round: 1, teeth: 0, bite: 0, tongue: 0 },
  R: { jaw: 0.3, mouthW: 0.8, round: 0.5, teeth: 0.3, bite: 0, tongue: 0 },
  ETC: { jaw: 0.22, mouthW: 1.05, round: 0, teeth: 0.8, bite: 0, tongue: 0 },
  SH: { jaw: 0.2, mouthW: 0.75, round: 0.7, teeth: 0.8, bite: 0, tongue: 0 },
};

// v = viseme, k = kind, f = formants F1-F3 (Hz), noise = fricative/burst center (Hz), d = duration (s)
const PH = {
  AA: { v: 'AA', k: 'vowel', f: [730, 1090, 2440], d: 0.16 },
  EH: { v: 'EH', k: 'vowel', f: [530, 1840, 2480], d: 0.13 },
  IY: { v: 'IY', k: 'vowel', f: [270, 2290, 3010], d: 0.13 },
  AO: { v: 'AO', k: 'vowel', f: [570, 840, 2410], d: 0.16 },
  UW: { v: 'UW', k: 'vowel', f: [300, 870, 2240], d: 0.15 },
  M: { v: 'MBP', k: 'nasal', f: [280, 1000, 2200], d: 0.08 },
  N: { v: 'ETC', k: 'nasal', f: [280, 1700, 2600], d: 0.07 },
  B: { v: 'MBP', k: 'plosive', voiced: true, noise: 800, d: 0.07 },
  P: { v: 'MBP', k: 'plosive', noise: 800, d: 0.08 },
  D: { v: 'ETC', k: 'plosive', voiced: true, noise: 3500, d: 0.06 },
  T: { v: 'ETC', k: 'plosive', noise: 4000, d: 0.07 },
  G: { v: 'ETC', k: 'plosive', voiced: true, noise: 2000, d: 0.07 },
  K: { v: 'ETC', k: 'plosive', noise: 2200, d: 0.08 },
  F: { v: 'FV', k: 'fric', noise: 6000, d: 0.09 },
  V: { v: 'FV', k: 'fric', voiced: true, f: [300, 1500, 2500], noise: 5000, d: 0.07 },
  TH: { v: 'TH', k: 'fric', noise: 5500, d: 0.09 },
  S: { v: 'ETC', k: 'fric', noise: 7000, d: 0.1 },
  Z: { v: 'ETC', k: 'fric', voiced: true, f: [300, 1700, 2600], noise: 6500, d: 0.08 },
  SH: { v: 'SH', k: 'fric', noise: 3200, d: 0.11 },
  H: { v: 'ETC', k: 'aspirate', noise: 1500, d: 0.06 },
  L: { v: 'L', k: 'approx', f: [360, 1300, 2700], d: 0.07 },
  R: { v: 'R', k: 'approx', f: [420, 1300, 1600], d: 0.08 },
  W: { v: 'UW', k: 'approx', f: [300, 700, 2200], d: 0.06 },
  Y: { v: 'IY', k: 'approx', f: [270, 2200, 3000], d: 0.05 },
  _: { v: 'REST', k: 'pause', d: 0.07 },
  '.': { v: 'REST', k: 'pause', d: 0.35 },
};

// Spelling → phonemes, longest match first. Crude, but English-ish enough to drive lips.
const RULES = Object.entries({
  igh: 'AA IY',
  th: 'TH',
  sh: 'SH',
  ch: 'T SH',
  ph: 'F',
  ck: 'K',
  ng: 'N G',
  qu: 'K W',
  wh: 'W',
  ee: 'IY',
  ea: 'IY',
  oo: 'UW',
  ou: 'AA UW',
  ow: 'AO UW',
  ai: 'EH IY',
  ay: 'EH IY',
  oi: 'AO IY',
  oy: 'AO IY',
  a: 'AA',
  e: 'EH',
  i: 'IY',
  o: 'AO',
  u: 'UW',
  y: 'IY',
  b: 'B',
  c: 'K',
  d: 'D',
  f: 'F',
  g: 'G',
  h: 'H',
  j: 'D SH',
  k: 'K',
  l: 'L',
  m: 'M',
  n: 'N',
  p: 'P',
  q: 'K',
  r: 'R',
  s: 'S',
  t: 'T',
  v: 'V',
  w: 'W',
  x: 'K S',
  z: 'Z',
  ' ': '_',
  '.': '.',
  ',': '.',
  '!': '.',
  '?': '.',
  ';': '.',
  ':': '.',
}).sort((a, b) => b[0].length - a[0].length);

export function textToPhonemes(text, rate = 1) {
  const src = text.toLowerCase();
  const out = [];
  let time = 0.15;
  let i = 0;
  while (i < src.length) {
    const rule = RULES.find(([k]) => src.startsWith(k, i));
    if (!rule) {
      i++;
      continue;
    }
    const [key, value] = rule;
    // silent final "e" ("make", "time")
    const silentE =
      key === 'e' && i > 1 && !/[a-z]/.test(src[i + 1] || '') && /[a-z]/.test(src[i - 1]) && /[a-z]/.test(src[i - 2]);
    if (!silentE) {
      for (const ph of value.split(' ')) {
        const prev = out[out.length - 1];
        if (prev && prev.ph === ph && PH[ph].k !== 'vowel') continue; // "ll", "ss"
        const d = PH[ph].d / rate;
        out.push({ ph, ...PH[ph], t0: time, t1: time + d, char: i, question: false });
        time += d;
      }
    }
    i += key.length;
  }
  out.push({ ph: '.', ...PH['.'], t0: time, t1: time + 0.3, char: src.length });
  // mark phonemes in a question so the pitch can rise at the end
  let q = false;
  for (let j = out.length - 1; j >= 0; j--) {
    if (out[j].ph === '.') q = src[out[j].char] === '?';
    out[j].question = q;
  }
  return out;
}

// Keyframes for drawFace: one per phoneme, at its center.
export function mouthKeyframes(phs) {
  return [
    { t: 0, label: '', ...VISEMES.REST },
    ...phs.map((p) => ({ t: (p.t0 + p.t1) / 2, label: p.ph, ...VISEMES[p.v] })),
  ];
}

// Formant synthesizer: sawtooth "vocal cords" → 3 band-pass "vocal tract" resonances, plus filtered noise for hiss/bursts.
export function scheduleSpeech(ac, out, phs, startAt) {
  const end = startAt + phs[phs.length - 1].t1 + 0.2;

  const src = ac.createOscillator();
  src.type = 'sawtooth';
  const vib = ac.createOscillator();
  vib.frequency.value = 5.5;
  const vibGain = ac.createGain();
  vibGain.gain.value = 2;
  vib.connect(vibGain).connect(src.frequency);

  const voice = ac.createGain();
  voice.gain.value = 0;
  const formants = [
    [1, 9],
    [0.6, 11],
    [0.3, 13],
  ].map(([g, q]) => {
    const f = ac.createBiquadFilter();
    f.type = 'bandpass';
    f.Q.value = q;
    const gain = ac.createGain();
    gain.gain.value = g * 3.5;
    src.connect(f).connect(gain).connect(voice);
    return f;
  });

  const buf = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate);
  const data = buf.getChannelData(0);
  for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
  const noise = ac.createBufferSource();
  noise.buffer = buf;
  noise.loop = true;
  const noiseFilter = ac.createBiquadFilter();
  noiseFilter.type = 'bandpass';
  noiseFilter.Q.value = 1.5;
  const hiss = ac.createGain();
  hiss.gain.value = 0;
  noise.connect(noiseFilter).connect(hiss);

  voice.connect(out);
  hiss.connect(out);

  const set = (param, value, time, tc = 0.012) => param.setTargetAtTime(value, time, tc);
  const setFormants = (f, time) => f && formants.forEach((flt, i) => set(flt.frequency, f[i], time, 0.025));

  // pitch falls across each sentence, rises at the end of questions
  let sentenceStart = 0;
  for (let i = 0; i < phs.length; i++) {
    const p = phs[i];
    const s = startAt + p.t0,
      d = p.t1 - p.t0;
    if (p.ph === '.') {
      sentenceStart = p.t1;
    }
    const next = phs.findIndex((x, j) => j > i && x.ph === '.');
    const sentenceEnd = next >= 0 ? phs[next].t0 : p.t1;
    const prog = (p.t0 - sentenceStart) / Math.max(0.1, sentenceEnd - sentenceStart);
    const f0 = 140 - 30 * prog + (p.question && prog > 0.7 ? (60 * (prog - 0.7)) / 0.3 : 0);
    set(src.frequency, f0, s, 0.05);

    switch (p.k) {
      case 'vowel':
        set(voice.gain, 0.9, s);
        set(hiss.gain, 0, s);
        setFormants(p.f, s);
        break;
      case 'nasal':
        set(voice.gain, 0.45, s);
        set(hiss.gain, 0, s);
        setFormants(p.f, s);
        break;
      case 'approx':
        set(voice.gain, 0.6, s);
        set(hiss.gain, 0, s);
        setFormants(p.f, s);
        break;
      case 'fric':
        set(voice.gain, p.voiced ? 0.25 : 0, s);
        setFormants(p.f, s);
        set(noiseFilter.frequency, p.noise, s, 0.005);
        set(hiss.gain, p.ph === 'S' || p.ph === 'SH' ? 0.5 : 0.3, s);
        break;
      case 'plosive': {
        // closure (silence), then a short burst of noise as the lips/tongue release
        const release = s + d * 0.6;
        set(voice.gain, 0, s, 0.005);
        set(hiss.gain, 0, s, 0.005);
        set(noiseFilter.frequency, p.noise, release, 0.002);
        set(hiss.gain, 0.6, release, 0.003);
        set(hiss.gain, 0, release + 0.025, 0.01);
        if (p.voiced) set(voice.gain, 0.3, release, 0.01);
        break;
      }
      case 'aspirate':
        set(voice.gain, 0, s);
        set(noiseFilter.frequency, p.noise, s, 0.005);
        set(hiss.gain, 0.2, s);
        break;
      default:
        set(voice.gain, 0, s, 0.02);
        set(hiss.gain, 0, s, 0.02);
    }
  }

  for (const n of [src, vib, noise]) {
    n.start(startAt);
    n.stop(end);
  }
  return () => {
    for (const n of [src, vib, noise]) {
      try {
        n.stop();
      } catch {}
    }
    voice.disconnect();
    hiss.disconnect();
  };
}
