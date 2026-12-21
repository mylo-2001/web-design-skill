# Effects catalogue XXV (#902–#911): carousels with speed, a light-leak switch, scroll product films

Ten effects in two groups. The names of #903–#907 follow components of a paid library, horizonx.so (Axle Bloom,
Glass Exit Carousel, Reel Flux, Fold Carousel, Glyph Rocker). #902 is the post effect all of its carousels share.
#908–#911 were seen in public preview clips on sceneai.art, land-book.com and recent.design. Everything was rebuilt
from public previews only: **the code, drawings, names and wording are ours**. No code, export, prompt, text or frame
was taken, and none may be: the library's licence forbids reusing or redistributing its component code, and the three
galleries forbid reuse and AI training. Take the behaviour, write your own.

Scene timings below belong to the scene. Timings for buttons and the switch press follow `emil-design-eng`
(press `scale(.97)` over 160 ms with `cubic-bezier(.23,1,.32,1)`).

**Ready code, open and copy:** `references/design-terms/demos/carousels-ten.html` (#902–#911, one file, no library, every picture
drawn by the page with canvas or SVG).

Shared rules in the demo, used by every entry below:
- With reduced motion each effect shows its end state: no smear, no wave, no drift, instant swaps, pinned scenes
  unpinned with all their text listed. There are no Pause buttons, because nothing loops.
- Anything that moves for 5 s or more has a Pause button (#904 drift, #907 falling glyphs).
- Every loop runs only while its element is on screen (IntersectionObserver) and the tab is visible, and stops
  itself once it is at rest. A still carousel costs nothing.
- Canvas DPR is capped at 2. There is no WebGL.
- Nothing changes size after load. Positions that follow the scroll use `transform`, never `top`/`left`: measured
  CLS is 0.
- Carousels: a focusable region with `aria-roledescription="carousel"` and a label naming its keys. Previous and
  Next buttons are 44 px. The current card is announced in a polite live region. Touch uses `touch-action: pan-y`,
  so a vertical swipe always scrolls the page.

## Which one to choose

| The piece should… | Take |
|---|---|
| make any moving carousel feel fast and physical without a new component | 902 speed smear with colour fringe |
| show 5–8 portrait cards as one object that turns, a signature gallery | 903 axle rolodex |
| run a poster or campaign wall that moves by itself, with a striking way out | 904 diagonal conveyor with a glass exit |
| answer drag and page scroll with something liquid, in a photo strip | 905 wave ribbon |
| keep one card readable while its neighbours stay visible but tucked away | 906 fold carousel |
| make a theme switch the memorable detail of the page | 907 glyph-light rocker theme switch |
| explain what a product is made of, one part per scroll step | 908 scroll exploded product |
| tell a place or a product's inside as a walk, one section per room | 909 exterior-to-interior fly-in |
| hand a full-screen hero over to the first proof line (logos, numbers) | 910 hero shrinks into a card, objects scatter |
| reward a finished task or a milestone | 911 badge unlock with a radial light burst |

**#902 Speed smear with colour fringe**
What: a moving card streaks along its own path in proportion to its speed, and its red and blue channels split
forward and back. The split is stronger towards the edge of the frame. At rest the card is pixel-sharp and the
filter is removed. It is one shared pass, used by #903–#906 and by any carousel you build.
Use: carousels, sliders and strips that move with drag, wheel or momentum. One switch in a demo or a settings panel
can turn it off. Not: on text the reader must read while it moves, on UI lists, or on a page with another
chromatic effect.
How:
- `smear(el, axis)` makes one SVG `<filter>` per element and returns `set(speed, edge, glass)`:
  - `feGaussianBlur stdDeviation="b 0"` (or `"0 b"` for axis y), so the blur is only along the axis. The filter
    works in the element's own coordinates, so a rotated or 3D-turned card streaks along its own path. #904 uses this
    by rotating a wrapper to the slant.
  - Three `feColorMatrix` passes keep only R, only G and only B, alpha kept. R gets `feOffset` +d along the motion,
    B gets −d, and G stays put. Two `feBlend mode="screen"` recombine them. Screen, not arithmetic add, keeps the
    alpha of soft edges from piling up.
  - `color-interpolation-filters="sRGB"`. Filter region −30 % / 160 %, so the streak is not clipped.
- Values, with v the speed in px/s along the axis and edge 0 at the frame centre and 1 at its edge:
  - blur b = min(14, 0.011 × |v|) px;
  - fringe d = min(12, 0.0045 × |v| × (1 + 2.5 × edge)) + glass px.
  - When both b and d are under 0.3 px, `style.filter` is cleared. Sharp at rest, and no filter cost.
- Speed is measured per frame from the change in position, so drag, wheel, keys, momentum and page scroll all feed it
  the same way. It is smoothed with `lerp(v, measured, 1 − e^(−14 dt))`.
Accessibility: reduced motion turns it off. The demo's "Smear on/off" button uses `aria-pressed`. The smear never
touches HTML text outside the cards.
Performance: the filter is rebuilt only for moving cards. 10 photos with a live filter plus the #905 wave ran at
53.6 fps while dragging, and the idle loops at 60 fps (Chromium headless, AMD Radeon 780M through D3D11).
Tested: in the flat demo strip, a 420 px drag gives a 10.35 px blur and a 10.46 px red offset. Control without a
drag: blur 0 and no filtered card. Filters are removed 2.6 s after release. With the toggle off, the same drag gives
blur 0.
Nearest: #517 Bending images (speed from Lenis, bends instead of smearing), #513 chromatic align (RGB split, but only
in a logo intro), #880 Motion-blur smear (WebGL, pointer-driven, for one photo).

