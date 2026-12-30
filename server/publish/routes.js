// Publish Studio API: post exported videos to YouTube and Instagram (page: /src/publish/publish.html).
// Every route here only answers this computer itself: the main server listens on all interfaces,
// and these routes hold the keys to the user's channels.
import { createWriteStream } from 'node:fs';
import { mkdir, readdir, stat, unlink } from 'node:fs/promises';
import { pipeline } from 'node:stream/promises';
import { randomUUID } from 'node:crypto';
import path from 'node:path';
import { PORT, ROOT, optionalModule } from '../config.js';
import { HttpError, readJson } from '../http.js';
import { DIRS, FILES, readJsonFile, writeJsonFile, youtubeTokenFile } from './store.js';
import * as youtube from './youtube.js';
import * as instagram from './instagram.js';
import * as channel from './ytchannel.js';
import * as voicekeys from './voicekeys.js';
import { codecs, findFfmpeg, instagramReady } from './media.js';

const plan = await optionalModule('publish/schedule.js'); // the Schedule page
const noSchedule = () => {
  throw new HttpError(404, 'The Schedule page is not part of this copy of the project');
};

const PAGE = '/src/publish/publish.html';
let returnTo = PAGE; // where the browser goes after Google's consent screen
const YT_REDIRECT = `http://127.0.0.1:${PORT}/api/publish/youtube/callback`;
const MAX_UPLOAD = 4 * 1024 * 1024 * 1024;
const VIDEO = /\.(mp4|mov|m4v|webm)$/i;
const IMAGE = /\.(jpe?g|png)$/i;
const CAPTIONS = /\.(srt|vtt)$/i;
// upload kits written by the series pipeline: thumbnails, covers and caption files (read only)
const KITS = { 'shots/rank-zero/publish': path.join(ROOT, 'shots', 'rank-zero', 'publish') };
const LOOPBACK = new Set(['127.0.0.1', '::1', '::ffff:127.0.0.1']);

/** Only this machine, only pages served from this machine (guards against the LAN, other websites and DNS rebinding). */
function guard(req) {
  if (!LOOPBACK.has(req.socket.remoteAddress))
    throw new HttpError(403, 'publishing is only available on this computer');
  const host = (req.headers.host || '').replace(/:\d+$/, '');
  if (host !== '127.0.0.1' && host !== 'localhost') throw new HttpError(403, 'forbidden host');
  if (req.method !== 'GET' && req.headers['x-publish-studio'] !== '1') throw new HttpError(403, 'forbidden');
}

// ---------- media ----------

/** "exports/x.mp4", "exports/publish-uploads/x.jpg" or a kit file -> absolute path, refusing anything else. */
function mediaPath(ref) {
  ref = String(ref || '');
  const name = ref.split('/').pop();
  if (!name || name.startsWith('.') || name.includes('\\')) throw new HttpError(400, 'unknown file');
  const dir = ref.slice(0, -name.length - 1);
  if (dir === 'exports') return path.join(DIRS.exports, name);
  if (dir === 'exports/publish-uploads') return path.join(DIRS.uploads, name);
  if (KITS[dir] && (IMAGE.test(name) || CAPTIONS.test(name))) return path.join(KITS[dir], name);
  throw new HttpError(400, 'unknown file');
}

async function listMedia(dir, prefix, pattern) {
  const names = (await readdir(dir).catch(() => [])).filter((n) => pattern.test(n) && !n.startsWith('.'));
  const items = await Promise.all(
    names.map(async (name) => {
      const info = await stat(path.join(dir, name)).catch(() => null);
      return info?.isFile() ? { ref: `${prefix}/${name}`, name, size: info.size, time: info.mtimeMs } : null;
    }),
  );
  return items.filter(Boolean);
}

// ---------- jobs ----------

const jobs = new Map();
let history = null;

async function loadHistory() {
  history ??= (await readJsonFile(FILES.history, [])) || [];
  return history;
}

function saveHistory() {
  history = history.slice(-300);
  return writeJsonFile(FILES.history, history).catch((e) => console.error('[publish] history', e));
}

