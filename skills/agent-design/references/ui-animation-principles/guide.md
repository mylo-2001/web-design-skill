# UI Animation Principles

Ten of Disney's principles (Thomas & Johnston, *The Illusion of Life*, 1981), reinterpreted for interfaces. The film versions exist to sell life and weight; in UI every one of them must also serve **feedback, orientation or state**. If a principle adds only spectacle to a frequent action, drop it.

**Related skills — read instead of duplicating here:**
- `emil-design-eng` — should-this-animate framework, easing decision tree, button `scale(0.97)`, origin-aware popovers, clip-path, Sonner/toast details, stagger.
- `apple-design` — springs (damping/response), interruptibility, velocity handoff, momentum projection, rubber-banding, materials and depth.
- `motion-foundations` — `motionTokens`/`springs` maps, `useReducedMotion`, SSR safety for `motion/react`. In a project that has tokens, use them instead of the raw values below.

All numbers here are **common starting points, not law**. Tune by eye, in slow motion, on a real device.

## Shared tokens used below

```css
:root {
  --ease-out:    cubic-bezier(0.23, 1, 0.32, 1);    /* enter, respond */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);   /* on-screen move */
  --ease-in:     cubic-bezier(0.55, 0, 1, 0.45);    /* exit only, short */
  --ease-back:   cubic-bezier(0.34, 1.56, 0.64, 1); /* overshoot ~10% */
}
```
Springs (Motion `stiffness/damping`, mass 1): crisp `500/35`, default `300/30`, soft `170/26`, playful `400/15`. Apple-style equivalent: `{ bounce: 0, duration: 0.35 }` default, `bounce: 0.15–0.25` only after a flick (see `apple-design`).

---

## 1. Squash & stretch
**Definition:** deformation shows mass, speed and flexibility while volume stays constant.
**In UI:** press compresses a button (`scale` 0.96–0.98); a pill/toggle knob stretches along its travel (`scaleX` 1.1–1.2, `scaleY` 0.9) mid-move; a fast-dragged card stretches slightly along its velocity; a "like" heart squashes on land.
**Values:** press `scale(0.97)` 100–160ms `--ease-out`, release 200ms spring `300/20`. Stretch ≤ 1.2 on the motion axis with inverse ≤ 0.92 on the other axis (keep area ≈ 1). For a small travelling knob (toggle, slider thumb, segmented-control indicator) **1.12 is the default** — it is the smallest stretch that reads as speed at knob size; 1.18–1.2 is for a large element crossing a long distance, and on a knob it reads as a rubber bug.
```css
.toggle-knob { transition: transform 220ms var(--ease-in-out); }
.toggle:active .toggle-knob { transform: scaleX(1.18) scaleY(0.92); }
```
```js
gsap.timeline()
  .to(knob, { x: 20, scaleX: 1.18, scaleY: 0.92, duration: 0.12, ease: "power2.in" })
  .to(knob, { scaleX: 1, scaleY: 1, duration: 0.25, ease: "elastic.out(1, 0.5)" });
```
**Don't:** on text, icons with fine detail, data (charts, numbers), images of people, or anything rigid by metaphor (cards in a table). Non-uniform scale blurs text rasterisation.
**Reduced motion:** no deformation; replace with a colour/opacity state change (e.g. pressed background darkens 8%).

## 2. Anticipation (wind-up)
**Definition:** a small opposite movement before the main action prepares the eye.
**In UI:** a FAB dips (`scale(0.94)` or `translateY(2px)`) before launching a sheet; a "send" icon pulls back 2–4px before flying out; a card lifts on pointer-down before drag starts; a pull-to-refresh arrow rotates toward the threshold.
**Values:** wind-up 60–120ms, ≤ 15% of total duration, amplitude 2–4px or scale 0.94–0.97. Easing `power2.in` for the wind-up, `--ease-out` for the action.
```js
gsap.timeline()
  .to(icon, { x: -3, duration: 0.08, ease: "power2.in" })
  .to(icon, { x: 40, opacity: 0, duration: 0.22, ease: "power3.out" });
```
CSS-only: `cubic-bezier(0.6, -0.28, 0.735, 0.045)` (back-in) bakes anticipation into one transition — use only on exits.
**Don't:** before the response to a click/keypress that must feel instant (menu open, tab switch, keyboard shortcuts). Anticipation adds latency; on pointer-down it is fine because it *is* the response.
**Reduced motion:** skip the wind-up; run the action as an opacity fade ≤ 200ms.

