# Accessibility and performance (all effects)

Read before shipping any effect. Per-effect fallbacks are in each recipe; this file holds the shared rules.

## Reduced motion — one switch, per-effect fallbacks

- Build every effect inside `gsap.matchMedia()` (SKILL.md, Shared setup). When the OS setting flips, GSAP reverts the
  tweens and ScrollTriggers created in that handler and re-runs it.
- CSS effects: wrap motion in `@media (prefers-reduced-motion: no-preference) { … }` so reduced is the default.
- Reduced motion ≠ no feedback: keep opacity/colour changes (≤ 0.2–0.3 s), remove translation, scale, rotation,
  parallax, zoom, shake, loops. Content must end in its final, readable state.
- Optional site toggle ("Μειωμένη κίνηση"): set `html[data-motion="reduce"]`, store in `localStorage`, and treat it like
  the media query (add it to the matchMedia condition via a class check or a custom event that calls `mm.revert()` + rebuild).

| Effect | Reduced-motion fallback |
|---|---|
| Kinetic typography | no split; 0.3 s opacity fade or static |
| Typewriter | full text shown, no caret blink |
| Count-up | final value (already in HTML) |
| Glitch | none |
| Pop-in / overshoot | 0.2 s opacity fade, no scale, no overshoot |
| Burst | static success icon + text |
| Impact shake | red border + error text only |
| Light sweep | none (loader: static placeholder) |
| Zoom through | no pin; stacked scenes with crossfade |
| Mask transition | 0.3 s opacity fade |
| Shape transition | instant navigation or 150 ms fade |
| Liquid transition | 0.3 s crossfade |
| FLIP layout | instant DOM change (optionally 0.2 s fade) |
| Card flip | crossfade faces |
| Line draw | finished drawing |
| Shape morph | instant swap |
| Liquid motion | static blobs |
| Motion trail | full route + object at end |
| Parallax | static images |
| Particles | one static frame |

## WCAG rules that bite motion

- **2.3.1 Three Flashes (A):** nothing flashes more than 3 times in any one second (glitch, impact flash, strobing
  sweeps, particle flicker). Large saturated red flashes are the worst case.
- **2.2.2 Pause, Stop, Hide (A):** auto-starting motion that lasts > 5 s and runs alongside other content needs a
  pause/stop control, or must stop by itself (loops: typewriter cycling, blobs, particles, marquees).
- **2.3.3 Animation from Interactions (AAA):** motion triggered by interaction (scroll parallax, zoom) can be
  disabled — honour `prefers-reduced-motion`.
- Never convey information by motion alone (shake = error must also be text; count-up final value must be in HTML).
- Decorative layers (`canvas`, curtains, rays, pseudo-element copies): `aria-hidden="true"`, `pointer-events: none`.
- Keep focus management through transitions (page curtains, FLIP reorders, card flips).

## Performance cost table

| Technique | Cost | Notes |
|---|---|---|
| `transform`, `opacity` | lowest | compositor; the default for everything |
| `clip-path` inset/circle/ellipse | low–med | composited in modern Chromium for simple shapes; polygons with many points repaint |
| `mask-image` / `mask-position` | med | repaint per frame; one or two elements, not grids |
| SVG `stroke-dashoffset` (line draw) | low–med | repaints only the stroke area |
| SVG `d` / MorphSVG | med | re-tessellates the path each frame; fine for a few shapes |
| CSS `filter: blur()` | med–high | grows with blur radius and area; keep < 20 px, avoid large areas (Safari) |
| SVG filters (`feGaussianBlur`, `feDisplacementMap`, goo) | high | CPU per frame over the whole filter box; small elements only, pause off-screen |
| `background-position` | med | repaint; fine for one headline sweep, not full-screen |
| `width`/`height`/`top`/`left`/`margin` | high | layout every frame — use FLIP instead |
| DOM particles | grows linearly | switch to canvas above ~50, WebGL above ~5 000 |

- **will-change:** add right before the animation and remove after (`onStart`/`onComplete`, or ScrollTrigger
  `onToggle`). Permanent `will-change` on many elements wastes GPU memory. GSAP already promotes during tweens
  (`force3D: "auto"`).
- **Layout thrash:** read all measurements first, then write (Flip.getState does this). Never read
  `getBoundingClientRect` inside `onUpdate`.
- **Pause what is not visible:** IntersectionObserver / ScrollTrigger `toggleActions: "play pause resume pause"` and
  `visibilitychange` for every loop.
- **Mobile:** halve particle density, shorten pins, drop pointer effects (`(hover: hover) and (pointer: fine)` gate),
  cap DPR at 2 for canvas (1.5 for heavy 3D/shader scenes).
- **LCP/CLS:** do not hide the LCP element (hero image/headline) behind a long intro; reserve space for animated text
  and counters; start states set from JS so no-JS users see content.

## Lenis + ScrollTrigger wiring (the user's stack)

```js
const lenis = new Lenis({ autoRaf: false });
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((t) => lenis.raf(t * 1000));
gsap.ticker.lagSmoothing(0);
if (matchMedia("(prefers-reduced-motion: reduce)").matches) lenis.destroy();   // native scroll under reduced motion
```

- With Lenis, use `scrub: true` (Lenis already smooths); numeric scrub on top doubles the lag.
- `ScrollTrigger.refresh()` after fonts/images load and after FLIP filtering changes page height.
- Check option names against the installed Lenis version's README (constructor options changed between majors).

## Test checklist

- DevTools → Rendering → "Emulate CSS prefers-reduced-motion: reduce" — every effect falls back.
- Performance panel recording on a throttled CPU (4×) and a mid-range phone: no long frames during effects.
- Layers panel: no unexpected permanent layers from `will-change`.
- Greek and English: SplitText line breaks, typewriter widths, counter suffixes (`Intl.NumberFormat` per `lang`).
- Keyboard only: transitions keep focus; card flips and filters operable with Enter/Space.
- Back/forward navigation (bfcache) after page curtains: no stuck overlay (`pageshow` reset).
