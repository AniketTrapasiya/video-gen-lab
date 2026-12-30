// API routes. A handler returns a value to send as JSON, or writes the response itself and returns undefined.
// Handlers throw HttpError for client mistakes; anything else becomes a 500.
import { readFile, writeFile, mkdir, readdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { DIRS, optionalModule } from './config.js';
import { HttpError, readBuffer, readJson } from './http.js';
import { generateScene, sceneFileName } from './generate.js';
import { listVoices, synthesize } from './tts.js';
import { transcribe } from './stt.js';
import { publishRoutes } from './publish/routes.js';

const manga = await optionalModule('manga.js'); // Manga Studio

const MAX_TTS_CHARS = 1500;
const MAX_AUDIO_BYTES = 64 * 1024 * 1024;
const MAX_EXPORT_BYTES = 2 * 1024 * 1024 * 1024;

export const routes = {
  // YouTube and Instagram publishing (Publish Studio); local-only, see server/publish/routes.js
  ...publishRoutes,

  // Body: { prompt } for a new scene, plus { file, code } to refine one, plus { error } to repair one.
  async 'POST /api/generate'(req) {
    const body = await readJson(req);
    if (!body.prompt) throw new HttpError(400, 'prompt is required');
    const code = await generateScene(body);
    const file = sceneFileName(body);
    await mkdir(DIRS.generated, { recursive: true });
    await writeFile(path.join(DIRS.generated, file), code);
    return { file, code };
  },

  async 'GET /api/generated'() {
    const files = await readdir(DIRS.generated).catch(() => []);
    return files.filter((f) => f.endsWith('.js')).sort();
  },

  'GET /api/voices': () => listVoices(),

  // Body: { text, voice }. Responds with a WAV file.
  async 'POST /api/tts'(req, res) {
    const { text, voice } = await readJson(req);
    if (!text || !voice) throw new HttpError(400, 'text and voice are required');
    if (text.length > MAX_TTS_CHARS) throw new HttpError(400, `text is too long (max ${MAX_TTS_CHARS} characters)`);
    const wav = await readFile(await synthesize(text, voice));
    res.writeHead(200, { 'content-type': 'audio/wav' });
    res.end(wav);
  },

  // Body: raw 16 kHz mono 16-bit PCM. Query: lang=hi
  async 'POST /api/stt'(req, _res, url) {
    const language = url.searchParams.get('lang') || '';
    if (!/^[a-z]{2}$/.test(language)) throw new HttpError(400, 'bad language');
    return transcribe(language, await readBuffer(req, MAX_AUDIO_BYTES));
  },

  // Body: the MP4. Query: name=file.mp4. Keeps a copy of every export on disk.
  async 'POST /api/export'(req, _res, url) {
    const name = url.searchParams.get('name') || '';
    if (!/^[a-z0-9-]+\.mp4$/.test(name)) throw new HttpError(400, 'bad file name');
    const data = await readBuffer(req, MAX_EXPORT_BYTES);
    await mkdir(DIRS.exports, { recursive: true });
    await writeFile(path.join(DIRS.exports, name), data);
    return { file: `exports/${name}` };
  },

  // Body: { prompt, pages, language, direction }. Claude writes a storyboard; it is saved in manga/.
  async 'POST /api/manga'(req) {
    if (!manga) throw new HttpError(404, 'Manga Studio is not part of this copy of the project');
    const { file, story } = await manga.generateManga(await readJson(req));
    await mkdir(DIRS.manga, { recursive: true });
    await writeFile(path.join(DIRS.manga, file), JSON.stringify(story, null, 1));
    return { file, story };
  },

  // Saved storyboards, newest first.
  async 'GET /api/manga'() {
    const names = (await readdir(DIRS.manga).catch(() => [])).filter((f) => f.endsWith('.json'));
    const stories = await Promise.all(
      names.map(async (file) => {
        const full = path.join(DIRS.manga, file);
        try {
          const story = JSON.parse(await readFile(full, 'utf8'));
          return {
            file,
            title: story.title,
            subtitle: story.subtitle,
            pages: story.pages.length,
            time: (await stat(full)).mtimeMs,
          };
        } catch {
          return null; // a half-written or hand-edited file that is not valid JSON
        }
      }),
    );
    return stories.filter(Boolean).sort((a, b) => b.time - a.time);
  },

  // Newest first.
  async 'GET /api/exports'() {
    const names = (await readdir(DIRS.exports).catch(() => [])).filter((f) => f.endsWith('.mp4'));
    const files = await Promise.all(
      names.map(async (name) => {
        const info = await stat(path.join(DIRS.exports, name));
        return { name, size: info.size, time: info.mtimeMs };
      }),
    );
    return files.sort((a, b) => b.time - a.time);
  },
};
