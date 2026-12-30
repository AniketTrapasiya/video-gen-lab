#!/usr/bin/env node
// Publishes exported videos to the owner's YouTube channel through the YouTube Data API.
//
//   node tools/youtube.mjs auth                      one-time sign-in in the browser; keeps a refresh token
//   node tools/youtube.mjs whoami                    which channel is connected
//   node tools/youtube.mjs upload <file.mp4> --title "..." [--description "..."] [--tags a,b,c]
//                                [--privacy private|unlisted|public] [--category 24] [--kids]
//
// Secrets stay outside the repository, in ~/.config/video-gen-lab/:
//   youtube-client.json   the OAuth client downloaded from Google Cloud ("Desktop app" type)
//   youtube-token.json    written by `auth`
// An upload is private unless --privacy says otherwise.
import { createServer } from 'node:http';
import { chmod, mkdir, readFile, stat, writeFile } from 'node:fs/promises';
import { openAsBlob } from 'node:fs';
import { homedir } from 'node:os';
import { basename, join } from 'node:path';
import { randomBytes } from 'node:crypto';

const DIR = join(homedir(), '.config', 'video-gen-lab');
const CLIENT = join(DIR, 'youtube-client.json');
const TOKEN = join(DIR, 'youtube-token.json');
const SCOPES = ['https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube.readonly'];

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

async function client() {
  let raw;
  try {
    raw = JSON.parse(await readFile(CLIENT, 'utf8'));
  } catch {
    fail(
      `No OAuth client found.\nIn Google Cloud: enable "YouTube Data API v3", create an OAuth client of type "Desktop app",\ndownload its JSON and save it as\n  ${CLIENT}`,
    );
  }
  const c = raw.installed || raw.web || raw;
  if (!c.client_id || !c.client_secret) fail(`${CLIENT} has no client_id / client_secret.`);
  return c;
}

async function tokenRequest(params) {
  const res = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', body: new URLSearchParams(params) });
  const body = await res.json();
  if (!res.ok) fail(`Google refused the sign-in: ${body.error} ${body.error_description || ''}`);
  return body;
}

/** One-time consent in the browser; Google sends the answer back to a port on this machine. */
async function auth() {
  const c = await client();
  const state = randomBytes(16).toString('hex');
  const code = await new Promise((resolve, reject) => {
    const server = createServer((req, res) => {
      const url = new URL(req.url, 'http://127.0.0.1');
      if (url.pathname !== '/') return res.writeHead(404).end();
      const ok = url.searchParams.get('state') === state && url.searchParams.get('code');
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      res.end(
        ok
          ? '<h2>Connected. You can close this tab.</h2>'
          : `<h2>Not connected: ${url.searchParams.get('error') || 'bad answer'}</h2>`,
      );
      server.close();
      if (ok) resolve({ code: url.searchParams.get('code'), redirect: `http://127.0.0.1:${server.address().port}` });
      else reject(new Error(url.searchParams.get('error') || 'the answer did not match this request'));
    });
    server.listen(0, '127.0.0.1', () => {
      const redirect = `http://127.0.0.1:${server.address().port}`;
      const ask = new URL('https://accounts.google.com/o/oauth2/v2/auth');
      ask.search = new URLSearchParams({
        client_id: c.client_id,
        redirect_uri: redirect,
        response_type: 'code',
        scope: SCOPES.join(' '),
        access_type: 'offline',
        prompt: 'consent',
        state,
      }).toString();
      console.log(`Open this address in your browser and allow access to your YouTube channel:\n\n${ask}\n\nWaiting…`);
    });
  });
  const tokens = await tokenRequest({
    code: code.code,
    client_id: c.client_id,
    client_secret: c.client_secret,
    redirect_uri: code.redirect,
    grant_type: 'authorization_code',
  });
  if (!tokens.refresh_token)
    fail('Google sent no refresh token. Remove this app under myaccount.google.com/permissions and run auth again.');
  await mkdir(DIR, { recursive: true });
  await writeFile(
    TOKEN,
    JSON.stringify(
      { refresh_token: tokens.refresh_token, scope: tokens.scope, saved: new Date().toISOString() },
      null,
      2,
    ),
  );
  await chmod(TOKEN, 0o600);
  console.log(`Connected. The token is kept in ${TOKEN}`);
  await whoami();
}