## 3. Staging
**Definition:** present one idea at a time so the viewer cannot miss it.
**In UI:** a modal dims the page (scrim `rgba(0,0,0,.4–.6)`) and pushes it back (`scale(0.98)`); one hero element animates while siblings hold still; onboarding spotlights one control; only the changed row in a table highlights.
**Values:** scrim fade 150–200ms; foreground enters 200–300ms after or with the scrim; never more than one primary motion at a time — secondary elements ≤ 50% amplitude or static.
```css
.scrim  { opacity: 0; transition: opacity 180ms ease; }
.modal  { opacity: 0; transform: scale(0.96); transition: opacity 220ms var(--ease-out), transform 260ms var(--ease-out); }
[data-open] .scrim { opacity: 1; }
[data-open] .modal { opacity: 1; transform: none; }
```
**Don't:** stage for non-blocking info (toast, inline save) — no scrim, no background push; it would interrupt flow. Don't animate several regions at once on page load "to show everything".
**Reduced motion:** keep the scrim and opacity; remove the background scale and foreground translate.

## 4. Slow in & slow out (easing)
**Definition:** objects accelerate and decelerate; linear motion looks mechanical.
**In UI:** enter = ease-out (fast start = instant feedback); exit = ease-in or faster ease-out; on-screen move = ease-in-out; progress/marquee = linear. Full decision tree in `emil-design-eng`.
**Values:** see tokens. Exits ~20–30% shorter than entrances (enter 250ms → exit 180ms). Material 3 reference curves: emphasized-decelerate `cubic-bezier(0.05, 0.7, 0.1, 1)`, standard `cubic-bezier(0.2, 0, 0, 1)`.
```js
gsap.to(panel, { x: 0, duration: 0.35, ease: "power3.out" });   // enter
gsap.to(panel, { x: "100%", duration: 0.25, ease: "power2.in" }); // exit
```
**Don't:** use ease-in on an entrance or a response; use default `ease`/`linear` on spatial moves; use easing on scroll-linked motion (scrub must be 1:1, `ease: "none"`).
**Reduced motion:** easing is irrelevant to an opacity fade; use `ease` 150–200ms.

## 5. Moving in arcs
**Definition:** natural motion follows curved paths, not straight lines.
**In UI:** an item added to cart flies on a curve to the cart icon; a FAB morphing into a sheet travels on a slight arc (Material "arc motion"); a dismissed card rotates 5–15° as it leaves along its swipe vector; a dragged list item tilts 2–3°.
**Values:** split X and Y with different easings (X `power1.out`, Y `power2.in`) — that produces the arc without a path plugin. Rotation on throw ≤ 15°.
```css
.fly { animation: fly-x 500ms cubic-bezier(.2,.6,.4,1) forwards, fly-y 500ms cubic-bezier(.6,0,.8,.4) forwards; }
@keyframes fly-x { to { translate: var(--dx) 0; } }   /* individual transform props compose */
@keyframes fly-y { to { transform: translateY(var(--dy)) scale(.4); } }
```
```js
gsap.to(dot, { x: dx, duration: 0.5, ease: "power1.out" });
gsap.to(dot, { y: dy, scale: 0.4, duration: 0.5, ease: "power2.in" });
```
**Don't:** for menus, tooltips, dropdowns, modals (they should move on one axis from their origin); in dense productivity UI where arcs read as wobble.
**Reduced motion:** no travel; fade the source, pulse the destination badge (opacity/colour only).

## 6. Secondary action
**Definition:** smaller motions that support, never compete with, the main action.
**In UI:** a toast's icon draws its checkmark after the toast lands; list items stagger behind the container (30ms per row - values owned by `emil-design-eng`); a badge count ticks after the cart arrival; a drawer's contents fade in 50ms after the drawer settles.
**Values:** start 40–120ms after the primary motion, amplitude ≤ 50% of it, total added time ≤ 150ms. Stagger detail in `emil-design-eng`.
```js
gsap.timeline()
  .from(toast, { y: 16, opacity: 0, duration: 0.3, ease: "power3.out" })
  .from(checkPath, { drawSVG: 0, duration: 0.25, ease: "power2.out" }, "-=0.1"); // DrawSVGPlugin
```
**List reorder:** the moved item is primary (lifted: `scale(1.02)`, `--shadow-3`, follows the pointer 1:1); neighbours sliding into the gap are secondary — FLIP them over 150–200ms `--ease-out` (GSAP `Flip.from(state, { duration: 0.18, ease: "power2.out" })`). On drop, settle the item with spring `300/30`, no bounce.
**Don't:** let secondary motion delay interactivity (content must be clickable when the primary settles); stack more than one secondary layer.
**Reduced motion:** drop it entirely; show the final state.

