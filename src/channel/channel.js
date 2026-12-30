// Channel page: analytics, every upload with its controls, and the latest comments.
if (location.hostname === 'localhost') location.replace(location.href.replace('//localhost', '//127.0.0.1'));

const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const state = { days: 28, videos: [], next: null, images: [], captions: [], playlists: [], current: null };

// The YouTube channel this screen works on ('main' or a channel id); shared by the Publish and Channel pages.
const ytAccount = () => localStorage.getItem('yt-account') || 'main';
function setYtAccount(key) {
  if (key && key !== 'main') localStorage.setItem('yt-account', key);
  else localStorage.removeItem('yt-account');
}

async function api(path, { method = 'GET', body, raw, account } = {}) {
  const res = await fetch(path, {
    method,
    headers: {
      'x-publish-studio': '1',
      'x-yt-account': account || ytAccount(),
      ...(body && !raw ? { 'content-type': 'application/json' } : {}),
    },
    body: raw || (body ? JSON.stringify(body) : undefined),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data;
}

function toast(text, bad = false) {
  const t = $('#toast');
  t.textContent = text;
  t.className = `toast${bad ? ' bad' : ''}`;
  t.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => (t.hidden = true), bad ? 9000 : 3500);
}

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const full = (n) => Number(n || 0).toLocaleString();
const compact = (n) => {
  n = Number(n || 0);
  if (Math.abs(n) < 10000) return n.toLocaleString();
  return new Intl.NumberFormat(undefined, { notation: 'compact', maximumFractionDigits: 1 }).format(n);
};
const secs = (iso) => {
  const m = /PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/.exec(iso || '') || [];
  return (+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + (+m[3] || 0);
};
const clock = (s) => {
  s = Math.round(s);
  const h = Math.floor(s / 3600);
  const mm = Math.floor((s % 3600) / 60);
  const ss = String(s % 60).padStart(2, '0');
  return h ? `${h}:${String(mm).padStart(2, '0')}:${ss}` : `${mm}:${ss}`;
};
const date = (iso) => new Date(iso).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
const shortDay = (d) => new Date(`${d}T00:00:00`).toLocaleDateString(undefined, { day: 'numeric', month: 'short' });

// ---------- status ----------

async function loadStatus() {
  let s;
  try {
    s = await api('/api/publish/status');
  } catch (e) {
    if (/No connected YouTube channel/.test(e.message) && ytAccount() !== 'main') {
      setYtAccount('main');
      return loadStatus();
    }
    throw e;
  }
  const yt = s.youtube;
  const pick = $('#ch-account');
  pick.innerHTML = (yt.accounts || [])
    .map((a) => `<option value="${a.key}">${(a.title || a.key).replace(/[&<>"]/g, '')}</option>`)
    .join('');
  pick.value = yt.account;
  pick.hidden = (yt.accounts || []).length < 2;
  if (!yt.connected) {
    $('#reconnect-text').innerHTML = 'YouTube is not connected. Connect it under <b>Accounts</b> on the Publish page.';
    $('#reconnect-btn').textContent = 'Open Publish';
    $('#reconnect-btn').onclick = () => (location.href = '/src/publish/publish.html');
    $('#reconnect').hidden = false;
    return false;
  }
  $('#ch-title').textContent = yt.channel.title;
  $('#ch-sub').textContent = `${full(yt.channel.subscribers)} subscribers · ${full(yt.channel.videos)} videos`;
  $('#studio').href = `https://studio.youtube.com/channel/${yt.channel.id}`;
  if (yt.channel.thumbnail) {
    $('#ch-avatar').src = yt.channel.thumbnail;
    $('#ch-avatar').hidden = false;
  }
  if (yt.missing?.length) {
    $('#reconnect-text').textContent =
      'Analytics, editing and comments need new YouTube permissions. Reconnect once to allow them.';
    $('#reconnect').hidden = false;
  }
  return true;
}

async function reconnect() {
  const slot = ytAccount() === 'main' ? 'main' : 'new';
  const { url } = await api(
    `/api/publish/youtube/connect?slot=${slot}&back=${encodeURIComponent(location.pathname)}`,
  );
  location.href = url;
}

// ---------- analytics ----------

async function loadAnalytics() {
  $('#tiles').innerHTML = ['Views', 'Watch time', 'Subscribers', 'Avg. view', 'Likes', 'Comments']
    .map((k) => `<div class="tile skeleton"><div class="k">${k}</div><div class="v">—</div></div>`)
    .join('');
  let a;
  try {
    a = await api(`/api/publish/youtube/analytics?days=${state.days}`);
  } catch (e) {
    const hint = /has not been used|disabled|accessNotConfigured/i.test(e.message)
      ? 'Turn on “YouTube Analytics API” in your Google Cloud project (APIs & Services → Library), then refresh.'
      : e.message;
    $('#tiles').innerHTML =
      `<div class="tile" style="grid-column:1/-1"><div class="k">Analytics unavailable</div><div class="s">${esc(hint)}</div></div>`;
    $('#chart').innerHTML = '';
    $('#top').innerHTML = '';
    return;
  }
  state.analytics = a;
  const t = a.totals;
  const net = (t.subscribersGained || 0) - (t.subscribersLost || 0);
  const tiles = [
    ['Views', compact(t.views), `last ${a.days} days`],
    [
      'Watch time',
      `${compact(Math.round((t.estimatedMinutesWatched || 0) / 60))} h`,
      `${full(t.estimatedMinutesWatched)} minutes`,
    ],
    [
      'Subscribers',
      `${net >= 0 ? '+' : ''}${full(net)}`,
      `${full(t.subscribersGained)} gained · ${full(t.subscribersLost)} lost`,
    ],
    ['Avg. view', clock(t.averageViewDuration || 0), 'per view'],
    ['Likes', compact(t.likes), `${full(t.shares)} shares`],
    ['Comments', compact(t.comments), ''],
  ];
  if (a.revenue !== null && a.revenue !== undefined)
    tiles.push(['Revenue', `$${Number(a.revenue).toFixed(2)}`, 'estimated']);
  $('#tiles').innerHTML = tiles
    .map(
      ([k, v, s]) =>
        `<div class="tile"><div class="k">${k}</div><div class="v">${v}</div><div class="s">${esc(s)}</div></div>`,
    )
    .join('');
  drawChart(a.daily);
  drawTable(a.daily);
  drawTop(a.top);
}

function niceMax(v) {
  if (v <= 5) return 5;
  const p = 10 ** Math.floor(Math.log10(v));
  return [1, 2, 2.5, 5, 10].map((m) => m * p).find((m) => m >= v);
}

function drawChart(daily) {
  const box = $('#chart');
  // days at the end with no row yet are not reported; earlier gaps are real zeros
  let last = daily.length - 1;
  while (last >= 0 && !daily[last].hasData) last--;
  const pending = daily.length - 1 - last;
  $('#chart-note').textContent = pending
    ? `last ${pending} day${pending > 1 ? 's' : ''} not reported by YouTube yet`
    : '';
  const data = daily.slice(0, last + 1);
  if (!data.length) {
    box.innerHTML =
      '<div class="empty-note">No views in this period yet. New channels take a few days to show numbers.</div>';
    return;
  }
  const W = box.clientWidth || 700;
  const H = box.clientHeight || 260;
  const m = { l: 44, r: 12, t: 12, b: 26 };
  const max = niceMax(Math.max(...data.map((d) => d.views), 1));
  const n = daily.length;
  const x = (i) => m.l + (n === 1 ? 0 : (i / (n - 1)) * (W - m.l - m.r));
  const y = (v) => m.t + (1 - v / max) * (H - m.t - m.b);
  const ticks = [0, max / 4, max / 2, (3 * max) / 4, max];
  const fmtTick = (v) => (max >= 10000 ? compact(v) : full(Math.round(v)));
  const line = data.map((d, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(d.views).toFixed(1)}`).join('');
  const area = `${line}L${x(data.length - 1).toFixed(1)},${y(0)}L${x(0).toFixed(1)},${y(0)}Z`;
  const step = Math.max(1, Math.ceil(n / 6));
  const xl = daily
    .map((d, i) =>
      i % step === 0 || i === n - 1
        ? `<text x="${x(i)}" y="${H - 6}" text-anchor="middle">${shortDay(d.day)}</text>`
        : '',
    )
    .join('');
  box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Daily views">
      <g class="axis">${ticks
        .map(
          (v) =>
            `<line x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}" stroke="var(--grid)" stroke-width="1"/><text x="${m.l - 8}" y="${y(v) + 4}" text-anchor="end">${fmtTick(v)}</text>`,
        )
        .join('')}${xl}</g>
      <path d="${area}" fill="var(--series)" fill-opacity="0.1"/>
      <path d="${line}" fill="none" stroke="var(--series)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
      <line id="cross" y1="${m.t}" y2="${H - m.b}" stroke="var(--muted)" stroke-width="1" visibility="hidden"/>
      <circle id="dot" r="4" fill="var(--series)" stroke="var(--panel)" stroke-width="2" visibility="hidden"/>
      <rect x="${m.l}" y="0" width="${W - m.l - m.r}" height="${H}" fill="transparent" id="hit"/>
    </svg><div class="tip" hidden></div>`;
  const svg = box.querySelector('svg');
  const tip = box.querySelector('.tip');
  const cross = svg.querySelector('#cross');
  const dot = svg.querySelector('#dot');
  svg.querySelector('#hit').addEventListener('mousemove', (e) => {
    const r = svg.getBoundingClientRect();
    const px = ((e.clientX - r.left) / r.width) * W;
    const i = Math.max(0, Math.min(data.length - 1, Math.round(((px - m.l) / (W - m.l - m.r)) * (n - 1))));
    const d = data[i];
    cross.setAttribute('x1', x(i));
    cross.setAttribute('x2', x(i));
    dot.setAttribute('cx', x(i));
    dot.setAttribute('cy', y(d.views));
    cross.setAttribute('visibility', 'visible');
    dot.setAttribute('visibility', 'visible');
    tip.hidden = false;
    tip.style.left = `${(x(i) / W) * r.width}px`;
    tip.style.top = `${(y(d.views) / H) * r.height}px`;
    tip.innerHTML = `${shortDay(d.day)}<br><b>${full(d.views)}</b> views · ${full(Math.round(d.minutes))} min watched${d.subs ? ` · ${d.subs > 0 ? '+' : ''}${d.subs} subs` : ''}`;
  });
  svg.querySelector('#hit').addEventListener('mouseleave', () => {
    tip.hidden = true;
    cross.setAttribute('visibility', 'hidden');
    dot.setAttribute('visibility', 'hidden');
  });
}

function drawTable(daily) {
  $('#chart-table').innerHTML =
    `<table><thead><tr><th>Day</th><th class="num">Views</th><th class="num">Minutes watched</th><th class="num">Subscribers</th></tr></thead><tbody>${daily
      .slice()
      .reverse()
      .map(
        (d) =>
          `<tr><td>${shortDay(d.day)}</td><td class="num">${d.hasData ? full(d.views) : '—'}</td><td class="num">${d.hasData ? full(Math.round(d.minutes)) : '—'}</td><td class="num">${d.hasData ? d.subs : '—'}</td></tr>`,
      )
      .join('')}</tbody></table>`;
}

function drawTop(top) {
  if (!top.length) {
    $('#top').innerHTML = '<li class="empty-note" style="display:block">No views in this period yet.</li>';
    return;
  }
  const max = Math.max(...top.map((r) => r.views), 1);
  $('#top').innerHTML = top
    .map(
      (r, i) => `<li title="${esc(r.title)}">
        <span class="rank">${i + 1}</span>
        <a href="https://youtu.be/${esc(r.video)}" target="_blank" rel="noopener"><img src="${esc(r.thumbnail || '')}" alt="" referrerpolicy="no-referrer"></a>
        <div><div class="t">${esc(r.title)}</div>
          <div class="barrow"><span class="bar"><i style="width:${(r.views / max) * 100}%"></i></span><span class="n">${compact(r.views)}</span></div>
          <div class="hint">${full(Math.round(r.estimatedMinutesWatched))} min · avg ${clock(r.averageViewDuration)} · +${full(r.subscribersGained)} subs</div>
        </div></li>`,
    )
    .join('');
}

// ---------- videos ----------

async function loadVideos(more = false) {
  try {
    const r = await api(`/api/publish/youtube/videos${more && state.next ? `?page=${state.next}` : ''}`);
    state.videos = more ? [...state.videos, ...r.videos] : r.videos;
    state.next = r.next;
    $('#videos-count').textContent = `${full(r.total)} uploads`;
  } catch (e) {
    $('#videos').innerHTML = `<tr><td colspan="7" class="empty-note">${esc(e.message)}</td></tr>`;
    return;
  }
  renderVideos();
}

function visibility(v) {
  if (v.publishAt && v.privacy === 'private')
    return {
      cls: 'scheduled',
      text: `Scheduled ${new Date(v.publishAt).toLocaleString(undefined, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })}`,
    };
  return {
    cls: v.privacy,
    text: { public: '● Public', unlisted: '◐ Unlisted', private: '○ Private' }[v.privacy] || v.privacy,
  };
}

function renderVideos() {
  const q = $('#vsearch').value.trim().toLowerCase();
  const list = state.videos.filter((v) => !q || v.title.toLowerCase().includes(q));
  $('#more').hidden = !state.next;
  if (!list.length) {
    $('#videos').innerHTML =
      `<tr><td colspan="7" class="empty-note">${state.videos.length ? 'No videos match.' : 'No uploads yet.'}</td></tr>`;
    return;
  }
  $('#videos').innerHTML = list
    .map((v) => {
      const vis = visibility(v);
      const dur = secs(v.duration);
      const short = dur && dur <= 180 ? '<span class="badge short">Short</span>' : '';
      const proc = v.processing && v.processing !== 'succeeded' ? ` · ${esc(v.processing)}` : '';
      return `<tr data-id="${esc(v.id)}">
        <td><a href="https://youtu.be/${esc(v.id)}" target="_blank" rel="noopener"><img src="${esc(v.thumbnail || '')}" alt="" referrerpolicy="no-referrer"></a></td>
        <td><div class="vt"><a href="https://youtu.be/${esc(v.id)}" target="_blank" rel="noopener">${esc(v.title)}</a>${short}</div>
          <div class="vs">${date(v.published)} · ${clock(dur)}${proc}</div></td>
        <td><button class="pill ${vis.cls}" data-act="vis">${esc(vis.text)}</button></td>
        <td class="num">${full(v.views)}</td>
        <td class="num">${full(v.likes)}</td>
        <td class="num">${full(v.comments)}</td>
        <td><div class="menu"><button data-act="menu" aria-label="More actions">⋯</button></div></td>
      </tr>`;
    })
    .join('');
}

function closeMenus() {
  $$('.menu .items').forEach((m) => m.remove());
}

$('#videos').addEventListener('click', (e) => {
  const btn = e.target.closest('[data-act]');
  if (!btn) return;
  const id = btn.closest('tr').dataset.id;
  const v = state.videos.find((x) => x.id === id);
  state.current = v;
  const act = btn.dataset.act;
  if (act === 'vis') return openVisibility(v);
  if (act === 'menu') {
    e.stopPropagation();
    const open = btn.parentElement.querySelector('.items');
    closeMenus();
    if (open) return;
    const items = document.createElement('div');
    items.className = 'items';
    items.innerHTML = `
      <button data-act="edit">✏️ Edit title, description, tags</button>
      <button data-act="vis">👁️ Visibility / schedule</button>
      <button data-act="thumb">🖼️ Change thumbnail</button>
      <button data-act="caps">💬 Add captions</button>
      <button data-act="pl">📃 Add to playlist</button>
      <a href="https://youtu.be/${esc(v.id)}" target="_blank" rel="noopener">▶ Watch on YouTube</a>
      <a href="https://studio.youtube.com/video/${esc(v.id)}/edit" target="_blank" rel="noopener">🛠️ Open in YouTube Studio</a>
      <button data-act="delete" class="danger">🗑️ Delete video</button>`;
    btn.parentElement.append(items);
    return;
  }
  closeMenus();
  if (act === 'edit') openEdit(v);
  if (act === 'thumb') openThumb(v);
  if (act === 'caps') openCaptions(v);
  if (act === 'pl') openPlaylist(v);
  if (act === 'delete') deleteVideo(v);
});
document.addEventListener('click', (e) => {
  if (!e.target.closest('.menu')) closeMenus();
});

function replaceVideo(updated) {
  state.videos = state.videos.map((v) => (v.id === updated.id ? { ...v, ...updated } : v));
  renderVideos();
}

async function save(change, done) {
  try {
    const updated = await api('/api/publish/youtube/video', {
      method: 'POST',
      body: { id: state.current.id, ...change },
    });
    replaceVideo(updated);
    toast('Saved on YouTube.');
    done?.();
  } catch (e) {
    toast(e.message, true);
  }
}

// edit
function openEdit(v) {
  $('#e-title').value = v.title;
  $('#e-desc').value = v.description || '';
  $('#e-tags').value = (v.tags || []).join(', ');
  $('#e-cat').value = v.categoryId || '24';
  $('#e-kids').value = v.kids ? 'yes' : 'no';
  counters();
  $('#edit').showModal();
}
function counters() {
  $$('[data-count]').forEach((em) => {
    const el = document.getElementById(em.dataset.count);
    em.textContent = `${el.value.length}/${em.dataset.max}`;
  });
}
['#e-title', '#e-desc'].forEach((s) => $(s).addEventListener('input', counters));
$('#e-save').addEventListener('click', () =>
  save(
    {
      title: $('#e-title').value,
      description: $('#e-desc').value,
      tags: $('#e-tags').value,
      categoryId: $('#e-cat').value,
      kids: $('#e-kids').value === 'yes',
    },
    () => $('#edit').close(),
  ),
);

// visibility
function openVisibility(v) {
  $('#vis-title').textContent = v.title;
  $$('#vis-seg button').forEach((b) => b.classList.toggle('on', b.dataset.v === v.privacy));
  $('#vis-when').value = '';
  $('#vis').showModal();
}
$('#vis-seg').addEventListener('click', (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  $$('#vis-seg button').forEach((x) => x.classList.toggle('on', x === b));
  $('#vis-when').value = '';
});
$('#vis-save').addEventListener('click', () => {
  const when = $('#vis-when').value;
  const privacy = $('#vis-seg button.on')?.dataset.v;
  if (
    !when &&
    privacy === 'public' &&
    state.current.privacy !== 'public' &&
    !confirm(`Make “${state.current.title}” public now? Everyone will be able to see it.`)
  )
    return;
  save(when ? { publishAt: new Date(when).toISOString() } : { privacy }, () => $('#vis').close());
});

// thumbnail
function openThumb(v) {
  const wrap = $('#thumb-list');
  const add = wrap.querySelector('.add');
  wrap.replaceChildren(
    ...state.images.map((img) => {
      const el = document.createElement('div');
      el.className = 'thumb';
      el.title = img.name;
      el.innerHTML = `<img src="/${encodeURI(img.ref)}" alt="">`;
      el.addEventListener('click', () => setThumb(v, img.ref));
      return el;
    }),
    add,
  );
  $('#thumb').showModal();
}
async function setThumb(v, ref) {
  try {
    await api('/api/publish/youtube/video/thumbnail', { method: 'POST', body: { id: v.id, image: ref } });
    toast('Thumbnail changed. YouTube may take a minute to show it.');
    $('#thumb').close();
    setTimeout(() => loadVideos(), 4000);
  } catch (e) {
    toast(e.message, true);
  }
}
$('#thumb-add').addEventListener('change', async (e) => {
  const f = e.target.files[0];
  e.target.value = '';
  if (!f) return;
  if (f.size > 2 * 1024 * 1024) return toast('Thumbnails must be under 2 MB.', true);
  try {
    const { ref } = await api(`/api/publish/upload?name=${encodeURIComponent(f.name)}`, { method: 'POST', raw: f });
    await loadMedia();
    await setThumb(state.current, ref);
  } catch (err) {
    toast(err.message, true);
  }
});

// captions
function openCaptions(v) {
  $('#caps-title').textContent = v.title;
  $('#caps-file').replaceChildren(...state.captions.map((c) => new Option(c.name, c.ref)));
  if (!state.captions.length) $('#caps-file').append(new Option('No caption files yet: add one with +', ''));
  $('#caps').showModal();
}
$('#caps-add').addEventListener('change', async (e) => {
  const f = e.target.files[0];
  e.target.value = '';
  if (!f) return;
  try {
    const { ref } = await api(`/api/publish/upload?name=${encodeURIComponent(f.name)}`, { method: 'POST', raw: f });
    await loadMedia();
    openCaptions(state.current);
    $('#caps-file').value = ref;
  } catch (err) {
    toast(err.message, true);
  }
});
$('#caps-save').addEventListener('click', async () => {
  const file = $('#caps-file').value;
  if (!file) return toast('Pick a caption file first.', true);
  try {
    await api('/api/publish/youtube/video/captions', {
      method: 'POST',
      body: { id: state.current.id, captions: file, language: $('#caps-lang').value },
    });
    toast('Captions uploaded.');
    $('#caps').close();
  } catch (e) {
    toast(e.message, true);
  }
});

// playlist
async function openPlaylist(v) {
  $('#pl-title').textContent = v.title;
  try {
    state.playlists = await api('/api/publish/youtube/playlists');
  } catch (e) {
    return toast(e.message, true);
  }
  $('#pl-list').replaceChildren(
    ...state.playlists.map((p) => new Option(`${p.title} (${p.count})`, p.id)),
    new Option('+ New playlist…', '__new'),
  );
  $('#pl').showModal();
}
$('#pl-save').addEventListener('click', async () => {
  let id = $('#pl-list').value;
  try {
    if (id === '__new') {
      const title = prompt('Name of the new playlist (it will be public):', 'The Hollow Collector');
      if (!title) return;
      id = (await api('/api/publish/youtube/playlists', { method: 'POST', body: { title, privacy: 'public' } })).id;
    }
    await api('/api/publish/youtube/playlist/add', {
      method: 'POST',
      body: { playlistId: id, videoId: state.current.id },
    });
    toast('Added to the playlist.');
    $('#pl').close();
  } catch (e) {
    toast(e.message, true);
  }
});

// delete
async function deleteVideo(v) {
  const typed = prompt(
    `Delete “${v.title}” from YouTube for good? Its views and comments are lost.\n\nType DELETE to confirm.`,
  );
  if (typed !== 'DELETE') return;
  try {
    await api('/api/publish/youtube/video/delete', { method: 'POST', body: { id: v.id } });
    state.videos = state.videos.filter((x) => x.id !== v.id);
    renderVideos();
    toast('Deleted from YouTube.');
  } catch (e) {
    toast(e.message, true);
  }
}

// ---------- comments ----------

async function loadComments() {
  const ul = $('#comments');
  try {
    const { threads } = await api('/api/publish/youtube/comments');
    if (!threads.length) return (ul.innerHTML = '<li class="empty-note" style="display:block">No comments yet.</li>');
    const titles = new Map(state.videos.map((v) => [v.id, v.title]));
    ul.innerHTML = threads
      .map(
        (t) => `<li data-id="${esc(t.id)}">
        <img src="${esc(t.avatar)}" alt="" referrerpolicy="no-referrer">
        <div>
          <div class="who"><b>${esc(t.author)}</b> · ${new Date(t.time).toLocaleDateString()}${t.likes ? ` · ♥ ${t.likes}` : ''}</div>
          <div class="txt">${esc(t.text)}</div>
          <div class="on-video">on <a href="https://youtu.be/${esc(t.videoId)}" target="_blank" rel="noopener">${esc(titles.get(t.videoId) || 'a video')}</a></div>
          ${t.replies.length ? `<div class="replies">${t.replies.map((r) => `<div><b>${esc(r.author)}</b>: ${esc(r.text)}</div>`).join('')}</div>` : ''}
          <div class="reply-box"><input placeholder="Reply…" maxlength="10000"><button class="btn small">Reply</button></div>
        </div></li>`,
      )
      .join('');
  } catch (e) {
    ul.innerHTML = `<li class="empty-note" style="display:block">${esc(e.message)}</li>`;
  }
}
$('#comments').addEventListener('click', async (e) => {
  const btn = e.target.closest('.reply-box button');
  if (!btn) return;
  const li = btn.closest('li');
  const input = li.querySelector('.reply-box input');
  const text = input.value.trim();
  if (!text) return;
  btn.disabled = true;
  try {
    const r = await api('/api/publish/youtube/comments/reply', {
      method: 'POST',
      body: { parentId: li.dataset.id, text },
    });
    input.value = '';
    let box = li.querySelector('.replies');
    if (!box) {
      box = document.createElement('div');
      box.className = 'replies';
      li.querySelector('.reply-box').before(box);
    }
    box.insertAdjacentHTML('beforeend', `<div><b>${esc(r.author || 'You')}</b>: ${esc(r.text)}</div>`);
    toast('Reply posted.');
  } catch (err) {
    toast(err.message, true);
  } finally {
    btn.disabled = false;
  }
});

// ---------- misc ----------

async function loadMedia() {
  const m = await api('/api/publish/media');
  state.images = m.images || [];
  state.captions = m.captions || [];
}

$$('[data-close]').forEach((b) => b.addEventListener('click', () => b.closest('dialog').close()));
$('#range').addEventListener('click', (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  $$('#range button').forEach((x) => x.classList.toggle('on', x === b));
  state.days = Number(b.dataset.v);
  loadAnalytics();
});
$('#refresh').addEventListener('click', () => {
  loadAnalytics();
  loadVideos().then(loadComments);
});
$('#more').addEventListener('click', () => loadVideos(true));
$('#vsearch').addEventListener('input', renderVideos);
$('#reconnect-btn').addEventListener('click', () => reconnect().catch((e) => toast(e.message, true)));
$('#chart-table-toggle').addEventListener('click', () => {
  const show = $('#chart-table').hidden;
  $('#chart-table').hidden = !show;
  $('#chart').hidden = show;
  $('#chart-table-toggle').textContent = show ? 'Show as chart' : 'Show as table';
});
let resizeTimer;
window.addEventListener('resize', () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => state.analytics && !$('#chart').hidden && drawChart(state.analytics.daily), 300);
});

$('#ch-account').addEventListener('change', (e) => {
  setYtAccount(e.target.value);
  location.reload();
});

const params = new URLSearchParams(location.search);
const notice = params.get('notice');
if (params.get('account')) setYtAccount(params.get('account'));
if (notice) {
  toast(notice, /not connected/i.test(notice));
  history.replaceState(null, '', location.pathname);
}
if (await loadStatus()) {
  loadMedia().catch(() => {});
  loadAnalytics();
  await loadVideos();
  loadComments();
}
