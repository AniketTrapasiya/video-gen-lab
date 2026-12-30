// Sound for the film: synthesized instruments for the score, and playback of the spoken lines with
// per-character voice effects. Everything is built from Web Audio nodes, so it plays live and renders offline.
import { rng } from './draw.js';
import { VOICES } from './script.js';

// Mix levels, set by measurement: speech sits about four times louder than the score and the mix peaks below 1.
const MUSIC_LEVEL = 0.3;
const VOICE_LEVEL = 0.62;

/** A synthetic room: decaying noise, different in each ear, so the reverb is wide. */
function impulseResponse(ac, seconds) {
  const length = Math.floor(ac.sampleRate * seconds);
  const buffer = ac.createBuffer(2, length, ac.sampleRate);
  for (let channel = 0; channel < 2; channel++) {
    const random = rng(1109 + channel * 97);
    const data = buffer.getChannelData(channel);
    let smooth = 0;
    for (let i = 0; i < length; i++) {
      // the tail darkens as it dies away, like stone walls
      const k = i / length;
      smooth += (random() * 2 - 1 - smooth) * (0.55 - 0.4 * k);
      data[i] = smooth * (1 - k) ** 2.4;
    }
  }
  return buffer;
}

/**
 * The scene's output stage: a stereo hall reverb shared by the score and the voices, then a gentle limiter
 * so a loud moment (thunder under a line) cannot clip. The score sits deeper in the hall than the voices.
 * @returns {{music: AudioNode, voice: AudioNode, disconnect: () => void}}
 */
export function master(ac, out) {
  const limiter = ac.createDynamicsCompressor();
  limiter.threshold.value = -8;
  limiter.knee.value = 6;
  limiter.ratio.value = 8;
  limiter.attack.value = 0.003;
  limiter.release.value = 0.2;
  limiter.connect(out);
  const hall = ac.createConvolver();
  hall.buffer = impulseResponse(ac, 2.8);
  const wet = ac.createGain();
  wet.gain.value = 1.6;
  hall.connect(wet).connect(limiter);
  const bus = (send) => {
    const input = ac.createGain();
    input.connect(limiter);
    const toHall = ac.createGain();
    toHall.gain.value = send;
    input.connect(toHall).connect(hall);
    return input;
  };
  return { music: bus(0.34), voice: bus(0.1), disconnect: () => limiter.disconnect() };
}

/**
 * The film's theme, as [beat, scale degree, length in beats]. It returns in several scenes on different
 * instruments: plucked when Adi Shakti appears, on the flute when the first light rises, in full at the climax.
 */
export const THEME = [
  [0, 4, 2],
  [2, 5, 1],
  [3, 7, 3],
  [6, 9, 1],
  [7, 8, 1],
  [8, 7, 2],
  [10, 5, 1],
  [11, 4, 1],
  [12, 2, 2],
  [14, 4, 4],
];

/** Semitone offsets of the scales the score uses. */
export const SCALES = {
  bhairav: [0, 1, 4, 5, 7, 8, 11], // devotional, grave
  yaman: [0, 2, 4, 6, 7, 9, 11], // serene, hopeful
  minor: [0, 2, 3, 5, 7, 8, 10], // dark
};

/** Frequency of a scale degree; degrees past the scale length continue into the next octave. */
export function pitch(root, scale, degree) {
  const n = scale.length;
  const octave = Math.floor(degree / n);
  return root * 2 ** ((scale[((degree % n) + n) % n] + 12 * octave) / 12);
}

/**
 * A music bus. Instruments take times in seconds from the start of the scene.
 * @param {BaseAudioContext} ac
 * @param {AudioNode} out
 * @param {number} at context time of the scene start
 */
