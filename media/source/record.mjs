// Renders the README demos frame by frame. Needs puppeteer and ffmpeg.
// node record.mjs <output folder> [film | a tile | a section ...]
import puppeteer from 'puppeteer';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const [out, ...only] = process.argv.slice(2);
const loaders = ['sliced', 'water', 'columns'];
const sections = [...loaders, 'expand', 'circle', 'morph', 'diagonal', 'curtain', 'stairs'];
const small = ['ribbons', 'years', 'receipt', 'slider', 'envelope', 'jars', 'sprite', 'metal'];
const newer = ['buttons', 'ink', 'stair', 'chapters', 'product', 'number', 'hello', ...small];
const names = only.length ? only : ['film', 'toggle', 'progress', 'heart', 'skeleton', 'tilted', 'tilt', ...sections, ...newer];
const browser = await puppeteer.launch({ headless: true });
for (const name of names) {
  const film = name === 'film', fresh = newer.includes(name), section = sections.includes(name) || (fresh && !small.includes(name)), fps = film ? 24 : 25;
  const page = await browser.newPage();
  page.on('pageerror', (e) => console.log(name, e.message));
  await page.setViewport(film ? { width: 1280, height: 720, deviceScaleFactor: 0.75 }
    : section ? { width: 960, height: 600, deviceScaleFactor: loaders.includes(name) ? 2 / 3 : 5 / 6 }
    : { width: 640, height: 400 });
  const url = pathToFileURL(path.join(here, film ? 'film.html' : fresh ? 'new.html' : section ? 'sections.html' : 'tiles.html'));
  if (!film) url.searchParams.set(section || fresh ? 'part' : 'tile', name);
  await page.goto(url.href, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  if (fresh) await page.waitForFunction(() => window.READY, { timeout: 60000 });
  const dir = path.join(out, name);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const total = Math.round((await page.evaluate(() => window.DURATION)) * fps);
  // Two passes over the loop: the first only settles the state, so the last frame meets the first.
  for (let i = film || (fresh && name !== 'buttons') ? 0 : -total; i < total; i++) {
    const t = ((i + total) % total) / fps;
    await page.evaluate(async (time, dt) => {
      window.frame(time, dt);
      void document.body.offsetWidth;
      for (const a of document.getAnimations()) {
        // Own clock: CSS transitions advance exactly one frame, whatever the screenshot takes.
        a.clock = (a.clock ?? -dt * 1000) + dt * 1000;
        a.pause();
        const end = a.effect.getComputedTiming().endTime;
        if (a.clock >= end) a.finish(); else a.currentTime = a.clock;
      }
      await new Promise((r) => requestAnimationFrame(r));
    }, t, 1 / fps);
    if (i >= 0) await page.screenshot({ path: path.join(dir, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 96 });
  }
  console.log(name, total, 'frames');
  await page.close();
}
await browser.close();
