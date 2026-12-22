# Creative libraries: canvas effects, generative patterns, handwriting, ASCII, pigment colour, shaders, clouds, map posters

Checked **2026-12-22**. For each library: the commit read, the version tested, a short example written here from its
documented API, the measured cost, the licence in plain words, and the traps. The rules of `references/design-sources/guide.md` still apply: take
behaviour, keep the project's own colours and type, **one signature effect per page**. Libraries that were already
described are in `references/design-sources/libraries.md`; this file only adds what is missing there.

**How it was tested.** Pinned versions, installed with `npm install --ignore-scripts`, built with Vite 8.4.5 and React 19.3.1,
opened in headless Chromium 159 (GPU on, 1280 × 720), once with normal motion and once with `prefers-reduced-motion: reduce`.
Every JavaScript example below ran with no console errors. Not tested: Safari, Firefox, real phones, screen readers.
Sizes are gzip. "+ React" means on top of the 67 KB that React and React DOM weigh in the same build.

## Pick by need

| Need | Library | Cost measured | Licence | Tested |
|---|---|---|---|---|
| Fluid, frost, glass or fire over real, clickable HTML | Canvas UI | Liquid: +6 KB + React | MIT + Commons Clause | yes |
| A whole shadcn/ui look drawn by hand on paper | Looseleaf | one Button: +237 KB + React, plus fonts | MIT | yes |
| Generative tile patterns from a few lines of CSS | css-doodle | 110 KB | MPL-2.0 (from 0.76.0) | yes |
| A word that writes itself in handwriting | Tegaki | 140 KB with Caveat, plus the font | MIT, fonts OFL | yes |
| Animated text-character art, README banners | ascii.rest | donut: +8 KB + React | MIT | yes |
| Mixing colours like paint (blue + yellow = green) | Spectral.js | 7 KB | MIT | yes |
| A procedural material or phenomenon as one shader | GLSL Studies | one file, a few KB | MIT + third-party notices | yes, 1 of 1,000 |
| Real volumetric clouds you can light and fly through | Cloud Lab | about 3.5 MB of files | MIT | yes |
| A printed poster of a city's streets | maptoposter | a Python tool, nothing on the page | MIT; data ODbL | **UNTESTED** |
| Isometric line figures that answer the pointer | Hairline (lucasmarkes) | one figure: 7 KB | MIT | yes |
| Outline and solid icons drawn for 16 and 20 px | Hairline Icons (Hairline UI) | one icon: +1 KB + React | MIT | yes |
| Timelines and scroll scenes | GSAP | see `gsap-*` | GSAP standard licence | not here |
| 3D engine | three.js | see `threejs-*` | MIT | not here |

**Names that mislead.** On npm, `canvas-ui`, `looseleaf` and `cloud-lab` are **other people's packages**, and there is no
`hairline-icons`, `glsl-studies` or `@bas3line/ascii`. The npm `cloud-lab` is an unrelated command-line tool that sends data to
a database. Use only the commands below.

---

## Canvas UI

`github.com/DavidHDev/canvas-ui`, commit `004b833` (2026-12-02). What it is and the first advice: `references/design-sources/libraries.md`.
New here: tested code, numbers and the exact licence limits.

- **For:** one effect over a hero or a section that must stay real HTML. 38 components; each exists for React, Solid, Preact,
  Vue, Svelte and plain JS, in WebGL and WebGPU.
- **Not for:** a whole app, forms and tables, or a page whose idea depends on the full effect in every browser.
- **Install:** source is copied in, no package to update: `npx shadcn@latest add @canvas-ui/liquid-react`
  (needs a `components.json`; swap `react` for `vanilla`, `vue`, `svelte`, `solid`, `preact`; add `-webgpu` for that build).

```jsx
import { Liquid } from '@/components/canvasui/Liquid';

<Liquid style={{ height: 420 }} color={[0.06, 0.46, 0.43]}>
  <main><h1>Harbour tours</h1><p>Every day at ten.</p><a href="#book">Book a seat</a></main>
</Liquid>
```

- **Seen:** the heading could be selected, the link took keyboard focus and worked. The trail follows the pointer and is subtle
  at the default settings.
- **Licence:** MIT + Commons Clause. Free inside a site, app or client project, also a paid one. Not allowed: selling or
  passing on the components themselves, alone, in a bundle, **or ported**. So never in a template, UI kit or skill you hand out.
- **Accessibility:** the output canvas is `aria-hidden`; the content stays in the page. Liquid ignores the pointer under reduced
  motion (seen still). Check each other component before use.
