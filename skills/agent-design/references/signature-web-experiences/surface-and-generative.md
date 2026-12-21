# Surface and generative looks

Paper cutout collage, point cloud portrait, liquid gradient. Shader and particle mechanics: `threejs-shaders`,
`threejs-geometry`. Cheap CSS equivalents and the cost table: `motion-effects-catalog` →
`references/motion-effects-catalog/a11y-and-performance.md`. Visual language: `high-end-visual-design`.

**What these three have in common:** the *look* is the idea, so the whole risk is that the look costs more than
it returns. All three have a static version that is nearly as good, which makes them the safest concepts in this
skill to start and the easiest to over-build. Export the static version first and keep it as the fallback — you
need it for reduced motion and no-WebGL anyway, so it is never wasted work.

---

## Paper cutout collage

**What it is:** everything looks cut from paper and layered — torn or rough edges, visible paper grain, small
rotations, soft offset shadows, and a little parallax between the layers.

**Worth it when** the brand wants warmth, craft, hand-made, editorial, sustainability, or children. It is the
cheapest concept here with the highest craft-per-euro, and it survives on a phone untouched.
**Not worth it when** the brand is precision and engineering — paper reads as soft, and a construction or
industrial brand usually wants the opposite (see `motion-effects-catalog` §Brand voice check).

**Build it with four ingredients and no library:**

```css
.cut {                                   /* one cut-paper layer */
  --rot: -1.2deg;
  transform: rotate(var(--rot));
  filter: drop-shadow(0 6px 10px rgb(0 0 0 / .18));     /* follows the torn edge, unlike box-shadow */
  -webkit-mask-image: url("/edge-torn.svg");            /* the torn edge, as a mask */
          mask-image: url("/edge-torn.svg");
  mask-size: 100% 100%;
}
.cut::after {                            /* paper grain, one tiling texture for the whole site */
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: url("/paper-grain.avif") repeat; mix-blend-mode: multiply; opacity: .35;
}
```

1. **Rotations:** ±0.5° to ±2°, *different per layer*, never 0 and never the same twice — identical rotation
   reads as a mistake, varied rotation reads as hand-placed.
2. **Edges:** one SVG mask per edge shape, 3–5 shapes reused across the site. Hand-drawn beats generated noise.
3. **Shadows:** `drop-shadow` (not `box-shadow`) so the shadow follows the torn silhouette. Short, soft, slightly
   warm — paper does not float.
4. **Grain:** one tiling texture at low opacity in `multiply`, applied to layers rather than the page, so text
   stays crisp.

Add at most **one** parallax pair (`motion-effects-catalog` → `references/motion-effects-catalog/depth-and-particles.md`) — the background sheet
drifting 10 % against the foreground is the whole illusion of depth, and a third moving layer kills it.

**Asset list:** 3–5 torn-edge SVGs, one paper grain texture, a palette of 3–4 paper tones. Illustration time:
days, not weeks. This is the one concept here whose assets a designer can produce without a specialist.
**Key values:** rotation ±0.5–2°, `drop-shadow` 4–10 px blur at 0.12–0.2 alpha, grain opacity 0.25–0.4, parallax
travel ≤ 12 %, 2–4 layers per composition.
**The trap:** `filter: drop-shadow()` on many large elements. It is a filter, so it rasterises — 20 shadowed
layers on a page will cost you frames on a phone. Use it on the few layers whose edge is actually torn, and plain
`box-shadow` everywhere the edge is straight.
**Accessibility:** decorative throughout; text sits in normal HTML on top, never inside the artwork. Watch
contrast — a `multiply` grain over a mid tone drags text contrast below 4.5:1 faster than it looks. Reduced
motion → drop the parallax; the collage is static and loses nothing.
**Budget:** AVIF/WebP textures, SVG masks subset and inlined if small. Cheap.

---

## Point cloud portrait

**What it is:** a face, object or logo made of thousands of points that assemble out of chaos, breathe, react to
the pointer and disperse again.

**Worth it when** you have exactly one hero moment and the brand is data, scanning, AI, surveying or precision —
a point cloud is literally what a laser scanner produces, which makes it honest for surveying and as-built work
rather than decorative.
**Not worth it when** there is no single subject worth that much attention, or when the subject is a real
person's face and you do not have explicit permission to use it this way. A recognisable face rendered as data is
a strong statement about that person; get it in writing.

**Build it:** sample the subject once, offline, into a positions array; render with one `THREE.Points` and a
custom shader. Never animate points as DOM nodes or individual meshes.

- **Source A — image sampling (cheapest, 2D).** Draw the image to an offscreen canvas, read pixels, keep one
  point per n-th pixel above a brightness threshold, with the pixel's colour. A few hours of work, and it runs as
  2D canvas without WebGL at all for a few thousand points.
- **Source B — a real scan or model.** Sample a mesh's surface (`MeshSurfaceSampler`) or load an actual `.ply`
  point cloud. Required if the point cloud must be the real scanned object.

