// Small HTTP helpers: JSON responses, request bodies with size limits, and static files.
import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { pipeline } from 'node:stream/promises';
import path from 'node:path';
import { ROOT, PUBLIC_ENTRIES } from './config.js';

const MIME = {
  '.html': 'text/html',
  '.js': 'text/javascript',
  '.mjs': 'text/javascript',
  '.css': 'text/css',
  '.json': 'application/json',
  '.png': 'image/png',
  '.wav': 'audio/wav',
  '.mp4': 'video/mp4',
};

/** Thrown by route handlers to answer with a specific status and `{ error }` body. */
export class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

export function sendJson(res, status, body) {
  res.writeHead(status, { 'content-type': 'application/json' });
  res.end(JSON.stringify(body));
}

export async function readBuffer(req, maxBytes) {
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > maxBytes) throw new HttpError(413, 'request body is too large');
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

export async function readJson(req, maxBytes = 5 * 1024 * 1024) {
  const text = (await readBuffer(req, maxBytes)).toString('utf8');
  try {
    return JSON.parse(text || '{}');
  } catch {
    throw new HttpError(400, 'request body is not valid JSON');
  }
}

/**
 * Maps a URL path to a file the browser may read, or null.
 * Rejects anything outside the project and anything not under a public entry.
 */
export function resolvePublicFile(pathname) {
  let relative;
  try {
    relative = decodeURIComponent(pathname === '/' ? '/index.html' : pathname);
  } catch {
    return null;
  }
  const file = path.resolve(ROOT, '.' + relative);
  if (!file.startsWith(ROOT + path.sep)) return null;
  const [top] = path.relative(ROOT, file).split(path.sep);
  return PUBLIC_ENTRIES.has(top) ? file : null;
}

/**
 * Sends a public file. Honours Range requests, so the browser can seek inside long videos
 * without downloading them whole.
 */
export async function serveStatic(req, res, pathname) {
  const file = resolvePublicFile(pathname);
  if (!file) throw new HttpError(403, 'forbidden');
  let info;
  try {
    info = await stat(file);
  } catch (e) {
    if (e.code === 'ENOENT') throw new HttpError(404, 'not found');
    throw e;
  }
  if (!info.isFile()) throw new HttpError(404, 'not found');

  const headers = {
    'content-type': MIME[path.extname(file)] || 'application/octet-stream',
    'cache-control': 'no-store', // scene and app modules change while the page is open
    'accept-ranges': 'bytes',
  };
  const range = parseRange(req.headers.range, info.size);
  if (range === 'invalid') {
    res.writeHead(416, { 'content-range': `bytes */${info.size}` });
    res.end();
    return;
  }
  const { start, end } = range || { start: 0, end: info.size - 1 };
  if (range) headers['content-range'] = `bytes ${start}-${end}/${info.size}`;
  headers['content-length'] = info.size === 0 ? 0 : end - start + 1;
  res.writeHead(range ? 206 : 200, headers);
  if (req.method === 'HEAD' || info.size === 0) {
    res.end();
    return;
  }
  await pipeline(createReadStream(file, { start, end }), res).catch((e) => {
    // the browser closing the connection mid-file (seeking, leaving the page) is not an error
    if (e.code !== 'ERR_STREAM_PREMATURE_CLOSE' && e.code !== 'ECONNRESET') throw e;
  });
}

/**
 * @returns {{start: number, end: number} | null | 'invalid'} null when there is no usable Range header
 */
export function parseRange(header, size) {
  const match = /^bytes=(\d*)-(\d*)$/.exec(header || '');
  if (!match || (match[1] === '' && match[2] === '')) return null;
  let start;
  let end;
  if (match[1] === '') {
    // "bytes=-500": the last 500 bytes
    start = Math.max(0, size - Number(match[2]));
    end = size - 1;
  } else {
    start = Number(match[1]);
    end = match[2] === '' ? size - 1 : Math.min(Number(match[2]), size - 1);
  }
  return start > end || start >= size ? 'invalid' : { start, end };
}
