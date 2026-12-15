# Scroll effects

Scroll belongs to the reader. An effect must explain something (depth, order, before/after, how it works) and must never
hijack the wheel. Pick **at most two** effects per page; each pinned section at most ~150 vh of extra scroll.

## Which tool

1. **CSS scroll-driven animations** (`animation-timeline: view()` / `scroll()`) — default; off the main thread, no library. Wrap in `@supports (animation-timeline: view())`.
2. **motion/react** `useScroll` + `useTransform` — in React apps that already use motion.
3. **GSAP ScrollTrigger** — pinning with complex timelines, or when Safari/Firefox support is required beyond a static fallback.

Base every recipe starts from:

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) { /* the effect goes here */ }
}
```

Outside these two, the content is simply visible. That is the fallback — never hide content by default and reveal it with JS only.

## The ten effects

### 1. Layered parallax
Depth from 3–5 layers moving at different speeds. Far layers move least.
```css
.scene { position: relative; overflow: clip; view-timeline: --scene; }
.layer { animation: drift linear both; animation-timeline: --scene; animation-range: cover; }
.layer.back { --d: 40px; } .layer.mid { --d: 110px; } .layer.front { --d: 220px; }
@keyframes drift { from { translate: 0 var(--d); } to { translate: 0 calc(var(--d) * -1); } }
```
Keep text on the slowest layer. Oversize images by the travel distance so no edge shows.

### 2. Pinned heading
The heading stays while its details pass.
```css
.pin { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr); gap: 4rem; }
.pin > h2 { position: sticky; top: 20vh; align-self: start; }
```
No JS. On mobile drop to one column with `top: 0` and a solid background.

### 3. 3D card zoom
A card starts tilted and small, and lands flat and full-size.
```css
.stage { perspective: 1200px; }
.card3d { transform-origin: 50% 100%; animation: land ease-out both; animation-timeline: view(); animation-range: entry 0% cover 45%; }
@keyframes land { from { transform: rotateX(22deg) scale(.82); opacity: .4; } to { transform: none; opacity: 1; } }
```

### 4. Line-by-line reveal
Split by rendered line (not by word), and keep the sentence readable to screen readers.
```js
// after document.fonts.ready; re-run on resize
const words = el.textContent.trim().split(/\s+/);
el.setAttribute("aria-label", el.textContent.trim());
el.replaceChildren(...words.flatMap((w, i) => { const s = document.createElement("span"); s.ariaHidden = "true"; s.textContent = w; return i ? [" ", s] : [s]; }));
let top = null, n = -1;
for (const s of el.children) { if (s.offsetTop !== top) { top = s.offsetTop; n++; } s.style.setProperty("--line", n); }
```
```css
.lines > span { display: inline-block; animation: rise both linear; animation-timeline: view(); animation-range: cover calc(5% + var(--line) * 3%) cover calc(18% + var(--line) * 3%); }
@keyframes rise { from { opacity: 0; translate: 0 .6em; } }
```
Use it on a heading (`aria-label` is allowed there). On a paragraph keep a visually hidden copy of the sentence and `aria-hidden` on the animated one. Use `cover`, not `entry`: a line is ~20px tall, so `entry` would finish before anyone sees it.

### 5. Sideways text
Large text travels horizontally as you scroll vertically.
```css
.side { overflow: clip; } .side > p { white-space: nowrap; width: max-content; animation: side linear both; animation-timeline: view(); animation-range: cover; }
@keyframes side { from { translate: 20vw 0; } to { translate: calc(-100% + 60vw) 0; } }
```
Decorative text only; anything important must also exist as normal text.

### 6. Card arc carousel
Cards sit on an arc; scroll rotates the arc.
```js
// motion/react: progress of a 200vh section → rotation
const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end end"] });
const turn = useTransform(scrollYProgress, [0, 1], [0, -step * (cards.length - 1)]);
// wheel centre below the screen: transform-origin 50% 900px; each card rotate(i * step)
```
`step` 12–18°. Also give previous/next buttons and arrow keys; the same cards must be reachable without scrolling.

### 7. Fixed 3D model
A sticky canvas with sections of text passing; scroll drives the camera or model.
```js
const p = { v: 0 }, target = { v: 0 };
new IntersectionObserver(([e]) => { running = e.isIntersecting; if (running) tick(); }).observe(canvas);
addEventListener("scroll", () => { const r = wrap.getBoundingClientRect(); target.v = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight))); }, { passive: true });
function tick() { if (!running) return; p.v += (target.v - p.v) * .12; pose(p.v); renderer.render(scene, camera); requestAnimationFrame(tick); }
```
`setPixelRatio(Math.min(devicePixelRatio, 2))`, model under 2 MB, poster image until loaded and for reduced motion.

### 8. Stacking cards
Each card sticks and the next slides over it, the covered one shrinking slightly.
```css
.stack { view-timeline: --s; } /* set --n: card count on .stack and --i: 0,1,2… per card */
.stack > article { position: sticky; top: calc(10vh + var(--i) * 14px); height: 60vh; }
.stack > article:not(:last-child) > .in { transform-origin: 50% 0; animation: tuck linear both; animation-timeline: --s;
  animation-range: contain calc(var(--i) / var(--n) * 100%) contain calc((var(--i) + 1) / var(--n) * 100%); }