- **Traps:** the live-HTML path needs the HTML-in-canvas API (Chrome 157 and later by its README; Android falls back). Design
  the fallback first. The wrapper needs a height, because the content scrolls inside it. Object effects also bring in three.js.

## Looseleaf

`github.com/kevintngo/looseleaf`, commit `4bdb647` (2026-11-01). shadcn/ui parts with hand-drawn outlines, paper and stickers.

- **For:** a product whose whole voice is a notebook: a children's tool, a class, a recipe or journal app, a playful prototype.
- **Not for:** one hand-drawn accent on a normal site (draw one SVG), finance, health or dense work screens, or any **Greek** text.
- **Install:** run `npx shadcn@latest init` first, add the registry to `components.json`, then add parts:

```json
{ "registries": { "@looseleaf": "https://kevintngo.github.io/looseleaf/r/{name}.json" } }
```

```jsx
// npx shadcn@latest add @looseleaf/button
import { InkProvider } from '@/lib/ink/react';
import { Button } from '@/components/ui/button';

<InkProvider><Button className="min-h-11">Save the list</Button></InkProvider>
```

- **Cost:** heavy. One Button added 237 KB of JavaScript, mostly generated paper and pen textures, before fonts.
- **Licence:** MIT for code, art and Kevin Sans (its file names public-domain Hershey letters as the origin). IBM Plex Mono is
  OFL: keep its licence text if you ship the font files.
- **Accessibility:** Radix behaviour underneath. The default button measured 36 px high, so add `min-h-11` for touch.
  `<InkProvider motion="reduced">` forces calm; the default follows the system.
- **Traps:**
  - **Kevin Sans has no Greek letters** (0 of the basic Greek range in both files). Greek labels fall to another font.
  - The first component that draws **loads the font from github.io**, a third-party request on every visit. Host the two
    `woff2` files yourself and put `data-ll-fonts` on your own `<style>` or `<link>`: the outside request stopped in the test.
  - Without `init` the build fails on the missing `@/lib/utils`.
  - Adding a part also writes the paper theme over the colour tokens in the global CSS. Commit first. Do not try it in a finished project.

## css-doodle

`github.com/css-doodle/css-doodle`, commit `0c0e75c` (2026-12-22), npm `css-doodle` 0.76.0. A `<css-doodle>` element: a grid of
cells, CSS rules, and random or repeated values.

- **For:** pattern panels, covers, empty states, posters, section backgrounds made of simple shapes.
- **Not for:** content, logos that must look the same each time without a seed, or a pattern that never changes: save one picture of it and ship that.
- **Install:** `npm install css-doodle`

```html
<css-doodle aria-hidden="true">
  @grid: 8 / 320px;
  background: @p(#0f766e, #f59e0b, #e2e8f0);
  border-radius: @pn(100% 0, 0 100%, 50%);
  animation: turn 6s linear infinite;
  @keyframes turn { to { rotate: 1turn } }
</css-doodle>
<script type="module">import 'css-doodle';</script>
```

`@p` picks at random, `@pn` picks in order. Without a `seed` attribute each load draws another picture;
with `seed="12"` two loads were identical.

- **Licence:** **MPL-2.0 since 0.76.0**, MIT up to 0.75.0. File-level copyleft: you may use it in a closed product, but if you
  **change its own files** and ship them you publish those changed files under MPL. Your doodles and your code stay yours.
- **Accessibility:** decoration, so `aria-hidden="true"`. Animations are paused under reduced motion by the element itself (seen);
  `ignore-reduced-motion` switches that off: do not use it.
- **Traps:** 110 KB for a decoration; load it after the main content. Every cell is a real element, so keep grids small. Before
  the script runs, the rules can show as plain text: hide them with
  `css-doodle:not(:defined) { visibility: hidden }` and reserve the size (UNTESTED).

## Tegaki

`github.com/gkurt/tegaki`, commit `bf18556` (2026-11-05), npm `tegaki` 1.1.0. Writes text stroke by stroke in a real font.

- **For:** one short line: a signature, a greeting, a word in a hero. Adapters for React, Vue, Svelte, Solid, Astro and web components.
- **Not for:** paragraphs, buttons, anything read in a hurry, or **Greek** with the bundled fonts.
- **Install:** `npm install tegaki`

```js
import { TegakiEngine } from 'tegaki/core';
import caveat from 'tegaki/fonts/caveat';

new TegakiEngine(document.querySelector('#sign'), {
  text: 'Open on Sunday',
  font: caveat,
  time: { mode: 'uncontrolled', speed: 1, loop: false },
  reducedMotion: 'user',
});
```

