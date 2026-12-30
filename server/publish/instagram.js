// Instagram content publishing (professional accounts only: Business or Creator).
// Works with either kind of token Meta hands out:
//   "Instagram API with Instagram Login" tokens (start with IG…)  -> graph.instagram.com
//   "Instagram API with Facebook Login" tokens (start with EA…)    -> graph.facebook.com (account linked to a Page)
// Videos go up through Meta's resumable upload (rupload.facebook.com), so no public web address is needed.
import { stat } from 'node:fs/promises';
import { FILES, readJsonFile, writeJsonFile } from './store.js';
import { ApiError, callJson, sendFile, sleep } from './net.js';

const VERSION = process.env.IG_API_VERSION || 'v23.0';
const DAY = 24 * 60 * 60 * 1000;

const hostFor = (token) => (token.startsWith('IG') ? 'graph.instagram.com' : 'graph.facebook.com');
const api = (host, p, params = {}) => {
  const u = new URL(`https://${host}/${VERSION}/${p.replace(/^\//, '')}`);
  for (const [k, v] of Object.entries(params)) if (v !== undefined && v !== '') u.searchParams.set(k, String(v));
  return u;
};

/** Checks a pasted token, finds the Instagram account it can publish to, and saves it. */
export async function connect(token, wantedId) {
  token = String(token || '').trim();
  if (token.length < 30) throw new Error('That does not look like an access token.');
  const host = hostFor(token);
  let account;
  if (host === 'graph.instagram.com') {
    const { body } = await callJson(
      'Instagram',
      api(host, 'me', { fields: 'user_id,username,account_type,profile_picture_url', access_token: token }),
    );
    account = {
      id: body.user_id || body.id,
      username: body.username,
      type: body.account_type,
      picture: body.profile_picture_url,
    };
  } else {
    const { body } = await callJson(
      'Facebook',
      api(host, 'me/accounts', {
        fields: 'name,instagram_business_account{id,username,profile_picture_url}',
        access_token: token,
      }),
    );
    const linked = (body.data || []).map((p) => p.instagram_business_account).filter(Boolean);
    const pick = wantedId ? linked.find((a) => a.id === wantedId) : linked[0];
    if (!pick)
      throw new Error(
        'This Facebook token sees no Instagram professional account. Link the Instagram account to a Facebook Page, and give the token instagram_basic, instagram_content_publish, pages_show_list and pages_read_engagement.',
      );
    account = { id: pick.id, username: pick.username, type: 'BUSINESS', picture: pick.profile_picture_url };
  }
  const now = Date.now();
  await writeJsonFile(
    FILES.instagram,
    { token, host, account, saved: new Date(now).toISOString(), refreshed: now, expires: now + 60 * DAY },
    { secret: true },
  );
  return account;
}

export async function saved() {
  return readJsonFile(FILES.instagram);
}

/** Instagram Login tokens last 60 days; refresh them on use once they are a day old. */
async function credentials() {
  const s = await saved();
  if (!s?.token) throw new Error('Instagram is not connected.');
  if (s.host === 'graph.instagram.com' && Date.now() - (s.refreshed || 0) > DAY) {
    try {
      const u = new URL('https://graph.instagram.com/refresh_access_token');
      u.search = new URLSearchParams({ grant_type: 'ig_refresh_token', access_token: s.token }).toString();
      const { body } = await callJson('Instagram', u);
      if (body.access_token) {
        Object.assign(s, {
          token: body.access_token,
          refreshed: Date.now(),
          expires: Date.now() + (body.expires_in || 60 * 24 * 3600) * 1000,
        });
        await writeJsonFile(FILES.instagram, s, { secret: true });
      }
    } catch {
      // refreshing is best effort; the old token may still be valid
    }
  }
  return s;
}

/**
 * @param {object} o  file, caption, kind ('REELS' | 'STORIES'), shareToFeed, thumbOffsetMs
 */
