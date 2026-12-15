# More scenes — components and website effects (added 2026-12-09)

Seven components (Dot Matrix Reveal, Particle Morph, Rift Transition, Grid Collage, Book Flip, Warped Grid,
Walkthrough Zoom) and seven website effects (Liquid Cursor Reveal, 3D Page Flythrough, Particle Disintegration,
Genie Scroll, Hyperspace Tunnel, Cylinder Carousel, Agentic Build). Every rule in SKILL.md applies: content
readable at first paint, one signature scene per viewport, scrubbed = linear, static layout is the base,
pointer effects inside `(hover: hover) and (pointer: fine)`, canvas/GL decorative and `aria-hidden`, budget first.
Durations, easing and stagger for any UI-like part come from `emil-design-eng`; none are restated here.

**Honest default for an internal app (app UI, dashboard, back office): you rarely need any of these.** They are
public-site, one-per-page material. The few in-app exceptions are named in each entry ("app UI:"); everywhere else
the answer for an app screen is the cheaper substitute.

## Selection table

| Scene | Kind | Build | Effort / risk | Construction fit | app UI |
|---|---|---|---|---|---|
| Dot Matrix Reveal | component | canvas 2D (CSS mask for small) | low-medium / low | good | login / empty state only |
| Particle Morph | component | canvas/GL points | high / high | fair | no |
| Rift Transition | component | clip-path halves or GL | medium / medium | fair | no |
| Grid Collage | component | CSS grid + GSAP Flip, scrub | medium / low | strong | no |
| Book Flip | component | CSS 3D leaves (curl = GL/library) | medium / medium | good (brochure) | no |
| Warped Grid | component | canvas lines or GL plane | medium / medium | fair | no |
| Walkthrough Zoom | component | nested images, scrub | medium / low | strong | no |
| Liquid Cursor Reveal | effect | mask canvas + GL or SVG | medium / medium | good | no |
| 3D Page Flythrough | effect | three.js camera path | very high / very high | fair | no |
| Particle Disintegration | effect | canvas snapshot → particles | high / high | poor | no |
| Genie Scroll | effect | GL plane (CSS strips cheap) | high / high | poor | no |
| Hyperspace Tunnel | effect | canvas 2D / GL | low-medium / high (cliché) | poor | no |
| Cylinder Carousel | effect | CSS 3D ring | medium / medium | good | no |
| Agentic Build | effect | DOM states + log | medium / medium | fair (public), real only in-app | yes, if it shows real steps |

---

## Components

### Dot Matrix Reveal
**Looks like:** an image, logo or headline emerges from a regular grid of dots: dots grow or light up from a
wave front (an edge, the centre, the pointer) until the halftone resolves into the picture.
**Use when:** a hero or section intro wants a technical, "printed" or "surveyed" feel; a login or empty-state
background (dim). **Avoid:** over photos of people (halftone faces read as surveillance), behind body text.
**app UI:** acceptable as a very dim static or once-only background on login/empty states (`design-terms` #202 lit
dot grid is the calmer version).
**Effort / risk:** low-medium. Low cheap-risk if the palette is two brand colours.
**Build:** sample the image's luminance on a grid (offscreen canvas, `getImageData`); each dot's radius =
luminance × reveal, where reveal = clamp((progress − distance-from-origin / maxDistance) × k). Draw with canvas
2D `arc` or one `fillRect` per dot. Small version without JS: a CSS dot pattern (`radial-gradient` tile) used as a
`mask-image` over the picture, with the mask size scrubbed by scroll.
**Performance:** one draw pass per frame only while revealing; stop the loop at progress 1 and keep the last
frame. Cap DPR (rule 7).
**Reduced motion / fallback:** the finished dotted image (or the plain image) with no reveal.
**Cheaper substitute:** a static halftone export of the image, or a mask reveal (`motion-effects-catalog`).

### Particle Morph
**Looks like:** a cloud of particles holds one shape (logo), then flows into another (a building outline, a
number, a word) as the user scrolls or clicks.
**Use when:** a story is literally a transformation (plan → building, logo → product). **Avoid:** as ambient
decoration; reads as crypto/AI template when used without a story.
**Effort / risk:** high / high cheap-risk (`motion-effects-catalog` "Particle vortex" warns about the same look).
**Build:** sample N points from each shape — SVG paths with `getPointAtLength`, text or images drawn to an
offscreen canvas and sampled — and pad both sets to the same N. Store both as attributes of one three.js `Points`
geometry (`positionA`, `positionB`) and mix in the vertex shader by a `uProgress` uniform (plus per-particle noise
offset so they do not move in lockstep). 2D canvas works up to a few thousand points.
**Performance:** GPU mixing is cheap; sampling is the cost — precompute point sets at build time (JSON) rather
than on load. Pause off-screen.
**Reduced motion / fallback:** show the final shape as an SVG/image; no particles.
**Cheaper substitute:** SVG shape morph (`motion-effects-catalog` "Shape morph") or a crossfade between two
illustrations.

