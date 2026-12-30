// Keys for the online voice services used to dub the stories (ElevenLabs, Sarvam). Each key is a plain text file in
// the config folder, mode 600, which the voice scripts (shots/*/voice.py) read directly.
import { chmod, mkdir, readFile, rename, unlink, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { CONFIG_DIR } from './store.js';

export const SERVICES = {
  elevenlabs: { name: 'ElevenLabs', file: path.join(CONFIG_DIR, 'elevenlabs-key.txt') },
  sarvam: { name: 'Sarvam', file: path.join(CONFIG_DIR, 'sarvam-key.txt') },
};

async function read(service) {
  try {
    return (await readFile(SERVICES[service].file, 'utf8')).trim() || null;
  } catch {
    return null;
  }
}

/** Asks the service whether the key works. Returns a short description, or throws when the key is refused. */
async function check(service, key) {
  if (service === 'elevenlabs') {
    const res = await fetch('https://api.elevenlabs.io/v1/user/subscription', { headers: { 'xi-api-key': key } });
    const body = await res.json().catch(() => ({}));
    if (res.ok) return `${body.tier || 'plan'} plan · ${body.character_count ?? '?'} / ${body.character_limit ?? '?'} credits used`;
    const status = body?.detail?.status || '';
    if (status === 'invalid_api_key' || (res.status === 401 && !/permission/i.test(status))) throw new Error('ElevenLabs refused this key.');
    return 'saved (this key may not read the plan, which is fine)';
  }
  // Sarvam has no "who am I" call, so speak one short word (a few characters of credit)
  const res = await fetch('https://api.sarvam.ai/text-to-speech', {
    method: 'POST',
    headers: { 'api-subscription-key': key, 'content-type': 'application/json' },
    body: JSON.stringify({ text: 'नमस्ते', language_code: 'hi-IN', model: 'bulbul:v3' }),
  });
  if (res.status === 401 || res.status === 403) throw new Error('Sarvam refused this key.');
  return res.ok ? 'key works' : `saved (Sarvam answered ${res.status} to the test word)`;
}

export async function status() {
  const out = {};
  for (const s of Object.keys(SERVICES)) out[s] = { saved: Boolean(await read(s)) };
  return out;
}

export async function save(service, key) {
  if (!SERVICES[service]) throw new Error('unknown voice service');
  key = String(key || '').trim();
  if (key.length < 16 || /\s/.test(key)) throw new Error(`That does not look like a ${SERVICES[service].name} API key.`);
  const note = await check(service, key);
  const file = SERVICES[service].file;
  await mkdir(path.dirname(file), { recursive: true, mode: 0o700 });
  const tmp = `${file}.${process.pid}.tmp`;
  await writeFile(tmp, key + '\n', { mode: 0o600 });
  await chmod(tmp, 0o600);
  await rename(tmp, file);
  return note;
}

export async function forget(service) {
  if (!SERVICES[service]) throw new Error('unknown voice service');
  await unlink(SERVICES[service].file).catch(() => {});
}
