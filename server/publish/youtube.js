// YouTube Data API v3: sign-in, channel info, resumable chunked upload, custom thumbnail.
// Uses the same client and token files as tools/youtube.mjs, so either can sign in for the other.
import { readdir, readFile, stat } from 'node:fs/promises';
import { AsyncLocalStorage } from 'node:async_hooks';
import { randomBytes } from 'node:crypto';
import path from 'node:path';
import { CONFIG_DIR, FILES, readJsonFile, writeJsonFile, youtubeTokenFile } from './store.js';
import { ApiError, callJson, sendFile, sleep } from './net.js';

// upload + read, plus managing videos/playlists/captions/comments (force-ssl) and Analytics
// (the monetary analytics scope covers the non-monetary reports too)
export const SCOPES = [
  'https://www.googleapis.com/auth/youtube.upload',
  'https://www.googleapis.com/auth/youtube.readonly',
  'https://www.googleapis.com/auth/youtube.force-ssl',
  'https://www.googleapis.com/auth/yt-analytics-monetary.readonly',
];
const CHUNK = 32 * 256 * 1024; // 8 MiB; YouTube wants multiples of 256 KiB
const pendingStates = new Map(); // state -> { redirect uri, slot }, for the sign-in in progress

export async function getClient() {
  const raw = await readJsonFile(FILES.youtubeClient);
  if (!raw) return null;
  const c = raw.installed || raw.web || raw;
  return c.client_id && c.client_secret ? { ...c, kind: raw.web ? 'web' : 'desktop' } : null;
}

/** Accepts the JSON downloaded from Google Cloud (Desktop app or Web application client). */
export async function saveClient(text) {
  let raw;
  try {
    raw = typeof text === 'string' ? JSON.parse(text) : text;
  } catch {
    throw new Error('That is not valid JSON. Paste the whole file downloaded from Google Cloud.');
  }
  const c = raw?.installed || raw?.web || raw;
  if (!c?.client_id || !c?.client_secret) throw new Error('The JSON has no client_id / client_secret.');
  await writeJsonFile(FILES.youtubeClient, raw, { secret: true });
}

// ---------- channels (accounts) ----------
// 'main' is the original sign-in (youtube-token.json, shared with tools/youtube.mjs); every other connected
// channel has youtube-token-<channel id>.json. Each token file remembers its channel ({id, title}).
// Which channel a call uses: an explicit `account` argument, else the one set by useAccount(), else 'main'.
const als = new AsyncLocalStorage();

/** Runs fn with every YouTube call inside it (including ytchannel.js) going to `account`. */
export function useAccount(account, fn) {
  return als.run(account || 'main', fn);
}
const current = (account) => account || als.getStore() || 'main';
/** The account key calls go to right now. */
export const currentAccount = () => current();

/** Connected channels: [{ key: 'main' | channel id, id, title }], main first. */
export async function listAccounts() {
  const out = [];
  const main = await readJsonFile(FILES.youtubeToken);
  if (main?.refresh_token) out.push({ key: 'main', id: main.channel?.id || null, title: main.channel?.title || null });
  for (const name of (await readdir(CONFIG_DIR).catch(() => [])).sort()) {
    const m = /^youtube-token-(UC[\w-]{22})\.json$/.exec(name);
    if (!m) continue;
    const t = await readJsonFile(path.join(CONFIG_DIR, name));
    if (t?.refresh_token) out.push({ key: m[1], id: m[1], title: t.channel?.title || null });
  }
  return out;
}

/** 'main', a channel id, or a piece of a connected channel's title (any case) -> account key. */
export async function resolveAccount(ref) {
  ref = String(ref ?? '').trim();
  if (!ref || ref === 'main') return 'main';
  const list = await listAccounts();
  const byId = list.find((a) => a.id === ref || a.key === ref);
  if (byId) return byId.key;
  const hits = list.filter((a) => a.title && a.title.toLowerCase().includes(ref.toLowerCase()));
  if (hits.length === 1) return hits[0].key;
  const names = list.map((a) => `${a.key === 'main' ? 'main' : a.id} (${a.title || '?'})`).join(', ');
  throw new Error(
    hits.length
      ? `"${ref}" matches more than one channel: ${names}`
      : `No connected YouTube channel matches "${ref}". Connected: ${names || 'none'}`,
  );
}

