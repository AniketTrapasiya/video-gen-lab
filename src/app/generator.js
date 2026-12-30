// Level 8: text → scene. Claude writes a scene module; it is loaded, smoke-tested and added to the sidebar.
import { $ } from './dom.js';
import { W, H, currentScene, select } from './player.js';
import { addScene } from './sidebar.js';

const DEFAULT_VOICE = 'en_US-lessac-medium';
const MAX_ATTEMPTS = 3;
const status = (message) => ($('gen-status').textContent = message);

async function speak(ac, line) {
  try {
    const res = await fetch('/api/tts', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ text: line.text, voice: line.voice || DEFAULT_VOICE }),
    });
    return res.ok ? await ac.decodeAudioData(await res.arrayBuffer()) : null;
  } catch {
    return null; // a missing line is skipped; the rest of the scene still plays
  }
}

// Sound for generated scenes: `audio(ac, out, t0)` schedules Web Audio nodes (music, effects) and
// `dialogue: [{ at, text, voice }]` is spoken by the local Piper voices. Both work live and in MP4 export.
function attachAudio(scene) {
  const lines = Array.isArray(scene.dialogue) ? scene.dialogue.filter((l) => l && l.text) : [];
  if (typeof scene.audio !== 'function' && !lines.length) return;
  let bus = null;
  let buffers = null;
  let loading = null;
  const loadLines = (ac) =>
    (loading ||= Promise.all(lines.map((line) => speak(ac, line))).then((loaded) => (buffers = loaded)));
  const schedule = (ac, out, t0) => {
    const gain = ac.createGain();
    gain.connect(out);
    try {
      scene.audio?.(ac, gain, t0);
    } catch (e) {
      console.warn('scene audio failed', e);
    }
    (buffers || []).forEach((buffer, i) => {
      if (!buffer) return;
      const source = ac.createBufferSource();
      source.buffer = buffer;
      source.connect(gain);
      source.start(t0 + Math.max(0, lines[i].at || 0));
    });
    return gain;
  };
  scene.stop = () => {
    bus?.disconnect();
    bus = null;
  };
  scene.start = ({ ac, out, startAt }) => {
    scene.stop();
    bus = schedule(ac, out, startAt);
    if (lines.length && !buffers) loadLines(ac); // voices join from the next loop once they are ready
  };
  scene.renderAudio = async () => {
    const ac = new OfflineAudioContext(1, Math.ceil(scene.duration * 48000), 48000);
    if (lines.length) await loadLines(ac);
    schedule(ac, ac.destination, 0);
    return ac.startRendering();
  };
}

/** Imports generated/<file>, checks that it draws and makes sound without throwing, and adds it to the sidebar. */
export async function loadGenerated(file) {
  const url = `/generated/${file}?v=${Date.now()}`; // the query defeats the module cache after a refine
  const module = (await import(url)).default;
  if (!module || typeof module.render !== 'function') {
    throw new Error('module has no default export with render(ctx, t, W, H)');
  }
  const scene = {
    ...module,
    id: `gen-${file.replace(/\.js$/, '')}`,
    file,
    url: new URL(url, location.href).href,
    source: await (await fetch(`/generated/${file}`, { cache: 'no-store' })).text(),
    generated: true,
    title: `✨ ${module.title || file}`,
  };
  if (!(scene.duration > 0)) scene.duration = 8;

  // smoke test offscreen, so broken code is caught (and sent back for repair) before it is shown
  const test = document.createElement('canvas');
  test.width = W;
  test.height = H;
  for (const t of [0, scene.duration / 2, scene.duration * 0.99]) scene.render(test.getContext('2d'), t, W, H);
  if (typeof scene.audio === 'function') {
    const ac = new OfflineAudioContext(1, 48000, 48000);
    scene.audio(ac, ac.destination, 0);
  }

  attachAudio(scene);
  addScene(scene);
  return scene;
}

async function requestScene(body) {
  const res = await fetch('/api/generate', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({ error: `server returned ${res.status}` }));
  return { ok: res.ok, ...data };
}

/** @param {boolean} refine change the selected generated scene instead of creating a new one */
async function generate(refine) {
  const prompt = $('prompt').value.trim();
  if (!prompt) return status('Type what you want to see first.');
  const selected = currentScene();
  let body = refine ? { prompt, file: selected.file, code: selected.source } : { prompt };
  $('generate').disabled = $('refine').disabled = true;
  try {
    for (let attempt = 1; attempt <= MAX_ATTEMPTS; attempt++) {
      status(
        attempt === 1
          ? 'Claude is writing the scene… (1–3 min for simple scenes, up to 20 for long multi-shot prompts)'
          : `Fixing an error (attempt ${attempt})…`,
      );
      const data = await requestScene(body);
      if (!data.ok) return status(data.error);
      try {
        const scene = await loadGenerated(data.file);
        select(scene);
        return status(`Done: ${scene.title}. Saved as generated/${data.file}`);
      } catch (e) {
        // send the error back so Claude can repair its own code
        body = { prompt, file: data.file, code: data.code, error: String(e.stack || e) };
      }
    }
    status(`Still failing after ${MAX_ATTEMPTS} attempts. Try rephrasing the prompt.`);
  } catch (e) {
    status(`Request failed: ${e.message}. Is the Node server (npm start) running?`);
  } finally {
    $('generate').disabled = false;
    $('refine').disabled = !currentScene().generated;
  }
}

/** Loads every saved generated scene; selects `wantedId` if it is one of them. */
export async function loadSavedScenes(wantedId) {
  let files;
  try {
    const res = await fetch('/api/generated');
    files = res.ok ? await res.json() : [];
  } catch {
    $('gen-box').classList.add('offline'); // opened without the Node server
    return;
  }
  for (const file of files) {
    try {
      const scene = await loadGenerated(file);
      if (scene.id === wantedId) select(scene);
    } catch (e) {
      console.warn('could not load', file, e);
    }
  }
}

export function initGenerator() {
  $('generate').onclick = () => generate(false);
  $('refine').onclick = () => generate(true);
}
