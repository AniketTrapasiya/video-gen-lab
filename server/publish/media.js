// Video checks and the one conversion Instagram needs: our browser exports carry Opus sound,
// and Instagram only takes AAC. ffmpeg does that without touching the picture (-c:v copy).
import { spawn, execFile } from 'node:child_process';
import { open, mkdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { DATA_DIR, DIRS } from './store.js';

let ffmpegPath;
export async function findFfmpeg() {
  if (ffmpegPath !== undefined) return ffmpegPath;
  const candidates = [process.env.FFMPEG, 'ffmpeg', path.join(DATA_DIR, 'bin', 'ffmpeg')].filter(Boolean);
  for (const c of candidates) {
    const ok = await new Promise((r) => execFile(c, ['-version'], { timeout: 5000 }, (err) => r(!err)));
    if (ok) return (ffmpegPath = c);
  }
  return null; // not cached: the user may install it while the server runs
}

/** Reads the MP4's top-level boxes, then names the codecs listed in its moov box. */
export async function codecs(file) {
  const { size } = await stat(file);
  const fh = await open(file, 'r');
  try {
    let pos = 0;
    let moov = null;
    const head = Buffer.alloc(16);
    while (pos + 8 <= size) {
      await fh.read(head, 0, 16, pos);
      let len = head.readUInt32BE(0);
      const type = head.toString('latin1', 4, 8);
      let hdr = 8;
      if (len === 1) {
        len = Number(head.readBigUInt64BE(8));
        hdr = 16;
      } else if (len === 0) len = size - pos;
      if (len < hdr) break;
      if (type === 'moov') {
        const body = Buffer.alloc(Math.min(len - hdr, 64 * 1024 * 1024));
        await fh.read(body, 0, body.length, pos + hdr);
        moov = body.toString('latin1');
        break;
      }
      pos += len;
    }
    if (!moov) return { video: 'unknown', audio: 'unknown' };
    const has = (tag) => moov.includes(tag);
    let video = 'unknown';
    if (has('avc1') || has('avc3')) video = 'H.264';
    else if (has('hvc1') || has('hev1')) video = 'HEVC';
    else if (has('vp09')) video = 'VP9';
    else if (has('av01')) video = 'AV1';
    const audio = has('Opus') ? 'Opus' : has('mp4a') ? 'AAC' : has('soun') ? 'other' : 'none';
    return { video, audio };
  } finally {
    await fh.close();
  }
}

/** Returns a file Instagram will accept: the original, or a copy with AAC sound. */
export async function instagramReady(file, report) {
  const c = await codecs(file);
  if (c.video !== 'H.264' && c.video !== 'HEVC' && c.video !== 'unknown')
    throw new Error(`Instagram needs H.264 or HEVC video; this file is ${c.video}.`);
  if (c.audio !== 'Opus') return file;
  const ffmpeg = await findFfmpeg();
  if (!ffmpeg)
    throw new Error(
      'This video has Opus sound, which Instagram rejects. Install ffmpeg (sudo apt install ffmpeg) and try again: the screen then converts the sound to AAC automatically.',
    );
  await mkdir(DIRS.converted, { recursive: true });
  const out = path.join(DIRS.converted, path.basename(file, path.extname(file)) + '-aac.mp4');
  const fresh = await stat(out)
    .then((o) => stat(file).then((i) => o.mtimeMs > i.mtimeMs))
    .catch(() => false);
  if (fresh) return out;
  report({ message: 'Converting the sound to AAC for Instagram…' });
  await new Promise((resolve, reject) => {
    const p = spawn(
      ffmpeg,
      [
        '-y',
        '-v',
        'error',
        '-i',
        file,
        '-map',
        '0:v:0',
        '-map',
        '0:a:0?',
        '-c:v',
        'copy',
        '-c:a',
        'aac',
        '-b:a',
        '192k',
        '-ar',
        '48000',
        '-movflags',
        '+faststart',
        out,
      ],
      { stdio: ['ignore', 'ignore', 'pipe'] },
    );
    let err = '';
    p.stderr.on('data', (d) => (err += d));
    p.on('error', reject);
    p.on('close', (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg failed: ${err.slice(-400)}`))));
  });
  return out;
}