export function authUrl(client, redirect, slot = 'main') {
  const state = randomBytes(16).toString('hex');
  pendingStates.set(state, { redirect, slot });
  const u = new URL('https://accounts.google.com/o/oauth2/v2/auth');
  u.search = new URLSearchParams({
    client_id: client.client_id,
    redirect_uri: redirect,
    response_type: 'code',
    scope: SCOPES.join(' '),
    access_type: 'offline',
    prompt: slot === 'main' ? 'consent' : 'consent select_account',
    include_granted_scopes: 'true',
    state,
  }).toString();
  return u.toString();
}

async function channelWith(token) {
  const { body } = await callJson(
    'YouTube',
    'https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true',
    { headers: { authorization: `Bearer ${token}` } },
  );
  const ch = body.items?.[0];
  if (!ch) throw new Error('This Google account has no YouTube channel.');
  return {
    id: ch.id,
    title: ch.snippet.title,
    thumbnail: ch.snippet.thumbnails?.default?.url,
    subscribers: ch.statistics.subscriberCount,
    videos: ch.statistics.videoCount,
  };
}

/** Saves the new sign-in to the file of the channel it belongs to; returns that channel. */
export async function finishAuth(code, state) {
  const pending = pendingStates.get(state);
  if (!pending) throw new Error('This sign-in answer does not match a request from this screen. Try Connect again.');
  pendingStates.delete(state);
  const c = await getClient();
  const { body } = await callJson('Google', 'https://oauth2.googleapis.com/token', {
    method: 'POST',
    body: new URLSearchParams({
      code,
      client_id: c.client_id,
      client_secret: c.client_secret,
      redirect_uri: pending.redirect,
      grant_type: 'authorization_code',
    }),
  });
  if (!body.refresh_token)
    throw new Error(
      'Google sent no refresh token. Remove the app at myaccount.google.com/permissions and connect again.',
    );
  const ch = await channelWith(body.access_token);
  // Which file: the main channel stays main; a channel already connected keeps its file; anything new is extra,
  // unless this was "connect" for main and main's channel is unknown (old token, now unusable) or not set up.
  let mainId = (await readJsonFile(FILES.youtubeToken))?.channel?.id;
  if (!mainId) mainId = await channel('main').then((m) => m.id, () => null);
  const hasMain = Boolean((await readJsonFile(FILES.youtubeToken))?.refresh_token);
  const key = ch.id === mainId || (!mainId && (pending.slot === 'main' || !hasMain)) ? 'main' : ch.id;
  await writeJsonFile(
    youtubeTokenFile(key),
    {
      refresh_token: body.refresh_token,
      scope: body.scope,
      saved: new Date().toISOString(),
      channel: { id: ch.id, title: ch.title },
    },
    { secret: true },
  );
  forget(key);
  return { ...ch, key };
}

const cache = new Map(); // account -> { token, until }
async function accessToken(account) {
  account = current(account);
  const hit = cache.get(account);
  if (hit && Date.now() < hit.until) return hit.token;
  const file = youtubeTokenFile(account);
  const c = await getClient();
  const saved = await readJsonFile(file);
  if (!c || !saved?.refresh_token)
    throw new Error(account === 'main' ? 'YouTube is not connected.' : `YouTube channel ${account} is not connected.`);
  try {
    const { body } = await callJson('Google', 'https://oauth2.googleapis.com/token', {
      method: 'POST',
      body: new URLSearchParams({
        client_id: c.client_id,
        client_secret: c.client_secret,
        refresh_token: saved.refresh_token,
        grant_type: 'refresh_token',
      }),
    });
    if (body.scope && body.scope !== saved.scope)
      await writeJsonFile(file, { ...(await readJsonFile(file)), scope: body.scope }, { secret: true });
    cache.set(account, { token: body.access_token, until: Date.now() + (body.expires_in - 120) * 1000 });
    return body.access_token;
  } catch (e) {
    if (e instanceof ApiError && e.body?.error === 'invalid_grant')
      throw new Error(
        `YouTube access${saved.channel?.title ? ` for ${saved.channel.title}` : ''} was revoked or expired (apps in "Testing" lose it after 7 days). Click Connect YouTube again.`,
      );
    throw e;
  }
}

