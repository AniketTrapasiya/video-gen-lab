import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  FPS,
  CHUNK_FRAMES,
  PRESETS,
  buildTimeline,
  locate,
  chunkRanges,
  titleCard,
} from '../../src/lib/export/timeline.js';

test('buildTimeline lays segments end to end', () => {
  const timeline = buildTimeline([{ duration: 1.5 }, { duration: 2 }]);
  assert.deepEqual(timeline.spans, [
    { first: 0, frames: 45 },
    { first: 45, frames: 60 },
  ]);
  assert.equal(timeline.totalFrames, 105);
  assert.equal(timeline.duration, 105 / FPS);
});

test('locate maps a global frame to its segment and local time', () => {
  const timeline = buildTimeline([{ duration: 1.5 }, { duration: 2 }]);
  assert.deepEqual(locate(timeline, 0), { index: 0, t: 0 });
  assert.deepEqual(locate(timeline, 44), { index: 0, t: 44 / FPS });
  assert.deepEqual(locate(timeline, 45), { index: 1, t: 0 });
  assert.deepEqual(locate(timeline, 104), { index: 1, t: 59 / FPS });
  assert.throws(() => locate(timeline, 105), RangeError);
  assert.throws(() => locate(timeline, -1), RangeError);
});

test('chunkRanges covers every frame exactly once, in order', () => {
  for (const total of [1, 59, 60, 61, 1140]) {
    const ranges = chunkRanges(total);
    assert.equal(ranges[0].start, 0);
    assert.equal(ranges.at(-1).end, total);
    ranges.forEach((r, i) => {
      assert.equal(r.id, i);
      assert.ok(r.end > r.start && r.end - r.start <= CHUNK_FRAMES);
      if (i) assert.equal(r.start, ranges[i - 1].end);
    });
  }
  assert.deepEqual(chunkRanges(0), []);
});

test('every preset produces even pixel dimensions from the 1280x720 stage', () => {
  for (const [name, preset] of Object.entries(PRESETS)) {
    assert.equal((1280 * preset.scale) % 2, 0, `${name} width`);
    assert.equal((720 * preset.scale) % 2, 0, `${name} height`);
    assert.ok(preset.codecs.length > 0 && preset.bitrate > 0);
  }
});

test('titleCard is a renderable segment', () => {
  const card = titleCard('✨ Demo', 2, 5);
  assert.ok(card.duration > 0);
  assert.equal(typeof card.render, 'function');
});