### Rift Transition
**Looks like:** the current section tears open along a jagged or glowing crack; the two halves part and the next
section shows through the rift.
**Use when:** one dramatic section change on a campaign page (demolition, "breaking ground"). **Avoid:** page
navigation on every route; anything frequent; serious B2B pages where it reads as gaming.
**Effort / risk:** medium / medium.
**Build:** duplicate the outgoing section into two layers with complementary `clip-path: polygon(...)` shapes that
share one jagged edge; move the halves apart (`x`/`rotate`) scrubbed or on a timeline. Add a thin glowing line
along the edge (an SVG polyline with the same points). GL version: a fragment shader that offsets uv away from a
noise-defined line and brightens near it.
**Performance:** clip-path on two large layers is acceptable for one transition; do not combine with blur.
**Reduced motion / fallback:** plain cut or fade to the next section.
**Cheaper substitute:** diagonal shape transition (`motion-effects-catalog` "Shape transition").

### Grid Collage
**Looks like:** a dense grid of project images that rearranges, zooms or collapses: on scroll the grid expands
until one tile becomes the full-bleed hero, or tiles shuffle into a new layout when a filter changes.
**Use when:** a portfolio of many projects needs one entrance; a filterable project index. **Avoid:** fewer than
about eight images (it becomes a plain grid with extra motion).
**Effort / risk:** medium / low.
**Build:** a CSS grid of real links; for the zoom-out/zoom-in intro, pin the section and scrub a scale on the grid
wrapper around the chosen tile (transform-origin at that tile), linear (rule 3). For re-arrangement, GSAP `Flip`
(`motion-effects-catalog` "Flip"): record state, change the layout, `Flip.from`.
**Performance:** images sized and lazy-loaded with `aspect-ratio` (no layout shift); animate only `transform`.
**Reduced motion / fallback:** the static grid with all tiles visible and clickable.
**Cheaper substitute:** a plain grid with a mask reveal per row.

### Book Flip
**Looks like:** content laid out as pages that turn like a book or brochure, a leaf rotating on its spine, with a
page-curl in the rich version.
**Use when:** a company brochure, annual report or catalogue online, where the book metaphor is the content.
**Avoid:** long text the user must read and search (keep an HTML/PDF version), mobile portrait (two-page spreads
do not fit).
**Effort / risk:** medium (flat flip) to high (curl) / medium.
**Build:** each leaf is an element with two faces (`backface-visibility: hidden`, back face pre-rotated), hinged
at the spine (`transform-origin: left center`), rotated `rotateY` with `perspective` on the book. Next/previous
buttons and arrow keys drive it; drag is optional. Curl needs WebGL or a page-flip library — check its licence
(`design-sources`) before adopting.
**Performance:** only the turning leaf and its neighbours are in the DOM-rendered 3D context; images lazy.
**Reduced motion / fallback:** a paged slider (crossfade) or a single scrolling column; always offer the PDF.
**Cheaper substitute:** a horizontal snap-scroll of spreads.