async function startJob(body) {
  await loadHistory();
  const file = mediaPath(body.file);
  const job = {
    id: randomUUID(),
    file: body.file,
    title: body.youtube?.title || body.instagram?.caption?.slice(0, 80) || path.basename(file),
    started: Date.now(),
    targets: {},
  };
  const run = async (name, fn) => {
    const t = (job.targets[name] = { state: 'running', progress: 0, message: 'Waiting…' });
    try {
      const result = await fn((p) => {
        if (p.progress !== undefined) t.progress = Math.max(0, Math.min(1, p.progress));
        if (p.message) t.message = p.message;
      });
      Object.assign(t, {
        state: 'done',
        progress: 1,
        message: result.warning || 'Published',
        url: result.url,
        warning: result.warning,
      });
    } catch (e) {
      console.error(`[publish ${name}]`, e);
      Object.assign(t, { state: 'failed', message: e.message });
    }
  };
  const tasks = [];
  if (body.youtube) {
    const y = body.youtube;
    job.youtubeAccount = y.account;
    job.youtubeChannel = y.channelTitle;
    tasks.push(
      run('youtube', (report) =>
        youtube.upload(
          {
            ...y,
            file,
            thumbnail: y.thumbnail ? mediaPath(y.thumbnail) : null,
            captions: y.captions ? mediaPath(y.captions) : null,
          },
          report,
        ),
      ),
    );
  }
  if (body.instagram) {
    tasks.push(
      run('instagram', async (report) =>
        instagram.publish({ ...body.instagram, file: await instagramReady(file, report) }, report),
      ),
    );
  }
  jobs.set(job.id, job);
  Promise.all(tasks).then(() => {
    job.finished = Date.now();
    history.push(job);
    saveHistory();
  });
  return job;
}

