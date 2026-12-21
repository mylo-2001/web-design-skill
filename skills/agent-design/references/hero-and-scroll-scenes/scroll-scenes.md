# Scroll scenes

Particle scatter, blueprint reveal, gravity page, exploded view, jelly scroll, page road, flavor spin, photo
tunnel, spiral gallery, letter portal. Scrubbed motion is linear (`ease: "none"`), pinned sections get
`anticipatePin: 1`, and every scene has a static layout that tells the same story. That static layout is the
reduced-motion version, the mobile fallback when the scene is heavy, and the no-JS version. ScrollTrigger
detail: `gsap-scrolltrigger`.

---

## Particle scatter

**Looks like:** a word, logo or shape made of particles scatters into a cloud as you scroll, and reassembles
when you scroll back (or reforms into the next shape).
**Recipe:** sample the target shape into points, then interpolate each particle between "home" and "scattered"
by scroll progress.
```js
// sample: draw text/logo to an offscreen canvas, keep every Nth opaque pixel as a home position
const pts = sample(offscreen, 4).map(p => ({ hx: p.x, hy: p.y, sx: p.x + rand(-400, 400), sy: p.y + rand(-300, 300) }));
ScrollTrigger.create({ trigger: ".scatter", start: "top top", end: "+=120%", pin: true, scrub: true,
  onUpdate: (self) => { t = self.progress; } });
function draw() { ctx.clearRect(0, 0, W, H);
  for (const p of pts) { const e = t * t * (3 - 2 * t);           // smoothstep per frame, not per tween
    ctx.fillRect(p.hx + (p.sx - p.hx) * e, p.hy + (p.sy - p.hy) * e, 2, 2); } }
```
**Key values:** 2,000-8,000 points for 2D canvas. Above that, use three.js `Points` with the positions in a
buffer and the mix in the vertex shader. **Static version:** the shape itself as SVG or text.

## Blueprint reveal

**Looks like:** a building (or product) appears as blueprint line-work drawing itself, then the line drawing
crossfades into the real photo or render. **Construction fit: excellent.**
```js
const tl = gsap.timeline({ scrollTrigger: { trigger: ".bp", start: "top top", end: "+=150%", pin: true, scrub: true } });
tl.from(".bp svg path", { drawSVG: 0, stagger: 0.02, ease: "none" })     // or stroke-dashoffset
  .to(".bp svg", { autoAlpha: 0, ease: "none" }, ">-0.1")
  .from(".bp__photo", { autoAlpha: 0, scale: 1.04, ease: "none" }, "<");
```
**Key values:** trace the drawing from the real plan or elevation (vectorise the CAD export, simplify to
200-600 paths), blueprint blue `#0e3a75` with white strokes (see `web-backgrounds` "Blueprint grids").
**Static version:** the drawing and the photo side by side.

## Gravity page

**Looks like:** when the section enters, its elements (tags, logos, service chips) drop, bounce and pile up as
physical bodies, and you can drag and throw them.
**Recipe:** Matter.js bodies with DOM sync. The physics run off-screen and each frame copies position and
angle to a `transform`.
```js
const { Engine, Bodies, Composite, Runner, Mouse, MouseConstraint } = Matter;
const engine = Engine.create(); const els = [...document.querySelectorAll(".chip")];
const bodies = els.map((el, i) => Bodies.rectangle(80 + i * 40, -60 * i, el.offsetWidth, el.offsetHeight,
  { chamfer: { radius: el.offsetHeight / 2 }, restitution: 0.4, friction: 0.3 }));
Composite.add(engine.world, [...bodies, ...walls(box)]);
(function sync() { els.forEach((el, i) => { const b = bodies[i];
  el.style.transform = `translate(${b.position.x - el.offsetWidth/2}px, ${b.position.y - el.offsetHeight/2}px) rotate(${b.angle}rad)`; });
  requestAnimationFrame(sync); })();
```
Start the runner only when the section enters (IntersectionObserver), and stop it when off-screen.
**Accessibility:** the chips are still a real list in DOM order. Keyboard focus works, and the physics are
cosmetic. **Static version:** the chips in a wrapped flex row. **Cost:** medium. Use at most about 40 bodies.

## Exploded view