**#903 Axle rolodex**
What: six portrait cards hang on one glowing horizontal axle and turn over it like a rolodex. The front card stands
up above the axle and one hangs below it. The others bunch near straight up and straight down, so the cards form a
bow-tie. The whole wheel is turned on a diagonal. It eases into each card and smears while turning.
Use: a gallery of 5–8 people, covers or products as a single object, as a page's main signature. Not: more than about
8 items, comparisons, or anything where all cards must be read at once.
How:
- Perspective 1100 px. The wheel is `rotateZ(−30deg) rotateY(12deg)`. Cards have ratio 0.8 (w/h) and width
  min(32 % of the stage width, 34 % of its height, 215 px). Each card's bottom edge sits on the axle,
  `transform-origin: 50% 100%`.
- Card angle θ = (i − pos) × 60°, wrapped to ±180°, then θ − 24° × sin 2θ. This bunching gives the bow-tie: the
  cards at ±60° and ±120° land at ±39° and ±141°. Then `rotateX(θ)`. Backfaces are visible, so the hanging card shows
  its mirrored print.
- Shade overlay opacity = 0.42 × (1 − cos θ)/2 + 0.18 × |sin θ|.
- Axle: 1.9 × card width, 6 px tall, a white-to-amber gradient with two amber `box-shadow` glows (14 px and 40 px).
  It sits inside the 3D context, so the cards pass through it.
- Easing: `pos += (target − pos)(1 − e^(−8 dt))`, settled in about 0.6 s.
- Input:
  - mouse drag: one card per 1.1 card heights, down turns forward;
  - touch: a sideways swipe turns it, so a vertical swipe still scrolls the page;
  - on release, the target is round(pos + clamp(speed × 0.12, ±1)), so a flick moves on one card;
  - ↑/↓ and PageUp/PageDown;
  - the wheel turns it (60 units per card) **only while the stage has focus**, so the page scroll is never trapped.
