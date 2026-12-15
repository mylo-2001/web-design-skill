# Web backgrounds

A picker and recipe book for 21 backgrounds. Most of them need no JavaScript, and the ones that do need a guard.
Recipes live in `references/`. This file is the index and the rules that apply to every background.

**Not repeated here:** motion effects and hero/scroll scenes → `motion-effects-catalog`, `hero-and-scroll-scenes`;
whole visual styles → `animation-styles`; shader and WebGL API detail → `threejs-shaders`; where to find more
material → `design-sources`.

## Selection table

Technique: **CSS** = gradients/masks only · **tile** = bake once, ship a small image · **SVG** = live SVG filter on
a small tile · **canvas/GL** = code every frame. Cost is runtime cost. Brand fit is for a construction or
engineering company.

| Background | Technique | Cost | Animate? | Construction fit | Reference |
|---|---|---|---|---|---|
| Blueprint grids | CSS | none | rarely | strong | css-patterns |
| Square-dot grids | CSS | none | no | good | css-patterns |
| Grainy gradients | CSS + noise tile | low | no | good | css-patterns |
| Stippled gradients | CSS filter / tile | low-med | no | good | css-patterns |
| Halftone | CSS filter / canvas | low-med | no | weak | css-patterns |
| Thermal gradients | CSS / SVG map | low | slow drift | weak (energy only) | css-patterns |
| Iridescent shapes | CSS | low | slow rotate | poor | css-patterns |
| Fluted glass | CSS backdrop / SVG | med-high | no | good (interiors) | css-patterns |
| Blurred photos | tiny image | none | no | strong | css-patterns |
| Single-hue landscapes | SVG paths | none | parallax | good | css-patterns |
| Paper texture | tile (SVG to bake) | none | no | good | material-textures |
| Felt texture | tile | none | no | weak | material-textures |
| Speckled graphite | tile / SVG | low | no | strong (concrete) | material-textures |
| Cloud sky | photo / SVG / GL | low-high | slow drift | good | material-textures |
| Contour lines | static SVG | none | draw-in once | strong (site, terrain) | material-textures |
| Grass texture | tile / photo | none | no | good (landscaping) | material-textures |
| Impressionist paintings | image (licensed) | none | no | weak | material-textures |
| Water ripples | GL | high | pointer | weak | canvas-and-shader |
| Lens distortion | GL / SVG | med-high | pointer | good (plans, detail) | canvas-and-shader |
| Pixel mosaics | canvas (upscaled) | low | stepped reveal | weak | canvas-and-shader |
| ASCII and pixels | canvas | med-high | yes | poor | canvas-and-shader |

## Rules

1. **A background serves the content in front of it.** Measure text contrast (4.5:1 for body, 3:1 for large text)
   over the busiest patch of the background, not its average. If it fails, add a scrim or move the text onto a
   solid block. Never lower text contrast to keep a texture visible.
2. **Bake what never changes.** A static texture becomes a seamless tile (WebP/AVIF, ≤ about 40 KB) or a CSS
   gradient. Live generators (SVG filters, canvas) are for things that react, re-tint or move. The SVG recipes
   double as the offline generator.
3. **SVG filters cost per painted pixel.** Apply them to a small repeating tile or a bounded section, never to a
   full-viewport element, and never animate `baseFrequency`, `seed` or a filter value.
4. **Moving backgrounds stay slow and quiet.** Use loops of 15 s or more, low contrast, and no flashing above 3 per
   second. A background that moves competes with reading, so prefer static behind long text.
5. **Every live background has a poster.** The static frame is what reduced motion, no WebGL, small screens and
   off-screen states show. Pause when off-screen or the tab is hidden (`canvas-and-shader.md`, Shared guard).
6. **Decorative means invisible to assistive tech.** Use CSS backgrounds, or `alt=""`/`aria-hidden="true"` media.
   Information never lives only in the background, and ASCII text also exists as real text.
7. **One texture family per site.** Grain or paper or blueprint, picked for the brand. It is part of the visual
   language, not a per-section novelty.
8. **Pointer-driven backgrounds** (ripples, cursor lens) follow `motion-effects-catalog` rule 9. They live inside
   `(hover: hover) and (pointer: fine)`, and the page is complete without them.

## References (load on demand)

- `references/web-backgrounds/css-patterns.md`: **read when** building a grid, dot field, grain, stipple, halftone, thermal,
  iridescent, fluted-glass, blurred-photo or single-hue-landscape background.
- `references/web-backgrounds/material-textures.md`: **read when** the background should look physical (paper, felt, graphite,
  clouds, contours, grass, paintings), or when deciding whether to bake a texture or generate it.
- `references/web-backgrounds/canvas-and-shader.md`: **read before** writing any canvas or WebGL background (ripples, lens,
  mosaic, ASCII, fbm clouds, halftone or stroke passes). It holds the shared guard every live background needs.

## Pre-flight

- [ ] Picked from the table for a stated reason. Brand fit checked; one texture family across the site.
- [ ] Text contrast measured over the busiest patch; scrim added where needed.
- [ ] Static textures are baked tiles or CSS. No live filter on a full-viewport element.
- [ ] Live backgrounds have a poster, pause off-screen, honour reduced motion and fall back without WebGL.
- [ ] Weight checked: tiles ≤ about 40 KB, hero imagery in AVIF/WebP, nothing large before LCP.
- [ ] Decorative media hidden from assistive tech; no information only in the background.
- [ ] Tested on a low-end phone (or 4× CPU throttle) and in both languages.
