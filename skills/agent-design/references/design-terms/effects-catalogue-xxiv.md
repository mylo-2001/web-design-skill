# Effects catalogue XXIV (#879–#901): WebGL scene effects, small app details, a checked Fibonacci palette

Seven scene effects seen in public preview clips on a component marketplace (getlayers.ai), rebuilt here from
technique knowledge. **Code, drawings and wording are ours**, no library; no code, prompt, text or frame was taken.
These are scene effects, not UI motion: the timings below belong to the scene. Timings for buttons, menus and
other UI defer to `emil-design-eng`.

**Ready code, open and copy:** `references/design-terms/demos/webgl-seven.html` (#879–#885, dark page, one file, every picture
drawn by the page). Add `?nogl` to the address to see the still pictures shown when WebGL2 is missing.

Shared rules in the demo, used by every entry below:
- A WebGL effect without WebGL2, or whose shader fails to build, swaps its canvas for a still 2D picture and a short note.
- With reduced motion each effect shows its end state, nothing loops, and there are no Pause buttons.
- Anything that moves for 5 s or more has a Pause button. It draws only while on screen (IntersectionObserver) and
  while the tab is visible.
- The device pixel ratio is capped at 1.5 for WebGL and at 2 for 2D canvas.
- Nothing changes size after load; measured CLS is 0.

## Which one to choose

| The scene should… | Take |
|---|---|
| answer the pointer with something physical and calm | 879 grass the cursor dents |
| make a photo or film feel fast under the pointer | 880 motion-blur smear |
| change one cloud of points into another as the reader scrolls | 881 breathing orb to spiral galaxy |
| hide a scene change or a page change behind a short cover | 882 ragged pixel wipe |
| make the reader feel they are reading a statement as they scroll | 883 letter-by-letter scroll fill |
| show a second state of a picture where the visitor explores | 884 cursor-memory reveal |
| mark project cards as live on hover, with a bold editorial look | 885 duotone band displacement |

**#879 Grass the cursor dents**
What: a field of grass made of instanced blades sways in a light wind. Where the pointer or a finger passes, the
blades are pressed flat and away from it, so a darker swath shows. They stand up again over about a second.
Use: a hero or footer scene for a brand tied to land, outdoors, calm or play, where one physical response carries
the page. Not: behind text the visitor has to read, on pages that already have another WebGL scene, or where
battery matters more than mood. Main signature effect: one per page.
How:
- One WebGL2 draw call: a 9-point triangle strip per blade (pairs at heights 0, .3, .55, .8 and a tip),
  `drawArraysInstanced`. Each instance carries x, z, height (.26–.56) and a random value (facing, shade).
- Blade count: 130 000 at 1000 px wide or more, ×.62 from 700 px, ×.32 under 700 px (41 600 on a phone), and ×.65
  with 4 or fewer CPU cores.
- Blades are scattered on a trapezoid that widens with distance, z from 4.4 to −11, with `z = near − range × u^1.55`
  so there are more near the camera. Camera at (0, 1.75, 6.2) looks at (0, .25, 0), 40° field of view, 58° in portrait.
- Wind is two sines over time and position. The blade leans along one direction and bends more towards the tip:
  angle = lean × (.35 + .65 × height).
- **Dent map:** a 192 × 96 grid over the field, kept as floats on the CPU and uploaded as an `R8` texture.
  - The pointer is turned into a ray and met with the ground plane y = 0.
  - It stamps along the path from the last hit in steps of .35 × radius. Radius = .45 + .06 × distance from the
    camera, so the dent looks about the same size near and far. Falloff (1 − d²)², and the larger value is kept.
  - Each frame the map is multiplied by exp(−dt / 0.28 s). The dt is wall-clock time, so a slow device still springs
    back in about a second. Values under .004 become 0.
  - In the vertex shader the blade is pushed along the negative gradient of the map (away from the path), with a
    lean of up to 1.45 rad. The colour is 42 % darker where the map is high.
- The sky is a full-screen pass that uses the same camera, so the fog colour and the horizon always match. Fog runs
  from 5 to 15.5 units, and hides the end of the field.
- **Step down:** when frames are slower than 34 ms for 1.5 s in total, draw 40 % fewer blades, down to about 10 000.
  The instances are stored in random order, so drawing only the first N still covers the field evenly.
Accessibility: the canvas is `role="img"` with a label. A hint says what to do. Pause button. `touch-action: pan-y`,
so a vertical swipe still scrolls the page and a sideways drag dents the grass. Reduced motion: one still frame, no
wind, no dents. Performance: the whole field is one draw call. The CPU decay touches 18 432 cells, and only while a
dent is fading.
Tested: Chromium headless on a real GPU (AMD Radeon 780M, integrated, D3D11): 60 fps with all 130 000 blades.
Chromium headless on SwiftShader (software): 0.7 fps at 130 000, stepping down to 10 109 blades at 13 fps within
about 12 s. Playwright checks:
- the dented area is about 11 % darker after a mouse path (luminance 111 → 99; control: paused and no pointer, no
  change);
