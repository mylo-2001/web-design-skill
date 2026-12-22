# Effects catalogue XXIX (#948–#957): ten sections with an object in them

Each section has one object that carries the message: a pin, a pouch, a lamp, a card, a letter, a pill, a lift, a pile
of prints, a candle, the sun. The ideas were seen on 21st.dev on 2026-12-22, in previews only. **Code, drawings, layout,
names and wording are ours.** No component page was opened and no code, text, title or image was taken. Every entry
links to the component that gave the idea. The licences of those components were not checked, so build from the
behaviour described here, not from their source.

**Ready code, open and copy:** `references/design-terms/demos/object-sections-ten.html` (#948–#957, one file, no library, no network,
every picture computed or drawn by the page). Places, prices and people in it are invented.

UI timings follow `emil-design-eng`: press `scale(.97)` in 160 ms, `--eo` = `cubic-bezier(.23,1,.32,1)` for things that
arrive, `--eio` = `cubic-bezier(.77,0,.175,1)` for things that move. Scene timings belong to the scene.

## Shared rules

- **One of these per page.** Each is a main signature effect. Two together compete.
- **The words are HTML and readable before anything moves.** The object is the illustration of a sentence that is
  already there.
- **Pictures off the main thread.** The demo's art is pure drawing code in its own `<script id="art">`. Up to four workers are
  made from that text (`new Blob([text])`) and return bitmaps, the picture
  nearest to the screen first: jumping straight to #950 or #951 then takes 2 to 7 s instead of 5 to 12 s. Before this, single pictures blocked the page for up to
  2.6 s; afterwards the longest block in a full scroll-through was 0.33 s, at load. If workers or `OffscreenCanvas` are
  missing, or a Content Security Policy without `worker-src blob:` refuses them, the same functions run in the page.
  On a real site use photographs or pre-rendered images: smaller, and no work at all.
- **Material from a height map.** Film, wax, lemons and the pear are drawn the same way: write heights into an array,
  blur slightly, take the slope as a surface normal, light it. That is why they look moulded and not coloured in.
- Canvas DPR is capped at 2. Only the candle runs a loop; it stops off-screen, in a hidden tab, when paused and when it
  has burned out. The sun and the minutes draw only while something changes.
- Reduced motion: end states at once, the scroll scene unpinned with all its text listed.
- Every target is at least 44 px. Hover always has focus and tap beside it.

## Which one to choose

| The section should… | Take |
|---|---|
| show what places look like, from a map | 948 map pin that opens into a photo |
| open a product as the visitor scrolls | 949 unwrap on scroll |
| sell light, evening or atmosphere | 950 lamp that lights the room |
| state three to five values with strong photographs | 951 card window in register |
| turn a newsletter form into an invitation | 952 sealed letter sign-up |
| prove how much time a service gives back | 953 chores that burst into minutes |
| present floors, departments or room types | 954 lift-door gallery |
| end a studio page with something to rummage in | 955 prints tucked behind the footer |
| make a quota felt, with the number beside it | 956 candle quota |
| let people choose an hour by its light | 957 sun on its arc |

### 948. Map pin that opens into a photo
What: a chart with pins. Point at one and its head grows into a round photograph of that place, tied to the spot by a
white tail. Facts about the place change beside the map. One lens is open at a time.
Use: ferry and tour routes, branches, villas on one coast, dealers. Not: more than about 8 pins, pins closer than 44 px,
or when people need a real map to navigate (link to one).
How:
- Pins are `<button aria-pressed>`, placed in % on the map box. The lens is a separate square of 260 px at most
  (42 % of the map width, 46 % of its height).
- Growth: `clip-path: circle(0 at x y)` to `circle(50% at 50% 50%)`, 520 ms `--eo`, where x y is the pin's tip inside
  the lens square. Closing takes 260 ms. The white ring is a second layer with a radius 6 px larger.
- Lens position: try 16 directions round the pin and score each one. Covering another pin costs most, then leaving the
  map, then being far from straight up. Without this the lens hides the next pin people want.
