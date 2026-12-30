// Text-to-speech with Piper: offline neural voices in 60+ languages. Voice models download on first use.
import { readFile, writeFile, mkdir, rename } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import path from 'node:path';
import { DIRS, PYTHON } from './config.js';
import { HttpError } from './http.js';
import { run } from './process.js';

const VOICE_HUB = 'https://huggingface.co/rhasspy/piper-voices/resolve/main/';
let catalog;

async function download(url, dest) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`download failed (${res.status}): ${url}`);
  // write to a temporary name so an interrupted download is never mistaken for a complete file
  await writeFile(dest + '.part', Buffer.from(await res.arrayBuffer()));
  await rename(dest + '.part', dest);
}

async function getCatalog() {
  if (catalog) return catalog;
  const file = path.join(DIRS.voices, 'voices.json');
  await mkdir(DIRS.voices, { recursive: true });
  if (!existsSync(file)) await download(VOICE_HUB + 'voices.json', file);
  catalog = JSON.parse(await readFile(file, 'utf8'));
  return catalog;
}

export async function listVoices() {
  const voices = Object.entries(await getCatalog()).map(([key, voice]) => {
    const { name_english: english, name_native: native, country_english: country } = voice.language;
    const name = native && native !== english ? `${english} (${native})` : english;
    return {
      key,
      language: voice.language.code,
      label: `${name}, ${country}`,
      speaker: voice.name,
      quality: voice.quality,
    };
  });
  return voices.sort((a, b) => a.label.localeCompare(b.label) || a.key.localeCompare(b.key));
}

/** Downloads a voice model (~20–120 MB) the first time it is used. @returns the path of the .onnx model */
async function ensureVoice(key) {
  const entry = (await getCatalog())[key];
  if (!entry) throw new HttpError(400, `unknown voice: ${key}`);
  let model;
  for (const relative of Object.keys(entry.files)) {
    if (!/\.onnx(\.json)?$/.test(relative)) continue;
    const dest = path.join(DIRS.voices, path.basename(relative));
    if (!existsSync(dest)) await download(VOICE_HUB + relative, dest);
    if (relative.endsWith('.onnx')) model = dest;
  }
  return model;
}

/**
 * @param {string} text
 * @param {string} voiceKey
 * @param {{lengthScale?: number}} [options] lengthScale above 1 speaks more slowly
 * @returns {Promise<string>} path of a WAV file; identical requests are served from the cache
 */
export async function synthesize(text, voiceKey, { lengthScale = 1 } = {}) {
  await mkdir(DIRS.ttsCache, { recursive: true });
  const pace = lengthScale === 1 ? '' : `\n${lengthScale}`;
  const hash = createHash('sha1').update(`${voiceKey}\n${text}${pace}`).digest('hex');
  const out = path.join(DIRS.ttsCache, `${hash}.wav`);
  if (existsSync(out)) return out;
  const model = await ensureVoice(voiceKey);
  const partial = `${out}.part.wav`;
  const args = ['-m', 'piper', '-m', model, '-f', partial, '--length-scale', String(lengthScale)];
  const { code, stderr } = await run(PYTHON, args, {
    input: text,
    env: { ...process.env, PYTHONPATH: DIRS.pythonDeps },
  });
  if (code !== 0) throw new Error(`Piper failed: ${stderr.slice(-400)}`);
  await rename(partial, out);
  return out;
}