- the dent map is empty 1.07–1.12 s after the last move, and the area's brightness comes back;
- the Pause button stops frames, and so do leaving the screen and a hidden tab;
- at 390 px, a sideways touch drag dents the grass;
- the DPR is 1.5 on a 3× device;
- reduced motion draws one frame;
- `?nogl` shows the still picture.
Nearest: `web-backgrounds` "Grass texture" (a static tile), `scene-library.md` rows 133 and 293 (scene ideas only).
#857 Dandelion is the companion "touch moves nature" piece in 2D.

**#880 Motion-blur smear**
What: the photo or film under the pointer is dragged along the way the pointer moved, like a long exposure, and
settles back to sharp in under a second. The headline over it stays sharp because it is HTML, not part of the canvas.
Use: sport, travel, motion or music heroes over a strong photo or film. Not: over faces or products that must stay
readable, on pages where people compare details, or as decoration on every image.
How:
- **Velocity field:** two small `RGBA8` textures, 160 × (160 / aspect), used in turn: one is read while the other is
  written. A value of .5 means still, so no float render targets are needed.
- Each frame the field is updated:
  - carried along itself (sample at uv − v × .03);
  - mixed 30 % with the average of its 4 neighbours;
  - multiplied by exp(−dt / 0.28 s);
  - lowered by .006, so 8-bit rounding cannot leave a stuck rest;
  - given a Gaussian splat along the segment from the last pointer point to the new one: radius .09 in uv (corrected
    for aspect), value = pointer velocity in uv per second × .12, clamped to length 1.
- Display pass: 16 samples of the media along −v × .28, averaged. A dead zone of .02 keeps the still parts exactly sharp.
- The image is fitted like `object-fit: cover`. For the film, a canvas is drawn and uploaded each frame. With a real
  `<video muted loop playsinline>`, upload it with `texImage2D(video)` from `requestVideoFrameCallback`.
- The loop runs while the pointer moved less than 1.1 s ago, or while the film plays. A still photo with no pointer
  costs nothing.
Accessibility: the headline and any copy stay in the DOM. The canvas has a label that changes with the source
(photo or film). The Photo and Film buttons use `aria-pressed`. The Pause button shows only while the film plays.
Reduced motion: no smear, and the film shows one still frame. Touch: `pan-y`, so a sideways drag smears.
Performance: 16 texture reads per pixel at a DPR of 1.5. Lower the samples to 8 on phones if needed.
Tested: Chromium headless on a real GPU at 1280 px: the film plays at 60 fps. Playwright checks:
- the mean difference in the path band is 7.9–8.5 after a mouse sweep (control with no pointer: 0.00);
- back to identical pixels after the loop stops;
- film frames advance, and Pause stops them;
- the Pause button is hidden in photo mode;
- reduced motion: no change after a sweep;
- `?nogl` shows the still picture.
Nearest: #178 Door-fold sliders (mentions a velocity smear), #224 Image trail and #761 Sliced image trail (they leave
pictures behind, not a smear), "Liquid Cursor Reveal" in `hero-and-scroll-scenes/more-scenes.md`
(a mask, not a smear).

**#881 Breathing orb to spiral galaxy**
What: at rest, a sphere of points breathes. As the reader scrolls, each point leaves a moment after its neighbour for
its place in a two-armed spiral galaxy. The galaxy then tilts from nearly face-on to nearly edge-on as the scroll
continues.
Use: an AI, science or "from one to many" story told in one pinned section. Not: as a background behind body text,
or more than once per page.
How:
- WebGL2 `POINTS`: 48 000 on desktop and 22 000 under 700 px. Every point stores its spot on the sphere, its galaxy
  coordinates (radius, start angle, height) and four random values. Both shapes are made in one pass.
- **Galaxy:**
  - 18 % core (r .04–.34);
  - 72 % on two arms of a log spiral, θ = arm × π + ln(r / .12) / .3, which is about 1.25 turns. The angle jitter
    grows outwards (σ .16 to .38 rad), and the height σ is .03;
  - 10 % loose disc dust;
  - differential rotation: θ += t × .3 / (.3 + r), so the inside turns faster.
- **Orb:** radius × (1 + .045 sin(1.25 t) + .085 × noise). The noise is three sines of position and time. The orb
  turns slowly about y.
- **Staggered morph:** m = smoothstep(clamp(M × 1.6 − d × .6)), where d = .6 × random + .4 × radius / 1.5, so the
  outer arms arrive last. In the middle, each point drifts sideways by .45 × sin(m × π), so the change reads as a
  swarm, not a straight cross-fade.
- **Scroll:** the section is 320 svh with a sticky 100 svh stage. The morph runs from 10 % to 60 % of the section.
  The tilt runs from 30° to 80° between 62 % and 100 %, eased out.
- Additive blending (ONE, ONE). Alpha = 20 000 / N, kept between .3 and .6, so the brightness is the same at either
  count. Point size ∝ 1 / depth. The scene is scaled by min(1, aspect × .85), so the galaxy fits a phone.