- Tail: an SVG path from two points on the lens edge to the pin tip, redrawn on resize.
- The chart: one height function gives the coast, depth tints, contour lines and hill shade, so they always agree.
Hover opens it for a mouse, `:focus-visible` for the keyboard, a press for touch. Nothing opens by timer.
Phone: the map goes above the words and turns nearly square (ratio .92). The lens stays inside it.
Reduced motion: the lens appears at full size.
Traps: a lens with `pointer-events` blocks the pins under it. Do not announce on hover from two live regions; one panel
is enough.
Tested: hover, Tab and tap each open the right place; exactly one lens and one pressed pin; the lens stays inside the
map at 1280, 390 and 320 px. Control: untouched for 1.2 s, nothing changes.
Nearest: #161 pin-and-zoom inspection (zooms into the plan itself), #848 circle wipe gallery (fills the whole frame),
#160 linked list and plan.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/map-lens-destinations>, 2026-12-22; our own code and design.

### 949. Unwrap on scroll
What: fruit sealed in a clear pouch. Scroll tears off the top strip, the film slides down and crumples, the fruit comes
out and a few leaves fly. The headline changes three times.
Use: food, flowers, cosmetics, a launch where packaging is part of the promise. Not: a page about using less plastic,
or a product people came to buy quickly.
How:
- Section 320vh, stage `position: sticky; height: 100svh`. Native scroll only: read `getBoundingClientRect()` once per
  frame, p = 0…1.
- Order from back to front: ground shadow, back film, fruit, front film, tear strip. The back film has weaker
  highlights (38 %). The object between two films is what makes the pouch believable.
- p .12–.34: the strip moves 330 px and turns 38°. p .36–.82: both films go down 560 px and squash to 68 % height while
  the fruit rises 26 px and grows 7 %. p ≈ .57: 16 leaves fly once (1.5–2.2 s); they are armed again only near the top.
- Film: a puffed cushion, folded noise that is calm in the middle and rough at the seams, and about 40 creases running
  in from the edges. Blur 2 px. Then reflect three soft boxes: a pixel is white where the mirrored view ray falls inside
  a box. **Boxes with nearly hard edges are what makes it plastic**; a round shine makes it look like jelly. Alpha is
  about .06 where there is no reflection.
- Text: one list item per step, cross-faded inside gaps of .07.
Phone: words on top, pouch below, scaled by the free height (min of width, height and .8).
Reduced motion: no pin, all three texts in a column, fruit already out, no leaves. Without JavaScript the texts are
listed too.
Traps: `scale(calc(100svh / 860))` is invalid, because a length divided by a number is still a length: the browser drops
the whole transform without an error. Set a number from script. Creases cut by their own bounding box show as straight
lines; make the box larger than the wobble.
Tested: one text at a time at p 0, .42 and .95; back at p 0 when scrolled back; nothing moves while the scroll is still.
Nearest: #846 zipper reveal (dragged, flat), #908 scroll exploded product (parts, not packaging), #287 sticker.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/vacuum-seal-hero>, 2026-12-22; our own code and design.

### 950. Lamp that lights the room
What: a dusky room. Pull the cord, or press the button, and the lamp throws light up the wall and down on the floor
while the corners stay dark. A slider dims it.
Use: lighting, interiors, hotels, restaurants, reading. Not: as a hidden site-wide dark mode switch.
How:
- Two pictures of the same room, off and on, exactly aligned. The on picture fades in over 420 ms. Dimming is its
  opacity, so nothing is redrawn.
- With photographs: tripod, same exposure lock, one shot with the lamp off and one with it on.
- Drawn: colour × light, per pixel. On the wall the light is `cos / r²`, cut by a cone above and below the shade with a
  soft edge. That gives the two real curves on the wall. The floor uses its own plane. Add 10–20 % weak light through
  the shade and a little bounce, multiply by a blurred shadow layer, then compress with `1 − e^(−x)`. A plain radial
  gradient over a dark photo looks like a spotlight on paper.
- The off picture is blue and slightly brighter near the window. The window stays blue when the lamp is on: that contrast
  is what reads as evening.
- The cord is a second `<button aria-pressed>`, 48 px wide; it stretches 16 % and swings back in 620 ms.
Phone: the room is a strip on top, the words and controls sit below on a solid colour.
Reduced motion: light changes at once, the cord does not swing.
Traps: put words where the light does not reach, and check contrast in both states. Furniture standing on the floor
needs the wall's light, or a hard line crosses it at the skirting.
Tested: button, cord and Space on the cord switch it; both buttons keep the same pressed state; the slider at 40 gives
40 %; it does not switch by itself.
Nearest: #248 night switch and #701 the house through the day (whole scene, no lamp), #907 glyph-light rocker, #636
dappled light.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/lamp-switch-feature>, 2026-12-22; our own code and design.

