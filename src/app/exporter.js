// MP4 export buttons and the list of exported videos.
import { $ } from './dom.js';
import { exportMp4, titleCard } from '../lib/export/index.js';
import { W, H, currentScene, hold, isRecording } from './player.js';
import { allScenes } from './sidebar.js';

let exporting = false;
const say = (message) => ($('download').textContent = message);

async function sceneSegment(scene) {
  return {
    title: scene.title,
    duration: scene.duration,
    render: (ctx, t, w, h) => scene.render(ctx, t, w, h),
    audio: scene.renderAudio ? await scene.renderAudio() : null,
    // lets export workers load the scene themselves and render in parallel
    source: scene.url ? { kind: 'scene', url: scene.url, snapshot: scene.snapshot?.() } : null,
  };
}

function setButtonsDisabled(disabled) {
  document.querySelectorAll('#export, #export-all, #export-film, #scenes .dl').forEach((b) => (b.disabled = disabled));
}

function describe(out, name, seconds, saved) {
  const audio = out.audioCodec ? ` + ${out.audioCodec.toUpperCase()}` : '';
  const threads = `${out.threads} thread${out.threads > 1 ? 's' : ''}`;
  const size = (out.blob.size / 1e6).toFixed(1);
  return (
    `${out.duration.toFixed(1)}s video, ${out.frames} frames, ${size} MB, ${out.width}×${out.height} H.264${audio}, ` +
    `made in ${seconds.toFixed(1)}s on ${threads}${saved ? ` · saved to exports/${name}` : ''}`
  );
}

/** Keeps a copy on disk next to the app. The download link works even if this fails. */
async function saveOnServer(name, blob) {
  try {
    return (await fetch(`/api/export?name=${name}`, { method: 'POST', body: blob })).ok;
  } catch {
    return false;
  }
}

/**
 * @param {object[]} scenes one scene, or several to join with title cards
 * @param {{name: string, download?: boolean, cards?: boolean}} options `download` saves the file without a
 *   second click; `cards: false` joins the scenes directly, as one continuous film
 */
async function exportScenes(scenes, { name, download = false, cards = scenes.length > 1 }) {
  if (exporting || isRecording()) return;
  exporting = true;
  setButtonsDisabled(true);
  hold(true);
  try {
    const segments = [];
    for (const [i, scene] of scenes.entries()) {
      if (cards) {
        const card = { title: scene.title, index: i + 1, count: scenes.length };
        segments.push({ ...titleCard(card.title, card.index, card.count), source: { kind: 'title', ...card } });
      }
      segments.push(await sceneSegment(scene));
    }
    const started = performance.now();
    const out = await exportMp4(segments, { W, H, preset: $('export-size').value, onProgress: say });
    const file = `${name}-${Date.now().toString(36)}.mp4`;
    const saved = await saveOnServer(file, out.blob);
    const seconds = (performance.now() - started) / 1000;
    const url = URL.createObjectURL(out.blob);
    $('download').innerHTML =
      `<a href="${url}" download="${file}">Download ${file}</a> ` +
      `<span class="stat">${describe(out, file, seconds, saved)}</span>`;
    if (download) $('download').querySelector('a').click();
    refreshExports();
  } catch (e) {
    say(`Export failed: ${e.message}`);
    console.error(e);
  } finally {
    exporting = false;
    setButtonsDisabled(false);
    hold(false);
  }
}

export function exportScene(scene, options = {}) {
  if (scene.exportable === false) {
    return say('Live microphone mode cannot be exported. Switch to a voice or an uploaded file first.');
  }
  return exportScenes([scene], { name: scene.id, ...options });
}

const exportAll = () =>
  exportScenes(
    allScenes().filter((s) => s.exportable !== false && !s.id.startsWith('film-')),
    { name: 'all-scenes' },
  );

/** Joins the film's scenes into one continuous MP4, with no title cards between them. */
export function exportFilm(scenes, title) {
  const name = title.toLowerCase().replace(/[^a-z0-9]+/g, '-');
  return exportScenes(scenes, { name, download: true, cards: false });
}

/** Lists everything in exports/, newest first, so past videos stay downloadable. */
export async function refreshExports() {
  try {
    const files = await (await fetch('/api/exports')).json();
    const row = (f) =>
      `<div class="export-row"><a href="/exports/${f.name}" target="_blank" title="Play">${f.name}</a>` +
      `<span class="stat">${(f.size / 1e6).toFixed(1)} MB</span>` +
      `<a class="dl" href="/exports/${f.name}" download="${f.name}" title="Download">⬇</a></div>`;
    $('exports').innerHTML = files.length
      ? files.map(row).join('')
      : '<div class="stat">Nothing exported yet. Use ⬇ next to a scene.</div>';
  } catch {
    $('exports').textContent = '';
  }
}

export function initExporter() {
  $('export').onclick = () => exportScene(currentScene());
  $('export-all').onclick = exportAll;
  refreshExports();
}
