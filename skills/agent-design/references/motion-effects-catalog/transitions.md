# Transitions

Zoom through, mask transition, shape transition, liquid transition, flip (FLIP layout + card flip).
clip-path basics (inset reveals, comparison slider) are in `emil-design-eng` §clip-path; ScrollTrigger pin/scrub
config in `gsap-scrolltrigger`. Shared `mm` setup: SKILL.md.

---

## Zoom through

**Looks like:** the camera pushes into an element (a window in an image, a letter, a frame) until it fills the
screen and reveals the next scene behind/inside it.

**Use for:** hero → first section storytelling, "zoom into the blueprint → the finished building", project intro.
Once per page, scroll-scrubbed.
**Avoid:** navigation between pages users switch often; text-heavy sections; low-end mobile with large images.

**Recipe (pinned scrub; a frame with a hole scales up over the next scene):**

```html
<section class="zoom">
  <div class="zoom__next"><img src="site-finished.webp" alt="…"></div>
  <div class="zoom__frame"><!-- e.g. SVG/PNG with a transparent window, or a big headline with mix-blend --></div>
</section>
```

```css
.zoom { position: relative; height: 100vh; overflow: hidden; }
.zoom__next, .zoom__frame { position: absolute; inset: 0; }
.zoom__frame { transform-origin: 50% 45%; }        /* the window's centre */
```

```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.timeline({ scrollTrigger: { trigger: ".zoom", start: "top top", end: "+=150%", pin: true, scrub: 0.6 } })
    .to(".zoom__frame", { scale: 14, ease: "power2.in" })
    .from(".zoom__next img", { scale: 1.25, ease: "none" }, 0)   // counter-zoom adds depth
    .to(".zoom__frame", { autoAlpha: 0, duration: 0.1 }, ">-0.1");
});
```

**Key values:** scale 8–20 (until the hole exceeds the viewport), `power2.in` on the push (accelerates into it),
pin length 100–200 % viewport, `scrub: 0.5–1`.
**Performance:** scaling a raster frame ×14 shows pixels → use SVG or a mask image; set `will-change: transform` only
while pinned (`onToggle`). Large images: serve sized `srcset`; avoid `filter` on scaled layers.
**Accessibility:** reduced motion → no pin, no scale: show both scenes stacked with a crossfade on enter. Pins
trap scroll length: keep end ≤ 200 %.
**Video:** Remotion → `scale = interpolate(frame, [0, 45], [1, 14], { easing: Easing.in(Easing.quad) })` with `transformOrigin`.

---

## Mask transition

**Looks like:** content is revealed through a growing shape — a wipe, a circle iris, a gradient fade edge.

**Use for:** image reveals on scroll, hero image load, page/section change, before/after. Lowest cheap-risk; strong default.
**Avoid:** revealing text line-by-line with heavy masks (use SplitText `mask: "lines"` instead).

**Recipe A — clip-path (crisp edge, GPU-friendly in modern browsers):**

```js
gsap.utils.toArray(".reveal-img").forEach((el) => {
  gsap.fromTo(el, { clipPath: "inset(0% 0% 100% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.1,
    ease: "power3.inOut", scrollTrigger: { trigger: el, start: "top 80%", once: true } });
  gsap.from(el.querySelector("img"), { scale: 1.15, duration: 1.4, ease: "power3.out",
    scrollTrigger: { trigger: el, start: "top 80%", once: true } });
});
```

Circle iris: `clipPath: "circle(0% at 50% 50%)"` → `"circle(75% at 50% 50%)"` (75 % covers corners).
Keep the same shape function and point count at both ends or it snaps.

**Recipe B — mask-image (soft edge / gradient / brush shape):**

```css
.soft-reveal { mask-image: linear-gradient(to right, #000 40%, transparent 60%);
  mask-size: 250% 100%; mask-position: 100% 0; transition: mask-position 1.2s cubic-bezier(.77,0,.175,1); }
.soft-reveal.is-in { mask-position: 0 0; }
```

**Key values:** 0.8–1.4 s, `power3.inOut` / `cubic-bezier(.77,0,.175,1)`; inner image counter-scale 1.1–1.2 → 1.
**Performance:** `clip-path` inset/circle is cheap (often composited); `polygon` with many points and `mask-image`
repaint per frame — fine for one or two elements, not a grid of 20. Safari: test mask-position animation; add
`-webkit-mask-*` prefixes.
**Accessibility:** reduced motion → opacity 0→1, 0.3 s, no clip. Elements must be visible without JS (set start from JS).
**Video:** Remotion → `clipPath: \`inset(0 0 ${interpolate(frame,[0,30],[100,0])}% 0)\``.