@keyframes tuck { to { scale: .94; filter: brightness(.92); } }
```
The timeline belongs to the **container**: a timeline on each sticky card does not move while it is stuck, so all cards would shrink together at the end. Cards need equal or fixed height, below 80vh, or their end is unreachable on small screens.

### 9. Focus-frame slider
Horizontal slider where the centred slide is sharp and framed, neighbours are dim.
```css
.slider { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 1rem; padding-inline: 20vw; scroll-padding-inline: 20vw; }
.slider > * { flex: 0 0 60vw; scroll-snap-align: center; animation: focus linear both; animation-timeline: view(inline); }
@keyframes focus { 0%, 100% { opacity: .35; scale: .9; filter: saturate(.4); } 45%, 55% { opacity: 1; scale: 1; filter: none; } }
```
Give it `tabindex="0"`, `role="region"` and an `aria-label`; arrow keys then work natively.

### 10. Scroll-triggered demo
A product demo (video or UI states) that advances with the section.
```js
// image sequence or <video>: scrub only when ready
const i = Math.round(progress * (frames.length - 1)); if (i !== last) { ctx.drawImage(frames[last = i], 0, 0); }
```
Prefer 60–120 WebP frames on a canvas over scrubbing `<video>` (seeking stutters). For UI demos switch **states** at thresholds (0, .25, .5, .75) instead of interpolating; show the step number and allow clicking a step.

## Rules

1. Never `preventDefault` on wheel/touch, no scroll-jacking, no forced smooth scroll.
2. Animate `transform`, `opacity`, `filter` (sparingly) only; `will-change` only on elements in view.
3. Reduced motion: everything visible and still, pinned sections become normal flow.
4. Pinning on mobile: use `svh`/`dvh`, test with the address bar showing and hidden.
5. `overflow: hidden` on an ancestor breaks `sticky` and `view()` — use `overflow: clip`.
6. Content order in the DOM equals reading order; links inside animated parts are focusable and visible on focus.
7. One scroll listener per page at most, `passive`, work in `requestAnimationFrame`.

CSS recipes 1, 3, 4, 5, 8, 9 were run in Chromium (2026-11). JS recipes 6, 7, 10 are skeletons — test them in the project.

## Pre-flight

- [ ] Works with the effect removed (disable the `@supports` block): all content visible.
- [ ] Reduced motion, keyboard only, and 390 px width checked.
- [ ] No horizontal page overflow; no layout shift (CLS < 0.1).
- [ ] 60 fps with 4× CPU throttle on the pinned section.
- [ ] At most two effects on the page, and each one explains something.

Related: `gsap-scrolltrigger`, `motion-design`, `awwwards`, `threejs-*`, `animation-styles`.
