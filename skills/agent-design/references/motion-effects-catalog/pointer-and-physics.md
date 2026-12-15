# Pointer and physics

Cursor reveal, cursor repel, 3D hover tilt, click physics, spring physics. Easing tables and press/hover states:
`emil-design-eng`. React/Motion spring syntax: `motion-patterns`. Reduced-motion scaffolding and the cost table:
`a11y-and-performance.md`.

**The rule that governs this whole file:** every effect here is driven by a pointer, and a pointer is optional
equipment. Wrap each one in `@media (hover: hover) and (pointer: fine)` (or `mm.add("(pointer: fine)")`) and make
sure the page is complete without it — on touch and on keyboard the effect simply does not exist, so nothing it
reveals, moves or confirms may be the only route to that information.

**The shared performance rule:** never call `getBoundingClientRect()` inside a `pointermove` handler. Read
geometry once on `pointerenter` (or on resize) and cache it; reading it per move forces layout on every mouse
event and is the single most common cause of a "laggy" cursor effect.

---

## Cursor reveal

**Looks like:** a soft circular window follows the pointer and reveals a second layer underneath — render → photo,
day → night, clean → annotated.

**Use for:** before/after on one image (plan vs built), a detail layer over a hero, a deliberate easter egg.
Strong when the two layers are genuinely different information, weak when it just dims the same picture.
**Avoid:** putting text only in the hidden layer; using it on more than one section; large blur radii (expensive);
`background-attachment` tricks.

**Recipe — two stacked layers, top one clipped to a circle:**

```html
<div class="reveal">
  <img class="reveal__base" src="render.webp" alt="Architectural render of the building">
  <img class="reveal__top"  src="photo.webp"  alt="The same building as built" aria-hidden="true">
</div>
```

```css
.reveal { position: relative; overflow: hidden; aspect-ratio: 16/10; --x: 50%; --y: 50%; --r: 0px; }
.reveal img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
@media (hover: hover) and (pointer: fine) {
  .reveal__top { clip-path: circle(var(--r) at var(--x) var(--y)); }
}
@media (hover: none), (pointer: coarse) {
  .reveal__top { position: static; }        /* touch: show both, stacked - nothing is hidden */
  .reveal__top[aria-hidden] { aria-hidden: false; }   /* remove the attribute in JS instead, see below */
}
```

```js
mm.add("(pointer: fine)", () => {
  const box = document.querySelector(".reveal");
  const setX = gsap.quickTo(box, "--x", { duration: 0.3, ease: "power3.out" });
  const setY = gsap.quickTo(box, "--y", { duration: 0.3, ease: "power3.out" });
  let rect = box.getBoundingClientRect();                       // cached, not read per move
  const remeasure = () => (rect = box.getBoundingClientRect());
  addEventListener("resize", remeasure); addEventListener("scroll", remeasure, { passive: true });

  box.addEventListener("pointerenter", (e) => {
    remeasure();
    gsap.set(box, { "--x": e.clientX - rect.left, "--y": e.clientY - rect.top });
    gsap.to(box, { "--r": 170, duration: 0.4, ease: "power3.out" });
  });
  box.addEventListener("pointermove", (e) => { setX(e.clientX - rect.left); setY(e.clientY - rect.top); });
  box.addEventListener("pointerleave", () => gsap.to(box, { "--r": 0, duration: 0.35, ease: "power3.in" }));
  return () => { removeEventListener("resize", remeasure); removeEventListener("scroll", remeasure); };
});
```

On touch, drop `aria-hidden` from the top image in JS and let the two sit in normal flow (or ship a plain
comparison slider — `emil-design-eng` §clip-path has one).

**Key values:** radius 120–220 px; `quickTo` 0.25–0.4 s `power3.out` (the lag is what makes it feel liquid);
open/close 0.35–0.45 s; soften the edge with a second, slightly larger blurred copy rather than a `blur()` filter
on the whole layer.
**Performance:** `clip-path: circle()` is one of the cheap clip shapes (see the cost table) and animating a CSS
custom property that only feeds `clip-path` stays off the layout path. Animating `circle()` **radius** is cheaper
than animating a `polygon()`. Do not put `filter: blur()` on a full-bleed layer.
**Accessibility:** decorative enhancement only. Reduced motion → keep the reveal but remove the smoothing
(`duration: 0`), or show both images side by side. Keyboard users never get a pointer: if the hidden layer carries
meaning, add a visible toggle button that sets `--r` to its full value.
**Video:** Remotion → drive `--x/--y` from a scripted path (`interpolate` over a few keyframes), not from input;
a hand-animated sweep reads better than a simulated cursor.