- **Cost:** 140 KB of JavaScript with Caveat, plus 88 KB of font (raw). The install folder is 74 MB because all fonts ship in it;
  only the imported one reaches the page. For a fixed phrase, export one SVG instead: `npx tegaki "Hello" --mode once` (UNTESTED).
- **Licence:** code MIT. Fonts OFL, except Hershey Script, which has its own terms: read `FONTS-LICENSE.md` and keep the notices.
- **Accessibility:** the text stays in the page as text; the canvas is hidden from screen readers.
- **Traps:**
  - **Reduced motion is off by default** (`'never'`). Always pass `reducedMotion: 'user'`; the finished text then shows at once (seen).
  - **No Greek stroke data** in any of the eleven bundles that ship a font file (checked by file). "Καλημέρα" appeared letter by letter in a plain serif, and the
    full 251 KB font was downloaded as well. For Greek, make a bundle from a Greek handwriting font in its studio
    (tegaki.ink/studio, UNTESTED) or draw the word as an SVG path.
  - Loops tire the reader: write once.

## ascii.rest

`github.com/bas3line/ascii`, commit `c0db8a4` (2026-12-21), npm `ascii.rest` 0.4.0. 245 moving pieces made of text characters, a
kit for your own, and SVG banners for a README. **It does ship its own agent skill** (`npx skills add bas3line/ascii`, not installed here).

- **For:** developer tools, terminals, README headers, a text-first site with one moving thing.
- **Not for:** brands without that voice. The effect is a strong cliché on AI and dev pages: choose it for a reason.
- **Install:** `npm install ascii.rest`

```jsx
import { Ascii } from 'ascii.rest/react';
import { donut } from 'ascii.rest/pieces';

<Ascii piece={donut} options={{ fps: 12 }} label="A turning ring drawn in text characters" />
```

- **Licence:** MIT for the code. The logo pieces are **other companies' trademarks**: the licence does not give you those. The
  "mx linux" piece follows GPL-3.0 artwork by its README: leave it out.
- **Accessibility:** `role="img"` with your `label`. Under reduced motion it holds one frame (seen).
- **Traps:** import the piece itself, not its name, or the browser fetches it later. The build still writes more than 200 small
  files, one per piece; only the used one was loaded. The script tag and the banner addresses load from ascii.rest on every
  visit: for a client site use npm, or save the SVG. On Android some block characters need the small extra font its README gives.

## Spectral.js

`github.com/rvanwijnen/spectral.js`, commit `bb2b05c` (2026-01-01), npm `spectral.js` 3.0.0. Mixes colours as pigments (Kubelka-Munk).

- **For:** paint, ink and cosmetics tools, colour pickers, and palettes or gradients that pass through a living middle colour.
- **Not for:** ordinary interface tints and hover shades: CSS `color-mix(in oklab, …)` does those with no library.
- **Install:** `npm install spectral.js`

```js
import * as mod from 'spectral.js';
const spectral = mod.default ?? mod;

const blue = new spectral.Color('#002185'), yellow = new spectral.Color('#FCD200');
String(spectral.mix([blue, 1], [yellow, 1]));                      // "#3D933E", a green
const steps = spectral.palette(blue, yellow, 7).map(String);
hero.style.background = `linear-gradient(90deg, ${steps})`;
```

Beside it, the plain CSS gradient of the same two colours went through brown, and the oklab one through grey.

- **Licence:** MIT.
- **Accessibility:** a mixed colour has no promised contrast. Measure text on every step.
- **Traps:** an old-style module without types: the import above works in Vite, and TypeScript needs a small declaration. Compute the
  steps once, at build time if you can, and ship only the hex values. A strong colour can take over: lower its `tintingStrength`.

## GLSL Studies

`github.com/gokayfem/glsl-studies`, commit `fbd8580` (2026-12-14). 653 studies in 44 collections and 347 showcases, for WebGL2. No package.

- **For:** learning how a material is built, or one shader panel: paper, ink, fabric, minerals, water, print dots.
- **Not for:** a drop-in background. These are studies, many are costly, and most show one object rather than a surface.
- **Install:** copy one `.glsl` file. In most collections `lib/` holds complete shaders; in `sculpt`, `materials`, `volumes` and
  `interfaces` the complete ones are in `animated/`.

