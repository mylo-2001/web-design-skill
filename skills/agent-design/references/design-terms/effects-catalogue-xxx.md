# Effects catalogue XXX (#958–#967): ten website sections with one physical idea each

Ten complete sections: a sign-up, testimonials, colour variants, a comparison table, pricing, provenance, a countdown,
a calm hero, client logos and a place map. Each one has a single physical event and stays ordinary HTML underneath.

Origin of the ideas: each entry carries the same line. We saw a still and one sentence, never the motion, so do not
present these as a copy of anybody's effect. Subjects, palettes, drawings, text, mechanics and timings are ours.

**Ready code, open and copy:** `references/design-terms/demos/demo-sections-ten.html` (one file, no library, no network, no
WebGL; every picture is SVG, CSS or canvas 2D). All businesses, prices, quotes and results in it are invented samples.

Shared rules in the demo:
- **Loop helper.** `loop(el, step)` runs only while `el` is on screen and the tab is visible, and sleeps when `step`
  returns `false`. A section at rest costs no frames.
- **Springs** are integrated in steps of about 8 ms, so they behave the same at 60 and 120 Hz.
- **Canvas** pixel ratio is capped at 2 and the canvas is redrawn on resize.
- **Pause** exists where something moves by itself for more than five seconds: #964, #965, #966.
- **Reduced motion** gives a finished still, not a frozen first frame. The input still works, without travel.
- **A one-shot effect started off screen finishes at once** (#960, #965). Otherwise a phone user presses a button, sees
  nothing, and scrolls back to an unfinished state.
- Press `scale(.97)` over 160 ms, `cubic-bezier(.23,1,.32,1)`, from `emil-design-eng`.
- Ten type stacks from system fonts, all with Greek: Impact, Trebuchet, Constantia, Arial Black, Candara, Georgia,
  Consolas, Palatino, Segoe UI, Bahnschrift, each with fallbacks. On other systems the look changes; the layout measures
  the real font (#958) or does not depend on it.

## Which one to choose

| The section should… | Take |
|---|---|
| make one short field the hero | 958 giant word makes room |
| show five quotes and invite the sixth | 959 testimonial jigsaw |
| show one thing in several colours | 960 one brush stroke |
| compare two products honestly | 961 fight card |
| make three plans feel light to explore | 962 token hops |
| reward looking closely at craft or provenance | 963 loupe hunt |
| count down to one real moment | 964 metronome countdown |
| be calm, about timing or people working together | 965 pendulum wave |
| show six to nine client marks as an object | 966 coin rosette |
| let people feel a terrain or a region | 967 relief map of pins |

Use one of these on a page. Two physical tricks compete and both lose.

### 958. Giant word makes room for your typing

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: a word as wide as the page stands across a swimming lane. The lane is the email field. As the typed text reaches a
letter, that letter ducks and steps out of the lane, up or down in turn. Deleting brings it back.
Use: newsletter, waiting list, one-field booking. Not: more than one field, passwords, or a word people must read
to understand the form.
How:
- A real `<input type="email">` fills the lane with a transparent background. The letters are SVG `<text>`,
  `aria-hidden`, `pointer-events: none`.
- Size: measure every letter with `measureText` at 100 px and scale so the word fills the width. Take cap height from
  `actualBoundingBoxAscent`, not from the font size. On phones stretch the letters 1.75× in height.
- Trigger edge = left padding + measured text width − `scrollLeft` + 16 px. A letter leaves when the edge passes its left
  side. On focus with no text, the first letter leaves, which shows what will happen.
- Aside: `scaleY` to .62, offset = lane/2 + 12 + ducked height/2. Even letters go up, odd ones down.
- Spring per letter: stiffness 230, damping 21, mass 1, small overshoot.
- Reserve the full travel height at the start, so nothing below moves.
Accessibility: visible label inside the lane, `role="status"` message, `aria-invalid`, focus returns to the field on
error. Reduced motion: letters change place without travel.
Phone: same, with a full-width button under the word.
Traps: a letter still covers the end of a very fast paste for about 0.3 s. Test the longest real address: when the text
is wider than the field, all letters are out and the field scrolls normally.
Nearest: #737 Letter dodge (pointer), #550 Text pressure, #26.
Run: control without focus moves no letter; the count grows one at a time (0 → 3 of 7 for a 26-character address at 1280 px, 4 of 7
for 17 characters at 390); letters aside do not touch the lane; error, success, delete, sleep at rest.

### 959. Testimonial jigsaw with an empty slot

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: five quotes are jigsaw pieces that fly in and lock into a 3 × 2 board. The sixth space is an outlined gap, and it
is a button: write a line, and your piece lands there while its neighbours give way a little.
Use: communities, courses, repair cafés, clubs. Not: long quotes, or a wall that changes often. Never fill it with
invented quotes on a live site.
How:
- A `<ul>` of `<figure>`/`<blockquote>`/`<figcaption>`. Each `<li>` has one SVG path behind its text.
- One function makes an edge as a list of points: line, six cubic curves for the tab, line. **Both neighbours use the
  same list, one of them reversed.** That is the whole secret of a gap-free joint.
- Tab size is in pixels (22, phone 17), depth 1.75 × that. Tab direction alternates by row and column. Pad the text by
  more than the tab depth.
- Entry: 640 ms, 70 ms between pieces, from 30 to 100 px away with −8° to +8°, `cubic-bezier(.23,1,.32,1)`.
- Placing a piece: the same flight from below, and each direct neighbour moves 5 px away and back in 300 ms.
- The form is a native `<dialog>`; put the text in with `textContent`.
Accessibility: the gap is a button with words. Enter opens, Escape closes, focus returns. The new piece is announced and
can be taken out. Reduced motion: the finished board.
Phone: one column, tabs only between rows; from 560 px two columns.
Traps: running the entry twice doubles the animations; cancel the old ones first. Rebuild paths on resize. A real site
needs moderation before a visitor's text is public.
Nearest: #849 Slide puzzle, `testimonials-seven.html`.
Run: neighbours share at least 19 identical points, control moved by 3 px shares fewer than 5; `<img onerror>` typed
as a quote stays text; empty form, Escape, place, take out.

### 960. Scene repainted in one brush stroke

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: choose a paint tin, and one continuous wet stroke snakes over the picture three times and leaves the whole scene in
the new colours. Not only the boat changes: sky, hills and water take the light that suits the paint.
Use: paint, cars, furniture, interiors, any product with 3 to 6 colours. Not: when people must compare colours side by
side.
How:
- One SVG `<symbol>` whose fills are CSS variables. Two `<use>` elements carry two sets of variables; the
  upper one is masked.
- The mask is 13 parallel bristles, 23 units wide, 19.7 apart, plus 9 thin ones. All follow the same snake. In the turns
  each bristle has its own radius (120 ± offset), so they stay parallel.
- `pathLength="1"`, `stroke-dasharray="1 2"`, and `stroke-dashoffset` from 1 to 0. Each bristle lags by 0 to 6 %: this
  makes the ragged tip. No noise filter, which would be recalculated every frame.
- Seven pale lines at 22 % opacity follow just behind the tip and read as wet paint.
- 1.5 s, ease-in-out. At the end the lower layer takes the new colours and the mask is switched off.
- With photos: two renders from the same camera, same mask.
Accessibility: radio buttons with colour names in a `<fieldset>`; the picture's label says the current colour. Arrow keys
work. A second choice finishes the first stroke at once. Reduced motion: instant change.
Phone: picture 290 px high, tins directly under it, so finger and result are on one screen.
Traps: check that the full stroke covers every pixel, or slivers flash when the mask goes.
Nearest: #518 Brushstroke transition (page change), #269 Full-screen flavour blast (flat flood).
Run: at 30 % the top left has the new colour and the bottom right the old one; full stroke leaves 0 uncovered pixels of
1,152,000; quick second choice; 59 fps during the stroke.

### 961. Fight-card comparison

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: two products stand on both sides of a real table. As each row comes into view, the better value jabs towards its
rival, turns dark and scores a point; the two drawings lean with the hit.
Use: two products or versions with 5 to 9 facts. Not: against a named competitor without proof, or when one side wins
everything: then it is an advert, not a comparison.
How:
- `<table>` with `<caption>`, column headers, and the question as `<th scope="row">` **in the middle column**.
- The result is in the HTML: class `w` and the word "wins". Script only hides it until the row's turn, so without
  script the table is complete.
- An IntersectionObserver puts rows in a queue, one every 380 ms (a draw takes 160 ms, no hit).
- Winner: 12 px towards the rival and back, 340 ms, peak at 32 %. Loser: 5 px back, 300 ms. Drawings: 16 px and 7°,
  6 px and 3°, turning on the ground (`transform-box: fill-box; transform-origin: 50% 100%`).
- The caption states the final score. The big numbers are `aria-hidden`.
Accessibility: the winner is shown by word and colour. "Run it again" replays. Reduced motion: decided table.
Phone: the drawings are `position: sticky` above the table so the hits stay visible.
Traps: `sticky` inside a CSS grid only moves within its own cell; use flex on phones. Do not reserve space for "wins"
before the row's turn, because the uneven number gives the result away.
Nearest: #32 Highlight differences only, #676 Two products, one line.
Run: rows out of view wait; six hits; score equals the caption and the marks in the table; largest move 11.7 px;
drawings stay at the top on phones.

### 962. Token hops between plans

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: three crates of vegetables, small, medium and large. A tomato jumps in an arc to the crate you point at, spins once
and squashes as it lands. A light column slides under it. Leave, and it returns to the plan you chose.
Use: two to four plans of a friendly brand. Not: banking, insurance, medical prices.
How:
- Plans are radio buttons; `label::after` covers the whole column, so everywhere is a target.
- Pointing and choosing are two states: hover moves the token, only a click, tap or arrow key changes the choice and the
  button text.
- Hop 420 ms. Across: 45 % ease-in-out plus 55 % linear. Up: 4t(1−t) × (58 px + 10 % of the distance). One full turn in
  the direction of travel, stretch 16 % at take-off.
- Landing 200 ms: 24 % wider and 30 % flatter on a damped half sine, `transform-origin` at the feet.
- A new target in mid-air starts from the current position.
- The light column moves with `transform` in 380 ms, `cubic-bezier(.77,0,.175,1)`.
- Measure the landing point from the drawing, since each crate has its own height.
Accessibility: arrow keys work and show focus on the column. The token is `aria-hidden`; the button says "Order the
large crate". Reduced motion: token and light are simply there.
Phone: plans in rows. The jump goes down, with a 46 px bow to the left so it stays inside the screen.
Traps: hover must be `pointerType === 'mouse'`, or a tap fires twice.
Nearest: #91 Sliding tab indicator, #887 Separators hop into place.
Run: control 0 hops; hover hops and chooses nothing; leaving returns; keys and taps choose; column within 1 px.

### 963. Loupe hunt

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: a knitted blanket fills the section. Under the loupe the stitches grow and four hidden marks appear in yellow.
Hold still over one and it is found: it stays visible and its meaning appears in the list. The fourth stamps a seal.
Use: craft, provenance, certificates, security features, a product with real details. Not: to hide facts a
customer needs.
How:
- The wool is drawn stitch by stitch from a function `colour(column, row)`. The lens **draws the same function again at
  2.3×**, with fibre lines, for only about 100 stitches. It is sharp, unlike an enlarged picture.
- The marks are 7 × 7 patterns that only the lens version knows.
- Loupe 230 px (phone 168), follows with `1 − e^(−16 dt)`.
- Found after 450 ms within 62 % of the lens radius. Passing by does not count.
- Seal: scale 1.7 → .95 → 1 and 6° → −11°, 320 ms.
Accessibility: loupe is focusable, arrow keys 18 px, with Shift 72 px. "Take me to the next mark" gives the
same content without a hunt. The list is real text and each find is announced. Reduced motion: loupe jumps, no stamp
movement.
Phone: drag the loupe, or tap the wool and it comes. Only the loupe has `touch-action: none`; the wool still scrolls the
page.
Traps: `role="application"` belongs only on the loupe. Give the list placeholders, so finding does not move the page much.
Nearest: #549 Magnifier, #854 Droplet lens.
Run: control, left alone for 1.5 s, finds nothing; 0.2 s over a mark finds nothing, 1.2 s finds it; mouse, touch drag,
taps, keys, button; seal only at four; 58 fps.

### 964. Dotted countdown swept by a metronome

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: days, hours, minutes and seconds in large dots. A metronome arm swings across once a second, throws the dots
aside, and they gather into the new time.
Use: a concert, an opening, a launch with a real date. Not: false urgency, or a countdown that restarts.
How:
- 5 × 7 dots per digit, all 35 always there: lit ones 40 % of the pitch, others 7 %. A change of digit is a change of size,
  so nothing is created or removed.
- Time comes from the clock each frame. The arm is `cos(π × seconds) × 0.42 rad`, so it passes the middle at every half
  second and the digits change while it is at the side.
- A dot within 1.1 pitches of the arm gets a push across it, stronger near the tip and at higher speed, plus a little
  scatter fixed per dot. Spring back: stiffness 120, damping 13.
- Stopped: arm eases to the side in 0.4 s, **seconds disappear**, the loop sleeps and wakes every 15 s to check the
  minute.
Accessibility: canvas is `aria-hidden`; the same time stands beside it as a sentence, renewed once a minute, not a live
region. Stop button. Reduced motion: starts stopped.
Phone: two by two digits under the headline.
Traps: state whose time zone it is. Decide what the page says after the date; the demo moves on to the next Friday.
Nearest: #795 Launch countdown, #258 Dot-matrix reveal.
Run: compared with a second calculation of the time; dots moved up to 23 px and 0 when stopped; hidden tab stops it;
60 fps.

### 965. Pendulum wave

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: fifteen weights hang one behind the other on a beam. Released together, they drift into snakes, double rows and
apparent chaos, and after sixty seconds they are in line again.
Use: a calm hero about rhythm, teams, process, music, dance. Not: as a loading indicator: it says nothing about progress.
How:
- No simulation. Weight n makes 24 + n full swings in 60 s: `angle = 0.5 cos(2π (24 + n) t / 60)`. Any moment can be
  drawn directly, so a slider and a still are free.
- String length follows the real law, (24 / (24 + n))², seen in perspective 1 / (1 + 0.075 n).
- The trail is seven earlier moments, 28 ms apart, drawn from the same formula. No buffer.
- Draw far to near.
Accessibility: Pause, a labelled slider "Moment in the minute" with `aria-valuetext`, and "Back in line" (700 ms, by the
shorter way). Reduced motion: still at 20 s, where three groups are visible; the slider works.
Phone: canvas 470 px high, text and controls below.
Traps: do not add damping or a frame-based step; the line-up at 60 s depends on exact time.
Nearest: #824 Newton cradle.
Run: all angles equal at 0 (spread 0) and not equal before (control); real-time speed; pause, slider by keyboard; 60 fps.

### 966. Client logos as a coin rosette

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: seven coins in copper, steel and brass overlap in a slowly turning ring, each stamped with a client's mark. Point at a
name in the list and its coin slides to the middle and faces you.
Use: 6 to 9 clients or partners with simple one-colour marks. Not: 30 logos, or marks whose rules forbid recolouring.
Ask permission before showing a client's logo.
How:
- CSS 3D. Coin i: `rotateZ(a) translateY(−R) rotateY(34deg) rotateZ(−a)`. The first pair places it, the last keeps the mark
  upright. The tilt makes each coin slip under the next, and `preserve-3d` sorts it.
- Thickness: five discs 2 px apart. Metal: one conic gradient with three tones, two rings.
- Coin = 37 % of the box, R = 28.5 %. Ring speed 11° per second; it eases to a stop while a coin is in front.
- Chosen coin: radius and tilt go to 0, 130 px forward, 12 % larger; spring 150 / 21.
- Entry: bloom from the centre in 0.9 s.
Accessibility: **the list of names is the control**: real buttons with `aria-pressed`. Focus shows, Enter keeps, Escape
lets go. The coins are `aria-hidden` and also react to pointer and tap. Stop button. Reduced motion: still ring.
Phone: ring on top, names in two columns under it, on one screen.
Traps: if hover were bound to the coin alone, it would leave the pointer and flicker; keep it until another coin is
touched or the pointer leaves the area.
Nearest: #179 Rings and decks, #788 Orbiting icons.
Run: control with no input leaves all coins in; hover, focus, Enter, Escape, taps on coin and name; ring halts; stop;
60 fps.

### 967. Relief map of pins that press in

General idea seen as a still with a one-line description on getlayers.ai, 2026-12-22; motion not seen; our own design and code.

What: an island built from about 5,000 small pins, coloured by height. They sink under the pointer and rise slowly after it.
Choose a place, and the ground round it drops while the place itself stands up with a flag.
Use: tourism, property, regions, ski areas, wind and water projects. Not: directions; use a real map for that.
How:
- Canvas 2D, no WebGL, so no fallback is needed. Pins in offset rows, spacing 21 px (phone 12), rows 0.47 × that.
- One small picture per pin colour (48 heights × 5 shades), then `drawImage` from back to front.
- **Repaint only the box round the pins that moved, and only the visible part of each pin.** With that and fewer,
  larger pins the rate went from 21 to about 46 fps.
- Dent: exp(−1.6 d²) within 120 px (phone 62), up to 86 % of the pin's height plus 20 px; pressed pins get darker, up
  to 40 %, or the dent is hard to see from the front.
- Down fast (`1 − e^(−15 dt)`), up slowly (`1 − e^(−3.4 dt)`).
- Find the pin the eye sees: search from the front row back for the first pin whose side or top is under the pointer.
- For a real place: replace `land(x, y)` with a height picture and check the data's licence.
Accessibility: the map takes arrow keys (24 px, Shift 72), Escape releases. The four places are buttons with text.
Reduced motion: no travel, the state changes at once.
Phone: tap presses for half a second; vertical swipes scroll the page.
Traps: on touch, `pointerleave` fires as soon as the finger lifts. If it releases the dent, a tap shows nothing: listen
to it for the mouse only.
Nearest: #851 Wave grid, #879 Grass the cursor dents.
Run: control untouched, all at rest; dent under the pointer, back to 0; tap, keys, places, swipe; 46 fps while pressing,
with 4,977 pins. This is the heaviest of the ten.

## What was run, in one place

Python Playwright, Chromium headless, `--use-angle=d3d11 --enable-gpu`, AMD Radeon 780M through D3D11.

| Run | Checks | Result |
|---|---|---|
| 1280 × 800, mouse and keyboard | 88 | 88 pass |
| 390 × 844, touch, 3× screen | 87 | 87 pass |
| 320 × 640, touch, 3× screen | 87 | 87 pass |
| 1280 × 800, reduced motion | 76 | 76 pass |

- Every interaction has a check without input. The page checks (overflow, target size, missing label, script
  error) each caught a fault planted on purpose.
- No request except the file, no console error or warning, no sideways overflow, all targets at least 44 px, canvas ratio
  2 on a 3× screen, layout shift 0.0125 at most. No frames off screen; a hidden tab stops the loop (tested on #964).
- Contrast of 19 main text and background pairs calculated: lowest 5.57 : 1.
- Screenshots of all ten viewed at 1280, 390 and 320, at rest, in action and with reduced motion.

**UNTESTED:** Safari and Firefox; real phones; screen readers (only names, roles and messages in the DOM were checked);
high-refresh screens; frame rate on phones or without a GPU; other systems' fonts; no-script view.
