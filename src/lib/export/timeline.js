// Frame maths for export: which segment and local time a global frame belongs to, and how frames split into chunks.

export const FPS = 30;

/** Frames per chunk. Every chunk starts with a keyframe, so chunks can be encoded independently and in any order. */
export const CHUNK_FRAMES = 60;

/**
 * Output sizes. Scenes always draw in 1280x720 logical units; `scale` enlarges the vector drawing, so
 * 1080p and 4K are genuinely sharper, not upscaled.
 */
export const PRESETS = {
  '720p': { label: '720p', scale: 1, bitrate: 8e6, codecs: ['avc1.640028', 'avc1.4d0028', 'avc1.42001f'] },
  '1080p': { label: '1080p', scale: 1.5, bitrate: 14e6, codecs: ['avc1.640028', 'avc1.64002a', 'avc1.4d0028'] },
  '4k': { label: '4K', scale: 3, bitrate: 45e6, codecs: ['avc1.640033', 'avc1.640034'] },
};

/**
 * @param {{duration: number}[]} segments played back to back
 * @returns {{spans: {first: number, frames: number}[], totalFrames: number, duration: number}}
 */
export function buildTimeline(segments) {
  let first = 0;
  const spans = segments.map((s) => {
    const span = { first, frames: Math.round(s.duration * FPS) };
    first += span.frames;
    return span;
  });
  return { spans, totalFrames: first, duration: first / FPS };
}

/** Global frame number → segment index and the time inside that segment. */
export function locate(timeline, frame) {
  const index = timeline.spans.findIndex((s) => frame < s.first + s.frames);
  if (index < 0 || frame < 0) throw new RangeError(`frame ${frame} is outside the timeline`);
  return { index, t: (frame - timeline.spans[index].first) / FPS };
}

/** @returns {{id: number, start: number, end: number}[]} half-open frame ranges covering the whole timeline */
export function chunkRanges(totalFrames, size = CHUNK_FRAMES) {
  const ranges = [];
  for (let start = 0; start < totalFrames; start += size) {
    ranges.push({ id: ranges.length, start, end: Math.min(start + size, totalFrames) });
  }
  return ranges;
}

/** Short card shown between scenes in a combined export. */
export function titleCard(title, index, count) {
  const duration = 1.5;
  return {
    title: 'title card',
    duration,
    render(ctx, t, W, H) {
      ctx.fillStyle = '#0d1117';
      ctx.fillRect(0, 0, W, H);
      ctx.globalAlpha = Math.max(0, Math.min(1, t / 0.3, (duration - t) / 0.3));
      ctx.textAlign = 'center';
      ctx.fillStyle = '#8b949e';
      ctx.font = '28px system-ui, sans-serif';
      ctx.fillText(`${index} / ${count}`, W / 2, H / 2 - 50);
      ctx.fillStyle = '#e6edf3';
      ctx.font = 'bold 64px system-ui, sans-serif';
      ctx.fillText(title.replace(/^✨\s*/, ''), W / 2, H / 2 + 30);
      ctx.globalAlpha = 1;
    },
  };
}
