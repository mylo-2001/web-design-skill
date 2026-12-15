# CSS patterns: grids, grain, gradients, glass, blur

Blueprint grids, square-dot grids, grainy gradients, stippled gradients, halftone, thermal gradients, iridescent
shapes, fluted glass, blurred photos, single-hue landscapes. Everything here is plain CSS (plus one inline SVG
noise tile), so it costs almost nothing at runtime. Contrast, reduced motion and the weight budget are in
`references/web-backgrounds/guide.md` (Rules).

---

## Blueprint grids

**Looks like:** white or cyan hairlines on deep blue. A major grid plus a faint minor grid, like drafting paper.
**Use for:** technical, engineering and construction brands, process sections, "how we build" pages.
**Avoid:** dense grids behind body text; grid lines brighter than the text.

```css
.bg-blueprint {
  --major: 120px; --minor: 24px; --line: rgb(255 255 255 / .22); --faint: rgb(255 255 255 / .08);
  background-color: #0e3a75;
  background-image:
    linear-gradient(var(--line) 1px, transparent 1px),
    linear-gradient(90deg, var(--line) 1px, transparent 1px),
    linear-gradient(var(--faint) 1px, transparent 1px),
    linear-gradient(90deg, var(--faint) 1px, transparent 1px);
  background-size: var(--major) var(--major), var(--major) var(--major), var(--minor) var(--minor), var(--minor) var(--minor);
  background-position: -1px -1px;
}
```
**Key values:** a major-to-minor ratio of 5:1, line alpha 0.15-0.25 for major and 0.06-0.1 for minor.
**Light variant:** `#f6f8fb` paper with `rgb(30 64 175 / .12)` lines. It reads as engineering paper.
**Cost:** none. **Motion:** none needed. If animated, pan `background-position` slowly (≥ 20 s loop); the
reduced-motion version is static.

## Square-dot grids

**Looks like:** a regular field of tiny squares, or round dots. It is quieter than lines.
**Use for:** SaaS and portfolio sections, behind cards, and empty states.

```css
/* square dots: 2x2px at the top-left of each 24px cell */
.bg-square-dots {
  background: conic-gradient(from 270deg at 2px 2px, #cbd5e1 90deg, transparent 0) 0 0 / 24px 24px, #fff;
}
/* round dots */
.bg-dots { background: radial-gradient(circle, #cbd5e1 1px, transparent 1.5px) 0 0 / 24px 24px, #fff; }
/* fade the field out toward the edges */
.bg-square-dots, .bg-dots { mask-image: radial-gradient(ellipse at center, #000 40%, transparent 75%); }
```
**Key values:** a cell of 16-32px and a dot of 1-2px. Keep dot contrast low against the background (about 1.3:1).
That is decorative contrast, well below the contrast text needs.

## Grainy gradients

**Looks like:** a soft gradient with film grain. The grain hides banding and makes flat colour feel physical.

```css
.bg-grain {
  background:
    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"),
    radial-gradient(at 20% 15%, #ffb38a, transparent 55%),
    radial-gradient(at 85% 80%, #7b6cff, transparent 55%),
    #f3efe8;
}
```
**Why a 240px tile:** the browser rasterises the filter once per tile, not across the whole viewport. Never put
`feTurbulence` on a full-screen element.
**Key values:** `baseFrequency` 0.6-0.9 for fine grain. Noise alpha 0.35-0.6 (the 4th row of the colour matrix).
Use `mix-blend-mode: overlay` on a separate layer to make grain stronger on mid-tones.
**Cost:** low (one small raster). **Motion:** keep static. Animating the grain reads as TV static and costs paint
every frame.

## Stippled gradients

**Looks like:** a gradient drawn in dots whose density follows the tone, like an engraving.
**Recipe: threshold the grain.** Put the noise tile over a gradient, then push contrast until each pixel snaps to
ink or paper. Darker areas cross the threshold more often, so they get more dots.

```css
.stipple { position: relative; isolation: isolate; }
.stipple::before {
  content: ""; position: absolute; inset: 0; z-index: -1;
  background: url("noise-240.svg"), linear-gradient(160deg, #1d2330, #f4f1ea 75%);
  filter: grayscale(1) contrast(9) brightness(1.05);
}
```
**Key values:** contrast 6-12. A noise `baseFrequency` of about 0.9 gives fine dots, and about 0.5 gives coarse
dots. For an exact, repeatable look, use a pre-rendered asset (ordered or Bayer dithering, see
`canvas-and-shader.md` "Pixel mosaics") instead of a live filter.
**Cost:** the filter applies to the pseudo-element area. Keep it to one section, not the whole page.

## Halftone

**Looks like:** print dots whose size varies with tone.
**Recipe: blur plus contrast.** Big round dots with blurred edges sit on a gradient, and high contrast turns the
blur into hard dots. Where the gradient is darker, the dots grow.

