# Entrances and feedback

Pop-in, overshoot, burst, impact shake, light sweep. Press/hover scale values and "never from scale(0)" are in
`emil-design-eng`; anticipation/squash principles in `ui-animation-principles`. Shared `mm` setup: SKILL.md.

---

## Pop-in

**Looks like:** an element scales up from slightly small and fades in, landing crisply in place.

**Use for:** icons, badges, chips, card grids entering, a success tick, map pins.
**Avoid:** large sections or full-bleed images (feels toy-like); frequently toggled UI (use a plain fade).

**Recipe — CSS (no JS, modern browsers):**

```css
.pop { transition: opacity .35s cubic-bezier(.23,1,.32,1), transform .35s cubic-bezier(.34,1.3,.64,1);
  @starting-style { opacity: 0; transform: scale(.85); } }
```

**Recipe — GSAP on scroll (batched):**

```js
ScrollTrigger.batch(".card", { start: "top 85%", once: true,
  onEnter: (els) => gsap.from(els, { autoAlpha: 0, scale: 0.88, y: 16, duration: 0.5,
    ease: "back.out(1.4)", stagger: 0.07, overwrite: true }) });
```

**Key values:** start scale 0.85–0.95 (never 0), 0.3–0.5 s, `back.out(1.2–1.7)` (1.7 = playful, 1.2 = corporate),
stagger 0.05–0.08.
**Performance:** transform + opacity only; cheap. `autoAlpha` also toggles `visibility` (no hidden clicks).
**Accessibility:** reduced motion → `autoAlpha` 0→1 over 0.2 s, no scale. Content must be visible without JS: set the
hidden start state from JS (`gsap.from`), not in CSS.
**Video:** Remotion → `spring({ frame, fps, config: { damping: 12, stiffness: 180 } })` mapped to scale 0.85→1.

---

## Overshoot

**Looks like:** motion passes its target slightly and settles back — gives weight and snap.

**Use for:** the landing of pop-ins, toggles, drawer/menu open, a number badge updating, a nav underline moving.
**Avoid:** big moves (> ~200 px) — the overshoot distance scales with travel and looks sloppy; text blocks; anything
that must feel precise and heavy (for construction: keep it ≤ `back.out(1.4)`; no elastic on large elements).

**Recipe:**

```js
gsap.to(".menu-indicator", { x: target, duration: 0.45, ease: "back.out(1.4)" });   // single overshoot
gsap.from(".icon-check", { scale: 0.6, duration: 0.8, ease: "elastic.out(1, 0.4)" }); // springy, small icons only
```

CSS equivalent of `back.out`: `cubic-bezier(.34, 1.56, .64, 1)` (≈ `back.out(1.7)`), softer `cubic-bezier(.34,1.3,.64,1)`.
CSS `linear()` can encode a spring if you need elastic without JS (generate it with a spring-to-linear tool).

**Key values:** `back.out(s)`: s = 1.2 subtle, 1.7 default, 2.5 cartoon. `elastic.out(amplitude, period)`: (1, 0.4)
lively, (1, 0.75) gentle. Durations 0.35–0.6 s (back), 0.7–1.2 s (elastic).
**Performance:** none beyond the base tween.
**Accessibility:** reduced motion → `ease: "power2.out"` (no overshoot) or a fade. Overshoot is motion, so remove it.
**Video:** Remotion → `spring()` with `damping` 8–12 overshoots; raise `damping` ≥ 20 (or `overshootClamping: true`) for none.

---

## Burst

**Looks like:** small shapes or lines radiate outward from a point and fade — a confetti/spark pop.

**Use for:** a rare success moment (form sent, quote requested), a like/save. Lines-only burst (8 short strokes) is
the most restrained version.
**Avoid:** page load, repeated actions, serious brands' main flows. For construction: a tiny green line burst on the
"Το μήνυμα στάλθηκε" tick is the ceiling.

**Recipe (8 DOM rays, GSAP; switch to canvas above ~50 particles):**

```js
function burst(x, y, n = 8) {
  const frag = document.createDocumentFragment(), rays = [];
  for (let i = 0; i < n; i++) {
    const r = document.createElement("i");
    r.className = "ray"; r.style.cssText = `left:${x}px;top:${y}px`;
    frag.appendChild(r); rays.push(r);
  }
  document.body.appendChild(frag);
  gsap.set(rays, { rotation: (i) => (360 / n) * i });   // function values: per-element angle, set before moving
  gsap.to(rays, {
    x: (i) => Math.cos((2 * Math.PI * i) / n) * 48,
    y: (i) => Math.sin((2 * Math.PI * i) / n) * 48,
    scaleX: 0, autoAlpha: 0, duration: 0.6, ease: "power3.out",
    onComplete: () => rays.forEach((r) => r.remove()) });
}
```

