// HTTP helpers for the platform APIs: JSON calls with readable errors, and file uploads with progress.
import { createReadStream } from 'node:fs';
import https from 'node:https';

export class ApiError extends Error {
  constructor(service, status, body) {
    super(`${service} said ${status}: ${describe(body)}`);
    this.status = status;
    this.body = body;
  }
}

function describe(body) {
  if (body && typeof body === 'object') {
    const e = body.error;
    if (e && typeof e === 'object')
      return [e.message, e.error_user_msg, e.error_user_title].filter(Boolean).join(' | ') || JSON.stringify(e);
    if (typeof e === 'string') return [e, body.error_description].filter(Boolean).join(': ');
    return JSON.stringify(body).slice(0, 600);
  }
  return String(body).slice(0, 600);
}

export async function callJson(service, url, init = {}) {
  let res;
  for (let attempt = 1; ; attempt++) {
    try {
      res = await fetch(url, init);
      if (res.status < 500 || attempt >= 4) break;
    } catch (e) {
      if (attempt >= 4) throw new Error(`${service}: could not reach the server (${e.cause?.code || e.message})`);
    }
    await sleep(1500 * attempt);
  }
  const text = await res.text();
  let body;
  try {
    body = text ? JSON.parse(text) : {};
  } catch {
    body = text;
  }
  if (!res.ok) throw new ApiError(service, res.status, body);
  return { body, res };
}

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/**
 * Streams part of a file to `url` and reports bytes sent. Resolves with { status, headers, body }.
 * Uses node:https rather than fetch so progress can be counted as the bytes leave.
 */
export function sendFile(url, { method = 'POST', headers = {}, file, start = 0, end, onProgress }) {
  return new Promise((resolve, reject) => {
    const req = https.request(url, { method, headers }, (res) => {
      const chunks = [];
      res.on('data', (c) => chunks.push(c));
      res.on('end', () => {
        const text = Buffer.concat(chunks).toString('utf8');
        let body;
        try {
          body = text ? JSON.parse(text) : {};
        } catch {
          body = text;
        }
        resolve({ status: res.statusCode, headers: res.headers, body });
      });
      res.on('error', reject);
    });
    req.on('error', reject);
    req.setTimeout(10 * 60 * 1000, () => req.destroy(new Error('the upload stalled for 10 minutes')));
    const stream = createReadStream(file, { start, end });
    let sent = 0;
    stream.on('data', (c) => {
      sent += c.length;
      onProgress?.(sent);
    });
    stream.on('error', (e) => req.destroy(e));
    stream.pipe(req);
  });
}