---

## Shape transition

**Looks like:** a solid shape (diagonal slab, chevron, stacked bars, circle) sweeps across the screen covering the
old view, then uncovers the new one.

**Use for:** page transitions on a static multi-page site, menu open overlay, section change in a pinned story.
Angled slab or stacked horizontal bars in brand green read as "construction cut / layers".
**Avoid:** every link click with a slow (> 0.8 s) cover; overlays users must wait through repeatedly.

**Recipe (stacked bars overlay; play out on link click, play in on next page load):**

```html
<div class="curtain" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
```

```css
.curtain { position: fixed; inset: 0; display: grid; grid-template-rows: repeat(4, 1fr); pointer-events: none; z-index: 100; }
.curtain i { background: #25C065; transform: scaleX(0); transform-origin: left; }
```

```js
const bars = ".curtain i";
// leave: cover, then navigate
document.addEventListener("click", (e) => {
  const a = e.target.closest("a[href]");
  if (!a || a.target || a.origin !== location.origin || e.metaKey || e.ctrlKey || a.hash) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;   // normal navigation
  e.preventDefault();
  gsap.to(bars, { scaleX: 1, duration: 0.45, ease: "power3.inOut", stagger: 0.06,
    onComplete: () => (location.href = a.href) });
});
// enter (on every page): start covered, uncover from the right
gsap.fromTo(bars, { scaleX: 1, transformOrigin: "right" }, { scaleX: 0, duration: 0.5, ease: "power3.inOut", stagger: 0.06, delay: 0.05 });
```

Native alternative for same-origin pages: CSS cross-document View Transitions (`@view-transition { navigation: auto; }`
+ `::view-transition-old/new(root)` keyframes) — no JS, browser-dependent support; progressive enhancement only.

**Key values:** 0.4–0.6 s per phase, total ≤ 1 s, `power3.inOut`, stagger 0.04–0.08.
**Performance:** scaleX on a few elements = cheap. Don't block navigation on long animations; `bfcache` back nav
must not show a stuck curtain (reset on `pageshow`).
**Accessibility:** reduced motion → instant navigation or 150 ms opacity fade. Move focus to `<main>`/`h1` after load.
Curtain is `aria-hidden` and `pointer-events: none`.
**Video:** Remotion `@remotion/transitions` (`wipe()`, `slide()`) inside `<TransitionSeries>`; HyperFrames → its
transitions catalog (`hyperframes:hyperframes-animation` → transitions).

---

## Liquid transition

**Looks like:** the next scene floods in with a wavy, viscous edge, or the image ripples/distorts like water while switching.

**Use for:** water, drinks, cosmetics, creative studios, art portfolios.
**Avoid:** construction, finance, B2B — reads as playful/fluid, the opposite of "solid". High cost on mobile.
Prefer mask transition with a slight wave-shaped edge if you need softness.

**Recipe A — SVG wave edge path morph (cheapest "liquid"):** an SVG `<path>` covering the screen whose top edge goes
flat → wavy → flat as it rises.

```js
gsap.registerPlugin(MorphSVGPlugin);
gsap.timeline()
  .set("#wave", { attr: { d: "M0 100 L100 100 L100 100 Q50 100 0 100 Z" } })      // flat, below
  .to("#wave", { morphSVG: "M0 100 L100 100 L100 40 Q50 0 0 40 Z", duration: 0.5, ease: "power2.in" })
  .to("#wave", { morphSVG: "M0 100 L100 100 L100 0 Q50 0 0 0 Z",  duration: 0.4, ease: "power2.out" });
```

(SVG `viewBox="0 0 100 100" preserveAspectRatio="none"`, fixed full-screen.)

**Recipe B — displacement distortion (heavier):** SVG filter `feTurbulence` + `feDisplacementMap` on the image;
tween the map's `scale` attribute 0 → 60 → 0 while crossfading. For full-screen image transitions use WebGL
(three.js/OGL displacement shader) — see `threejs-shaders`.

**Key values:** 0.8–1.2 s total, in `power2.in` / out `power2.out`; displacement scale 30–80.
**Performance:** SVG filters repaint the whole filtered area on the CPU every frame — keep the filtered element small,
never on full-screen video. WebGL is cheaper at full-screen than SVG filters.
**Accessibility:** reduced motion → plain crossfade 0.3 s. No rapid oscillation of luminance.
**Video:** Remotion → `@remotion/paths` `interpolatePath` for the wave, or a shader in `@remotion/three`.