### 951. Card window in register
What: a full-width photograph, dimmed. A white card hangs over it with a window, and through the window the same
photograph is bright and sharp, exactly in place. On change the picture swaps and the card swings while the view inside
stays still.
Use: brand values, a hut or hotel, three to five short statements with one strong photo each. Not: comparisons, or
photos whose subject sits at the edge.
How:
- The window holds a full-size copy of the stage, shifted by minus the window's position. The card has
  `rotate(var(--a))` and the copy `rotate(calc(var(--a) * -1))` round the same point, so the two rotations cancel.
- `--a` is registered with `@property` as an `<angle>`, so one animation drives both: −2° → ∓9° → ±4.5° → ∓1.8° → −2° in
  1.1 s. Pivot above the card (50 % −20 %), like a hanging sign.
- Behind: `saturate(.5) brightness(.6) blur(2px)`, 700 ms cross-fade. In the window 420 ms, so the card answers first.
- Text goes in the wide lower border of the card, so it never lies on a photo.
Input: Previous and Next (52 px), arrow keys, sideways swipe with `touch-action: pan-y`. No autoplay. The text is a
polite live region.
Phone: the card takes 78 % of the width.
Reduced motion: no swing, pictures swap.
Traps: both copies need the same size and the same `object-fit`, including any overscan for the blur. Put the subject
where the window is, about 50 % / 40 %.
Tested: the two copies line up within 0.6 px after a change; the angle changes on Next and never without input.
Nearest: #709 the frame opens, #219 hero hover reveal (free pointer circle), #27 spotlight reveal.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/polaroid-value-slider>, 2026-12-22; our own code and design.

### 952. Sealed letter sign-up
What: an envelope with a wax seal. Press the seal: it cracks, the flap opens, a card slides out, unfolds, and a small
paper wood stands up above the email field.
Use: newsletters, invitations, a waiting list with some ceremony. Not: checkout, login, or a form people must fill in to
go on.
How, 1.9–2.1 s in all:
- 0 ms the seal splits along a zigzag (two copies of one canvas, two `clip-path` polygons), 420 ms;
- 200 ms flap `rotateX(180deg)`, 520 ms, with its own inside face;
- 620 ms card up, 640 ms; 1080 ms its upper half unfolds from −179.9° to 0, 560 ms;
- 1380, 1470 and 1560 ms three paper layers rise from their feet, 520 ms each.
- One class starts everything; the steps are transition delays, so there is no script timeline to break.
- Depth order: in `preserve-3d` the browser sorts by z, not by `z-index`. Give back, card, front, flap and seal −3, 0, 1,
  2 and 3 px. Larger gaps make the text on the card blurry.
- Wax: an uneven blob with a raised rim, a pressed disc 9 px deep and a raised sprig, lit from the top left. Dark red
  shadows, small nearly white highlights.
The form is in the HTML from the start: real `<label>`, `type="email"`, `autocomplete`, errors in words, `aria-invalid`,
then a success line and "Use another address". The demo sends nothing and says so. By keyboard, the focus moves to the
field after opening; by touch it does not, so the on-screen keyboard does not jump up.
Phone: the field and the button stack; the envelope sits lower and the card stays in its pocket.
Reduced motion: opens at once. Without JavaScript the card is already out.
Traps: `focus()` fails silently while the field still inherits `visibility: hidden`. A global `transition-duration: 1ms`
for reduced motion makes that last a few frames, so try again every 30 ms until the field has the focus. If a
sign-up matters a lot, show the field directly and keep the letter for the thank-you.
Tested: Enter opens it and lands in the field; empty and half-typed addresses give two different messages; the error
clears when fixed; success appears; field and button are really on top (hit test).
Nearest: #670 the drawing writes what you type (envelope beside a field), #290 page peel.
Idea seen on 21st.dev: <https://21st.dev/@kedhareswer/components/sealed-popup-letter>, 2026-12-22; our own code and design.

### 953. Chores that burst into minutes
What: a list of weekly chores as pills, each with its minutes. Press one: it bursts into exactly that many pieces, and
each piece lands as one dot in a field of minutes while the total counts up.
Use: software, bookkeeping, cleaning, any service that sells time. Not: with numbers you cannot defend.
How:
- One particle per minute: 12 minutes, 12 pieces. The effect is also the chart. The field shows all 240 minutes from the
  start, empty dots at 14 % ink.