export function mixer(ac, out, at) {
  const live = [];
  const bus = ac.createGain();
  bus.gain.value = MUSIC_LEVEL;
  bus.connect(out);

  const noiseBuffer = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate);
  const noiseData = noiseBuffer.getChannelData(0);
  const random = rng(4242);
  for (let i = 0; i < noiseData.length; i++) noiseData[i] = random() * 2 - 1;

  const osc = (type, freq, t0, t1) => {
    const o = ac.createOscillator();
    o.type = type;
    o.frequency.value = freq;
    o.start(at + Math.max(0, t0));
    o.stop(at + t1);
    live.push(o);
    return o;
  };
  const noise = (t0, t1) => {
    const n = ac.createBufferSource();
    n.buffer = noiseBuffer;
    n.loop = true;
    n.start(at + Math.max(0, t0));
    n.stop(at + t1);
    live.push(n);
    return n;
  };
  /** Gain that follows [time, value] points with straight ramps. */
  const envelope = (points) => {
    const g = ac.createGain();
    g.gain.setValueAtTime(0, at);
    for (const [t, v] of points) g.gain.linearRampToValueAtTime(v, at + Math.max(0.001, t));
    return g;
  };
  /** Gain that jumps to `v` at `t` and dies away over `decay` seconds. */
  const pluckEnv = (t, v, decay, attack = 0.005) => {
    const g = ac.createGain();
    g.gain.setValueAtTime(0.0001, at + Math.max(0, t));
    g.gain.exponentialRampToValueAtTime(Math.max(0.0002, v), at + Math.max(0, t) + attack);
    g.gain.exponentialRampToValueAtTime(0.0001, at + Math.max(0, t) + attack + decay);
    return g;
  };
  const filter = (type, freq, q = 1) => {
    const f = ac.createBiquadFilter();
    f.type = type;
    f.frequency.value = freq;
    f.Q.value = q;
    return f;
  };
  const swell = (t0, t1, gain, attack, release) =>
    envelope([
      [t0, 0],
      [t0 + attack, gain],
      [Math.max(t0 + attack, t1 - release), gain],
      [t1, 0],
    ]);

  const m = {
    ac,
    at,
    bus,

    /** Low sustained tone: tension, space, dread. */
    drone(t0, t1, freqs, gain = 0.12, cutoff = 280) {
      const lp = filter('lowpass', cutoff);
      for (const f of freqs) osc('sawtooth', f, t0, t1).connect(lp);
      lp.connect(swell(t0, t1, gain, 2, 2)).connect(bus);
    },

    /** Warm sustained chord: strings. */
    pad(t0, t1, freqs, gain = 0.07, attack = 2.5) {
      const lp = filter('lowpass', 1600);
      for (const f of freqs) {
        osc('triangle', f, t0, t1).connect(lp);
        osc('sawtooth', f * 1.004, t0, t1).connect(lp);
      }
      lp.connect(swell(t0, t1, gain, attack, 2.5)).connect(bus);
    },

    /** Wordless voices: sawtooth through two vowel formants. */
    choir(t0, t1, freqs, gain = 0.06, vowel = [800, 1150]) {
      const mixNode = ac.createGain();
      const vibrato = osc('sine', 5.2, t0, t1);
      const depth = ac.createGain();
      depth.gain.value = 2.5;
      vibrato.connect(depth);
      for (const f of freqs) {
        const o = osc('sawtooth', f, t0, t1);
        depth.connect(o.frequency);
        o.connect(mixNode);
      }
      const voice = swell(t0, t1, gain, 2.2, 2.5);
      for (const [i, formant] of vowel.entries()) {
        const band = filter('bandpass', formant, 6);
        const level = ac.createGain();
        level.gain.value = i ? 0.6 : 1;
        mixNode.connect(band).connect(level).connect(voice);
      }
      voice.connect(bus);
    },

    /** Temple bell: inharmonic partials with a long tail. */
    bell(t, freq, gain = 0.18, decay = 4) {
      for (const [ratio, level] of [
        [1, 1],
        [2.76, 0.45],
        [5.4, 0.2],
        [0.5, 0.35],
      ]) {
        osc('sine', freq * ratio, t, t + decay + 0.1)
          .connect(pluckEnv(t, gain * level, decay / (ratio > 2 ? 2.2 : 1)))
          .connect(bus);
      }
    },

    /** Bansuri: a sine with breath and vibrato that arrives after the note starts. */
    flute(t, freq, dur, gain = 0.1) {
      const o = osc('sine', freq, t, t + dur + 0.3);
      const vibrato = osc('sine', 5, t, t + dur + 0.3);
      const depth = ac.createGain();
      depth.gain.setValueAtTime(0, at + t);
      depth.gain.linearRampToValueAtTime(freq * 0.012, at + t + Math.min(0.5, dur * 0.6));
      vibrato.connect(depth).connect(o.frequency);
      const env = envelope([
        [t, 0],
        [t + 0.09, gain],
        [t + dur * 0.7, gain * 0.8],
        [t + dur + 0.25, 0],
      ]);
      o.connect(env).connect(bus);
      osc('sine', freq * 2, t, t + dur + 0.3)
        .connect(
          envelope([
            [t, 0],
            [t + 0.1, gain * 0.12],
            [t + dur + 0.2, 0],
          ]),
        )
        .connect(bus);
      noise(t, t + dur + 0.3)
        .connect(filter('bandpass', freq * 2, 3))
        .connect(
          envelope([
            [t, 0],
            [t + 0.05, gain * 0.25],
            [t + 0.25, gain * 0.05],
            [t + dur + 0.2, 0],
          ]),
        )
        .connect(bus);
    },

    /** Plucked string: veena, tanpura. A bright attack that closes down as it rings. */
    pluck(t, freq, gain = 0.12, decay = 2.2) {
      const lp = filter('lowpass', 4000, 2);
      lp.frequency.setValueAtTime(Math.min(6000, freq * 8), at + t);
      lp.frequency.exponentialRampToValueAtTime(Math.max(200, freq * 1.5), at + t + decay * 0.6);
      osc('sawtooth', freq, t, t + decay + 0.1).connect(lp);
      osc('square', freq * 2.003, t, t + decay + 0.1)
        .connect(pluckEnv(t, 0.15, decay * 0.3))
        .connect(lp);
      lp.connect(pluckEnv(t, gain, decay)).connect(bus);
    },

    /** Soft piano note. */
    piano(t, freq, gain = 0.14, decay = 2.6) {
      for (const [ratio, level, d] of [
        [1, 1, 1],
        [2, 0.35, 0.6],
        [3, 0.12, 0.35],
      ]) {
        osc('sine', freq * ratio, t, t + decay + 0.1)
          .connect(pluckEnv(t, gain * level, decay * d, 0.008))
          .connect(bus);
      }
    },

    /** Pitched drum: heartbeat, mridangam, cinematic impact. */
    drum(t, gain = 0.5, f0 = 90, f1 = 42, len = 0.4) {
      const o = osc('sine', f0, t, t + len + 0.1);
      o.frequency.setValueAtTime(f0, at + Math.max(0, t));
      o.frequency.exponentialRampToValueAtTime(f1, at + Math.max(0, t) + len * 0.5);
      o.connect(pluckEnv(t, gain, len, 0.004)).connect(bus);
    },

    heartbeat(t, gain = 0.6) {
      m.drum(t, gain, 62, 36, 0.32);
      m.drum(t + 0.28, gain * 0.7, 56, 34, 0.36);
    },

    /** Filtered noise sweeping from f0 to f1: whoosh, thunder, wind gust, stone grinding. */
    sweep(t, len, gain = 0.3, f0 = 400, f1 = 3000, q = 1.2) {
      const band = filter('bandpass', f0, q);
      band.frequency.setValueAtTime(f0, at + Math.max(0, t));
      band.frequency.exponentialRampToValueAtTime(f1, at + Math.max(0, t) + len * 0.7);
      noise(t, t + len + 0.1)
        .connect(band)
        .connect(
          envelope([
            [t, 0],
            [t + Math.min(0.15, len * 0.2), gain],
            [t + len, 0],
          ]),
        )
        .connect(bus);
    },

    thunder(t, gain = 0.5) {
      m.sweep(t, 2.8, gain, 900, 60, 0.6);
      m.drum(t + 0.05, gain * 0.9, 70, 24, 2.2);
    },

    /** Steady filtered noise: wind, water, a crowd's hush. */
    air(t0, t1, gain = 0.06, freq = 500, q = 0.7) {
      const band = filter('bandpass', freq, q);
      const wobble = osc('sine', 0.13, t0, t1);
      const depth = ac.createGain();
      depth.gain.value = freq * 0.4;
      wobble.connect(depth).connect(band.frequency);
      noise(t0, t1)
        .connect(band)
        .connect(swell(t0, t1, gain, 1.5, 1.5))
        .connect(bus);
    },

    /** Big hit: sub drop plus a burst of noise. */
    impact(t, gain = 0.8) {
      m.drum(t, gain, 80, 22, 2.4);
      m.sweep(t, 1.4, gain * 0.5, 2600, 180, 0.8);
    },

    /** Rising tone that builds tension into a moment. */
    riser(t0, t1, f0 = 110, f1 = 440, gain = 0.1) {
      const o = osc('sawtooth', f0, t0, t1 + 0.1);
      o.frequency.setValueAtTime(f0, at + t0);
      o.frequency.exponentialRampToValueAtTime(f1, at + t1);
      o.connect(filter('lowpass', 1100))
        .connect(
          envelope([
            [t0, 0],
            [t1 - 0.05, gain],
            [t1 + 0.08, 0],
          ]),
        )
        .connect(bus);
    },

    /** Tanpura: the four-pluck cycle that sits under Indian classical music. */
    tanpura(t0, t1, root = 110, gain = 0.07) {
      const cycle = [1.5, 2, 2, 1];
      for (let t = t0, i = 0; t < t1 - 1; t += 1.15, i++) m.pluck(t, root * cycle[i % 4], gain, 3.2);
    },

    /**
     * Plays notes [beat, degree, lengthInBeats] on an instrument ('flute', 'pluck', 'piano', 'bell').
     */
    melody(instrument, t0, notes, { root = 220, scale = SCALES.yaman, beat = 0.6, gain = 0.1 } = {}) {
      for (const [at_, degree, len = 1] of notes) {
        const t = t0 + at_ * beat;
        const f = pitch(root, scale, degree);
        if (instrument === 'flute') m.flute(t, f, len * beat, gain);
        else if (instrument === 'pluck') m.pluck(t, f, gain, Math.max(1.2, len * beat * 1.8));
        else if (instrument === 'piano') m.piano(t, f, gain, Math.max(1.6, len * beat * 2));
        else m.bell(t, f, gain, Math.max(2, len * beat * 2));
      }
    },

    /** The film's theme (see THEME). `notes` limits it to the opening notes for a brief echo. */
    theme(instrument, t0, { root = 196, beat = 0.7, gain = 0.07, notes = THEME.length } = {}) {
      m.melody(instrument, t0, THEME.slice(0, notes), { root, scale: SCALES.yaman, beat, gain });
    },

    /** Turns the music down while lines are spoken, so words stay clear. */
    duck(lines, depth = 0.45) {
      const g = bus.gain;
      g.setValueAtTime(MUSIC_LEVEL, at);
      for (const line of lines) {
        g.setTargetAtTime(MUSIC_LEVEL * depth, at + Math.max(0, line.start - 0.25), 0.12);
        g.setTargetAtTime(MUSIC_LEVEL, at + line.end + 0.1, 0.3);
      }
    },

    stop() {
      for (const node of live) {
        try {
          node.stop();
        } catch {
          // already stopped
        }
      }
      bus.disconnect();
    },
  };
  return m;
}

