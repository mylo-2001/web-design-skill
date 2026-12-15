# Material textures: paper, felt, graphite, clouds, contours, grass, paintings

These look physical. The deciding question for each one is **generate or bake**. A texture that never changes
should be a small baked tile (AVIF/WebP, seamless), because a live SVG filter re-rasterises on every paint of
that area. Generate it live only when it must react, re-tint or animate. The SVG recipes here double as the
offline generator: render one once at tile size and export it.

---

## Paper texture

**Looks like:** off-white stock with fibre relief, lit from one side.

```html
<svg width="0" height="0" aria-hidden="true"><filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="5" result="n"/>
  <feDiffuseLighting in="n" lighting-color="#fbf8f1" surfaceScale="1.6">
    <feDistantLight azimuth="45" elevation="60"/></feDiffuseLighting></filter></svg>
<div class="paper-tile" style="filter:url(#paper)"></div>
```
**Key values:** `baseFrequency` 0.02-0.06 gives soft fibre, and 0.5 or more gives tooth or grain. Keep
`surfaceScale` 1-3; above that it looks like plaster. Light `elevation` 50-65.
**Bake it:** render a 512px tile once, export it to WebP (about 20-40 KB), and use
`background: url(paper.webp) 0 0 / 512px`.
**Use for:** editorial pages, letters and about pages, craft and heritage brands. **Avoid:** glossy-tech products.

## Felt texture

**Looks like:** dense matted fibre. It is soft, matte and warm.
**Recipe:** like paper, but with high-frequency noise and a low relief, tinted by multiplying over the colour.
```html
<filter id="felt"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="4" result="n"/>
  <feDiffuseLighting in="n" lighting-color="#fff" surfaceScale=".8"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>
  <feComposite in2="SourceGraphic" operator="arithmetic" k1="1" k2="0" k3="0" k4="0"/></filter>
```
Apply the filter to an element filled with the felt colour (k1 multiplies the light into the colour).
**Key values:** `baseFrequency` 0.7-1.0 and `surfaceScale` 0.5-1.2. Use desaturated mid-tones (moss, slate,
terracotta). **Bake it:** use a tile. Felt never needs to be live.

## Speckled graphite

**Looks like:** a dark grey stone or terrazzo-like surface with sparse light and dark specks. It reads as
concrete or graphite.
**Recipe: threshold the noise into sparse specks** over a near-black base.
```html
<filter id="specks"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" result="n"/>
  <feColorMatrix in="n" type="saturate" values="0" result="g"/>
  <feComponentTransfer in="g"><feFuncA type="discrete" tableValues="0 0 0 0 0 0 0 0 .9 1"/>
  </feComponentTransfer></filter>
```
Layer the filtered element over `#22252a` at about 35% opacity. Use a second, lower-frequency layer for larger
flecks. **Key values:** keep 2-6% of pixels as specks; the discrete table's trailing values set how many survive.
**Brand fit:** strong for construction, architecture and industrial. It reads as poured concrete without a
stock photo.

## Cloud sky

**Looks like:** a soft sky with clouds.
**The best version is usually a photo** (or a slow, muted video loop with a poster).
**Generated, static:** fractal noise thresholded into cloud shapes over a sky gradient.
```html
<filter id="clouds"><feTurbulence type="fractalNoise" baseFrequency=".006 .012" numOctaves="5" seed="7"/>
  <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 2.2 -1.1"/></filter>
<!-- over: linear-gradient(#5d9be0, #b8d7f5) -->
```
The last matrix row is the threshold, alpha = 2.2·noise − 1.1. Raise the offset to make fewer clouds. Unequal x/y
frequencies stretch the clouds horizontally.
**Animated:** use an fbm shader with time-shifted uv (see `canvas-and-shader.md`). Never animate
`baseFrequency` or `seed` on a large filter.

## Contour lines

**Looks like:** topographic isolines. Use them for terrain, site plans, maps, and "we work on the ground"
messaging.
**Recipe: generate offline, ship SVG.** Compute isolines from a noise heightmap with a marching-squares
implementation (for example `d3-contour`: `contours().thresholds(14)(values)`). Simplify the paths and export a
static SVG with `stroke` only, `vector-effect: non-scaling-stroke`, and 1px lines at alpha 0.2-0.35.
**Motion (optional):** draw the lines in once (`stroke-dasharray`/`dashoffset`, see `motion-effects-catalog`
"Line draw"), or drift the whole SVG very slowly. **Brand fit:** strong for construction, land and engineering.
Use a real site's terrain when it exists; that beats noise.

## Grass texture

**Looks like:** a field of grass, close up or from above.
**Recipe:** a seamless photographic tile, or a photo with a colour grade. A generated 3D grass field (instanced
blades in WebGL) is a scene, not a background. If you want that, it belongs in `signature-web-experiences`
("Drivable world" covers the budget).
**Key values:** for a tile, use 512-1024px WebP and check the seams at 2x zoom. Darken it under text, because
grass is high-frequency noise and text over it fails contrast fast.

## Impressionist paintings

**Looks like:** a painterly background with visible brush strokes and broken colour.
**Source first:** many museums publish public-domain works as open access (CC0) images. Check each item's licence
on the institution's own page, and keep the credit line even when it is not required. Crop to an abstract
detail, because the whole famous painting reads as decoration theft.
**Generated:** sample a photo's colours, then draw short rotated strokes along a flow field (Perlin noise angle)
on a canvas. Draw once, then export. See `canvas-and-shader.md` for the sampling loop.
**Text on top:** paintings are busy, so use a strong scrim or put text in a solid block beside the image.
