# Hero and scroll scenes

A picker and recipe book for 39 named scenes (25 in the table, 14 in `references/hero-and-scroll-scenes/more-scenes.md`). Recipes live in `references/`. This file is the index and the rules
every scene obeys. Named here: Heroes: expanding, shrinking, minimal, bold typography, abstract video, animated logo, circular reveal. Scroll: particle scatter, blueprint reveal, gravity page, exploded view, jelly scroll, page road, flavor spin, photo tunnel, spiral gallery, letter portal. Effects: before/after hero, liquid distortion, venom button, particle portrait, image accordion, ASCII animation, 3D parallax, dither explosion. More in references/hero-and-scroll-scenes/more-scenes.md - components: dot matrix reveal, particle morph, rift transition, grid collage, book flip, warped grid, walkthrough zoom; effects: liquid cursor reveal, 3D page flythrough, particle disintegration (Thanos dissolve), genie scroll, hyperspace tunnel, cylinder carousel, agentic build. Hero anatomy (header, eyebrow, declutter, typeface, font size, imagery, layout, preloader, text reveal, media switch) in references/hero-and-scroll-scenes/hero-anatomy.md.

**Not repeated here:** single motion effects (parallax, zoom-through, liquid transition, cursor repel) →
`motion-effects-catalog`; 3D showpieces with verdicts → `signature-web-experiences`; backgrounds, ASCII and
dithering passes → `web-backgrounds`; GSAP API detail → `gsap-scrolltrigger`, `gsap-plugins`; UI timing values →
`emil-design-eng`.

**Twenty complete animated heroes with code** (orb, logo marquee, dashboard rise, globe, prompt box, countdown, bento and more): `references/design-terms/effects-catalogue-xx.md`.
**Seven heroes that react or make an entrance, with code** (headline that picks the picture, burst that becomes the product, movable lamp with real shadows, real water, blinds, picture that grows into the next section, picture that rolls open): `references/design-terms/effects-catalogue-xxxiii.md`.

## Selection table

Build: **CSS** = no JS · **GSAP** = ScrollTrigger/timeline · **canvas** = 2D every frame · **GL** = WebGL/three.js. Brand fit is for a construction or engineering company.

| Scene | Kind | Build | Cost | Construction fit | Reference |
|---|---|---|---|---|---|
| Expanding hero reveal | hero | GSAP + clip-path | low | strong | heroes |
| Shrinking hero | hero | GSAP scrub | low | strong | heroes |
| Minimal hero reveal | hero | CSS/GSAP | none | strong | heroes |
| Bold typography reveal | hero | GSAP SplitText | low | good | heroes |
| Abstract video hero | hero | video + poster | medium | good | heroes |
| Animated logo reveal | hero | SVG DrawSVG | low | good | heroes |
| Circular hero reveal | hero | clip-path circle | low | good | heroes |
| Blueprint reveal | scroll | SVG line draw, scrub | low | excellent | scroll-scenes |
| Exploded view | scroll | layered images or GL | medium | excellent | scroll-scenes |
| Page road | scroll | SVG MotionPath | low | strong (timeline) | scroll-scenes |
| Photo tunnel | scroll | CSS 3D, scrub | medium | good | scroll-scenes |
| Spiral gallery | scroll / effect | CSS 3D helix | medium | good | scroll-scenes |
| Particle scatter | scroll | canvas/GL | high | fair | scroll-scenes |
| Letter portal | scroll | scale through a letter | low | fair | scroll-scenes |
| Gravity page | scroll | Matter.js | high | poor | scroll-scenes |
| Jelly scroll | scroll | skew by velocity | low | poor | scroll-scenes |
| Flavor spin | scroll | rotate product, scrub | medium | poor | scroll-scenes |
| Before/after hero | effect | range + clip-path | none | excellent | effects |
| Image accordion | effect | CSS flex-grow | none | good | effects |
| 3D parallax | effect | layers + quickTo | low | good | effects |
| Liquid distortion | effect | SVG displacement | medium | fair | effects |
| Dither explosion | effect | canvas particles | high | fair | effects |
| Particle portrait | effect | canvas/GL | high | fair | effects |
| ASCII animation | effect | canvas | medium | poor | effects |
| Venom button | effect | SVG goo filter | low | poor | effects |

## Rules

1. **Content is readable at first paint.** Headline, CTA and key image never wait for an animation; the intro
   decorates what is already there. No preloader gates the page.
2. **One signature scene per viewport; one main per page, at most two supporting.** Everything else stays plain, or the page reads as
   a demo reel.
3. **Scrubbed scenes use `ease: "none"`**; the scroll is the easing. Pinned sections end within 150-250% of the
   viewport height by default, about 100% per step when a scene has several steps, and nothing traps or hijacks the scroll.
4. **The static layout is the base.** Reduced motion, no JS, no WebGL and small screens get the final frame, fully
   laid out. Animate from a state, never into the only usable one.
5. **Pointer-driven effects follow `motion-effects-catalog` rule 9.** They live inside
   `(hover: hover) and (pointer: fine)` and the page is complete without them.
6. **Use real elements for real content.** Buttons, links, text and range inputs stay in the DOM; canvas and GL
   are decorative and `aria-hidden`.
7. **Budget before building.** Canvas/GL scenes pause off-screen, cap DPR at 2 (1.5 for heavy 3D/shader scenes), and are tested at 4× CPU
   throttle. If it drops frames there, use the cheaper build from the table.

## References (load on demand)

- `references/hero-and-scroll-scenes/heroes.md`: **read when** building or choosing a hero intro, including video heroes and logo reveals. `references/hero-and-scroll-scenes/hero-anatomy.md`: **read when** designing or reviewing any hero, static included: header, eyebrow, declutter, typeface (script coverage), font size, imagery, layout, preloader, text reveal, media switch. `references/hero-and-scroll-scenes/heroes-by-job.md`: **read when** deciding what a hero says and shows for a kind of business (H001–H100: picture, full frame, search first, live product, 3D, film, type, evidence, grid, timing). `references/hero-and-scroll-scenes/product-3d.md`: **read before** building a 3D or 360° view of one object.
- `references/hero-and-scroll-scenes/scroll-scenes.md`: **read when** building a pinned or scrubbed scroll sequence, or the spiral gallery, verifying a pinned scene by screenshot, or linking to a section below a pin.
- `references/hero-and-scroll-scenes/effects.md`: **read when** adding a before/after slider, image accordion, parallax, distortion,
  particle, ASCII, dither or gooey effect.
- `references/hero-and-scroll-scenes/more-scenes.md`: **read when** a dot-matrix, particle-morph, rift, grid-collage, book-flip, warped-grid or walkthrough-zoom component is wanted, or a liquid cursor reveal, 3D flythrough, particle dissolve, genie, hyperspace, cylinder-carousel or agentic-build effect; also before proposing any scene for an app/app UI screen (it says when an internal app needs none of them).

## Pre-flight

- [ ] Picked from the table for a stated reason; brand fit checked; at most one signature scene per viewport.
- [ ] Headline and CTA visible and usable at first paint, before any JS runs.
- [ ] Scrubbed tweens are linear; pins end within 250% of the viewport (about 100% per step for multi-step scenes); scroll never trapped.
- [ ] Reduced motion, no-JS and mobile show the finished static layout.
- [ ] Interactive parts are real elements, keyboard-reachable; decorative canvas is `aria-hidden`.
- [ ] Tested at 4× CPU throttle, on a phone, in both languages; pins judged from wheel-stepped settled frames, not scroll jumps; `#id` links below a pin land on target (`references/hero-and-scroll-scenes/scroll-scenes.md`).