// ---- spoken lines ----

const buffers = new Map(); // line id → AudioBuffer
let decoder = null;

/** Fetches and decodes the WAV of every line (once). Main thread only. */
export async function loadVoices(lines) {
  decoder ||= new OfflineAudioContext(1, 1, 48000);
  await Promise.all(
    lines
      .filter((line) => !buffers.has(line.id))
      .map(async (line) => {
        const res = await fetch(new URL(`./audio/${line.id}.wav`, import.meta.url));
        if (!res.ok) throw new Error(`missing voice line ${line.id} (run: node tools/film-voices.mjs)`);
        buffers.set(line.id, await decoder.decodeAudioData(await res.arrayBuffer()));
      }),
  );
}

export const voicesLoaded = (lines) => lines.every((line) => buffers.has(line.id));

function distortion(ac, amount) {
  const shaper = ac.createWaveShaper();
  const curve = new Float32Array(1024);
  for (let i = 0; i < curve.length; i++) {
    const x = (i / (curve.length - 1)) * 2 - 1;
    curve[i] = Math.tanh(x * amount) / Math.tanh(amount);
  }
  shaper.curve = curve;
  return shaper;
}

/** Feedback echo mixed in beside the dry signal. */
function echo(ac, input, out, time, feedback, level) {
  const delay = ac.createDelay(1);
  delay.delayTime.value = time;
  const loop = ac.createGain();
  loop.gain.value = feedback;
  const wet = ac.createGain();
  wet.gain.value = level;
  input.connect(delay);
  delay.connect(loop).connect(delay);
  delay.connect(wet).connect(out);
}