- Smear on axis y, with speed = card steps/s × (π/3) × card height and edge = |θ|/120°.
Accessibility: Previous and Next buttons. The live region says "Card 4 of 6: Ξύλο — wood". The cards are drawn
pictures. With real images, give the region a list of titles too.
Tested:
- ArrowDown eases 0 → 1 through 0.33, 0.55, 0.70… and the cards smear up to 10.4 px, then go sharp.
- Control: the wheel without focus scrolls the page by 240 px and leaves the card unchanged. With focus, the wheel
  turns it and the page does not move.
- The Next button announces "Card 4 of 6"; a mouse drag turns it.
- The resting angles include 0° and 180° (the bow-tie: ±39°, ±141°).
- At 390 and 320 px a sideways touch swipe turns it.
Nearest: #302 Rolodex (a cylinder axis, no glowing axle, no bow-tie), #560 (rewritten, see catalogue IX),
#289 peacock fan.

**#904 Diagonal conveyor with a glass exit**
What: posters ride a 33° slant from top left to bottom right and drift by themselves. At the frame edge each poster
swells, blurs, brightens and splits into colour, like light through the edge of a glass pane, instead of just
sliding off. Drag scrubs it.
Use: a campaign, festival or editorial wall, a portfolio with strong posters, a hero that runs by itself. Not:
behind text, or for items that have to be clicked while moving.
How:
- 10 posters. Width min(34 % W, 34 % H, 230 px), ratio 1.25 (h/w), slot gap 0.92 × width.
- Drift 46 px/s. Pause button.
- Each poster is a wrapper rotated by the slant, so #902's x axis is the path, holding an inner card counter-rotated
  to its own tilt (−11° to +10°).
- Edge factor e = smoothstep(0.5 L, 0.98 L, |u|), where u is the distance along the path and L is half the stage
  diagonal.
- Exit flare on the inner card:
  - `scale(1 + 0.38 e)`;
  - `blur(5e px) brightness(1 + 0.55 e) saturate(1 + 0.5 e)`;
  - opacity 1 − 0.85 × smoothstep(0.75, 1, e);
  - a 9e px colour fringe through #902's `glass` term, so it holds even at drift speed.
- Cards stack along the path inside their own stacking layer (`isolation: isolate`), so they never cover the
  controls. This was a real bug in the first build: the Pause button could not be clicked.
- Input:
  - a drag is projected onto the path;
  - on release, momentum decays with e^(−2.6 t) back to the drift;
  - ← → ↑ ↓ step to the next slot with `1 − e^(−7 dt)`.
Accessibility: Pause (`aria-pressed`). Keyboard steps. The hint is in the DOM. Reduced motion: no drift and no
smear; the edge flare stays as a still style.
Tested:
- 46.7 px of drift in 1 s.
- Every edge card (e ≥ 0.6) has blur, brightness and the smear filter. Every centre card has none.
- Pause: 0.0 px moved in 1 s and the loop stopped. A paused drag moved it 508 px along the slant.
- An arrow key moved to the next slot (253.7 px, slot 174.8 px, snapped to the grid).
- No frames off screen. A hidden tab stops it and showing the tab resumes it (hidden state faked through
  `document.hidden` and a `visibilitychange` event).
Nearest: #876 Diagonal carousel (24° slant, it only fades at the ends), #559 (rewritten), #222 frosted glass.

**#905 Wave ribbon**
What: an endless strip of photos lies flat. With drag or page-scroll speed it bends into a travelling sine wave, and
it relaxes flat about a second after the input stops.
Use: a photo or project strip in a playful or fashion brand, between two calm sections. Not: where photos must be
compared, or more than once per page.
How:
- 10 photos, width min(50 % W, 340 px), height 0.64 × width, no gaps. Each photo is cut into 14 vertical slices that
  share one background (`background-position` −j × slice width).
- Each slice: `translateY(A sin(kx + φ)) skewY(atan(A k cos(kx + φ)))`. The skew keeps neighbouring slices joined.
  Wavelength 1.7 photo widths.