## 7. Snappy timing
**Definition:** the number of frames sets weight and mood; for UI, faster is almost always better.
**In UI:** press feedback 100–160ms; dropdown 150–250ms (owner `emil-design-eng`); modal 200–300ms; exits shorter; repeated actions (keyboard, command palette) not animated at all.
**Values:** see Timing table. Distance scales duration: +~30ms per 100px of travel, capped ~500ms. Large surfaces (full-screen) may take 400–500ms.
```css
.menu { transition: opacity 150ms ease, transform 180ms var(--ease-out); }
.menu[data-closing] { transition-duration: 120ms; }
```
**Don't:** slow things down to make them "noticed"; make duration identical for a 20px chip and a 900px sheet.
**Reduced motion:** ≤ 200ms opacity; for some users instant (0ms) is preferable — honour `prefers-reduced-motion` with fades, not with longer timings.

## 8. Exaggerated feedback (exaggeration)
**Definition:** push the motion beyond realism so the meaning reads at a glance.
**In UI:** error shake on a rejected password (horizontal, decaying); a success pop (`scale` 1 → 1.04–1.08 → 1); a like-heart burst; an invalid drop target bounces the item back with overshoot.
**Values:** shake 300–400ms, 3–4 cycles, amplitude 6–10px decaying (10, -8, 6, -4, 0); pop 250–350ms with `--ease-back` or spring `400/15`; scale ceiling 1.08 for controls, 1.2 for icons/badges.
```css
@keyframes shake { 0%,100%{transform:none} 20%{transform:translateX(-10px)} 40%{transform:translateX(8px)}
  60%{transform:translateX(-6px)} 80%{transform:translateX(4px)} }
.field[aria-invalid="true"] { animation: shake 360ms cubic-bezier(.36,.07,.19,.97); }
```
```js
gsap.fromTo(heart, { scale: 0.8 }, { scale: 1, duration: 0.45, ease: "elastic.out(1, 0.4)" });
```
**Don't:** in enterprise dashboards, finance, medical or admin tools (use colour + icon + message instead); on every validation error in a long form (shake the submit summary once, not each field); as the *only* error signal — shake is invisible to screen readers and to users who looked away. Always pair with text and `aria-live`/`aria-invalid`.
**Reduced motion:** no shake or overshoot; flash border colour + icon + message.

## 9. Solid drawing (3D, depth, perspective, consistent light & volume)
**Definition:** forms have believable volume, perspective and a single light source.
**In UI:** elevation ladder where higher = larger, softer, more offset shadow; one light direction (top) for all shadows and highlights; cards lifting on hover gain shadow *and* move up; 3D flips use a real `perspective`; overlapping layers respect z-order during motion.
**Values:** `perspective: 800–1200px` on the parent (smaller = more distortion); tilt ≤ 8–10°; hover lift `translateY(-2px to -4px)` + shadow step up; shadows always offset down (`0 Npx 2Npx`), never mixed directions.
```css
:root {
  --shadow-1: 0 1px 2px rgb(0 0 0 / .08), 0 1px 1px rgb(0 0 0 / .04);
  --shadow-2: 0 4px 8px rgb(0 0 0 / .10), 0 2px 4px rgb(0 0 0 / .06);
  --shadow-3: 0 12px 24px rgb(0 0 0 / .14), 0 4px 8px rgb(0 0 0 / .08);
}
.stage { perspective: 1000px; }
.card { box-shadow: var(--shadow-1); transition: transform 200ms var(--ease-out), box-shadow 200ms var(--ease-out); }
@media (hover:hover) and (pointer:fine) { .card:hover { transform: translateY(-3px); box-shadow: var(--shadow-2); } }
.flip { transform-style: preserve-3d; transition: transform 500ms var(--ease-in-out); }
.flip > .back { transform: rotateY(180deg); backface-visibility: hidden; }
```
For a cheaper hover, put the next shadow on a pseudo-element and animate its `opacity` instead of `box-shadow`. Materials/translucency: `apple-design` §12. Real 3D scenes: the `threejs-*` skills.
**Don't:** mix flat and skeuomorphic depth in one view; tilt text-heavy cards (legibility); large `rotateX/Y` parallax on scroll; shadows that contradict each other.
**Reduced motion:** keep static elevation; remove tilt, flip (swap faces with a cross-fade) and parallax.