Animate **in the vertex shader**, not on the CPU: push a `aTarget` and a `aRandom` attribute per point, and lerp
between the chaos position and the target with a uniform `uProgress` the scroll or a timeline drives. Pointer
interaction is a uniform `uMouse` with a radius falloff. This keeps 100 k points at 60 fps where a per-point JS
loop dies at 5 k.

**Asset list:** one high-contrast source image or one scan, plus a decision about colour (sampled from the image,
or a single brand colour — sampled looks photographic, single-colour looks designed).
**Key values:** 20 k–120 k points, point size 1.5–3 px with `sizeAttenuation`, chaos radius 2–4× the subject,
assemble over 1.2–2.5 s or a scroll range, pointer repel radius 0.15–0.3 of the subject width, additive blending
with low alpha so density reads as tone.
**The trap:** the subject stops being readable. A point cloud of a face needs enough points *and* enough contrast
in the source, or it is grey noise that the designer recognises only because they know what it is. Test it by
showing someone the still, with no context, and asking what it is.
**Accessibility:** `aria-hidden` on the canvas and a real `<img>` or text alternative for the subject — the
portrait is information. No-WebGL fallback: the source image, treated (duotone, halftone). Reduced motion → the
assembled state, static, no breathing. Keep brightness modest; a dense bright cloud on dark flickers at the
pixel level and is uncomfortable to read against.
**Budget:** one draw call, one buffer, one shader — cheap *at runtime* once built. The cost is build time and the
three.js payload; load it on `IntersectionObserver` and dispose on leave.

---

## Liquid gradient

**What it is:** a slow, soft, moving colour field — mesh gradient, flowing metal, oil-on-water — used as a hero
or section background.

**Worth it when** the page needs atmosphere and you have nothing to photograph: SaaS, AI, energy, finance. The
cheapest "designed" background there is.
**Not worth it when** there is real work to show. A photograph of what you built beats any gradient for a
company whose product is physical.

**Three implementations. Start at the top and stop when it looks right:**

| Route | Cost | Looks | Use when |
|---|---|---|---|
| **A static export** (PNG/AVIF of a mesh gradient) | ~1 hour | identical in a screenshot | the motion is not the point — which is most of the time |
| **CSS blurred blobs** | half a day | soft, slightly fake | you need subtle movement and zero dependencies |
| **WebGL fragment shader** | 1–3 days | the real thing: fluid, grain, dithering | the background is a brand element |

**Route B — CSS, no dependency:**

```css
.lg { position: relative; overflow: hidden; isolation: isolate; background: #0b1220; }
.lg__blob { position: absolute; width: 60vmax; aspect-ratio: 1; border-radius: 50%;
            filter: blur(80px); opacity: .55; will-change: transform; }
@media (prefers-reduced-motion: no-preference) {
  .lg__blob { animation: drift 28s ease-in-out infinite alternate; }
}
@keyframes drift { to { transform: translate3d(12vmax, -8vmax, 0) scale(1.25); } }
```

Three or four blobs in brand colours, each with a different duration (23 s, 28 s, 34 s — primes keep them from
re-syncing) and a different path. Add a grain overlay (`background-image` noise at 3–6 % opacity) — grain is what
removes the banding that gives a CSS gradient away.

**Route C — shader.** Fragment shader over a full-screen quad: layered simplex/curl noise driving a colour ramp,
plus dithering. This is the only route that gets liquid metal, glass and fluid right. Ready-made, copy-paste
shader backgrounds with React/HTML variants and MP4 exports are at **scrollshaders.com** (listed in `design-sources`; re-check it there before use);
take the shader and swap the ramp for your palette rather than shipping someone's colours.

**Key values:** 3–4 colour stops from the brand palette plus one accent; movement period 20–40 s (anything faster
reads as a screensaver); blur 60–120 px on CSS blobs; grain 3–6 %; dithering on in a shader or you will see
banding on dark gradients on 8-bit panels.
**The trap:** `filter: blur()` across a full-bleed element, animated, on a phone — it rasterises a huge surface
every frame and is the most common cause of a janky hero. Measure it. If it costs frames: shrink the blurred
layer and scale it up with a transform, or ship the static export (Route A) on mobile and keep motion for
desktop.
**Accessibility:** decorative, `aria-hidden`. Text over it needs a solid or scrim layer to hold 4.5:1 at *every*
point of the animation — check the worst frame, not the first. Reduced motion → the static export; the loop is
over 5 s and unending, so it must stop under `reduce` (WCAG 2.2.2). Keep luminance change gentle: no part of the
loop should pulse.
**Budget:** Route A is one image. Route B is free but costs GPU fill rate. Route C is one quad and one shader —
cheap once compiled, but it brings a WebGL context: lazy-init on `IntersectionObserver`, pause on
`visibilitychange`, and dispose when the section leaves.