**Looks like:** an object separates into its layers or parts along an axis as you scroll, then reassembles.
For a building: foundation, structure, envelope, roof, interiors. **Construction fit: excellent.**
**2D (cheap, often enough):** stacked transparent PNG/WebP layers of one isometric drawing, each one translated
on Y by its index.
```js
gsap.utils.toArray(".layer").forEach((el, i) =>
  gsap.to(el, { y: -i * 70, ease: "none",
    scrollTrigger: { trigger: ".explode", start: "top top", end: "+=120%", pin: true, scrub: true } }));
```
**3D:** a glTF with named parts. Offset each part along its own direction (`part.position.lerp(home + dir * d,
t)`), with labels as HTML anchored to projected positions. Budget and loading: `signature-web-experiences`
"Walk-in showroom" (Draco/KTX2, a poster first).
**Labels carry the information:** each layer gets a short text label that is also in the static version (a
labelled list or diagram).

## Jelly scroll

**Looks like:** content skews and stretches slightly with scroll speed, then springs back when scrolling stops.
```js
const skewTo = gsap.quickTo(".jelly", "skewY", { duration: 0.5, ease: "power3" });
ScrollTrigger.create({ onUpdate: (self) => skewTo(gsap.utils.clamp(-6, 6, self.getVelocity() / -300)) });
```
**Key values:** clamp skew to ±4-6°; the velocity divisor of 250-400 sets sensitivity. Apply to images and
cards, never to body text (it hurts reading). **Reduced motion:** off. **Brand fit:** playful brands only. Weak
for construction.

## Page road

**Looks like:** a road or path winds down the page and draws itself as you scroll, while a marker (car,
pin, dot) travels along it past milestones (years, project phases).
```js
gsap.timeline({ scrollTrigger: { trigger: ".road", start: "top center", end: "bottom center", scrub: true } })
  .from(".road__path", { drawSVG: 0, ease: "none" })
  .to(".road__marker", { motionPath: { path: ".road__path", align: ".road__path", alignOrigin: [0.5, 0.5], autoRotate: true },
       ease: "none" }, 0);
```
**Key values:** one SVG path spanning the section (`preserveAspectRatio="none"` distorts the stroke, so build
the path per breakpoint instead). Milestones are real headings in the DOM, positioned beside the road.
**Static version:** a vertical timeline list. **Use for:** company history and project process.

## Flavor spin

**Looks like:** a pinned product (can, bottle, a building model) rotates between "variants" as you scroll. Each
step swaps the background colour, title and details.
**Recipe:** a pinned section with N steps. Each step rotates the product 360/N (or swaps a pre-rendered angle,
see `motion-effects-catalog` "Image sequence") and crossfades the copy.
```js
const tl = gsap.timeline({ scrollTrigger: { trigger: ".spin", start: "top top", end: `+=${steps * 100}%`, pin: true, scrub: 0.5,
  snap: 1 / (steps - 1) } }); // with Lenis on the page use scrub: true (numeric scrub doubles the lag)
variants.forEach((v, i) => { if (!i) return;
  tl.to(".spin__product", { rotateY: `+=${360 / steps}`, ease: "none" })
    .to(".spin", { backgroundColor: v.color, ease: "none" }, "<")
    .to(`.spin__copy:nth-child(${i})`, { autoAlpha: 0 }, "<").from(`.spin__copy:nth-child(${i + 1})`, { autoAlpha: 0 }, "<"); });
```
**For construction:** variants become project types or material finishes. **Static version:** the variants as
cards.

## Photo tunnel

**Looks like:** photos float in 3D depth, and scrolling flies the camera forward through them.
```css
.tunnel { position: sticky; top: 0; height: 100vh; perspective: 900px; overflow: hidden; }
.tunnel__world { position: absolute; inset: 0; transform-style: preserve-3d; }
.tunnel__img { position: absolute; left: 50%; top: 50%; width: 28vw;
  transform: translate(-50%, -50%) translate3d(var(--x), var(--y), var(--z)); }   /* --z: 0, -800, -1600 ... */
```
```js
gsap.to(".tunnel__world", { z: totalDepth, ease: "none",
  scrollTrigger: { trigger: ".tunnel-wrap", start: "top top", end: "bottom bottom", scrub: true } });
```
Fade each image out as it passes the camera (`--z` + world z > about 600 → opacity 0), or it fills the screen
and blocks the view. **Key values:** depth spacing of 600-900px, offsets alternating left and right.
**Many images:** use three.js planes instead of DOM. **Static version:** a gallery grid.

