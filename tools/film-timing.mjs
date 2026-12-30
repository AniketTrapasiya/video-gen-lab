// Prints when every line of the film is spoken, and flags lines that were pushed later than their cue
// or run past the end of their scene. Run after editing src/film/script.js.
import { scheduleLines } from '../src/film/scene.js';
import { CUES, SCENES } from '../src/film/script.js';

const verbose = process.argv.includes('--lines');
let problems = 0;
for (const scene of SCENES) {
  const lines = scheduleLines(scene.id);
  const pushed = lines.filter((line, i) => line.start > CUES[scene.id][i][0] + 0.01);
  const last = lines.at(-1);
  const overflow = last.end > scene.duration - 0.8;
  problems += overflow ? 1 : 0;
  console.log(
    `${scene.id}: last line ends ${last.end.toFixed(1)}s of ${scene.duration}s` +
      `${overflow ? '  <-- runs past the scene' : ''}${pushed.length ? `  (${pushed.length} pushed later)` : ''}`,
  );
  if (verbose || pushed.length) {
    for (const [i, line] of lines.entries()) {
      const cue = CUES[scene.id][i][0];
      const mark = line.start > cue + 0.01 ? `  <-- cue was ${cue}` : '';
      console.log(
        `   ${line.start.toFixed(1).padStart(5)}-${line.end.toFixed(1).padEnd(5)} ${line.who.padEnd(9)} ${line.en.slice(0, 60)}${mark}`,
      );
    }
  }
}
console.log(
  problems
    ? `\n${problems} scene(s) run past their end`
    : '\nevery scene fits (lines marked "pushed later" simply wait for the previous line)',
);