- A caption under the stage says what is happening at each stage.
Accessibility: the canvas has a label that describes both shapes. Pause button for the breathing; scrolling still
redraws while paused. Reduced motion: the section is not pinned and shows the end state (the galaxy at 80°), drawn
once. Performance: one draw call.
Tested: Chromium headless on a real GPU: 60 fps with 48 000 points; on SwiftShader the orb also held 60 fps.
Playwright checks:
- the morph value is 0 → .50 → 1 at 0, 35 % and 100 % of the section;
- the tilt is 30.0° → 80.0°;
- pixel differences between the orb, the galaxy and the tilted galaxy;
- Pause stops frames (control: paused and not scrolled, identical pixels);
- reduced motion shows the end state, not pinned, with no loop;
- `?nogl` shows a 2D still of the galaxy.
Nearest: #257 Particle morph (`effects-catalogue-iv.md`; this adds a procedural target and the stagger), "Particle
Morph" in `hero-and-scroll-scenes/more-scenes.md`, #136 Particle shapes, #109 State orb.

**#882 Ragged pixel wipe**
What: square cells fill the screen from one edge in an uneven front, with a few cells running ahead. The scene
changes while the screen is fully covered, then the cells clear the same way. Focus moves to the new heading.
Use: between two scenes of one page, or as a route or page transition on a bold, playful or tech brand. Not: on every
link in an app (it costs about a second each time), or for small changes inside a page.
How:
- A fixed full-screen 2D canvas. Columns = clamp(round(W / max(16 px, 2.1 % of W)), 12, 56), which gives 48 across
  1280 px. Cells are square, and the rows fill the height.
- Each cell has a threshold = distance from the start edge × .72 + random × .28. Its fill = clamp((p − threshold × .78)
  / .22, 0, 1). The cell grows from its centre with an ease-out cubic.
- Timing: cover 420 ms, hold 90 ms, uncover 420 ms, about 930 ms in all. The swap runs on the first fully covered
  frame. The uncover uses the same order.
- 3.5 % of the cells take the accent colour. Cells are snapped to whole pixels, so full cells leave no seams.
- In the demo it is `pixelWipe(swap, from)`, which returns a promise, so it can wrap any page change. Going back runs
  from the top edge.
Accessibility:
- The new scene's heading has `tabindex="-1"` and is focused with `preventScroll`.
- The buttons are `aria-disabled` while the wipe runs. The overlay is `aria-hidden` and blocks clicks only during the
  run.
- Reduced motion: an instant swap, with focus moved the same way (a crossfade of 200 ms or less also fits).
Performance: under 1 500 rectangles a frame, and only during the run.
Tested: Playwright checks:
- after a click, the cover colour covers 15 % or more of the screen part-way through (control: no click, no change);
- the scene is swapped, focus is on the "night market" heading, and the overlay is hidden at the end;
- the way back works too;
- Enter on the button works the same as a click;
- reduced motion: instant swap, focus moved, no cells drawn.
Nearest: #375 Pixel-block cover (`effects-catalogue-v.md`, random order; this adds the directional ragged front and
the two-phase use), #183 (tile flip), #217 Pixelate on move, "Pixel dissolve" in `effects-catalogue-xv.md`.

**#883 Letter-by-letter scroll fill**
What: a paragraph starts in light grey and each letter turns to ink in reading order as the paragraph moves up the
screen, with a soft front a few letters wide. It stays real text that can be selected, and is read once by screen
readers.
Use: a short statement or mission paragraph (2–4 lines at display size) that should be read slowly. Not: body text,
long paragraphs, or more than one or two per page.
How:
- The paragraph is copied. In the copy each letter is a `<span>`, kept inside a `white-space: nowrap` span per word,
  so lines still break between words. Bold and other inline elements are kept.
- The copy is `aria-hidden="true"`. The untouched original stays in the DOM, visually hidden, so screen readers read
  it once.
- Progress p = (0.85 × screen height − top) / (0.5 × screen height + height), clamped to 0–1.
- The front is lit = p × (N + 7). Each letter's mix f = clamp((lit − i) / 7), so the soft front is 7 letters wide.
- f is rounded to 33 steps, and only the spans whose step changed get a new `color`.
- One passive scroll listener and one requestAnimationFrame. Plain native scroll works, with no smooth-scroll library.
- Dim #8a857b and ink #16151a on paper #f2efe8. The dim text measures 3.20 : 1, so it can be read before it is lit.
  Keep the dim state at 3 : 1 or more.
Accessibility: read once, selectable, and copying gives the visible text. Reduced motion: all letters in ink from
the start. Find-in-page can match the hidden original as well as the copy, which is a known trade-off of this method.
Tested: Playwright checks:
- 0 → 123 → 194 of 194 letters inked as the page scrolls (control: no scroll, no change);
- 7 letters part-way between grey and ink at mid scroll;
- a selection over the copy equals the original text;
- `aria-hidden` is on the copy only;
- the contrast is 3.20 : 1;
- reduced motion: all letters inked at once;
- CLS 0.
UNTESTED: the CSS-only version (`animation-timeline: view()` with a per-letter `animation-range`), and any screen
reader (only the DOM structure was checked).
Nearest: #180 Type reveal (its scroll-lit statement works per word), the table row "Scroll-lit paragraph #180" in
`effects-catalogue-xviii.md`, #386 Colour wave, "4. Line-by-line reveal" in `scroll-effects`. This entry adds the
per-letter soft front and the 3 : 1 rule for the dim state.