### Warped Grid
**Looks like:** a blueprint-like grid of lines that bends around the cursor like a lens or gravity well, or bows
as the page scrolls; images placed on the grid distort with it.
**Use when:** an engineering/technical hero where the grid is the brand motif. **Avoid:** under text; on touch
(no pointer — use the scroll version or a static grid).
**Effort / risk:** medium / medium.
**Build:** canvas 2D: draw grid lines as polylines whose vertices are displaced by a falloff from the pointer
(`d = strength × max(0, 1 − dist / radius)` along the vector from the pointer), spring the displacement back
(`motion-effects-catalog` "Spring physics"). GL: a subdivided plane with the same displacement in the vertex
shader, grid lines drawn in the fragment shader.
**Performance:** a few hundred vertices on canvas is trivial; cache geometry, no layout reads in `pointermove`.
**Reduced motion / fallback:** the flat grid.
**Cheaper substitute:** a static grid with a cursor spotlight (`design-terms` #27) or a cursor-lit lattice (#193).

### Walkthrough Zoom
**Looks like:** scrolling zooms continuously into a scene through nested levels — site plan → building → floor →
room — each level arriving exactly where the previous one zoomed in (an "infinite zoom").
**Use when:** explaining how a project is built from the large scale to the detail; a construction or
architecture story. **Avoid:** more than four or five levels; content that does not genuinely nest.
**Effort / risk:** medium / low.
**Build:** stack the level images; each next level is positioned and sized to the exact rectangle it occupies in
the previous one. Pin the section and scrub one camera value (scale + translate toward that rectangle), linear
(rule 3); crossfade each level in as its rectangle fills the viewport. For a single transition between two images,
use `motion-effects-catalog` "Zoom through" instead.
**Performance:** large images — serve resolution per level and preload only the next level.
**Reduced motion / fallback:** the levels as a vertical sequence of images with captions.
**Cheaper substitute:** a stepped "zoom" made of plain sections, each with one image and a label.

---

## Website effects

### Liquid Cursor Reveal
**Looks like:** the pointer paints a soft, liquid-edged mask that reveals a second image under the first (render
under photo, sketch under finished building); the paint slowly dries back and the top image returns.
**Use when:** a before/after or render-vs-built moment on a public site. **Avoid:** as the only way to see the
second image; touch-first pages. Pair with the before/after slider (`effects.md`) as the keyboard/touch path.
**Effort / risk:** medium / medium.
**Build:** an offscreen mask canvas: on `pointermove`, draw soft radial blobs along the interpolated pointer path;
every frame, fade the canvas a little toward transparent (the drying). Upload the mask as a texture and mix the
two images in a fragment shader (add noise to the threshold for the liquid edge). Cheap variant: an SVG mask of
circles under a goo filter (`effects.md` "Venom button") — fine for a small area only. Related entries:
`motion-effects-catalog` "Cursor reveal" (hard-edged), `design-terms` #190 liquid reveal.
**Performance:** keep the mask canvas at reduced resolution; do not convert it to a data URL per frame.
**Reduced motion / fallback:** the before/after slider, or both images side by side.
**Cheaper substitute:** `motion-effects-catalog` "Cursor reveal" with a soft radial mask.

### 3D Page Flythrough
**Looks like:** the page is a 3D space; sections hang as panels along a path and scrolling flies the camera from
one to the next.
**Use when:** a one-off campaign or exhibition-style site where the journey is the experience. **Avoid:** any site
whose visitors come for information (contact, services, careers); SEO-critical pages.
**Effort / risk:** very high / very high (motion sickness, performance, accessibility).
**Build:** three.js scene; a `CatmullRomCurve3` camera path; scroll progress (ScrollTrigger, scrubbed, linear)
→ `curve.getPointAt(t)` for the camera and a look-ahead point for its target. Section content stays real HTML,
positioned over the canvas per stop (or `CSS3DRenderer`), never baked into textures. Cheap CSS version: sections
in a `perspective` container moved along `translateZ` by scroll.
**Performance:** lazy-load the scene after first paint; LOD and compressed textures; pause when hidden; test at
4× CPU throttle (rule 7) and on a mid phone — if it drops frames, ship the CSS version.
**Reduced motion / fallback:** ordinary stacked sections (the "static layout is the base" rule), no camera motion.
**Cheaper substitute:** `scroll-scenes.md` "Photo tunnel" or a pinned section sequence.

### Particle Disintegration ("Thanos" dissolve)
**Looks like:** an element (card, image, headline) breaks into particles that blow away and fade, leaving empty
space.
**Use when:** a playful, one-off marketing moment (a "before" image dissolving to reveal "after"). **Avoid:** as a
delete animation in an app — it is slow, it fights Undo (`design-terms` #31), and it reads as a gimmick after the
first time.
**Effort / risk:** high / high.
**Build:** rasterise the element (an image is already raster; for live DOM use the HTML-in-canvas API where
available — see Canvas UI in `design-sources` — or a DOM-to-canvas snapshot library), sample its pixels into
particles with a delay that sweeps across the element, give each a velocity from a noise field plus drift, fade
alpha; hide the real element when the sweep starts. GL `Points` past a few thousand particles.
**Performance:** the snapshot is the expensive step — take it before the effect starts, not on click.
**Reduced motion / fallback:** fade out.
**Cheaper substitute:** a mask wipe with a dithered edge (`effects.md` "Dither explosion" is the same idea,
already budgeted).

### Genie Scroll
**Looks like:** like macOS's "genie" minimise: as you scroll past, a section or image funnels down into a point
(a dock icon, a corner), its bottom pinching first.
**Use when:** a playful product page that references desktop UI. **Avoid:** construction/B2B sites; any content
the user is still reading.
**Effort / risk:** high / high.
**Build:** GL: render the section (image or HTML-in-canvas texture) on a subdivided plane; in the vertex shader,
pull each vertex horizontally toward the target x by an amount that grows with its y and with scroll progress, then
translate down. CSS approximation: slice an image into horizontal strips (background-position per strip) and
scrub `scaleX` per strip with increasing amounts — crude but dependency-free.
**Performance:** one plane, cheap once built; the texture capture is the cost.
**Reduced motion / fallback:** scale-and-fade toward the target, or no effect.
**Cheaper substitute:** "Shrinking hero" (`heroes.md`).

### Hyperspace Tunnel
**Looks like:** star streaks rushing toward the viewer (warp speed) or a tunnel of rings flying past, usually as an
intro or a transition between sections.
**Use when:** a space/tech/gaming launch. **Avoid:** almost everywhere else — it is one of the most recognised
template effects, and fast radial motion is a vestibular trigger.
**Effort / risk:** low-medium / high cheap-risk and high motion-sickness risk.
**Build:** canvas 2D: stars with x, y, z; each frame z decreases, project to screen (x/z, y/z), draw a line from
the previous projected position to the current one (the streak); respawn at the back. three.js for a tunnel of
rings or a textured cylinder with scrolling uv.
**Performance:** a few thousand stars on canvas 2D is cheap; pause off-screen and in hidden tabs.
**Reduced motion / fallback:** a static starfield or gradient; never the moving version.
**Cheaper substitute:** `scroll-scenes.md` "Photo tunnel" (content, not decoration) or a still image.

### Cylinder Carousel
**Looks like:** cards or images arranged around a vertical cylinder; drag, scroll or arrows rotate it, the front
card is in focus and the rest recede.
**Use when:** a gallery of projects, services or team where browsing is the point. **Avoid:** when items must be
compared side by side, or more than about a dozen items (back ones become unreadable).
**Effort / risk:** medium / medium.
**Build:** CSS 3D: container with `perspective`; each item `rotateY(i × 360deg / n) translateZ(r)` where
`r = (itemWidth / 2) / tan(180deg / n)`; rotate the ring by a single `rotateY` value driven by drag with inertia
(`motion-effects-catalog` "Spring physics") or snapped by Prev/Next buttons. The items are a real list of links;
arrow keys rotate, focus moves the focused item to the front. The helix variant is `scroll-scenes.md` "Spiral
gallery"; the perspective-ring variants are in `design-terms` #179.
**Performance:** `backface-visibility: hidden` on items; only `transform` changes.
**Reduced motion / fallback:** a horizontal snap-scroll row of the same links.
**Cheaper substitute:** a snap-scroll carousel with a centre-scale.

### Agentic Build
**Looks like:** the interface assembles itself step by step as if an agent were building it: skeleton outlines
draw in, blocks fill, content types in, controls become live — next to a visible build log whose lines tick as
each step completes.
**Use when (public):** the product is an AI builder or the site sells automation, and the sequence shows what the
product really does. **app UI:** legitimate only when it reflects real work — an AI report or page generated in the
app, where each log line is a real step (`ux-laws` #21 labor illusion: transparency raises trust only when the
steps are real; `design-terms` #172 agent-transparency set). Never as a decorative intro to an ordinary screen.
**Effort / risk:** medium / medium (theatre risk: fake steps are noticed and cost trust).
**Build:** model the stages as data (`skeleton → layout → content → interactive`), each with a log line. Render
the final DOM from the start (content readable at first paint, rule 1) and animate *from* the skeleton state:
outlines as SVG strokes or bordered placeholders, blocks revealed with a mask, text via a typed or kinetic reveal
(`motion-effects-catalog`), each stage advancing when its real step finishes (or on a timeline for a public demo).
The log is a real list with a polite live region; the current step marked, done steps ticked.
**Performance:** DOM only; nothing heavier than the components themselves.
**Reduced motion / fallback:** the finished UI with the log collapsed into a "built in N steps" summary.
**Cheaper substitute:** a skeleton loader followed by the content, plus a static step list (`design-terms` #107).
