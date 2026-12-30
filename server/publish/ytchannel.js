// Managing the connected YouTube channel: its videos, playlists, comments and analytics.
// Every call goes to the channel picked by youtube.useAccount() (the routes set it per request).
import { authed, currentAccount } from './youtube.js';

const API = 'https://www.googleapis.com/youtube/v3';
const ANALYTICS = 'https://youtubeanalytics.googleapis.com/v2/reports';
const q = (params) =>
  new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined && v !== '')).toString();

const uploadsPlaylists = new Map(); // account key -> { playlist, channel }
async function uploadsId() {
  const key = currentAccount();
  if (uploadsPlaylists.has(key)) return uploadsPlaylists.get(key);
  const body = await authed(`${API}/channels?part=contentDetails,id&mine=true`);
  const ch = body.items?.[0];
  if (!ch) throw new Error('This Google account has no YouTube channel.');
  const found = { playlist: ch.contentDetails.relatedPlaylists.uploads, channel: ch.id };
  uploadsPlaylists.set(key, found);
  return found;
}

function shapeVideo(v) {
  return {
    id: v.id,
    title: v.snippet.title,
    description: v.snippet.description,
    tags: v.snippet.tags || [],
    categoryId: v.snippet.categoryId,
    published: v.snippet.publishedAt,
    thumbnail: v.snippet.thumbnails?.medium?.url || v.snippet.thumbnails?.default?.url,
    privacy: v.status.privacyStatus,
    publishAt: v.status.publishAt || null,
    kids: v.status.selfDeclaredMadeForKids ?? v.status.madeForKids ?? false,
    upload: v.status.uploadStatus,
    duration: v.contentDetails?.duration,
    views: Number(v.statistics?.viewCount || 0),
    likes: Number(v.statistics?.likeCount || 0),
    comments: Number(v.statistics?.commentCount || 0),
    processing: v.processingDetails?.processingStatus,
  };
}

/** The channel's uploads, newest first, including private and scheduled ones. */
export async function listVideos(pageToken) {
  const { playlist } = await uploadsId();
  const items = await authed(
    `${API}/playlistItems?${q({ part: 'contentDetails', playlistId: playlist, maxResults: 50, pageToken })}`,
  );
  const ids = (items.items || []).map((i) => i.contentDetails.videoId);
  if (!ids.length) return { videos: [], next: null, total: items.pageInfo?.totalResults || 0 };
  const vids = await authed(
    `${API}/videos?${q({ part: 'snippet,status,statistics,contentDetails,processingDetails', id: ids.join(','), maxResults: 50 })}`,
  );
  const byId = new Map((vids.items || []).map((v) => [v.id, shapeVideo(v)]));
  return {
    videos: ids.map((id) => byId.get(id)).filter(Boolean),
    next: items.nextPageToken || null,
    total: items.pageInfo?.totalResults || 0,
  };
}

/** Changes any of: title, description, tags, categoryId, privacy, publishAt, kids. Other fields stay as they are. */
export async function updateVideo(id, change) {
  const cur = (await authed(`${API}/videos?${q({ part: 'snippet,status', id })}`)).items?.[0];
  if (!cur) throw new Error('That video is not on the channel any more.');
  const snippet = {
    title: change.title ?? cur.snippet.title,
    description: change.description ?? cur.snippet.description,
    tags: change.tags ?? cur.snippet.tags ?? [],
    categoryId: String(change.categoryId ?? cur.snippet.categoryId),
    ...(cur.snippet.defaultLanguage ? { defaultLanguage: cur.snippet.defaultLanguage } : {}),
  };
  const st = cur.status;
  const status = {
    privacyStatus: change.privacy ?? st.privacyStatus,
    embeddable: st.embeddable,
    license: st.license,
    publicStatsViewable: st.publicStatsViewable,
    selfDeclaredMadeForKids: change.kids ?? st.selfDeclaredMadeForKids ?? false,
  };
  if (change.publishAt) {
    status.privacyStatus = 'private'; // YouTube publishes it at publishAt
    status.publishAt = new Date(change.publishAt).toISOString();
  } else if (change.privacy === undefined && st.publishAt) status.publishAt = st.publishAt;
  const parts = [];
  if (['title', 'description', 'tags', 'categoryId'].some((k) => change[k] !== undefined)) parts.push('snippet');
  if (['privacy', 'publishAt', 'kids'].some((k) => change[k] !== undefined)) parts.push('status');
  if (!parts.length) return shapeVideo(cur);
  const body = {
    id,
    ...(parts.includes('snippet') ? { snippet } : {}),
    ...(parts.includes('status') ? { status } : {}),
  };
  await authed(`${API}/videos?part=${parts.join(',')}`, {
    method: 'PUT',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(body),
  });
  const fresh = await authed(`${API}/videos?${q({ part: 'snippet,status,statistics,contentDetails', id })}`);
  return shapeVideo(fresh.items[0]);
}

