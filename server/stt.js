// Offline speech-to-text with Vosk (tools/stt.py). The language model downloads on first use.
import path from 'node:path';
import { ROOT, DIRS, PYTHON } from './config.js';
import { HttpError } from './http.js';
import { run } from './process.js';

/**
 * @param {string} language two-letter code, e.g. 'hi'
 * @param {Buffer} pcm raw 16 kHz mono signed 16-bit audio
 * @returns {Promise<{text: string}>}
 */
export async function transcribe(language, pcm) {
  const { stdout, stderr } = await run(PYTHON, [path.join(ROOT, 'tools/stt.py'), language], {
    input: pcm,
    env: { ...process.env, PYTHONPATH: DIRS.pythonDeps },
    timeoutMs: 30 * 60 * 1000,
    timeoutMessage: 'speech recognition timed out (a slow model download resumes on the next try)',
  });
  let result;
  try {
    result = JSON.parse(stdout);
  } catch {
    throw new Error(`speech recognition failed: ${stderr.slice(-300)}`);
  }
  if (result.error) throw new HttpError(400, result.error);
  return result;
}