- A piece starts as a slice of its pill, jumps 30–110 px in the first third, then flies to its own dot while its shape
  changes from splinter to dot. 0.75–1.2 s. The total rises when a dot lands, not on the press.
- The pill is removed at once; the others close the gap with FLIP, 300 ms `--eio`.
- One canvas over the section, `pointer-events: none`; it draws only while pieces fly.
Accessibility: real buttons ("Book the van, 12 minutes a week"). The focus goes to the next chore, and at the end to "Put
them back". A `role="status"` line says "12 of 240 minutes handed over. 7 chores left." once per press; the counting
number is `aria-hidden`.
Phone: list first, field below. The field may be off-screen when a pill bursts; the status line is in the same place.
Reduced motion: dots and total change at once.
Traps: when the list gets shorter the section height changes and the dots move, so measure again before the flight.
Tested: 12 minutes give 0h12m, all eight give 4h00m, "Put them back" returns to 0 with eight pills. Untouched, the total
stays 0.
Nearest: #163 filter shuffle, #459 glass shatter, #25 dither explosion.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/busywork-shredder>, 2026-12-22; our own code and design.

### 954. Lift-door gallery
What: a lift with steel doors in a brass frame. Choose a floor: the doors close, the display counts, the doors open on
another room.
Use: department stores, hotels, showrooms, buildings, an office tour. Not: a gallery people want to flick through; each
change takes 1.5–2.5 s.
How:
- Two door halves, `translateX(±96%)`, so 4 % stays visible. Closing 480 ms, opening 680 ms, both `--eio`.
- Doors shut → display changes every 300 ms per floor, with an arrow for the direction → picture swapped behind closed
  doors → doors open. No picture is ever seen changing.
- A press during the ride changes the destination; the lift goes on from where it is. Never queue rides.
- Steel: fine vertical streaks from stretched noise, one broad and one narrow bright band, darker at the foot, pressed
  panels. The right door is a mirrored drawing, so the light meets in the middle.
- Floor buttons are real buttons with number and name; `aria-current` marks the floor. The caption is a polite live
  region and speaks only on arrival. The display is `aria-hidden`.
Phone: the lift takes the full width and the five round buttons sit in one row under it, names kept for screen readers.
Reduced motion: doors stay open and the picture swaps.
Traps: draw or load the next room before opening. The number must follow the floor, not a timer of its own.
Tested: floor 3, then floor 4 pressed 0.1 s later, lands on 4 with one current button and open doors.
Nearest: #688 two doors with an ink shape (a choice), #702 cupboard footer, #178 door-fold sliders.
Idea seen on 21st.dev: <https://21st.dev/@dhxwhy/components/elevator-doors-gallery>, 2026-12-22; our own code and design.

### 955. Prints tucked behind the footer
What: photographs, a contact sheet and a note stick out from behind the footer's edge. Each one rises when you point at
it and shows its caption.
Use: studios, portfolios, shops with a lot of leftovers and stories. Not: for links people need; keep those in the footer.
How:
- A strip above the footer, the footer over it with a higher `z-index`. Each print hangs at `translateY(36–56%)` with its
  own tilt of 3–9° and rises to 8 % with a quarter of the tilt, 420 ms `--eo`. Different depths matter more than different
  angles.
- A shadow falls from the footer's edge upward (`0 -10px 22px -8px`), so the prints are clearly behind it.
- Mix the kinds: white-bordered prints, one black contact sheet with a red ring, one yellow note.
- The list item ignores the pointer and the button takes it, or the invisible upright box catches the hover for a tilted
  print.
Mouse: hover. Keyboard: Tab raises each in turn, Esc lowers. Touch: tap raises, a second tap or another print lowers.
`aria-expanded` says which, and the label carries the caption.
Phone: four pieces at up to 74 % size, each with at least 44 px free to tap. Measure the *free* part, not the box: a fifth
print had a full-size box and 0 px that a finger could reach.
Reduced motion: it changes place without the slide.
Traps: captions at the bottom of a print are still hidden if it rises too little: rise = print height minus 8 %.
Tested: only one is up at any time, by hover, Tab and tap.
Nearest: #278 scrapbook with tape, #165 stacked attachments spread, #362 hover image footer, #357 reveal footer.
Idea seen on 21st.dev: <https://21st.dev/@kedhareswer/components/tuck-pile-footer>, 2026-12-22; our own code and design.

