# Effects catalogue XXVII (#932–#937): six effects asked for by name

Glass folder cards, warp carousel, tilted grid hero, liquid glass logo reveal, peak chart, fuzzy critter footer. All six
names are components on 21st.dev, found with its search and watched as public previews on 2026-12-22. Sources:

| # | Source page | Author |
|---|---|---|
| 932 | `21st.dev/@kedhareswer/components/glass-folder-cards` | kedhareswer |
| 933 | `21st.dev/@louisstudios/components/warp-carousel` | Louis Studios |
| 934 | `21st.dev/@ruixen.ui/components/tilted-grid-hero` | ruixen.ui |
| 935 | `21st.dev/@shepovalovdenis/components/liquid-glass-logo-reveal` (MIT; its page credits zanwei/glass-icon-reveal, MIT) | shepovalovdenis |
| 936 | `21st.dev/@louisstudios/components/peak-chart` | Louis Studios |
| 937 | `21st.dev/@kedhareswer/components/fuzzy-critter-footer` | kedhareswer |

**The code, drawings, names and wording here are ours.** No component source was opened. The site's terms forbid scraping
and redistributing its content and give no right to its demos or previews, so take the behaviour and write your own.
"Seen" below is what the preview showed. "Inferred" is our reading of how it works. "Ours" is where our version differs.

**Ready code, open and copy:** `references/design-terms/demos/named-six.html` (one file, no library, every picture drawn by the page).
Add `?nogl` to its address to see the versions without WebGL.

Shared rules in the demo:
- WebGL2 only where the look needs it: #933 (lens), #934 (curved room), #935 (refraction), #937 (hair). #932 is CSS and
  #936 is SVG. Without WebGL2: #933 and #934 become a sideways scrolling row of pictures with alt text, #935 a plain
  tile with the mark in SVG, #937 standing critters combed on a 2D canvas. Buttons that would do nothing are hidden.
- Canvas DPR is capped at 2. Every loop runs only on screen and in a visible tab, and sleeps once nothing moves.
- A lost WebGL context is caught, and the scene is rebuilt when it returns.
- Buttons press with `scale(.97)` over 160 ms, `cubic-bezier(.23,1,.32,1)` (`emil-design-eng`).
- Use **one** of these as a page's signature. Two on the same page compete.

## Which one to choose

| The piece should… | Take |
|---|---|
| show a few groups of files or projects as objects to open | 932 glass folder cards |
| turn 6–8 strong cards into a showpiece whose drama grows with speed | 933 warp carousel |
| open a page with many pictures around one sentence | 934 tilted grid hero |
| introduce a mark once, on a launch or brand page | 935 liquid glass logo reveal |
| say one number and prove it with its curve | 936 peak chart |
| end a playful brand's page with something to touch | 937 fuzzy critter footer |

**#932 Glassmorphism folder cards**
What: a folder with a picture on its back panel and a frosted front. Colours and files behind the front glow through as
soft shapes. The front leans towards the pointer. A press tips it forward and fans the files out above it. A + key drops
a new file in.
Seen: the frosted front, the lean, the fan of three files, the + key, a light and a smoked version. The page also says it
assembles on scroll. Ours: a thumb notch in the front, four files at most, files that can be picked.
Use: project groups, a downloads page, a media library with 2–6 groups. Not: long file lists (use rows), or groups
people open dozens of times a day.
How:
- Layers, back to front: blurred shadow, back panel (picture, `clip-path: path()` with a tab), files, front.
- Front glass: `backdrop-filter: blur(13px) saturate(1.7)`. The tint goes from 35 % white at the top to 85 % at the
  bottom, so the glow lives above and the label sits on a nearly solid area. The smoked version uses #0d1b1c at 40–90 %.
- A 1.2 px SVG line follows the outline with a white gradient: bright top left, weak middle, bright bottom right.
- Lean: `perspective: 900px`, origin at the bottom edge, up to 15° on X and 7° on Y, 300 ms. Open: −24°, 420 ms ease-out.
- Fan: file i of c rises 40 + 44 × (c − 1 − i) px, spreads ±32 px and turns ±5°, with 35 ms between files.
  44 px of every file stays visible, so each one can be tapped.
Accessibility: the front is a button with `aria-expanded`. Files are buttons, `inert` while closed. Escape closes and
returns focus. "Harbour gauge picked" and "added, 4 files" go to a live region. With `prefers-reduced-transparency`, or
without backdrop filters, the front turns solid.
Reduced motion: no lean and no scroll entrance; it opens at once.
Phone: one folder per row, 170 px of free space above each for the fan. No lean on touch.
Traps:
- In a 3D-tilted layer Chromium did not cut the blurred backdrop with `clip-path: path()`: the corners stayed square.
  An SVG `mask` with the same shape plus `border-radius` fixed it.
