// The frame a film scene is built in: a list of shots with fades between them, subtitles and mouth
// movement taken from the script, and sound (score + spoken lines) for live playback and export.
import { ENVELOPE_RATE, LINES } from './audio/manifest.js';
import { CUES, SCENES, VOICES } from './script.js';
import { H, W, clamp, ramp, subtitle, vignette } from './draw.js';
import { loadVoices, master, mixer, scheduleVoices, voicesLoaded } from './sound.js';

// fades through a colour; 'dissolve' (the default) and 'cut' are handled separately
const FADE = { black: '0,0,0', white: '255,246,224', gold: '255,214,130' };
const GAP = 0.35; // minimum silence between two lines
const DISSOLVE = 0.8; // seconds a shot takes to dissolve into the next

/** How many canvas pixels one stage unit covers (1 on screen, 1.5 in a 1080p export), or null off-browser. */
function pixelScale(ctx) {
  const transform = typeof ctx.getTransform === 'function' ? ctx.getTransform() : null;
  return transform && typeof transform.a === 'number' ? transform.a : null;
}

let spare = null; // one off-screen canvas, reused for every dissolve

/** A second canvas the size of the output, for drawing the incoming shot of a dissolve. Null where unavailable. */
function dissolveLayer(ctx) {
  const scale = typeof OffscreenCanvas === 'undefined' ? null : pixelScale(ctx);
  if (!scale) return null;
  const width = Math.round(W * scale);
  const height = Math.round(H * scale);
  if (!spare || spare.canvas.width !== width || spare.canvas.height !== height) {
    const canvas = new OffscreenCanvas(width, height);
    spare = { canvas, ctx: canvas.getContext('2d') };
  }
  spare.scale = scale;
  return spare;
}

let small = null; // quarter-size canvas for the bloom

/**
 * Bright areas spill a soft glow over their surroundings, the way light blooms in a lens.
 * The glow is blurred at a quarter of the size and scaled back up: it looks the same as blurring the
 * full frame and costs a fraction of the time.
 */
function bloom(ctx) {
  const scale = 'filter' in ctx && typeof OffscreenCanvas !== 'undefined' ? pixelScale(ctx) : null;
  if (!scale) return;
  const width = Math.round((W * scale) / 4);
  const height = Math.round((H * scale) / 4);
  if (!small || small.canvas.width !== width || small.canvas.height !== height) {
    const canvas = new OffscreenCanvas(width, height);
    small = { canvas, ctx: canvas.getContext('2d') };
  }
  small.ctx.filter = `brightness(0.82) contrast(1.9) blur(${Math.max(1, Math.round(4 * scale))}px)`;
  small.ctx.drawImage(ctx.canvas, 0, 0, width, height);
  ctx.save();
  ctx.imageSmoothingQuality = 'high';
  ctx.globalCompositeOperation = 'screen';
  ctx.globalAlpha = 0.4;
  ctx.drawImage(small.canvas, 0, 0, W, H);
  ctx.restore();
}

/**
 * Lays the scene's lines on its timeline: each starts at its cue time, or as soon as the previous line ends.
 * @returns {{id: string, who: string, en: string, start: number, end: number, envelope: number[]}[]}
 */
export function scheduleLines(sceneId) {
  let free = 0;
  return CUES[sceneId].map(([at, who, hindi, en], i) => {
    const id = `${sceneId}-${String(i + 1).padStart(2, '0')}`;
    const recorded = LINES[id];
    const { rate } = VOICES[who];
    // before the audio is built, guess from the text so timing is still roughly right
    const duration = (recorded ? recorded.duration : hindi.length / 13) / rate;
    const start = Math.max(at, free);
    free = start + duration + GAP;
    return { id, who, en, start, end: start + duration, rate, envelope: recorded ? recorded.envelope : [] };
  });
}

/**
 * @param {string} id scene id from the script, e.g. 's01'
 * @param {object} def
 * @param {{dur: number, draw: (ctx: CanvasRenderingContext2D, shot: object) => void, from?: 'dissolve'|'black'|'white'|'gold'|'cut'}[]} def.shots
 *   `shot` passed to draw: lt (seconds into the shot), k (0..1 through the shot), T (seconds into the scene),
 *   dur, talk(who) → mouth openness 0..1, speaking(who) → boolean
 * @param {(m: ReturnType<typeof mixer>, lines: object[]) => void} [def.score] schedules the music
 * @param {string} [def.note]
 */
