# Depth and particles

Parallax, particles. ScrollTrigger scrub/pin options: `gsap-scrolltrigger`. Lenis wiring: `a11y-and-performance.md`.

---

## Parallax

**Looks like:** layers move at different speeds while scrolling (or with the pointer), creating depth.

**Use for:** layered hero photos (sky / building / foreground scaffold), an image drifting inside its frame,
section backgrounds. Subtle (10–20 % travel) reads premium; strong reads template.
**Avoid:** text layers moving against the reading direction, many layers on mobile, `background-attachment: fixed`
(janky, broken on iOS), pointer parallax on touch.

**Recipe A — image inside a frame (most useful, keeps layout stable):**

```css
.plx { overflow: hidden; aspect-ratio: 16/10; }
.plx img { width: 100%; height: 120%; object-fit: cover; }       /* extra 20% to travel */
```

```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.utils.toArray(".plx img").forEach((img) =>
    gsap.fromTo(img, { yPercent: -10 }, { yPercent: 0, ease: "none",
      scrollTrigger: { trigger: img.parentElement, start: "top bottom", end: "bottom top", scrub: true } }));
});
```

**Recipe B — layered hero with data attributes:**

```js
gsap.utils.toArray("[data-speed]").forEach((el) =>
  gsap.to(el, { yPercent: () => -100 * (1 - parseFloat(el.dataset.speed)), ease: "none",
    scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true, invalidateOnRefresh: true } }));
```

`data-speed="0.8"` = slower than scroll (background), `"1.1"` = faster (foreground).

**Recipe C — CSS scroll-driven (no JS, progressive enhancement):**

```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .plx img { animation: plx linear both; animation-timeline: view(); }
    @keyframes plx { from { transform: translateY(-10%) } to { transform: translateY(0) } }
  }
}
```

**Key values:** travel 5–20 % of element height, `ease: "none"`, `scrub: true` (with Lenis smoothing, no numeric
scrub needed), max 3 layers.
**Performance:** transform only; one ScrollTrigger per image is fine up to ~30. Avoid animating `background-position`
or `top`. Add `will-change: transform` only on large hero layers, and remove it when out of view.
**Accessibility:** WCAG 2.3.3 (AAA) / vestibular: reduced motion → no parallax, images static (the `mm` wrapper
handles it). Never parallax text that is being read.
**Video:** Remotion → layers `translateY = interpolate(frame, [0, 90], [0, -40 * depth])`; camera moves slower than subject.

---

## Particles

**Looks like:** many small dots/sparks/dust drifting, swarming or exploding; often reactive to cursor or scroll.

**Use for:** atmospheric hero (fine dust/welding sparks in brand green at low density), a celebration burst
(see `entrances-and-feedback.md` → Burst), data metaphors (each dot = a project).
**Avoid:** behind body text, on every page, "network nodes connected by lines" (overused template), mobile at full density.

**Rule: > ~50 elements → `<canvas>`, not DOM.** > ~5 000 → WebGL (three.js `Points` / instancing, see `threejs-*`).

**Recipe (2D canvas, DPR-aware, paused off-screen, reduced-motion aware):**

```html
<canvas class="dust" aria-hidden="true"></canvas>
```

```js
const c = document.querySelector(".dust"), ctx = c.getContext("2d");
const reduce = matchMedia("(prefers-reduced-motion: reduce)");
let W, H, dpr, parts = [], running = false;

function resize() {
  dpr = Math.min(devicePixelRatio || 1, 2);
  W = c.clientWidth; H = c.clientHeight;
  c.width = W * dpr; c.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const n = Math.round((W * H) / (innerWidth < 768 ? 24000 : 12000));    // density, not a fixed count
  parts = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H,
    r: Math.random() * 1.6 + 0.4, vx: (Math.random() - 0.5) * 0.15, vy: -Math.random() * 0.3 - 0.05,
    a: Math.random() * 0.5 + 0.2 }));
}
function draw() {
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = "#25C065";
  for (const p of parts) {
    p.x += p.vx; p.y += p.vy;
    if (p.y < -5) { p.y = H + 5; p.x = Math.random() * W; }
    ctx.globalAlpha = p.a; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.globalAlpha = 1;
}
function start() { if (!running && !reduce.matches) { running = true; gsap.ticker.add(draw); } }
function stop()  { running = false; gsap.ticker.remove(draw); }

resize(); draw();                                               // one static frame always (reduced-motion fallback)
new ResizeObserver(() => { resize(); draw(); }).observe(c);
new IntersectionObserver(([e]) => (e.isIntersecting ? start() : stop())).observe(c);
document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));
reduce.addEventListener("change", () => (reduce.matches ? stop() : start()));
```