- `filter`, `opacity` below 1 or `mask` on a **parent** of the glass kills the blur. Make the shadow its own element.
Nearest: #271 Sliding folder drawers (sections as folders), #222 frosted glass glow, #888 Magnetic drop target and #889 Item
flies to where it went for moving a real file in.

**#933 Warp carousel**
What: a ring of tall cards turns in 3D behind a wide lens. The middle card is flat and sharp. Near the sides of the frame
the cards flare up and down, stretch sideways and split into colour. The ring shows its backs, mirrored.
Seen: the ring, the flared side cards with cyan rims, mirrored backs, a glow in the card's colour above and below, drag.
The page also names click and arrow keys. Inferred: a render of the ring, then a lens pass. Ours: the lens strength
**depends on speed**, which we did not see in the source; the glow is only on the floor.
Use: 6–8 covers, releases, winds, flavours: strong pictures with one word each. Not: cards that must be compared or read
at the sides.
How (WebGL2, two passes):
- Pass 1 draws 8 cards to a texture, far to near. Camera 1.9 card units in front of the ring. The front card is 70 % of
  the height, or 56 % of the width on narrow screens. The ring radius (1.5–4.6) is solved from the aspect ratio, so the
  neighbours always sit at 84 % of the half width.
- Pass 2 is the lens. e = smoothstep(0.42, 1.04, |x|) and k = e² × (0.55 + 1.5 V). Sample at y ÷ (1 + k), with x pulled
  back by e × (|x| − 0.42) × (0.42 + 0.28 V). 14 samples per pixel run from red to blue, each with slightly more k: that
  is both the colour split and the smear. A little noise per pixel hides the steps.
- V is |speed| ÷ 4.2 cards per second, capped at 1.15. It rises with 1 − e^(−14 dt) and falls with 1 − e^(−6 dt). It
  also bows the cards against the direction of travel. At V = 0 the middle is pixel-sharp.
- Ease to the next card with 1 − e^(−5.2 dt). A flick may skip up to three cards.
Accessibility: a labelled carousel region, ← →, two 44 px buttons, a tap on either side. The card's name and facts are
real text under the stage in a polite live region, because text inside a canvas does not exist for a screen reader.
Reduced motion: the card changes at once and V stays 0. The still lens remains.
Phone: the lens starts later (beyond the front card), so the readable card is never bent. `touch-action: pan-y` keeps
vertical swipes for the page. The wheel is never captured.
Traps:
- Measure the speed against the **last drawn** position. Our first build read it after the drag handler had already moved
  the ring, so dragging gave zero warp and only the release showed any.
- A lens with a fixed start cut the first letters off the front card at 390 px.
Nearest: #902 Speed smear (the same idea in 2D with SVG filters, cheaper), #903 axle rolodex, #411 concave cylinder,
#304 Drum.

**#934 Tilted grid hero**
What: a short headline over a band of pictures that seem to hang on the inside of a round room. They come in large at one
side, lie flat and small in the middle, and leave large at the other. Both ends fade into the page.
**The name misleads:** the source shows one curved row that drifts. It has no tilt and no grid. For a literal tilted wall
of cards see #791.
Seen: headline, one drifting row with concave top and bottom edges, faded ends, one line of text below. Ours: drag, keys,
Pause, and a second state with three rows turned 7.5°, for people who ask for the name and expect the grid.
Use: studios, travel, photography, archives: many pictures and one sentence. Not: when one picture must be studied, or
when the pictures are weak.
How (WebGL2, one rectangle, one fragment shader):
- Stand in the middle of a cylinder. For screen position X the angle is atan(X) and the height grows with √(1 + X²).
  So strip position = atan(X) and picture y = y ÷ √(1 + X²). These two lines are the whole effect. X runs to ±1.55 on
  wide screens and ±0.62 on phones.
- Keep pixels square: scale the strip by (aspect × visible height ÷ X range), otherwise suns become ovals.
- Pictures live in a texture array with mipmaps and anisotropic filtering. Rounded corners are a distance formula with
  one pixel of smoothing. Take `textureGrad` derivatives from the unbroken coordinate, or seams appear between pictures.
- Drift 0.19 units per second (a picture is 2.32 wide). On release the flick slows back into the drift.
- Three rows: turn the plane 7.5°, use a softer curve, let the middle row run the other way.
Accessibility: Pause (it moves for more than 5 s). ← → move one picture. The headline and text are HTML, never on top of
the pictures. The strip has one label; give real pictures a list of titles.
Reduced motion: no drift. Drag, keys and the rows button still work and jump.
Phone: one full picture and parts of its neighbours. A vertical swipe scrolls the page.
Traps: leaving the shader early at the edge of the band drew a dashed hairline along it. Clamp the row instead and let
the distance formula cut.
Nearest: #411 Concave cylinder carousel (CSS cards, flat faces), #791 Scrolling card columns, #409 infinite 2D gallery.