- Amplitude target A = min(0.42 × photo height, 0.075 × |speed|). It rises at rate 10/s and relaxes at rate
  3.4/s, so it is flat about 1.3 s after the input stops.
- Phase φ moves at (2.2 + 0.004 |speed|) rad/s in the direction of motion, so the wave travels.
- Inputs only change the offset, and speed is measured per frame:
  - drag, with momentum e^(−3.2 t);
  - wheel with a horizontal delta;
  - ← → (one photo, `1 − e^(−9 dt)`);
  - page scroll moves the strip by 0.6 × the scroll delta while it is on screen.
- #902 smear per photo, edge = |x|/(W/2).
Accessibility: drawn photos in the demo; with real photos, add alt text in a list or caption. Keys. Reduced motion:
the strip still moves on drag, with no wave and no smear.
Tested:
- A 600 px drag gives an 85.5 px amplitude and moves 98 slices. Control with no input: amplitude 0.
- Flat again (0.00) within 3.5 s, and the filters are cleared.
- Wheel scrolling past it gives a 68 px amplitude. ArrowRight moves one photo.
- A touch drag at 390 and 320 px bends it (38–40 px).
- 53.6 fps while dragging on the real GPU.
Nearest: #517 Bending images, #551 Video ribbon, #559 (rewritten).

**#906 Fold carousel**
What: the centre card lies flat. Its neighbours fold like a paper accordion about their shared edges: the first fold
goes away from the viewer, the next comes back, and so on. Each fold is shaded. As you move, a card unfolds flat
when it reaches the centre.
Use: a gallery where one item is read and the rest stay visible as context, such as editions, rooms or chapters.
Not: more than about 10 cards, or small screens with long text on the cards.
How:
- 8 cards. Width min(30 % W, 34 % H, 200 px), ratio 1.3. Perspective 900 px.
- Fold angle by distance t from the centre:
  - 0 for |t| ≤ 0.5;
  - (|t| − 0.5) × 2 × 62° up to |t| = 1;
  - then cos(π(|t| − 1)) × 62°, so −62° at 2 and +62° at 3;
  - signed by side.
  This is continuous, so nothing jumps as cards pass the centre.
- **Chained edges:** the centre card is placed flat at x = t × width. Each neighbour starts at the free edge of the
  one before it: for `rotateY(a)` the edge vector is (cos a, −sin a) in x and z. There are no gaps and no overlaps.
- Shade: a gradient towards the card's far edge, opacity 0.6 × |sin a|. Cards beyond |t| = 3.6 are hidden.
- Easing `1 − e^(−8 dt)`. #902 smear on x, edge = |t|/2.5.
Accessibility: ← → keys, Previous and Next buttons, live region "Card 3 of 8: Orchard". The wheel acts only on a
horizontal delta.
Tested:
- At rest the angles are 0, +1.08, −1.08, +1.08 rad… (62°) and the centre shade is 0.
- ArrowRight brings card 2 flat to the centre (angle 0.00), with a 7.95 px smear while moving and sharp at rest.
- A drag moves it on, and the buttons announce.
Nearest: #560 (rewritten), #178 Door-fold sliders, #288–#306 carousel family (`t = i − focus`).