/** Scopes this app asks for that the saved sign-in does not have yet (the user must reconnect). */
export async function missingScopes(account) {
  const saved = await readJsonFile(youtubeTokenFile(current(account)));
  const granted = new Set(String(saved?.scope || '').split(/\s+/));
  return SCOPES.filter((s) => !granted.has(s));
}

/**
 * A YouTube API call with a saved sign-in. `account` ('main' by default, or a channel id; also accepted as
 * init.account) picks the channel; resolveAccount() turns a channel title into one.
 */
export async function authed(url, init = {}, service = 'YouTube', account) {
  const { account: fromInit, ...rest } = init;
  const { body } = await callJson(service, url, {
    ...rest,
    headers: { authorization: `Bearer ${await accessToken(account || fromInit)}`, ...rest.headers },
  });
  return body;
}

/** Drops cached access tokens (one account, or all). */
export function forget(account) {
  if (account) cache.delete(account);
  else cache.clear();
}

/** The channel of an account; also records it in main's token file when that file predates channel records. */
export async function channel(account) {
  account = current(account);
  const ch = await channelWith(await accessToken(account));
  const file = youtubeTokenFile(account);
  const saved = await readJsonFile(file);
  if (saved?.refresh_token && (saved.channel?.id !== ch.id || saved.channel?.title !== ch.title))
    await writeJsonFile(file, { ...saved, channel: { id: ch.id, title: ch.title } }, { secret: true });
  return { ...ch, key: account };
}

/**
 * @param {object} o  file, title, description, tags[], privacy, publishAt (ISO), categoryId, kids, thumbnail (path)
 * @param {(p: {progress: number, message: string}) => void} report
 */
export async function upload(o, report) {
  return useAccount(current(o.account), () => uploadNow(o, report));
}

async function uploadNow(o, report) {
  const { size } = await stat(o.file);
  const meta = {
    snippet: {
      title: o.title,
      description: o.description || '',
      tags: o.tags || [],
      categoryId: String(o.categoryId || '24'),
      ...(o.language ? { defaultLanguage: o.language, defaultAudioLanguage: o.language } : {}),
    },
    ...(o.location ? { recordingDetails: { locationDescription: o.location.name, location: { latitude: o.location.lat, longitude: o.location.lng } } } : {}),
    status: {
      privacyStatus: o.publishAt ? 'private' : o.privacy || 'private',
      selfDeclaredMadeForKids: Boolean(o.kids),
      ...(o.publishAt ? { publishAt: new Date(o.publishAt).toISOString() } : {}),
    },
  };
  report({ progress: 0, message: 'Opening an upload session…' });
  const token = await accessToken();
  const { res } = await callJson(
    'YouTube',
    'https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status' + (o.location ? ',recordingDetails' : ''),
    {
      method: 'POST',
      headers: {
        authorization: `Bearer ${token}`,
        'content-type': 'application/json; charset=UTF-8',
        'x-upload-content-type': 'video/*',
        'x-upload-content-length': String(size),
      },
      body: JSON.stringify(meta),
    },
  );
  const session = res.headers.get('location');
  if (!session) throw new Error('YouTube opened no upload session.');

  let offset = 0;
  let result = null;
  let failures = 0;
  while (!result) {
    const end = Math.min(offset + CHUNK, size) - 1;
    let r;
    try {
      r = await sendFile(session, {
        method: 'PUT',
        file: o.file,
        start: offset,
        end,
        headers: {
          authorization: `Bearer ${await accessToken()}`,
          'content-length': String(end - offset + 1),
          'content-range': `bytes ${offset}-${end}/${size}`,
        },
        onProgress: (sent) =>
          report({ progress: (offset + sent) / size, message: `Uploading ${mb(offset + sent)} of ${mb(size)}` }),
      });
    } catch (e) {
      r = { status: 0, error: e };
    }
    if (r.status === 200 || r.status === 201) {
      result = r.body;
    } else if (r.status === 308) {
      failures = 0;
      const range = /bytes=0-(\d+)/.exec(r.headers.range || '');
      offset = range ? Number(range[1]) + 1 : 0;
    } else if (r.status === 0 || r.status >= 500) {
      if (++failures > 8) throw new Error(`The upload kept failing: ${r.error?.message || `YouTube said ${r.status}`}`);
      report({ message: `Connection problem, retrying (${failures}/8)…` });
      await sleep(Math.min(30000, 2000 * 2 ** failures));
      offset = await resumeOffset(session, size);
      if (offset === size) result = await finalStatus(session, size);
    } else {
      throw new ApiError('YouTube', r.status, r.body);
    }
  }

  const out = { id: result.id, url: `https://youtu.be/${result.id}`, privacy: result.status?.privacyStatus };
  const warnings = [];
  if (o.playlistId) {
    report({ progress: 1, message: 'Adding to the playlist…' });
    try {
      await addToPlaylist(o.playlistId, result.id);
    } catch (e) {
      warnings.push(`not added to the playlist: ${e.message}`);
    }
  }
  if (o.captions) {
    report({ progress: 1, message: 'Uploading captions…' });
    try {
      await uploadCaptions(result.id, o.captions, o.captionsLang || 'en');
    } catch (e) {
      warnings.push(`captions refused: ${e.message}`);
    }
  }
  if (o.thumbnail) {
    report({ progress: 1, message: 'Setting the thumbnail…' });
    try {
      await setThumbnail(result.id, o.thumbnail);
    } catch (e) {
      warnings.push(
        `thumbnail refused: ${e.message} (custom thumbnails need a phone-verified channel; the image must be under 2 MB)`,
      );
    }
  }
  if (warnings.length) out.warning = `Video is up, but ${warnings.join('; ')}`;
  return out;
}

