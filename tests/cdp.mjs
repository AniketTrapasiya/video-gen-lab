// Command-line wrapper around tests/browser/browser.mjs, for ad-hoc checks and screenshots.
//
//   node tests/cdp.mjs <url> [--wait "<js expr that becomes truthy>"] [--eval "<js expr>"]
//                            [--shot out.png] [--count N --interval ms] [--full] [--timeout ms]
//
// --shot captures the 1280x720 canvas area at half size; --full captures the whole window.
// --count N takes a burst named out-0.png, out-1.png, ...
// Environment: CDP_GPU=1 uses the real GPU; CHROME_FLAGS adds Chrome flags.
import { launch } from './browser/browser.mjs';

const args = process.argv.slice(2);
const url = args[0];
const option = (name) => {
  const i = args.indexOf(name);
  return i > 0 ? args[i + 1] : undefined;
};
if (!url || url.startsWith('--')) {
  console.error(
    'usage: node tests/cdp.mjs <url> [--wait expr] [--eval expr] [--shot file.png] [--full] [--timeout ms]',
  );
  process.exit(2);
}

const CANVAS_CLIP = { x: 300, y: 16, width: 1280, height: 720, scale: 0.5 };
// --clip x,y,width,height,scale captures another region
const clipOption = option('--clip');
const customClip =
  clipOption &&
  Object.fromEntries(clipOption.split(',').map((v, i) => [['x', 'y', 'width', 'height', 'scale'][i], Number(v)]));
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const page = await launch();
let failed = false;
try {
  await page.goto(url);
  const wait = option('--wait');
  if (wait) await page.waitFor(wait, Number(option('--timeout') || 30000));
  else await sleep(1500);

  const expression = option('--eval');
  if (expression) console.log(await page.evaluate(expression));

  const shot = option('--shot');
  const count = Number(option('--count') || 1);
  for (let i = 0; shot && i < count; i++) {
    if (i) await sleep(Number(option('--interval') || 500));
    const file = count > 1 ? shot.replace(/\.png$/, `-${i}.png`) : shot;
    await page.screenshot(file, args.includes('--full') ? undefined : customClip || CANVAS_CLIP);
    console.error('saved', file);
  }
} catch (e) {
  console.error(String(e?.message || e));
  failed = true;
} finally {
  await page.close();
}
process.exit(failed ? 1 : 0);
