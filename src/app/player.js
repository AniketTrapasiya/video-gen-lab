// The player: owns the canvas, the clock and the shared audio graph, and plays one scene at a time.
import { $ } from './dom.js';

const FPS = 30;
const canvas = $('c');
const ctx = canvas.getContext('2d');

/** The stage size every scene draws on. */
export const W = canvas.width;
export const H = canvas.height;

// ?scene=id&t=1.5 shows a single frozen frame (used for headless screenshots).
const params = new URLSearchParams(location.search);
const frozenAt = params.has('t') ? parseFloat(params.get('t')) : null;
export const wantedSceneId = params.get('scene') || location.hash.slice(1);

let current = null;
let t = 0;
let playing = true;
let held = false; // true while an export runs
let recorder = null;
let lastTick = performance.now();
let averageRenderMs = 0;
let audioStart = 0;
let renderError = null;
const selectListeners = [];

// Shared audio graph: scenes connect to `out`; it feeds the speakers and `dest` (for WebM recording).
const audio = { ac: null, out: null, dest: null };

export function ensureAudio() {
  if (!audio.ac) {
    const ac = new AudioContext();
    const compressor = ac.createDynamicsCompressor();
    audio.ac = ac;
    audio.out = ac.createGain();
    audio.dest = ac.createMediaStreamDestination();
    audio.out.connect(compressor);
    compressor.connect(ac.destination);
    compressor.connect(audio.dest);
  }
  if (audio.ac.state === 'suspended' && playing) audio.ac.resume();
  return audio;
}

export const currentScene = () => current;
export const isRecording = () => recorder !== null;

/** Called with the scene whenever the selection changes. */
export function onSelect(listener) {
  selectListeners.push(listener);
}

export function restart() {
  t = 0;
  renderError = null;
  if (current.start && frozenAt === null) {
    const graph = ensureAudio();
    audioStart = graph.ac.currentTime + 0.05;
    current.start({ ...graph, startAt: audioStart });
  }
}

export function select(scene) {
  current?.stop?.();
  current = scene;
  $('note').textContent = scene.note || '';
  $('controls').innerHTML = '';
  scene.mount?.($('controls'), { restart, audio: ensureAudio });
  history.replaceState(null, '', `${location.search}#${scene.id}`);
  selectListeners.forEach((listener) => listener(scene));
  restart();
}

/** Pauses drawing and sound while an export runs; releasing the hold restarts the scene. */
export function hold(on) {
  held = on;
  if (on) audio.ac?.suspend();
  else {
    if (playing) audio.ac?.resume();
    restart();
  }
}

// Scenes with sound follow the audio clock, so picture and sound cannot drift apart.
function nextTime(dt) {
  if (frozenAt !== null) return frozenAt;
  if (!playing) return t;
  const sceneClock = current.clock?.();
  if (sceneClock !== undefined) return sceneClock;
  if (current.start && audio.ac) return Math.max(0, audio.ac.currentTime - audioStart);
  return t + dt;
}

function draw() {
  const started = performance.now();
  ctx.save();
  try {
    current.render(ctx, t, W, H);
  } catch (e) {
    renderError = e;
  }
  ctx.restore();
  if (renderError) {
    ctx.fillStyle = '#300';
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#fff';
    ctx.font = '24px monospace';
    ctx.fillText(`render error: ${renderError.message}`, 40, 60);
  }
  averageRenderMs = averageRenderMs * 0.95 + (performance.now() - started) * 0.05;
  $('time').textContent = `t = ${t.toFixed(2)}s / ${current.duration.toFixed(1)}s`;
  $('perf').textContent = `render ${averageRenderMs.toFixed(2)} ms/frame`;
}

function tick(now) {
  const dt = Math.min((now - lastTick) / 1000, 0.1);
  lastTick = now;
  if (!held) {
    t = nextTime(dt);
    if (frozenAt === null && t >= current.duration) {
      if (recorder) {
        t = current.duration;
        if (recorder.state === 'recording') recorder.stop();
      } else restart();
    }
    draw();
  }
  requestAnimationFrame(tick);
}

function togglePlay() {
  playing = !playing;
  $('play').textContent = playing ? 'Pause' : 'Play';
  if (audio.ac) {
    if (playing) audio.ac.resume();
    else audio.ac.suspend();
  }
  if (current.start && audio.ac && playing && audio.ac.currentTime - audioStart < 0) restart();
}

// Real-time capture of the canvas (and the scene's sound) for one pass of the scene.
function recordWebm() {
  if (recorder || held) return;
  const stream = canvas.captureStream(FPS);
  if (current.start) {
    ensureAudio()
      .dest.stream.getAudioTracks()
      .forEach((track) => stream.addTrack(track));
  }
  const mimeType = ['video/webm;codecs=vp9,opus', 'video/webm;codecs=vp8,opus', 'video/webm'].find((m) =>
    MediaRecorder.isTypeSupported(m),
  );
  const chunks = [];
  recorder = new MediaRecorder(stream, { mimeType, videoBitsPerSecond: 8e6 });
  recorder.ondataavailable = (e) => e.data.size && chunks.push(e.data);
  recorder.onstop = () => {
    const url = URL.createObjectURL(new Blob(chunks, { type: 'video/webm' }));
    $('download').innerHTML = `<a href="${url}" download="${current.id}.webm">Download ${current.id}.webm</a>`;
    $('record').classList.remove('rec');
    $('record').textContent = 'Record WebM';
    recorder = null;
    restart();
  };
  playing = true;
  restart();
  recorder.start();
  $('record').classList.add('rec');
  $('record').textContent = 'Recording…';
}

/** Wires the transport buttons and starts the draw loop. Call after the first select(). */
export function startPlayer() {
  $('play').onclick = togglePlay;
  $('restart').onclick = () => restart();
  $('record').onclick = recordWebm;
  requestAnimationFrame(tick);
}