async function validatePublish(b) {
  if (!b || typeof b !== 'object') throw new HttpError(400, 'bad request');
  if (!b.youtube && !b.instagram) throw new HttpError(400, 'Pick YouTube, Instagram or both.');
  await stat(mediaPath(b.file)).catch(() => {
    throw new HttpError(404, 'That video is gone.');
  });
  if (b.youtube) {
    const y = b.youtube;
    y.title = String(y.title || '').trim();
    if (!y.title) throw new HttpError(400, 'YouTube needs a title.');
    if (y.title.length > 100) throw new HttpError(400, 'YouTube titles are at most 100 characters.');
    if (/[<>]/.test(y.title + (y.description || '')))
      throw new HttpError(400, 'YouTube does not allow < or > in titles and descriptions.');
    if ((y.description || '').length > 5000)
      throw new HttpError(400, 'YouTube descriptions are at most 5000 characters.');
    y.tags = (Array.isArray(y.tags) ? y.tags : String(y.tags || '').split(',')).map((t) => t.trim()).filter(Boolean);
    if (y.tags.join(',').length > 500) throw new HttpError(400, 'YouTube tags add up to more than 500 characters.');
    if (!['private', 'unlisted', 'public'].includes(y.privacy || 'private')) throw new HttpError(400, 'bad privacy');
    if (y.publishAt && !(new Date(y.publishAt) > new Date()))
      throw new HttpError(400, 'The scheduled time must be in the future.');
    if (y.captions && !CAPTIONS.test(y.captions)) throw new HttpError(400, 'Captions must be an .srt or .vtt file.');
    if (y.captionsLang && !/^[a-z]{2,3}(-[A-Za-z]{2,4})?$/.test(y.captionsLang))
      throw new HttpError(400, 'bad language');
    // which channel: body.youtube.account (a channel id, 'main' or part of a channel title), else the request's
    try {
      y.account = await youtube.resolveAccount(y.account || youtube.currentAccount());
    } catch (e) {
      throw new HttpError(400, e.message);
    }
    const saved = await readJsonFile(youtubeTokenFile(y.account));
    if (!saved?.refresh_token) throw new HttpError(400, 'YouTube is not connected. Open Accounts first.');
    y.channelTitle = saved.channel?.title || undefined;
  }
  if (b.instagram) {
    const c = b.instagram.caption || '';
    if (c.length > 2200) throw new HttpError(400, 'Instagram captions are at most 2200 characters.');
    if ((c.match(/#[\p{L}\p{N}_]+/gu) || []).length > 30)
      throw new HttpError(400, 'Instagram allows at most 30 hashtags.');
    if (!(await instagram.saved())?.token) throw new HttpError(400, 'Instagram is not connected. Open Accounts first.');
  }
}

// ---------- routes ----------

const handlers = {
  async 'GET /api/publish/status'() {
    const client = await youtube.getClient();
    const account = youtube.currentAccount();
    const token = await readJsonFile(youtubeTokenFile(account));
    const yt = {
      clientSaved: Boolean(client),
      clientKind: client?.kind,
      connected: false,
      redirect: YT_REDIRECT,
      account,
      accounts: await youtube.listAccounts(),
    };
    if (client && token?.refresh_token) {
      try {
        yt.missing = await youtube.missingScopes();
        yt.channel = await youtube.channel();
        yt.connected = true;
      } catch (e) {
        yt.error = e.message;
      }
    }
    const ig = await instagram.saved();
    return {
      youtube: yt,
      instagram: ig
        ? {
            connected: true,
            account: ig.account,
            host: ig.host,
            expires: ig.host === 'graph.instagram.com' ? ig.expires : null,
          }
        : { connected: false },
      ffmpeg: Boolean(await findFfmpeg()),
      voices: await voicekeys.status(),
    };
  },

  async 'GET /api/publish/media'() {
    const kit = Object.entries(KITS);
    const [exportsList, uploads, images, captions, kitImages, kitCaptions] = await Promise.all([
      listMedia(DIRS.exports, 'exports', VIDEO),
      listMedia(DIRS.uploads, 'exports/publish-uploads', VIDEO),
      listMedia(DIRS.uploads, 'exports/publish-uploads', IMAGE),
      listMedia(DIRS.uploads, 'exports/publish-uploads', CAPTIONS),
      Promise.all(kit.map(([ref, dir]) => listMedia(dir, ref, IMAGE))).then((l) => l.flat()),
      Promise.all(kit.map(([ref, dir]) => listMedia(dir, ref, CAPTIONS))).then((l) => l.flat()),
    ]);
    const published = {};
    for (const j of await loadHistory())
      for (const [t, r] of Object.entries(j.targets))
        if (r.state === 'done') (published[j.file] ||= []).push({ target: t, url: r.url, time: j.finished });
    return {
      videos: [...exportsList, ...uploads].sort((a, b) => b.time - a.time),
      images: [...images, ...kitImages].sort((a, b) => b.time - a.time),
      captions: [...captions, ...kitCaptions].sort((a, b) => b.time - a.time),
      published,
    };
  },

  async 'GET /api/publish/info'(_req, _res, url) {
    return codecs(mediaPath(url.searchParams.get('file')));
  },

  /** Body: the raw file. Query: name. Keeps a file chosen in the browser so it can be published. */
  async 'POST /api/publish/upload'(req, _res, url) {
    const raw = path.basename(url.searchParams.get('name') || '');
    const ext = path.extname(raw).toLowerCase();
    if (!VIDEO.test(ext) && !IMAGE.test(ext) && !CAPTIONS.test(ext))
      throw new HttpError(400, 'Only MP4/MOV/WEBM videos, JPG/PNG images and SRT/VTT captions.');
    const base =
      raw
        .slice(0, -ext.length)
        .replace(/[^\w.-]+/g, '-')
        .replace(/^[-.]+/, '')
        .slice(0, 80) || 'file';
    await mkdir(DIRS.uploads, { recursive: true });
    const name = `${base}-${Date.now().toString(36)}${ext}`;
    const dest = path.join(DIRS.uploads, name);
    let size = 0;
    req.on('data', (c) => {
      size += c.length;
      if (size > MAX_UPLOAD) req.destroy(new Error('too large'));
    });
    try {
      await pipeline(req, createWriteStream(dest));
    } catch (e) {
      await unlink(dest).catch(() => {});
      throw new HttpError(400, `upload failed: ${e.message}`);
    }
    return { ref: `exports/publish-uploads/${name}` };
  },

  async 'POST /api/publish/youtube/client'(req) {
    const { json } = await readJson(req);
    try {
      await youtube.saveClient(json);
    } catch (e) {
      throw new HttpError(400, e.message);
    }
    youtube.forget();
    return { ok: true };
  },

  async 'GET /api/publish/youtube/connect'(_req, _res, url) {
    const back = url.searchParams.get('back') || '';
    returnTo = /^\/src\/[\w/-]+\.html$/.test(back) ? back : PAGE;
    const client = await youtube.getClient();
    if (!client) throw new HttpError(400, 'Save the Google OAuth client first.');
    const slot = url.searchParams.get('slot') === 'new' ? 'new' : 'main';
    return { url: youtube.authUrl(client, YT_REDIRECT, slot) };
  },

  /** Google sends the browser back here after the consent screen. */
  async 'GET /api/publish/youtube/callback'(_req, res, url) {
    const error = url.searchParams.get('error');
    let message = 'YouTube connected.';
    let noticeAccount = null;
    try {
      if (error) throw new Error(error === 'access_denied' ? 'Access was not allowed.' : error);
      const ch = await youtube.finishAuth(url.searchParams.get('code'), url.searchParams.get('state'));
      message = `YouTube connected: ${ch.title}${ch.key === 'main' ? '' : ' (extra channel)'}.`;
      noticeAccount = ch.key;
    } catch (e) {
      message = `YouTube not connected: ${e.message}`;
    }
    const extra = noticeAccount ? `&account=${encodeURIComponent(noticeAccount)}` : '';
    res.writeHead(302, { location: `${returnTo}?notice=${encodeURIComponent(message)}${extra}` });
    res.end();
  },

  /** Disconnects the request's channel (header x-yt-account). */
  async 'POST /api/publish/youtube/disconnect'() {
    const account = youtube.currentAccount();
    await unlink(youtubeTokenFile(account)).catch(() => {});
    youtube.forget(account);
    return { ok: true };
  },

  // ---------- the YouTube channel ----------

  async 'GET /api/publish/youtube/videos'(_req, _res, url) {
    return channel.listVideos(url.searchParams.get('page') || undefined);
  },

  /** Body: { id, title?, description?, tags?, categoryId?, privacy?, publishAt?, kids? } */
  async 'POST /api/publish/youtube/video'(req) {
    const b = await readJson(req);
    if (!/^[\w-]{6,20}$/.test(b.id || '')) throw new HttpError(400, 'bad video id');
    const change = {};
    if (b.title !== undefined) {
      change.title = String(b.title).trim();
      if (!change.title || change.title.length > 100) throw new HttpError(400, 'Titles need 1 to 100 characters.');
    }
    if (b.description !== undefined) {
      change.description = String(b.description);
      if (change.description.length > 5000) throw new HttpError(400, 'Descriptions are at most 5000 characters.');
    }
    if (/[<>]/.test((change.title || '') + (change.description || '')))
      throw new HttpError(400, 'YouTube does not allow < or > in titles and descriptions.');
    if (b.tags !== undefined)
      change.tags = (Array.isArray(b.tags) ? b.tags : String(b.tags).split(',')).map((t) => t.trim()).filter(Boolean);
    if (b.categoryId !== undefined) change.categoryId = String(b.categoryId);
    if (b.privacy !== undefined) {
      if (!['private', 'unlisted', 'public'].includes(b.privacy)) throw new HttpError(400, 'bad privacy');
      change.privacy = b.privacy;
    }
    if (b.publishAt) {
      if (!(new Date(b.publishAt) > new Date())) throw new HttpError(400, 'The scheduled time must be in the future.');
      change.publishAt = b.publishAt;
    }
    if (b.kids !== undefined) change.kids = Boolean(b.kids);
    return channel.updateVideo(b.id, change);
  },

  async 'POST /api/publish/youtube/video/delete'(req) {
    const { id } = await readJson(req);
    if (!/^[\w-]{6,20}$/.test(id || '')) throw new HttpError(400, 'bad video id');
    await channel.deleteVideo(id);
    return { ok: true };
  },

  /** Body: { id, image } where image is a media ref (an uploaded or kit picture). */
  async 'POST /api/publish/youtube/video/thumbnail'(req) {
    const { id, image } = await readJson(req);
    if (!/^[\w-]{6,20}$/.test(id || '') || !IMAGE.test(image || '')) throw new HttpError(400, 'bad request');
    await youtube.setThumbnail(id, mediaPath(image));
    return { ok: true };
  },

  /** Body: { id, captions, language } */
  async 'POST /api/publish/youtube/video/captions'(req) {
    const { id, captions, language = 'en' } = await readJson(req);
    if (!/^[\w-]{6,20}$/.test(id || '') || !CAPTIONS.test(captions || '')) throw new HttpError(400, 'bad request');
    if (!/^[a-z]{2,3}(-[A-Za-z]{2,4})?$/.test(language)) throw new HttpError(400, 'bad language');
    await youtube.uploadCaptions(id, mediaPath(captions), language);
    return { ok: true };
  },

  'GET /api/publish/youtube/playlists': () => channel.playlists(),

  async 'POST /api/publish/youtube/playlists'(req) {
    const { title, privacy = 'public', description = '' } = await readJson(req);
    const t = String(title || '').trim();
    if (!t || t.length > 150) throw new HttpError(400, 'Playlist titles need 1 to 150 characters.');
    if (!['private', 'unlisted', 'public'].includes(privacy)) throw new HttpError(400, 'bad privacy');
    return channel.createPlaylist(t, privacy, String(description).slice(0, 5000));
  },

  async 'POST /api/publish/youtube/playlist/add'(req) {
    const { playlistId, videoId } = await readJson(req);
    if (!/^[\w-]{6,64}$/.test(playlistId || '') || !/^[\w-]{6,20}$/.test(videoId || ''))
      throw new HttpError(400, 'bad request');
    await youtube.addToPlaylist(playlistId, videoId);
    return { ok: true };
  },

  async 'GET /api/publish/youtube/analytics'(_req, _res, url) {
    const days = Number(url.searchParams.get('days')) || 28;
    if (![7, 28, 90, 365].includes(days)) throw new HttpError(400, 'days must be 7, 28, 90 or 365');
    return channel.analytics(days);
  },

  async 'GET /api/publish/youtube/comments'(_req, _res, url) {
    return channel.comments(url.searchParams.get('page') || undefined);
  },

  async 'POST /api/publish/youtube/comments/reply'(req) {
    const { parentId, text } = await readJson(req);
    const t = String(text || '').trim();
    if (!/^[\w-]{6,80}$/.test(parentId || '') || !t || t.length > 10000) throw new HttpError(400, 'bad request');
    return channel.reply(parentId, t);
  },

  async 'POST /api/publish/instagram/connect'(req) {
    const { token, accountId } = await readJson(req);
    try {
      return { account: await instagram.connect(token, accountId) };
    } catch (e) {
      throw new HttpError(400, e.message);
    }
  },

  /** Body: { service: 'elevenlabs' | 'sarvam', key } — checks the key with the service, then saves it (mode 600). */
  async 'POST /api/publish/voices/key'(req) {
    const { service, key } = await readJson(req);
    try {
      return { ok: true, note: await voicekeys.save(service, key) };
    } catch (e) {
      throw new HttpError(400, e.message);
    }
  },

  async 'POST /api/publish/voices/forget'(req) {
    const { service } = await readJson(req);
    try {
      await voicekeys.forget(service);
    } catch (e) {
      throw new HttpError(400, e.message);
    }
    return { ok: true };
  },

  async 'POST /api/publish/instagram/disconnect'() {
    await unlink(FILES.instagram).catch(() => {});
    return { ok: true };
  },

  /** Starts publishing; progress comes from GET /api/publish/jobs. */
  async 'POST /api/publish/jobs'(req) {
    const body = await readJson(req);
    await validatePublish(body);
    return startJob(body);
  },

  // ---------- the publishing schedule (/src/schedule/schedule.html) ----------
  'GET /api/publish/schedule': () => (plan ? plan.schedule() : noSchedule()),
  /** Reads Facebook + Instagram again from Business Suite in the background (about 3 minutes). */
  'POST /api/publish/schedule/refresh': () => (plan ? plan.refreshMeta() : noSchedule()),
  'GET /api/publish/schedule/refresh': () => (plan ? plan.refreshStatus() : noSchedule()),

  async 'GET /api/publish/jobs'() {
    const live = [...jobs.values()];
    const ids = new Set(live.map((j) => j.id));
    return [...live, ...(await loadHistory()).filter((j) => !ids.has(j.id))]
      .sort((a, b) => b.started - a.started)
      .slice(0, 50);
  },
};

export const publishRoutes = Object.fromEntries(
  Object.entries(handlers).map(([key, fn]) => [
    key,
    async (req, res, url) => {
      guard(req);
      // the YouTube channel this request is about: header x-yt-account or ?account= ('main', a channel id or
      // part of a channel title); every youtube.js / ytchannel.js call inside the handler uses it
      const ref = req.headers['x-yt-account'] || url.searchParams.get('account') || 'main';
      let account;
      try {
        account = await youtube.resolveAccount(decodeURIComponent(ref));
      } catch (e) {
        throw new HttpError(400, e.message);
      }
      return youtube.useAccount(account, () => fn(req, res, url));
    },
  ]),
);
