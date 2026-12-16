# Code libraries and repositories

Five open-source libraries, kept apart from the site registry in SKILL.md because they are *dependencies or code
to study*, not catalogues to browse — so the licence matters more, and it is recorded here. The rules in SKILL.md
still apply: take structure and behaviour, leave the visual style, read the licence before the code.

**Verified 2026-12-09** with the check in `verification.md` (homepage: status, size, final URL, title and meta
description) plus the GitHub API for each repository (description, licence as detected, last push, archived
flag) and, where GitHub's licence detection was inconclusive, the LICENSE file or README licence section itself.
Re-check before adoption — licences and maintenance status change.

| Need | Source | What it actually gives you | Licence (as read 2026-12-09) | Activity at check |
|---|---|---|---|---|
| A 3D scan (Gaussian splat) in a three.js scene, that can dissolve, deform or be recoloured | **Spark** — sparkjs.dev · github.com/sparkjsdev/spark | "An advanced 3D Gaussian Splatting renderer for THREE.js", built by World Labs; reads PLY/SPZ/SPLAT/KSPLAT/SOG, mixes splats with meshes, per-splat editing and animation (colour, displacement, skeletal) | MIT (LICENSE, GitHub-detected) | pushed 2026-12-08, active |
| Shader/WebGL effects over real, interactive HTML (text stays selectable, links clickable) | **Canvas UI** — canvasui.dev · github.com/DavidHDev/canvas-ui | "creative html-in-canvas effects for React, Solid, Preact, Vue, Svelte, and vanilla JS", WebGL and WebGPU builds; "Live HTML" effects use the browser's HTML-in-canvas API and fall back to a GPU overlay or plain HTML where it is missing; by the author of React Bits | **MIT + Commons Clause** (LICENSE.md) — source-available, *not* OSI open source: you may use it in a product, but not sell the software itself | pushed 2026-12-02, active |
| Multiline text measurement and layout without DOM reflow — text that wraps around shapes, images or anything | **Pretext** — chenglou.me/pretext · github.com/chenglou/pretext (npm `@chenglou/pretext`) | "Pure JavaScript/TypeScript library for multiline text measurement & layout"; `prepare()` once, `layout()` as pure arithmetic; `layoutNextLine()` lays out each line at a different width (flow around a float or any obstacle); renders to DOM, Canvas and SVG | MIT (LICENSE file; GitHub shows "Other/NOASSERTION", the file itself is MIT text) | pushed 2026-11-25, active |
| Holographic foil / shiny trading-card surfaces in CSS | **pokemon-cards-css** — poke-holo.simey.me · github.com/simeydotme/pokemon-cards-css | "A collection of advanced CSS styles to create realistic-looking effects for the faces of Pokemon cards": transforms, gradients, blend modes and filters driven by pointer angle; demo app in Svelte | **GPL-3.0** — copyleft: copying its code into a distributed product brings GPL obligations. Study the technique; write your own. The author points to a separate component, `simeydotme/hover-tilt`, for the tilt (licence not checked) | pushed 2025-12-15, low activity |
| Grainy, moving 3D gradients for a hero or background | **ShaderGradient** — shadergradient.co · github.com/ruucm/shadergradient (npm `@shadergradient/react`, also Vue, Framer, Figma) | "Create beautiful moving gradients on Framer, Figma and React"; a three.js / react-three-fiber renderer with a visual editor that exports the settings | MIT (README licence section and npm `license` field; the repository root has no LICENSE file, so GitHub detects none) | pushed 2026-09-23, maintained |

## What to take, and what to leave

- **Spark:** take it when the material really is a splat scan (a site, a building, an object captured on
  location). Leave it for anything a mesh, photo or video would show as well — splat files are large and the
  scene is WebGL2-only. The dissolve look is splat displacement/opacity animated over time; budget it as a
  signature scene (`hero-and-scroll-scenes` rules, `signature-web-experiences` for the verdict format).
- **Canvas UI:** take it for one effect over real content, where the HTML-in-canvas path keeps accessibility
  intact. Check browser support at adoption: the live-HTML path depends on a recent Chromium feature, so most
  Safari and Firefox visitors get the fallback — design the fallback as the real page. Note the Commons Clause
  before redistributing anything built from it.