```js
// gl: a WebGL2 context. program: the study plus a vertex shader that draws one full-screen triangle.
gl.useProgram(program);
const u = (n) => gl.getUniformLocation(program, n);
gl.uniform2f(u('uResolution'), canvas.width, canvas.height);
const draw = (s) => { gl.uniform1f(u('uTime'), s % 3); gl.drawArrays(gl.TRIANGLES, 0, 3); };

if (matchMedia('(prefers-reduced-motion: reduce)').matches) draw(1.2);   // the still its author recommends
else requestAnimationFrame(function loop(ms) { draw(ms / 1000); requestAnimationFrame(loop); });
```

Vertex shader: `gl_Position = vec4(gl_VertexID == 1 ? 3. : -1., gl_VertexID == 2 ? 3. : -1., 0., 1.);`
Tested with `print/lib/05_offset_halftone_rosette.glsl` at 480 × 360. The other studies were not run.

- **Licence:** MIT, **plus** `THIRD_PARTY_NOTICES.md` for borrowed helpers (Hoskins, Quilez, Hill and others). When you ship a
  study, carry both the MIT text and the notices named for that file in `credit.md`.
- **Accessibility:** give the canvas `role="img"` and a label, or `aria-hidden="true"` when it is decoration. Nothing handles
  reduced motion for you: the lines above do.
- **Traps:** time runs from 0 to 3 seconds and repeats. Some studies expect further uniforms: read the head of the file. Limit the
  pixel ratio to 1.5, stop off screen, and measure on a weak phone. For writing shaders: `threejs-shaders`, `ogl`.

## Cloud Lab

`github.com/lovisdotio/cloud-lab`, commit `ca81df1` (2026-12-14), version 1.0.0. Volumetric clouds in WebGL2: eight cloud types, seven lights.

- **For:** one signature sky: weather, travel, aviation, a title scene; or a rendered still or film.
- **Not for:** a quiet background behind text, or pages for phones first. A photo or a short video is far lighter.
- **Install:** copy the `engine` folder into the site's static files, whole. No build step.

```js
import { createCloudRenderer, scene, frame } from '/cloud-engine/index.mjs';

const canvas = document.querySelector('#sky');                      // role="img" and an aria-label
try {
  const sky = await createCloudRenderer(canvas);
  const state = scene({ cloud: 'cumulus', lighting: 'gold', seed: 7 });
  const camera = frame(state.cloud, canvas.width / canvas.height);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) sky.still(state, camera, 0, 4);
  else requestAnimationFrame(function loop(ms) {
    sky.draw(state, camera, ms / 1000, { quality: 0 });
    requestAnimationFrame(loop);
  });
} catch { canvas.hidden = true; }                                   // the poster image behind it shows
```

- **Cost:** 3.5 MB, nearly all one noise file (`cells.dat`). At 960 × 540 and quality 0 it ran at about 59 frames a second on an AMD
  Radeon 780M laptop chip. The first start took about 3 seconds, the second under half a second. Phones: UNTESTED.
- **Licence:** MIT: keep the notice with the folder.
- **Accessibility:** it starts no clock of its own, so reduced motion is your job, as above. Add a pause button if it runs longer than five seconds.
- **Traps:** not on npm (see "Names that mislead"). Show a poster image first and load the engine after it. It needs its own
  canvas; its picture is already tone-mapped, so do not do that twice. Stop the loop off screen, call `dispose()` when leaving, and
  create it again if the context is lost. **Best use for most sites: render one still or a loop and ship that.**

## maptoposter — UNTESTED

`github.com/originalankur/maptoposter`, commit `6d03069` (2026-03-01), version 0.2.0. A Python script (3.11 or later) that draws a
city's streets, water and parks as a poster. Only the source was read; it was not installed and no map service was called.

- **For:** one printed or still picture of a place: a gift, an About page, a venue, a wedding site.
- **Not for:** finding the way (use a real map, `references/design-sources/libraries.md`), many cities in a batch, or live generation for visitors.
- **Use, from its README:** in a copy of the repository, with `uv` installed:

```bash
uv run ./create_map_poster.py --city "Chania" --country "Greece" --theme blueprint --distance 6000 --format svg
```

`--distance` is the radius in metres (4,000 to 6,000 for a small dense centre). `--width` and `--height` are inches, 20 at most.
`--format` takes png, svg or pdf. 17 colour themes are JSON files: write one with the brand's colours. For Greek lettering:
`--display-city "Χανιά" --display-country "Ελλάδα" --font-family "Noto Sans"`; look at the letters in the result, because the
script keeps only one font file per weight.

