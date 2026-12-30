// Paths and settings shared by the server modules.
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const PORT = Number(process.env.PORT) || 8765;

export const DIRS = {
  generated: path.join(ROOT, 'generated'),
  manga: path.join(ROOT, 'manga'),
  exports: process.env.EXPORTS_DIR || path.join(ROOT, 'exports'), // tests point this at a temporary folder
  voices: path.join(ROOT, 'voices'),
  ttsCache: path.join(ROOT, 'tts-cache'),
  pythonDeps: path.join(ROOT, '.pydeps'),
};

/** Must be the Python that installed .pydeps (see README). */
export const PYTHON = process.env.PIPER_PYTHON || 'python3';

/** Only these top-level entries are served to the browser; everything else (server code, .git, models) is private. */
export const PUBLIC_ENTRIES = new Set([
  'index.html',
  'manga.html',
  'src',
  'generated',
  'manga',
  'exports',
  'tests',
  'shots',
]);

/**
 * Loads a server module that not every copy of the project includes (Manga Studio, the Schedule page).
 * @param {string} relative path under server/, e.g. 'manga.js'
 * @returns {Promise<object | null>} the module, or null when its file is absent
 */
export async function optionalModule(relative) {
  const file = path.join(ROOT, 'server', relative);
  return existsSync(file) ? import(pathToFileURL(file).href) : null;
}
