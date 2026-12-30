// Entry point: serves the app and its API. The work lives in server/:
//   routes.js    API endpoints          generate.js  text → scene (Claude)
//   tts.js       Piper voices           stt.js       Vosk dictation
//   http.js      JSON, bodies, static   process.js   helper programs
import http from 'node:http';
import { PORT } from './server/config.js';
import { HttpError, sendJson, serveStatic } from './server/http.js';
import { routes } from './server/routes.js';
import { usesApi } from './server/generate.js';

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  try {
    const handler = routes[`${req.method} ${url.pathname}`];
    if (handler) {
      const body = await handler(req, res, url);
      if (body !== undefined) sendJson(res, 200, body);
    } else if (url.pathname.startsWith('/api/')) {
      throw new HttpError(404, `no such endpoint: ${req.method} ${url.pathname}`);
    } else if (req.method === 'GET' || req.method === 'HEAD') {
      await serveStatic(req, res, url.pathname);
    } else {
      throw new HttpError(405, 'method not allowed');
    }
  } catch (e) {
    if (!(e instanceof HttpError)) console.error(`[${req.method} ${url.pathname}]`, e);
    if (res.headersSent) res.end();
    else sendJson(res, e instanceof HttpError ? e.status : 500, { error: e.message });
  }
});

server.listen(PORT, () => {
  console.log(`Video Gen Lab → http://localhost:${PORT}`);
  console.log(
    usesApi() ? 'Scene generator: Claude API' : 'Scene generator: logged-in Claude Code CLI (no API key needed)',
  );
});

// A failed helper process or request must never take the whole server down.
process.on('uncaughtException', (e) => console.error('[uncaught]', e));
process.on('unhandledRejection', (e) => console.error('[unhandled]', e));