## Spiral gallery

**Looks like:** images arranged on a helix. Scroll (or drag) turns the helix and brings each image to the front.
```js
const n = imgs.length, R = 520, step = 360 / 8, rise = 90;           // 8 images per turn
// order matters: rotate first, then push out along the rotated axis. GSAP's own transform order is
// translate-then-rotate, so set the helix positions as a CSS string
imgs.forEach((el, i) => { el.style.transform = `translateY(${i * rise}px) rotateY(${i * step}deg) translateZ(${R}px)`; });
gsap.to(".helix", { rotateY: -(n - 1) * step, y: -(n - 1) * rise, ease: "none",
  scrollTrigger: { trigger: ".helix-wrap", start: "top top", end: `+=${n * 40}%`, pin: true, scrub: true } });
```
The container needs `perspective: 1400px` and `transform-style: preserve-3d`. Use `backface-visibility: hidden`
on the images. **Front image info:** a caption bound to the index nearest the front (`Math.round(progress * (n -
1))`). **Static version:** a carousel or grid. **Related:** `signature-web-experiences` "Draggable 3D gallery".

## Letter portal

**Looks like:** the camera zooms into one letter (often the counter of an "O" or "A") until it fills the screen,
and the next section is seen through it.
**This is the "Zoom through" effect** in `motion-effects-catalog`. Use that recipe. The letter-specific part:
set the scale origin to the counter's centre (measure the glyph box once), scale to 40-80× with `ease: "none"`,
and put the next section's image behind the text with the text as a mask (`background-clip: text` or an SVG
`<mask>`), so the zoom ends inside the image. **Avoid:** zooming a letter rendered as live text past about 30×
on some engines (raster blur). Use an SVG outline of the glyph for the zoom.

## Verifying pinned scenes from automation

A frame taken after a programmatic scroll jump (`window.scrollTo`, `page.mouse` teleport, scroll by one viewport per
shot) can show a state no visitor ever rests on: the jump lands between snap points, the scrubbed timeline is still
catching up, and a smooth-scroll library (Lenis) has not applied the new position yet. On a pinned card deck this
reads exactly like a pinning bug (heading drifting, cards caught between two states) when the pin is fine.

- Scroll with real wheel events in small steps (e.g. `page.mouse.wheel(0, 120)`), wait for scrub and snap to settle
  (no change in the pinned element's `getBoundingClientRect().top` across two animation frames, or ~600 ms) before
  each frame.
- Before calling anything a pin bug, log the numbers: the top of the pinned section and of its heading at every step
  across the pinned range. A real pin keeps them constant.
- Label any frame taken by a jump as a capture state, unverified. Contact sheets for review are fine; verdicts about
  layout come from wheel-stepped, settled frames.

## Fragment links below a pinned scene

`page.html#faq` lands short when a pinned scene sits above the target. The browser jumps to the fragment as soon as
the document is parsed; ScrollTrigger then creates the pin and adds its spacer (often thousands of pixels), so
everything below moves down while the scroll position stays where the browser put it. Sections that size themselves
after `load` move the target again.

Re-land on the target until layout settles, and stop at the visitor's first input so the page never fights them:

```js
const id = location.hash && decodeURIComponent(location.hash.slice(1));
const target = id && document.getElementById(id);
if (target) {
  let done = false;
  const stop = () => { done = true; };
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(e =>
    addEventListener(e, stop, { once: true, passive: true }));
  const land = () => {
    if (done) return;
    const y = target.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(target).scrollMarginTop) || 0);
    if (window.lenis) lenis.scrollTo(y, { immediate: true, force: true }); else scrollTo(0, y);
  };
  ScrollTrigger.addEventListener('refresh', land);
  addEventListener('load', () => [0, 300, 900, 1800].forEach(t => setTimeout(land, t)));
}
```

Same-page links (`<a href="#faq">`) go through the same `land` logic on click. Verify by the landing position
(target top within a few pixels of `scroll-margin-top`), not by the link resolving: from another page and from the
same page, on desktop and phone.
