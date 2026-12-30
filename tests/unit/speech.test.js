import { test } from 'node:test';
import assert from 'node:assert/strict';
import { textToPhonemes, mouthKeyframes, VISEMES } from '../../src/lib/speech.js';
import { analyseVoice, mouthAt } from '../../src/lib/mouthtrack.js';

const symbols = (text) =>
  textToPhonemes(text)
    .map((p) => p.ph)
    .join(' ');

test('textToPhonemes handles digraphs, doubled letters and silent e', () => {
  assert.equal(symbols('ship'), 'SH IY P .');
  assert.equal(symbols('hello'), 'H EH L AO .');
  assert.equal(symbols('make'), 'M AA K .');
});

test('phoneme timings are contiguous and increasing', () => {
  const phs = textToPhonemes('Watch my lips move. Can you hear me?');
  phs.forEach((p, i) => {
    assert.ok(p.t1 > p.t0);
    if (i) assert.ok(Math.abs(p.t0 - phs[i - 1].t1) < 1e-9);
  });
  assert.ok(
    phs.some((p) => p.question),
    'the question should be marked for rising pitch',
  );
  assert.ok(!phs[0].question, 'the first sentence is not a question');
});

test('mouthKeyframes gives one known viseme per phoneme plus a rest frame', () => {
  const phs = textToPhonemes('hello there');
  const frames = mouthKeyframes(phs);
  assert.equal(frames.length, phs.length + 1);
  for (const p of phs) assert.ok(VISEMES[p.v], `unknown viseme ${p.v}`);
});

// 1 s of silence, then 1 s of a loud 300 Hz tone
function testBuffer() {
  const sampleRate = 16000;
  const data = new Float32Array(sampleRate * 2);
  for (let i = sampleRate; i < data.length; i++) data[i] = 0.6 * Math.sin((2 * Math.PI * 300 * i) / sampleRate);
  return { sampleRate, duration: 2, getChannelData: () => data };
}

test('analyseVoice opens the jaw for sound and keeps it shut for silence', () => {
  const track = analyseVoice(testBuffer());
  assert.equal(track.fps, 60);
  assert.ok(mouthAt(track, 0.4).jaw < 0.05, 'silent part should be closed');
  assert.ok(mouthAt(track, 1.5).jaw > 0.5, 'loud part should be open');
});

test('analyseVoice progress rises from 0 to 1 with the spoken audio', () => {
  const { frames } = analyseVoice(testBuffer());
  frames.forEach((f, i) => i && assert.ok(f.progress >= frames[i - 1].progress));
  assert.ok(frames[10].progress < 0.01);
  assert.ok(Math.abs(frames.at(-1).progress - 1) < 1e-6);
});
