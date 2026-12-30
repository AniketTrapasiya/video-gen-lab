// Publish Studio front end (served by the main app server; API under /api/publish/).
// Google sends the sign-in back to 127.0.0.1, so keep the page there: drafts in localStorage then stay in one place.
if (location.hostname === 'localhost') location.replace(location.href.replace('//localhost', '//127.0.0.1'));
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => [...document.querySelectorAll(sel)];

const state = {
  status: null,
  videos: [],
  images: [],
  published: {},
  dims: {}, // ref -> { w, h, d }
  selected: null,
  filter: 'all',
  // "Pending": exported on/after this moment and not posted yet (videos posted outside Publish Studio can be ticked off)
  pendingSince: Number(localStorage.getItem('pending-since')) || Date.parse('2026-12-15T15:50:00+05:30'),
  pendingDone: new Set(JSON.parse(localStorage.getItem('pending-done') || '[]')),
  thumbnail: null,
  coverMs: null,
  polling: null,
};

// ---------- api ----------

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
  toast.timer = setTimeout(() => (t.hidden = true), bad ? 9000 : 4000);
}

const mb = (n) => (n > 1e9 ? `${(n / 1e9).toFixed(2)} GB` : `${(n / 1e6).toFixed(1)} MB`);
const ago = (t) => {
  const s = (Date.now() - t) / 1000;
  if (s < 60) return 'just now';
  if (s < 3600) return `${Math.round(s / 60)} min ago`;
  if (s < 86400) return `${Math.round(s / 3600)} h ago`;
  return new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
};
const clock = (sec) => `${Math.floor(sec / 60)}:${String(Math.round(sec % 60)).padStart(2, '0')}`;
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const words = (s) =>
  s
    .replace(/[-_]+/g, ' ')
    .trim()
    .replace(/\b\w/g, (c) => c.toUpperCase());
/** A first guess at a title from the file name, e.g.
 *  hollow-collector-part4-reel-5-cannot-be-collected.mp4 -> "Cannot Be Collected | Hollow Collector Part 4" */
function titleFromName(ref) {
  let base = ref
    .split('/')
    .pop()
    .replace(/\.[^.]+$/, '');
  if (ref.includes('/publish-uploads/')) base = base.replace(/-(?=[a-z]*\d)[a-z0-9]{6,10}$/, ''); // our upload stamp
  base = base.replace(/-v\d+$/, ''); // an older version's suffix
  const m = /^(.*?)-part-?(\d+)(?:-(?:short|reel|clip)-?\d*)?(?:-(.+))?$/i.exec(base);
  if (m) {
    const series = `${words(m[1])} Part ${m[2]}`;
    return (m[3] ? `${words(m[3])} | ${series}` : series).slice(0, 100);
  }
  return words(base).slice(0, 100);
}

// ---------- status ----------