## 10. Overall appeal
**Definition:** the sum — motion that has personality, clarity and coherence the user enjoys.
**In UI:** one motion language per product (same curves, same duration scale, same direction rules); personality matches brand (playful consumer app: springs with bounce; bank: crisp critically-damped); enter and exit along the same path; nothing jitters, flashes or jumps layout.
**Values:** ≤ 3 easing curves and ≤ 5 durations per product; bounce 0 by default, 0.1–0.25 only where gestures carry momentum.
**Don't:** chase delight on frequent actions; copy a showcase site's motion into a utilitarian tool.
**Reduced motion:** appeal must survive with fades only — if the UI feels broken without motion, the motion was carrying information that must also exist statically.

---

## Global reduced-motion fallback

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 1ms !important; animation-iteration-count: 1 !important;
    transition-duration: 1ms !important; scroll-behavior: auto !important;
  }
  .fade-ok { transition: opacity 180ms ease !important; } /* opt back in to opacity */
}
```
```js
const mm = gsap.matchMedia();
mm.add({ full: "(prefers-reduced-motion: no-preference)", reduced: "(prefers-reduced-motion: reduce)" }, (ctx) => {
  const { reduced } = ctx.conditions;
  gsap.from(".card", { opacity: 0, y: reduced ? 0 : 16, duration: reduced ? 0.2 : 0.4, stagger: reduced ? 0 : 0.05 });
});
```
Reduced means **fewer and gentler, not none**: keep opacity/colour that explains state; remove translate, scale, rotate, parallax, overshoot, shake, autoplay loops. WCAG 2.2 SC 2.3.3 (AAA) covers motion from interactions; SC 2.2.2 (A) requires pause/stop for auto-moving content > 5s.

## Timing table (common guidance, not law)

| Category | Examples | Duration | Easing |
| --- | --- | --- | --- |
| Instant feedback | focus ring, checkbox tick | 0–100ms | ease-out |
| Press | button pressed state | 100–160ms | ease-out |
| Micro | hover, tooltip, icon swap, toggle | 100–200ms | ease-out / ease |
| Small | dropdown, popover, chip | 150–250ms | ease-out |
| Medium/large | modal, drawer, sheet, card expand, toast enter (Sonner 400ms) | 300–500ms | ease-out / spring |
| Page / route | full-view transition, shared element | 400–700ms | ease-in-out |
| Exit | any of the above | ~70–80% of enter | ease-in / ease-out |
| Stagger step | list items | 30ms rows (up to 80ms for a few large items), cap total ≤ 300ms; owner `emil-design-eng` | — |
| Shake / pop | error, success | 300–400ms | custom / back |

Under ~100ms reads as instantaneous; motion over ~500ms on a frequent action reads as lag. Doherty threshold (400ms system response) is covered in `ux-laws`.

## Review checklist

- [ ] Every animation has a stated purpose (feedback / orientation / state); none on keyboard-driven or 100+/day actions.
- [ ] Press feedback on pointer-down, 100–160ms, scale 0.96–0.98.
- [ ] Entrances ease-out, exits shorter, on-screen moves ease-in-out, scrub linear.
- [ ] Durations fit the timing table and scale with distance/size.
- [ ] Only `transform`/`opacity` (and cheap `filter`) animate; no layout properties.
- [ ] One primary motion at a time (staging); secondary ≤ 50% amplitude, ≤ 150ms added.
- [ ] Squash/stretch and exaggeration absent from text, data and enterprise contexts.
- [ ] Error shake paired with text + `aria-invalid`/live region.
- [ ] Single light direction; shadow ladder consistent; perspective set on parent.
- [ ] Interruptible: rapid re-trigger retargets (transitions/springs), no input lockout.
- [ ] `prefers-reduced-motion` tested: fades only, no layout jump, no lost information.
- [ ] Hover effects gated by `(hover: hover) and (pointer: fine)`.
- [ ] Reviewed in slow motion (DevTools Animations at 10–25%) and on a real device.
- [ ] Project tokens used where they exist (`motion-foundations`); ≤ 3 curves product-wide.