async function resumeOffset(session, size) {
  try {
    const res = await fetch(session, {
      method: 'PUT',
      headers: { authorization: `Bearer ${await accessToken()}`, 'content-range': `bytes */${size}` },
    });
    if (res.status === 200 || res.status === 201) return size;
    const range = /bytes=0-(\d+)/.exec(res.headers.get('range') || '');
    return range ? Number(range[1]) + 1 : 0;
  } catch {
    return 0;
  }
}

async function finalStatus(session, size) {
  const res = await fetch(session, {
    method: 'PUT',
    headers: { authorization: `Bearer ${await accessToken()}`, 'content-range': `bytes */${size}` },
  });
  return res.json();
}

const mb = (n) => `${(n / 1e6).toFixed(1)} MB`;

export async function setThumbnail(videoId, file) {
  await authed(`https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${videoId}&uploadType=media`, {
    method: 'POST',
    headers: { 'content-type': path.extname(file).toLowerCase() === '.png' ? 'image/png' : 'image/jpeg' },
    body: await readFile(file),
  });
}

export async function addToPlaylist(playlistId, videoId) {
  return authed('https://www.googleapis.com/youtube/v3/playlistItems?part=snippet', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ snippet: { playlistId, resourceId: { kind: 'youtube#video', videoId } } }),
  });
}

/** Uploads an .srt/.vtt file as a published caption track. */
export async function uploadCaptions(videoId, file, language = 'en', name = '') {
  const boundary = `----vgl${randomBytes(8).toString('hex')}`;
  const meta = JSON.stringify({ snippet: { videoId, language, name, isDraft: false } });
  const body = Buffer.concat([
    Buffer.from(`--${boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n${meta}\r\n`),
    Buffer.from(`--${boundary}\r\nContent-Type: application/octet-stream\r\n\r\n`),
    await readFile(file),
    Buffer.from(`\r\n--${boundary}--\r\n`),
  ]);
  return authed('https://www.googleapis.com/upload/youtube/v3/captions?part=snippet&uploadType=multipart', {
    method: 'POST',
    headers: { 'content-type': `multipart/related; boundary=${boundary}` },
    body,
  });
}