```css
.ray { position: fixed; width: 14px; height: 2px; background: #25C065; border-radius: 2px;
  transform-origin: 0 50%; pointer-events: none; }
```

Physics variant (gravity fall): `Physics2DPlugin` — `physics2D: { velocity: gsap.utils.random(200, 400), angle: gsap.utils.random(0, 360), gravity: 500 }`.

**Key values:** 6–12 elements, 0.5–0.8 s, `power3.out`/`expo.out`, travel 30–80 px.
**Performance:** DOM fine ≤ ~50 nodes; beyond that use one `<canvas>` (see particles). Remove nodes on complete.
**Accessibility:** reduced motion → no burst; show the static success icon + text. Decorative: `aria-hidden`. Status
text must be announced separately (`role="status"`).
**Video:** Remotion → map index to angle, `interpolate(frame, [0, 18], [0, 48])` radius; HyperFrames → seeded random.

---

## Impact shake

**Looks like:** the element (or screen) jolts side to side a few times and settles, like a hit.

**Use for:** invalid form submit / wrong code (on the field, not the page), a "heavy" landing in a game-like section.
**Avoid:** whole-page/screen shake on websites (nausea), success states, repeated errors (shake once, then just show
the message). Construction site: field-level error shake only.

**Recipe — CSS:**

```css
@keyframes shake { 10%,90% { transform: translateX(-1px) } 20%,80% { transform: translateX(3px) }
  30%,50%,70% { transform: translateX(-6px) } 40%,60% { transform: translateX(6px) } }
.field[aria-invalid="true"] { animation: shake .4s cubic-bezier(.36,.07,.19,.97) both; }
```

**Recipe — GSAP CustomWiggle (decaying, tunable):**

```js
gsap.registerPlugin(CustomEase, CustomWiggle);           // CustomWiggle requires CustomEase
CustomWiggle.create("shake", { wiggles: 6, type: "easeOut" });
gsap.fromTo(field, { x: 0 }, { x: 8, duration: 0.4, ease: "shake" });
```

**Key values:** 0.3–0.5 s, 4–6 oscillations, amplitude 4–8 px, decaying (`type: "easeOut"`). Horizontal = "no".
**Performance:** transform only.
**Accessibility:** never the only error signal — pair with text + `aria-invalid` + `aria-describedby`. WCAG 2.3.1: a
shake paired with a red flash must stay under 3 flashes/s. Reduced motion → no shake; red border + message only.
**Video:** Remotion → `Math.sin(frame * 2.2) * 8 * Math.exp(-frame / 6)` as `translateX`.

---

## Light sweep

**Looks like:** a soft diagonal band of light glides across a surface once — a sheen on metal/glass or a CTA.

**Use for:** primary CTA on hover, logo on load, a "steel/glass" texture moment, skeleton loaders (shimmer).
**Avoid:** looping on many elements at once (reads as cheap "shiny"), text that must be read during the sweep.
Construction fit: good on one CTA or the logo, once.

**Recipe — CSS (transform-only pseudo-element, no background-position repaint):**

```css
.sweep { position: relative; overflow: hidden; isolation: isolate; }
.sweep::after { content: ""; position: absolute; inset: -20% auto -20% -60%; width: 40%;
  background: linear-gradient(100deg, transparent, rgb(255 255 255 / .28), transparent);
  transform: translateX(0) skewX(-20deg); pointer-events: none; }
@media (hover: hover) and (prefers-reduced-motion: no-preference) {
  .sweep:hover::after { transform: translateX(450%) skewX(-20deg); transition: transform .9s cubic-bezier(.23,1,.32,1); }
}
```

On dark theme with green accent: use `rgb(37 192 101 / .25)` for a branded sheen, or white at .15–.3.
Text-only sweep: `background: linear-gradient(...) text; -webkit-background-clip: text; color: transparent` and animate
`background-position` (repaints, fine for one headline).

**Key values:** 0.7–1.2 s, ease-out, band 30–40 % width, angle 15–25°, opacity .15–.3; loader shimmer 1.2–1.6 s linear.
**Performance:** translate on a pseudo-element = compositor only. `background-position` animation repaints each frame:
avoid on large areas. Skeleton shimmer: one gradient on the container, not per row.
**Accessibility:** decorative. A looping shimmer (loader) is fine while loading; stop when content arrives. Reduced
motion: no sweep (static gradient border or none); loader → static placeholder or slow opacity pulse.
**Video:** Remotion → gradient `translateX` via `interpolate(frame, [0, 30], [-60, 160])` %, inside `overflow: hidden`.
