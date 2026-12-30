// Offline MP4 export. Every frame is rendered at an exact time (no dropped frames) and encoded with WebCodecs.
// Scenes are pure functions of time, so frame ranges are rendered in parallel on worker threads and the
// encoded chunks are stitched back in order. Falls back to the main thread if workers cannot be used.
import { Muxer, ArrayBufferTarget } from '../../vendor/mp4-muxer.mjs';
import { ChunkEncoder } from './chunk-encoder.js';
import { FPS, PRESETS, buildTimeline, chunkRanges } from './timeline.js';

export { PRESETS, titleCard } from './timeline.js';

const AUDIO_RATE = 48000;
const AUDIO_BITRATE_PER_CHANNEL = 96000;
const MAX_WORKERS = 8;

/**
 * One worker per physical core. `hardwareConcurrency` counts hyper-threads, and rasterizing is memory-bound,
 * so going past the physical cores made exports slower in testing (4-core/8-thread laptop: 3-4 workers was best).
 */
const defaultWorkers = () => Math.max(1, Math.min(MAX_WORKERS, Math.round((navigator.hardwareConcurrency || 2) / 2)));

async function firstSupported(candidates, isSupported) {
  for (const candidate of candidates) if (await isSupported(candidate)) return candidate;
  return null;
}

const sameBytes = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);

/** Mixes each segment's audio at its start time. Returns null when no segment has sound. */
async function mixAudio(segments, timeline) {
  if (!segments.some((s) => s.audio)) return null;
  // stereo if any segment is; mono sources are spread to both sides automatically
  const channels = Math.min(2, Math.max(...segments.map((s) => (s.audio ? s.audio.numberOfChannels : 1))));
  const ac = new OfflineAudioContext(channels, Math.ceil(timeline.duration * AUDIO_RATE), AUDIO_RATE);
  segments.forEach((segment, i) => {
    if (!segment.audio) return;
    const source = ac.createBufferSource();
    source.buffer = segment.audio; // resampled to 48 kHz automatically
    source.connect(ac.destination);
    source.start(timeline.spans[i].first / FPS);
  });
  return ac.startRendering();
}

/** Renders on the calling thread. Slower, but works for any scene and any browser with WebCodecs. */
async function encodeOnMainThread(config, segments, timeline, onFrames) {
  const encoder = new ChunkEncoder(config, segments, timeline);
  try {
    const results = [];
    for (const range of chunkRanges(timeline.totalFrames)) {
      let reported = 0;
      const result = await encoder.encode(
        range.start,
        range.end,
        (done) => {
          onFrames(done - reported);
          reported = done;
        },
        15,
      );
      results.push(result);
    }
    return { results, threads: 1 };
  } finally {
    encoder.close();
  }
}

/** Renders chunks on a pool of workers. Rejects if any worker fails, so the caller can fall back. */
function encodeOnWorkers(config, sources, timeline, onFrames, maxWorkers) {
  const ranges = chunkRanges(timeline.totalFrames);
  const size = Math.max(1, Math.min(ranges.length, maxWorkers));
  const results = new Array(ranges.length);
  const queue = [...ranges];
  let remaining = ranges.length;

  return new Promise((resolve, reject) => {
    const workers = [];
    const finish = (error) => {
      workers.forEach((w) => w.terminate());
      if (error) reject(error);
      else resolve({ results, threads: size });
    };
    const next = (worker) => {
      const range = queue.shift();
      if (range) worker.postMessage({ type: 'chunk', ...range });
    };
    for (let i = 0; i < size; i++) {
      const worker = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' });
      workers.push(worker);
      worker.onerror = (e) => finish(new Error(e.message || 'export worker failed to start'));
      worker.onmessage = ({ data }) => {
        if (data.type === 'error') return finish(new Error(data.message));
        if (data.type === 'progress') return onFrames(data.frames);
        if (data.type === 'chunk') {
          results[data.id] = { chunks: data.chunks, description: data.description };
          if (--remaining === 0) return finish();
        }
        next(worker); // 'ready' or a finished chunk: hand over more work
      };
      worker.postMessage({ type: 'init', config: { ...config, softwareCanvas: true }, sources, timeline });
    }
  });
}

async function encodeVideo(config, segments, timeline, onFrames, maxWorkers) {
  const sources = segments.map((s) => s.source);
  if (typeof Worker === 'function' && sources.every(Boolean)) {
    try {
      const out = await encodeOnWorkers(config, sources, timeline, onFrames, maxWorkers);
      // chunks from different encoders only stitch together if they share one decoder configuration
      const first = out.results[0].description;
      if (first && out.results.every((r) => r.description && sameBytes(r.description, first))) return out;
      console.warn('export: workers produced different decoder configurations, re-encoding on the main thread');
    } catch (e) {
      console.warn('export: parallel rendering failed, re-encoding on the main thread:', e);
    }
    onFrames(-Infinity); // restart the progress count
  }
  return encodeOnMainThread(config, segments, timeline, onFrames);
}