/** The effect chain for a character. Returns the node to feed the voice into. */
function voiceChain(ac, kind, out) {
  const input = ac.createGain();
  if (kind === 'warm') {
    const shelf = ac.createBiquadFilter();
    shelf.type = 'lowshelf';
    shelf.frequency.value = 220;
    shelf.gain.value = 4;
    input.connect(shelf).connect(out);
    echo(ac, shelf, out, 0.085, 0.18, 0.14);
  } else if (kind === 'divine') {
    const shelf = ac.createBiquadFilter();
    shelf.type = 'highshelf';
    shelf.frequency.value = 3500;
    shelf.gain.value = 3;
    input.connect(shelf).connect(out);
    echo(ac, shelf, out, 0.14, 0.42, 0.26);
    echo(ac, shelf, out, 0.29, 0.3, 0.16);
  } else if (kind === 'dark') {
    const lowpass = ac.createBiquadFilter();
    lowpass.type = 'lowpass';
    lowpass.frequency.value = 2400;
    const shelf = ac.createBiquadFilter();
    shelf.type = 'lowshelf';
    shelf.frequency.value = 180;
    shelf.gain.value = 7;
    const drive = distortion(ac, 3.5);
    const level = ac.createGain();
    level.gain.value = 0.5; // the distortion and bass boost add a lot of level; measured to match the other voices
    input.connect(drive).connect(lowpass).connect(shelf).connect(level).connect(out);
    echo(ac, level, out, 0.19, 0.45, 0.32);
  } else {
    input.connect(out);
  }
  return input;
}

/**
 * Schedules every loaded line that has not started yet.
 * @param {number} at context time of the scene start
 * @param {number} [from] seconds into the scene that have already passed (live playback that started early)
 * @returns {() => void} stop
 */
export function scheduleVoices(ac, out, at, lines, from = 0) {
  const bus = ac.createGain();
  bus.gain.value = VOICE_LEVEL;
  bus.connect(out);
  const chains = new Map();
  const sources = [];
  for (const line of lines) {
    const buffer = buffers.get(line.id);
    if (!buffer || line.start < from + 0.05) continue;
    const { rate, fx } = VOICES[line.who];
    if (!chains.has(fx)) chains.set(fx, voiceChain(ac, fx, bus));
    const source = ac.createBufferSource();
    source.buffer = buffer;
    source.playbackRate.value = rate;
    source.connect(chains.get(fx));
    source.start(at + line.start);
    sources.push(source);
  }
  return () => {
    for (const source of sources) {
      try {
        source.stop();
      } catch {
        // already ended
      }
    }
    bus.disconnect();
  };
}