---

## Cursor repel

**Looks like:** a field of small elements — dots, letters, thumbnails — pushes away from the pointer and springs
back when it leaves.

**Use for:** a dot-grid or logo-wall background with one interactive idea in it, a playful 404, a hero word that
scatters. One field per site.
**Avoid:** anything clickable (the effect moves the target out from under the click — a real hit-area bug), text
being read, mobile, and more than ~80 DOM nodes.

**Recipe — cached centres, one handler, per-item `quickTo`:**

```js
mm.add("(pointer: fine)", () => {
  const items = gsap.utils.toArray(".field__dot");
  const R = 150, STRENGTH = 42;
  let centres = [];
  const measure = () => (centres = items.map((el) => {           // cached on resize only
    const r = el.getBoundingClientRect();
    return { x: r.left + r.width / 2 + scrollX, y: r.top + r.height / 2 + scrollY };
  }));
  measure();
  addEventListener("resize", measure);

  const to = items.map((el) => ({
    x: gsap.quickTo(el, "x", { duration: 0.4, ease: "power3.out" }),
    y: gsap.quickTo(el, "y", { duration: 0.4, ease: "power3.out" }),
  }));

  const onMove = (e) => {
    const px = e.clientX + scrollX, py = e.clientY + scrollY;
    for (let i = 0; i < items.length; i++) {
      const dx = centres[i].x - px, dy = centres[i].y - py;
      const d = Math.hypot(dx, dy);
      if (d < R) {
        const f = (1 - d / R) * STRENGTH / (d || 1);
        to[i].x(dx * f); to[i].y(dy * f);
      } else { to[i].x(0); to[i].y(0); }
    }
  };
  addEventListener("pointermove", onMove, { passive: true });
  return () => { removeEventListener("pointermove", onMove); removeEventListener("resize", measure); };
});
```

Swap the return tween to `ease: "elastic.out(1, 0.45)"` for a bouncier settle — only on small decorative dots,
never on cards (rule 8 in `SKILL.md`).

**Key values:** radius 100–180 px, strength 20–60 px of travel, return 0.35–0.5 s `power3.out`, falloff linear
in `1 - d/R` (quadratic feels mushy). Over ~80 items move to `<canvas>` and reuse the particle loop in
`depth-and-particles.md`.
**Performance:** the whole cost is in the move handler — cached centres, `passive: true`, transform-only writes,
and `quickTo` (which reuses one tween per property instead of allocating a new one per event). No
`getBoundingClientRect` per move, no layout reads, no new tweens in the loop.
**Accessibility:** purely decorative, `aria-hidden` on a pure dot field. Reduced motion → the field is static.
Keyboard focus order must be unaffected; if the items are links, do not use this effect at all.
**Video:** not useful — there is no pointer. Use a scripted drift instead.

---

## 3D hover tilt

**Looks like:** a card leans toward the cursor on a perspective plane, usually with a small lift and a light
sweep across it.

**Use for:** project/product/team cards, a pricing table's featured plan, one grid per page.
**Avoid:** text-heavy cards (tilted body copy is hard to read), tilt above ~8°, nesting a tilt inside a parallax,
and touch devices.

**Recipe — perspective on the wrapper, rotation on the inner, rect cached on enter:**

```css
.tilt { perspective: 1000px; }
.tilt__in { transform-style: preserve-3d; will-change: auto; }
.tilt__in > * { transform: translateZ(0.01px); }   /* keeps children on the 3D plane, avoids text re-raster */
```

