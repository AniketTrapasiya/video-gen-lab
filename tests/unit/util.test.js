import { test } from 'node:test';
import assert from 'node:assert/strict';
import { clamp, lerp, smooth, lerpColor, rng, keyframes } from '../../src/util.js';

test('clamp keeps values inside the range', () => {
  assert.equal(clamp(-1), 0);
  assert.equal(clamp(2), 1);
  assert.equal(clamp(5, 0, 10), 5);
});

test('lerp and smooth hit their endpoints', () => {
  assert.equal(lerp(10, 20, 0), 10);
  assert.equal(lerp(10, 20, 1), 20);
  assert.equal(smooth(0), 0);
  assert.equal(smooth(1), 1);
  assert.equal(smooth(0.5), 0.5);
});

test('lerpColor blends each channel', () => {
  assert.deepEqual(lerpColor([0, 0, 0], [255, 100, 50], 0.5), [128, 50, 25]);
});

test('rng is deterministic for a seed', () => {
  const a = rng(42);
  const b = rng(42);
  const seqA = [a(), a(), a()];
  assert.deepEqual(seqA, [b(), b(), b()]);
  assert.ok(seqA.every((v) => v >= 0 && v < 1));
});

test('keyframes interpolates numbers and switches labels at the midpoint', () => {
  const frames = [
    { t: 0, label: 'a', x: 0 },
    { t: 2, label: 'b', x: 10 },
  ];
  assert.equal(keyframes(frames, -1).x, 0);
  assert.equal(keyframes(frames, 5).x, 10);
  assert.equal(keyframes(frames, 1).x, 5);
  assert.equal(keyframes(frames, 0.5).label, 'a');
  assert.equal(keyframes(frames, 1.5).label, 'b');
});