### 956. Candle quota
What: the candle is as tall as the credits that are left. The flame grows with the rate of use. At zero it goes out with a
thread of smoke.
Use: plan usage, trial days, a fundraiser's last week. Not: in a dense dashboard (use #823), for medical or safety limits,
or to press people into buying.
How:
- Wax height = 26 px + share × 300 px. It follows the value with `1 − e^(−5 dt)`.
- Wax: a cylinder gradient, then light from the flame drawn with `screen`: nearly white at the wick, orange at 40 %, gone
  after 170 px. Light *inside* the wax is what makes it wax. Fixed drips keep their length and disappear at the base.
- Flame, four layers: wide glow, orange edge, pale yellow body, dark zone at the wick, and a small blue foot. Sway up to
  ±7 px and height ±6 % from slow noise, not from `Math.random()`, which jitters.
- Smoke: about 46 soft puffs per second for 3.5 s, each growing and curling, never above 17 % opacity.
The number is the content: "3,400", "of 5,000 left. At this rate it lasts about 28 hours.", and advice under a fifth.
The bar is `role="meter"` with `aria-valuenow` and `aria-valuetext`; the canvas is `aria-hidden`. Say what happens at
zero and how to go on.
"Hold the flame still" pauses the loop, because it runs longer than 5 s.
Phone: candle on top, 470 px high.
Reduced motion: still flame, height changes at once, no smoke.
Traps: a disabled button loses the focus; move it to "New candle" at zero.
Tested: value text at 3,400, 0 and 5,000; the loop stops when paused, off-screen and after the smoke, and starts again.
Nearest: #823 context meter, #646 undo with a burning fuse (time, not amount), #835 gauge.
Idea seen on 21st.dev: <https://21st.dev/@aashirzayd/components/quota-candle>, 2026-12-22; our own code and design.

### 957. Sun on its arc
What: drag the sun along a dotted arc over the sea. Sky, water, terrace and time follow it. After sunset the lanterns
come on. Buttons go to sunrise, sunset and now.
Use: wedding venues, terraces, travel, photo shoots, homes with a view. Not: a plain time field in a booking form.
How:
- One value, the minutes of the day. Height of the sun a = sin(π × share of daylight); below the horizon it goes on with
  the same slope and flattens, so the arc has no kink.
- Sky: six sets of three colours at a = −.4, −.16, −.03, .06, .25 and 1, mixed by **height, not by clock**. That puts all
  the colour near the horizon, where it belongs.
- Sea: the same three colours upside down, darker towards you. The glitter path is 420 short strokes under the sun that
  spread with distance and fade when it has set.
- Everything in front takes its colour from the same number: hills, wood, chairs. Lanterns fade in from a = .12 to −.06.
- Draw only on change. There is no loop.
The control is a real `<input type="range">` in steps of 5 minutes with `aria-valuetext` "20:35, Golden hour, 3 minutes of
sun left". The sun is a second handle for pointer and finger, 64 px, `touch-action: none` on the sun only, so the page
still scrolls beside it. Buttons glide 900 ms.
Phone: the picture is 430 px high, the controls sit below it.
Reduced motion: buttons jump.
Traps: use real sunrise and sunset for the place and date, and name them. Keep words off the sky: no text colour works at
all hours.
Tested: sunset button, arrow keys, mouse drag and touch drag; a touch drag does not scroll the page; nothing moves alone.
Nearest: #701 the house through the day (a slider, no sun to hold), #462 sunset scroll, #221 moving sky.
Idea seen on 21st.dev: <https://21st.dev/@emiralbayrak038/components/sun-arc>, 2026-12-22; our own code and design.

## What was run
Chromium on Windows, 2026-12-22, on the final file. Five runs, all passed: 1280 px (61 checks), 390 px touch (56), 320 px
touch (56), reduced motion at 1280 (56) and at 390 touch (51). They cover what each entry lists under "Tested", plus: no
sideways scroll, every button and field at least 44 px, every control has a name, canvas scale at most 2, no console
errors, no network request. Page width was also checked at 768, 1024 and 1920.
Measured on one desktop PC: candle 60 fps, burst 62 fps, longest blocking task 0.25 to 0.33 s at load, layout shift 0.
Without workers the page draws the same art on the main thread. Without JavaScript the words of #949 and the form of #952
stay readable; the drawn art is missing.

UNTESTED: Firefox, Safari, real phones, slow devices, screen readers, forced colours, 200 % zoom, measured text contrast.