```css
.halftone {
  background:
    radial-gradient(circle, #000 0 30%, transparent 70%) 0 0 / 14px 14px,
    linear-gradient(90deg, #000, #fff);
  filter: contrast(25);           /* the gradient changes the effective dot radius */
}
```
**For a photo**, use a canvas pass. Sample the luminance on a grid, then draw circles with radius proportional to
`1 - luminance` (see `canvas-and-shader.md`). Or bake the image offline. A live CSS halftone over a photo is not
reliable.
**Avoid:** halftone over small text. **Cost:** a filter over the element area, so keep the element modest.

## Thermal gradients

**Looks like:** heat-camera colours (black → purple → red → orange → yellow → white) as soft blobs, or applied to
a photo.

```css
.bg-thermal {
  background:
    radial-gradient(circle at 30% 40%, #fff6b0, #ffb020 12%, #ff4d1a 25%, #b0127a 45%, transparent 65%),
    radial-gradient(circle at 75% 65%, #ffd166, #ff5e1a 15%, #8a0f8c 35%, transparent 60%),
    #12001f;
}
```
**On a photo, use a gradient map in SVG.** Convert to grayscale, then map luminance to the palette:
```html
<filter id="thermal"><feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer>
    <feFuncR type="table" tableValues="0.07 0.55 1 1 1"/>
    <feFuncG type="table" tableValues="0 0.05 0.3 0.75 1"/>
    <feFuncB type="table" tableValues="0.12 0.55 0.1 0.1 0.7"/>
  </feComponentTransfer></filter>
```
Then apply `img { filter: url(#thermal); }`.
**Motion:** drift the blob positions slowly (`@property --x` animation, ≥ 15 s). The reduced-motion version is
static.

## Iridescent shapes

**Looks like:** soft holographic blobs that shift colour.

```css
.iri { width: 42vmin; aspect-ratio: 1; border-radius: 42% 58% 61% 39% / 44% 38% 62% 56%;
  background: conic-gradient(from 0deg, #ff9ad5, #9ad1ff, #a9ffcf, #fff3a3, #ff9ad5);
  filter: blur(28px) saturate(1.3); animation: iri-spin 24s linear infinite; }
@keyframes iri-spin { to { transform: rotate(1turn); } }
@media (prefers-reduced-motion: reduce) { .iri { animation: none; } }
```
**Why rotate rather than `hue-rotate`:** rotation is a compositor transform. Animating a `filter` value re-runs
the blur every frame. **Key values:** blur 20-40px. Use at most 2-3 shapes per viewport.

## Fluted glass

**Looks like:** reeded glass. The scene behind it is split into vertical flutes, each one slightly blurred and
offset.
**Cheap version (reads well, no refraction):** a blurred backdrop plus a stripe overlay of highlights and shadows.
```css
.fluted { position: relative; }
.fluted::after { content: ""; position: absolute; inset: 0;
  backdrop-filter: blur(6px);
  background: repeating-linear-gradient(90deg,
    rgb(255 255 255 / .16) 0 1px, rgb(255 255 255 / .04) 1px 12px,
    rgb(0 0 0 / .10) 12px 22px, rgb(0 0 0 / .18) 22px 24px); }
```
**True refraction:** apply an SVG `feDisplacementMap` to the image, using a horizontal sawtooth gradient as the
displacement map (`scale` 20-40), or use a fragment shader that offsets uv.x by `fract(uv.x * flutes)`.
**Cost:** `backdrop-filter` over a large area is expensive on low-end mobile. Fall back to a pre-rendered image
under `@supports not (backdrop-filter: blur(1px))` and on small screens.

## Blurred photos

**Looks like:** an out-of-focus photo used as colour and mood behind text.
**Recipe: blur at export time, not at runtime.** Export the photo at 48-64px wide and let the browser upscale it.
Upscaling is the blur, and the file is about 1 KB.
```html
<img class="bg-blur" src="hero-64w.webp" alt="" aria-hidden="true" width="64" height="40">
```
```css
.bg-blur { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform: scale(1.1); }
```
If you must use `filter: blur()`, add `transform: scale(1.1)` and `overflow: hidden` on the parent. Otherwise the
edges fade to transparent.
**Text on top:** add a scrim (`linear-gradient(rgb(0 0 0 / .45), rgb(0 0 0 / .25))`) and measure contrast over
the brightest patch.

## Single-hue landscapes

**Looks like:** layered hills or mountains in one hue. Each layer further back is lighter and lower in contrast
(atmospheric perspective).
**Recipe:** 4-6 stacked SVG ridge paths that share one hue, stepping lightness:
```css
.ridge:nth-child(1) { fill: hsl(215 35% 22%); } .ridge:nth-child(2) { fill: hsl(215 30% 34%); }
.ridge:nth-child(3) { fill: hsl(215 26% 48%); } .ridge:nth-child(4) { fill: hsl(215 22% 64%); }
```
Generate the ridge `d` attributes offline from 1D noise, using one path per layer. Each layer is
`M0,H L…random walk… L W,H Z`.
**Motion:** an optional scroll parallax, where near ridges move more (see `motion-effects-catalog` "Parallax").
Reduced motion keeps it static.
**Brand fit:** calm, outdoor, real estate, travel. Pick the hue from the brand's primary colour.
