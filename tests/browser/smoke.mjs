// Browser smoke test: starts its own server on a spare port, opens tests/browser/smoke.html in headless Chrome,
// and fails if any scene does not render or any export path does not produce a playable MP4.
//
//   npm run smoke          (CDP_GPU=1 npm run smoke to use the GPU, like a normal Chrome window)
import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { launch } from './browser.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const PORT = 8700 + Math.floor(Math.random() * 90);
const BASE = `http://localhost:${PORT}`;

// exports made by the test go to a temporary folder, not the user's exports/
const exportsDir = await mkdtemp(path.join(tmpdir(), 'smoke-exports-'));
const server = spawn('node', ['server.js'], {
  cwd: ROOT,
  env: { ...process.env, PORT: String(PORT), EXPORTS_DIR: exportsDir },
  stdio: 'ignore',
});
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function waitForServer() {
  for (let i = 0; i < 50; i++) {
    try {
      if ((await fetch(BASE)).ok) return;
    } catch {
      // not listening yet
    }
    await sleep(200);
  }
  throw new Error('the server did not start');
}

let page;
let exitCode = 1;
try {
  await waitForServer();
  const consoleLines = [];
  page = await launch({ onConsole: (line) => consoleLines.push(line) });
  await page.goto(`${BASE}/tests/browser/smoke.html`);
  await page.waitFor('window.report', 180000);
  const report = await page.evaluate('window.report');

  console.log(`scenes rendered: ${report.scenes.length}`);
  for (const e of report.exports) {
    const size = e.error ? e.error : `${e.width}x${e.height}, ${e.duration.toFixed(2)}s`;
    console.log(
      `export ${e.label}: ${e.frames} frames on ${e.threads} thread(s) in ${e.seconds.toFixed(1)}s, ${(e.bytes / 1024).toFixed(0)} KB, plays as ${size}`,
    );
  }
  // The app itself: every scene is listed, playback advances, and the per-scene download button exports.
  const expectedScenes = report.scenes.length;
  await page.goto(`${BASE}/#walk`);
  await page.waitFor(`document.querySelectorAll('#scenes .scene').length >= ${expectedScenes}`, 60000);
  const app = await page.evaluate(`(async () => {
    const text = (id) => document.getElementById(id).textContent;
    const seconds = () => parseFloat(text('time').replace('t = ', ''));
    const before = seconds();
    await new Promise((resolve) => setTimeout(resolve, 700));
    const advanced = seconds() !== before;
    document.querySelector('#scenes .scene[data-id=fish]').click();
    const selected = document.querySelector('#scenes .scene.active')?.dataset.id;
    document.querySelector('#scenes .scene[data-id=walk]').nextElementSibling.click();
    for (let i = 0; i < 240 && !/Download|failed/.test(text('download')); i++) await new Promise((resolve) => setTimeout(resolve, 250));
    return { advanced, selected, note: text('note').slice(0, 40), exported: text('download'), exportsListed: document.querySelectorAll('#exports .export-row').length };
  })()`);
  console.log(
    `app: ${expectedScenes} scenes listed, playback ${app.advanced ? 'advances' : 'STUCK'}, selecting works: ${app.selected === 'fish'}`,
  );
  console.log(`app export: ${app.exported.slice(0, 140)}`);
  if (!app.advanced) report.failures.push('app: playback time does not advance');
  if (app.selected !== 'fish') report.failures.push(`app: clicking a scene selected "${app.selected}"`);
  if (!/^Download walk-.*made in/.test(app.exported))
    report.failures.push(`app: download button did not export: ${app.exported}`);
  if (!app.exportsListed) report.failures.push('app: the exported-videos list is empty after an export');

  // Manga Studio (not in every copy of the project): the saved sample story opens and every page is drawn
  if (existsSync(path.join(ROOT, 'manga.html'))) {
    await page.goto(`${BASE}/manga.html`);
    await page.waitFor(`document.querySelectorAll('#pages canvas').length > 1`, 60000);
    await page.waitFor(
      `(() => { const all = [...document.querySelectorAll('#pages canvas')]; const last = all.at(-1).getContext('2d').getImageData(620, 1720, 1, 1).data; return last[3] === 255; })()`,
      60000,
    );
    const manga = await page.evaluate(`(() => {
      const pages = [...document.querySelectorAll('#pages canvas')];
      const inked = pages.filter((c) => {
        const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
        let black = 0;
        for (let i = 0; i < d.length; i += 4 * 211) if (d[i] < 40) black++;
        return black > 50;
      }).length;
      return { pages: pages.length, inked, title: document.getElementById('title').firstChild.textContent, pdfReady: !document.getElementById('pdf').disabled };
    })()`);
    console.log(
      `manga: "${manga.title}", ${manga.inked} of ${manga.pages} pages drawn, PDF button ${manga.pdfReady ? 'ready' : 'DISABLED'}`,
    );
    if (manga.inked !== manga.pages)
      report.failures.push(`manga: only ${manga.inked} of ${manga.pages} pages were drawn`);
    if (!manga.pdfReady) report.failures.push('manga: the PDF button is disabled with a story open');
  } else {
    console.log('manga: not in this copy of the project, skipped');
  }

  // a fallback from workers to the main thread is logged as a console warning; surface those
  consoleLines.filter((l) => /exception|export:/.test(l)).forEach((l) => console.log(l));
  if (report.failures.length) {
    console.error(`\n${report.failures.length} failure(s):`);
    report.failures.forEach((f) => console.error(`  ✖ ${f}`));
  } else {
    console.log('\nsmoke test passed');
    exitCode = 0;
  }
} catch (e) {
  console.error(`smoke test could not run: ${e.message}`);
} finally {
  await page?.close();
  server.kill();
  await rm(exportsDir, { recursive: true, force: true });
}
process.exit(exitCode);
