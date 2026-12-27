# Effects catalogue XL (#1109–#1132): nine scenes and fifteen small motions

Nine larger effects for a page and fifteen micro interactions for an interface, from a list the user collected on
2026-12-28. The names came without pictures. Where the name alone did not say enough (wide ticket, cursor line, line
hand-off, row inset, dial step, progress strip, short burger), what is built here is **our reading of the name**.

**Ready code, open and copy** (one file each, no library, no network; fonts: `OFL-fonts.txt` beside them). The companies,
prices and temperatures in the demos are invented.

| Set | Demo |
|---|---|
| Scenes #1109–#1117 | `references/design-terms/demos/scenes-nine.html` |
| Small motions #1118–#1132 | `references/design-terms/demos/small-motions-fifteen.html` |

**From the same list, already in the library:** parallax layers #444 and #1003, hero zoom #873, #1005 and #1023, circle reveal
#94 and #848, curved text #619, sticky titles #609, magnetic button #434, spotlight hover #404, tilt to cursor #314, physics
drag #218, stacking banners #800, ease-out resize #799. Scroll video, rising lines, film grain and morphing icons are in the
hero, text and background skills.

| You need… | Take |
|---|---|
| a first screen people remember | 1113, 1114, 1116 or 1117 (one of them) |
| a word that arrives | 1111, 1127 |
| a real wait that should not feel empty | 1112 (whole page), 1132 (one picture), 1129 (an answer being written) |
| pictures without a photographer | 1115 |
| links inside a text | 1109 |
| a header that gets out of the way | 1110, 1126, 1122 |
| choosing between a few offers | 1118 |
| a list, questions and answers | 1123, 1119, 1128 |
| numbers people read or set | 1121, 1124 |
| a form in steps | 1125 |
| settings and messages | 1130, 1131 |

**Rules for all**
- One scene from part A per page. The small motions can live together, because each belongs to a different control.
- Same result by mouse, finger and keyboard. Anything that moves for more than five seconds has a visible stop.
- Reduced motion shows the finished state at once: the picture, the answer, the word. Never an empty box.
- The shader scenes share one loop, run only while on screen, cap the step at 33 ms and the pixel ratio, and come back after the
  browser drops the graphics context. Measured in the demo: 60 frames a second on an integrated Radeon 780M; no other card was tried.

# A. Scenes

### 1109. Link preview
What: pointing at a link inside a paragraph shows a small picture card of the place it leads to.
How: one card for the whole text. It follows the pointer with a delay and tilts by the speed; keyboard focus puts it above the link instead. The pictures are ready before the first hover.
Rules: the link says where it goes without the card. Escape hides it, touch simply follows the link. Related: #175, #1071.

### 1110. Logo becomes the menu
What: at the top the full name; after a little scroll only its first letter stays, turns and is the menu button.
How: an H is two posts and a bar. The name fades letter by letter, the H turns 90° so the posts lie flat, the bar scales to 0: two lines, a menu icon. Pressed, the lines cross. Choose the letter of the brand that can do this (H, E, N, Z, I).
Rules: it is a `<button>` with a changing `aria-label`, never a link that sometimes opens a menu. Give it a light outline so that it survives dark sections. 44 px at least.

### 1111. Letter parallax
What: letters of one big word travel at different speeds, meet, and part again.
How: `translateY` per letter from the scroll progress, odd letters one way, even letters the other. A **flat zone** of ±16 % in the middle keeps the word whole long enough to be read.
Rules: one short word. Real text once for screen readers, the moving letters `aria-hidden`. Without the flat zone nobody ever sees the word.

### 1112. ASCII preloader
What: the picture is made of signs and prints from the top down, with a ragged edge.
How: every sign has its own threshold, `row / rows * .8 + random * .2`; it appears when the progress passes it. Just before, it shows a random sign, which makes the edge seethe.
Rules: tie it to real progress, and do not hold the page for the effect. The percentage is text in a `role="status"`. Related: `ascii-rest`.

### 1113. Curl-noise particles
What: scrolling pulls 26,000 seeds of a dandelion through swirling air until they stand as a word.
How: two target positions per point; the vertex shader mixes them and adds a few steps along the **curl** of a noise field, strongest halfway (`sin(π·w)`). A curl has no sources and no sinks, so the points swirl and never clump.
Rules: both ends must be readable shapes. **Load the font before the word is painted for sampling** (`await document.fonts.load(...)`): a canvas does not wait, and silently uses another face. The word also stands in the HTML.

### 1114. Colour waves with a rim light
What: bands of colour climb over a glazed vase and its edge glows ("holo").
How: a cosine palette, `a + b*cos(2π(c*t + d))`, whose phase runs over height, angle and time. The rim is `pow(1 - dot(N, V), 3.2)`: bright where the surface turns away from you.
Rules: a dark, plain ground, or the rim is lost. One object. Drag turns it, and vertical swipes still scroll the page (`touch-action: pan-y`).

### 1115. Posters drawn in code
What: six posters stand on a curved wall that the scroll turns. No image file is loaded.
How: each poster is painted on a 512 × 728 2D canvas, uploaded once as a texture with mipmaps, and laid on a plane bent round a cylinder. Change one word and redraw one canvas.
Rules: wait for the fonts, as in 1113. The titles are also a real list. Text that people must read closely does not belong on a bent plane.

