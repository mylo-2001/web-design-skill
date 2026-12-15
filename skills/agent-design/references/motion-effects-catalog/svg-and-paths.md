# SVG and paths

Line draw, shape morph, liquid motion (goo), motion trail. Shared `mm` setup: SKILL.md.
Inline SVG only (not `<img src=".svg">`) — CSS/GSAP cannot reach inside an external image.

---

## Line draw

**Looks like:** a stroke draws itself along its path — a logo, a blueprint outline, an underline, a route.

**Use for:** blueprint/architectural lines drawing as the user scrolls, logo intro, process timeline connectors,
underlining a key word. Strongest native fit for a construction brand ("from plan to building").
**Avoid:** filled illustrations (only strokes draw), dozens of paths drawing simultaneously with no hierarchy.

**Recipe A — CSS only (one path, known length):**

```css
.draw path { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 1.6s cubic-bezier(.65,0,.35,1) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
```

```html
<svg class="draw" viewBox="0 0 400 200"><path pathLength="1" d="…" fill="none" stroke="#25C065" stroke-width="2"/></svg>
```

`pathLength="1"` normalises length so `dasharray: 1` works on any path without measuring.

**Recipe B — GSAP DrawSVGPlugin, scrubbed to scroll:**

```js
gsap.registerPlugin(DrawSVGPlugin);
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.from(".blueprint path", { drawSVG: 0, ease: "none", stagger: 0.1,
    scrollTrigger: { trigger: ".blueprint", start: "top 75%", end: "bottom 40%", scrub: 0.5 } });
});
```

Values: `drawSVG: 0` (nothing), `"100%"` / `true` (all), `"40% 60%"` (segment). A travelling dash:
`gsap.fromTo(p, { drawSVG: "0 5%" }, { drawSVG: "95% 100%" })`. Supports path, line, polyline, polygon, rect, ellipse.
A stroke must exist (CSS or attribute). Firefox may stop short at 100 % → use `"102%"`. Split multi-`M` paths into
separate paths for clean drawing. Add `"live"` (e.g. `"0% 100% live"`) only if the path size changes during the tween.

**Key values:** 1–2.5 s for a logo (`power2.inOut`), `ease: "none"` when scrubbed, stagger 0.05–0.15 between paths.
Draw strokes first, fade fills in after (0.3 s).
**Performance:** dash offset animation repaints only the stroke; cheap for tens of paths. Avoid `vector-effect` +
huge paths in large scaled SVGs on mobile; simplify paths (SVGO) first.
**Accessibility:** decorative SVG `aria-hidden="true"`; meaningful SVG gets `role="img"` + `<title>`. Reduced motion →
show the finished drawing (`drawSVG: "100%"`, or CSS `animation: none; stroke-dashoffset: 0`).
**Video:** Remotion `@remotion/paths` → `evolvePath(progress, d)` returns `strokeDasharray`/`strokeDashoffset`.

---

## Shape morph

**Looks like:** one shape smoothly turns into another (play ↔ pause, hamburger ↔ close, plan outline ↔ house).

**Use for:** icon state changes, a hero "sketch → building" moment, logo marks.
**Avoid:** morphing between very different shapes with many points (the in-between frames look like blobs); text.

**Recipe A — CSS `d` (same command structure only; Chrome/Firefox, not reliably Safari):**

```css
.icon path { transition: d .3s cubic-bezier(.23,1,.32,1); d: path("M4 6L20 6M4 12L20 12M4 18L20 18"); }
.is-open .icon path { d: path("M6 6L18 18M12 12L12 12M6 18L18 6"); }   /* same M/L sequence both ends */
```

**Recipe B — GSAP MorphSVGPlugin (any two shapes):**

```js
gsap.registerPlugin(MorphSVGPlugin);
MorphSVGPlugin.convertToPath("circle, rect, ellipse, line");   // only <path> morphs; converts in place
gsap.to("#plan", { duration: 1.2, ease: "power2.inOut",
  morphSVG: { shape: "#building", type: "rotational", shapeIndex: "auto", map: "complexity" } });
```

Shorthand: `morphSVG: "#target"`. `type: "rotational"` avoids the collapsing/kinking that linear morphs show on
round shapes; `origin: "50% 50%"` sets its pivot. Tune `shapeIndex` (try `"log"` to print the auto value) if the
morph twists. Keep the target `<path>` hidden in `<defs>` or `visibility:hidden`.

