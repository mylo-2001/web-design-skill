# Effects catalogue IX (#500–#582): preloaders, transitions, micro-interactions, UX principles, polish, effects, text animations, terms

From the author's own design notes. Palettes from the same notes are in `palettes.md` and fonts in
`typography-library.md`. Only what no design skill held yet is numbered here; everything else is mapped in
"Already covered elsewhere" at the end. † = defined from the name only (the notes give no description), so the build
is our reading of the name. Motion values come from `emil-design-eng`; every entry falls back to its final state under
`prefers-reduced-motion: reduce`.

## Contents
- A. Preloaders and intros (#500–#513)
- B. Section and page transitions (#514–#518)
- C. Micro-interactions and buttons (#519–#526)
- D. UX and animation principles (#527–#538)
- E. Polish, spacing and conversion rules (#539–#548)
- F. Website effects (#549–#553)
- G. Text animations (#554)
- H. Terms (#555–#558)
- I. Named carousels and components (#559–#561)
- J. More terms (#562–#569)
- K. Cookie banner styles (#570–#582)
- Already covered elsewhere

## A. Preloaders and intros (#500–#513)
Catalogue VII's loader rules apply to all of them: the page renders underneath and is never gated, once per session,
skippable, reduced motion skips it, a percent only if it is real. **Length:** the notes allow 1–2 s; this skill's
rule is ≤ 1 s for the intro itself plus ≤ 0.6 s exit, and never waiting on the intro for LCP. Tie the end to real
loading (fonts, hero image `decode()`), not to a fixed timer.

**500. Sliced letters**:
- The studio name enters cut into 3–5 horizontal strips that slide in from alternating sides and lock together; then the whole name moves up and reveals the site.
- Build: the wordmark repeated in N stacked copies, each clipped to one band (`clip-path: inset(a% 0 b% 0)`), `translateX(±40px)` → 0, stagger 40 ms, ease-out 500 ms. Real text in an `aria-label`.

**501. Icon steps aside for the name** (the notes' "spinning cube"):
- The brand icon appears centred (a short 3D turn, `rotateY` 0→360° with perspective), then slides left to make room while the name unmasks to its right; the hero rises from the bottom and settles with a slight zoom (1.04 → 1).
- Build: one timeline: icon `rotateY` 600 ms → icon `x: -40%` with the name's `clip-path: inset(0 100% 0 0)` → `inset(0)` 400 ms → hero `y: 100vh → 0` 600 ms ease-out.

**502. Blurred clip**:
- The hero video or image opens from a small rounded window to full bleed while it goes from blurred to sharp, and the headline enters at the same moment.
- Build: `clip-path: inset(30% 25% round 24px)` → `inset(0 round 0)` together with `filter: blur(16px)` → 0, 900 ms `cubic-bezier(.76,0,.24,1)`. Blur is costly: animate it on the video's own layer and keep it short. The scroll version is #181.

**503. Hero drop**:
- A short logo animation; as the logo moves up and out, the hero image comes down from the top and the title enters at the bottom.
- Build: logo `y: 0 → -60vh` and the hero `y: -100% → 0` in parallel (600 ms ease-in-out), then the title lines rise from a mask (#54), stagger 60 ms. Opposite directions read as one camera move; do not add a fade.

**504. Focus pull (blur to sharp / camera focus)**:
- Logo version: the logo starts blurred and slightly small, comes into focus while scaling 0.96 → 1, then fades and the hero appears.
- Hero version: the hero image is already there, blurred and zoomed (1.15); the "camera" pulls back to 1 as it sharpens, and the headline fades in with a 200 ms delay.
- Build: `filter: blur(12px) → 0` with `scale`, 700–900 ms ease-out. The hero version needs no overlay at all, so it is the cheapest intro that never hides content.

**505. Liquid typography**:
- The logo appears through a liquid distortion that settles into crisp letters.
- Build: SVG `feTurbulence` + `feDisplacementMap` on the wordmark, animate the displacement `scale` 40 → 0 (and `baseFrequency` slightly) over 800 ms; drop the filter at the end so the text renders sharp. Related: #23 (liquid distortion on images).

**506. Film frame**:
- Black letterbox bars frame the screen like a cinema; the logo shows inside the frame, then the frame grows until it fills the viewport and reveals the hero.
- Build: one overlay with a transparent centre via `box-shadow: 0 0 0 100vmax #000` on an inset box, or four bars; animate the box `inset` from `12vh 8vw` to `0`. Brand fit: film-like brands, video-led heroes.

**507. Grid collapse**:
- The screen starts as a grid of small rectangles; they fly to one central point, the point holds for a beat, then expands as a circle or square that reveals the site.
- Build: a CSS grid of 8×5 tiles (decorative, `aria-hidden`), each translated to the centre with a stagger by distance, then one `clip-path: circle(0 → 150%)` on the overlay. Related exits: #374 column cover, #375 pixel blocks.

**508. Origami reveal**:
- The screen looks like a flat paper sheet; folds open one after another, revealing the hero underneath.
- Build: 3–4 panels, each a half of the remaining area, with `transform-origin` on the fold edge and `rotateX/rotateY` 0 → 180° (`backface-visibility: hidden`), 350 ms each, 120 ms overlap. Add a gradient on each panel during the fold for the paper shading.

**509. Portfolio intro (portfolio zoom, image mosaic, floating gallery)**:
- While the page loads, the projects come up on screen (as small tiles, or floating at different depths), settle into a clean grid, then the view zooms into the first project, which becomes the hero.
- Build: images are the real project thumbnails (already in the page), positioned with FLIP (#437) from scattered or stacked positions into a grid, then the chosen tile scales to full bleed (shared element, #20). The reverse, scrubbed on scroll, is #412.
- Only for portfolio-led sites: the work is the point. Use ≤ 12 images and decode them before the move.

**510. Image flip intro**:
- Project images appear as flat panels that flip in 3D one after another, each revealing the next image on its back; the last panel grows into the hero.
- Build: a two-faced card (`transform-style: preserve-3d`), `rotateY(180deg)` per flip 400 ms, swap the hidden face's image between flips; end with a FLIP into the hero frame. Keep it to 3–4 flips.

**511. Slot stop (infinite image scroll)**:
- A vertical column of project images scrolls up fast, slows down like a reel, stops on the featured project and opens into the hero.
- Build: a translated strip with a decelerating tween (`power4.out`, 1.2 s) ending exactly on the target image, then #509's zoom. A drum variant is #304.

**512. Lightning reveal**:
- A thin electric line travels across the screen and leaves a glowing trail; the site appears behind the line as it passes; the logo flashes briefly before the hero takes over.
- Build: an SVG polyline with a jagged path drawn with `stroke-dashoffset` (300–400 ms), a glow from a blurred copy, and the overlay's `clip-path: polygon()` following the line's x. Brand fit: energy, electrical and power companies.

**513. Chromatic align**:
- The logo starts as three offset colour channels (red, green, blue) that slide into register into one sharp mark, then a very short glitch reveals the site.
- Build: three stacked copies with `mix-blend-mode: screen` in pure R, G, B, offset ±6 px → 0 over 500 ms; the glitch is 2–3 frames of `clip-path` slices (≤ 150 ms). No flashing above 3 times a second (WCAG 2.3.1).

**Which intro for which brand** (the user's picks): letter explosion (#450) for creative agencies; cinematic
blackout (#454) for luxury and corporate; vertical shutter (#451) for architecture; morphing geometry for technology
and AI; image mosaic (#509) for portfolios; project card stack (#382) for creative studios; depth parallax reveal
(#216) for premium landing pages.

## B. Section and page transitions (#514–#518)

**514. Scribble transition** (the notes' "blue scribble"):
- A hand-drawn scribble stroke races across the screen and covers it, then draws off the other side and reveals the next page or section.
- Build: one thick SVG path (stroke-width ≈ 20–30 vh) drawn with `stroke-dashoffset` 0 → full (cover) and full → 2× (uncover), 350 ms each. The colour is the brand accent. Fits playful and handmade brands.

**515. Colour stack**:
- Two or three solid colour panels wipe across one after another, each a beat behind the last, before the new page shows.
- Build: N fixed panels with `transform: translateY(100%) → 0 → -100%`, stagger 60–80 ms, total ≤ 600 ms (#363 overlay band). Use the palette's background, secondary and accent in that order (`palettes.md`).

**516. Logo cover**:
- The logo mark grows from its place until it covers the screen, the new page loads behind it, and the mark then shrinks or masks out to reveal it.
- Build: the logo as a `mask-image` on a full-screen panel, `mask-size` from 40 px to 4000 px (or `scale` on an SVG), 500 ms ease-out; reverse on arrival. Works only with a solid, compact mark.

**517. Bending images**:
- Images curve like paper while the page scrolls fast, then flatten when the scroll stops.
- Build: WebGL plane per image (or one canvas for the gallery), vertex shader `pos.z += sin(uv.y*π) * velocity * k`; velocity from Lenis `lenis.velocity`, eased back to 0. Grids that warp around the pointer are #262.

**518. Brushstroke transition**:
- A painted brushstroke sweeps across and covers the view, then the next page shows through the stroke's gaps as it clears.
- Build: a brushstroke PNG sequence or an SVG mask with a textured stroke edge, scaled across the viewport, ≤ 700 ms. Use a real brush scan for the edge; a smooth vector edge reads as a wipe, not a brush.

## C. Micro-interactions and buttons (#519–#526)

**519. Success check**:
- After a save or submit succeeds, a check mark draws itself in a circle, then settles.
- Build: SVG circle + check path, `stroke-dashoffset` draw 250 ms + 200 ms, a slight scale pop (0.9 → 1, spring). Announce the success in text (`aria-live="polite"`), the mark is decoration. Use for real completions, not every click (#50 pulse to confirm).

**520. Avatar group hover**:
- Overlapping avatars spread apart on hover so each face shows, and the hovered one lifts with its name in a tooltip.
- Build: `margin-left: -12px` → `-4px` on the group's hover (150–200 ms), hovered avatar `translateY(-3px)` and `z-index` up; the tooltip is a real accessible label. Show a "+N" chip for overflow.

**521. Card stack hover**:
- A stack of cards fans out on hover (each rotates and shifts a little) to show there are several, and collapses on leave.
- Build: per card `rotate(i * 4deg) translateX(i * 10px)` with `transform-origin: bottom center`, 250 ms ease-out, stagger 20 ms. On touch, the first tap fans, the second opens. Formation galleries are #288–#306.

**522. Input clear with dissolve**:
- Clicking the field's clear (×) button makes the typed text dissolve into particles or blur out instead of vanishing.
- Build: copy the text to a span over the input, clear the input at once, animate the span `filter: blur(4px)` + `opacity 0` + small `translateY` per letter, 250 ms. Focus stays in the input; the clear is instant for the value, the animation is only the ghost.

(Ready tested code for #524–#526: `references/design-terms/demos/button-hovers.html`. Its demo 1, "liquid arrow", shows the older reading of #523 (a stretching
arrow shaft) and does not match the corrected entry below.)

**523. Liquid arrow button**:
- A pill with the label and a separate round arrow bubble at its end, joined by a liquid neck so the two read as one blob. On hover the bubble pulls away to the right, the neck stretches thin and snaps, and the bubble stands free as its own circle while the arrow turns from diagonal (↗) to straight (→). On leave the bubble slides back and the neck flows together again.
- Build: the pill and the circle are plain shapes inside one wrapper with a goo filter (SVG `feGaussianBlur` then an alpha-contrast `feColorMatrix`, #398); the label and the arrow icon sit above the filtered layer so the text stays sharp. Hover moves the circle with `translateX` and rotates the arrow −45° → 0°, timing from `emil-design-eng`. One link element, the bubble is decoration; reduced motion keeps the joined state and only turns the arrow.
- Source: details.so Vault, "Liquid Arrow Button" (paid Vault item; public preview clip only), checked 2026-12-21; idea only, our own code.

**524. Fast-forward button** †:
- Guess from the name; source not found on 2026-12-21.
- On hover the button's arrow is joined by a second one sliding in behind it, like a ⏩ fast-forward, with a short speed-up feel.
- Build: two arrows in a clipped box; on hover the first moves right by its width and the second enters from the left, with a small stagger (timing from `emil-design-eng`). For "next" or "skip" actions.

**525. Side swap button** †:
- Guess from the name; source not found on 2026-12-21.
- The icon and the label swap sides on hover (icon left → right), sliding past each other.
- Build: a flex row with two copies of the icon at both ends inside `overflow: hidden`; hover moves the label by the icon's width and slides the icons in and out (timing from `emil-design-eng`). Related: #397 arrow shift (same idea for arrows only).

**526. Viewfinder button** †:
- Guess from the name; source not found on 2026-12-21.
- On hover, four camera-viewfinder corner brackets close in around the button (or a card), like framing a shot.
- Build: four absolutely positioned L-shaped borders (`::before`/`::after` on two wrappers) moving from a wider inset to a tight one on hover (timing from `emil-design-eng`). Good for portfolio and photography links, and as a focus style (also on `:focus-visible`).

## D. UX and animation principles (#527–#538)

**527. User control and freedom** (Nielsen heuristic 3):
- People choose things by mistake and need a clearly marked way out: undo, cancel, back, close, without a long path.
- Apply: every modal closes with Esc and a visible close button; every multi-step flow has Back that keeps the answers; destructive actions prefer undo (#31 undo instead of confirm).

**528. Visibility of system status** (Nielsen heuristic 1):
- The interface always tells people what is going on, within a reasonable time: loading, saving, saved, offline, failed.
- Apply: feedback within 100 ms of any action (press state), progress for waits > 1 s (#44), "Αποθηκεύτηκε 14:02" after saves, a visible offline banner.

**529. Feedforward**:
- Before an action, show what it will do: a button that says "Διαγραφή 3 αρχείων", a hover preview of the result, a drag ghost showing where it will drop.
- Apply: descriptive button labels (#35), previews on hover for filters and themes, drop-zone highlight while dragging. Feedback says what happened; feedforward says what will happen.

**530. Poka-yoke (mistake-proofing)**:
- Design so the wrong action cannot be done, instead of warning after it is done.
- Apply: disable dates outside the allowed range in the picker; masks and `inputmode` for phone and ΑΦΜ; selects instead of free text for known values; prevent a double submit (#207); type-to-confirm only for irreversible deletes.

**531. Hover intent delay**:
- Menus and tooltips that open on hover wait a short moment so a pointer passing over does not open them.
- Apply: open delay 100–150 ms for menus, 300–500 ms for tooltips; close delay 100–300 ms so a short slip does not close them; once one tooltip is open, the next opens instantly (warm-up). Diagonal movement into a submenu is #88.

**532. Illusion of completeness**:
- When content looks finished at an edge, people stop scrolling; a cut-off row signals more.
- Apply: let carousels and lists show a partial next item; avoid a full-width band that ends exactly at the fold (a "false floor"); use a soft fade or a peeking card at scroll edges. Signifiers of more content are in `ux-laws`.

**533. Object constancy**:
- An object that moves, changes size or changes state stays recognisably the same object, so people do not lose track of it.
- Apply: animate a list item to its new place on sort (FLIP, #437) instead of re-rendering; expand a card into its detail (#51, #20); keep the same colour and icon for the same item across views.

**534. Common fate**:
- Elements that move together are seen as one group (Gestalt).
- Apply: animate a group with one timeline and the same easing, so it reads as a unit; elements that do not belong must not share the motion. Stagger inside the group (#17) stays within 30–80 ms or the group breaks apart.

**535. Inertial scrolling (fling)**:
- After a fast swipe, content keeps moving and slows to a stop, as if it had mass.
- Apply: keep native scrolling wherever possible (it is already inertial). For custom drag areas (canvases, carousels, maps) continue with the release velocity and an exponential decay (~0.95 per frame), then snap if snapping is used; rubber-band at the edges (#53).

**536. Toast stacking**:
- Several toasts stack as a compact pile (each behind the previous, smaller and dimmer) and expand to a list on hover or focus.
- Apply: max 3 visible; newest on top; each pauses its timer while hovered or focused; toasts with actions stay until dismissed. The motion details are in `emil-design-eng` (Sonner-style).

**537. Pose to pose (and straight ahead)** — the animation principle missing from `ui-animation-principles`:
- Pose to pose: define the key states (keyframes) first and let the tween fill between them. Straight ahead: animate frame by frame (or by physics) for organic, unpredictable motion such as smoke, particles, fluid.
- Apply: UI motion is pose to pose (start and end states in CSS, the engine interpolates); simulations (#456 fluid, particles) are straight ahead.

**538. Visual hierarchy**:
- The order in which the eye reads the page, set by size, weight, contrast, colour, position and space.
- Apply: one dominant element per view (the H1 or the hero image), then 2–3 levels, not 6; check with a squint or blur test: the order must survive the blur. Emphasis by isolation is Von Restorff (`ux-laws`).

## E. Polish, spacing and conversion rules (#539–#548)

**539. Fewer alignment lines**:
- Every distinct left edge in a layout is a line the eye must track; fewer lines look calmer and more designed.
- Apply: align text, images and buttons to the same few columns; avoid centring one block in a left-aligned page; count the distinct x-positions in a screenshot and remove the accidental ones.

**540. Meta tags and preview image**:
- A shared link shows the title, description and a 1200×630 preview image; without them it looks broken in chats and social posts.
- Apply: per page `<title>`, `meta description`, `og:title`, `og:description`, `og:image` (absolute URL, 1200×630, < 300 KB), `og:url`, `twitter:card="summary_large_image"`, and a favicon set. Check with a link-preview debugger before launch.

**541. 24 fps or more**:
- Frame-based animation (image sequences, sprite sheets, Lottie, videos) needs at least 24 frames per second or it looks choppy; UI transitions run at the screen's rate (60–120 Hz).
- Apply: export sequences at 24–30 fps; never `steps()` a UI transition; a deliberately "stop-motion" or film-grain look is the exception (#426 grain at 8–12 fps).

**542. Fade overlaps as a group**:
- When overlapping elements fade together, fading each one separately shows the overlaps darker during the fade.
- Apply: fade the parent (one opacity on the group, which flattens it) instead of each child; or use `will-change: opacity` on the group container. Same for overlapping avatars, stacked cards, icon + label.

**543. Hang the quote marks** (hanging punctuation):
- Opening quotation marks and bullets sit outside the text column, so the letters align on one clean edge.
- Apply: `hanging-punctuation: first` (Safari only so far), otherwise a negative `text-indent` equal to the quote's width (≈ −0.4 em) on pull quotes and big headlines.

**544. Spacing scale rules** (the notes' 5 gap rules):
- **One scale**: every gap comes from one spacing scale (e.g. 4, 8, 12, 16, 24, 32, 48, 64, 96), no one-off values.
- **Snap to 8**: sizes and gaps are multiples of 8 (4 for tight UI), so everything lines up.
- **Group close**: related things sit closer together than unrelated ones (proximity).
- **Three sizes max**: one view uses at most three gap sizes (small inside groups, medium between groups, large between sections).
- **Pad big text**: large headings get more space around them, proportional to their size (use `em`, e.g. `margin-block: 0.6em`).

**545. Sticky action bar**:
- On long forms, product pages and mobile checkouts, the main action stays visible in a bar pinned to the bottom (or top) of the viewport.
- Apply: `position: sticky; bottom: 0` inside the form with the total and the primary button; respect the safe area (`env(safe-area-inset-bottom)`); do not cover the last field: add bottom padding equal to the bar's height.

**546. Total price upfront**:
- Show the full price (taxes, delivery, fees) as early as possible, not only at the last step; surprise costs are the main reason carts are abandoned.
- Apply: "Σύνολο με ΦΠΑ" next to every price where the buyer is a consumer; estimated delivery on the product page; the same total in the sticky bar.

**547. Live preview**:
- Settings, editors and configurators show the result as the user changes options, without a separate "preview" step.
- Apply: update the preview on `input` (debounced 100–200 ms for heavy renders); keep a clear Apply or Save if the change is not yet saved; show the before/after where it helps (#22 before/after).

**548. Urgency in words, not alarms** †:
- Guess from the name; source not found on 2026-12-21. Our reading: when something is time-sensitive, say it in plain words ("Λήγει σε 2 ημέρες", "Τελευταία ημέρα υποβολής") instead of flashing red badges or countdowns.
- Never fake urgency (countdown timers that reset, "only 2 left" that is not true): that is a dark pattern (`ux-laws`).

## F. Website effects (#549–#553)

**549. Magnifier**:
- A round lens follows the cursor over a product or a drawing and shows that area enlarged.
- Build: a circle with the same image as background at 2–3× size, `background-position` set from the pointer (`-(x*zoom - r)px`), `pointer-events: none`. On touch: tap to open a zoomable lightbox instead. For construction drawings and product details.

**550. Text pressure**:
- The letters of a headline change weight and width with the distance from the cursor: near ones swell, far ones thin out.
- Build: a variable font with `wght`/`wdth` axes, per-letter `font-variation-settings` from distance (rAF, clamp to the font's range). Reserve the width so the line does not reflow (#10). Real text stays one element (`aria-label`).

**551. Video ribbon** †:
- Guess from the name; source not found on 2026-12-21.
- A strip of video clips moves across the page as a ribbon (curved or tilted), like a film strip through the layout.
- Build: a marquee of muted, looping, small videos on a 3D-rotated track (`rotateX/rotateZ`), only playing while visible, with a Pause button (WCAG 2.2.2). Poster frames for reduced motion.

**552. Swimming pixel creatures**:
- Small pixel-art animals swim or roam across a section and scatter away from the cursor.
- Build: canvas with 20–60 sprites moved by a boids flock (separation, alignment, cohesion) plus a flee force from the pointer; integer positions and `image-rendering: pixelated` keep the pixel look. Pause off-screen. Playful and kids' brands only.

**553. Season swap**:
- The hero scene changes season (or time of day, weather) on a toggle or with scroll: summer → autumn → winter, with the same photo or illustration.
- Build: 2–4 graded versions of the same image crossfaded (or one image with CSS filters and overlays for snow, leaves), plus a matching palette swap through custom properties. The day/night version is #248.
- Construction fit: one project photographed in different seasons shows durability.

## G. Text animations (#554)

**554. Text animation set** (the notes' list, minus those already in the skill):
- **Blur in**: each word or line goes from `blur(8px)` + `opacity 0` to sharp, 400 ms, stagger 40 ms.
- **Letter bounce**: letters rise and overshoot once (`back.out(2)` or a spring), stagger 25 ms. Headlines only.
- **Wave**: letters bob up and down in sequence (`translateY` sine with a per-letter phase). Loop only on hover, never on reading text.
- **Tracking expand**: a headline settles from wide `letter-spacing` (0.3 em) to its normal tracking while fading in. Animate `letter-spacing` only on short lines; on long ones animate `transform: scaleX` of the line instead to avoid reflow.
- **Outline fill**: the text starts as an outline (`-webkit-text-stroke`) and fills from bottom to top (a `background-clip: text` gradient or the mask from #461).
- **Squiggle underline**: a wavy underline draws under a link on hover (`stroke-dashoffset` on an SVG wave path, 300 ms).
- **3D extrude**: the text gains depth through stacked `text-shadow` layers (1 px steps in a darker shade) that grow on hover or on entrance.
- **Zoom punch**: a word scales from 1.4 to 1 with a hard ease-out and a tiny shake, for one key word. Once per page.
- **Strike and replace**: an old word is struck through by an animated line, then the new word types or drops in next to it ("~~ακριβό~~ προσιτό"). Keep both in the DOM for screen readers (`<del>`/`<ins>`).

## H. Terms (#555–#558)

**555. Drop cap**: the first letter of an article set large, spanning 2–3 lines. Use `initial-letter: 3` (Safari, Chromium) with a float fallback. Editorial pages only, never on UI text.

**556. Ligature**: two or more letters drawn as one glyph (fi, fl, ffi). Standard ligatures are on by default (`font-variant-ligatures: common-ligatures`); turn them off in code and in tracked-out capitals (`font-variant-ligatures: none` with `letter-spacing` > 0).

**557. Truncation**: cutting text that does not fit, with an ellipsis. One line: `text-overflow: ellipsis; white-space: nowrap; overflow: hidden`; several lines: `line-clamp: 3` (`-webkit-line-clamp`). Always make the full text reachable (title attribute is not enough on touch: tooltip, expand, or the detail page); never truncate numbers, names in tables that people compare, or legal text.

**558. Lightbox**: an overlay that shows an image (or gallery) large over a dimmed page. Built on `<dialog>` with focus trap, Esc and a close button, arrow keys for next/previous, swipe on touch, the image's alt text kept; open with a FLIP from the thumbnail (#437).

## I. Named carousels and components (#559–#561)
The notes list these by name. The names come from components of a paid library, horizonx.so (Glass Exit Carousel,
Reel Flux, Fold Carousel, Axle Bloom, Glyph Rocker). The descriptions below come from its public pages and preview
frames. Our builds are #903–#907 in catalogue XXV (`effects-catalogue-xxv.md`, demo `demos/carousels-ten.html`).
Take the behaviour only: the library's licence forbids reusing or redistributing its component code. Every one of
its carousels shares one post effect, a speed smear with a colour fringe; ours is #902.

**559. Glass exit carousel / reel flux carousel**:
- Glass exit: poster cards ride a **diagonal conveyor** from top left to bottom right, drifting by themselves, and
  drag scrubs it. The cards are slightly rotated and overlap. At the frame edge a card does not just slide off: it
  **flares like light through glass**. It swells, blurs, brightens and splits into red and blue. The centre cards stay
  sharp. Build: #904.
- Reel flux: one **endless photo ribbon** that **bends into a travelling sine wave** with drag or scroll speed and
  **relaxes flat** when the input stops. It is not a film reel with sprockets. Build: #905, from the same speed idea as
  #517 Bending images.
- Both move with the shared speed smear (#902): a streak along the motion and a colour fringe, sharp at rest.

**560. Fold carousel / axle bloom carousel**:
- Fold: a looping strip. The **centre card lies flat**, and its neighbours **fold away about their shared edges**,
  each fold shaded, and smear with a colour fringe while moving. Ours folds them as a paper accordion (away, back,
  away), chained edge to edge. Build: #906.
- Axle bloom: portrait cards **hinged on one glowing horizontal axle** turn over it **like a rolodex**. Cards above and
  below the axle fan into an X or bow-tie, the wheel is turned on a diagonal, and it eases into each card. Up/down
  buttons, drag and keys. It is not petals opening around a centre. Build: #903. Nearest older entry: #302 Rolodex.

**561. Rocker switch** (Glyph Rocker):
- A day/night theme switch built as a small 3D scene. A rounded slab, seen from three-quarters, **seesaws on a
  hinge**. Warm light **leaks from under the raised end as falling ASCII characters**. On toggle, **the sun arcs over
  the hinge and lands as the moon**, and the stage turns from cream to near-black with a violet glow, in about 1.1 s.
  Build: #907.
- Build rule: a real `<button role="switch" aria-checked>` with an accessible name ("Dark mode"). Announce the change.
  Press `scale(.97)` over 160 ms (emil-design-eng). Reduced motion swaps at once. A Pause button covers the falling
  glyphs. For a plain physical rocker without the scene, keep the earlier recipe: a 3D-tilted face (`rotateX ±12deg`)
  with an inner shadow, 120 ms, in skeuomorphic hardware style (#349). Related: #118/#245 theme switch, #248 night
  switch scene.

## J. More terms (#562–#569)

**562. Ink trap**: a notch cut into the inside corners of letters (where strokes meet) so that ink spreading on paper, or blur on a low-resolution screen, does not fill the joint. At large sizes the notches become a visible stylistic detail.
- Rule: ink-trap faces read sharp at small sizes; use the big, visible traps only in display headlines, never in body text. Check the font has Greek before choosing it (`typography-library.md`).

**563. Badge**: a small label or counter attached to another element (a "Νέο" tag, a count of unread items on an icon).
- Rule: numbers in tabular figures, cap at "99+", at least 4.5:1 contrast, and the meaning also in text for screen readers (`aria-label="3 νέα μηνύματα"`). One badge colour per meaning, not a decorative dot (AI tell, #326–#343). Animate only a change of count (#390), never a pulsing loop.

**564. Bottom sheet**: a panel that slides up from the bottom of a mobile screen over the page, for options, filters or details, without leaving the page.
- Rule: drag handle at the top, snap points (half and full height), swipe down or tap the backdrop to close, plus a visible close button; focus moves into it and returns on close; respect `env(safe-area-inset-bottom)`. On desktop the same content becomes a dialog or side panel. Built on `<dialog>`; spring in, shorter exit.

**565. Swipe to delete**: swiping a list row sideways reveals a delete action, or deletes on a long swipe.
- Rule: partial swipe reveals the red button, a full swipe past ~60 % deletes; the row collapses (height then opacity) and an Undo toast appears (#31). Always offer the same action without a gesture (a menu or a delete button) for mouse, keyboard and screen-reader users. Hold to delete is the stricter variant.

**566. Above the fold**: what is visible without scrolling on the first screen.
- Rule: the first screen says what the site or page is and holds one primary action; do not cram everything there — people do scroll when the first screen promises more (#532). Never hide it behind an intro or animation (catalogue VII loader rules). Check on a 360×640 phone and a 1366×768 laptop, the most common small screens.

**567. Floating action button (FAB)**: a round button floating at the bottom corner of a mobile screen for the screen's single main action (new message, add item).
- Rule: only one per screen, only for a primary positive action (never delete or share), ≥ 56 px, with an `aria-label`, above the safe area and never covering the last row of content (add bottom padding). It may extend into a labelled pill or grow into a menu (#415). Hide on scroll down and show on scroll up (#93) if it covers content.

**568. Segmented control**: a row of 2–5 joined buttons where exactly one is selected, for switching views or filters on the same content (Λίστα / Χάρτης, Μηνιαία / Ετήσια).
- Rule: use for 2–5 short, mutually exclusive options; more than that → a select or tabs. Semantics: `role="radiogroup"` with radios, or tabs if it switches panels; arrow keys move the selection. The selected indicator slides between options (#91), and the selected state differs by more than colour (#45).

**569. Infinite scroll**: more content loads automatically as you reach the bottom of a list, with no pages.
- Rule: fits feeds people browse (photos, news), not lists people search or compare (results, products) — those need pagination or a "Περισσότερα" button. Keep the footer reachable (load on a button after 2–3 batches), update the URL so Back returns to the same place (#43 preserve scroll), announce new items to screen readers, and show a skeleton row while loading (#106).


## K. Cookie banner styles (#570–#582)

Thirteen looks for the consent prompt of #477, which still sets the rules: nothing optional runs before consent,
**Reject all is as easy and as visible as Accept all** (same size, same row, same weight), no pre-ticked categories,
the choice is stored with a date and a version, a footer link reopens it, and **Necessary cookies are shown as an
always-on, locked toggle** (`disabled` + "Πάντα ενεργά"), never as a switch the visitor can flip. Pick the style
from the site's own palette and type; the colours below are the source's examples, with measured contrast.
**Button labels:** use the label colour in the last column, not white by default.

Working mechanism and eighteen professional looks: `cookie-consent`, #1697–#1702 and #1713–#1724.

| # | Style | Look | Example colours (bg · text · accent) | Fits | Cost | Button label on accent |
|---|---|---|---|---|---|---|
| 570 | Minimal floating card | small card bottom left or right, radius 16–20 px, soft shadow, small icon, 3 buttons | #FFFFFF · #202124 · #635BFF | SaaS, corporate, modern shops | low | white (4.7:1) |
| 571 | Dark glass | translucent dark panel, `backdrop-filter: blur`, hairline border (#69), white type, violet or cyan accent | #111318 · #FFFFFF · #8B5CF6 | AI, cybersecurity, tech | medium | white is 4.2:1: darken the accent a step (e.g. #7C3AED) |
| 572 | Bottom full-width bar | full-width bar, text left, buttons right, thin top border, no motion beyond a fade | #F5F5F2 · #242424 · #B49A67 | corporate, **construction**, business | low | dark text (5.7:1); accent never as text (2.5:1) |
| 573 | Luxury editorial | off-white card, serif title, generous spacing, hairline-border buttons, tiny line illustration | #F4EFE7 · #29231F · #B89565 | luxury, fashion, perfume, jewellery | medium | dark text (5.6:1); the cream ground is an AI tell anywhere but a luxury brand |
| 574 | Centred modal | dialog centred over a dimmed, lightly blurred page (#485 blurred modal depth), title, category toggles, buttons at the bottom | #FFFFFF · #171717 · #2563EB | shops, SaaS, marketplaces | medium | white (5.2:1) |
| 575 | Split panel | wide panel: graphic or illustration left, text and buttons right, asymmetric, large type | #17142B · #F5F0FF · #A78BFA | agencies, portfolios, startups | high | dark bg colour (6.6:1), not white (2.7:1) |
| 576 | Floating capsule | one-line pill at the bottom centre, short text, compact buttons, soft entrance | #202124 · #F8F8F8 · #39BFA7 | minimal sites, personal brands | low | dark bg colour (7.0:1) |
| 577 | Cyber panel | dark panel, monospace labels, neon border glow, one slow scan line | #080D0B · #D7FFE8 · #39FF88 | dev tools, cybersecurity, AI | high | dark bg colour (14.8:1); the scan line stops under reduced motion |
| 578 | Organic | soft green or beige card, organic shapes, round corners, small nature illustration | #EDF2E8 · #304234 · #789B61 | agriculture, eco, wellness | medium | text colour is 3.4:1: darken the accent (e.g. #5B7A47) or use it only as a border |
| 579 | Preference dashboard | first layer: short text + Accept all / Reject all / Settings; settings layer: overview, Necessary (locked), Analytics, Functional, Marketing, each a switch with an expandable description, then Save choices / Accept all / Reject all | #F8F9FA · #20252B · #4779D0 | shops, enterprise, SaaS | high | white is 4.3:1: darken the accent a step |
| 580 | Side panel | tall card slid in from the right edge, small illustration, compact text, buttons stacked | site palette | creative sites, portfolios | medium | site palette; must still show Reject all, not only Accept / Customize |
| 581 | Organic blob | soft rounded blob shape, pastel ground, own cookie illustration, round buttons, a slow float (stops under reduced motion) | site palette, pastel | food, lifestyle, playful shops | medium | check every pastel pair: pastel grounds rarely reach 4.5:1 with white |
| 582 | Cinematic overlay | whole screen dimmed with a light blur, large title ("Η ιδιωτικότητά σας μετράει"), three equal options in one row, clip-path reveal; the site stays visible behind | dark overlay, site accent | luxury landing pages, studios | high | blocks the page: modal rules below apply |

**Variants from the same notes:** editorial version with a black Accept button and "Customize" as an underlined
link — allowed only if Reject all is a real button of the same weight as Accept; split version with title and text
left and the three buttons right (no graphic), staggered entrance; bar with a slide-up entrance; card with the title
"Σεβόμαστε την ιδιωτικότητά σας". A glowing or animated **Accept** button alone is a dark pattern (it makes accept the
easier choice): animate both or neither.

**What the banner holds** (both notes agree): Accept all, Reject all, Settings (Customize), categories Necessary
(always on, needs no consent when strictly necessary for the service), Functional, Analytics and Marketing (each
optional, off by default), Save choices, and links to the Privacy Policy and the Cookie Policy. Consent is specific
per category and can be withdrawn as easily as given (the footer link reopens the same panel).

**Rules for all thirteen:**
- The first layer must hold Accept all **and** Reject all; "Settings" alone next to "Accept" is the hidden-reject dark
  pattern. Toggles off by default; the visitor's switch state is the only consent.
- Modal styles (#574, #579 settings layer, #582, and #575 as an overlay) block the page: allowed only when the law of the market requires an answer
  before tracking AND the site would otherwise load trackers; otherwise use a bar, card or capsule that leaves the
  content usable (#477). A modal traps focus, has a heading, and Esc = Reject all, never Accept.
- Built as a real `<dialog>` or `role="region"` with `aria-label`, buttons are `<button>`, switches `role="switch"`
  with `aria-checked`; reachable first by keyboard; ≥ 44 px targets; not covering a sticky action bar (#545) or the
  contact button.
- Entrance ≤ 250 ms ease-out, exit shorter; no motion under reduced motion. Never shown again once answered, until the
  policy version changes.
- The texts say what each category does in plain words, link to the cookie policy, and exist in every site language.

**Library pointer**: Magic UI (`magicuidesign/magicui`) has its own skill, `magic-ui` (install, licence, reduced motion,
contrast). Take the technique, adapt it to the project's tokens, and check the licence (MIT vs Pro) before copying code.

## Already covered elsewhere
| Asked for | Where it is |
|---|---|
| 7 hero sections (expanding, shrinking, minimal, bold typography, abstract video, animated logo, circular) | `hero-and-scroll-scenes` (selection table, `references/hero-and-scroll-scenes/heroes.md`) |
| Curtain lift | #446 push reveal |
| Gradient sweep (loader) | #388 gradient sweep + #446 |
| Letter explosion, staggered letter rise | #450 letter assembly, #54 masks |
| Split typography, cinematic blackout, dual curtain | #454 split-line reveal (turn the split 90° for left/right panels) |
| Vertical shutter | #451 column split, #374 column cover |
| Morphing geometry | `motion-effects-catalog` (svg-and-paths: shape morph) |
| Expanding circle | `hero-and-scroll-scenes` circular hero reveal |
| Infinite rotation (icon into the nav) | #455 logo + percent (FLIP to header), #501 |
| Project card stack | #382 photo deck intro |
| Particle assembly | #257 particle morph; `hero-and-scroll-scenes` particle scenes |
| Depth parallax reveal | #216 layered image reveal |
| Liquid wipe | `motion-effects-catalog` transitions; #439 curved wipe |
| Clip reveal, diagonal clip reveal | #369 inset clip-reveal, #80 diagonal full screen |
| Fade and sweep | #363 blur-fade + #388 |
| Colour flood transition | `motion-effects-catalog` transitions; #374 column cover |
| Parallax, scroll animations, cursor interactions, media showcase, section and page transitions | catalogues V–VII (#363–#412, #442–#445) |
| 3D tilt | #314 and `design-taste-frontend` (parallax tilt card) |
| Number pop-in, number count-up | #390 number flow, #131 count-up |
| Text state swaps ("Saving… → Saved") | practical hacks (button keeps width, label says the state) |
| Confetti burst | `motion-effects-catalog` entrances and feedback |
| Gooey plus reveal | #398 goo button + #415 grows into a menu |
| Icon swap | #52 icon crossfade |
| Error shake | #464 |
| Skeleton loader | #106 |
| Shimmer text, organic shimmer | `motion-effects-catalog` entrances and feedback |
| Dropdown menu morph | #406 shared morphing menu panel |
| Toast open/close, like button, checkbox check | `emil-design-eng`, `ui-animation-principles` |
| Learn more hover | #397 arrow shift |
| 9 laws for app design (Jakob, Hick, Fitts, Von Restorff, Doherty, Miller, goal gradient, aesthetic-usability, peak-end) | `ux-laws` |
| Squash and stretch, anticipation, staging, follow through, slow in/out, arcs, secondary action, timing, exaggeration, solid drawing, appeal | `ui-animation-principles` (pose to pose added as #537) |
| Bigger hit areas, Postel, frequency of use, Tesler, labour illusion, Zeigarnik, closure, banner blindness, signifiers, common region, proximity, smart defaults, dark patterns | `ux-laws` |
| Visual stability, layout shift | #10 |
| Shared element transition | #20 |
| Chunking, change blindness | `ux-laws` |
| Direct manipulation | #143 |
| Odometer | #390 |
| Menu aim | #88 safe-triangle dropdown |
| Skeleton screens | #106 |
| Elevation | #70 layered shadows |
| Scrim | hero effects and UX rules (text over images) |
| Shape morphing | `motion-effects-catalog` |
| Inline validation, recognition | #441, #440 |
| Progressive disclosure | #15 |
| Scroll snap, sticky headers | catalogue VI, #93 hide-on-scroll |
| Spatial model | `emil-design-eng`, `ui-animation-principles` |
| Spinner delay | `ux-laws` (spinner only after 300–500 ms) |
| Undo buttons | #31 |
| Empty states | #47 |
| All shades the same hue, no thin small text | practical hacks (#207–#215) |
| Buttons on one line, tint shadows on colour | `design-taste-frontend` |
| Keep the focus ring | #37 visible keyboard focus |
| Nothing scrolls sideways | `design-taste-frontend`, `scroll-effects` |
| Full screens in svh | #486 |
| One primary button | #40 main button, same spot |
| Forgiving search | #475 site search |
| Icons need labels | #52, #417 |
| Address autocomplete | UX rules (format hints, `autocomplete` attributes) |
| Recently viewed | `ux-laws` (recognition) |
| Text scramble | #389, #399 |
| Magnetic buttons | #434 |
| Turning product, 3D product flip | `hero-and-scroll-scenes` flavor spin, #270 |
| Stacking cards | #134, #183 |
| Sideways scroll | #438 |
| Light-up words | #180 |
| Drag canvas | #409 |
| Speed marquee | #315 tie motion to scroll speed |
| Liquid cursor reveal | #219 |
| Agentic build, 3D page flythrough, hyperspace tunnel, grain dissolve | `hero-and-scroll-scenes` (`references/hero-and-scroll-scenes/more-scenes.md`) |
| Object click momentum | `motion-effects-catalog` pointer and physics |
| Bouncy button | `motion-effects-catalog` pointer and physics |
| Arrow shift, arrow reveal, rollover | #397, #395, #394 |
| Pixel dissolve | #217 pixelate on move |
| Dock | #436 |
| Liquid glass | #344 |
| Frosted glass menu, bending tab bar, stretchy highlight | #222, #227, #91 |
| Journey scroll, layer build, locked focus | `hero-and-scroll-scenes` page road and exploded view; #433 scrollytelling |
| Thread to polo, harvest scroll † | the scroll-morph pattern of #457 (one object transforms through stages with scroll) |
| Galaxy hover reveal † | #219 hero hover reveal with a particle layer (#109) |
| Moving sky | #221 |
| Heat map | #139 (thermal gradient map) |
| ASCII reveal | #195, #423 |
| Eyes that follow you | #267 |
| Halftone hover | #250 |
| Zoom into the screen | `hero-and-scroll-scenes` (zoom-through) |
| Tunnel 3D | `hero-and-scroll-scenes` photo tunnel |
| Fluid cursor | #456 |
| Carousel ring, spiral flux carousel | #411, #304, `hero-and-scroll-scenes` spiral gallery |
| Image trail | #224 |
| Cloth flag | #460 silk page |
| Metaball lava | `hero-and-scroll-scenes` effects (gooey), #398 |
| Particle galaxy | #109 state orb, #136 particle shapes |
| Hamburger menu, command palette, bottom sheet, breadcrumbs | navigation patterns #74–#101 (#85 command palette, #90 breadcrumbs), #564 bottom sheet |
| Layout shift, tabular numbers, x-height, OKLCH, widow, safe area, combobox, optimistic update | craft entries #1–#20 in `guide.md` |
| Pull to refresh | #129 |
| Dark pattern | `ux-laws` (dark patterns), #548 |
| Typewriter, word stagger | `motion-effects-catalog` text and numbers |
| Mask rise | #54 |
| Scramble decode | #389 |
| Gradient flow | #388 |
| Marker highlight | #387 |
| Rotating word | #107 |
| RGB glitch | #513, `motion-effects-catalog` text and numbers |
| Letter flip | #29 split-flap |
| Split halves | #454 |
| Visual hierarchy | #538 |
| Peak-end rule | `ux-laws` |
| Von Restorff | `ux-laws` |
| Hanging punctuation | #543 |
| Truncation | #557 |
| Hamburger menu | navigation patterns, `ux-laws` |