**#884 Cursor-memory reveal**
What: a second picture shows only where the pointer has just been, like wiping a misted window. The first picture
grows back over the trail in about 1.2 s.
Use: before and after, day and night, or seasons. It suits a hero or a single feature image. Not: when the second
picture holds information people must see. Give that a button or a slider as well (the demo has one).
How:
- A 2D canvas plus one offscreen mask canvas of the same size.
- Pointer points go into a buffer (up to 400) with their time. Fast moves are filled in every .3 × radius.
- Each frame the mask is cleared and redrawn. Every live point is a radial gradient with radius 13 % of the short
  side and alpha (1 − age / 1.2)^1.4, with stops at 0, .5 (85 %) and 1 (0).
- `source-in` then draws picture B through the mask, and the result is drawn over picture A.
- Points older than 1.2 s are dropped. The loop stops when the buffer is empty, so a still pointer costs nothing.
- A small ring replaces the cursor over the picture.
Accessibility: the "Show the summer picture" button (`aria-pressed`) shows the whole second picture for keyboard and
screen reader users. The canvas label names both pictures. `touch-action: pan-y`, so a sideways finger drag reveals
the picture. Reduced motion: a circle only under the pointer, with no fading trail. Performance: up to about 85
gradients a frame while moving.
Tested: Playwright checks:
- a mouse path changes the picture (mean difference 6.66; control with no pointer: 0.00);
- the buffer emptied 0.87 s after the pointer left the picture, its last points being about 1.2 s old by then, and the
  pixels were identical to the start;
- the button gives a difference of 58 and `aria-pressed="true"`;
- a sideways touch drag at 390 px reveals the second picture (difference 7.2–7.3);
- the DPR is capped at 2.
Nearest: #219 Hero hover reveal (a circle that follows the pointer, with no memory), "Liquid Cursor Reveal" in
`hero-and-scroll-scenes/more-scenes.md`, #224 Image trail.

**#885 Duotone band displacement**
What: when a project card is hovered or focused, its photo turns two-tone and splits into diagonal bands that slide
past each other, then holds still. It settles back when the pointer or focus leaves.
Use: project or case-study grids on an editorial, poster-like or bold brand. Not: product photos people need to judge
in true colour, or more than about six cards in view at once.
How:
- One SVG filter per card, in this order:
  1. a luminance `feColorMatrix` (.3 / .59 / .11);
  2. an `feComponentTransfer` table for the duotone (R .08→.78, G .13→.95, B .24→.42: deep blue to lime);
  3. an arithmetic `feComposite` with k2 = e and k3 = 1 − e, to blend the duotone with the original;
  4. `feTurbulence` fractalNoise with `baseFrequency="0 .045"`, so the noise changes along one axis only and forms bands;
  5. an `feOffset` with dy from 0 to 70 while entering, so the bands travel;
  6. an `feComponentTransfer` discrete table with 8 steps for hard band edges, with G fixed at .5 so there is no
     vertical shift;
  7. `feDisplacementMap` with scale from 0 to 36.
- **Diagonal bands:** the filtered group sits inside a group turned by −32°, and the image is turned back by +32°.
  Filters work in the element's own coordinates, so the bands come out diagonal while the photo stays upright.
- Tween: 320 ms in and 240 ms out, ease-out cubic. Then it holds still, so there is no loop while hovered.
- Hover for mouse and pen only. A finger gets the effect while pressing. Keyboard focus triggers it too.
Accessibility: the card is a real link whose name is its visible title; the SVG is `aria-hidden`. Focus shows a ring.
Reduced motion: the duotone appears at once with no displacement (scale 0). Performance: SVG filters are drawn again
on every tween frame. Keep the card images at 600 px or less, and avoid more than a few cards changing at once.
Tested: Playwright checks:
- hover gives a mean difference of 30 with scale 36 (control with no hover: 0.00), and leaving gives back identical
  pixels;
