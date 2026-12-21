# Scroll and motion - tool choice and recipes

## Contents
1. Tool decision table
2. Technique glossary
3. Recipes (GSAP ScrollTrigger, Lenis, CSS scroll-driven, Framer Motion)
4. Reduced motion, mobile and accessibility

## 1. Tool decision table

| Need | Use | Why |
|---|---|---|
| Fade/slide in on enter, simple progress bar | **CSS scroll-driven animations** (`animation-timeline: view()` / `scroll()`) with an `IntersectionObserver` fallback | zero JS cost; check browser support at build time and keep the fallback |
| React component micro-interactions, layout transitions, springs | **Framer Motion** (`motion`) | declarative, springs, `whileInView`, `useScroll` |
| Pin, scrub, timelines across sections, horizontal scroll, complex stagger | **GSAP + ScrollTrigger** | most robust for scroll storytelling; `gsap.matchMedia()` for responsive + reduced motion |
| Smooth (inertial) scrolling that feels premium | **Lenis** synced with ScrollTrigger | keeps native scroll semantics; skip on reduced motion |
| Text split reveals | GSAP **SplitText** (free since GSAP 3.13) or manual spans | per-line/word reveals without layout jank |
| 3D on scroll | three.js scene driven by ScrollTrigger progress | "timeline -> UI -> scroll + 3D": one timeline drives both DOM and 3D |

Reuse what the project already ships before adding a library. Mixing GSAP and Framer Motion is fine when each owns
different elements - never animate the same property of the same element with both.

## 2. Technique glossary (the vocabulary users use)

- **Scroll trigger / trigger start**: an animation starts when an element crosses a line (`start: "top 80%"`).
- **Scroll-reveal**: elements fade/slide in once as they enter.
- **Headline reveal**: heading appears line by line or word by word (mask + translateY).
- **Animation gallery / portfolio showcase**: grid of works with staggered reveals, hover previews, often horizontal.
- **Micro-interactions**: small feedback on hover/press/toggle/success (120-250 ms).
- **Pin**: keep a section fixed while scrolling continues; other things move ("pin -> scrub -> release").
- **Scrub**: animation progress is tied to scroll position (scroll back = animation reverses).
- **Parallax**: layers move at different speeds - "not everything moves at the same speed".
- **Horizontal scroll**: vertical scroll moves a track sideways (y -> x): section pinned, `overflow: hidden`, track `translateX()`.
- **Scroll progress**: the user knows exactly how far they have scrolled (bar, ring, chapter index).
- **Scroll-linked animation**: "your scroll controls the motion" - any scrubbed effect, incl. 3D camera paths.
- **Smooth scroll (Lenis)**: inertia that makes scroll feel smooth and immersive.

## 3. Recipes

Register plugins once: `gsap.registerPlugin(ScrollTrigger)` (+ `SplitText` when used). Wrap everything in
`gsap.matchMedia()` so reduced-motion users get the static version and small screens get lighter variants.

### Reveal with stagger
```js
const mm = gsap.matchMedia();
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.utils.toArray(".reveal").forEach((el) => {
    gsap.from(el.children, { y: 24, opacity: 0, duration: 0.6, ease: "power2.out", stagger: 0.06,
      scrollTrigger: { trigger: el, start: "top 80%", once: true } });
  });
});
```

### Headline reveal (line by line)
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  const split = SplitText.create(".headline", { type: "lines", mask: "lines" });
  gsap.from(split.lines, { yPercent: 100, duration: 0.8, ease: "power3.out", stagger: 0.08,
    scrollTrigger: { trigger: ".headline", start: "top 85%", once: true } });
  return () => split.revert();
});
```

### Pin + scrub storytelling (pin -> scrub -> release)
```js
mm.add("(min-width: 768px) and (prefers-reduced-motion: no-preference)", () => {
  const tl = gsap.timeline({ scrollTrigger: { trigger: ".story", start: "top top", end: "+=200%", pin: true, scrub: 0.5 } });
  tl.from(".story .step-1", { opacity: 0, y: 40 }).to(".story .visual", { scale: 1.15 }).from(".story .step-2", { opacity: 0, y: 40 });
});
```

### Parallax layers
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.utils.toArray("[data-speed]").forEach((el) => {
    gsap.to(el, { yPercent: -20 * Number(el.dataset.speed), ease: "none",
      scrollTrigger: { trigger: el.closest("section"), start: "top bottom", end: "bottom top", scrub: true } });
  });
});
```

### Horizontal scroll (y -> x)
```html
<section class="h-scroll"><div class="h-track"><article>…</article><article>…</article></div></section>
```
```css
.h-scroll { overflow: hidden; } .h-track { display: flex; gap: 2rem; width: max-content; }
@media (max-width: 767px), (prefers-reduced-motion: reduce) { .h-track { flex-direction: column; width: auto; } }
```
```js
mm.add("(min-width: 768px) and (prefers-reduced-motion: no-preference)", () => {
  const track = document.querySelector(".h-track");
  gsap.to(track, { x: () => -(track.scrollWidth - innerWidth), ease: "none",
    scrollTrigger: { trigger: ".h-scroll", start: "top top", end: () => "+=" + (track.scrollWidth - innerWidth), pin: true, scrub: 1, invalidateOnRefresh: true } });
});
```

### Scroll progress bar
```css
.progress { position: fixed; inset: 0 0 auto 0; height: 3px; transform-origin: 0 50%; transform: scaleX(0); background: currentColor; }
@supports (animation-timeline: scroll()) {
  .progress { animation: grow linear both; animation-timeline: scroll(root); }
  @keyframes grow { to { transform: scaleX(1); } }
}
```
(Without support: update `scaleX` from a passive scroll listener or a ScrollTrigger `onUpdate`.)

### CSS scroll-driven reveal (no JS)
```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 30%; }
    @keyframes rise { from { opacity: 0; transform: translateY(24px); } }
  }
}
```

### Lenis + ScrollTrigger (smooth scroll)
```js
import Lenis from "lenis";
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => lenis.raf(time * 1000));
  gsap.ticker.lagSmoothing(0);
}
```
With Lenis on the page, every scrubbed trigger uses `scrub: true` (the recipes above with `scrub: 0.5` or `scrub: 1`
included): Lenis already smooths, and a numeric scrub on top doubles the lag.

### Framer Motion (React)
```jsx
import { motion, useScroll, useTransform, useReducedMotion } from "motion/react";
function Hero() {
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll();
  const y = useTransform(scrollYProgress, [0, 1], [0, reduce ? 0 : -120]);
  return <motion.div style={{ y }} initial={{ opacity: 0 }} whileInView={{ opacity: 1 }} viewport={{ once: true }} />;
}
```

## 4. Reduced motion, mobile and accessibility

- Reduced motion: no pin/scrub/parallax/smooth scroll/autoplay; content appears in final state; keep instant
  colour/opacity feedback for interactions.
- Mobile: avoid long pins (address-bar resize breaks them - use `ScrollTrigger.config({ ignoreMobileResize: true })`
  and `invalidateOnRefresh`); horizontal sections become vertical stacks; reduce parallax distance by half.
- Accessibility: DOM order = reading order even when visually reordered; pinned sections keep focusable content
  reachable; never hide content until a scroll position is reached without a no-JS fallback.
- Cleanup: in React, create animations in `useGSAP()` (gsap-react) or return a cleanup from `useEffect`; call
  `ScrollTrigger.refresh()` after images/fonts load.
- Verify in the running page: scroll top to bottom with reduced motion on and off, on desktop and a phone-size
  viewport; check for layout shift and long frames in the performance panel.