**#907 Glyph-light rocker theme switch**
What: a rounded white slab, seen from three-quarters, seesaws on a hinge across its middle. Warm light leaks from
under the raised end as falling ASCII characters. On toggle the slab rocks the other way. The sun lifts off, arcs
over the hinge facing the viewer, and lands as the moon. The stage turns from cream to near-black with a violet glow,
and the leaking light turns violet.
Use: the theme switch on a brand, portfolio or product site where the switch is a memorable detail. Not: in dense app
toolbars (use #118/#245 there), or twice on a page.
How:
- A real `<button role="switch" aria-checked aria-label="Dark mode">` holding a CSS 3D slab:
  `rotateX(56deg) rotateZ(−24deg) rotateY(tilt)`, with 7 layers 2 px apart for the thickness and a top face at 14 px.
- Tilt −9° (day, right end up) → +9° (night, left end up).
- One progress value t drives everything over **1100 ms** with an ease-in-out cubic. Toggling in mid-flight
  reverses from the current t over the remaining share.
- Sun/moon: one SVG.
  - Its position along the slab goes from +0.32 to −0.32 × slab width.
  - Its height = sin(πt) × 0.9 × slab depth.
  - In flight it turns to face the viewer, by applying the slab's inverse rotations scaled by sin(πt).
  - The rays scale to 0 and a mask circle slides in to cut the crescent, both between t = 0.38 and 0.62.
- Stage colours are interpolated: background #ebe5d8 → #0e0d15, ink #4a4336 → #c9c3e6, and a violet radial glow at
  opacity t.
- **Leak:** a canvas behind the slab.
  - The raised end's screen position comes from a 2 px marker inside the 3D slab (`getBoundingClientRect`), so it
    follows the 3D exactly.
  - Emission: 70 glyphs/s × lift (lift = |tilt|/9).
  - Each glyph comes out from the end, falls with 70 px/s² gravity, lives 1.4–2.7 s, is 12–19 px monospace and
    changes character about 3 times a second.
  - A radial glow of radius 0.42 × min(W, H) at alpha 0.5 × lift.
  - Colour rgb(255,157,46) by day and rgb(169,155,255) by night.
- Press: `scale(.97)`, 160 ms ease-out (emil-design-eng).
Accessibility: Space and Enter work because it is a button. `aria-checked` changes at once. A polite live region says
"Dark mode on/off". The "Day/Night" word is `aria-hidden` (the switch's state already says it). Pause stops the
falling glyphs. Reduced motion: instant swap and one still frame of the leak. In a real site the switch sets the
page theme; the demo only changes its stage.
Tested:
- Idle: 103 glyphs and the canvas changes.
- Click: `aria-checked="true"` at once, t = 0.465 at 0.5 s, t = 1 at 1.4 s.
- The icon moves 675 → 532 px (it crossed the hinge). The stage goes rgb(235,229,216) → rgb(14,13,21).
  "Dark mode on" is announced.
- Space toggles back, with "Dark mode off".
- Pause gives identical canvas frames and stops the loop.
- A tap toggles it at 390 and 320 px. 60 fps idle.
Nearest: #561 (rewritten), #118/#245 theme switch, #248 night switch scene, #139 ASCII glyph fields.

**#908 Scroll exploded product**
What: a drawn speaker sits in a pinned stage. As you scroll it comes apart into six labelled layers (top cap,
tweeter, woofer, amplifier board, battery, base) while its fabric shell fades. One short text block per step lights
the parts it talks about. Then it closes again.
Use: hardware, packaging, food or furniture pages that sell what is inside. Use it once, in place of a feature grid.
Not: for software, or with more than about 8 parts. Generate the frames with a video or 3D tool only when the drawing
cannot carry the product (#184).
How:
- Pinned run 420svh.
- Explode amount e = smoothstep(0.12, 0.34, p) × (1 − smoothstep(0.80, 0.96, p)).
- Part k moves (k − 2.5) × 40 × e viewBox units (the viewBox is 320 wide). The shell fades to 8 %.
- Labels fade in over e 0.5 → 1 and are moved with `transform` (they were first moved with `top` and caused CLS).
- Steps at p 0.16, 0.45 and 0.70. The parts not named in a step dim to 45 %.
- Text blocks cross-fade over 0.35 s with a 14 px slide.
- Layout: product on the left, text on the right. Under 700 px, product above and text below.
Accessibility: the drawing is `role="img"` with a label naming the six parts. All four text blocks are real HTML
`<h3>` + `<p>`, in reading order. Reduced motion: not pinned, the exploded state with labels, all text shown.
Tested:
- p = 0: closed, labels hidden. p = 0.55: e = 1, step 3, labels at 1. p = 1: closed.
- The steps run 0, 1, 2, 3 at p 0, 0.3, 0.55 and 0.8.
- 4 real headings.
- CLS 0 after the move to transforms.
Nearest: #21 Exploded view, #184 Frame-sequence scrollytelling, `motion-effects-catalog` Image sequence.

**#909 Exterior-to-interior fly-in**
What: the reader starts on the street in front of a drawn house. Scrolling walks the camera to the door and through
it into three rooms (hall, kitchen, studio), holding briefly in each. Each room carries one section's heading and
text.
Use: architecture, hotels, real estate, a museum, or a product told as a place. Not: as a gimmick for an ordinary
landing page, or with more than 4–5 stops.
How:
- Pinned run 460svh. Four flat layers (facade, three room walls) at z = 0, 1100, 2200 and 3300 units.
- Perspective P = 600. Each layer is scaled by s = P/(P + z − camera) about the stage centre. This is a manual
  perspective using 2D `scale`, so nothing behind the camera can render wrongly. A layer is hidden when s > 8.
- The doorway is centred on the vanishing point: 14 % × 34 % of the layer.
- Camera stops at −780 (street), 1100, 2200 and 3300. Each third of the scroll moves between 22 % and 92 % of its
  length with ease-in-out, so the camera holds at every stop.
- Room walls carry a 300vmax `box-shadow` in the room's accent colour, which reads as that room's side walls and
  floor.
- While the facade is in view, the rooms are clipped (`clip-path: inset`) to the facade's doorway. The first build
  showed rooms floating in the sky.
- The text panel for room i has opacity 1 − |camera − stop i| / (0.32 × 1100).
Accessibility: headings are real `<h3>`. Reduced motion: not pinned, the street view, and the three room texts as a
normal list. The SVGs are `aria-hidden`; the text carries the content.
Tested:
- At p 0, 0.37, 0.7 and 1 the camera is at −780, 1100, 2200 and 3300, and the text shown is street, hall, kitchen
  and studio.
- The facade is hidden once inside. 4 real h3.
Nearest: `hero-and-scroll-scenes` 3D Page Flythrough / Walkthrough Zoom, #184. New here: one room = one section,
and the doorway clip.

**#910 Hero shrinks into a card, objects scatter**
What: a full-screen hero picture with its headline shrinks into a rounded card near the top of the screen. Small
objects (dots, rings, stars, pencils, pills) spill out from behind it and settle across the page around one line of
proof ("Chosen by 1,200 small hotels").
Use: the hand-over from a mood hero to the first proof (logos, numbers, a quote). Not: when the hero's text is the
only call to action, or on pages that are already busy with motion.
How:
- Pinned run 300svh. e = ease-in-out(smoothstep(0.05, 0.70, p)).
- Card: width min(62 % W, 440 px), ratio 0.62, top at 20 %.
- The hero gets a uniform `scale` from 1 to card width / W, so nothing is stretched, plus a `clip-path: inset(…
  round r)` crop, so the card has its own ratio. The radius is divided by the scale, so it shows as 18 px.
- The headline fades over e 0.10 → 0.45. The proof line fades in over e 0.55 → 0.95.
- 20 objects (6 SVG shapes) start hidden under the card centre. Each starts after a delay up to 0.25 of e, and moves
  with cubic ease-out to a seeded spot in an ellipse below the card. Spots inside the text's box are pushed above or
  below it. Rotation up to ±150°, scale 0.5 → 1.
Accessibility: the hero is `role="img"` with a label. The headline and proof line are real headings. The objects are
`aria-hidden`. Reduced motion: the end state, not pinned.
Tested: hero width 1280 → 440 px; proof line opacity 0 → 1; objects visible 0 → 20, average spread 427 px. At 320 px
the objects stay clear of the text (checked on screenshots).
Nearest: #377 card joins the grid, #378 shrink into a marquee gap. The scatter is new.

**#911 Badge unlock with a radial light burst**
What: a dark badge with a lock. On "Unlock badge" it dips, light rays spin out from behind it with a shower of
sparks, and it flips to its coloured face. Its name ("First Light") rises in under it.
Use: rewards for finished onboarding, streaks, levels or milestones. Rare moments only. Not: for routine success
messages (use a toast), or several at once.
How (one 2.3 s timeline, under 5 s so no Pause):
- 0–300 ms: an anticipation dip of 6 %.
- 250–900 ms: 28 rays grow (cubic out) to 0.75 × the stage's longer side and turn at 0.35 rad/s. They fade between
  1300 and 2300 ms, with a warm core glow.
- 70 sparks from 250 ms: life 0.7–1.6 s, distance easing out, light gravity, size shrinking with life.
- 300–900 ms: `rotateY(0 → 180deg)`, cubic out, with an 8 % scale swell at the midpoint. The two faces use
  `backface-visibility: hidden`.
- 800–1100 ms: the name fades in and rises 8 px.
- 950 ms: announced. At 2.3 s the canvas is cleared and the loop stops.
- The button press is `scale(.97)` over 160 ms. The button becomes "Lock again".
Accessibility: the badge is `role="img"`, and its label changes from "Badge, locked" to "Badge, unlocked: First
Light". A polite live region says "Badge unlocked: First Light". Reduced motion: an instant flip with the name, no
rays, still announced.
Tested:
- Control before the click: 0 lit canvas samples. 0.55 s after the click: 71 789.
- At 1.45 s: `rotateY(180deg)`, name opacity 1, announced.
- At 3 s: the canvas is empty and the loop has stopped.
- A tap unlocks it at 390 and 320 px.
Nearest: #191 light rays, `motion-effects-catalog` celebration burst, #130 unlock wave card. The badge reveal is new.

## What was run, in one place

All tests used one file, the demo, with Python Playwright and Chromium, headless, launched with
`--use-angle=d3d11 --enable-gpu --ignore-gpu-blocklist`. The renderer was "ANGLE (AMD Radeon 780M, D3D11)". There is
no WebGL in the page; the flags only make the compositor and the fps realistic.

**Main suite (`test_ten.py`), 80 checks: 80 pass, 0 fail, on three runs in a row.**
- Desktop 1280 × 800.
- Phone 390 × 844 with touch, at 3×.
- 320 × 640 with touch, at 3×.
- Reduced motion.
- Each interaction test has a control without the interaction: no drag means no blur, no input means amplitude 0,
  the wheel without focus scrolls the page, no click means a dark canvas.
- Zero console errors in every run. CLS 0 on desktop, 390 and 320.
- No sideways overflow at 390 and 320, before and after the scroll scenes.
- Every visible button is 44 px or larger.
- Canvas DPR is 2 on a 3× screen.

**Extra checks (`extra.py`):**
- 60 fps for the #904 and #907 idle loops; 53.6 fps while dragging #905.
- A hidden tab stops #904 and showing it resumes it.
- The Tab order runs through every stage and button in page order.

**UNTESTED:**
- Safari and Firefox. SVG filters on 3D-transformed elements, `feBlend screen` and backface handling can differ;
  everything was checked in Chromium only.
- Real phones and their thermal limits.
- Screen readers. The live-region wording was only read from the DOM.
- That #902's fringe is larger near the edge was not measured. Only the speed terms were.
- A real `<video>` or photo source.
- High-refresh displays. The easings use time, not frames, so they should hold.
- One test-harness quirk, not fully explained: before the tests were reordered, a Playwright `tap` on #907 that
  followed CDP touch drags on other stages produced pointerdown/up but no click, in 3 of 4 runs. On their own, 6 of 6
  taps toggled at 320 and at 390 px. The suite now runs the taps first, and real-finger taps are untested.
