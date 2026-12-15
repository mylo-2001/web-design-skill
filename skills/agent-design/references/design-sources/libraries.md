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
  brand palette; pause it off-screen and give it a static poster under reduced motion.

## Not verified

- Live browser support of the HTML-in-canvas API on the day of adoption (it was described by Canvas UI's README as
  on by default in a recent Chrome; other engines not checked).
- The licences of `simeydotme/hover-tilt` and of any third-party page-flip or splat assets used with these
  libraries.
- Whether each library builds against the project's framework versions — check at adoption, per `verification.md`.
