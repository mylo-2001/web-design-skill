# Motion effects catalog

A picker and recipe book for 29 named effects. Framework-free first (static HTML + CSS + vanilla JS + GSAP 3,
ScrollTrigger, Lenis), React variant only where it changes something. Recipes live in `references/`; this file
is the index and the rules for choosing and combining.

**Not repeated here (read those skills instead):**
- ScrollTrigger config, scrub, pin, batch, refresh → `gsap-scrolltrigger`
- Easing decision tree, durations for UI, press/hover states, clip-path basics → `emil-design-eng`
- React/Motion modal, toast, stagger, `layoutId` patterns → `motion-patterns` (and `motion-advanced`)
- Disney principles in UI (anticipation, squash & stretch, arcs, timing tables) → `ui-animation-principles`
- Whole visual styles (claymation, pixel art, comic...) → `animation-styles`
- Tween/timeline/plugin API detail → `gsap-core`, `gsap-timeline`, `gsap-plugins`, `gsap-performance`

## Selection table

Purpose: A = attention, T = transition, F = feedback, S = storytelling, D = data.
Cost = CPU/GPU + implementation. Cheap-risk = how easily it reads as template/gimmick.

| Effect | Purpose | Cost | Cheap-risk | Construction-brand fit | Reference |
|---|---|---|---|---|---|
| Kinetic typography | A, S | med | med | good (hero headline, once) | text-and-numbers |
| Typewriter | A, S | low | high | weak (use for a single tagline at most) | text-and-numbers |
| Count-up | D | low | low | strong (years, m², projects) | text-and-numbers |
| Rolling numbers | D, F | low | low | strong (live totals, KPIs on refresh) | text-and-numbers |
| Glitch | A | med | very high | poor (tech/gaming only) | text-and-numbers |
| Pop-in | F, A | low | med | good (badges, icons, cards) | entrances-and-feedback |
| Overshoot | F | low | med | good if subtle (back.out ≤1.4) | entrances-and-feedback |
| Burst | F | med | high | weak (form success only) | entrances-and-feedback |
| Impact shake | F | low | high | weak (form error only) | entrances-and-feedback |
| Light sweep | A | low | med | good (CTA, logo, steel sheen) | entrances-and-feedback |
| Zoom through | T, S | high | med | good (hero → project, blueprint → photo) | transitions |
| Mask / clip-path reveal | T | med | low | strong (image reveals, page change) | transitions |
| Shape transition | T | med | med | ok (angled/diagonal wipe = "cut") | transitions |
| Liquid transition | T | high | high | poor (water/organic brands) | transitions |
| Flip (FLIP / card) | T, F | med | low | strong (project filters; card flip for before/after) | transitions |
| Line draw | S, A | low | low | strong (blueprint lines, logo, timeline) | svg-and-paths |
| Shape morph | S, T | med | med | ok (icon state, plan → building) | svg-and-paths |
| Liquid motion (goo) | A | high | high | poor | svg-and-paths |
| Motion trail | S, A | med | high | weak (route/path on a map at most) | svg-and-paths |
| Parallax | S | low–med | med | good (layered site photos, subtle) | depth-and-particles |
| Particles | A | high | high | weak (dust/sparks hero, canvas, sparse) | depth-and-particles |
| Particle vortex | A | high | very high | poor (reads crypto/AI; energy brands only) | depth-and-particles |
| Cursor reveal | A, S | low–med | med | good (render vs built, one section only) | pointer-and-physics |
| Cursor repel | A | med | high | weak (a dot-field background at most) | pointer-and-physics |
| 3D hover tilt | F | low | high | ok at ≤6° on project cards, no glare | pointer-and-physics |
| Click physics | F | med | very high | weak (one playful confirmation only) | pointer-and-physics |
| Spring physics (timing model) | F, T | low | low | strong (sheets, drags, anything interruptible) | pointer-and-physics |
| Image sequence | S | very high | med | strong (build progress, machine, turntable) | scroll-sequences |
| 3D product flip | S, T | med–high | med | ok (an element with real, distinct sides) | scroll-sequences |

Default kit for a serious B2B/construction site: **mask reveal, line draw, count-up, FLIP filters, subtle
parallax, light sweep on one CTA, kinetic headline once.** Everything else needs a reason.

## References — read when ...

- `references/motion-effects-catalog/text-and-numbers.md` — read when animating headlines, letters, words, counters, a live value that changes, typed text or a glitch. Covers: kinetic typography, typewriter, count-up, rolling numbers, glitch.
- `references/motion-effects-catalog/entrances-and-feedback.md` — read when an element appears, confirms an action, or needs a highlight.
  Covers: pop-in, overshoot, burst, impact shake, light sweep.
- `references/motion-effects-catalog/transitions.md` — read when going from one state, image, section or page to another, or reordering a
  grid. Covers: zoom through, mask transition, shape transition, liquid transition, flip (FLIP + card flip).
- `references/motion-effects-catalog/svg-and-paths.md` — read when the effect lives in SVG: drawing strokes, morphing shapes, gooey blobs,
  trails along a path. Covers: line draw, shape morph, liquid motion, motion trail.
