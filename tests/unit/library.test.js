import { test } from 'node:test';
import assert from 'node:assert/strict';
import { describe, latest, library } from '../../src/library/catalog.js';

test('a file is named after its series and what it is', () => {
  assert.deepEqual(describe('hollow-collector-part1.mp4'), {
    series: 'hollow-collector',
    seriesTitle: 'The Hollow Collector',
    title: 'Part 1',
    old: false,
    note: '',
  });
  assert.equal(describe('hollow-collector-short-4-frost-saint.mp4').title, 'Short 4: Frost saint');
  assert.equal(describe('hollow-collector-reel-2-betrayal.mp4').title, 'Reel 2: Betrayal (under a minute)');
  assert.equal(describe('hollow-collector-motion-test-lyra-3d.mp4').title, 'Motion test: Lyra 3d');
  assert.equal(describe('hollow-collector-part2.mp4').title, 'Part 2');
  assert.equal(describe('hollow-collector-part2-short-1-the-doors.mp4').title, 'Part 2, Short 1: The doors');
  assert.equal(describe('hollow-collector-part2-reel-3-oriel.mp4').title, 'Part 2, Reel 3: Oriel (under a minute)');
  assert.equal(describe('rain-song.mp4').title, 'Rain Song');
});

test('an earlier version stays in its series, marked as old', () => {
  const old = describe('rank-zero-part1.mp4');
  assert.equal(old.series, 'hollow-collector');
  assert.equal(old.old, true);
  assert.match(old.note, /Rank Zero/);
});

test('a file ending in -v1 is the earlier version of the same video', () => {
  const v1 = describe('hollow-collector-part2-short-4-seal-stone-v1.mp4');
  assert.equal(v1.title, 'Part 2, Short 4: Seal stone (earlier version)');
  assert.equal(v1.old, true);
  assert.equal(v1.series, 'hollow-collector');
  assert.equal(describe('hollow-collector-part2-short-4-seal-stone.mp4').old, false);
});

test('a file nobody described is still shown', () => {
  assert.deepEqual(describe('my-holiday-clip.mp4'), {
    series: 'other',
    seriesTitle: 'Other videos',
    title: 'My holiday clip',
    old: false,
    note: '',
  });
});

test('series and videos come newest first', () => {
  const files = [
    { name: 'candy-run.mp4', size: 1, time: 10 },
    { name: 'rank-zero-part1.mp4', size: 1, time: 20 },
    { name: 'hollow-collector-part1.mp4', size: 1, time: 30 },
    { name: 'rain-song.mp4', size: 1, time: 25 },
  ];
  const groups = library(files);
  assert.deepEqual(
    groups.map((g) => g.id),
    ['hollow-collector', 'rain-song', 'candy-run'],
  );
  assert.deepEqual(
    groups[0].videos.map((v) => v.name),
    ['hollow-collector-part1.mp4', 'rank-zero-part1.mp4'],
  );
});

test('the latest list is the newest release, without older versions', () => {
  const hour = 3600 * 1000;
  const files = [
    { name: 'rank-zero-part1.mp4', size: 1, time: 100 * hour },
    { name: 'hollow-collector-reel-1-hook.mp4', size: 1, time: 99 * hour },
    { name: 'hollow-collector-part1.mp4', size: 1, time: 98 * hour },
    { name: 'candy-run.mp4', size: 1, time: 10 * hour },
  ];
  assert.deepEqual(
    latest(files).map((v) => v.name),
    ['hollow-collector-reel-1-hook.mp4', 'hollow-collector-part1.mp4'],
  );
  assert.deepEqual(latest([]), []);
});