async function loadStatus() {
  try {
    state.status = await api('/api/publish/status');
  } catch (e) {
    if (/No connected YouTube channel/.test(e.message) && ytAccount() !== 'main') {
      setYtAccount('main'); // that channel was disconnected
      return loadStatus();
    }
    toast(`Could not read account status: ${e.message}`, true);
    return;
  }
  const { youtube: yt, instagram: ig, ffmpeg } = state.status;
  $('#reconnect').hidden = !(yt.connected && yt.missing?.length);
  if (yt.connected) loadPlaylists();
  setChip(
    '#chip-yt',
    yt.connected ? yt.channel.title : yt.error ? 'needs reconnect' : 'not connected',
    yt.connected ? 'ok' : yt.error ? 'bad' : '',
  );
  const ytLogo = $('#chip-yt .logo, #chip-yt img.avatar');
  if (yt.connected && yt.channel.thumbnail) {
    const img = document.createElement('img');
    img.className = 'avatar';
    img.src = yt.channel.thumbnail;
    img.alt = '';
    img.referrerPolicy = 'no-referrer';
    ytLogo.replaceWith(img);
  }
  setChip('#chip-ig', ig.connected ? `@${ig.account.username}` : 'not connected', ig.connected ? 'ok' : '');
  setChip('#chip-ff', ffmpeg ? 'ready' : 'missing', ffmpeg ? 'ok' : 'bad');
  for (const [service, v] of Object.entries(state.status.voices || {})) {
    const el = $(`#vk-${service}-state`);
    if (el) {
      el.textContent = v.saved ? 'Key saved' : 'No key';
      el.className = `state ${v.saved ? 'ok' : ''}`;
    }
  }

  const accounts = yt.accounts || [];
  $('#yt-state').textContent = yt.connected
    ? `${accounts.length > 1 ? `${accounts.length} channels connected` : 'Connected'}`
    : yt.error || (yt.clientSaved ? 'Client saved, not signed in' : 'Not set up');
  $('#yt-state').className = `state ${yt.connected ? 'ok' : yt.error ? 'bad' : ''}`;
  $('#yt-redirect').textContent = yt.redirect;
  $('#yt-connect').hidden = !yt.clientSaved || !accounts.length;
  $('#yt-connect-new').hidden = !yt.clientSaved || !accounts.length;
  $('#yt-disconnect').hidden = true;
  $('#yt-accounts').innerHTML = accounts
    .map(
      (a) =>
        `<li><b>${esc(a.title || (a.key === 'main' ? 'Main channel' : a.id))}</b>${a.key === 'main' ? ' <span class="hint">(main)</span>' : ''}${a.key === yt.account ? ' <span class="hint">· selected</span>' : ''}${a.key === yt.account && yt.connected ? ` <span class="hint">· ${esc(yt.channel.subscribers ?? '?')} subscribers</span>` : ''} <button class="link danger" type="button" data-yt-forget="${esc(a.key)}">Disconnect</button></li>`,
    )
    .join('');
  // the channel picker on the YouTube card
  const pick = $('#yt-account');
  pick.innerHTML = accounts
    .map((a) => `<option value="${esc(a.key)}">${esc(a.title || (a.key === 'main' ? 'Main channel' : a.id))}</option>`)
    .join('');
  pick.value = yt.account;
  pick.hidden = accounts.length < 2;

  let igText = 'Not set up';
  if (ig.connected) {
    igText = `Connected: @${ig.account.username}`;
    if (ig.expires) igText += ` · token valid until ${new Date(ig.expires).toLocaleDateString()}`;
  }
  $('#ig-state').textContent = igText;
  $('#ig-state').className = `state ${ig.connected ? 'ok' : ''}`;
  $('#ig-disconnect').hidden = !ig.connected;
  updateCards();
}

function setChip(sel, text, cls) {
  const chip = $(sel);
  chip.querySelector('i').textContent = text;
  chip.classList.remove('ok', 'bad');
  if (cls) chip.classList.add(cls);
}

// ---------- library ----------

async function loadMedia() {
  const data = await api('/api/publish/media');
  Object.assign(state, data);
  renderVideos();
  renderThumbs();
  renderCaptions();
  if (state.selected) renderPosted();
}

function renderCaptions() {
  const sel = $('#yt-captions');
  const keep = sel.value;
  sel.replaceChildren(new Option('No captions', ''), ...(state.captions || []).map((c) => new Option(c.name, c.ref)));
  sel.value = (state.captions || []).some((c) => c.ref === keep) ? keep : '';
}

async function loadPlaylists(selectId) {
  const sel = $('#yt-playlist');
  let lists = [];
  try {
    lists = await api('/api/publish/youtube/playlists');
  } catch {
    // older sign-ins may lack the permission; the reconnect banner covers that
  }
  const keep = selectId || sel.value;
  sel.replaceChildren(
    new Option('No playlist', ''),
    ...lists.map((p) => new Option(`${p.title} (${p.count})`, p.id)),
    new Option('+ New playlist…', '__new'),
  );
  sel.value = lists.some((p) => p.id === keep) ? keep : '';
}

