# Effects catalogue VII (#440–#463): UX rules, scroll types, loading screens, website effects

Added 2026-12-10 from six lists the user named: 5 design rules, 19 landing-page effects, 9 website effects, 8 scroll
types, 10 loading screens, 10 website effects and 20 design words. Only what no design skill held yet is numbered
here; everything else is mapped in "Already covered elsewhere" at the end. Motion values come from `emil-design-eng`.
Pointer effects live inside `(hover: hover) and (pointer: fine)`; canvas/WebGL is `aria-hidden`, paused off-screen,
DPR capped at 1.5, and replaced by its final static frame under `prefers-reduced-motion: reduce`.

## Contents
- A. UX rules (#440–#441)
- B. Scroll types (#442–#445)
- C. Loading screens (#446–#455)
- D. Website effects (#456–#463)
- Already covered elsewhere

## A. UX rules (#440–#441)

**440. Recognition over recall**:
- Meaning: people recognise an option they can see far more reliably than they remember one from elsewhere (Nielsen heuristic 6).
- Rule: never make the user carry information from one screen to another. Show it where it is needed.
- How:
  - Selects, comboboxes and recent items instead of free-text codes (#14 combobox).
  - Breadcrumbs and a visible current state (selected tab, active filter chips).
  - Repeat the key facts of a record (name, ΑΦΜ, amount) in the dialog that acts on it.
  - Icons always carry a text label, or a tooltip on desktop.
- Audit: find every place the user must type or remember something shown elsewhere. Chunking for long codes is in `ux-laws`.

**441. Inline validation** (extends #42, which sets the message text and the blur timing):
- Meaning: each field is checked as the user completes it, and the result appears next to it, not only on submit.
- Timing: validate on blur. While the user is fixing an error, re-check on every keystroke so the error clears the moment it is fixed. In short: reward early, punish late.
- Never show an error while the user is still typing into an empty or untouched field.
- A success mark only where the check is non-obvious (username free, ΑΦΜ valid, password rules met), not on every field.
- Server checks (e.g. "email already used") are debounced 300–500 ms and show a small pending state.
- How: `aria-invalid` plus `aria-describedby` on the message. Announce errors with `aria-live="polite"` only on blur, never per keystroke. On submit, still show the error summary (#42). The message reserves its line so nothing jumps (#10).

## B. Scroll types (#442–#445)
Every scroll type here is a decoration on content that is already laid out: the final state is the default, and
reduced motion, no JS and print show it. Prefer CSS scroll-driven animations
(`animation-timeline: view()` / `scroll()`) with an IntersectionObserver fallback. Scrubbed motion uses linear easing.

**442. Fade up**:
- An element rises 16–32 px and fades in as it enters the viewport, once.
- Use 400–600 ms ease-out, or a `view()` range of `entry 0% → entry 40%`. Animate only `opacity` and `transform`.
- Apply it per block (heading, card, image), never per paragraph of body text. Siblings stagger by 30–80 ms (#17).
- Trap: when the JS class is added only after load, content above the fold blinks. Gate the hidden state behind `html.js` and skip elements already in view at load.

**443. Scale in**:
- An element grows from `scale(.92–.96)` to 1 together with a fade. For media and cards, not text.
- Never start from `scale(0)`: nothing in the real world appears from nothing (#18 origin-aware animation). Origin is the element's centre, or the side it comes from.
- Scrubbed variant: an image scales 0.85 → 1 across its entry range. Expanding to full bleed is #181.

**444. Parallax (speed layers)**:
- Layers move at different speeds as the page scrolls. Background slower (0.8×), foreground faster (1.1×).
- Keep the offset small (±10–15% of the layer height), or text reads as sliding.
- How: `animation-timeline: view()` on `translate`. The image is over-sized by the travel so no edge shows.
- Never use `background-attachment: fixed`: it breaks on iOS and repaints on every scroll. Never parallax body text.
- Pointer parallax is the hero effect `3D parallax` in `hero-and-scroll-scenes`. The footer version is #359.

**445. Scroll progress bar**:
- A 2–4 px bar at the top edge fills with page (or article) progress.
- Useful on long reads and step pages; noise on short pages.
- How: `animation: grow linear; animation-timeline: scroll(root)` on `scaleX` with `transform-origin: left`. Fallback: one rAF-throttled scroll listener.
- Decorative, so `aria-hidden`. Never make it the only sign of where the user is.
- Section progress, a dot per section lit by scrollspy, is in the app-navigation patterns.

## C. Loading screens (#446–#455)
Rules for every loader here (from `hero-and-scroll-scenes` rule 1 and catalogue V's intro rules):
- The intro decorates a page that is already rendered and never gates it. Total length ≤ 1 s, or it follows real progress.
- It plays once per session (`sessionStorage`), never on internal navigation.
- Click, Esc or scroll skips it. Reduced motion skips it entirely.
- The percent shown is real (`document.fonts.ready`, image `decode()`, `load`), or the loader has no number at all. No fake 0→100.
- Exit is faster than entry. The page beneath is visible within 1.2 s, even on a slow network.

**446. Push reveal**:
- The loader panel is pushed away by the incoming page: both move together, and the page's top edge is the loader's bottom edge.
- Build: two stacked layers. `translateY(-100%)` on the loader and `0` on the page in one 600–800 ms ease-in-out. Use a clip-path for a curved edge (#439).

**447. Orbiting text**:
- A short brand line set on a circle (SVG `<textPath>` on a circle path) rotates slowly around the logo.
- 8–12 s per turn, linear. The text is real (`aria-hidden` copy; the name sits in an `aria-label`).
- Exit: the ring scales up and fades while the logo stays as the anchor for the hero.

**448. Aurora ring**:
- A ring of soft, moving colour (conic gradient) breathes around the logo while loading.
- Build: `conic-gradient(from var(--a), …)` masked to a ring (`mask: radial-gradient(…)`), with `@property --a` animated 0→360deg over 3–4 s and a 20–40 px blur. Related to the AI state orbs (#109) and the screen-edge glow (#393).
- Keep it to brand colours. Two or three hues, never a rainbow.

**449. Water fill logo**:
- The logo's outline fills from the bottom up with a liquid whose top is a gentle moving wave. Fill height = real progress.
- Build: the logo as an SVG `clipPath`. Inside it, a wave path (two sine periods wide) loops `translateX`, and its `translateY` follows progress. Same technique as #204 and #229.
- Construction fit: a concrete or water pour into the logo works for a builder brand.

**450. Letter assembly**:
- The wordmark's letters fly in from scattered positions and rotations and settle into place, staggered by 30–50 ms.
- Build: split into spans (SplitText or manual). `from({x, y, rotate, opacity})` with an ease-out or a light spring. The real text sits in the DOM with an `aria-label`.
- Settle in ≤ 900 ms total. Letters must never overshoot into each other's place.

**451. Column split**:
- The loader is N vertical columns (4–6) that open upward or alternately up and down, staggered, to reveal the page.
- Same build as the column cover (#374), run in reverse as an exit. Animate `scaleY` with `transform-origin: top|bottom`, never height.

**452. Ring counter**:
- A thin circular stroke fills to 100% while a number counts up in its centre.
- Build: an SVG circle with `stroke-dasharray` equal to the circumference and `stroke-dashoffset` from the real progress. The number uses tabular numbers (#8) so it doesn't jitter.
- Exit: the ring closes and becomes the frame or mask of the hero image.

**453. Sliding counter**:
- A large 0→100 counter whose digits roll vertically (odometer). It often moves across the screen as it counts.
- Build: the number flow technique (#390), one masked 0–9 column per digit with `translateY(-n × 1em)`. Its position across the screen can follow progress (`translateX` = progress × travel).
- Real progress only. With no measurable progress, use #446 or #450 instead.

**454. Split-line reveal**:
- A thin horizontal line draws across the centre (`scaleX` 0→1), then splits the screen: the top half moves up and the bottom half moves down to reveal the page.
- Build: two fixed halves at 50vh each plus the line. Draw the line in 300–400 ms, then split in 500–700 ms ease-in-out. The page sits beneath, already rendered.

**455. Logo + percent**:
- The logo in the centre, a small percent beneath it (or a corner percent), and nothing else. The calmest loader.
- Build: the percent from real signals (fonts, the hero image `decode()`), tabular numbers. At 100 the logo moves to its place in the header (FLIP, #437), or the frame becomes the hero (#381).
- Default choice for a corporate or construction brand.

## D. Website effects (#456–#463)

**456. Fluid simulation**:
- Pointer movement stirs a coloured fluid (smoke or ink) on a WebGL canvas: dye advects, swirls and fades.
- Build: a stable-fluids solver on the GPU (advection, divergence, pressure Jacobi 20–30 iterations, vorticity) on a half- or quarter-resolution framebuffer. The pointer injects velocity and dye in a Gaussian splat.
- Cost: high. Hero or footer only, paused off-screen. On touch, run an idle auto-swirl or a still frame. Named only as "fluid cursor" in #135; this is its build.

**457. Scroll-driven 3D object**:
- A 3D model (a building, a product, a structural frame) rotates, explodes or moves through camera keyframes as the page scrolls, while text steps change beside it.
- Build: three.js with one GLTF (Draco/meshopt compressed). The scroll position maps to the timeline: camera position, model rotation, and the per-part offsets for an exploded view. Linear scrub.
- Text steps follow the scrollytelling pattern (#433). Exploded view and photo tunnel recipes are in `hero-and-scroll-scenes`.
- No WebGL or reduced motion: a still render per step.

**458. Pond ripple**:
- The surface (a hero image, or the whole page background) behaves like water: a click or the pointer drops rings that spread, refract the image and fade.
- Build: two height-field buffers in a fragment shader (wave equation: `new = (sum of 4 neighbours)/2 − old`, damping 0.98–0.99). The image is sampled at `uv + gradient × strength`. CSS fallback: expanding rings (#105 ripple) over a still image.
- The general "ripple" of the list is this water effect. Ring ripples on buttons are #105 and #111, and image warping is #23.

**459. Glass shatter**:
- An image or a section breaks into glass shards that fall away (on click or scroll) to reveal what is behind it.
- Build: a precomputed Voronoi or radial-crack split of the rectangle into 20–60 polygons. Each shard is a `clip-path: polygon()` copy of the image (DOM) or a triangle mesh (WebGL). On trigger, each shard gets a velocity away from the impact point, a rotation and gravity, plus a short white flash at the impact.
- One-off moments only (an intro, a before/after), ≤ 900 ms. Previously named only as a button-click variant in #111.

**460. Silk page**:
- The page or a hero image ripples like a silk cloth: soft folds travel across it and the light slides over the folds.
- Build: a plane mesh (64×64 segments) with vertex displacement from layered sine waves or noise, the image as texture, and the shading from the displaced normal for the sheen. Pointer drag pulls the cloth slightly toward the cursor.
- Keep the amplitude small, or text on the texture becomes unreadable. Never apply it to live text. The silk-line shader is a different thing, in #141.

**461. Pour scroll**:
- Scrolling pours a liquid (paint, concrete, water) that fills shapes, letters or a section in order, and the level follows scroll progress.
- Build: like #449, but scrubbed: a clip-path or SVG mask of the shape, and a wave-topped fill whose `translateY` maps to scroll progress. For a falling stream, use a thin rect from the top to the fill surface.
- Construction fit: concrete poured into the outline of a slab, or a number filling with concrete ("15 χρόνια"), is on brand. Real reading order and the text stay in the DOM.

**462. Sunset scroll**:
- The page's sky changes time of day with scroll: noon blue → golden → dusk → night with stars, while the sun sets behind a horizon or a building.
- Build: the sky gradient's stops are custom properties registered with `@property` and interpolated by scroll progress (`animation-timeline: scroll()`), plus a sun disc with `translateY`. Stars appear past 75% as a low-opacity canvas or a CSS radial-gradient pattern.
- Text colour switches with the background to keep contrast ≥ 4.5:1 at every stop (#38). Check it at four positions, not only at the ends. The idle version is #221 (moving sky).

**463. Follow text**:
- Text that follows the pointer. Either a short label rides beside the cursor ("Δες το έργο" over a project, with spring lag), or a word string trails the cursor path, each letter following the one before.
- Build:
  - Label: a fixed element moved with `transform` via `quickTo`-style lerp (0.15–0.25 per frame). It appears on hover of its targets only.
  - Trailing letters: each letter's position eases toward the previous letter's last position (a follow-the-leader chain), with the angle from the step direction.
- It is decoration: the target link or card has its own visible label and focus style. Hidden on touch and keyboard focus.

## Already covered elsewhere
| Asked for | Where it is |
|---|---|
| Chunking | `ux-laws` (Miller section, "What it actually supports: chunking") |
| Change blindness | `ux-laws` `references/ux-laws/more-laws.md` #14 |
| Progressive disclosure | #15 |
| 19 landing-page effects (holographic card, image trail, text roll on hover, stacking cards, liquid metal, scrollytelling, magnetic button, image sequence on scroll, split-flap, scroll text reveal, cover flow, dock magnification, pinning, hover image reveal, FLIP, reveal footer, CRT, horizontal scroll, curved wipe) | catalogue VI #431–#439 and its "Already covered" table |
| Image trail / photo trail | #224 |
| 3D carousel | #411 (concave cylinder), #304 (drum), #302 (rolodex), #300 (double helix) |
| Mask reveal | #54, #180, #385; section covers #374–#376 |
| Halftone shader | #139, #250, #199 |
| Text scramble | #29, #389, #399, #259 |
| Hover preview | #175 (hover-reveal list), #219 (hero hover reveal) |
| Sticky (scroll type) | #433 (scrollytelling); pinning in `gsap-scrolltrigger` and `lenis` |
| Horizontal (scroll type) | #438 |
| Text reveal (scroll type) | #180, #386–#389, #54 |
| Stagger | #17 |
| Flashlight mode | #27 (spotlight reveal) |
| Book flip | #242 |
| Liquid glass | #344 (style recipe), #311 |
| 20 design words (kerning, optical centre, tabular numbers, layout shift, tracking, optimistic update, x-height, touch target, leading, origin-aware animation, OKLCH, widow, safe area, stagger, line length, affordance, combobox, interruptible animation, progressive disclosure, shared element transition) | the craft-term sections at the top of SKILL.md (Typography → Motion) |