async function encodeAudio(audio, codec, muxer) {
  let failure = null;
  const encoder = new AudioEncoder({
    output: (chunk, meta) => muxer.addAudioChunk(chunk, meta),
    error: (e) => (failure = e),
  });
  const channels = audio.numberOfChannels;
  encoder.configure({
    codec,
    sampleRate: AUDIO_RATE,
    numberOfChannels: channels,
    bitrate: AUDIO_BITRATE_PER_CHANNEL * channels,
  });
  const tracks = Array.from({ length: channels }, (_, c) => audio.getChannelData(c));
  const step = AUDIO_RATE / 10;
  for (let offset = 0; offset < audio.length; offset += step) {
    const frames = Math.min(step, audio.length - offset);
    // planar layout: all of the left channel, then all of the right
    const planar = new Float32Array(frames * channels);
    tracks.forEach((track, c) => planar.set(track.subarray(offset, offset + frames), c * frames));
    const data = new AudioData({
      format: 'f32-planar',
      sampleRate: AUDIO_RATE,
      numberOfChannels: channels,
      numberOfFrames: frames,
      timestamp: Math.round((offset / AUDIO_RATE) * 1e6),
      data: planar,
    });
    encoder.encode(data);
    data.close();
  }
  await encoder.flush();
  encoder.close();
  if (failure) throw failure;
}

/**
 * @typedef {object} ExportSegment
 * @property {string} title
 * @property {number} duration seconds
 * @property {(ctx: OffscreenCanvasRenderingContext2D, t: number, W: number, H: number) => void} render
 * @property {AudioBuffer} [audio]
 * @property {object} [source] how a worker can rebuild this segment; without it the export stays on the main thread
 */

/**
 * @param {ExportSegment[]} segments played back to back
 * @param {{W: number, H: number, preset?: keyof typeof PRESETS, workers?: number, onProgress?: (message: string) => void}} options
 */
export async function exportMp4(
  segments,
  { W, H, preset = '720p', workers = defaultWorkers(), onProgress = () => {} },
) {
  const { scale, bitrate, codecs } = PRESETS[preset];
  const timeline = buildTimeline(segments);
  // H.264 needs even dimensions
  const width = Math.round((W * scale) / 2) * 2;
  const height = Math.round((H * scale) / 2) * 2;

  const codec = await firstSupported(
    codecs,
    async (c) => (await VideoEncoder.isConfigSupported({ codec: c, width, height, bitrate, framerate: FPS })).supported,
  );
  if (!codec)
    throw new Error(`this browser cannot encode H.264 at ${width}x${height} (try Chrome or Edge, or a smaller size)`);

  let framesDone = 0;
  const onFrames = (n) => {
    framesDone = Math.max(0, framesDone + n);
    onProgress(
      `Rendering ${Math.round((100 * framesDone) / timeline.totalFrames)}% (${framesDone} / ${timeline.totalFrames} frames)`,
    );
  };
  const config = { W, H, scale: width / W, codec, bitrate };
  const [video, audio] = await Promise.all([
    encodeVideo(config, segments, timeline, onFrames, workers),
    mixAudio(segments, timeline),
  ]);

  // AAC plays everywhere; Opus-in-MP4 is the fallback where the browser has no AAC encoder
  const audioCodec =
    audio &&
    (await firstSupported(
      [
        ['mp4a.40.2', 'aac'],
        ['opus', 'opus'],
      ],
      async ([c]) =>
        (
          await AudioEncoder.isConfigSupported({
            codec: c,
            sampleRate: AUDIO_RATE,
            numberOfChannels: audio.numberOfChannels,
            bitrate: AUDIO_BITRATE_PER_CHANNEL * audio.numberOfChannels,
          })
        ).supported,
    ));

  onProgress('Writing the MP4…');
  const muxer = new Muxer({
    target: new ArrayBufferTarget(),
    video: { codec: 'avc', width, height, frameRate: FPS },
    audio: audioCodec
      ? { codec: audioCodec[1], numberOfChannels: audio.numberOfChannels, sampleRate: AUDIO_RATE }
      : undefined,
    fastStart: 'in-memory',
  });
  let meta = {
    decoderConfig: { codec, codedWidth: width, codedHeight: height, description: video.results[0].description },
  };
  for (const { chunks } of video.results) {
    for (const chunk of chunks) {
      muxer.addVideoChunkRaw(chunk.data, chunk.type, chunk.timestamp, chunk.duration, meta);
      meta = undefined; // only the first chunk carries the decoder configuration
    }
  }
  if (audioCodec) await encodeAudio(audio, audioCodec[0], muxer);
  muxer.finalize();

  return {
    blob: new Blob([muxer.target.buffer], { type: 'video/mp4' }),
    frames: timeline.totalFrames,
    duration: timeline.duration,
    width,
    height,
    threads: video.threads,
    audioCodec: audioCodec ? audioCodec[1] : null,
  };
}
