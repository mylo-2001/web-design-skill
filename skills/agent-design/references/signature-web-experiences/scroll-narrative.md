# Scroll as narrative

Scroll-driven comic, isometric flyover, pull-back reveal. Pin/scrub mechanics: `gsap-scrolltrigger`. Frame-by-frame
canvas playback: `motion-effects-catalog` → `references/motion-effects-catalog/scroll-sequences.md`. Reading-vs-motion conflicts: `frontend-a11y`.

**The one conflict all three share.** Scroll is the reader's control for *pace*, and these concepts take it over to
drive a story. Every problem below is a version of that: a reader who wants to skim is held, a reader who wants to
dwell is dragged on. So the governing rule is a **pin budget**: total pinned scroll distance per page, measured in
viewport heights (vh). Stay under ~300 vh of pinned content per page, and never pin a section whose text a user
must read carefully — pin the *picture*, let the text flow.

---

## Scroll-driven comic

**What it is:** a sequence of panels that advance, draw themselves or hand off to each other as you scroll —
a process, a history or a how-it-works told in frames.

**Worth it when** the content is genuinely sequential and currently fails as a paragraph: a build process, a
machine's cycle, an incident timeline, "how your order becomes a house".
**Not worth it when** the panels are just your existing feature list in boxes. Sequence has to be the *content*,
not the layout.

**Build it in this order; stop at the first one that is enough:**

1. **Panel stack (no pin).** Panels in normal flow, each a sticky caption + illustration, revealed with a fade-up
   on enter. Zero pin budget, works on every device, readable at any speed. This is the substitute from the table
   and it is right surprisingly often.
2. **Sticky scene, flowing text.** The illustration is `position: sticky` in a tall column; the captions scroll
   past it and each one swaps the art. The reader keeps pace control over the text.
3. **Full pin with scrubbed panel timeline.** Only when panels must transform into each other.

```js
// (2) sticky scene, captions drive it - the version to reach for first
const art = document.querySelector(".comic__art");
gsap.utils.toArray(".comic__caption").forEach((cap, i) => {
  ScrollTrigger.create({
    trigger: cap, start: "top 65%", end: "bottom 35%",
    onEnter:     () => setPanel(i),
    onEnterBack: () => setPanel(i),
  });
});
function setPanel(i) {
  if (art.dataset.panel == i) return;              // guard: onEnter fires on refresh too
  art.dataset.panel = i;
  gsap.to(".comic__panel", { autoAlpha: 0, duration: 0.25, overwrite: true });
  gsap.to(`.comic__panel[data-i="${i}"]`, { autoAlpha: 1, duration: 0.35, overwrite: true });
}
```

**Asset list (the real cost):** one illustration per panel, consistent character/colour/line weight, at two
widths, plus the alt text for each. 6–10 panels is a story; 20 is a chore nobody finishes. Budget illustration
time before build time.
**Key values:** 6–10 panels, one idea per panel, caption 15–30 words, crossfade 0.25–0.35 s, trigger at
`top 65%` so the panel changes slightly *before* the caption is centred.
**The trap:** text baked into the illustrations. It cannot be translated, selected, searched, resized or read
aloud — and on a Greek/English site it doubles your asset count. Keep words in HTML, over the art.
**Accessibility:** the panels are a `<ol>` in the DOM with real captions, so the whole story reads top to bottom
with no JS and no scroll tricks. Reduced motion → no crossfade, panels simply shown in flow. Each illustration
gets alt text describing the step, not the picture.
**Budget:** illustrations are the weight. SVG where it is line art (and subset it), AVIF/WebP for painted panels,
lazy-load everything past panel 2.

---

## Isometric flyover

**What it is:** an isometric scene — a site plan, a block, a product family — with the camera panning and zooming
across it, settling on hotspots that open detail.

**Worth it when** the subject genuinely has a *spatial* arrangement worth seeing at once: a development's plots,
a factory's lines, a city's projects. The payoff is "I understand how these relate".
**Not worth it when** the items are a list with no spatial meaning — then it is a carousel wearing a costume.

**Build it as 2D first. Nearly always.** A single large isometric illustration (SVG or a big AVIF) inside a
viewport you pan and scale with one transform is cheap, pixel-perfect, art-directed, and works on a phone. Real
3D buys you free camera angles you probably do not need.

```css
.iso { position: relative; overflow: hidden; height: 100svh; }
.iso__world { position: absolute; transform-origin: 0 0; will-change: transform; }
```

```js
// camera = one transform on the world layer; hotspots are absolutely positioned children
const cam = { x: 0, y: 0, z: 1 };
const apply = () => gsap.set(".iso__world", { x: -cam.x * cam.z, y: -cam.y * cam.z, scale: cam.z });
function flyTo(spot) {                                  // spot = { x, y, z } in world coords
  gsap.to(cam, { ...spot, duration: 1.1, ease: "power2.inOut", onUpdate: apply });
}
```