- keyboard Tab focus triggers it, and blur settles it;
- at 390 px with touch, scrolling past the cards triggers nothing, and a finger press triggers it (t = 1);
- reduced motion: scale 0 and k2 = 1.
Chromium only.
Nearest: #23 Liquid distortion (`guide.md`), "Liquid distortion" in `hero-and-scroll-scenes/
effects.md` (SVG displacement tweened on hover), "Fluted glass" in `web-backgrounds/css-patterns.md`,
#505 Liquid typography, #740 Ink bleed. This entry adds the banded map, the duotone and the turned frame.

## What was run, in one place

All tests used one file, the demo, with Python Playwright and Chromium.

**Main suite (`test_seven.py`), 66 checks: 66 pass, 0 fail.** Run headless with `--use-angle=d3d11` on the real GPU.
- Desktop 1280 × 800.
- Phone 390 × 844 with touch, at 3×.
- 320 × 640.
- Reduced motion.
- `?nogl`.
- Each interaction test has a control: the same measurement without the interaction must show no change.
- Zero console errors in every run.
- CLS 0 on desktop and phone.
- No sideways overflow at 390 and 320.
- Controls are 44 px or larger at 320.

**Extra checks (`extra.py`), 4 checks: 4 pass.**
- Touch: no sticky hover on #885, and a finger press triggers it.
- #882 works with Enter from the keyboard.

**Frame rates, measured, all headless:**
- Real GPU (AMD Radeon 780M integrated, D3D11): 60 fps for #879 with 130 000 blades, #881 with 48 000 points and #880
  with the film.
- SwiftShader (software): #879 steps down to 10 109 blades at 13 fps; #881 runs at 60 fps.

**UNTESTED:**
- Safari and Firefox (WebGL2 and SVG filter behaviour can differ; the turned-frame trick for #885 is checked in
  Chromium only);
- real phones and their thermal limits;
- discrete or very weak GPUs (only simulated with SwiftShader);
- screen readers;
- a real `<video>` source for #880;
- high-refresh displays (the decays use time, not frames, so they should hold).

## Small app details (#886–#900)

Fifteen small details that make an app feel cared for. Ideas only, from a public gallery of short clips; **code, drawings,
names and wording are ours**, no library. Ready code: `references/design-terms/demos/details-fifteen.html` (light page, one tile each).

Run in Chromium (Playwright) at 1280 px, at 1280 px with reduced motion, at 390 px with touch and at 320 px: zero console
errors, no sideways overflow, tile heights the same before and after every interaction, layout shift without input 0.0003,
every button, link, select and text field at least 44 px tall. 54 scripted checks: one or more per detail that fail if the
behaviour does not happen. Safari, Firefox, real phones and screen readers are UNTESTED.

| The person should… | Take |
|---|---|
| see how far a long job is from another tab | 886 tab shows progress |
| read a growing amount without losing their place | 887 separators hop into place |
| drop onto the right target without aiming exactly | 888 magnetic drop target |
| see where a saved, moved or deleted thing went | 889 item flies to where it went |
| feel that something was really sent | 890 send folds into a plane |
| see and grab two markers that meet | 891 marker ducks under the playhead |
| see what an upgrade would change before paying | 892 upgrade shows the new limits |
| get back after scrolling far in a calendar or timeline | 893 back to today |
| smile at an empty search and still find a way on | 894 empty results fall into a pile |
| feel a number as well as read it | 895 picture follows the value |
| know the app is offline and what it is doing about it | 896 reconnecting, with a countdown |
| notice one special input | 897 caret in brand colours |
| find a hidden extra (fans, power users) | 898 secret sequence unlock |
| see a seasonal touch without it getting in the way | 899 seasonal logo hover |
| feel the login form is friendly | 900 mascot covers its eyes |

**#886 Tab shows progress**
What: while a long job runs (export, upload, render), the browser tab's title starts with the percent ("28% · Report")
and the favicon fills like a ring; at the end the title says "Done" for a moment, then title and icon go back exactly as
they were.
Use when: a job takes more than a few seconds and people switch tabs meanwhile. Not for jobs under 2 s, and not for
several jobs at once (say "3 running" instead of one percent).
How: keep the original `document.title` and `link[rel=icon].href` at start. Draw the icon on a 32 × 32 canvas (base shape +
a 5 px ring arc from −90° by `p / 100 × 360°`), set `icon.href = canvas.toDataURL('image/png')`. Update title and icon
at most 4 times a second (250 ms) and always at 100 %. On done: "Done · title" for 1.5 s, then restore both; on cancel,
error and `pagehide`: restore at once.
A11y: the page's own `<progress>` with a name is the source of truth; one polite status for start, done and cancel, not
for each percent. Focus moves to Cancel while it runs and back to the start button after.
Tested: title read at 0.7 s (`28% · …`), icon href is a PNG data URL, "Done · …" at 3 s, original title and original
icon href back at 4.7 s; Cancel restores both at once. Same with reduced motion. That the tab strip shows it was not seen
(headless).
Closest: #44 Show progress; #540 meta and favicon set.

**#887 Separators hop into place**
What: as an amount grows, each thousands comma jumps to its new place with a small arc instead of snapping; new digits
fade up.
Use when: one big amount field (send money, set a budget). Not in tables or dense forms.
How: format with `Intl.NumberFormat`. Write the formatted value back into the real `<input inputmode="numeric">`, whose
text is transparent (caret visible); an `aria-hidden` copy behind it draws one span per character in the same font and
tabular numbers. Key digits by their index from the left and separators by their index from the right, so each keeps
its identity. FLIP: read every span's `offsetLeft`, re-render, animate the difference on `transform` only: digits 200 ms
ease-out `cubic-bezier(.23,1,.32,1)`; separators 260 ms through a point 8 px up at 45 %; a new separator scales in from
.4 in 240 ms with a slight overshoot. Cap 9 digits; caret goes to the end after each change.
A11y: the input keeps its label and its formatted value, so it is read as "10,000"; the drawn copy is hidden. Reduced
motion: same layout, no animation.
Tested: typed 1000 → "1,000" with one separator; one more 0 moved it right (18 → 37 px) with an animation running, and
the input read "10,000"; reduced motion moved it with no animation. 123,456,789 fits at 320 px.
Closest: #390 Number flow (odometer); #8 Tabular numbers.

**#888 Magnetic drop target**
What: while an item is dragged, a target within reach leans toward it and lights up; the nearest one is marked and the
drop snaps into it.
Use when: two to five drop targets and a small item (files to folders, cards to columns). Not when targets are packed
closer than about 40 px.
How: on drag start store each target's rect (never measure the leaning box, or it jitters). On each move take the
distance from the pointer to each rect's edge; inside 120 px move the target by 0.15 × (pointer − centre), capped at
12 px, 150 ms ease-out, and give it a light tint; the nearest in range gets a solid edge. Release over a marked target:
the item shrinks into its centre (180 ms), the count goes up, the target bumps (scale 1.06, 180 ms). Outside all: the
item glides home (200 ms). Pointer Events with `setPointerCapture` and `touch-action: none` on the item.
A11y: "Move to" buttons do the same without dragging; a polite status says "Report.pdf moved to Archive."
Reduced motion: targets light up but do not move; no glide.
Tested: mouse drag — at 160 px away neither target marked; 60 px under Archive it is marked and translated; release → count 1 and the
message; reduced motion marked with no transform; "Move to Shared" button counted; at 390 px a finger drag (CDP touch
events) marked and dropped into Shared.
Closest: #806 File drop zone; #434 Magnetic button.

**#889 Item flies to where it went**
What: a saved (or moved, downloaded, deleted) item flies on a curve into its destination icon, which gives a small bump
and shows the new count.
Use when: the destination is visible and not obvious (a folder, a basket, a bin). Not for lists where the item already
stays in view.
How: copy the item's label into a fixed element at its rect. Compute 9 points on a quadratic curve to the destination's
centre (control point 50 px above the higher end) with the scale going 1 → .15 and opacity 1 → .3; play them as one
280 ms animation with `cubic-bezier(.77,0,.175,1)` (ease-in-out for on-screen movement). On finish remove the copy,
raise the count, bump the icon (1 → 1.18 → 1, 220 ms).
A11y: the copy is `aria-hidden`; the icon button's name carries the count ("Saved items, 2"); a polite status names what
was saved. The Save button becomes "Saved" with `aria-disabled` so focus stays.
Reduced motion: no copy, the count and the message only.
Tested: the copy's last frame lands within 1 px of the folder's centre, its middle frame is above the straight line, the
copy is removed and the count is 1; reduced motion made no copy; tapped at 390 px.
Closest: #64 Move in arcs (item to cart).

**#890 Send folds into a plane**
What: pressing Send empties the button into a small paper plane that flies off up and right; the button then comes back
as "Resend in 5 s", then "Resend".
Use when: one send or invite action per product, where a little ceremony fits. Not for repeated sends, chat or anything
serious (payments).
How: 120 ms fold: label `scaleY(.2)` and fades, the button turns outline, the plane (inline SVG) scales from .5 to 1.
Then 280 ms flight: `translate(150px,-84px) rotate(-14deg) scale(.7)` to opacity 0, ease-out. Bring the button back
only when the request has really gone; cooldown with `aria-disabled` (never `disabled`, so focus is not lost). Validate
first: an empty or wrong address says so and returns focus to the field.
A11y: the plane is `aria-hidden`; a polite status says "Invite sent to …"; the button's text tells the cooldown.
Reduced motion: no fold or flight, straight to the sent state.
Tested: at 270 ms of the flight the plane's box is outside the button's box and the button is folded; afterwards
"Resend in …" with `aria-disabled`; reduced motion ran no plane animation; tapped at 390 px.
Closest: #62 Anticipation; motion-effects-catalog "Click physics".

**#891 Marker ducks under the playhead**
What: on a timeline, when a marker comes within a head's width of the playhead, its head drops one step lower so both
stay visible and grabbable; it comes back up when they part.
Use when: any two pins that can meet: playhead and hover marker, two range thumbs, map labels, chart notes.
How: after every move compare positions in pixels: `|a − b| × trackWidth / 100 < 14` (head width) toggles a class that
moves the second head `translateY(46px)` below the strip, 120 ms ease-out. Hovering the strip moves the marker (mouse);
a tap or finger drag on the strip moves it too.
A11y: both pins are also range inputs with names and `aria-valuetext` in time ("0:48"); the strip is `aria-hidden`.
Reduced motion: the head jumps to its place.
Tested: marker at 41 with playhead at 40 → ducked; at 80 → not; mouse over the strip at 40 % → ducked, at 90 % → not;
tap at 40 % at 390 px → ducked.
Closest: #501 Icon steps aside for the name.

**#892 Upgrade shows the new limits**
What: hovering or focusing "Get Pro" changes the usage meters beside it: the old limit is struck through and the new one
appears next to it, and the bars shrink to the new ratio. Leaving puts them back.
Use when: plans differ by limits and the meters are already on screen. Not when the plan changes features rather than
numbers (show a list).
How: CSS only: `.card:has(.upgrade:is(:hover,:focus-visible))` — `<s>` gets its line, `<ins>` fades and rises 4 px in
180 ms ease-out, the bar `scaleX(used / newLimit)` in 220 ms. Values sit left-aligned so the new number appears to the
right and nothing moves.
A11y: the new numbers are `aria-hidden`; the button is described by a hidden sentence ("With Pro: 50,000 events and 1,000
short links a month.") so screen-reader users get it on focus. On touch the tap shows it (sticky hover) and the button's
own result explains.
Tested: new limit opacity 0 → 1 on hover, 0 after leaving, 1 on Tab focus; tap at 390 px showed it and the message.
Closest: pricing patterns in `refero-design`; no specific entry.

**#893 Back to today**
What: in a horizontal day strip (calendar, timeline), when today scrolls out of view a "← Today · 28 d" chip appears on
the side where today lies; pressing it scrolls home and the chip goes.
Use when: long date or time strips people scroll far in. Not when today is always pinned.
How: on scroll (one rAF per frame) compare today's centre with the visible range; outside → show the chip on that side,
fading and sliding 8 px in 180 ms ease-out (`visibility` so it is out of Tab order when hidden). The chip text counts
days from the view's centre. Click: `scrollTo({left: todayCentre − width/2, behavior: smooth})`, focus today's cell
(`tabindex=-1`, `preventScroll`).
A11y: chip name "Back to today, 28 days back"; the strip is a focusable named region (arrow keys scroll it); polite
"Back on today." Reduced motion: `behavior: 'instant'`.
Tested: hidden at start; scrolled to the end → shown on the left saying "back"; click → hidden and focus on today; same
with reduced motion; at 390 px scrolled (by script, not a real swipe) then tapped.
Closest: #158 Gantt today line; #841 Actual and forecast.

**#894 Empty results fall into a pile**
What: when a search finds nothing, a dozen small coloured tiles tumble in and settle in a heap under the "no results"
message and two suggested searches.
Use when: playful products where an empty search is common and harmless. Not in tools for work under pressure, and never
instead of the suggestions.
How: no physics library: each tile has `y`, `vy`, gravity .6 px/frame²; it rests on the floor or on a resting tile whose
x range it overlaps, rolling off to the side when its centre is past the other's edge; one small bounce (vy × −.25) above
4 px/frame. Size the collision box to the rotated square (`s × (|cos| + |sin|)`). Spread starting x evenly with a seeded
jitter. The box has a fixed height, so nothing below moves. Tiles appear only on the change from results to none, and
go as soon as there are results.
A11y: the heap is `aria-hidden`; the message and the suggestion buttons are real content; a polite status gives the
count. Reduced motion: the same heap computed at once, no fall.
Tested: "xyz" → 12 tiles, all inside the box, at least 3 on the floor, positions changed while falling (not under reduced
motion); pressing "pier" removed them and said "1 place found."
Closest: #47 Empty states teach; #218 Draggable stickers. (Not built: flinging the tiles.)

**#895 Picture follows the value**
What: a small drawing changes with the number: at 0 of 7 watering days the plant droops and is brown; each day adds a
leaf and straightens it; at 7 it flowers.
Use when: one value people set on purpose (goal, level, seats, mood). Not for data read at a glance in tables.
How: put the value on the SVG as `--v`; stem `rotate(calc((7 − var(--v)) × 5deg))`; colours with
`color-mix(in srgb, green calc(var(--v) / 7 × 100%), brown)`; leaf `i` shown when `i < v` (scale 0 → 1, 220 ms
ease-out, origin at its stem point); the flower at the top value.
A11y: the drawing is `aria-hidden`; the slider has `aria-valuetext` "3 of 7 days. A little thirsty." and the same words
show under it.
Tested: 0 → no leaves, tilted stem, "0 of 7"; End key → 7 leaves, upright, flower, "7 of 7"; same with reduced motion.
Closest: #652 Seat plan that knows the rules; #553 Season swap.

**#896 Reconnecting, with a countdown**
What: when the connection drops, a calm banner says "Connection lost. Reconnecting in 4 s" with a ring running down and
a "Retry now" button; when it comes back it says "Back online" for 2 s.
Use when: any app that syncs. Not a modal, never blocking reading.
How: listen to `offline`/`online` (and to failed requests). Waits 1, 2, 4, 8, 16, 30 s, then stay at 30. Each wait: the
text counts down every second; the ring is an SVG circle `stroke-dashoffset 0 → 44` linear over the wait. Retry now tries
at once; a failure moves to the next wait. The banner's space is always kept (it says "Connected" when fine), so nothing
moves.
A11y: only changes are announced ("Connection lost…", "Still offline. Next try in 2 seconds.", "Back online."), not each
second. Retry is hidden with `visibility` when not needed; if it had focus at recovery, focus moves to a nearby control.
Reduced motion: no ring, the text still counts.
Tested: simulated offline → "Reconnecting in 1 s"; Retry → "in 2 s" and "Next try in 2"; a second later "in 1 s";
simulated online → "Back online." then "Connected" after 2 s. The real `online`/`offline` events were not fired.
Closest: interface-tips "The six UI states" (Offline); #645 Save status.

**#897 Caret in brand colours**
What: the text caret in one special input steps through the brand colours, about one per blink.
Use when: one hero input (the main prompt or search). Not in forms.
How: `input:focus { animation: caret 4s step-end infinite }` with `caret-color` at 0/25/50/75 % in four colours. Every
colour at least 3:1 on the field (here 6.3, 5.2, 5.5, 6.3 to 1 on white). Base `caret-color` is the first colour.
A11y: nothing to announce; contrast checked per colour. Reduced motion: one colour, no change.
Tested: computed `caret-color` differs 1.1 s apart while focused (blue → orange); equal under reduced motion; the four
ratios computed. How the caret itself looks was not judged on screen.
Closest: motion-effects-catalog Typewriter (caret blink).

**#898 Secret sequence unlock**
What: typing a short word anywhere outside a field (here t-i-d-e), or tapping the drawing four times within 2 s, opens a
small panel of extra controls (wave speed).
Use when: a fan or power-user touch, once per site, mentioned in the changelog. Nothing needed may live there.
How: `keydown` on the document, ignored inside inputs, textareas, selects and editable areas and with Ctrl, Alt or Meta;
keep the last n keys and compare. Open: remember the focused element, show the panel (opacity and 6 px rise, 200 ms
ease-out), focus its heading. Escape (in the panel or with nothing focused) or Close hides it and returns focus. Not
modal: Tab walks out of it as usual.
A11y: polite "Hidden wave controls unlocked. Escape closes them."; the panel is a named group. Reduced motion: no rise,
the wave stands still.
Tested: "tide" typed in the search field did nothing; typed with nothing focused → panel open, focus on its heading;
three Tabs reached the next tile; Escape closed it; four taps at 390 px opened it.
Closest: #775 Something to play with; #493–#499 Playful 404 pages.

**#899 Seasonal logo hover**
What: only inside a date window, hovering or focusing the logo adds a seasonal touch: a snow cap and a few falling flakes
in winter, a leaf and falling leaves in autumn.
Use when: a brand with some play in it, two or three windows a year. Never on by default under reduced motion.
How: one function maps the local date to a season (here 10 Dec–6 Jan winter, 20 Oct–2 Nov harvest, else none) and sets
`data-season` (on `<html>` in a site; on the block in the demo, where a select can force it). CSS: under
`[data-season=winter] .logo:is(:hover,:focus-visible)` the cap fades down 5 px in 200 ms ease-out and nine flakes play
once (900 ms, staggered up to 240 ms). Own art only.
A11y: the link keeps its name; all art `aria-hidden`. Reduced motion: the date gate returns "none"; forced, the cap
shows and no flakes are drawn.
Note: the flakes run 900 ms, past the 300 ms UI limit — they are decoration on a hover that blocks nothing; shorten them
if they feel slow.
Tested: forced winter + hover → cap opacity ≈ 1 and 9 flakes animating; Off + hover → none; date function gave winter for
21 Dec and 3 Jan, none for 1 Jul, harvest for 31 Oct; by-date state is "winter" today and "none" under reduced motion
(where forced winter showed the cap and no flakes).
Closest: #553 Season swap.

**#900 Mascot covers its eyes**
What: a small creature above a login form follows the email text with its pupils; when the password field has focus it
covers its eyes with its paws; with "Show password" on it peeks with one eye.
Use when: light consumer products. Not for banking, health or anything where a joke at sign-in feels wrong.
How: pupils: measure the text up to the caret with `canvas.measureText` in the input's font, map 0…field width to −4…4
px. Paws below the drawing move up 60 px (200 ms ease-out) while focus is inside the password group (field + checkbox),
down in 140 ms when it leaves; with show on, one paw stops 19 px lower. If the checkbox is tapped without taking focus
(some mobile browsers), focus goes back to the field.
A11y: the drawing is `aria-hidden`; the form works without it; the checkbox is a real labelled input that switches
`type` between password and text.
Tested: pupils moved right 6.7 px after typing a long address; password focus → covered (paw top at or above the eye);
Show → peek, field type text, focus still in the group; back to email → uncovered; taps at 390 px covered and peeked.
Closest: #814 Agent eyes; #267 Cursor-reactive mascot.

## A colour rule from a video, checked (#901)

**#901 Fibonacci HSB palette** (from a video the user saw; checked and corrected here)
What the rule says: take the two largest Fibonacci numbers under 100 (55, 89). Pick a hue; **primary** = HSB(h, 55 %, 89 %).
**Background** = same hue at saturation 5 %, brightness 100 %. **Accent** = next Fibonacci number, 144: hue h + 144°
(subtract 360 if it goes over), same 55/89.
What it gets right: one hue family, a near-white tinted background, an accent far round the wheel. 144° is close to the
golden angle (137.5°), so the accent sits between a triad and a complement. The Fibonacci numbers are a memory aid, not
a law of colour.
What it leaves out, measured (WCAG 2, nine hues from 0° to 340°):
- **It has no text colour.** The video calls the background step "text". Add one: same hue, HSB(h, ~30 %, 13 %) → about
  16:1 on the background at every hue.
- **Primary is not a text colour.** On the background it reaches 1.35:1 (yellow) to 3.7:1 (violet): never 4.5:1.
  Use it for fills, buttons and large shapes.
- **No white text on the primary.** White on it is 1.4:1–4.0:1 and fails at every hue. Dark text on it passes
  (5.2:1–15.4:1).
- **Accent is decoration only**: 1.4:1–3.8:1 on the background. Highlights, dots, a hover line, never body text.
- Yellows and greens (h 40°–150°) wash out at S55 B89 on a near-white page; raise saturation or lower brightness there and
  re-check.
Check: run the four pairs (text/bg, dark-on-primary, primary/bg as non-text 3:1, accent/bg) through the contrast check in
`palettes.md` before use.