**Key values:** icons 0.25–0.4 s, illustrative 0.8–1.5 s, `power2.inOut`; no overshoot (it distorts shapes).
**Performance:** rewriting `d` every frame repaints that SVG; fine for a handful, not for 100 shapes. Precompute
heavy morphs (`precompile`) only if profiling shows a spike.
**Accessibility:** state icons need a text label that changes too (`aria-label="Άνοιγμα μενού"` / "Κλείσιμο μενού"),
the morph is decoration. Reduced motion → swap shapes instantly (or crossfade two SVGs 0.15 s).
**Video:** Remotion `@remotion/paths` → `interpolatePath(progress, pathA, pathB)`.

---

## Liquid motion (goo / metaballs)

**Looks like:** blobs that stretch, merge and separate like liquid; buttons whose edges melt toward the cursor.

**Use for:** playful, organic or beverage brands; a single decorative background blob.
**Avoid:** construction and other "solid" brands, text, large or numerous elements, mobile-first heroes. A slow,
blurred gradient blob (no goo filter) behind a hero is the restrained alternative.

**Recipe (SVG goo filter + GSAP moving circles):**

```html
<svg width="0" height="0" aria-hidden="true"><filter id="goo">
  <feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/>
  <feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9" result="g"/>
  <feComposite in="SourceGraphic" in2="g" operator="atop"/>
</filter></svg>
<div class="goo" style="filter:url(#goo)"><i class="blob"></i><i class="blob"></i><i class="blob"></i></div>
```

```js
const loop = gsap.to(".blob", { x: "random(-80, 80)", y: "random(-60, 60)", duration: 3, ease: "sine.inOut",
  repeat: -1, yoyo: true, repeatRefresh: true, stagger: 0.4 });
```

Alpha matrix row `0 0 0 20 -9`: higher first value = sharper edge, second = threshold.

**Key values:** blur `stdDeviation` 8–15, loops 2–5 s `sine.inOut`, 3–6 blobs.
**Performance:** HIGH. SVG filters (blur + colour matrix) run per frame over the whole filtered box, usually on the
CPU — keep the box small (< ~400×400 px), never full-screen, pause off-screen. For full-screen metaballs use a
WebGL shader or a `<canvas>` with a threshold pass.
**Accessibility:** decorative, `aria-hidden`. Looping > 5 s → pause off-screen and provide pause (WCAG 2.2.2) unless
it is purely background and subtle; under reduced motion → static blob shapes, `loop.pause()`.
**Video:** Remotion → same SVG filter, blob positions from `Math.sin(frame / 30 + i)`; HyperFrames → finite `repeat`, seeded.

---

## Motion trail

**Looks like:** a moving object leaves fading copies or a tapering line behind it, showing its path and speed.

**Use for:** a route on a map (supplier → site), a scroll-progress indicator travelling along a path, a cursor
follower on an experimental page.
**Avoid:** cursor trails on business sites (gimmicky, a11y and perf cost), long-lived trails on text.

**Recipe A — object follows an SVG path with a drawn trail behind it (best for business):**

```js
gsap.registerPlugin(MotionPathPlugin, DrawSVGPlugin);
const tl = gsap.timeline({ scrollTrigger: { trigger: ".route", start: "top 70%", end: "bottom 30%", scrub: 0.6 } });
tl.from("#route-path", { drawSVG: 0, ease: "none" }, 0)
  .to("#truck", { ease: "none", motionPath: { path: "#route-path", align: "#route-path",
      alignOrigin: [0.5, 0.5], autoRotate: true } }, 0);
```

**Recipe B — canvas fading trail (many points / cursor):** each frame draw a translucent rectangle over the canvas
(`ctx.fillStyle = "rgb(11 15 14 / .15)"; ctx.fillRect(...)`) then draw the head; the old frames fade. Drive with
`gsap.ticker.add(draw)`, stop when idle.

**Recipe C — DOM echo copies:** 4–6 clones of the element, each following the previous with `gsap.quickTo(el, "x",
{ duration: 0.2 + i * 0.05, ease: "power3" })` and lower opacity.

**Key values:** trail length 4–8 echoes or 0.2–0.5 s fade; `ease: "none"` for scrubbed path travel;
`autoRotate: true` (or a number offset in degrees if the art points up).
**Performance:** motion path + drawSVG is cheap. DOM echoes: ≤ 8 nodes. Canvas for anything particle-like.
Throttle pointer-driven trails to rAF (`gsap.quickTo` already batches).
**Accessibility:** decorative. Reduced motion → show the full route drawn and the object at its end; no cursor trail.
Never hide the system cursor.
**Video:** Remotion `@remotion/paths` → `getPointAtLength`/`getTangentAtLength` per frame; trails = render N previous frames' positions with decreasing opacity.