Drive `flyTo` from scroll (one ScrollTrigger per section) **or** from hotspot clicks — pick one as primary. Mixing
both means a click fights the scroll position; if you need both, let the click scroll the page to that section and
have scroll remain the single source of truth.

**Asset list:** one isometric scene drawn to a fixed projection (2:1 is standard), hotspot coordinates in world
space, and a detail panel per hotspot. If the scene will change (plots sold, phases built), ask who re-draws it —
an illustration that goes stale is worse than a table.
**Key values:** projection 2:1, zoom range 1–2.5×, fly 0.9–1.4 s `power2.inOut`, hotspot hit area ≥ 44 px,
scene width 3000–5000 px for a full-screen pan (SVG if line art, AVIF if painted).
**The trap:** scroll-jacking the pan and also allowing free drag. The camera then has two owners and ends up
somewhere neither the reader nor the design intended, usually off the scene. One owner; clamp the camera to the
scene bounds (rubber-band at the edge rather than hard-stopping — `motion-effects-catalog` → `references/motion-effects-catalog/pointer-and-physics.md`).
**Accessibility:** the hotspots are real `<button>`s or links in a list, tabbable in a sensible order, each opening
the same detail panel the click does. The whole thing must be usable as that list with the camera never moving.
Reduced motion → `flyTo` sets the camera instantly (duration 0).
**Budget:** one image and one transform — cheap at runtime. The risk is a 6 MB PNG: export AVIF, and ship a
cropped mobile scene rather than the full plan scaled down to illegibility.

---

## Pull-back reveal

**What it is:** you start inside a detail — a weld, a bolt, a brush stroke — and as you scroll the camera pulls
back until the detail is revealed as part of something much larger. "This bolt is in this beam is in this bridge."

**Worth it when** scale *is* the message: craft inside magnitude, or a single component inside a system. It is the
cheapest of the three here and the one with the clearest payoff.
**Not worth it when** the two ends are not surprising together. If the wide shot is what the visitor expected,
there is no reveal, only a slow zoom.

**Build it with nested layers at fixed scale ratios.** Each layer is one image, scaled and faded as the scroll
progresses; the layer you are "inside" is scaled far up and fades out as the next one reaches 1×.

```js
// three scales: detail (1) -> component (2) -> whole (3)
const tl = gsap.timeline({
  scrollTrigger: { trigger: ".pull", start: "top top", end: "+=280%", pin: true, scrub: 0.6,
                   anticipatePin: 1, invalidateOnRefresh: true },
});
tl.fromTo(".pull__l1", { scale: 1,  autoAlpha: 1 }, { scale: 0.18, autoAlpha: 0, ease: "none" }, 0)
  .fromTo(".pull__l2", { scale: 5,  autoAlpha: 0 }, { scale: 1,    autoAlpha: 1, ease: "none" }, 0)
  .fromTo(".pull__l2", { }, { scale: 0.2, autoAlpha: 0, ease: "none" }, 1)
  .fromTo(".pull__l3", { scale: 5,  autoAlpha: 0 }, { scale: 1,    autoAlpha: 1, ease: "none" }, 1);
```

Keep the **same scale ratio between every step** (here ×5) or the pull-back accelerates visibly and reads as a
mistake. Each layer needs its own resolution for the moment it is at 1× — do not scale one huge image, or the
detail end is soft and the wide end is a 12 MB download.

**Asset list:** one photograph (or render) per scale, shot or composed so the previous layer sits exactly where
the next one's detail is. This alignment is the whole illusion and it is a photography/retouching job, not a code
job. Three scales is the sweet spot; four is hard to align and doubles the weight.
**Key values:** 3 scales, ratio ×4 to ×6 per step, `end: "+=250%"` to `"+=320%"`, `scrub: 0.5–0.8`, `ease: "none"`
throughout (a scrubbed reveal must be linear), crossfade overlapping the scale change, not after it.
**The trap:** the handoff. If layer 2 fades in before it is aligned with layer 1's position, the viewer sees a
cut rather than a continuous pull-back. Test by stepping `tl.progress()` in 0.02 increments and looking for the
frame where the image jumps — that frame is the bug, every time.
**Accessibility:** this one pins, so it owes a skip link. Reduced motion → show the three stills stacked with
captions ("the weld", "the beam", "the bridge"), which is also the no-JS version and is genuinely good. Each
image has alt text naming its scale.
**Budget:** three AVIFs sized to their 1× moment, preload layer 1 only, `decode()` layer 2 when the trigger
enters. Pin + scrub of transforms is cheap; the download is not.
