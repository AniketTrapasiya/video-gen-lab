// The contract every scene must keep: render(ctx, t, W, H) is a pure function of t and never throws.
// That is what makes frame-exact export and parallel rendering possible.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdir } from 'node:fs/promises';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import { recordingContext } from './recording-context.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const W = 1280;
const H = 720;

async function sceneFiles(dir) {
  const names = await readdir(path.join(ROOT, dir)).catch(() => []);
  return names.filter((n) => n.endsWith('.js')).map((n) => path.join(dir, n));
}

function renderLog(scene, t) {
  const { ctx, calls } = recordingContext(W, H);
  scene.render(ctx, t, W, H);
  return JSON.stringify(calls);
}

const files = [
  ...(await sceneFiles('src/scenes')),
  ...(await sceneFiles('src/film/scenes')),
  ...(await sceneFiles('generated')),
];

for (const file of files) {
  test(`scene ${file}`, async (t) => {
    const scene = (await import(pathToFileURL(path.join(ROOT, file)).href)).default;

    await t.test('has the scene shape', () => {
      assert.equal(typeof scene.render, 'function');
      assert.equal(typeof scene.title, 'string');
      assert.ok(scene.duration > 0, 'duration must be a positive number of seconds');
    });

    const times = [
      0,
      0.033,
      scene.duration * 0.25,
      scene.duration * 0.5,
      scene.duration * 0.75,
      scene.duration - 0.034,
    ];

    await t.test('draws something at every sampled time without throwing', () => {
      for (const time of times) assert.ok(renderLog(scene, time).length > 2, `nothing drawn at t=${time}`);
    });

    await t.test('is a pure function of time (same t gives the same frame)', () => {
      const first = times.map((time) => renderLog(scene, time));
      // render other moments in between, so hidden state carried across frames would show up
      renderLog(scene, scene.duration * 0.9);
      renderLog(scene, 0);
      const second = [...times]
        .reverse()
        .map((time) => renderLog(scene, time))
        .reverse();
      for (const [i, time] of times.entries())
        assert.equal(second[i], first[i], `frame at t=${time} changed between renders`);
    });
  });
}