- **Pretext:** take it for text that must be laid out without reflow — virtualised long lists with variable-height
  text, text flowing around an image or a shape, canvas/SVG text that has to wrap correctly in Greek and other
  scripts. Leave it where CSS already does the job (`shape-outside` for a float, ordinary wrapping).
- **pokemon-cards-css:** take the *technique* (layered gradients + `mix-blend-mode` + pointer-driven custom
  properties) for one foil badge or certificate (`design-terms` #200). Never paste the code into a closed product
  without accepting GPL-3.0.
- **ShaderGradient:** take the editor to find a gradient, then decide whether it must move at all; often a static
  or video export is the right ship (`design-sources` SKILL.md, "Need a background"). Swap its colours for the
  brand palette; pause it off-screen and give it a static poster under reduced motion. Empty with three 0.187: pin 0.186.0
  (`references/design-sources/glass-metal-gradient.md`).

## Not verified

- Live browser support of the HTML-in-canvas API on the day of adoption (it was described by Canvas UI's README as
  on by default in a recent Chrome; other engines not checked).
- The licences of `simeydotme/hover-tilt` and of any third-party page-flip or splat assets used with these
  libraries.
- Whether each library builds against the project's framework versions — check at adoption, per `verification.md`.

## Added 2026-12-16: two engines, three component sets, three galleries

Checked 2026-12-16 through the GitHub API, the LICENSE files, the npm registry and each site's `llms.txt` or pages in a browser.

| Need | Source | What it actually gives you | Licence / price | Note |
|---|---|---|---|---|
| A small general animation engine without React | **anime.js** — animejs.com · github.com/juliangarnier/anime (npm `animejs`, 5.1.0) | timelines, stagger, scroll observer, draggable, layout changes, text split and scramble, SVG morph/draw/path, three.js adapter, WAAPI version | MIT, free; there is also a visual editor with its own account | `animate` alone ≈ 14.6 KB gzip, with stagger, timeline, scroll and split ≈ 26.6 KB (bundled and measured here) |
| Charts with much data, many types, zoom, maps | **Apache ECharts** — echarts.apache.org · github.com/apache/echarts (npm `echarts`, 6.1.0) | canvas or SVG charts, themes, data zoom, large series, accessible description | Apache-2.0: keep the notice | whole file ≈ 369 KB gzip; one line chart from the modular imports ≈ 181 KB (measured here) |
| Chat and agent interface parts in React | **KokonutUI** — kokonutui.com · github.com/kokonut-labs/kokonutui | 100+ Tailwind + Motion components: composer, reasoning, approvals, diffs, plus cards, pickers, media tools | MIT; some are marked Pro (paid) | `npx shadcn@latest add @kokonutui/<name>`; every page has a `.md` twin |
| Small app widgets with motion | **Watermelon UI** — ui.watermelon.sh · github.com/WatermelonCorp/watermelon-platform | 849 entries at check: 516 components, 131 animated, 189 blocks, 12 dashboards | MIT | young project (a few hundred stars): read what you paste |
| React effects | **React Bits** — reactbits.dev | its own skill: `react-bits` | MIT + Commons Clause; Pro is separate and paid | |
| To **see** how real sites solve one part | **details.so/inspo** | 3,700+ short recordings filed by part: hero 462, footer 387, preloader 263, navigation 272, page transition 152… | a few free; Pro from $9, code "Vault" from $19 a month | reference only |
| The same, by kind of interaction | **maxibestof.one** — /interactions | 1,700 recordings (page load, scroll, hover, click, cursor), sites by sector, fonts in use, font pairs | some free, the rest Pro | refuses automated downloads (403): open it in a normal browser, do not work round it |
| 3D in React | **React Three Fiber** — github.com/pmndrs/react-three-fiber (npm `@react-three/fiber` 9.8.2, `@react-three/drei` 10.7.9) | its own skill: `react-three-fiber` | MIT | 335 KB with React and three |
| A logo in moving liquid metal | **Paper Shaders**, `LiquidMetal` — github.com/paper-design/shaders; export tool: github.com/collidingScopes/liquid-logo | React and plain versions; the tool exports PNG or MP4 | library Apache-2.0 with NOTICE; tool MIT; the app paper-design/liquid-logo is PolyForm Shield: do not copy it | code in `references/design-sources/glass-metal-gradient.md` |
| Glass that bends the page behind it | **liquid-glass-js** — github.com/dashersw/liquid-glass-js | WebGL button and container | MIT; the npm package of this name is by **another author** | works on one still picture of the page; limits in the same file |
| Finished GSAP components | **annnimate.com** | 187 components for React, Vue and HTML; every one has a free live preview | **paid**: €29 a month billed quarterly or €240 a year; ~22 free | its robots file allows visits made for a user and forbids `/api/sandbox/` |

**Which animation engine:** CSS or WAAPI first. Then the one the project already has: never two. New project: Motion in
React apps, GSAP for long pinned scroll stories, anime.js for a plain site that needs timelines or SVG work in few KB.

```js
import { animate, stagger } from 'animejs';               // v5: targets first, then one object
if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
  await animate('.card', { y: [24, 0], opacity: [0, 1], delay: stagger(60), duration: 500, ease: 'out(3)' });
```

**When ECharts:** thousands of points, zoom, heatmap, map, sankey, or many chart types in one product. For a sparkline or
three bars write SVG. Import only what is used, pick colours by the `data-viz` rules, and let it describe itself:

```js
import * as echarts from 'echarts/core';
import { LineChart } from 'echarts/charts';
import { GridComponent, TooltipComponent, AriaComponent } from 'echarts/components';
import { SVGRenderer } from 'echarts/renderers';
echarts.use([LineChart, GridComponent, TooltipComponent, AriaComponent, SVGRenderer]);

const chart = echarts.init(el, null, { renderer: 'svg' });   // canvas above ~1,000 points
chart.setOption({ aria: { enabled: true }, animation: !matchMedia('(prefers-reduced-motion: reduce)').matches, /* … */ });
new ResizeObserver(() => chart.resize()).observe(el);        // and chart.dispose() when it leaves the page
```

Both snippets ran in Chrome with these versions; `aria.enabled` put a full sentence with the values on the chart. Still give the numbers in a table.

**Which chart for which question** (the names are those of the ECharts examples; the form rules hold for any library):

| Question | Chart | Not |
|---|---|---|
| Which is bigger | bars, sorted; horizontal with long names | pie with more than 4 parts |
| How did it move in time | line; area only for one series; step line for prices and states | smoothed line that invents values |
| What made the total change | waterfall | stacked bars |
| What is it made of | stacked bar; treemap for a budget with levels | 3D pie, sunburst with small print |
| Plan against actual, who is late | bars on a time axis (Gantt, a custom series) | gauge |
| Which days or hours are busy | calendar heatmap; hour by weekday heatmap | 24 lines |
| Where does it go | sankey from source to use | chord, except for two-way exchange |
| How spread out is it | histogram, boxplot | average alone |
| Do two things go together | scatter; above a few thousand points density bins | two y axes |
| Who passed whom | bump chart of ranks | race animation in a report |
| Where on the map or plan | choropleth for rates, dots for counts; a floor plan as SVG map | colour by raw totals |
| How sure are we | line with a confidence band | a single forecast line |
| One value against a target | number with a bar | speedometer gauge |

**anime.js modules, take only what is needed:** `animate`, `createTimeline`, `stagger` (also from the centre or over a grid),
`onScroll` (linked or triggered), `createDraggable` (snap, inertia), `createLayout` (cards, accordions and lists that change
place), `splitText`, `svg` (draw a line, morph, follow a path), `createSpring`, `waapi` (lighter, runs on the browser's engine).
Only `animate` and `stagger` were run here; check the others in the official documentation before use.

**What was seen, so nobody thinks it was everything (2026-12-16):** React Bits, KokonutUI and Annnimate: every public name
and description. Watermelon UI: all 131 animated components, the blocks by category only. ECharts: all example names.
details.so: the roughly 8 public examples in each of 48 categories, of more than 3,700. MaxiBestOf: the interactions page
and four of its section pages. The rest is behind payment and was not opened.

## Paid library, public preview: what is allowed

Looking at a public preview and building something with the same **idea** is normal design work. Copying is not.

- **Do:** watch the preview, write down in your own words what moves, when, how far and why; then build it from that note with your own code, timing, pictures and texts. Compare with your note, not with their file.
- **Do not:** open the locked code, take it out of the preview frame or the network, copy their pictures, names or texts, go round a login or a block, or resell a set of look-alikes.
- If the project needs the finished thing quickly, buying one month is usually cheaper than rebuilding it. Say that to the user.
