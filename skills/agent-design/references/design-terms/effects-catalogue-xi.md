# Effects catalogue XI (#606–#617): "how it works" sections and high-craft micro-transitions

Added 2026-12-16 from a list of 7 process sections and 10 transitions. Written **from a written description**,
so looks and values are our starting points. Every entry except #611 was built on a test page and rendered in Chrome at
1280 and 390 px and with reduced motion; the code below is from that page. #611 is written from the description only.

## Contents
- Shared rules
- A. "How it works" sections (#606–#612)
- B. Micro-transitions (#613–#617)
- Choosing
- Already covered elsewhere (the other 5 of the 10 transitions)

## Shared rules
1. **The steps are a real `<ol>`** with a heading per step, readable with no JS. Entry states that hide content
   (`opacity: 0`) apply only under a `.js` class on `<html>`, so a failed script never leaves an empty section.
2. **One pinned section per page** (#606 or #609), 3–6 steps, about 80 vh of scroll per step. Pin with `position: sticky`;
   no ancestor may have `overflow: hidden` (use `overflow: clip`).
3. **One scroll value drives everything.** Read it once per frame:
   `const pinP = el => { const r = el.getBoundingClientRect(); return clamp(-r.top / (r.height - innerHeight), 0, 1) }`,
   called from a passive scroll listener through `requestAnimationFrame`, written to CSS variables. If the project already
   uses ScrollTrigger, use that instead of a second driver.
4. **Reduced motion:** no pin, no tilt; all steps laid out one under the other in their final state.
5. `--out: cubic-bezier(.23,1,.32,1)`. Colours are the site's tokens; the ones named here are examples.

## A. "How it works" sections (#606–#612)

**606. Dial**:
- Looks like: a rounded panel expands to full screen and pins. A large circle holds the whole process: a progress bar fills around it as you scroll, and each step animates in at its centre.
- Build: section height `calc(var(--n) * 80vh + 100vh)`, stage `position: sticky; top: 0; height: 100svh`. Expansion while entering, with `--e = 1 - rect.top / innerHeight`: `clip-path: inset(calc((1 - var(--e)) * 14%) calc((1 - var(--e)) * 22%) round calc((1 - var(--e)) * 48px))`. Ring: SVG circle with `pathLength="1"`, `stroke-dasharray: 1; stroke-dashoffset: calc(1 - var(--p))`, the SVG turned −90° so it starts at the top. Steps share one grid cell; active = `min(n - 1, floor(p * n))`, in with `translateY(24px) → 0` and opacity 400 ms after 120 ms, out 200 ms.
- Rule: hide inactive steps with opacity only, so screen readers still get the full list; if a step holds a link, make inactive steps `inert`. Text stays within ~62 % of the circle's width: test the longest Greek step at 360 px.
- Reduced motion: ring hidden, its box full width, steps stacked.
- Related: #584 turns the labels around a dial; here the ring only measures progress. the tick-ring (#150) is the small upload version.

**607. Stacking step cards**:
- Looks like: every step has its own colour and a real screenshot of the product, and the cards pile on top of each other as you scroll.
- Build: `li { position: sticky; top: calc(8vh + var(--i) * 16px); min-height: 70vh; margin-bottom: 10vh; background: var(--c) }`. The 16 px steps leave the edge of each earlier card visible. CSS only. Two columns (text, screenshot), one on phones.
- Rule: real screenshots, cropped to the part the step talks about, with fixed `aspect-ratio` and alt text. Tints of one lightness (OKLCH, #9) so the set reads as one system. A card taller than the viewport never shows its lower part: check on a short laptop screen and drop `sticky` below that height.
- Related: the mechanism is #134; #469 is the full-height dark version.

**608. Spotlight steps**:
- Looks like: all steps are on the page, but only the active one is in full colour; the others fade back, so the eye stays on one step.
- Build: the active step is the one whose centre is nearest the viewport centre; toggle one class. Inactive image `filter: grayscale(1); opacity: .35`, text changes to a muted token, 350 ms.
- Rule: fade the images, not the text: muted text keeps ≥ 4.5:1 contrast, because people read ahead. Mark the active step with `aria-current="step"`. No pin needed.
- Related: #404 dims siblings on hover; #297 is a pointer spotlight.

**609. Sticky list with a moving dot**:
- Looks like: the minimal version. Steps stay pinned on the left, a small red dot shows where you are, and the image on the right switches with a clean slide.
- Build: wrapper `height: calc(var(--n) * 80vh)`; one sticky child, `100svh`, holds both columns. `--a` = active index. Dot: `transform: translateY(calc(var(--a) * 56px))`, 450 ms `--out`, rows exactly 56 px high. Images: a track in an `overflow: hidden` frame, `translateY(calc(var(--a) * -100%))`, 700 ms `cubic-bezier(.77,0,.175,1)`.
- Rule: pin the two columns together, not each one: separately sticky columns slide over each other on phones. On phones the list is on top and the image fills the rest. Steps are buttons or links that scroll to their position; the active one also gets weight or colour, since a dot alone is easy to miss. Rows that may wrap need measured offsets instead of 56 px.
- Related: #471 (three columns, clip reveal), #92 scrollspy.

**610. Staircase**:
- Looks like: literally steps. Each card is offset a little further than the one above it.
- Build: `width: min(100%, 420px); margin-inline-start: calc(var(--i) * (100% - min(100%, 420px)) / (var(--n) - 1))`, so the last card always ends at the right edge. On phones: `margin-inline-start: calc(var(--i) * 12px); width: calc(100% - var(--n) * 12px)`.
- Rule: 3–5 steps. It works with no motion; at most a 40–60 ms stagger going down the stairs. The order of the DOM is the order of the steps.
- Related: #361 is a footer, #368 a page transition.

**611. Behind the scenes**:
- Looks like: editorial. Instead of icons, every step carries real footage of the work being done.
- Build: large media (`aspect-ratio: 4/5` or `16/9`) beside a small number, a serif or strong heading and 2–3 lines, sides alternating. `<video muted loop playsinline preload="none" poster>`, 4–8 s, no sound, ≤ ~1.5 MB; play and pause with an IntersectionObserver so one runs at a time.
- Rule: real footage only, shot by the company, with the consent of the people shown; never stock or generated video presented as their work. No footage yet → use real photos. Loops longer than 5 s need a visible pause button; reduced motion shows the poster.
- Use it for trades, studios, food, construction: where the work itself is the proof.

**612. Tilted cards**:
- Looks like: playful. The title jumps in letter by letter, then each step comes in at an angle and straightens as it lands.
- Build: letters `translateY(.9em) rotate(±14deg) → none`, 550 ms `cubic-bezier(.34,1.56,.64,1)`, 28 ms stagger. Cards `translateY(80px) rotate(var(--t)) → none`, 700 ms `cubic-bezier(.34,1.3,.64,1)`, `--t` −9°, 7°, −5°, each triggered once at 20 % visible.
- Rule: wrap each word in a `white-space: nowrap` span so it never breaks inside a word; `aria-label` on the heading, letters `aria-hidden`. Split letters lose kerning, so use it on one short title. Put `overflow: clip` on the section: a rotated card can cause sideways scrolling. Not for serious B2B, health or legal sites.

## B. Micro-transitions (#613–#617)

**613. Toggle squash** (**app UI**, subtle):
- Looks like: the switch's knob stretches toward the new side and snaps back to a circle when it arrives.
- Build: position the knob with `left` and `right` and **no `width`**. The leading edge moves first (160 ms), the trailing edge follows (300 ms, 60 ms delay): `[aria-checked=true] i { left: 36px; right: 4px; transition: right .16s var(--out), left .3s .06s var(--out) }`, mirrored for off. Press: `scale: 1.12 .88`.
- Trap: with a fixed `width` the browser ignores `right` and the knob never stretches. It is two properties on a 24 px element, so animating layout is harmless here.
- Rule: `<button role="switch" aria-checked>`, 44 px target, state shown by position and colour. It applies at once; if saving fails, it goes back and says why.

**614. Skeleton handoff** (**app UI**):
- Looks like: the skeleton does not vanish; every bar turns into the text that replaces it, in the same place.
- Build: skeleton and content share one grid cell (`grid-area: 1 / 1`), bars with the real line heights. On ready: skeleton `opacity → 0` 200 ms, content `0 → 1` 250 ms at the same time. Measured on the test page: height before and after is identical.
- Rule: never fade one out and then the other in, which flashes an empty box. Container `aria-busy="true"` until ready, skeleton `aria-hidden`. Data already there in < 300 ms → no skeleton at all (#106).

**615. Button to progress** (**app UI**: uploads, exports):
- Looks like: the button shrinks to a circle, a ring fills around it, and it ends in a tick.
- Build: the button keeps its box (200×48); only its background is clipped, `inset(0 round 24px)` → `inset(0 76px round 24px)`, 350 ms. Label fades 150 ms; SVG ring `stroke-dashoffset: calc(1 - var(--v))`; then the tick draws itself in 250 ms.
- Rule: the ring shows **real** progress (`xhr.upload.onprogress`, bytes read); unknown duration → an indeterminate arc, never an invented percent. `data-s="busy"` blocks a second click, `aria-busy`, and a separate `role="status"` announces the result. On error it opens back into a button with "Δοκιμή ξανά".
- Related: #231 keeps the shape and fills the bar: better where the percentage text matters.

**616. Velocity tilt**:
- Looks like: a card you drag leans into the movement; faster drag, more lean; it straightens when you stop.
- Build: from pointer events `vx = dx / dt` (px/ms); every frame `target = clamp(vx * 14, -14, 14)`, `rot += (target - rot) * .18`, `vx *= .85`. `setPointerCapture`, `touch-action: none` (or `pan-y` inside a scrolling page); stop the loop when `|rot| < .05`.
- Rule: rotation follows velocity, not position, so a still card is always straight. **app UI**: ≤ 3° on kanban cards. Needs a keyboard way to move the card. Reduced motion: no rotation. Release: #466.

**617. Liquid heart**:
- Looks like: pressing like pours liquid into the heart; a wave rises and settles, with a small pop.
- Build: SVG heart as `clipPath`; inside, a group with a wave path moves `translateY(24px) → 0` in 700 ms `--out`, while the wave shifts sideways by exactly one wavelength (12 units, 1.1 s, linear) and stops after 800 ms. Pop: `scale 1.15 .92 → .96 1.05 → 1`, 450 ms. Un-like drains in 250 ms with no pop.
- Rule: `<button aria-pressed>` with a fixed label ("Αποθήκευση στα αγαπημένα"); outline versus filled also works without colour. A unique `clipPath` id per instance (`useId`), or every heart uses the first one. Never invented like counts. In a list of products, pour only on the pressed one.

## Choosing
| You have | Section |
|---|---|
| An app or product with screens | #607, or #609 for a quieter page |
| 3–5 short steps, one strong idea | #606 |
| Long text per step | #608 |
| No images at all | #610 |
| Real footage of the work | #611 |
| A young or playful brand | #612 |

Never two of them for the same steps. In the app UI none of #606–#612 belongs, except #610 without motion in an empty state.

## Already covered elsewhere
| Name in the list | Entry | Note for this use |
|---|---|---|
| Hold to confirm | #235 hold to delete | same build for any costly action: ~1 s linear fill, release drains in 200 ms, the label says "Κράτα για…" |
| Magnetic button | #434, #26, #232 | fine pointers only |
| Tap pill glide | #91 sliding indicator, #227 liquid tabs | pill behind the labels; label colour changes with it |
| Origin-aware menu | #18 | scale from .95 at the trigger's side, exit faster |
| Search expand | #119 | Esc closes and returns focus |