export async function publish(o, report) {
  const s = await credentials();
  const { size } = await stat(o.file);
  const kind = o.kind === 'STORIES' ? 'STORIES' : 'REELS';
  report({ progress: 0, message: 'Creating the Instagram post…' });
  const { body: container } = await callJson(
    'Instagram',
    api(s.host, `${s.account.id}/media`, {
      media_type: kind,
      upload_type: 'resumable',
      caption: kind === 'REELS' ? o.caption || '' : undefined,
      share_to_feed: kind === 'REELS' ? String(o.shareToFeed !== false) : undefined,
      thumb_offset: kind === 'REELS' && o.thumbOffsetMs ? Math.round(o.thumbOffsetMs) : undefined,
      access_token: s.token,
    }),
    { method: 'POST' },
  );
  const uploadUrl = container.uri || `https://rupload.facebook.com/ig-api-upload/${VERSION}/${container.id}`;

  let offset = 0;
  for (let attempt = 1; ; attempt++) {
    let r;
    try {
      r = await sendFile(uploadUrl, {
        method: 'POST',
        file: o.file,
        start: offset,
        headers: {
          authorization: `OAuth ${s.token}`,
          offset: String(offset),
          file_size: String(size),
          'content-length': String(size - offset),
        },
        onProgress: (sent) =>
          report({
            progress: ((offset + sent) / size) * 0.85,
            message: `Uploading ${mb(offset + sent)} of ${mb(size)}`,
          }),
      });
    } catch (e) {
      r = { status: 0, error: e };
    }
    if (r.status >= 200 && r.status < 300 && r.body?.success !== false) break;
    if ((r.status === 0 || r.status >= 500) && attempt < 6) {
      report({ message: `Connection problem, retrying (${attempt}/5)…` });
      await sleep(3000 * attempt);
      offset = await uploadedSoFar(s, container.id).catch(() => 0);
      continue;
    }
    throw r.error || new ApiError('Instagram upload', r.status, r.body);
  }

  // Instagram processes the video before it can be published.
  const started = Date.now();
  for (;;) {
    const { body } = await callJson(
      'Instagram',
      api(s.host, container.id, { fields: 'status_code,status', access_token: s.token }),
    );
    if (body.status_code === 'FINISHED') break;
    if (body.status_code === 'ERROR' || body.status_code === 'EXPIRED')
      throw new Error(
        `Instagram could not process the video: ${body.status || body.status_code}. ${hint(body.status)}`,
      );
    if (Date.now() - started > 20 * 60 * 1000) throw new Error('Instagram was still processing after 20 minutes.');
    report({ progress: 0.9, message: 'Instagram is processing the video…' });
    await sleep(5000);
  }

  report({ progress: 0.97, message: 'Publishing…' });
  const { body: published } = await callJson(
    'Instagram',
    api(s.host, `${s.account.id}/media_publish`, { creation_id: container.id, access_token: s.token }),
    { method: 'POST' },
  );
  let url = `https://www.instagram.com/${s.account.username}/`;
  try {
    const { body } = await callJson(
      'Instagram',
      api(s.host, published.id, { fields: 'permalink', access_token: s.token }),
    );
    if (body.permalink) url = body.permalink;
  } catch {}
  return { id: published.id, url };
}

async function uploadedSoFar(s, id) {
  const res = await fetch(`https://rupload.facebook.com/ig-api-upload/${VERSION}/${id}`, {
    headers: { authorization: `OAuth ${s.token}` },
  });
  const body = await res.json();
  return Number(body.offset || 0);
}

function hint(status = '') {
  if (/2207026|codec|format/i.test(status))
    return 'Instagram needs H.264 video with AAC sound; install ffmpeg so this screen can convert the sound.';
  if (/duration|2207082/i.test(status)) return 'Reels must be between 3 seconds and 15 minutes.';
  return '';
}

const mb = (n) => `${(n / 1e6).toFixed(1)} MB`;
