# Effects catalogue XLII (#1138–#1147): ten high-craft transitions

Small changes of state that feel made by hand: a glow round the screen, an arc into the basket, a word that turns into
another word. From a list the user collected on 2026-12-29.

**Ready code, open and copy:** `references/design-terms/demos/transitions-ten.html` (one file, no library, no network;
fonts: `OFL-fonts.txt` beside it). An invented toy shop where each one does a real job.

| The moment | Take |
|---|---|
| the whole app is waiting for an answer (AI, long search) | 1138 |
| something goes into a basket, list or folder | 1139 |
| an object is pressed, thrown or lands | 1140 |
| a label or a status changes its words | 1141 |
| one button opens several | 1142 |
| a card, player or window is put away and can come back | 1143 |
| play and pause, day and night, copy and copied | 1144 |
| a price, total or count changes | 1145 |
| search has no room in the header | 1146 |
| a step finishes while the person looks on | 1147 |

One or two per screen. Each of them marks a change the person caused; none of them runs on its own as decoration.

**Shared rule: every motion can be interrupted.** People click twice. A new motion starts from where the old one is now
(read the live position), never from its start, and the old one is stopped. The demo does this with one `tween(key, ms, fn)`:
a second call with the same key ends the first. With reduced motion the same function goes straight to the last frame.

### 1138. Edge glow
What: while the whole app is working, the edge of the screen glows in moving colours, as with Siri.
How: a fixed layer with `pointer-events: none`. Inside, a big `conic-gradient` square turns with `transform`; a mask made of four linear gradients shows it only near the four edges. Two layers: wide and soft (up to 96 px), thin and bright (14 px), turning opposite ways. No `filter: blur()`: the softness is in the mask, so only the turn is animated. It comes in from `scale(1.05)`.
Rules: on only while there is something to wait for, and off the moment the answer is there. Text next to it says what is happening (`role="status"`). As a constant ornament it is a sign of AI-made design. Under half a second of waiting, show nothing. Reduced motion: the glow stands still. Related: #393, #109.

### 1139. Arc path
What: the thing you add flies in an arc and drops into the basket. It feels thrown, not moved.
How: sideways at an even pace, up and down like a real throw: `y = top + d·(1 − t/m)²` before the highest point, `top + d·((t − m)/(1 − m))²` after it, with `m = √up / (√up + √down)`. 780 ms, shrinking to the width of the basket. The basket has a back and a front; the toy flies between them, so it goes **in**. Then the basket dips (#1140) and the number turns (#1145).
Rules: the basket is updated at the click; the flight only shows it. The copy that flies is `aria-hidden` and ignores the pointer. The basket must be on the screen. Keep it for the add, not for the remove. Related: #20, #64.

### 1140. Squash and stretch
What: a ball flattens before the jump, stretches while it is fast, is round at the top and flattens as it lands.
How: `transform: scale(1/s, s)` with `transform-origin: 50% 100%`: width times height stays the same, so the volume does too. Stretch follows speed. Order: press 190 ms, jump, land 70 ms, a second lower jump, settle. The pattern turns inside a separate element, or it would shear. The shadow gets smaller and paler with height.
Rules: 0.76 to 1.26 suits a toy; 0.94 to 1.06 suits a button or a basket. Not for serious things (payments, errors), never on text you have to read. One of the twelve principles in `ui-animation-principles`.

### 1141. Text morph
What: when "Tuesday" becomes "Thursday" the letters both words share slide to their new place; the rest fade.
How: split both texts into letters and find the longest common subsequence, so shared letters keep their order. Shared letters slide in 460 ms from where they are now. Old ones go in 170 ms; new ones come from 130 ms on, 22 ms apart, from a 7 px blur.
Rules: the real text sits in one hidden element, the letters are `aria-hidden`. `font-kerning: none` and no ligatures, or letters jump when split. One line only (`white-space: pre`), with room for the longest text. Not for Arabic or other joined scripts. In Greek, `σ` and `ς` count as different letters. Texts with nothing in common: use a plain crossfade.

### 1142. Stagger
What: the buttons of a menu fan out one after another, not all at once.
How: each starts 45 ms after the one before, travels 420 ms and goes a little too far. On a quarter circle: angle `-90° - 90°·i/(n - 1)`, radius large enough for the gaps (158 px for five of 50 px). Closing runs in reverse order and in half the time.
Rules: 30 to 80 ms apart, the whole group under half a second. A button works as soon as it can be seen. Three to six items; more belong in a list. Closed buttons are `visibility: hidden`, so Tab skips them. Escape closes and returns the focus. Related: #17, #239.

### 1143. Genie effect
What: a postcard is sucked into its button, like a window that is minimised on a Mac. It comes back the same way.
How: draw the card on a canvas row by row. Stage one: the lower edge reaches the button and the sides bend with `smoothstep`. Stage two: the top follows and slides down the funnel. 640 ms in, 620 ms out. One number from 0 to 1 holds the state, so it can turn back half way.
Rules: only when the thing really lives in that button and opens from it again. The card has to be a picture or a canvas: live HTML cannot be bent like this. Give the picture a text for screen readers, show the close button only at rest, and move the focus to the button it went into. Related: #20.

### 1144. Icon swap
What: play becomes pause, sun becomes moon. The two blur into each other for a moment.
How: both icons lie on top of each other. Going out: `opacity 0; scale(.4); blur(9px)`, coming in: the reverse, both at the same time in about 260 ms. CSS only, one class.
Rules: both icons need the same weight and optical size. The blur grows with the icon: 4 px at 20 px, 9 px at 42 px. Change the `aria-label` too (Play, Pause). Copy shows its tick only after copying worked. Related: #52.

### 1145. Odometer
What: the digits of a price roll through the numbers in between and blur while they are fast.
How: each digit is a strip of 0 to 9 and 0 in a window. Up when the value rises, down when it falls. The digit on the right stops first, each next one 110 ms later. The blur goes only up and down: an SVG `feGaussianBlur` with `stdDeviation="0 y"`, `y` from the real speed. The width moves to that of the new digit.
Rules: the true number is in a hidden element at once. For values that change on an action, not for a clock that ticks every second. Digits that did not change stay still. Remove the filter at rest. Related: #390.

### 1146. Icon to search bar
What: tap the magnifying glass and it opens into the search field, in the same shape and colour.
How: one pill grows from 48 px to `min(400px, 100vw - 40px)` in 460 ms, held at its right edge. The glass moves with the left edge; the field and the cross come in after 100 to 200 ms.
Rules: the field is focused at once, so a phone opens its keyboard. Escape, the cross and a click outside close it; the focus goes back to the glass. Closed, the field is `visibility: hidden`. If people come mainly to search, show the field all the time. Related: #475, #418.

### 1147. Ring to checkbox
What: the loading ring closes, turns into a box, fills, and draws its own tick.
How: one SVG `<rect>` from start to end. With `rx` 12 on a 24 px square it is a circle, with 6 a rounded box. Ring: a dash of 26 out of `pathLength="100"`. Then: dash to 100 (380 ms), `rx` to 6 with the fill (240 ms), the tick by `stroke-dashoffset` (300 ms) with a small bump. The turn has to end on a multiple of 90°, or the box is crooked.
Rules: only a real success may close the ring. An error opens it into another sign, with words. Put the state in text as well ("Wrapped in paper"). It is a status, not an input: no `role="checkbox"`. Related: #519, `loading-states.md`.
