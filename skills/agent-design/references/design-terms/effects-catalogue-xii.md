# Effects catalogue XII (#618–#632): text, portfolio ideas, website scenes, styles, copy tells

Added 2026-12-16 from the user's lists: 18 text animations, 5 portfolio ideas, 5 website effects, 10 design styles and
5 figures of speech. Only what was missing is numbered; the rest is mapped at the end. Written **from names and short
descriptions**, so looks and values are our starting points. #618–#622 and #627 were built on a test page and rendered in
Chrome at 1280 and 390 px, with reduced motion too. The others are written from the description and are UNTESTED.

## Contents
- A. Text (#618–#620)
- B. Portfolio ideas (#621–#624)
- C. Website scenes (#625–#628)
- D. Style recipes (#629–#632)
- E. Copy tells: five figures of speech
- Already covered elsewhere

## A. Text (#618–#620)

**618. Variable weight wave**:
- Looks like: a headline gets heavier and lighter letter by letter, like a wave passing through it, with no pointer needed.
- Build: variable font with a `wght` axis. Letters in `<span>`s, `@keyframes { from { font-weight: 200 } to { font-weight: 900 } }`, 2.4 s `ease-in-out infinite alternate`, `animation-delay: calc(var(--i) * -120ms)`.
- Rule: weight changes width, so the line shakes. After `document.fonts.load('900 1em "Font"', text)`, measure every letter at its heaviest and set that as its `width`, text centred; measure again on resize. Measured on the test page: the word's width stays identical. `aria-label` on the heading, letters `aria-hidden`. It repaints text every frame: one short word, stop when off-screen; a loop over 5 s needs a pause button (WCAG 2.2.2), so prefer one pass on entry. Check that the font has Greek on that axis (Roboto Flex does).
- Reduced motion: one fixed weight. Related: #550 follows the pointer.

**619. Text on a path**:
- Looks like: a sentence runs along a curve, a road, a roof line or a wave.
- Build: `<svg viewBox><path id="c" fill="none" d="…"/><text><textPath href="#c">…</textPath></text></svg>`. Moving version: change `startOffset` with scroll, or over 600–900 ms on entry.
- Rule: soft curves only; on a tight bend letters collide. Text past the end of the path disappears: compare `text.getComputedTextLength()` with `path.getTotalLength()` for the longest language. SVG text shrinks with the drawing, so on phones use another viewBox or plain text below ~16 px. Unique path id per instance.
- Related: #447 is the ring around a logo.

**620. Image in the letters**:
- Looks like: a huge word is a window onto a photo or video.
- Build: `background: url() center/cover; background-clip: text; color: transparent`, inside `@supports (background-clip: text)`, with a solid `color` outside it. Pan with `background-position`. Video: the video under an SVG `<mask>`, or a layer with `mix-blend-mode: screen` (black letters on white).
- Rule: very heavy font, ≤ 8 letters. Every part of the picture behind the word must contrast with the page, at least 3:1; darken the picture if not. `@media (forced-colors: active)`: normal text colour, no background. The text stays real text.
- Related: #598 (letters turn into photos), letter portal in `hero-and-scroll-scenes`, #461.

## B. Portfolio ideas (#621–#624)
Shared rules: the projects are a real `<ul>` of links that works with no JS and by keyboard; a "list view" button is always
visible; text and case study are one press away. The idea is the entrance, never the only way in.

**621. Carousel that unfolds into a gallery**:
- Looks like: the projects spin in a 3D ring, then the ring opens and every project files into its place in a flat grid.
- Build: one value `--f` 0 → 1 on the parent, animated over 900 ms ease-in-out or scrubbed by scroll. Parent: `translateZ(calc((1 - var(--f)) * -320px)) rotateY(calc(var(--r) * (1 - var(--f)) * 1deg))`. Item: `translate(calc(var(--f) * var(--x)), calc(var(--f) * var(--y))) rotateY(calc((1 - var(--f)) * var(--i) * 45deg)) translateZ(calc((1 - var(--f)) * 320px))`, with the grid position in `--x`, `--y`. 8 items = 45° each; `perspective: 1100px`.
- Rule: turn the ring to the nearest whole turn before opening, so cards take the short way. `backface-visibility: hidden` or a drawn back, or the rear cards show mirrored text. On phones a radius of 320 px is too wide for the screen: use ~200 px and `overflow: clip`. Reduced motion: start with the grid.
- Related: #411, #304, #302 are rings that stay rings.

**622. Throwable portfolio**:
- Looks like: project cards lie on a desk; grab one, throw it, it slides, bounces softly on the edge and stops.
- Build: pointer events with `setPointerCapture`; smoothed velocity `v = .7 * dx/dt + .3 * v`; on release keep moving with `v *= exp(-dt / 420)`, bounce `v *= -.6` at the walls, stop under .02 px/ms. No library. If cards must collide and pile up: Matter.js (gravity page in `hero-and-scroll-scenes`).
- Rule: a drag must not open the link: cancel the click when the pointer moved > 6 px. Held still for 80 ms before release → no throw. `touch-action: none` only on the cards, so the page still scrolls between them. Add "tidy up", which returns everything to the grid. Five cards of 150 px overlap at 390 px: fewer or smaller cards on phones. Reduced motion: drag without throw.
- Related: #616 for the lean while dragging, #535 fling.

**623. Fabric sheets** (UNTESTED):
- Looks like: every project is a sheet hung on the page; press and drag, and it ripples and pulls like cloth.
- Build: one WebGL canvas, one plane per project (32×32 segments) with the project image as texture. Light version: vertex shader with a pull toward the grab point, `exp(-d * d * k)`, plus a ripple that fades after release. Full version: mass-spring (Verlet) with the top edge pinned, solved on the CPU at ≤ 24×24 points.
- Rule: titles stay HTML beside the sheet, not on the cloth. A short press opens the project, a drag pulls the sheet. Render only sheets in view and only while something moves. No WebGL or reduced motion: plain images.
- Related: #460 silk page (no grab), #265.

**624. Story in episodes** (UNTESTED):
- Looks like: the portfolio is a series. Each project is an episode with number, title, length and a one-line summary; scrolling plays it and the end offers the next one.
- Build: each episode is a `<section>` with a sticky title card and 3–5 scenes (problem, turn, result); a thin bar shows the place inside the episode, a list of episodes jumps between them, and the address changes with `history.replaceState`. End card: next episode (#308).
- Rule: numbers are allowed because the order means something (#333). Say the real reading time. No cliffhanger that hides the result; a visitor in a hurry gets it from the summary. Never lock the scroll.
- Related: #433 scrollytelling, #372 endless case study.

## C. Website scenes (#625–#628)
One per site, public site only. Before building: is there a real 3D asset, and who makes it? Budget ≤ 3 MB for the first
view, a still image in place until it loads, pause off-screen, DPR ≤ 1.5. The same links exist as normal HTML.

**625. Spine with projects** (UNTESTED):
- Looks like: a glass column with flowers inside it runs down the middle of the page and the projects wind around it as you scroll.
- Build: the projects follow the spiral gallery recipe in `hero-and-scroll-scenes`; the column is a second object in the same scene: `MeshPhysicalMaterial` with `transmission: 1, thickness, roughness: .1`, flowers as instanced meshes inside. Cheaper: a pre-rendered column as a tall image or a frame sequence (#184), with the cards in CSS 3D and two copies of each card's layer, behind and in front of it.
- Rule: transmission renders the scene twice: one glass object only. The column must mean something for the brand (a stem, a lift shaft, a column of concrete), not flowers by default.

**626. Directing hand** (UNTESTED):
- Looks like: one large animated hand runs the site: it points at the section, holds a card, flicks to the next, waves at the end.
- Build: one rigged model (GLB) with 5–7 named clips, `AnimationMixer.crossFadeTo` 250–400 ms, or drawn frames/Rive for a flat look. Sections ask for a pose ("point left", "hold", "idle"); the object it holds is an HTML card placed at the projected position of a hand bone.
- Rule: pose = meaning, always the same. It never covers text or a button. Check gestures for the countries of the audience. Fingers give away a poor render: look at every pose in close-up.
- Related: #225 hand behind the glass, section C of catalogue IV for mascots.

**627. Dust hologram**:
- Looks like: a projection of an object made of fine dust turns slowly; the pointer goes through it and the dust blows apart, then finds its shape again.
- Build: 3,000–6,000 points sampled on the object's surface (`MeshSurfaceSampler`, or by hand for simple shapes), projected `k = 3.4 / (3.4 + z)`. Each point keeps an offset and a velocity: within 90 px of the pointer push outwards `(1 - d/90) * 2.2`, spring back `-.012 * offset`, damping `.93`. Canvas 2D is enough for this number; above ~10,000 use a shader.
- Rule: the shape must be readable when still: more points on edges than on flat faces. A light cone and thin scan lines make it a projection. `aria-hidden`, with the object's name in text. Touch: one push at the tap. Reduced motion: a still frame, no turning.
- Related: #24 and point cloud portrait (faces), particle scatter (by scroll).

**628. Zero gravity, and a room whose objects are buttons** (UNTESTED):
- Zero gravity: a person floats in the middle and the site's panels drift around them. Cut-out photo or video with transparency, or a model; panels are HTML cards on 2–3 depth layers, each with its own slow sine (8–14 s, ≤ 12 px, ≤ 3°), small parallax to the pointer (#249). A panel under the pointer or with focus **stops**. Text stays level enough to read. Use a person who agreed to it.
- Room of objects: a small 3D room where each thing opens a page: the drawer = projects, the phone = contact. Raycast on pointer move, with an outline and a **visible name label** on every clickable object, not only on hover. Each object has a real `<a>` placed over it (`Vector3.project`), so Tab goes through the room in a sensible order. Fixed camera or 3–4 camera stops; free walking is slower than a menu. An ordinary menu is always there.
- Related: walk-in showroom and drivable world in `signature-web-experiences`.

## D. Style recipes (#629–#632) (UNTESTED)
Same use as #344–#355: pick with `site-style-director`, one style per site.

**629. Retro-futurism**: the future as the 1950s–70s drew it.
- Signs: streamlined curves, sunbursts, orbits, chrome or enamel, wide or geometric display type; petrol, orange, mustard and off-white, or night blue with one warm light.
- Build: large-radius shapes and arcs in SVG, 2–3 flat tones with grain ≤ 5 %, dials and gauges only where they show a real value.
- For: events, drinks, audio, travel, energy. Avoid: neon grid, chrome text and pink sunset together (that is 80s synthwave and reads as a template), and dense data.

**630. Neo-Swiss**: Swiss grid with today's freedom.
- Signs: strict columns and flush-left grotesk, but extreme scale jumps (14 px next to 20vw), tight tracking, one strong flat colour, cropped type, visible grid lines that really are the grid.
- Build: 12 columns, baseline step 8 px, two sizes doing most of the work, motion that only slides along the grid.
- For: studios, architecture, engineering, culture. Avoid: tiny grey captions under 12 px, and numbering sections whose order means nothing (#333). Related: #353, #323.

**631. Kinetic type as the identity**: the words are the picture.
- Signs: hardly any images; type repeats, stretches, rolls and reacts; one family, two colours.
- Build: choose **one** behaviour (stretch #358, weight #618, path #619, rows #192) and use it everywhere with the same timing. Transform whole lines; split letters only in short titles.
- For: festivals, music, agencies, launches. Rule: something must stand still: reading text and buttons never move. Loops pause (WCAG 2.2.2).

**632. Mesh gradient**: several colours melting into each other as a surface.
- Build: 4–6 large `radial-gradient()`s in OKLCH with different centres (`in oklch` against grey middles) over a base colour, grain 2–4 % against banding; or export one still AVIF. Move it only slowly, if at all.
- Rule: colours from the brand, one clearly dominant. Text sits on the calm area, contrast measured at the worst point, not the average. Violet to blue behind a centred headline is the AI look (#335).
- Related: aurora in `site-style-director`, liquid gradient in `signature-web-experiences`, grainy gradients in `web-backgrounds`.

## E. Copy tells: five figures of speech
All five are old and good. They became a sign of machine-written text because they appear by reflex, several in one
paragraph. **Rule: at most one on a page, and only if the sentence says more with it than without it.** Read the copy aloud;
where you hear a drum roll, write the fact instead. They apply to Greek too.

| Figure | Sounds like | Write instead |
|---|---|---|
| Chiasmus (the halves cross over) | "We don't build houses for plans, we build plans for houses." · «Δεν σχεδιάζουμε για να χτίζουμε, χτίζουμε για να σχεδιάζουμε.» | what is done and for whom |
| Asyndetic tricolon (three, with no "and") | "Faster, smarter, stronger." · «Γρήγορα, απλά, σωστά.» | the one that is true and can be shown; two or four are fine when there are two or four |
| Parataxis (short sentences side by side) | "No noise. No fuss. Just results." · «Χωρίς άγχος. Χωρίς καθυστερήσεις.» | one sentence that joins them with "because", "so", "when" (see #341) |
| The -ing tail (a comment hung on the end) | "We renewed the roof, ensuring comfort and highlighting our care." · «…, προσφέροντας άνεση και αναδεικνύοντας την ποιότητα.» | stop at the fact, or give the result its own sentence with a number |
| Negative parallelism (not X, but Y) | "It's not a website, it's an experience." · «Δεν είναι απλώς ένα σπίτι, είναι τρόπος ζωής.» | say Y alone; keep "not X" only when people really believe X |

Check: search the copy for `not just`, `isn't`, `δεν είναι απλώς`, `, -ing`, `, -οντας`, and count groups of three.

## Already covered elsewhere
| Name in the lists | Entry |
|---|---|
| Split-flap | #29 |
| Typewriter, word stagger, number count-up, RGB glitch | `motion-effects-catalog` text and numbers; #131, #390 count; #513 |
| Scramble decode · Mask rise · Gradient flow | #389 · #54 · #388 |
| Marker highlight · Rotating word | #387 · #107 |
| Scroll reveal | #386 colour wave, #442 fade up |
| Outline to fill, squiggle underline, 3D extrude, strike and replace | #554 |
| Infinite gallery (drag in any direction) | #409; one axis: #220 |
| Throw with gravity and collisions | gravity page in `hero-and-scroll-scenes` |
| Liquid glass · Neo-brutalism | #344, #311 · #346 |
| Dot matrix | #429, #258, #428; as a style: one LED grid for headline and figures, plain type for everything else |
| Mascot branding | #266–#287 |
| Minimalism · Bento | `site-style-director` styles |