**#935 Liquid glass logo reveal**
What: a drop falls, hits, and spreads into a rounded glass tile. While it spreads the mark behind it is swollen and fills
the glass. Then the glass lets go: the mark shrinks to its real size, and only slivers of its colour stay caught in the
rim. A sheen passes. The word appears.
Seen: a round drop that becomes a tile, the oversized mark, colour split at the rim, a soft shadow, a faint ring around
the tile, replay on click. Ours: the drop falls from above, the page has ruled paper so the bend is visible, and the
light follows the pointer.
Use: once, on a launch or brand page, or as a loader's end. Not: in a header, on each page view, or with a mark made of
thin lines (the rim turns it to noise).
How (WebGL2, one fragment shader, real refraction):
- The mark is a distance formula, so it stays sharp at any swelling. For your own logo use an SVG path turned into a
  distance texture.
- Tile shape: superellipse. Its exponent goes from 2 (circle) to 4.6 (tile) with a spring (7.5 rad/s, damping 0.62). Its
  radius grows with a looser one (11 rad/s, damping 0.42), so it overshoots.
- Bend: depth t runs from 0 at the edge to 1 at 36 % of the radius. The sample moves inwards along the edge normal by
  (1 − t)^2.6 × 0.62 radius. That is why colour from the middle turns up at the rim.
- Colour split: 12 samples, red to blue, ±21 % bend.
- Light: rim highlight pow(dot(normal, light), 2.5), a weaker one opposite, one bright edge pixel, shadow offset down.
- Times: fall 0–0.42 s, spread to about 0.95 s, let go 0.95–2.1 s, sheen 1.15–2.3 s, word at 1.3 s, asleep at 2.5 s.
Accessibility: the mark is `role="img"` with a text label, and the name is real text. "Play again" is a real button.
Under 5 s, so no Pause.
Reduced motion: the finished tile with the word, no replay button.
Phone: the tile is limited to 66 % of the half width.
Traps: `backdrop-filter` cannot bend anything, it only blurs. An SVG displacement filter inside `backdrop-filter` works
in Chromium only. With a shader the page behind the glass must be drawn by the shader too, so keep that area simple.
Nearest: #311 and #344 liquid glass (style), #854 Droplet lens (magnifies a picture), #192 logo intros, `liquid-glass`
skill for interface parts.

**#936 Peak chart**
What: a card with one line, one dot and one big number. The line draws in, the dot stops on the highest point with one
ring, and the number counts up. Pointing at the line moves the dot and shows that day's value.
Seen: two dark glowing cards, the line drawing in, the dot travelling from the left edge to the peak, the counter, the
hover label, a period menu. Ours: the area under the line is a mountain and the dot is a sun, so the picture says "peak"
without a glow. The number is tied to the dot: it always shows the highest value passed so far.
Use: one record or one best day: a KPI card, a case study, a yearly review. Not: comparing series, or data whose peak is
bad news shown as a win.
How (SVG):
- **Monotone cubic curve.** An ordinary smooth spline rises above the data and shows a peak that never happened.
- 141 points per curve, so any two periods morph point by point: 500 ms, cubic in-out.
- Draw-in 1.5 s, cubic in-out, with a growing clip rectangle over line and area. The dot rides the front of the line and
  stays at the maximum. Then one ring, radius 10 → 40 px in 0.7 s.
- The line's floor is 12 % of the range below the minimum. The axis does not start at zero, so use it for the shape, and
  give the values as text.
- Number: tabular digits, 3.4–5 rem, on the dark ground, never on the sky.
Accessibility: the chart is a `role="slider"`: arrows, Home, End, and `aria-valuetext` "Fri: 41 knots, the peak". Escape
goes back to the peak. "Values as a table" opens a real table with the peak marked. The counting digits are hidden from
screen readers; the final value is in the text below.
Reduced motion: finished at once; the period changes without a morph.
Phone: cards stack; a touch moves the dot; vertical swipes scroll.
Nearest: #787 Chart grow, #842 Range brush, #156 KPI card, `animated-chart` and `dataviz` for whole dashboards.

