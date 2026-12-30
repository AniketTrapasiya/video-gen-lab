// Renders a range of frames and encodes them to H.264. Runs unchanged in a worker or on the main thread.
import { FPS, locate } from './timeline.js';

const MAX_QUEUE = 8;
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

export class ChunkEncoder {
  /**
   * @param {{W: number, H: number, scale: number, codec: string, bitrate: number, softwareCanvas?: boolean}} config
   *   W and H are logical units
   * @param {{render: Function}[]} segments
   * @param {ReturnType<typeof import('./timeline.js').buildTimeline>} timeline
   */
  constructor(config, segments, timeline) {
    this.config = config;
    this.segments = segments;
    this.timeline = timeline;
    this.width = Math.round(config.W * config.scale);
    this.height = Math.round(config.H * config.scale);
    this.canvas = new OffscreenCanvas(this.width, this.height);
    // Workers use a CPU-backed canvas: each one rasterizes on its own core and frames need no GPU read-back,
    // which is the shared bottleneck when several workers draw on GPU canvases. Measured ~3x faster on light scenes.
    this.ctx = this.canvas.getContext('2d', config.softwareCanvas ? { willReadFrequently: true } : undefined);
    this.output = [];
    this.description = null;
    this.failure = null;
    this.encoder = new VideoEncoder({
      output: (chunk, meta) => {
        const data = new Uint8Array(chunk.byteLength);
        chunk.copyTo(data);
        this.output.push({ data, type: chunk.type, timestamp: chunk.timestamp, duration: chunk.duration });
        const description = meta?.decoderConfig?.description;
        if (description) this.description = new Uint8Array(description.buffer ?? description).slice();
      },
      error: (e) => (this.failure = e),
    });
    this.encoder.configure({
      codec: config.codec,
      width: this.width,
      height: this.height,
      bitrate: config.bitrate,
      framerate: FPS,
      avc: { format: 'avc' },
    });
  }

  /**
   * Encodes frames [start, end). The first frame is a keyframe, so the result decodes on its own.
   * @param {(framesDone: number) => void} [onProgress]
   * @param {number} [yieldEvery] give the event loop a turn every N frames (needed on the main thread)
   */
  async encode(start, end, onProgress, yieldEvery = 0) {
    const { W, H, scale } = this.config;
    this.output = [];
    for (let frame = start; frame < end; frame++) {
      const { index, t } = locate(this.timeline, frame);
      this.ctx.save();
      this.ctx.scale(scale, scale);
      this.segments[index].render(this.ctx, t, W, H);
      this.ctx.restore();
      const videoFrame = new VideoFrame(this.canvas, {
        timestamp: Math.round((frame * 1e6) / FPS),
        duration: Math.round(1e6 / FPS),
      });
      this.encoder.encode(videoFrame, { keyFrame: frame === start });
      videoFrame.close();
      if (this.failure) throw this.failure;
      while (this.encoder.encodeQueueSize > MAX_QUEUE) await pause(2);
      const done = frame - start + 1;
      if (done % 10 === 0 || frame === end - 1) onProgress?.(done);
      if (yieldEvery && done % yieldEvery === 0) await pause(0);
    }
    await this.encoder.flush();
    if (this.failure) throw this.failure;
    return { chunks: this.output, description: this.description };
  }

  close() {
    if (this.encoder.state !== 'closed') this.encoder.close();
  }
}