---

## Flip

Two different things share the name.

### FLIP layout technique (GSAP Flip plugin)

**Looks like:** when layout changes (filtering a project grid, reordering, moving an element to a new container),
items glide from old to new positions instead of jumping.

**Use for:** project filters (Όλα / Κατοικίες / Επαγγελματικά), list reorder, grid ↔ list toggle, thumbnail → detail.
Strong fit and low cheap-risk because it explains change.
**Avoid:** huge grids (> ~60 items animating), or when content is replaced rather than moved.

**Recipe (filter a grid):**

```js
gsap.registerPlugin(Flip);
function applyFilter(cat) {
  const items = gsap.utils.toArray(".project");
  const state = Flip.getState(items);                    // First: record positions
  items.forEach((el) => (el.hidden = cat !== "all" && el.dataset.cat !== cat)); // Last: change DOM/classes
  Flip.from(state, {                                    // Invert + Play
    duration: 0.6, ease: "power2.inOut", absolute: true, scale: true, stagger: 0.03, simple: true,
    onEnter: (els) => gsap.fromTo(els, { autoAlpha: 0, scale: 0.9 }, { autoAlpha: 1, scale: 1, duration: 0.4 }),
    onLeave: (els) => gsap.to(els, { autoAlpha: 0, scale: 0.9, duration: 0.3 }),
  });
}
```

Use `display: none`/`hidden` (Flip's onEnter/onLeave detect it). `data-flip-id` + `fade: true` to crossfade two
different elements that represent the same thing (thumbnail → modal image). `nested: true` if parents and children both move.

**Key values:** 0.4–0.7 s, `power2.inOut`/`power3.inOut`, stagger 0.02–0.04, `absolute: true` for grids (prevents
reflow fights), `simple: true` when no rotation/scale.
**Performance:** Flip reads layout once (getState) then animates transforms — no per-frame layout. `absolute: true`
avoids reflow during the animation. Cap item count.
**Accessibility:** reduced motion → skip Flip, apply the DOM change instantly (or a 0.2 s opacity fade). Announce
result count in a `role="status"` region ("12 έργα"). Keep focus on the active filter button.
**React:** call `Flip.getState` before `setState`, then `Flip.from` in `useLayoutEffect`/`useGSAP` after render (pass
`targets` since React recreates nodes). Motion alternative: `layout`/`layoutId` (`motion-patterns`).
**Video:** layout changes are pre-known in video: just tween x/y between two measured layouts (HyperFrames: precomputed constants).

### Card flip (3D)

**Looks like:** a card rotates 180° on Y to show its back.

**Use for:** before/after of a renovation, team member front/back, service card details on demand.
**Avoid:** hiding essential info only on the back (touch users, SR); grids where many flip at once.

```html
<button class="flip" aria-pressed="false">
  <span class="flip__inner">
    <span class="flip__face flip__front">Πριν</span>
    <span class="flip__face flip__back">Μετά</span>
  </span>
</button>
```

```css
.flip { perspective: 1000px; }
.flip__inner { display: grid; transform-style: preserve-3d; transition: transform .7s cubic-bezier(.77,0,.175,1); }
.flip__face { grid-area: 1/1; backface-visibility: hidden; -webkit-backface-visibility: hidden; }
.flip__back { transform: rotateY(180deg); }
.flip[aria-pressed="true"] .flip__inner { transform: rotateY(180deg); }
@media (prefers-reduced-motion: reduce) {
  .flip__inner { transition: none; transform: none !important; }
  .flip__back { transform: none; opacity: 0; transition: opacity .2s; }
  .flip[aria-pressed="true"] .flip__back { opacity: 1; }
  .flip[aria-pressed="true"] .flip__front { opacity: 0; }
}
```

```js
document.querySelectorAll(".flip").forEach((b) =>
  b.addEventListener("click", () => b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true")));
```

**Key values:** 0.5–0.8 s, ease-in-out strong curve, perspective 800–1200 px.
**Performance:** 3D transform composited; avoid `box-shadow` animation on the rotating element. Safari needs `-webkit-backface-visibility`.
**Accessibility:** real `<button>` with `aria-pressed`; hidden face content still in DOM — make the inactive face
`inert`/`aria-hidden` if it contains links. Reduced motion → crossfade (above).
**Video:** Remotion → `rotateY(${interpolate(frame,[0,20],[0,180])}deg)` with `backfaceVisibility: "hidden"`.