**#937 Fuzzy critter footer**
What: furry creatures drop from above into the footer and land in front of a giant wordmark. They bounce, bump into each
other, look at the pointer, blink. They can be stroked, thrown and tapped.
Seen: a wordmark that straightens on scroll, six furry shapes with white pill eyes falling in, rolling, pushing each
other, looking at and moving away from the pointer, being lifted by drag, a "drop again" link. Ours: other creatures
(bead eyes, small beaks), **hair that parts under the pointer**, eyes that close when stroked, and letters that squash
when somebody lands on them. The wordmark does not bend.
Use: the last screen of a playful brand: toys, pets, food, children, a studio. Not: banks, health, legal, or under a
long legal footer. One per site.
How (WebGL2, no library):
- Body: a direction on the unit sphere → a point, one small formula per shape (puff, pear, loaf, star, bean).
- Hair: 7,600 roots per creature (4,200 on small screens) spread evenly (golden angle), minus the hidden back. Each hair
  is one instanced ribbon of 5 segments, about 1 % of the radius wide, tapering to a point. Curve = normal × t +
  bend × t². The bend sums gravity, a lean shared with neighbours (**without it fur looks like needles**), the lag of the
  body's speed, and the pointer.
- Pointer: push = e^(−d² ÷ r²), r = 55 % of the body radius, away from the pointer plus along its stroke. It fades in
  fast and lets go slowly.
- Colour: dark at the root, full at 60 % of the length, light tips on the lit side. The dark root does most of the work.
  Hair is 34 % long near the eyes, so the face stays clear.
- Moves: circles with gravity 2300 px/s², bounce 0.4, a pull back upright, pair collisions, three steps per frame. A
  landing gives the body and the nearest letter a spring.
- Drops start 0–0.7 s apart in mixed order, not left to right.
Accessibility: decorative, so the canvas is hidden from screen readers and nothing depends on it. Buttons: "Drop them
again", "Say hello", "Stand still" (stops moves and blinks). Links sit in normal HTML above the pit.
Reduced motion: they already stand there, still. No buttons.
Phone: three creatures, letters stretched to 155 % height so the name shows above them. A tap makes one hop.
Traps:
- Sort by creature: clear the depth buffer between creatures, or hairs of neighbours cut through each other.
- At rest the loop must sleep. A timer wakes it for a quarter of a second for each blink.
- The creatures hide part of the wordmark, so the name must also stand in the footer as text.
Nearest: #267 Cursor-reactive mascot, #828 Soft mascot, #900 Mascot covers its eyes, #552 swimming pixel creatures;
`references/design-terms/footers.md` for what a footer must contain.

## What was run, in one place

One file, the demo, with Python Playwright and headless Chromium (`--use-angle=d3d11 --enable-gpu`). Renderer: "ANGLE
(AMD, AMD Radeon 780M, Direct3D11)".

**Main suite: 164 checks, 164 pass, on three runs in a row.** Desktop 1280 × 800 (52), reduced motion (34),
390 × 740 with touch at 3× (39), 320 × 740 with touch at 3× (39). In every run: zero console errors, zero network
requests, no sideways overflow, CLS 0, every visible button and link 44 px or larger, all loops asleep off screen.
Canvas DPR is 2 on a 3× screen.

| # | Effect | Control |
|---|---|---|
| 932 | press opens and files move; a file is picked; + stops at four; Escape closes and focus returns; front leans | the other folder does not move or lean |
| 933 | a fast drag reaches V 0.59; Next reaches 0.69 and turns one card | a slow drag reaches 0.09; at rest V 0 and the loop sleeps; a vertical swipe and the wheel scroll the page and leave the ring alone |
| 934 | 0.17–0.18 units of drift in 1 s; an arrow moves 2.32; drag and touch drag move it | Pause: 0.0 in 0.9 s, loop asleep |
| 935 | the mark's colour is found in the rim | none in the clear ring between mark and rim; without a pointer the finished picture is identical 0.4 s later, with one it changes |
| 936 | ends on 41 kn with the dot on the peak (within 1.5 px); Home reads "Mon: 14 knots"; month table has 30 rows | the label is gone when the pointer leaves |
| 937 | landing shakes a letter; stroking changes the fur; lift, throw, tap hop, hello | "Stand still": identical pictures 3 s apart |

61 frames per second while six critters drop, and 61 during the #934 drift. A hidden tab stops #934 and showing it resumes
it (hidden state faked through `document.hidden`). All WebGL contexts lost and restored: #937 came back identical.
`?nogl`: no errors, 16 pictures with alt text, no dead buttons. Tab reaches every stage with a visible ring.

**UNTESTED:** Safari and Firefox (`backdrop-filter` under a mask, `atan` precision and WebGL cost can differ). Real phones,
their heat and battery. Screen readers: the wording was only read from the DOM. Frame rate of #933 and #935. The solid
front under `prefers-reduced-transparency`. Contrast on the glass was judged by eye, not measured. Coming back from a lost
context was compared for #937 only.