function shape(ref) {
  const d = state.dims[ref];
  if (!d) return null;
  return d.h > d.w * 1.1 ? 'vertical' : d.w > d.h * 1.1 ? 'wide' : 'square';
}

const isPending = (v) => v.time >= state.pendingSince && !state.published[v.ref] && !state.pendingDone.has(v.ref);
function savePending() {
  localStorage.setItem('pending-since', String(state.pendingSince));
  localStorage.setItem('pending-done', JSON.stringify([...state.pendingDone]));
}
function renderPendingBar() {
  const n = state.videos.filter(isPending).length;
  const b = $('#filters [data-f="pending"]');
  if (b) b.textContent = n ? `Pending (${n})` : 'Pending';
  const bar = $('#pending-bar');
  if (!bar) return;
  bar.hidden = state.filter !== 'pending';
  const when = new Date(state.pendingSince).toLocaleString(undefined, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
  bar.querySelector('.since').textContent = `Exported since ${when}, not posted yet`;
}

function renderVideos() {
  renderPendingBar();
  const q = $('#search').value.trim().toLowerCase();
  const list = state.videos.filter((v) => {
    if (q && !v.name.toLowerCase().includes(q)) return false;
    if (state.filter === 'new') return !state.published[v.ref];
    if (state.filter === 'pending') return isPending(v);
    if (state.filter === 'vertical' || state.filter === 'wide') return shape(v.ref) === state.filter;
    return true;
  });
  const ul = $('#videos');
  const existing = new Map([...ul.children].map((li) => [li.dataset.ref, li]));
  ul.replaceChildren(
    ...list.map((v) => {
      const li = existing.get(v.ref) || makeVideoItem(v);
      li.classList.toggle('on', v.ref === state.selected?.ref);
      const posts = state.published[v.ref] || [];
      const d = state.dims[v.ref];
      li.querySelector('.sub').innerHTML = [
        mb(v.size),
        d ? clock(d.d) : '',
        ago(v.time),
        posts.some((p) => p.target === 'youtube') ? '<span class="badge yt">YouTube</span>' : '',
        posts.some((p) => p.target === 'instagram') ? '<span class="badge ig">Instagram</span>' : '',
        state.filter === 'pending' ? `<button class="pend-done" data-done="${esc(v.ref)}" title="Posted somewhere else: take it off the Pending list">Done</button>` : '',
      ]
        .filter(Boolean)
        .join(' · ');
      return li;
    }),
  );
  if (!list.length) ul.innerHTML = '<li class="hint" style="display:block;cursor:default">No videos match.</li>';
}

function makeVideoItem(v) {
  const li = document.createElement('li');
  li.dataset.ref = v.ref;
  li.innerHTML = `<div class="tn"><video muted preload="metadata" src="/${encodeURI(v.ref)}#t=1"></video></div>
    <div><div class="name">${esc(v.name)}</div><div class="sub"></div></div>`;
  li.querySelector('video').addEventListener('loadedmetadata', (e) => {
    const el = e.target;
    state.dims[v.ref] = { w: el.videoWidth, h: el.videoHeight, d: el.duration };
    if (state.filter === 'vertical' || state.filter === 'wide') renderVideos();
    else
      li.querySelector('.sub').innerHTML = li
        .querySelector('.sub')
        .innerHTML.replace(mb(v.size), `${mb(v.size)} · ${clock(el.duration)}`);
  });
  li.addEventListener('click', () => select(v.ref));
  return li;
}

// ---------- editor ----------

const DRAFT_KEY = (ref) => `publish-draft-v2:${ref}`;

function select(ref) {
  saveDraft();
  const v = state.videos.find((x) => x.ref === ref);
  if (!v) return;
  state.selected = v;
  state.coverMs = null;
  state.thumbnail = null;
  $('#empty').hidden = true;
  $('#work').hidden = false;
  const player = $('#player');
  player.src = `/${encodeURI(ref)}#t=0.5`; // show a frame, not the black first one
  $('#meta').innerHTML = `<span><b>${esc(v.name)}</b></span><span>${mb(v.size)}</span>`;
  api(`/api/publish/info?file=${encodeURIComponent(ref)}`)
    .then((c) => {
      v.codecs = c;
      $('#meta').insertAdjacentHTML('beforeend', `<span>${c.video} · sound ${c.audio}</span>`);
      updateCards();
    })
    .catch(() => {});

  const draft = JSON.parse(localStorage.getItem(DRAFT_KEY(ref)) || 'null');
  const title = draft?.ytTitle ?? titleFromName(v.ref);
  $('#yt-title').value = title;
  $('#yt-desc').value = draft?.ytDesc ?? '';
  $('#yt-tags').value = draft?.ytTags ?? '';
  $('#ig-cap').value = draft?.igCap ?? '';
  $('#yt-when').value = '';
  setSeg('#yt-privacy', draft?.privacy || 'private');
  setSeg('#ig-type', 'REELS');
  state.thumbnail = draft?.thumbnail || null;
  $('#cover-at').textContent = 'Instagram picks the first frame';
  renderThumbs();
  renderPosted();
  renderVideos();
  counters();
}

function saveDraft() {
  const v = state.selected;
  if (!v) return;
  localStorage.setItem(
    DRAFT_KEY(v.ref),
    JSON.stringify({
      ytTitle: $('#yt-title').value,
      ytDesc: $('#yt-desc').value,
      ytTags: $('#yt-tags').value,
      igCap: $('#ig-cap').value,
      privacy: segValue('#yt-privacy'),
      thumbnail: state.thumbnail,
    }),
  );
}

function renderPosted() {
  const posts = state.published[state.selected?.ref] || [];
  $('#posted').innerHTML = posts
    .map(
      (p) =>
        `<span>${p.target === 'youtube' ? '<span class="badge yt">YouTube</span>' : '<span class="badge ig">Instagram</span>'} posted ${ago(p.time)} · <a href="${esc(p.url)}" target="_blank" rel="noopener">open</a></span>`,
    )
    .join('');
}

function renderThumbs() {
  const wrap = $('#thumbs');
  const add = wrap.querySelector('.add');
  wrap.replaceChildren(
    ...state.images.slice(0, 12).map((img) => {
      const el = document.createElement('div');
      el.className = `thumb${state.thumbnail === img.ref ? ' on' : ''}`;
      el.title = img.name;
      el.innerHTML = `<img src="/${encodeURI(img.ref)}" alt="" />`;
      el.addEventListener('click', () => {
        state.thumbnail = state.thumbnail === img.ref ? null : img.ref;
        renderThumbs();
        saveDraft();
      });
      return el;
    }),
    add,
  );
}

function setSeg(sel, value) {
  $$(`${sel} button`).forEach((b) => b.classList.toggle('on', b.dataset.v === value));
}
const segValue = (sel) => $(`${sel} button.on`)?.dataset.v;

function counters() {
  $$('[data-count]').forEach((em) => {
    const el = document.getElementById(em.dataset.count);
    const max = Number(em.dataset.max);
    em.textContent = `${el.value.length}/${max}`;
    em.classList.toggle('over', el.value.length > max);
  });
  const tags = ($('#ig-cap').value.match(/#[\p{L}\p{N}_]+/gu) || []).length;
  $('#ig-tags-count').textContent = tags ? `${tags}/30 hashtags` : '';
  $('#ig-tags-count').classList.toggle('over', tags > 30);
  updateCards();
}

function updateCards() {
  const s = state.status;
  if (!s) return;
  const ytOk = s.youtube.connected;
  const igOk = s.instagram.connected;
  const useYt = $('#use-yt');
  const useIg = $('#use-ig');
  if (!ytOk) useYt.checked = false;
  if (!igOk) useIg.checked = false;
  useYt.disabled = !ytOk;
  useIg.disabled = !igOk;
  $('#card-yt').classList.toggle('off', !useYt.checked);
  $('#card-ig').classList.toggle('off', !useIg.checked);

  const v = state.selected;
  const d = v && state.dims[v.ref];
  const player = $('#player');
  const dur = d?.d || player.duration || 0;
  const vertical = d ? d.h > d.w : player.videoHeight > player.videoWidth;

  $('#yt-kind').textContent = !ytOk
    ? 'Connect in Accounts'
    : v && dur
      ? vertical && dur <= 180
        ? 'Will appear as a Short'
        : 'Regular video'
      : '';
  const story = segValue('#ig-type') === 'STORIES';
  $('#ig-feed').closest('.field').style.display = story ? 'none' : '';
  $('#ig-cap').closest('.field').style.display = story ? 'none' : '';
  $('#cover-now').closest('.field').style.display = story ? 'none' : '';

  const warnings = [];
  if (!igOk) $('#ig-kind').textContent = 'Connect in Accounts';
  else if (v && dur) {
    $('#ig-kind').textContent = story ? 'Story · up to 60 s' : 'Reel · 3 s to 15 min';
    if (useIg.checked) {
      if (!story && (dur < 3 || dur > 900)) warnings.push('Reels must be 3 s to 15 min long.');
      if (story && dur > 60) warnings.push('Stories longer than 60 s may be refused.');
      if (!vertical) warnings.push('Instagram crops wide videos; vertical 9:16 looks best.');
      if (v.codecs?.audio === 'Opus' && !s.ffmpeg)
        warnings.push('Sound is Opus: install ffmpeg (sudo apt install ffmpeg) so Instagram accepts it.');
    }
  } else $('#ig-kind').textContent = '';
  if (useYt.checked && segValue('#yt-privacy') === 'public' && !$('#yt-when').value)
    warnings.push('YouTube: goes public immediately.');
  $('#warn').textContent = warnings.join(' ');
  $('#publish').disabled = !v || (!useYt.checked && !useIg.checked);
  $('#yt-privacy').classList.toggle('disabled', Boolean($('#yt-when').value));
}

// ---------- publish ----------

function buildRequest() {
  const v = state.selected;
  const body = { file: v.ref };
  if ($('#use-yt').checked) {
    const when = $('#yt-when').value;
    body.youtube = {
      title: $('#yt-title').value.trim(),
      description: $('#yt-desc').value,
      tags: $('#yt-tags').value,
      privacy: segValue('#yt-privacy'),
      publishAt: when ? new Date(when).toISOString() : undefined,
      categoryId: $('#yt-cat').value,
      kids: $('#yt-kids').value === 'yes',
      thumbnail: state.thumbnail || undefined,
      playlistId: $('#yt-playlist').value || undefined,
      captions: $('#yt-captions').value || undefined,
      captionsLang: $('#yt-captions').value ? $('#yt-captions-lang').value : undefined,
    };
  }
  if ($('#use-ig').checked) {
    body.instagram = {
      kind: segValue('#ig-type'),
      caption: $('#ig-cap').value,
      shareToFeed: $('#ig-feed').checked,
      thumbOffsetMs: state.coverMs ?? undefined,
    };
  }
  return body;
}

function confirmPublish() {
  const body = buildRequest();
  if (body.youtube && !body.youtube.title) return toast('YouTube needs a title.', true);
  const s = state.status;
  const parts = [];
  if (body.youtube) {
    const y = body.youtube;
    const vis = y.publishAt
      ? `scheduled for ${new Date(y.publishAt).toLocaleString()}`
      : y.privacy === 'public'
        ? '<span class="public">PUBLIC, visible to everyone right away</span>'
        : y.privacy;
    parts.push(
      `<div class="s"><b><span class="logo yt">▶</span> ${esc(s.youtube.channel.title)}</b>“${esc(y.title)}”<br><span class="hint">Visibility: ${vis}${y.thumbnail ? ' · custom thumbnail' : ''}</span></div>`,
    );
  }
  if (body.instagram) {
    const i = body.instagram;
    parts.push(
      `<div class="s"><b><span class="logo ig">◎</span> @${esc(s.instagram.account.username)}</b>${i.kind === 'STORIES' ? 'Story' : 'Reel'} · <span class="public">public as soon as it is processed</span><br><span class="hint">${esc((i.caption || '(no caption)').slice(0, 140))}</span></div>`,
    );
  }
  $('#confirm-body').innerHTML =
    `<p class="hint">${esc(state.selected.name)}</p><div class="summary">${parts.join('')}</div>`;
  $('#confirm').showModal();
}

async function publish() {
  $('#confirm').close();
  const body = buildRequest();
  saveDraft();
  $('#publish').disabled = true;
  try {
    await api('/api/publish/jobs', { method: 'POST', body });
    toast('Publishing started; progress is under Activity.');
    pollJobs();
  } catch (e) {
    toast(e.message, true);
  } finally {
    updateCards();
  }
}

async function pollJobs() {
  clearTimeout(state.polling);
  let jobs = [];
  try {
    jobs = await api('/api/publish/jobs');
  } catch {}
  renderJobs(jobs);
  const running = jobs.some((j) => !j.finished);
  if (running) state.polling = setTimeout(pollJobs, 1500);
  else if (pollJobs.wasRunning) loadMedia();
  pollJobs.wasRunning = running;
}

function renderJobs(jobs) {
  const ul = $('#jobs');
  if (!jobs.length) return (ul.innerHTML = '<li class="hint">Nothing published yet.</li>');
  ul.innerHTML = jobs
    .map((j) => {
      const targets = Object.entries(j.targets)
        .map(([name, t]) => {
          const cls = t.state === 'done' && t.warning ? 'done warn' : t.state;
          const label =
            name === 'youtube' ? '<span class="logo yt">▶</span> YouTube' : '<span class="logo ig">◎</span> Instagram';
          const pct = Math.round((t.progress || 0) * 100);
          return `<div class="target ${cls}">
            <div class="line">${label}<span class="hint" style="margin-left:auto">${t.state === 'running' ? `${pct}%` : t.state === 'done' ? '✓' : '✕'}</span></div>
            <div class="bar"><i style="width:${t.state === 'failed' ? 100 : pct}%"></i></div>
            <div class="msg">${esc(t.message)}${t.url ? ` · <a href="${esc(t.url)}" target="_blank" rel="noopener">open</a>` : ''}</div>
          </div>`;
        })
        .join('');
      return `<li class="job"><div class="t">${esc(j.title)}</div><div class="when">${ago(j.started)} · ${esc(j.file.split('/').pop())}</div>${targets}</li>`;
    })
    .join('');
}

// ---------- uploads from the computer ----------

async function uploadFile(file, label) {
  toast(`Adding ${label} ${file.name} (${mb(file.size)})…`);
  const { ref } = await api(`/api/publish/upload?name=${encodeURIComponent(file.name)}`, { method: 'POST', raw: file });
  await loadMedia();
  return ref;
}

// ---------- events ----------

$('#search').addEventListener('input', renderVideos);
$('#videos').addEventListener('click', (e) => {
  const b = e.target.closest('[data-done]');
  if (!b) return;
  e.stopPropagation();
  state.pendingDone.add(b.dataset.done);
  savePending();
  renderVideos();
}, true);
$('#pending-now')?.addEventListener('click', () => {
  state.pendingSince = Date.now();
  state.pendingDone.clear();
  savePending();
  renderVideos();
});
$('#pending-undo')?.addEventListener('click', () => {
  state.pendingDone.clear();
  savePending();
  renderVideos();
});
$('#filters').addEventListener('click', (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  state.filter = b.dataset.f;
  $$('#filters button').forEach((x) => x.classList.toggle('on', x === b));
  renderVideos();
});
$('#add-video').addEventListener('change', async (e) => {
  const f = e.target.files[0];
  e.target.value = '';
  if (!f) return;
  try {
    select(await uploadFile(f, 'video'));
  } catch (err) {
    toast(err.message, true);
  }
});
$('#add-thumb').addEventListener('change', async (e) => {
  const f = e.target.files[0];
  e.target.value = '';
  if (!f) return;
  if (f.size > 2 * 1024 * 1024) return toast('YouTube thumbnails must be under 2 MB.', true);
  try {
    state.thumbnail = await uploadFile(f, 'image');
    renderThumbs();
    saveDraft();
  } catch (err) {
    toast(err.message, true);
  }
});

$$('.seg').forEach((seg) =>
  seg.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    setSeg(`#${seg.id}`, b.dataset.v);
    updateCards();
    saveDraft();
  }),
);
['#yt-title', '#yt-desc', '#yt-tags', '#ig-cap'].forEach((s) =>
  $(s).addEventListener('input', () => {
    counters();
    clearTimeout(saveDraft.t);
    saveDraft.t = setTimeout(saveDraft, 400);
  }),
);
['#use-yt', '#use-ig', '#yt-when'].forEach((s) => $(s).addEventListener('change', updateCards));
$('#player').addEventListener('loadedmetadata', (e) => {
  const el = e.target;
  if (state.selected) state.dims[state.selected.ref] = { w: el.videoWidth, h: el.videoHeight, d: el.duration };
  $('#meta').insertAdjacentHTML(
    'beforeend',
    `<span>${el.videoWidth}×${el.videoHeight}</span><span>${clock(el.duration)}</span>`,
  );
  updateCards();
});
$('#cover-now').addEventListener('click', () => {
  const t = $('#player').currentTime;
  state.coverMs = Math.round(t * 1000);
  $('#cover-at').textContent = `Cover at ${t.toFixed(1)} s`;
});
$('#copy-yt').addEventListener('click', () => {
  const tags = $('#yt-tags')
    .value.split(',')
    .map((t) => t.trim().replace(/[^\p{L}\p{N}_]/gu, ''))
    .filter(Boolean)
    .slice(0, 15)
    .map((t) => `#${t}`);
  const parts = [$('#yt-title').value.trim(), $('#yt-desc').value.trim(), tags.join(' ')].filter(Boolean);
  $('#ig-cap').value = parts.join('\n\n').slice(0, 2200);
  counters();
  saveDraft();
});
$('#publish').addEventListener('click', confirmPublish);
$('#confirm-yes').addEventListener('click', publish);
$('#confirm-no').addEventListener('click', () => $('#confirm').close());

// accounts
$$('[data-open="settings"]').forEach((b) => b.addEventListener('click', () => $('#settings').showModal()));
$('#settings-close').addEventListener('click', () => $('#settings').close());
/** slot 'new' asks Google to let the user pick another account or channel. */
async function connectYoutube(slot = ytAccount() === 'main' ? 'main' : 'new') {
  const { url } = await api(`/api/publish/youtube/connect?slot=${slot}`);
  location.href = url;
}
$('#yt-connect-new').addEventListener('click', () => connectYoutube('new').catch((e) => toast(e.message, true)));
$('#yt-account').addEventListener('change', async (e) => {
  setYtAccount(e.target.value);
  await loadStatus();
  toast(`YouTube uploads now go to ${state.status?.youtube.channel?.title || 'that channel'}.`);
});
$('#yt-accounts').addEventListener('click', async (e) => {
  const key = e.target.dataset?.ytForget;
  if (!key) return;
  const name = e.target.parentElement.querySelector('b').textContent;
  if (!confirm(`Disconnect ${name} from this screen? Videos already scheduled there still go out.`)) return;
  try {
    await api('/api/publish/youtube/disconnect', { method: 'POST', account: key });
  } catch (err) {
    return toast(err.message, true);
  }
  if (key === ytAccount()) setYtAccount('main');
  loadStatus();
});
$('#yt-save').addEventListener('click', async () => {
  try {
    const id = $('#yt-id').value.trim();
    const secret = $('#yt-secret').value.trim();
    let json = $('#yt-client').value.trim();
    if (id || secret) {
      if (!/^[\w-]+\.apps\.googleusercontent\.com$/.test(id))
        throw new Error('The Client ID should end with .apps.googleusercontent.com');
      if (secret.length < 10) throw new Error('Paste the Client secret too (it usually starts with GOCSPX-).');
      json = { installed: { client_id: id, client_secret: secret } };
    } else if (!json) throw new Error('Paste the Client ID and Client secret first.');
    await api('/api/publish/youtube/client', { method: 'POST', body: { json } });
    $('#yt-id').value = $('#yt-secret').value = $('#yt-client').value = '';
    await connectYoutube();
  } catch (e) {
    toast(e.message, true);
  }
});
$('#yt-connect').addEventListener('click', () => connectYoutube().catch((e) => toast(e.message, true)));
$('#yt-disconnect').addEventListener('click', async () => {
  if (!confirm('Disconnect YouTube from this screen?')) return;
  await api('/api/publish/youtube/disconnect', { method: 'POST' });
  loadStatus();
});
$('#ig-save').addEventListener('click', async () => {
  const btn = $('#ig-save');
  btn.disabled = true;
  try {
    const { account } = await api('/api/publish/instagram/connect', {
      method: 'POST',
      body: { token: $('#ig-token').value, accountId: $('#ig-account').value.trim() || undefined },
    });
    $('#ig-token').value = '';
    toast(`Instagram connected: @${account.username}`);
    await loadStatus();
    $('#use-ig').checked = true;
    updateCards();
  } catch (e) {
    toast(e.message, true);
  } finally {
    btn.disabled = false;
  }
});
$('#ig-disconnect').addEventListener('click', async () => {
  if (!confirm('Disconnect Instagram from this screen?')) return;
  await api('/api/publish/instagram/disconnect', { method: 'POST' });
  loadStatus();
});

$$('[data-vk-save]').forEach((btn) =>
  btn.addEventListener('click', async () => {
    const service = btn.dataset.vkSave;
    btn.disabled = true;
    try {
      const { note } = await api('/api/publish/voices/key', {
        method: 'POST',
        body: { service, key: $(`#vk-${service}`).value },
      });
      $(`#vk-${service}`).value = '';
      toast(`Key saved: ${note}`);
      await loadStatus();
    } catch (e) {
      toast(e.message, true);
    } finally {
      btn.disabled = false;
    }
  }),
);
$$('[data-vk-forget]').forEach((btn) =>
  btn.addEventListener('click', async () => {
    if (!confirm('Remove this voice key from this computer?')) return;
    await api('/api/publish/voices/forget', { method: 'POST', body: { service: btn.dataset.vkForget } });
    loadStatus();
  }),
);

$('#yt-playlist').addEventListener('change', async (e) => {
  if (e.target.value !== '__new') return;
  const title = prompt('Name of the new playlist (it will be public):', 'The Hollow Collector');
  if (!title) return (e.target.value = '');
  try {
    const p = await api('/api/publish/youtube/playlists', { method: 'POST', body: { title, privacy: 'public' } });
    toast(`Playlist “${p.title}” created.`);
    await loadPlaylists(p.id);
  } catch (err) {
    toast(err.message, true);
    e.target.value = '';
  }
});
$('#add-captions').addEventListener('change', async (e) => {
  const f = e.target.files[0];
  e.target.value = '';
  if (!f) return;
  try {
    const ref = await uploadFile(f, 'captions');
    $('#yt-captions').value = ref;
  } catch (err) {
    toast(err.message, true);
  }
});
$('#reconnect-btn').addEventListener('click', () => connectYoutube().catch((e) => toast(e.message, true)));

// ---------- start ----------

const params = new URLSearchParams(location.search);
const notice = params.get('notice');
if (params.get('account')) setYtAccount(params.get('account')); // the channel just connected
if (notice) {
  toast(notice, /not connected/i.test(notice));
  history.replaceState(null, '', location.pathname);
}
await loadStatus();
if (state.status && !state.status.youtube.connected && !state.status.instagram.connected) $('#settings').showModal();
$('#use-yt').checked = Boolean(state.status?.youtube.connected);
$('#use-ig').checked = Boolean(state.status?.instagram.connected);
updateCards();
await loadMedia();
pollJobs();
