// The video library's knowledge of the exports folder: which series a file belongs to, a readable
// name for it, and which files are older versions. A file nobody described is still shown, under its own name.

/** Series, by how their file names begin. The first match wins. */
export const SERIES = [
  { id: 'hollow-collector', title: 'The Hollow Collector', match: /^(hollow-collector|rank-zero)-/ },
  { id: 'rain-song', title: 'Rain Song', match: /^rain-song/ },
  { id: 'candy-run', title: 'Candy Run', match: /^candy-run/ },
  { id: 'short-sample', title: 'Comedy short (samples)', match: /^short-(sample|style)/ },
  { id: 'last-light', title: 'The Last Light', match: /^the-last-light/ },
  { id: 'generated', title: 'Scenes generated in the studio', match: /^gen-/ },
];

/** What is known about single files: a title, a note, and `old` for a version that a newer file replaced. */
// working copies (raw renders, test clips): kept on disk, not shown on the page
export const RAW = /^zz-|-raw(-v\d+)?\.mp4$/;
export const NOTES = {
  'nameless-ep1-vertical.mp4': { title: 'NAMELESS Episode 1: No Command Works On Him' },
  'nameless-ep2-vertical.mp4': { title: 'NAMELESS Episode 2: The Name Duel' },
  'nameless-ep3-vertical.mp4': { title: 'NAMELESS Episode 3: The Silent Knight' },
  'konark-bhaag-1.mp4': { title: 'कोणार्क का रहस्य · भाग 1' },
  'konark-bhaag-2.mp4': { title: 'कोणार्क का रहस्य · भाग 2: आख़िरी पत्थर' },
  'konark-poori-kahani.mp4': { title: 'कोणार्क का रहस्य · पूरी कहानी' },
  'bhangarh-bhaag-1.mp4': { title: 'भानगढ़ का श्राप · भाग 1' },
  'bhangarh-bhaag-2.mp4': { title: 'भानगढ़ का श्राप · भाग 2: तांत्रिक का श्राप' },
  'bhangarh-poori-kahani.mp4': { title: 'भानगढ़ का श्राप · पूरी कहानी' },
  'nameless-ep4-vertical.mp4': { title: 'NAMELESS Episode 4: The Train' },
  'nameless-ep5-vertical.mp4': { title: 'NAMELESS Episode 5: The Teacher' },
  'nameless-ep6-vertical.mp4': { title: 'NAMELESS Episode 6: The Name (finale)' },
  'stick-chaiwala-talking.mp4': { title: 'The Chaiwala Was a Champion (talking version)' },
  'stick-delivery-talking.mp4': { title: 'They Robbed the Wrong Delivery Boy (talking version)' },
  'stick-sensei-talking.mp4': { title: 'My Master Tried to Break Me (talking version)' },
  'rank-zero-part1.mp4': {
    title: 'Part 1, first version',
    old: true,
    note: 'Earlier name "Rank Zero" and the first narrator.',
  },
  'rank-zero-part1-short.mp4': {
    title: 'Short, first version',
    old: true,
    note: 'Earlier name "Rank Zero" and the first narrator.',
  },
  'short-style-sample.mp4': { title: 'First style sample', old: true },
  'short-sample-detailed.mp4': { title: 'Sample with more detail', old: true },
  'short-sample-voices.mp4': { title: 'Sample with the new voices' },
};

const KINDS = [
  [/-part(\d+)-short-(\d+)-(.+)$/, (m) => `Part ${m[1]}, Short ${m[2]}: ${words(m[3])}`],
  [/-part(\d+)-reel-(\d+)-(.+)$/, (m) => `Part ${m[1]}, Reel ${m[2]}: ${words(m[3])} (under a minute)`],
  [/-short-(\d+)-(.+)$/, (m) => `Short ${m[1]}: ${words(m[2])}`],
  [/-reel-(\d+)-(.+)$/, (m) => `Reel ${m[1]}: ${words(m[2])} (under a minute)`],
  [/-motion-test-(.+)$/, (m) => `Motion test: ${words(m[1])}`],
  [/-part-?(\d+)$/, (m) => `Part ${m[1]}`],
];
const words = (s) => s.replace(/-/g, ' ').replace(/^./, (c) => c.toUpperCase());

/**
 * @param {string} name a file in exports/, e.g. "hollow-collector-short-1-hook.mp4"
 * @returns {{series: string, seriesTitle: string, title: string, old: boolean, note: string}}
 */
export function describe(name) {
  // "<name>-v1.mp4" is the earlier export of "<name>.mp4", kept when the video was made again
  const earlier = /-v\d+\.mp4$/.test(name);
  const stem = name.replace(/(-v\d+)?\.mp4$/, '');
  const series = SERIES.find((s) => s.match.test(name));
  const known =
    NOTES[name] || (earlier ? { old: true, note: 'Earlier version of this video; the newer one replaces it.' } : {});
  let title = known.title;
  if (!title) {
    const kind = KINDS.map(([re, make]) => [stem.match(re), make]).find(([m]) => m);
    title = kind ? kind[1](kind[0]) : series ? series.title : words(stem);
    if (earlier) title += ' (earlier version)';
  }
  return {
    series: series?.id ?? 'other',
    seriesTitle: series?.title ?? 'Other videos',
    title,
    old: Boolean(known.old),
    note: known.note || '',
  };
}

/**
 * Groups the exports into series, the series with the newest video first and each series newest first.
 * @param {Array<{name: string, size: number, time: number}>} files
 * @returns {Array<{id: string, title: string, newest: number, videos: Array<object>}>}
 */
export function library(files) {
  const groups = new Map();
  for (const file of files) {
    if (RAW.test(file.name)) continue;
    const info = describe(file.name);
    if (!groups.has(info.series))
      groups.set(info.series, { id: info.series, title: info.seriesTitle, newest: 0, videos: [] });
    const g = groups.get(info.series);
    g.videos.push({ ...file, ...info });
    g.newest = Math.max(g.newest, file.time);
  }
  const out = [...groups.values()].sort((a, b) => b.newest - a.newest);
  for (const g of out) g.videos.sort((a, b) => b.time - a.time);
  return out;
}

/**
 * The newest release: everything exported within a few hours of the newest video, older versions left out.
 * @param {Array<{name: string, size: number, time: number}>} files
 * @param {number} [hours] how far back from the newest video still counts as the same release
 */
export function latest(files, hours = 3) {
  const current = files
    .map((f) => ({ ...f, ...describe(f.name) }))
    .filter((f) => !f.old)
    .sort((a, b) => b.time - a.time);
  return current.filter((f) => current[0].time - f.time <= hours * 3600 * 1000);
}