- `references/motion-effects-catalog/depth-and-particles.md` — read for layered scroll depth or many small moving things.
  Covers: parallax, particles, particle vortex.
- `references/motion-effects-catalog/pointer-and-physics.md` — read when the pointer drives the motion (cursor reveal, cursor repel, 3D hover
  tilt), when a click should throw something (click physics), or when motion must survive being interrupted
  (spring physics — the right model for drags, sheets, custom cursors and every gesture).
- `references/motion-effects-catalog/scroll-sequences.md` — read when scroll plays real photo frames (image sequence) or an object must
  show more than two sides (3D product flip). Both are expensive and hijack scroll: one per site.
- `references/motion-effects-catalog/a11y-and-performance.md` — read before shipping any of the above: shared reduced-motion setup,
  WCAG 2.3.1 / 2.2.2 rules, cost table (clip-path vs mask vs filter), Lenis + ScrollTrigger wiring, test checklist.

## Combining effects (rules)

1. **One hero effect per viewport.** If the headline is kinetic, the background is not also parallaxing particles.
   Supporting motion is plain fade/translate.
2. **One easing family per site.** Pick an expo/power family (e.g. `power3.out` entrances, `power2.inOut` on-screen
   moves) and use `back.out` / `elastic.out` only for small feedback elements. Never mix bouncy and crisp in one section.
3. **Max ~2 simultaneous motions** in the user's focus area. Stagger them instead: 0.1–0.3 s between *distinct motions*; items of a UI list use the row stagger owned by `emil-design-eng` (30–80 ms, non-uniform).
4. **Scroll-linked (scrub) vs triggered (play once):** pick one per element. Scrub for parallax/zoom-through/line
   draw tied to reading; play-once for reveals and counters.
5. **Same duration ladder everywhere:** 0.15–0.25 s feedback, 0.4–0.8 s entrances, 0.8–1.4 s section transitions,
   scrub for anything longer. Faster on mobile, never longer.
6. **Motion must answer "why"** (emil-design-eng §Animation Decision Framework). Frequent actions (filters clicked
   often, nav) get the shortest, least decorative option.
7. **Reduced motion is a design, not a kill switch:** each recipe lists its static/fade fallback; ship it.
8. **Brand voice check:** for a construction company use weighty, precise motion (no wobble, no rubber, no RGB
   split). Overshoot ≤ 1.4, elastic only on tiny icons, if at all.
9. **A pointer is optional equipment.** Every cursor-driven effect lives inside `(hover: hover) and (pointer: fine)`
   and the page must be complete without it: touch and keyboard users never see it, so nothing a cursor effect
   reveals, moves or confirms may exist only there.
10. **Interruptible motion is a spring, not a duration.** If the target can change mid-flight (pointer follow,
   drag, a sheet the user can grab back), use a spring/`quickTo`; duration tweens restart from zero velocity and
   stutter. Scroll-scrubbed motion is the opposite: always linear (`ease: "none"`).

## Shared setup (static site)

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/ScrollTrigger.min.js"></script>
<!-- add only the plugins a page uses: SplitText, Flip, DrawSVGPlugin, MorphSVGPlugin, MotionPathPlugin,
     TextPlugin, ScrambleTextPlugin, CustomEase, CustomWiggle, Physics2DPlugin (same /dist/ folder) -->
```

```js
gsap.registerPlugin(ScrollTrigger /*, SplitText, Flip, ... */);
const mm = gsap.matchMedia();
mm.add({ motion: "(prefers-reduced-motion: no-preference)", reduce: "(prefers-reduced-motion: reduce)" },
  (ctx) => {
    const { reduce } = ctx.conditions;
    // build every effect here; branch on `reduce` for the fallback.
    // GSAP reverts tweens + ScrollTriggers automatically when the media query flips.
  });
```

Since GSAP 3.13 every plugin is in the public `gsap` package (npm: `import { SplitText } from "gsap/SplitText"`).
Pin an exact version in production instead of `@3` and add `integrity="sha384-…" crossorigin="anonymous"` (or
self-host the files). Verify option names at gsap.com/docs before using an API not shown
in these references.

## Pre-flight

- [ ] Effect chosen from the table for a stated purpose; brand fit checked.
- [ ] One hero effect per viewport; ≤ 2 simultaneous motions; one easing family.
- [ ] Only `transform` / `opacity` animated (exceptions documented: clip-path, SVG attributes, canvas).
- [ ] `will-change` added at start and removed on complete (or not at all).
- [ ] Reduced-motion fallback implemented and tested (DevTools → Rendering → emulate).
- [ ] Nothing flashes > 3×/s; loops > 5 s have a pause control or stop.
- [ ] Off-screen loops paused (IntersectionObserver / ScrollTrigger `toggleActions` / `visibilitychange`).
- [ ] Pointer-driven effects wrapped in `(pointer: fine)`; page complete on touch and by keyboard.
- [ ] No `getBoundingClientRect()` inside a `pointermove` handler (geometry cached on enter/resize).
- [ ] Tested desktop + mobile, both languages (Greek text is longer: check SplitText line breaks).
