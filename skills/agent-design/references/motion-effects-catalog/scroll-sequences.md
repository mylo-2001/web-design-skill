# Scroll sequences and 3D objects

Image sequence, 3D product flip. Pin/scrub options: `gsap-scrolltrigger`. Real 3D scenes (GLB, orbit, lighting):
the `threejs-*` skills. Two-face card flip is **not** here — that is `transitions.md` §Flip.

**Both effects in this file are expensive and both hijack scroll or input.** Use at most one per site, above the
fold or in one dedicated section, and only when the subject genuinely has to be seen from more than one angle.
If a plain video or a three-image gallery answers the same question, ship that instead.

---

## Image sequence

**Looks like:** a product turns, a building rises, a machine assembles — driven by scroll position. Real photo
frames drawn to a canvas, one frame per scroll step.

**Use for:** a hero product turntable, a build-progress timelapse (foundation → frame → finished), a mechanism
explaining itself. Photoreal, which is exactly what CSS 3D cannot do.
**Avoid:** when a `<video>` would do (an H.264/AV1 clip of the same motion is usually 5–20× smaller than the
frames); sequences over ~150 frames; full-resolution frames on mobile; any sequence whose content is text.

**Recipe — preload, pin, scrub an index, draw to canvas:**

```html
<section class="seq"><canvas class="seq__c" aria-hidden="true"></canvas></section>
```

```js
const COUNT = 90;
const src = (i) => `/seq/frame-${String(i + 1).padStart(4, "0")}.webp`;
const c = document.querySelector(".seq__c"), ctx = c.getContext("2d", { alpha: false });
const frames = [], state = { i: 0 };

function fit() {                                  // cover maths, DPR-capped
  const dpr = Math.min(devicePixelRatio || 1, 2);
  c.width = c.clientWidth * dpr; c.height = c.clientHeight * dpr;
  draw();
}
function draw() {
  const img = frames[Math.round(state.i)];
  if (!img || !img.complete) return;
  const s = Math.max(c.width / img.width, c.height / img.height);
  const w = img.width * s, h = img.height * s;
  ctx.drawImage(img, (c.width - w) / 2, (c.height - h) / 2, w, h);
}

async function preload() {                        // first frame blocking, rest in the background
  for (let i = 0; i < COUNT; i++) {
    const img = new Image();
    img.src = src(i);
    img.decoding = "async";
    frames[i] = img;
    if (i === 0) { await img.decode().catch(() => {}); draw(); }
  }
}

preload();
new ResizeObserver(fit).observe(c);
mm.add({ motion: "(prefers-reduced-motion: no-preference)" }, () => {
  gsap.to(state, {
    i: COUNT - 1, ease: "none", onUpdate: draw,
    scrollTrigger: { trigger: ".seq", start: "top top", end: "+=250%", pin: true, scrub: 0.5,
                     anticipatePin: 1, invalidateOnRefresh: true },
  });
});
```

On reduced motion the `mm.add` block never builds, so the canvas keeps the single first frame already drawn —
that is the static fallback, and it costs one image.

**Key values:** 48–120 frames (90 is a good turntable), `end: "+=200%"` to `"+=300%"` of viewport height,
`scrub: 0.3–0.8` (numeric scrub smooths the index, which hides frame-rate jitter), frames as WebP/AVIF at the
largest size actually displayed, total payload budget **under ~3 MB** — above that, halve the count and let
`scrub` interpolate.
**Performance:** HIGH, and the risk is the download, not the draw. Serve a mobile set at half the frames and half
the width (`matchMedia` picks the manifest). `ctx.getContext("2d", { alpha: false })` avoids per-frame
compositing of transparency. Never swap `<img src>` per frame — it flickers and re-decodes. `img.decode()` before
the first draw prevents a blank first paint. Cap DPR at 2.
**Accessibility:** `aria-hidden` on the canvas; the information must also exist as text or a caption next to it,
because the sequence is unreachable by keyboard and absent under reduced motion. Pinning is scroll hijacking —
keep the pin under ~3 viewport heights so a user scrolling past is not trapped, and never pin on touch if the
section is long.
**Video:** this effect *is* a video played by scroll. In Remotion/HyperFrames just render the frames on the
timeline — no canvas, no scrub.

---

## 3D product flip

**Looks like:** an object rotates in depth to show another side — spun by scroll, a click, or a drag.

**Choose the cheapest layer that answers the need:**

| Need | Approach | Cost |
|---|---|---|
| Two faces, front ↔ back | `rotateY(180deg)` card flip → `transitions.md` §Flip | low |
| A few fixed angles, photoreal | **image sequence** above, stepped | med (payload) |
| Continuous spin of a boxy object, flat colours | **CSS 3D faces** (below) | low |
| User must orbit, zoom, change material | real 3D (`<model-viewer>`, three.js) → `threejs-*` | high |

**Recipe — CSS 3D, click/scroll-driven spin:**

```css
.prod { perspective: 1400px; }
.prod__obj { position: relative; transform-style: preserve-3d; transition: transform 800ms cubic-bezier(.22,1,.36,1); }
.prod__face { position: absolute; inset: 0; backface-visibility: hidden; }
.prod__face--front { transform: rotateY(0deg)   translateZ(60px); }
.prod__face--right { transform: rotateY(90deg)  translateZ(60px); filter: brightness(.88); }
.prod__face--back  { transform: rotateY(180deg) translateZ(60px); filter: brightness(.78); }
.prod__face--left  { transform: rotateY(270deg) translateZ(60px); filter: brightness(.88); }
```

```js
const obj = document.querySelector(".prod__obj");
let angle = 0;
document.querySelector(".prod__next").addEventListener("click", () => {
  angle += 90;
  obj.style.transform = `rotateY(${angle}deg)`;      // accumulate, never modulo - no backwards snap
});
```

The per-face `brightness()` is not decoration: without shading, a rotating CSS box reads as flat paper. Add one
`translateZ` half-depth offset per face and keep `backface-visibility: hidden` or rear faces bleed through.

**Drag variant:** accumulate `angle += dx * 0.5` on `pointermove` while a pointer is down, then snap to the
nearest 90° on release with a spring (`pointer-and-physics.md` §Spring physics). Use `setPointerCapture` so the
drag survives leaving the element, and `touch-action: none` on the object so a horizontal drag does not scroll
the page.

**Key values:** perspective 1000–1600 px for a large object (smaller perspective = more distortion), 0.6–1.0 s
per 90–180°, `cubic-bezier(.22,1,.36,1)` or `power2.inOut`, drag sensitivity 0.3–0.6°/px, snap on release.
**Performance:** CSS 3D is transform-only and cheap, but every face is a composited layer — keep it to 4–6 faces
and do not nest a tilt or parallax inside. A GLB is the opposite trade: compress with Draco/KTX2, lazy-load on
`IntersectionObserver`, and dispose the renderer when the section leaves the viewport (`threejs-*` covers this).
**Accessibility:** never drag-only. Ship buttons (or a segmented control) for each angle, label them
("front", "side", "back"), and make arrow keys rotate when the object has focus. Reduced motion → switch angles
with a 150 ms crossfade instead of rotating. Each face that carries information needs its own text equivalent.
**Video:** Remotion → `rotateY(${interpolate(frame, [0, 60], [0, 360])}deg)` with `perspective` on the parent and
per-face brightness as above; for anything photoreal, render the real sequence and use it as frames.