export async function deleteVideo(id) {
  await authed(`${API}/videos?${q({ id })}`, { method: 'DELETE' });
}

export async function playlists() {
  const body = await authed(
    `${API}/playlists?${q({ part: 'snippet,status,contentDetails', mine: 'true', maxResults: 50 })}`,
  );
  return (body.items || []).map((p) => ({
    id: p.id,
    title: p.snippet.title,
    privacy: p.status?.privacyStatus,
    count: p.contentDetails?.itemCount ?? 0,
    thumbnail: p.snippet.thumbnails?.default?.url,
  }));
}

export async function createPlaylist(title, privacy = 'public', description = '') {
  const p = await authed(`${API}/playlists?part=snippet,status`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ snippet: { title, description }, status: { privacyStatus: privacy } }),
  });
  return { id: p.id, title: p.snippet.title, privacy: p.status?.privacyStatus, count: 0 };
}

/** Newest comment threads across the whole channel. */
export async function comments(pageToken) {
  const { channel } = await uploadsId();
  const body = await authed(
    `${API}/commentThreads?${q({ part: 'snippet,replies', allThreadsRelatedToChannelId: channel, maxResults: 30, order: 'time', pageToken, textFormat: 'plainText' })}`,
  );
  return {
    threads: (body.items || []).map((t) => {
      const c = t.snippet.topLevelComment.snippet;
      return {
        id: t.snippet.topLevelComment.id,
        videoId: t.snippet.videoId,
        author: c.authorDisplayName,
        avatar: c.authorProfileImageUrl,
        text: c.textDisplay,
        likes: c.likeCount,
        time: c.publishedAt,
        replies: (t.replies?.comments || [])
          .map((r) => ({
            author: r.snippet.authorDisplayName,
            text: r.snippet.textDisplay,
            time: r.snippet.publishedAt,
          }))
          .reverse(),
        replyCount: t.snippet.totalReplyCount,
      };
    }),
    next: body.nextPageToken || null,
  };
}

export async function reply(parentId, text) {
  const r = await authed(`${API}/comments?part=snippet`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ snippet: { parentId, textOriginal: text } }),
  });
  return { id: r.id, text: r.snippet.textDisplay || text, author: r.snippet.authorDisplayName };
}

// ---------- analytics ----------

const day = (d) => d.toISOString().slice(0, 10);
const rowsToObjects = (body) =>
  (body.rows || []).map((r) => Object.fromEntries(body.columnHeaders.map((h, i) => [h.name, r[i]])));

function report(params) {
  return authed(`${ANALYTICS}?${q({ ids: 'channel==MINE', ...params })}`, {}, 'YouTube Analytics');
}

/** Totals, a daily series and the top videos for the last `days` days (YouTube's numbers lag 2–3 days). */
export async function analytics(days = 28) {
  const end = new Date();
  const start = new Date(end.getTime() - (days - 1) * 86400000);
  const range = { startDate: day(start), endDate: day(end) };
  const metrics =
    'views,estimatedMinutesWatched,averageViewDuration,subscribersGained,subscribersLost,likes,comments,shares';
  const [totals, daily, top] = await Promise.all([
    report({ ...range, metrics }),
    report({
      ...range,
      metrics: 'views,estimatedMinutesWatched,subscribersGained,subscribersLost',
      dimensions: 'day',
      sort: 'day',
    }),
    report({
      ...range,
      metrics: 'views,estimatedMinutesWatched,averageViewDuration,likes,subscribersGained',
      dimensions: 'video',
      sort: '-views',
      maxResults: 10,
    }),
  ]);
  let revenue = null;
  try {
    const r = rowsToObjects(await report({ ...range, metrics: 'estimatedRevenue' }))[0];
    if (r) revenue = r.estimatedRevenue;
  } catch {
    // only channels in the Partner Programme have revenue numbers
  }
  const topRows = rowsToObjects(top);
  if (topRows.length) {
    const info = await authed(`${API}/videos?${q({ part: 'snippet', id: topRows.map((r) => r.video).join(',') })}`);
    const titles = new Map(
      (info.items || []).map((v) => [v.id, { title: v.snippet.title, thumbnail: v.snippet.thumbnails?.default?.url }]),
    );
    for (const r of topRows) Object.assign(r, titles.get(r.video) || { title: r.video });
  }
  // fill in days with no data so the chart has a point per day
  const byDay = new Map(rowsToObjects(daily).map((r) => [r.day, r]));
  const series = [];
  for (let t = start.getTime(); t <= end.getTime(); t += 86400000) {
    const d = day(new Date(t));
    const r = byDay.get(d);
    series.push({
      day: d,
      views: r?.views ?? 0,
      minutes: r?.estimatedMinutesWatched ?? 0,
      subs: (r?.subscribersGained ?? 0) - (r?.subscribersLost ?? 0),
      hasData: Boolean(r),
    });
  }
  return { range, days, totals: rowsToObjects(totals)[0] || {}, daily: series, top: topRows, revenue };
}
