// Minimal headless-Chrome driver over the DevTools protocol (no dependencies beyond Node 22).
import { spawn } from 'node:child_process';
import { writeFile, mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/**
 * @param {object} [options]
 * @param {boolean} [options.gpu] use the real GPU, like a normal Chrome window (default: CDP_GPU env var)
 * @param {string[]} [options.flags] extra Chrome flags (default: CHROME_FLAGS env var, space separated)
 * @param {(line: string) => void} [options.onConsole] receives console output and uncaught exceptions
 */
export async function launch({
  gpu = Boolean(process.env.CDP_GPU),
  flags = (process.env.CHROME_FLAGS || '').split(' ').filter(Boolean),
  width = 1600,
  height = 1000,
  onConsole = (line) => console.error(line),
} = {}) {
  const port = 9300 + Math.floor(Math.random() * 500);
  const profile = await mkdtemp(path.join(tmpdir(), 'cdp-'));
  const chrome = spawn(
    process.env.CHROME_BIN || 'google-chrome',
    [
      '--headless=new',
      ...(gpu ? ['--enable-gpu', '--ignore-gpu-blocklist'] : ['--disable-gpu']),
      `--remote-debugging-port=${port}`,
      `--user-data-dir=${profile}`,
      '--autoplay-policy=no-user-gesture-required',
      `--window-size=${width},${height}`,
      '--hide-scrollbars',
      ...flags,
      'about:blank',
    ],
    { stdio: 'ignore' },
  );

  let target;
  for (let i = 0; i < 50 && !target; i++) {
    await sleep(200);
    try {
      const pages = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
      target = pages.find((p) => p.type === 'page');
    } catch {
      // Chrome is still starting
    }
  }
  if (!target) {
    chrome.kill();
    throw new Error('Chrome did not start');
  }

  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((resolve) => (ws.onopen = resolve));
  let nextId = 0;
  const pending = new Map();
  ws.onmessage = (message) => {
    const msg = JSON.parse(message.data);
    if (msg.id && pending.has(msg.id)) {
      pending.get(msg.id)(msg);
      pending.delete(msg.id);
    }
    if (msg.method === 'Runtime.consoleAPICalled') {
      onConsole(`[console] ${msg.params.args.map((a) => a.value ?? a.description).join(' ')}`);
    }
    if (msg.method === 'Runtime.exceptionThrown') {
      const details = msg.params.exceptionDetails;
      onConsole(`[exception] ${details.exception?.description || details.text}`);
    }
  };
  const send = (method, params = {}) =>
    new Promise((resolve) => {
      const id = ++nextId;
      pending.set(id, resolve);
      ws.send(JSON.stringify({ id, method, params }));
    });

  await send('Runtime.enable');
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });

  const page = {
    goto: (url) => send('Page.navigate', { url }),

    /** Evaluates a JS expression in the page; promises are awaited. */
    async evaluate(expression) {
      const { result } = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
      return result?.result?.value;
    },

    /** Polls until the expression is truthy. */
    async waitFor(expression, timeout = 30000) {
      const start = Date.now();
      while (!(await page.evaluate(expression))) {
        if (Date.now() - start > timeout) throw new Error(`timed out waiting for: ${expression}`);
        await sleep(250);
      }
    },

    /** @param {{x: number, y: number, width: number, height: number, scale: number}} [clip] */
    async screenshot(file, clip) {
      const { result } = await send('Page.captureScreenshot', clip ? { format: 'png', clip } : { format: 'png' });
      await writeFile(file, Buffer.from(result.data, 'base64'));
    },

    async close() {
      ws.close();
      chrome.kill();
      await rm(profile, { recursive: true, force: true }).catch(() => {});
    },
  };
  return page;
}