```js
mm.add("(pointer: fine)", () => {
  gsap.utils.toArray(".tilt").forEach((card) => {
    const inner = card.querySelector(".tilt__in");
    const rX = gsap.quickTo(inner, "rotationX", { duration: 0.4, ease: "power2.out" });
    const rY = gsap.quickTo(inner, "rotationY", { duration: 0.4, ease: "power2.out" });
    let rect;
    card.addEventListener("pointerenter", () => {
      rect = card.getBoundingClientRect();                       // once per hover, not per move
      gsap.to(inner, { scale: 1.02, duration: 0.4, ease: "power2.out" });
      inner.style.willChange = "transform";
    });
    card.addEventListener("pointermove", (e) => {
      const nx = (e.clientX - rect.left) / rect.width  * 2 - 1;  // -1 .. 1
      const ny = (e.clientY - rect.top)  / rect.height * 2 - 1;
      rY(nx * 6); rX(-ny * 6);                                   // max 6deg
    });
    card.addEventListener("pointerleave", () => {
      gsap.to(inner, { rotationX: 0, rotationY: 0, scale: 1, duration: 0.5, ease: "power2.out",
        onComplete: () => (inner.style.willChange = "auto") });
    });
  });
});
```

**Key values:** perspective 800–1200 px (smaller = more extreme), max tilt 4–8°, lift `scale 1.02` or
`translateZ 8–16px`, follow 0.3–0.45 s `power2.out`, reset 0.45–0.6 s. For a construction/B2B brand stay at 4°
and skip the glare.
**Performance:** transform only, one `quickTo` pair per card, `will-change` added on enter and removed on leave
(leaving it on every card in a grid costs memory per layer). Tilting text can re-rasterise it — the
`translateZ(0.01px)` on children keeps it crisp in most engines; check at 1× and 2× DPR.
**Accessibility:** reduced motion → no tilt; keep a flat hover affordance (border, shadow, background shift) so
the card still answers "is this interactive?". `:focus-visible` gets that same flat affordance, since keyboard
users get no tilt. Never let the tilt be the only hover feedback.
**Video:** Remotion → animate `rotateY` on a scripted arc with `perspective` on the parent; 3–6° reads as weight,
more reads as a toy.

---

## Click physics

**Looks like:** clicking throws something — chips fly out with real velocity and fall, a badge pops off and
tumbles, debris sprays from the click point.

Extends **Burst** (`entrances-and-feedback.md`): Burst is a decorative confetti pop at an element's centre;
click physics is anchored at the actual pointer coordinates and governed by gravity, so the spray has a direction
the user caused.

**Use for:** exactly one playful confirmation per site (sent, added, unlocked), or a hero easter egg.
**Avoid:** frequent actions, destructive actions (never make deleting fun), anything that covers UI the user needs
next, and any case where the burst is the *only* confirmation.

**Recipe A — GSAP Physics2DPlugin (right choice when particles never collide):**

```js
gsap.registerPlugin(Physics2DPlugin);

function clickBurst(e, host) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const rect = host.getBoundingClientRect();
  const frag = document.createDocumentFragment();
  const bits = Array.from({ length: 14 }, () => {
    const b = document.createElement("i");
    b.className = "bit";                                  // position:absolute; width:6px; aspect-ratio:1; background:currentColor
    b.style.left = `${e.clientX - rect.left}px`;
    b.style.top  = `${e.clientY - rect.top}px`;
    frag.appendChild(b);
    return b;
  });
  host.appendChild(frag);
  gsap.to(bits, {
    physics2D: { velocity: () => gsap.utils.random(260, 460), angle: () => gsap.utils.random(250, 290), gravity: 700 },
    rotation: () => gsap.utils.random(-220, 220),
    opacity: 0, duration: 1.1, ease: "none",
    onComplete: () => bits.forEach((b) => b.remove()),    // nothing is left in the DOM
  });
}
```

Guard re-entry: ignore a new click while a burst is in flight (`let busy` flag), or 40 rapid clicks build 560
nodes.

**Recipe B — a real 2D engine** (Matter.js, Rapier) only when objects must **collide, stack or rest** on each
other. That is a ~80–150 kB dependency and its own rAF loop: load it dynamically on first interaction
(`await import(...)`), never in the critical path, and destroy the world when the section scrolls away.

