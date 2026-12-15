# Canvas and shader backgrounds

Water ripples, lens distortion, pixel mosaics, ASCII and pixels, plus the canvas passes other files point to:
halftone over a photo, animated clouds (fbm), and impressionist strokes. These run code every frame or on every
input, so every one of them needs the shared guard below.

---

## Shared guard (use for every live background here)

```js
const canvas = document.querySelector("canvas.bg");
const reduce = matchMedia("(prefers-reduced-motion: reduce)");
let running = false, raf = 0;
const io = new IntersectionObserver(([e]) => { running = e.isIntersecting && !reduce.matches; if (running) loop(); });
io.observe(canvas);
document.addEventListener("visibilitychange", () => { running = !document.hidden && !reduce.matches; if (running) loop(); });
function loop() { cancelAnimationFrame(raf); if (!running) return; draw(); raf = requestAnimationFrame(loop); }
// size: canvas.width = clientWidth * min(devicePixelRatio, 1.5) - full DPR on a background is wasted GPU
```
Every live background also gets a static poster: the first frame or a baked image. That poster is what reduced
motion, a missing WebGL context (`canvas.getContext("webgl2") === null`) and small screens show.

## Water ripples

**Looks like:** the image sits under water and the pointer (or a click) sends out rings that refract it.
**Recipe: a two-buffer height field on the GPU.** Each frame, new height = (sum of the 4 neighbours) / 2 − the
previous height, times damping. The refraction step offsets the image lookup by the height gradient. This takes
two float framebuffers ping-ponged; a full-screen quad shader does both passes.
```glsl
// update pass (prev, curr -> next)
float h = (texture(curr, uv + vec2(px.x,0)).r + texture(curr, uv - vec2(px.x,0)).r +
           texture(curr, uv + vec2(0,px.y)).r + texture(curr, uv - vec2(0,px.y)).r) * 0.5
          - texture(prev, uv).r;
next = vec4(h * 0.985, 0, 0, 1);                       // damping 0.97-0.99
// render pass
vec2 grad = vec2(dFdx(h), dFdy(h));  out = texture(image, uv + grad * 0.6);
```
**Key values:** simulate at a resolution of 1/2 to 1/4 of the screen, with damping 0.97-0.99. Add a drop on
`pointermove` throttled to once per frame.
**Pointer rule:** pointer-driven, so desktop only (`(pointer: fine)`). On touch, drop rings from scroll position
or show the poster. **Cost:** high. Use one per page, never behind long-form text.

## Lens distortion

**Looks like:** a magnifying or barrel-distorted lens that follows the cursor, or a fixed fisheye on a hero
image.
```glsl
vec2 d = uv - lensCenter; float r = length(d / vec2(1.0, aspect));
float k = 0.35;                                   // + barrel, - pincushion
float f = r < radius ? 1.0 - k * (1.0 - r / radius) : 1.0;   // only inside the lens
out = texture(image, lensCenter + d * f);
```
**No-WebGL version:** an SVG `feDisplacementMap` whose map is a radial gradient (red and green channels encode
x/y offset), with `scale` 30-60, moved with the pointer. Cache the geometry on `pointerenter`, never inside
`pointermove`. **Use for:** product detail, plans and drawings where zooming has meaning.

## Pixel mosaics

**Looks like:** the image as large square pixels. A "depixelate" reveal steps from coarse to sharp.
**Free version:** draw the image into a tiny canvas and let CSS upscale it hard:
```js
const small = document.createElement("canvas"); const k = 1/24;          // 24px blocks
small.width = img.naturalWidth * k; small.height = img.naturalHeight * k;
small.getContext("2d").drawImage(img, 0, 0, small.width, small.height);
// <canvas class="mosaic"> styled: width:100%; image-rendering: pixelated;
```
**Reveal:** step through block sizes 48 → 24 → 12 → 6 → 1 at about 80 ms per step (steps, not a tween; mosaic
looks wrong in between). **Ordered dither variant:** compare each pixel's luminance with a 4×4 Bayer matrix
threshold (`(bayer[y%4][x%4] + 0.5) / 16`) for a 1-bit print look. This is also the base of the "dither
explosion" in `hero-and-scroll-scenes`.

## ASCII and pixels

**Looks like:** the image or video re-drawn as characters (`" .:-=+*#%@"`) or as coloured blocks.
```js
const ramp = " .:-=+*#%@";
function draw() {
  sctx.drawImage(video, 0, 0, cols, rows);                      // sample at grid size
  const d = sctx.getImageData(0, 0, cols, rows).data;
  ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H); ctx.fillStyle = fg;
  for (let y = 0; y < rows; y++) for (let x = 0; x < cols; x++) {
    const i = (y * cols + x) * 4, l = (0.2126*d[i] + 0.7152*d[i+1] + 0.0722*d[i+2]) / 255;
    ctx.fillText(ramp[(l * (ramp.length - 1)) | 0], x * cw, y * ch);
  }
}
```
**Key values:** about 80-140 columns on desktop and half that on mobile. Use a monospace font with
`cw = 0.6 × font size`. Throttle to 24-30 fps; ASCII does not need 60.
**Accessibility:** the canvas is `aria-hidden="true"`. Any word spelled in ASCII also exists as real text.
**Cost:** `getImageData` every frame is the bottleneck, so keep the sample grid small.

## Halftone over a photo (canvas pass)

Sample luminance on a grid of cell `s`, then draw `arc(x, y, (1 - l) * s * 0.7, 0, 2π)` per cell. Rotate the grid
15-45° for a print look. Draw once and cache it; re-run only on resize.

## Animated clouds (fbm)

```glsl
float n = fbm(uv * vec2(2.0, 4.0) + vec2(time * 0.01, 0.0));   // 5 octaves of value/simplex noise
float c = smoothstep(0.45, 0.75, n);
out = mix(skyGradient(uv), vec4(1.0), c * 0.9);
```
Drift ≤ 0.02 uv per second. Clouds that visibly race look like a screensaver.

## Impressionist strokes (generate once, then export)

```js
for (let i = 0; i < 40000; i++) {
  const x = Math.random() * W, y = Math.random() * H, c = sample(x, y);       // colour from the source photo
  const a = noise(x * 0.004, y * 0.004) * Math.PI * 2;                       // flow-field angle
  ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = jitter(c, 0.06);
  ctx.fillRect(-6, -1.5, 12 + Math.random() * 10, 3); ctx.restore();
}
```
Run this once in the browser or a node-canvas script and export a WebP. Never ship the generator as the live
background.
