// Where the publisher keeps things. Secrets live outside the repository, readable only by this user.
import { chmod, mkdir, readFile, writeFile, rename } from 'node:fs/promises';
import { homedir } from 'node:os';
import path from 'node:path';
import { DIRS as APP_DIRS } from '../config.js';

export const CONFIG_DIR = process.env.PUBLISHER_CONFIG || path.join(homedir(), '.config', 'video-gen-lab');
export const DATA_DIR = process.env.PUBLISHER_DATA || path.join(homedir(), '.local', 'share', 'video-gen-lab');

export const FILES = {
  youtubeClient: path.join(CONFIG_DIR, 'youtube-client.json'), // shared with tools/youtube.mjs
  youtubeToken: path.join(CONFIG_DIR, 'youtube-token.json'),
  instagram: path.join(CONFIG_DIR, 'instagram-token.json'),
  history: path.join(DATA_DIR, 'publish-history.json'),
};

/** Extra YouTube channels are keyed by channel id; 'main' is the original sign-in (shared with tools/youtube.mjs). */
export const CHANNEL_ID = /^UC[\w-]{22}$/;
export function youtubeTokenFile(account = 'main') {
  if (account === 'main') return FILES.youtubeToken;
  if (!CHANNEL_ID.test(account)) throw new Error(`unknown YouTube account "${account}"`);
  return path.join(CONFIG_DIR, `youtube-token-${account}.json`);
}

export const DIRS = {
  exports: APP_DIRS.exports,
  uploads: path.join(APP_DIRS.exports, 'publish-uploads'), // files chosen from the computer in the browser
  converted: path.join(DATA_DIR, 'publish-converted'), // Instagram copies with AAC sound
};

export async function readJsonFile(file, fallback = null) {
  try {
    return JSON.parse(await readFile(file, 'utf8'));
  } catch {
    return fallback;
  }
}

/** Writes atomically; `secret` files get mode 600. */
export async function writeJsonFile(file, value, { secret = false } = {}) {
  await mkdir(path.dirname(file), { recursive: true, mode: 0o700 });
  const tmp = `${file}.${process.pid}.tmp`;
  await writeFile(tmp, JSON.stringify(value, null, 2), { mode: secret ? 0o600 : 0o644 });
  if (secret) await chmod(tmp, 0o600);
  await rename(tmp, file);
}