export function makeScene(id, { shots, score, note }) {
  const info = SCENES.find((s) => s.id === id);
  const number = SCENES.indexOf(info) + 1;
  const lines = scheduleLines(id);
  const duration = info.duration;

  let cursor = 0;
  const table = shots.map((shot) => ({ ...shot, start: cursor, end: (cursor += shot.dur) }));
  if (Math.abs(cursor - duration) > 0.01) {
    throw new Error(`${id}: shots add up to ${cursor}s but the scene is ${duration}s`);
  }

  const lineAt = (T) => lines.find((line) => T >= line.start && T < line.end + 0.25);
  /** Mouth openness of a character right now, from the loudness curve of the line being spoken. */
  const talk = (who, T) => {
    const line = lines.find((l) => l.who === who && T >= l.start && T < l.end);
    if (!line || !line.envelope.length) return 0;
    const x = (T - line.start) * line.rate * ENVELOPE_RATE;
    const i = Math.floor(x);
    const a = line.envelope[Math.min(i, line.envelope.length - 1)];
    const b = line.envelope[Math.min(i + 1, line.envelope.length - 1)];
    return clamp((a + (b - a) * (x - i)) * 1.5);
  };
  const speaking = (who, T) => lines.some((l) => l.who === who && T >= l.start && T < l.end);

  /** Draws shot `i` as it looks at scene time T (which may be a little past its end, during a dissolve). */
  const drawShot = (c, i, T) => {
    const shot = table[i];
    const lt = T - shot.start;
    c.save();
    // the camera is never perfectly still: a slow drift, with a hair of zoom so no edge shows
    c.translate(W / 2 + Math.sin(T * 0.37 + i) * 3, H / 2 + Math.cos(T * 0.29 + i * 2) * 2);
    c.scale(1.012, 1.012);
    c.translate(-W / 2, -H / 2);
    shot.draw(c, {
      lt,
      k: lt / shot.dur,
      T,
      dur: shot.dur,
      talk: (who) => talk(who, T),
      speaking: (who) => speaking(who, T),
    });
    c.restore();
  };

  let stopSound = null;

  function playSound(ac, out, at) {
    const mix = master(ac, out);
    const m = mixer(ac, mix.music, at);
    score?.(m, lines);
    m.duck(lines);
    let stopVoices = scheduleVoices(ac, mix.voice, at, lines);
    return {
      stop() {
        m.stop();
        stopVoices();
        mix.disconnect();
      },
      /** Called when the voices finish loading after playback has begun. */
      addVoices() {
        stopVoices();
        stopVoices = scheduleVoices(ac, mix.voice, at, lines, ac.currentTime - at);
      },
    };
  }

  return {
    id: `film-${id}`,
    title: `🎬 ${number}. ${info.title}`,
    duration,
    note: note || `THE LAST LIGHT, scene ${number} of ${SCENES.length}.`,
    lines,

    render(ctx, t) {
      const T = clamp(t, 0, duration - 0.001);
      const index = table.findIndex((s) => T < s.end);
      const shot = table[index];
      const lt = T - shot.start;
      ctx.fillStyle = '#000';
      ctx.fillRect(0, 0, W, H);

      // a scene opens from black; inside it shots dissolve into each other unless they ask for something else
      const from = index === 0 ? 'black' : shot.from || 'dissolve';
      const next = table[index + 1];
      const to = next ? next.from || 'dissolve' : 'black';
      const layer = from === 'dissolve' && lt < DISSOLVE ? dissolveLayer(ctx) : null;
      if (layer) {
        // the outgoing shot keeps running underneath while the incoming one fades in over it
        drawShot(ctx, index - 1, T);
        layer.ctx.setTransform(layer.scale, 0, 0, layer.scale, 0, 0);
        layer.ctx.fillStyle = '#000';
        layer.ctx.fillRect(0, 0, W, H);
        drawShot(layer.ctx, index, T);
        ctx.globalAlpha = ramp(lt, 0, DISSOLVE);
        ctx.drawImage(layer.canvas, 0, 0, W, H);
        ctx.globalAlpha = 1;
      } else {
        drawShot(ctx, index, T);
      }

      if (FADE[from]) {
        const a = 1 - clamp(lt / (index === 0 ? 1 : 0.45));
        if (a > 0) {
          ctx.fillStyle = `rgba(${FADE[from]},${a})`;
          ctx.fillRect(0, 0, W, H);
        }
      }
      if (FADE[to]) {
        const len = next ? 0.3 : 0.9;
        const a = clamp((lt - (shot.dur - len)) / len);
        if (a > 0) {
          ctx.fillStyle = `rgba(${FADE[to]},${a})`;
          ctx.fillRect(0, 0, W, H);
        }
      }

      bloom(ctx);
      vignette(ctx, 0.55);
      const line = lineAt(T);
      if (line) subtitle(ctx, line.en, clamp((T - line.start) / 0.2) * clamp((line.end + 0.25 - T) / 0.2));
    },

    start({ ac, out, startAt }) {
      stopSound?.stop();
      const sound = playSound(ac, out, startAt);
      stopSound = sound;
      if (!voicesLoaded(lines)) {
        // the score starts at once; the voices join as soon as they are decoded
        loadVoices(lines)
          .then(() => stopSound === sound && sound.addVoices())
          .catch((e) => console.warn(e.message));
      }
    },

    stop() {
      stopSound?.stop();
      stopSound = null;
    },

    async renderAudio() {
      await loadVoices(lines);
      const ac = new OfflineAudioContext(2, Math.ceil(duration * 48000), 48000); // stereo: the hall is wide
      playSound(ac, ac.destination, 0);
      return ac.startRendering();
    },
  };
}
