// Export worker: loads the scenes itself, then renders and encodes whichever frame ranges it is handed.
import { ChunkEncoder } from './chunk-encoder.js';
import { titleCard } from './timeline.js';

let encoder = null;

async function loadSegment(source) {
  if (source.kind === 'title') return titleCard(source.title, source.index, source.count);
  const scene = (await import(source.url)).default;
  // scenes with state (the lip-sync face) hand it over as a snapshot taken on the main thread
  if (source.snapshot !== undefined) scene.restore(source.snapshot);
  return { render: (ctx, t, W, H) => scene.render(ctx, t, W, H) };
}

self.onmessage = async ({ data }) => {
  try {
    if (data.type === 'init') {
      const segments = await Promise.all(data.sources.map(loadSegment));
      encoder = new ChunkEncoder(data.config, segments, data.timeline);
      self.postMessage({ type: 'ready' });
    } else if (data.type === 'chunk') {
      let reported = 0;
      const result = await encoder.encode(data.start, data.end, (done) => {
        self.postMessage({ type: 'progress', frames: done - reported });
        reported = done;
      });
      self.postMessage(
        { type: 'chunk', id: data.id, ...result },
        result.chunks.map((c) => c.data.buffer),
      );
    }
  } catch (e) {
    self.postMessage({ type: 'error', message: String(e?.stack || e) });
  }
};
