# Website effects

Before/after hero, liquid distortion, venom button, particle portrait, image accordion, ASCII animation, 3D
parallax, dither explosion. (Exploded view and spiral gallery are in `scroll-scenes.md`.) Pointer-driven effects
follow `motion-effects-catalog` rule 9: they live inside `(hover: hover) and (pointer: fine)`, and the page is
complete without them.

---

## Before/after hero

**Looks like:** one image split by a draggable handle. Before on the left, after on the right (site → finished
building, render → reality, old → renovated). **Construction fit: excellent.**
**Build it on a real range input,** so keyboard, touch and screen readers work for free:
```html
<div class="ba" style="--pos: 50%">
  <img src="after.webp" alt="The renovated façade">
  <img class="ba__before" src="before.webp" alt="The façade before renovation">
  <input class="ba__range" type="range" min="0" max="100" value="50" aria-label="Before and after comparison">
</div>
```
```css
.ba { position: relative; display: grid; } .ba > * { grid-area: 1 / 1; width: 100%; }
.ba__before { clip-path: inset(0 calc(100% - var(--pos)) 0 0); }
.ba__range { appearance: none; background: none; cursor: ew-resize; z-index: 1; }
.ba::after { content: ""; position: absolute; inset: 0 auto 0 var(--pos); width: 2px; background: #fff; pointer-events: none; }
```
```js
range.addEventListener("input", () => ba.style.setProperty("--pos", range.value + "%"));
```
**Key values:** both images have identical framing (shoot from the same spot). An intro nudge (50 → 60 → 50
once, on first view) teaches the gesture. **Reduced motion:** no nudge.

## Liquid distortion

**Looks like:** images ripple and warp like liquid on hover, or during a transition between images.
**The transition version is "Liquid transition"** in `motion-effects-catalog`. Use it. **The hover version**
uses an SVG displacement filter on the image, tweening `scale` up on enter and back on leave:
```html
<filter id="liquid"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="2" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter>
```
```js
const disp = document.querySelector("#liquid feDisplacementMap");
card.addEventListener("pointerenter", () => gsap.to(disp, { attr: { scale: 40 }, duration: 0.6, ease: "power2.out" }));
card.addEventListener("pointerleave", () => gsap.to(disp, { attr: { scale: 0 }, duration: 0.8, ease: "power3.out" }));
```
**Cost:** the filter repaints the whole image every frame while it tweens. Use it on card-sized images, never a
full-screen hero. For many images, use a WebGL plane (`threejs-shaders`).

## Venom button

**Looks like:** a "gooey" button. On hover, blobs ooze out of it and merge back, like a liquid with surface
tension (metaballs).
**Recipe: the goo filter.** Blur the shapes together, then sharpen the alpha so overlaps fuse:
```html
<svg width="0" height="0" aria-hidden="true"><filter id="goo">
  <feGaussianBlur in="SourceGraphic" stdDeviation="8" result="b"/>
  <feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9" result="g"/>
  <feComposite in="SourceGraphic" in2="g" operator="atop"/></filter></svg>
```
```css
.venom { position: relative; filter: url(#goo); }
.venom__blob { position: absolute; width: 22px; aspect-ratio: 1; border-radius: 50%; background: inherit; }
```
On `pointerenter`, tween 3-6 blobs outward from the button edge (`x`/`y` 20-40px, `power2.out`, staggered) and
back on leave. **Keep the label outside the filtered element** (layer it on top), or the blur smears the text.
**Brand fit:** playful only. Poor for construction. **Reduced motion:** a plain colour change on hover.

## Particle portrait

**Looks like:** a portrait or product made of thousands of points that drift and part around the cursor.
**The 3D version is "Point cloud portrait"** in `signature-web-experiences`, with its verdict and cheaper
substitute. **2D canvas version:** sample the image on a grid (every 4-6px), make one particle per dark pixel
(size by darkness), and apply the repel falloff from `motion-effects-catalog` "Cursor repel" with a spring
back home. **Key values:** 3,000-10,000 particles in 2D, with the image as the static fallback.

## Image accordion

**Looks like:** a row of tall image panels. The hovered or focused panel expands and the others compress,
revealing a caption.
```css
.acc { display: flex; gap: 8px; height: 70vh; }
.acc__item { flex: 1; min-width: 0; overflow: hidden; border-radius: 16px; transition: flex-grow .5s cubic-bezier(.2,.8,.2,1); }
.acc__item:is(:hover, :focus-within) { flex-grow: 4; }
.acc__item img { width: 100%; height: 100%; object-fit: cover; }
@media (max-width: 760px) { .acc { flex-direction: column; height: auto; } .acc__item { height: 120px; }
  .acc__item:is(:hover, :focus-within) { height: 320px; } }
```
**Make it keyboard-reachable:** each panel is a link or button (`:focus-within` expands it), and the caption is
real text. **Key values:** an expansion ratio of 3-5×, 0.4-0.6 s, and 4-7 panels. On touch, tap to expand.
**Construction fit:** good, as project types or services.

## ASCII animation

**Looks like:** video, a 3D object or an image rendered live as characters, often with a text-scramble intro.
**Recipe:** the ASCII pass in `web-backgrounds` (`references/web-backgrounds/canvas-and-shader.md`, "ASCII and pixels"), fed by
a `<video>` or a three.js render target. For a scramble on real text, use `ScrambleTextPlugin`
(`chars: "01#%@"`, 0.8-1.2 s).
**Accessibility:** the canvas is decorative; the words exist as real text. **Brand fit:** tech, dev tools and
gaming. Poor for construction.

## 3D parallax

**Looks like:** a still image that feels three-dimensional. Its layers move at different depths with the
pointer (or device tilt, or scroll).
**Layer version (cheap, crisp):** split the image into 3-5 layers (background, mid, subject), stack them in a
`perspective` container, and move each by depth:
```js
const layers = [...document.querySelectorAll(".p3d__layer")].map((el) => ({
  x: gsap.quickTo(el, "x", { duration: 0.6, ease: "power3" }), y: gsap.quickTo(el, "y", { duration: 0.6, ease: "power3" }),
  d: +el.dataset.depth }));                                               // depth 0 (far) .. 1 (near)
box.addEventListener("pointermove", (e) => { const nx = e.clientX / innerWidth - 0.5, ny = e.clientY / innerHeight - 0.5;
  layers.forEach((l) => { l.x(nx * 40 * l.d); l.y(ny * 24 * l.d); }); });
```
**Depth-map version (one image):** a fragment shader offsets uv by `depth(uv) × pointer`. Generate the depth map
with a monocular depth model and blur it slightly to avoid edge tearing.
**Scroll version:** `motion-effects-catalog` "Parallax". **Key values:** keep near-layer travel ≤ 40px. More
reads as a broken image.

## Dither explosion

**Looks like:** an image rendered as 1-bit dithered pixels, which bursts apart into flying pixels (on scroll or
click) and reassembles.
**Recipe:** ordered-dither the image (`web-backgrounds`, "Pixel mosaics", Bayer threshold) at a 3-6px cell, and
make one particle per "on" cell with a home position and a random outward velocity. Drive progress by scroll
(scrubbed, linear) or play a timeline on click.
```js
for (const p of pts) { const e = easeOutCubic(t);
  ctx.fillRect(p.hx + p.vx * e * 600, p.hy + p.vy * e * 600 + 300 * t * t, cell, cell); }   // + a little gravity
```
**Key values:** 5,000-20,000 cells on canvas 2D, and three.js `Points` beyond that. Use a two-colour palette
(ink and paper). **Static version:** the dithered image, which already looks intentional.
