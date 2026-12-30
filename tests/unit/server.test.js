import { test } from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { readFile } from 'node:fs/promises';
import { ROOT } from '../../server/config.js';
import { parseRange, resolvePublicFile } from '../../server/http.js';
import { extractModule, slug, sceneFileName, userMessage } from '../../server/generate.js';
import { run } from '../../server/process.js';

test('resolvePublicFile serves the app and nothing private', () => {
  assert.equal(resolvePublicFile('/'), path.join(ROOT, 'index.html'));
  assert.equal(resolvePublicFile('/src/main.js'), path.join(ROOT, 'src/main.js'));
  assert.equal(resolvePublicFile('/generated/a%20b.js'), path.join(ROOT, 'generated/a b.js'));
  for (const blocked of [
    '/server.js',
    '/server/generate.js',
    '/package.json',
    '/.git/config',
    '/.pydeps/piper/__init__.py',
    '/node_modules/mp4-muxer/package.json',
    '/voices/voices.json',
    '/../etc/passwd',
    '/src/../../etc/passwd',
    '/src/../server.js',
    '/%2e%2e/%2e%2e/etc/passwd',
    '/%E0%A4%A',
  ]) {
    assert.equal(resolvePublicFile(blocked), null, `${blocked} must not be served`);
  }
});

test('extractModule takes the code out of a fenced reply', () => {
  const code = 'export default { render() {} };';
  assert.equal(extractModule('Here you go:\n```js\n' + code + '\n```\nEnjoy.'), code);
  assert.equal(extractModule('```javascript\n' + code + '\n```'), code);
  assert.equal(extractModule(code), code);
  assert.throws(() => extractModule('Sorry, I cannot do that.'), /did not return a scene module/);
});

test('slug makes a safe, short file stem', () => {
  assert.equal(slug('A Cat, chasing: a BUTTERFLY!'), 'a-cat-chasing-a-butterfly');
  assert.equal(slug('नमस्ते'), 'scene');
  assert.ok(slug('x'.repeat(200)).length <= 40);
});

test('sceneFileName reuses a valid name and never trusts a path', () => {
  assert.equal(sceneFileName({ prompt: 'red ball', file: 'red-ball-abc.js' }), 'red-ball-abc.js');
  assert.equal(sceneFileName({ prompt: 'red ball' }, 0), 'red-ball-0.js');
  assert.equal(sceneFileName({ prompt: 'red ball', file: '../../server.js' }, 0), 'red-ball-0.js');
});

test('userMessage distinguishes create, refine and repair', () => {
  assert.equal(userMessage({ prompt: 'a fox' }), 'Create a scene: a fox');
  assert.match(userMessage({ prompt: 'make it night', code: 'X' }), /Change it as follows: make it night/);
  assert.match(userMessage({ prompt: 'a fox', code: 'X', error: 'boom' }), /threw an error in the browser:\nboom/);
});

test('run passes stdin through and reports exit codes', async () => {
  const echoed = await run('node', ['-e', 'process.stdin.pipe(process.stdout)'], { input: 'hello' });
  assert.deepEqual(echoed, { code: 0, stdout: 'hello', stderr: '' });
  const failed = await run('node', ['-e', 'process.exit(3)']);
  assert.equal(failed.code, 3);
});

test('run survives a program that exits without reading its input, and enforces the time limit', async () => {
  const early = await run('node', ['-e', 'process.exit(0)'], { input: Buffer.alloc(1024 * 1024) });
  assert.equal(early.code, 0);
  await assert.rejects(
    run('node', ['-e', 'setTimeout(() => {}, 10000)'], { timeoutMs: 200, timeoutMessage: 'too slow' }),
    /too slow/,
  );
  await assert.rejects(run('definitely-not-a-real-program', []), /could not run/);
});

test('the scene prompt keeps its code layout and placeholder (a formatter must not touch it)', async () => {
  const prompt = await readFile(path.join(ROOT, 'server/scene-prompt.txt'), 'utf8');
  assert.ok(prompt.includes('\n  duration: 8,            // seconds, 4-20\n'), 'example shape lost its indentation');
  assert.ok(prompt.includes('\nHard rules:\n- No imports'), 'rule lists must directly follow their headings');
  assert.equal(prompt.split('{{EXAMPLE_SCENE}}').length, 2, 'exactly one example placeholder');
});

test('parseRange understands the forms browsers send, and rejects impossible ones', () => {
  assert.equal(parseRange(undefined, 1000), null);
  assert.equal(parseRange('items=0-5', 1000), null);
  assert.deepEqual(parseRange('bytes=0-', 1000), { start: 0, end: 999 });
  assert.deepEqual(parseRange('bytes=200-299', 1000), { start: 200, end: 299 });
  assert.deepEqual(parseRange('bytes=900-5000', 1000), { start: 900, end: 999 });
  assert.deepEqual(parseRange('bytes=-100', 1000), { start: 900, end: 999 });
  assert.equal(parseRange('bytes=1000-', 1000), 'invalid');
  assert.equal(parseRange('bytes=500-400', 1000), 'invalid');
});