**Key values:** 8–20 fragments, initial velocity 250–500 px/s, launch angle in a 40° upward cone (250–290° in
GSAP's clockwise-from-east convention), gravity 500–900, life 0.8–1.4 s, fragment 4–8 px.
**Performance:** one tween for the whole batch (not one per fragment), absolute positioning inside a
`position: relative` host with `overflow: hidden` so nothing triggers page scroll, remove the nodes in
`onComplete`, and cap concurrent bursts at one.
**Accessibility:** `aria-hidden="true"` on the host; the real confirmation is text in an `aria-live="polite"`
region and a state change on the button. Reduced motion → skip the burst entirely (the early return above).
Nothing may flash more than 3×/s (WCAG 2.3.1).
**Video:** Remotion/HyperFrames → seeded PRNG per fragment index, position integrated from a fixed velocity and
gravity per frame; never `Math.random()`, or every render differs.

---

## Spring physics

**Looks like:** not one effect but a *timing model*: motion that settles like a mass on a spring. There is no
duration — stiffness, damping and mass decide how fast it arrives and how much it overshoots.

**Use it instead of a duration tween when the target can change mid-flight.** A duration-based tween
restarted on every pointer move stutters, because each new tween starts from zero velocity. A spring carries its
current velocity into the new target, so a retarget looks continuous. That is why pointer-following, drag,
dismissible sheets and anything gesture-driven should be springs — and why the four effects above all use
`gsap.quickTo`, which is the same idea (one reused tween) in GSAP's vocabulary.

**Use for:** custom cursors, drag and throw, drawers and sheets, FAB menus, any interruptible motion.
**Avoid:** scroll-scrubbed motion (must be linear and deterministic — `ease: "none"`), brand moments with an
agreed duration, long distances (a spring over 800 px reads floaty), and anything a designer needs to time
against audio or video frames.

**Recipe A — React / Motion:**

```jsx
<motion.div animate={{ y: open ? 0 : 320 }}
  transition={{ type: "spring", stiffness: 260, damping: 26, mass: 1 }} />
```

**Recipe B — GSAP, pointer-following (no duration semantics, interruption-safe):**

```js
const xTo = gsap.quickTo(".cursor", "x", { duration: 0.35, ease: "power3.out" });
const yTo = gsap.quickTo(".cursor", "y", { duration: 0.35, ease: "power3.out" });
addEventListener("pointermove", (e) => { xTo(e.clientX); yTo(e.clientY); }, { passive: true });
```

For a true spring curve on a one-shot, use `CustomWiggle`/`elastic.out(1, 0.4)`, or generate a CSS
`linear()` easing from spring parameters and keep it in CSS (see `entrances-and-feedback.md` §Overshoot).
For throw/flick with momentum, `InertiaPlugin` (`inertia: { x: { velocity: ... } }`) is the physical fit.

**Recipe C — CSS only, approximated:**

```css
.sheet { transition: transform 420ms linear(0, 0.32 7%, 0.78 17%, 1.04 26%, 1.01 40%, 1); }
```

`linear()` encodes the whole settle curve as sampled points; generate it from the same stiffness/damping you
would give a JS spring, so CSS and JS motion on one site match.

**Key values (UI defaults):** stiffness 200–300, damping 22–30, mass 1 → quick with almost no overshoot. Damping
10–14 is visibly bouncy: small playful elements only. Damping ≥ 2·√(stiffness·mass) is critically damped (no
overshoot at all) — that is the safe default for sheets and menus. Remotion:
`spring({ frame, fps, config: { damping: 26, stiffness: 220 } })`, `overshootClamping: true` to forbid overshoot.
**Performance:** a spring runs every frame until it reaches rest, so it can outlive a tween of the same visible
length. Let the library decide rest (all of them have a threshold); do not spring dozens of elements at once;
never spring a layout property.
**Accessibility:** reduced motion → jump to the final state or use a 120–150 ms linear fade; large overshoot is a
vestibular trigger (WCAG 2.3.3). Overshoot on a sheet that covers content can also look like a double-tap bug —
clamp it on anything full-width.
**Video:** springs are frame-deterministic in Remotion (`spring()` is a pure function of `frame`), so they are safe
there, unlike anything input-driven in this file.