Speed is per tick here; for frame-rate independence multiply velocities by `gsap.ticker.deltaRatio()`.

**Key values:** density 1 particle per 10–25k px², radius 0.4–2 px, alpha 0.2–0.7, drift 0.05–0.4 px/frame;
mobile half density. Cursor repulsion radius 80–120 px if used (pointer: fine only).
**Performance:** HIGH if careless. One canvas, one rAF loop (gsap.ticker), DPR capped at 2, no `shadowBlur` per
particle (pre-render a glow sprite instead), pause off-screen and on hidden tab. Avoid connecting lines (O(n²)).
**Accessibility:** `aria-hidden`; decorative. Reduced motion → single static frame (as above). Looping > 5 s next to
content → offer a pause toggle (WCAG 2.2.2) or keep it purely background, low contrast, and stopped off-screen.
No bright flicker (2.3.1).
**Video:** Remotion → deterministic `random(\`p-${i}\`)` for initial positions, position = start + velocity × frame;
HyperFrames → seeded PRNG, no `Math.random`, finite duration.

---

## Particle vortex

**Looks like:** the particles above stop drifting and start orbiting — a swirl pulled toward a centre, or spun
outward from it. Often anchored to the pointer.

**Use for:** one hero focal point (a logo at the eye of the swirl), a long "processing" state, brands whose story
is energy or flow.
**Avoid:** serious B2B and construction brands — a vortex reads as crypto/AI template faster than almost any
other effect on this list; behind body text; as a full-page background on mobile; two vortices on one page.

**Recipe — the same canvas loop as Particles, with polar motion.** Reuse the `resize` / `IntersectionObserver` /
`visibilitychange` / reduced-motion scaffolding above unchanged; only the per-particle update differs:

```js
function resizeVortex() {                              // replaces the particle factory in resize()
  const n = Math.round((W * H) / (innerWidth < 768 ? 20000 : 9000));
  const cx = W / 2, cy = H / 2;
  parts = Array.from({ length: n }, () => {
    const a = Math.random() * Math.PI * 2;
    const r = 40 + Math.random() * Math.hypot(cx, cy);
    return { a, r, r0: r, w: 0.9 + Math.random() * 0.5,    // w = per-particle speed scatter
             size: Math.random() * 1.4 + 0.4 };
  });
}

function drawVortex() {
  const cx = W / 2, cy = H / 2, maxR = Math.hypot(cx, cy);
  const dt = gsap.ticker.deltaRatio();                  // frame-rate independent
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = "#25C065";
  for (const p of parts) {
    p.a += (0.010 * p.w * (120 / (p.r + 120))) * dt;     // angular speed falls off with radius
    p.r -= 0.25 * dt;                                    // slow inward drift
    if (p.r < 12) { p.r = p.r0 = maxR; p.a = Math.random() * Math.PI * 2; }
    ctx.globalAlpha = Math.min(0.7, (p.r / maxR) * 0.8); // rim fades, centre is densest
    ctx.beginPath();
    ctx.arc(cx + Math.cos(p.a) * p.r, cy + Math.sin(p.a) * p.r, p.size, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}
```

The `120 / (r + 120)` falloff is what makes it read as a vortex rather than a rotating disc: a rigid rotation
(constant angular speed) looks like a spinning record, while differential rotation looks like fluid. Pointer-
anchored variant: lerp `cx, cy` toward the pointer with `gsap.quickTo` (see `pointer-and-physics.md`), never jump.

**Key values:** angular speed 0.006–0.015 rad/frame at the centre with a `1/(r+k)` falloff, inward drift
0.15–0.4 px/frame, 300–1500 particles on canvas, alpha scaled by radius, respawn at the outer radius.
**Performance:** same budget as Particles, plus two trig calls per particle per frame — fine to ~2 000 on
canvas. Above that keep cartesian velocities and apply one rotation matrix per frame, or move to WebGL
(`threejs-*`). Never add per-particle `shadowBlur`.
**Accessibility:** `aria-hidden`; decorative only. Reduced motion → draw one static frame (the scaffolding above
already does this). Continuous rotation over 5 s next to content needs a pause control (WCAG 2.2.2); keep
contrast low and stop it off-screen. A fast swirl at high contrast is a vestibular trigger — keep alpha ≤ 0.7.
**Video:** Remotion → angle is a pure function of `frame` (`a0 + frame * speed`), seeded `r0` and `a0` per index,
no `Math.random()` in the render.
