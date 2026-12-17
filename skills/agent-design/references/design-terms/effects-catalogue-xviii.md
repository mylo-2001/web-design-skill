# Effects catalogue XVIII (#737–#744): eighteen text animations with ready code

Added 2026-12-17 from a list of eighteen names. Eight were not held here and are numbered. Ten were held as instructions
and now have code. **All code, drawings, letters and wording are ours.** No library.

**Ready code, open and copy:** `references/design-terms/demos/text-eighteen.html`. Three small helpers (`split`, `frame`, `play`) serve all
eighteen; copy them once, then the block of the effect you want.

Run in Chromium at 1280 and 390 px and with reduced motion: no errors, no sideways overflow. Other browsers, a real touch
screen and screen readers are UNTESTED.

## Which one to choose

| Wanted | Use | Keep away from |
|---|---|---|
| A title that arrives with force | falling text #28, ink bleed #740, split headline #742 | pages people open every day |
| The word itself is the picture | photo mask #620, inline photos #741, kinetic rows #738 | long titles |
| A personal, human tone | handwriting #743, signature draw #744 | forms and contracts |
| Something to play with | letter dodge #737, text pressure #550 | anything that must be read or pressed |
| Two or three words that take turns | 3D flip letters #739, split-flap #29 | sentences |
| A figure or a date | number roll #390, split-flap #29 | figures compared in a table |
| A paragraph worth slowing down for | scroll-lit #180 | more than one paragraph per page |
| A small accent | glitch, outline fill #554, weight wave #618, text on a path #619 | body text |

**For all of them:** one per page. The text is complete in the page before any script runs, said once to a screen reader, and
readable when the movement ends. Split by word first, so a line never breaks inside a word. With reduced motion show the last state.

## The eight new ones

**737. Letter dodge**:
- Looks like: the letters step out of the pointer's way and come back behind it.
- Build: a spring per letter. Target = away from the pointer, `(1 - d/R)^1.4 * R * .9`, with R about one line height (a larger R throws whole words off a phone). Speed `(v + (target - x) * .16) * .74` per 16 ms frame, plus a slight turn from the sideways shift. Measure the middle of each letter at rest with `offsetLeft`, which `transform` does not change; measure again on resize and when fonts load.
- Rule: never on links, buttons or anything to be read under the pointer. The opposite of #26 (letters pulled in). Stop the loop when everything rests.

**738. Kinetic rows**:
- Looks like: rows of very large words slide past each other, every other row the opposite way, and speed up while the page scrolls.
- Build: each row repeats its sentence six times; move it by `x % width of one sentence`, so the join never shows. Own speed per row (.05 to .09 px/ms) times `1 + scroll speed`, smoothed 12 % per frame. Alternate solid and outline (`-webkit-text-stroke`) to tell rows apart.
- Rule: it moves for ever, so it needs a Pause button (WCAG 2.2.2). The rows are `aria-hidden` and the sentence stands once as a hidden heading. Nothing in them may be the only place a fact is written. As a whole identity: #631.

**739. 3D flip letters**:
- Looks like: every letter is a box that turns a quarter, one after another, and the next word is on the other side.
- Build: two faces per letter. Old: `translateZ(-.55em) rotateX(0 → 90deg) translateZ(.55em)`; new: the same from −90 to 0; 620 ms, 55 ms apart, `perspective: 900px` on the line. Letters are not equally wide: measure the new one and move the width with it.
- Rule: words with the same number of letters, or pad the short one. Put the finished word in a live heading, not each letter. Different from split-flap (#29), which folds in the middle and passes through other letters.

**740. Ink bleed**:
- Looks like: blots on paper pull together into sharp letters.
- Build: an SVG filter on the heading: blur, `feDisplacementMap` with fractal noise for the rough edge, then `feColorMatrix` with alpha `14 -5`, which cuts the blur to a hard edge. Run blur 15 → 0 and displacement 46 → 0 (for 100 px type, scale with the size) over 1.7 s, fast first. **Remove the filter at the end**, so the text is sharp and costs nothing.
- Rule: one heading; the filter is redrawn each frame and is slow on large areas. Heavy type only: thin strokes disappear under the cut. The colour is the text's own.

**741. Inline photos**:
- Looks like: small photos stand inside the sentence like words, and open one after another.
- Build: `<i>` as `inline-block`, 1.9 em × .78 em, the photo as its background, opening with `clip-path: inset(36% 47% → 0 round .14em)`, 220 ms apart. **Keep the full width from the start**: growing the width moves the words and can change the line breaks.
- Rule: the sentence must make sense without them, then they are decoration. If a photo carries meaning, use `<img alt>`. At most three, cropped for a strip this low. Larger version, where the photo takes over the screen: #180.

**742. Split headline**:
- Looks like: a full-width title is cut along the middle, the halves move apart and the message is in the gap.
- Build: the title twice on the same spot, `clip-path: inset(0 0 50%)` and `inset(50% 0 0)`; scroll moves them ∓19svh while the strip between opens with `clip-path`. `align-self: center` on both halves, or they stretch to the strip's height and the cut misses the middle.
- Rule: the second copy is `aria-hidden`. Tab into the strip must open it. With reduced motion it stands open. Capitals or letters without tails cut cleanly. Not #500, where slices of one title slide into place.

**743. Handwriting**:
- Looks like: a pen writes the words, then goes back for the cross of the t and the dot of the i.
- Build: one path per word with `stroke-dasharray` = its length and `stroke-dashoffset` → 0, about 2 ms per unit, the crosses and dots as separate paths after the word. The demo has six joined letters of our own (`a e i l s t`) that start and end on the base line. For any other text: trace it once over a handwriting font, or write it on a tablet and export the lines.
- Rule: `stroke-dashoffset` on the outline of a font draws the contour of each letter, not a pen stroke. To use a real font, put such a centre line as a thick `mask` over the text. Greek needs its own drawn letters.

**744. Signature draw**:
- Looks like: a signature appears at the speed of a hand, thicker downwards and thinner in the long line under it.
- Build: cut the path into about 500 pieces with `getPointAtLength`; width from direction, `2.1 + down * 3.6`, smoothed 22 % per piece; show the pieces in order over 2.1 s, slow, fast, slow. The dot comes last.
- Rule: under a letter from a real person who agreed to it. A published signature can be copied: use a drawn version, not the one that signs documents. It proves nothing. A field where the visitor signs: #641.

## Ready code for the ten that were already here

| Name | Entry | What the code adds |
|---|---|---|
| Falling text | #28 | gravity and bounce in 10 lines without Matter.js; each letter keeps its column, so the line always ends readable |
| Split-flap | #29 | four half cards per cell, so the fold is real; a new press overtakes the old one |
| Glitch | `motion-effects-catalog`, text and numbers | two tinted copies cut into random strips for 420 ms; never loops |
| Photo mask | #620 | scroll moves the picture behind the letters; plain colour where it is not supported |
| Text on a path | #619 | a second curve for phones, and a start point that cannot push text past the end |
| Outline fill | #554 | a solid copy with the **same stroke** as the outline, or the edges do not meet |
| Text pressure | #550 | every letter keeps the width of its heaviest form: the line does not move |
| Weight wave | #618 | two passes and then rest, so no Pause button is needed |
| Scroll-lit paragraph | #180 | five words change together; the dim words stay readable |
| Number roll | #390 | one strip per digit, separators stand still, the whole number is said once |
