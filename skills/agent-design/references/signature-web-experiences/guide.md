# Signature web experiences

Ten concepts at the scale of a whole scene or page, not a micro-interaction. Each one is a *production decision*
before it is a technique: the cheap version of most of them reads 80% as well as the expensive version to
everyone except the person who built it.

**Not repeated here (read those skills instead):**
- Named micro-effects, their recipes and reduced-motion fallbacks → `motion-effects-catalog`
- ScrollTrigger pin/scrub/batch, Lenis wiring → `gsap-scrolltrigger`, `scroll-effects`
- Real 3D: loaders, materials, lighting, disposal, performance → `threejs-*` (`threejs-fundamentals` first)
- Easing tables, durations, press states → `emil-design-eng`, `ui-animation-principles`
- Visual language, typography, layout craft → `high-end-visual-design`, `awwwards`, `refero-design`

## The ten, with a verdict

Effort: days of build. Risk = chance it ships worse than a plain page (perf, a11y, content that cannot be read).

| Concept | In one line | Effort | Risk | Best fit | Cheaper substitute that usually wins | Reference |
|---|---|---|---|---|---|---|
| Scroll-driven comic | Panels advance as you scroll, telling a story | 3–8 d | med | process, how-it-works, brand story | panel stack with fade-ups and sticky captions | scroll-narrative |
| Isometric flyover | Camera pans/zooms over an isometric scene, stopping on hotspots | 4–10 d | med | a site plan, a portfolio map, a product line | one isometric illustration with clickable hotspots | scroll-narrative |
| Pull-back reveal | A detail turns out to be part of something far bigger | 2–5 d | low–med | hero, "from a bolt to a bridge" | three stills at three scales, cross-faded | scroll-narrative |
| X-ray cursor | The cursor reveals the structure under the surface | 1–3 d | low | render vs built, inside a wall/machine | before/after slider | pointer-and-drag |
| Draggable 3D gallery | A ring of images you spin by dragging | 2–5 d | med | a small, visual portfolio (8–20 items) | horizontal snap-scroll carousel | pointer-and-drag |
| Walk-in showroom | You move through a real interior | 1–4 d (panorama) · 15–40 d (real-time 3D) | med · high | property, showroom, finished interiors | a 360° panorama tour, or 6 good photos | navigable-3d |
| Drivable world | You steer a vehicle through a small world to navigate | 20–60 d | **very high** | a campaign/game, never a business site | isometric flyover with hotspots | navigable-3d |
| Paper cutout collage | Layered paper: torn edges, offset shadows, slight rotation | 2–4 d | low | editorial, craft, sustainability, children | the same layers, static, with one parallax pair | surface-and-generative |
| Point cloud portrait | A face or object made of thousands of points that assemble | 4–10 d | high | a single hero moment, tech/data brands | a duotone photo with a dot-screen texture | surface-and-generative |
| Liquid gradient | A slow, blurred, moving colour field | 0.5–3 d | low–med | hero background, SaaS, AI, energy brands | a static mesh-gradient image (one export) | surface-and-generative |

## Decision rules — apply before any of this is built

1. **Name the job the concept does.** "Wow" is not a job. "Make a buyer believe the finished flat will look like
   the render" is — and that job picks the x-ray cursor over the drivable world in one sentence. If no sentence
   survives, build the plain page.
2. **Price the content, not the code.** Nine of the ten need assets that do not exist yet: panels drawn,
   isometric scenes illustrated, three scales photographed, an interior scanned, a model made. The build is
   usually the smaller half. Ask who is producing the assets and by when *before* agreeing to the concept.
3. **One main signature effect per page, at most two supporting.** A second main one does not double the
   impression, it halves the first and doubles the budget. Everything else is then deliberately quiet.
4. **The plain route must exist and be complete.** Every concept here is an enhancement over a page that works
   with no JS, no pointer, no WebGL and no motion. If the information lives only inside the experience, the
   experience is the site, and it will fail for a share of real visitors on principle.
5. **Set the kill criteria with the client up front:** a performance budget (e.g. LCP under 2.5 s on a mid
   Android over 4G), a weight budget, and the date at which an unfinished concept is cut rather than shipped
   thin. Written down, these are the only thing that stops a half-built signature going live.
6. **Measure the honest baseline first.** Build the cheap substitute from the table in a day, show it, and ask
   whether the expensive version is still wanted. It often is not — and when it is, that answer is now evidence.
7. **Mobile is the primary case, not the degraded one.** Drag, hover and WebGL all behave differently or not at
   all on a phone. Decide what the phone gets *first*; a desktop-only signature is a desktop-only site.

## The floor every one of them must clear

- **Reduced motion** (`prefers-reduced-motion: reduce`): a static, composed frame that still tells the story —
  not a blank container. Designed, not generated by switching motion off.
- **Keyboard and screen reader:** every hotspot, panel, gallery item and angle reachable by Tab with a visible
  focus ring, named in text. Drag-only, hover-only and scroll-only are each a failure.
- **Weight and first paint:** lazy-load the experience below a fast first paint; never block LCP on a model,
  a frame sequence or a shader. Load on `IntersectionObserver`, and tear it down when it leaves.
- **An exit:** a skip link past any pinned or hijacked section, and a conventional nav that does not depend on
  the experience.
- **No strobing, no uncontrolled loops over 5 s** (WCAG 2.2.2, 2.3.1), nothing that moves while a user is
  trying to read text on top of it.

## References — read when …

- `references/signature-web-experiences/scroll-narrative.md` — **read when** scroll position drives a story: scroll-driven comic, isometric
  flyover, pull-back reveal. Covers pin budgets, panel pacing, asset scales and the reading-vs-scrolling conflict.
- `references/signature-web-experiences/pointer-and-drag.md` — **read when** the pointer or a drag is the interface: x-ray cursor,
  draggable 3D gallery. Covers layer construction, inertia, and the keyboard equivalent each one needs.
- `references/signature-web-experiences/navigable-3d.md` — **read when** the user moves through a space: walk-in showroom, drivable world.
  Covers panorama vs real-time 3D, asset pipelines, budgets, and when to refuse.
- `references/signature-web-experiences/surface-and-generative.md` — **read when** the look is the idea: paper cutout collage, point cloud
  portrait, liquid gradient. Covers layering, sampling, shader vs CSS, and the cost of `filter: blur()`.

## Related skills

`motion-effects-catalog` (the micro-effects these scenes are built from) · `scroll-effects` + `gsap-scrolltrigger`
(scroll mechanics) · `threejs-fundamentals` → `threejs-loaders`/`threejs-materials`/`threejs-postprocessing`
(real 3D) · `high-end-visual-design`, `awwwards`, `refero-design` (visual reference) · `frontend-a11y`
(the floor above) · `web-quality-skills:core-web-vitals` (the budget) · `emil-design-eng` (restraint).