- **Services it calls:** Nominatim for the place, OpenStreetMap data through OSMnx, Google Fonts when you name a font.
  Nominatim allows at most one request a second and discourages bulk use; answers are kept in a local cache.
- **Licence:** code MIT. The **map data is OpenStreetMap, under the ODbL**: the picture may be sold, but the credit must stay. The script
  prints "© OpenStreetMap contributors" in the corner, small and half transparent. OpenStreetMap's guidelines also ask for the
  address **openstreetmap.org/copyright** in print and on merchandise, which the script does **not** add: put it in yourself. On a web
  page, link the credit under the picture. Never crop it away.
- **Accessibility:** write alt text with the place and what the picture shows, and give the address as text.
- **Traps:** west of Greenwich the printed coordinates come out with a minus **and** a W (read in the code): correct them or cover them.
  The cache uses Python pickle files: never take a cache folder from someone else. Large cities at the default 18 km mean big downloads.

## Hairline (figures) and Hairline Icons: two different projects

"lucasmarker/hairline" does not exist: the account name returns 404. The real project is almost certainly
**`github.com/lucasmarkes/hairline`**: one letter differs, the repository name is the same, and it has about 5,200 stars. Confidence:
high, about 95%. The organisation **Hairline-UI** is unrelated: it holds `hairline-icons` and `inrond`, a rounded Inter font (OFL).

### Hairline, by Lucas Marques

Commit `034f4bf` (2026-11-13), npm `@lucasmarkes/hairline` 0.5.1. 33 isometric line drawings (keyboard, vault, terminal, tray of
cards) that react to the pointer. It ships two agent skills of its own, `hairline-create` and `hairline-adopt` (not installed here).

- **For:** feature sections of technical products, documentation, empty states.
- **Not for:** a page where every feature gets one: they become wallpaper. Not for showing the real product: use a screenshot.
- **Install:** `npm install @lucasmarkes/hairline` (no dependencies; React only for `/react`).

```js
import { terrain } from '@lucasmarkes/hairline';

const figure = terrain(document.querySelector('#fig'), {
  intensity: 0.6,
  label: 'A field of pillars that rises near the pointer',
});
// figure.update({ intensity: 0.8 });  figure.destroy();
```

- **Licence:** MIT.
- **Accessibility:** `role="img"` with your label (the default label is English: translate it). Under reduced motion figures that
  play alone stand still, but pointer answers stay.
- **Traps:** set `--hairline-plate` to the background colour behind the figure, or the plates show as patches. On touch there is no
  hover: check what a tap does, or set `play: true` for one figure.

### Hairline Icons, by Hairline UI

`github.com/Hairline-UI/hairline-icons`, commit `7f5f6df` (2026-12-03), version 0.1.0. 1,200 icons, each with an outline and a solid form.

- **For:** buttons, menus and sidebars at 16 and 20 px, and icons that fill when selected.
- **Not for:** a project that already has an icon set: one set per product. Not for large illustrations.
- **Install:** `npx shadcn@latest add @hairline/icon-bell`. Avoid `@hairline/icons`: it writes about 1,200 files. Needs React 19.

```jsx
import { useState } from 'react';
import { BellIcon } from '@/components/icons/bell';

function Follow() {
  const [on, setOn] = useState(false);
  return (
    <button aria-pressed={on} onClick={() => setOn(!on)} style={{ minHeight: 44 }}>
      <BellIcon active={on} /> Notify me
    </button>
  );
}
```

- **Licence:** MIT, no credit line needed in the product; keep the licence text with the copied files.
- **Accessibility:** hidden from screen readers unless you pass `label`. An icon-only button needs a name on the **button**. The fill
  fade is switched off under reduced motion (read in the source).
- **Traps:** the fill alone does not tell the state: keep `aria-pressed` or `aria-current`. Not on npm.

## GSAP and three.js

- **GSAP** 3.15.1, GSAP standard licence: free, commercial work and all plugins included. It is not open source. Not allowed without
  consent: using it in a tool that lets people build animations without code and competes with Webflow. Use: the `gsap-*` skills.
- **three.js** 0.188.0 (r188), MIT. Use: the `threejs-*` skills, or `react-three-fiber` in React.

## Not verified

- Phones, Safari, Firefox and screen readers for all of the above; the WebGPU builds of Canvas UI and its other 37 components.
- maptoposter as a whole; the command-line and studio exports of Tegaki; the ascii.rest terminal player and banners.
- 999 of the 1,000 GLSL studies, including their cost.
- Licences are a plain reading, not legal advice. Read the file again on the day of adoption.