async function accessToken() {
  const c = await client();
  let saved;
  try {
    saved = JSON.parse(await readFile(TOKEN, 'utf8'));
  } catch {
    fail('Not connected yet. Run: node tools/youtube.mjs auth');
  }
  return (
    await tokenRequest({
      client_id: c.client_id,
      client_secret: c.client_secret,
      refresh_token: saved.refresh_token,
      grant_type: 'refresh_token',
    })
  ).access_token;
}

async function api(path, token, init = {}) {
  const res = await fetch(`https://www.googleapis.com${path}`, {
    ...init,
    headers: { authorization: `Bearer ${token}`, ...init.headers },
  });
  if (!res.ok) fail(`YouTube said ${res.status}: ${(await res.text()).slice(0, 600)}`);
  return res;
}

async function whoami() {
  const token = await accessToken();
  const { items = [] } = await (await api('/youtube/v3/channels?part=snippet,statistics&mine=true', token)).json();
  if (!items.length) fail('This Google account has no YouTube channel.');
  for (const ch of items)
    console.log(
      `Channel: ${ch.snippet.title} (${ch.id}), ${ch.statistics.subscriberCount ?? '?'} subscribers, ${ch.statistics.videoCount} videos`,
    );
}

function options(args) {
  const out = { _: [] };
  for (let i = 0; i < args.length; i++) {
    if (!args[i].startsWith('--')) out._.push(args[i]);
    else if (args[i] === '--kids') out.kids = true;
    else out[args[i].slice(2)] = args[++i];
  }
  return out;
}

async function upload(args) {
  const o = options(args);
  const file = o._[0];
  if (!file || !o.title)
    fail(
      'Usage: node tools/youtube.mjs upload <file.mp4> --title "..." [--description "..."] [--tags a,b] [--privacy private|unlisted|public]',
    );
  const privacy = o.privacy || 'private';
  if (!['private', 'unlisted', 'public'].includes(privacy)) fail('--privacy must be private, unlisted or public');
  const { size } = await stat(file).catch(() => fail(`No such file: ${file}`));
  const token = await accessToken();
  const meta = {
    snippet: {
      title: o.title.slice(0, 100),
      description: o.description || '',
      tags: o.tags ? o.tags.split(',').map((t) => t.trim()) : [],
      categoryId: o.category || '24',
    },
    status: { privacyStatus: privacy, selfDeclaredMadeForKids: Boolean(o.kids) },
  };
  // a resumable session: first the details, then the file itself
  const session = await api('/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', token, {
    method: 'POST',
    headers: {
      'content-type': 'application/json; charset=UTF-8',
      'x-upload-content-type': 'video/mp4',
      'x-upload-content-length': String(size),
    },
    body: JSON.stringify(meta),
  });
  const target = session.headers.get('location');
  if (!target) fail('YouTube opened no upload session.');
  console.log(`Uploading ${basename(file)} (${(size / 1e6).toFixed(1)} MB) as ${privacy}…`);
  const res = await fetch(target, {
    method: 'PUT',
    headers: { 'content-type': 'video/mp4', 'content-length': String(size) },
    body: await openAsBlob(file),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) fail(`The upload failed (${res.status}): ${JSON.stringify(body).slice(0, 600)}`);
  console.log(
    `Done: https://youtu.be/${body.id}  (privacy now: ${body.status?.privacyStatus}, upload: ${body.status?.uploadStatus})`,
  );
  if (body.status?.privacyStatus !== privacy)
    console.log(`Note: asked for ${privacy} but YouTube set ${body.status?.privacyStatus}.`);
}

const [command, ...rest] = process.argv.slice(2);
if (command === 'auth') await auth();
else if (command === 'whoami') await whoami();
else if (command === 'upload') await upload(rest);
else
  fail(
    'Commands: auth | whoami | upload <file.mp4> --title "..." [--description "..."] [--tags a,b] [--privacy private|unlisted|public]',
  );