### 1116. Beams from a sharpened sine
What: soft stripes round a light turn into beams through trees ("god rays").
How: `pow(.5 + .5*sin(angle*27. + t), k)`, angle measured round the sun. With `k = 1` the wave is a soft band, with 7 to 16 only the peaks are left: beams. Three waves of different width multiplied look less regular. It is drawn at three quarters of the size; soft light does not show it. The demo has a slider for `k`.
Rules: beams fall behind the text, never across it. It is a picture of light, not a simulation: things do not cast shadows into it. For that see #191.

### 1117. Domain warping
What: colours flow like milk in coffee.
How: noise decides where the next noise is read: `q = fbm(p)`, `r = fbm(p + 4.*q)`, `colour = fbm(p + 4.*r)`. The demo compares none, one and two rounds. Two is the look; three costs more and shows little.
Rules: draw at 60 % size and scale up. Text needs a calm place or its own ground, because light and dark wander underneath it.

# B. Small motions

### 1118. Wide ticket
What: three tickets side by side; the chosen one grows and shows its text.
How: `flex-grow` from 1 to 2.15. The text inside has a **fixed width**, so it does not break anew while the ticket grows.
Rules: focus and tap open it too. On phones they stack and grow in height. The price is always visible.

### 1119. Plus to minus
What: the plus of a question turns into a minus.
How: two bars, one lying and one standing. The lying one makes half a turn, the standing one a quarter, and both end flat. `<details>` does the opening.
Rules: the whole row is the target, not the sign.

### 1120. Drag cursor
What: over a row of pictures a disc with "Drag" takes the place of the cursor. It shrinks on press.
How: position follows with a delay; the row moves with the pointer and runs on a little after release.
Rules: mouse only. Fingers get the normal sideways scroll, the keyboard the arrow keys. The disc must not swallow clicks (`pointer-events: none`).

### 1121. Cursor line
What: a line follows the pointer over a chart and a label reads the value.
How: a spring moves the line, the value is taken from the data, not from the drawing. An invisible `<input type="range">` over the chart gives arrow keys and a spoken value.
Rules: the label turns to the other side near the edge. It keeps the last value after the pointer leaves.

### 1122. Line hand-off
What: the line under the menu does not slide. The old one leaves on the side of the new link and the new one enters from there.
How: `transform-origin` left or right by direction; the new line starts 130 ms later.
Rules: it returns to the current page when the pointer leaves, and it must be right after a jump too, also in sections that have no link of their own.

### 1123. Row inset
What: the row under the pointer fills with colour and its content steps in by 26 px. An arrow appears.
How: `scaleY` on a background, `translateX` on the content. The lines of the list stay.
Rules: the whole row is one link. No height change, or the list jumps.

### 1124. Dial step
What: a round knob that clicks from step to step.
How: a spring (520/21) towards the nearest of the steps, so it settles with a small kick. Ticks light up to the value.
Rules: `role="slider"` with arrows, Home and End. The value in words next to it. For exact numbers a field is better.

### 1125. Progress strip
What: four short bars over a form; each one fills as its step is done.
How: `scaleX` from the left, from the right when going back.
Rules: "Step 2 of 4" as text as well. Focus goes to the new question. Next stays off until there is an answer, and Back never loses one.

### 1126. Short burger
What: a menu icon of two lines, the lower one shorter. Hover evens them out, press makes a cross.
How: `scaleX(.58)` on the second line.
Rules: `aria-expanded`, Escape closes and gives focus back.

### 1127. Hue rotation
What: one word goes through all colours.
How: `@property --h` animated from 0 to 360 and used in `oklch(.53 .19 var(--h))`. Lightness stays, so the contrast stays nearly the same all the way round. With `hue-rotate()` or HSL yellow would vanish on a light ground.
Rules: one word. A button that holds the colour.

### 1128. Flipping chevron
What: the arrow of a panel turns over while the panel grows.
How: `scaleY(-1)` passes through a flat line and reads as a flip, not a spin. The height comes from `::details-content` with `interpolate-size: allow-keywords`; older browsers open at once.
Rules: arrow and panel start together. Related: #1048.

### 1129. Reasoning scroll
What: while an assistant thinks, its notes move up two lines at a time and fade at both edges. Then they fold into "Thought for 7 seconds" and the answer appears.
How: a window of five lines with a mask, `translateY` by two line heights every 1.15 s: move, stop, read.
Rules: show only text that really comes from the work. Never invent thoughts to fill a wait. Screen readers get "Thinking" and the answer, not every line.

### 1130. Overshoot switch
What: the knob goes a little too far and settles.
How: `cubic-bezier(.34, 1.75, .5, 1)` over 460 ms. The colour changes without overshoot.
Rules: `role="switch"`. The setting is applied at once, not after the motion. Related: #66, #1052.

### 1131. Diagonal badge pop
What: a red number comes in from the corner and pops; the bell stays still.
How: from `translate(17px, -17px) scale(.3)` past `scale(1.32)` to rest.
Rules: once per new message. The button's name carries the number ("Messages, 1 new").

### 1132. Dot-field reveal
What: while a photo loads, dots blink out of step. When it is there they go out one by one and the photo fades in.
How: a canvas over the image; each dot has its own phase and speed, and its own moment to leave.
Rules: start the reveal from the image's own `decode()`, keep its space reserved. If the picture is there at once, show it at once.

# Checked and not checked

Checked on 2026-12-28 in Edge on Windows: both pages at 1280 and 390 px by eye, by keyboard, with reduced motion, and the return
of the lost graphics context. **Not checked:** Safari, Firefox, a real phone, a screen reader.
