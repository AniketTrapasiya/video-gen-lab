// The video library page: every exported video, newest first, grouped by series, older versions kept and marked.
import { latest, library } from './catalog.js';

const root = document.getElementById('library');
const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
};
const megabytes = (bytes) => `${(bytes / 1e6).toFixed(bytes < 1e7 ? 1 : 0)} MB`;
const clock = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.round(seconds % 60)).padStart(2, '0')}`;

function when(time) {
  const date = new Date(time);
  const days = Math.floor((new Date().setHours(0, 0, 0, 0) - new Date(time).setHours(0, 0, 0, 0)) / 86400000);
  const hour = date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  if (days === 0) return `today, ${hour}`;
  if (days === 1) return `yesterday, ${hour}`;
  return `${date.toLocaleDateString([], { day: 'numeric', month: 'short', year: 'numeric' })}, ${hour}`;
}

// a video is only fetched once its card scrolls into view
const lazy = new IntersectionObserver(
  (entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.src = entry.target.dataset.src;
      lazy.unobserve(entry.target);
    }
  },
  { rootMargin: '300px' },
);

function card(video, newest) {
  const path = `exports/${video.name}`;
  const meta = el('div', { className: 'meta', textContent: `${megabytes(video.size)} · ${when(video.time)}` });
  const shape = el('span', { className: 'badge', hidden: true });
  const player = el('video', { controls: true, preload: 'metadata', playsInline: true });
  player.dataset.src = `/${path}#t=1.5`;
  player.addEventListener('loadedmetadata', () => {
    shape.textContent =
      player.videoHeight > player.videoWidth
        ? `Vertical ${player.videoWidth}×${player.videoHeight}`
        : `Wide ${player.videoWidth}×${player.videoHeight}`;
    shape.hidden = false;
    meta.textContent = `${clock(player.duration)} · ${megabytes(video.size)} · ${when(video.time)}`;
    // show a frame from inside the video as its picture: the first second is usually a fade from black
    if (player.currentTime < 1) player.currentTime = Math.min(3, player.duration / 3);
  });
  lazy.observe(player);
  const copy = el('button', { type: 'button', textContent: 'Copy file path' });
  copy.addEventListener('click', async () => {
    await navigator.clipboard.writeText(path);
    copy.textContent = 'Copied';
    setTimeout(() => (copy.textContent = 'Copy file path'), 1200);
  });
  const badges = el('div', { className: 'badges' });
  if (video.name === newest) badges.append(el('span', { className: 'badge new', textContent: 'NEWEST' }));
  if (video.old) badges.append(el('span', { className: 'badge old', textContent: 'OLDER VERSION' }));
  badges.append(shape);
  const body = el('div', { className: 'body' }, el('h3', { textContent: video.title }), badges, meta);
  if (video.note) body.append(el('div', { className: 'note', textContent: video.note }));
  body.append(
    el('div', { className: 'file', textContent: video.name }),
    el(
      'div',
      { className: 'actions' },
      el('a', { href: `/${path}`, download: video.name, textContent: 'Download' }),
      copy,
    ),
  );
  return el('article', { className: `card${video.old ? ' old' : ''}` }, player, body);
}

function section(title, sub, videos, newest) {
  return el(
    'section',
    {},
    el('h2', { textContent: title }),
    el('p', { className: 'sub', textContent: sub }),
    el('div', { className: 'grid' }, ...videos.map((v) => card(v, newest))),
  );
}

async function show(currentOnly) {
  const files = await (await fetch('/api/exports')).json();
  root.replaceChildren();
  document.getElementById('count').textContent = `${files.length} video${files.length === 1 ? '' : 's'}`;
  if (!files.length) {
    root.append(el('p', { id: 'empty', textContent: 'No videos yet. Whatever you export is kept here.' }));
    return;
  }
  const recent = latest(files);
  const newest = recent[0]?.name;
  root.append(section('Latest', 'The newest release, without older versions.', recent, newest));
  for (const group of library(files)) {
    const videos = currentOnly ? group.videos.filter((v) => !v.old) : group.videos;
    if (!videos.length) continue;
    const old = group.videos.filter((v) => v.old).length;
    const sub = `${group.videos.length} video${group.videos.length === 1 ? '' : 's'}${old ? `, ${old} of them older version${old === 1 ? '' : 's'}` : ''}`;
    root.append(section(group.title, sub, videos, newest));
  }
}

const [all, current] = [document.getElementById('all'), document.getElementById('current')];
for (const [button, only] of [
  [all, false],
  [current, true],
]) {
  button.addEventListener('click', () => {
    all.setAttribute('aria-pressed', String(!only));
    current.setAttribute('aria-pressed', String(only));
    show(only);
  });
}
show(false).catch((e) =>
  root.append(el('p', { id: 'empty', textContent: `Could not load the library: ${e.message}` })),
);
