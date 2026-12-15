# Pointer and drag as the interface

X-ray cursor, draggable 3D gallery. The underlying micro-effects (cursor reveal, spring physics, inertia):
`motion-effects-catalog` → `references/motion-effects-catalog/pointer-and-physics.md`. Drag/inertia plugin API: `gsap-plugins`.

**The rule both concepts live under:** a pointer and a drag are *input capabilities*, not guarantees. Roughly
every visitor on a phone has no hover, every keyboard user has no drag, and a share of desktop visitors use a
trackpad where a long drag is awkward. So each concept here is specified as **two interfaces over one state**:
the pointer one and a plain one (buttons, links, arrow keys) that reaches every state the pointer can. Build the
plain one first — it is also the no-JS version and the reduced-motion version, so it pays for itself three times.

---

## X-ray cursor

**What it is:** the cursor is a window into the layer beneath the surface. Move it over a finished facade and you
see the steel frame; over a wall and you see the pipes; over a render and you see the photograph of the built
thing.

This is the content-led version of **cursor reveal** (`references/motion-effects-catalog/pointer-and-physics.md` has the mechanism). The concept is
not the circle — it is *that the two layers are the same subject in two states*, and that the pairing is the
argument you are making: "what we promised / what we delivered", "what you see / what holds it up".

**Worth it when** you own both layers and they are registered to each other: the same frame, the same lens, the
same crop. For construction and manufacturing this is the single highest-return concept on the list, because the
hidden layer is genuinely the value.
**Not worth it when** the under-layer is a stock wireframe or a filter of the top layer. A blue-tinted copy of the
same photo reveals nothing and the visitor knows it immediately.

**Build it:**

1. **Before/after slider first** (the substitute). A draggable vertical divider over the two images: works on
   touch, works by keyboard with arrow keys on a `<input type="range">`, no cursor needed, and it lets a visitor
   *park* the comparison — which the cursor version never does.
2. **Add the x-ray cursor as the pointer-only enhancement** over the same markup, using the `clip-path: circle()`
   recipe in `references/motion-effects-catalog/pointer-and-physics.md`.

```html
<figure class="xray">
  <img class="xray__surface" src="facade.avif"  alt="The finished facade from the street">
  <img class="xray__inside"  src="frame.avif"   alt="The steel frame behind the same facade">
  <input class="xray__slider" type="range" min="0" max="100" value="50"
         aria-label="Reveal the structure behind the facade">
</figure>
```

The slider drives a `--split` custom property (an `inset()` clip) and is the only control on touch and by
keyboard; on `(pointer: fine)` the slider is hidden and `--r`/`--x`/`--y` drive a `circle()` clip instead. One
state, two interfaces.

**Asset list:** two images of the same subject from the same position. If they are a render and a photo, the
render must be re-cropped to the photo's lens — this is a retouching job and it is where the concept is won or
lost. Allow for it.
**Key values:** reveal radius 140–220 px, follow 0.25–0.4 s `power3.out`, a 1–2 px outline on the circle so it
reads as a lens rather than a glitch, and a one-time hint ("move your cursor") that disappears after first move.
**The trap:** making it the only route to the hidden layer. If a visitor on a phone can never see the steel
frame, the best thing about the project is invisible to half the audience. The slider fixes this; a caption
naming both layers fixes the screen-reader case.
**Accessibility:** both `<img>`s carry real alt text describing *their own* state. The slider is a native range
input, so it is keyboard- and AT-operable for free. Reduced motion → keep the reveal, drop the easing.
**Budget:** two AVIFs at display size. Trivial at runtime; `clip-path: circle()` is a cheap clip.

---

## Draggable 3D gallery

**What it is:** your work arranged on a ring, cylinder or arc in depth; you grab it and spin, it carries momentum
and settles. The item at the front is the focused one.

**Worth it when** the set is small (8–20), uniformly shaped, and *visual* — photographs of finished projects,
product shots, posters. The ring makes the collection feel like an object, which a grid never does.
**Not worth it when** items have different aspect ratios or need titles, dates and tags visible at once. A ring
hides most of the set at all times, which is the opposite of what a browsing user wants from a catalogue.

**Build it with CSS 3D, not WebGL.** A ring of `n` panels is `n` divs with `rotateY(i * 360/n) translateZ(R)`.
One transform on the parent spins the whole thing; the browser composites it.

```css
.ring { perspective: 1400px; }
.ring__stage { position: relative; transform-style: preserve-3d; will-change: transform; }
.ring__item { position: absolute; inset: 0; backface-visibility: hidden; }
```

```js
const n = items.length, R = 520, step = 360 / n;
items.forEach((el, i) => gsap.set(el, { rotationY: i * step, z: R, transformOrigin: `50% 50% ${-R}px` }));

let angle = 0;
const spin = gsap.quickTo(".ring__stage", "rotationY", { duration: 0.6, ease: "power3.out" });

Draggable.create(".ring__hit", {                      // an invisible full-size drag surface
  type: "x", trigger: ".ring__hit", inertia: true, dragResistance: 0.35,
  onDrag()  { angle = this.startAngle - this.x * 0.25; spin(angle); },
  onPress() { this.startAngle = angle; },
  onDragEnd() { snap(); },
});
function snap() {                                      // settle on the nearest item, keep the focus in sync
  const i = Math.round(-angle / step);
  angle = -i * step;
  gsap.to(".ring__stage", { rotationY: angle, duration: 0.5, ease: "power2.out" });
  focusItem(((i % n) + n) % n);                        // updates aria-current and the caption
}
```

`Draggable` + `InertiaPlugin` give the throw and the settle for free; `dragResistance` stops a flick from
spinning for five seconds. Rubber-band rather than hard-stop if the gallery is an **arc** rather than a closed
ring (`motion-effects-catalog` → `references/motion-effects-catalog/pointer-and-physics.md` §Spring physics).

**Asset list:** 8–20 images at one aspect ratio, cropped to the same subject size, plus a caption per item. The
uniformity is a design constraint, not a nice-to-have: one odd crop makes the ring look broken.
**Key values:** 8–20 items, radius 420–620 px, perspective 1200–1600 px, drag 0.2–0.3°/px,
`dragResistance` 0.3–0.4, snap 0.45–0.6 s `power2.out`, items behind the halfway point dimmed
(`filter: brightness(.6)`) so the front one is obviously the subject.
**The trap:** drag-only. No prev/next buttons, no arrow keys, no deep link — so the gallery cannot be linked to,
tabbed through, or used on a trackpad without pain. Add `<button>` prev/next, bind `ArrowLeft`/`ArrowRight`, and
reflect the focused item in the URL hash.
**Accessibility:** the items are a real list of links in the DOM; the ring is a presentation layer over it. Mark
the front item `aria-current="true"` and keep its caption in a live region so a screen-reader user hears the
change. `touch-action: pan-y` on the drag surface so a vertical swipe still scrolls the page — getting this wrong
traps the user on your gallery. Reduced motion → snap with no inertia, or fall back to the snap-scroll carousel.
**Budget:** every panel is a composited layer, so cap the item count and do not nest tilt or parallax inside.
Lazy-load everything except the three front items; a 20-image ring that loads eagerly is a 6 MB hero.
