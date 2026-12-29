# Effects catalogue XLVI (#1183–#1188): page transitions, accordions and footers, live

Three lists of names. Most were here as written recipes only; now each has a page to try and copy. One file each, no library, no network; companies invented, quotes too.

| Demo | Holds |
|---|---|
| `references/design-terms/demos/page-transitions-seven.html` | bending images #517 · blue scribble #514 · clip reveal #369 · **fade and sweep #1183** · colour stack #515 · **diagonal clip reveal #1184** · logo cover #516 |
| `references/design-terms/demos/accordions-five.html` | image panels #294 · **product features #1185** · **full screen #1186** · **voices side by side #1187** · **small interactions #1188** |
| `references/design-terms/demos/footers-live-seven.html` | frosted glass #356 · background reveal #357 · stretching letters #358 · parallax #359 · blurred logo #360 · staircase #361 · hover image #362 |

## Page transitions

Old and new page lie on each other; `swap()` shows the new one at the moment it is covered or begins to open. Then: old page `inert`, focus on the new `h1`, title and address changed, everything of the animation removed.
A click during a transition is remembered, only the last one counts. Back works. With reduced motion the new page is simply there. One transition per site; 0.9 to 1.6 s is the limit, and only for pages that people visit once.

**What the seven taught us.** Bending: cut the picture into 30 upright slices, move each by its place on an arc and give it the arc's slope with `skewY`, or the edge becomes a staircase; the old page must move slower than the new one, or the ground shows in the corners.
Scribble: one path, `stroke-dashoffset` in, swap, and on out at the other end. Clip reveal: open to a slit first, then to the full page, while the picture shrinks from 1.7.

### 1183. Fade and sweep
What: the old page fades and a soft band of light passes; behind it the new page is there.
How: a `mask-image: linear-gradient(100deg, …)` on the new page, moved by a registered `@property --m`; the same number moves the light.
Rules: the gradient is 40 % wide, or it looks like a hard wipe.

### 1184. Diagonal clip reveal
What: the new page comes in behind a slanted edge.
How: `clip-path: polygon()` from a line outside the right edge to one outside the left; the old page moves 9 % away, the new one 12 % in.
Rules: the same slant everywhere on the site. Related: #365, #80.

## Accordions

One small engine for all: a `button` in an `h3` with `aria-expanded`; closed parts `inert` and hidden. **The text has a fixed width**, so its lines do not break again while the panel opens. Side by side: `flex-grow`. Under each other: `grid-template-rows: 0fr` to `1fr`. On a phone side by side becomes under each other.

### 1185. Product features
What: a card shows name and one line; pointing at it gives the rest, and the drawing shows it: the bed folds down, the blind goes up.
How: the whole card is the button (`::after` over the card). Hover opens for a mouse only; click and Enter do the same.
Rules: what is needed to decide must be readable without hover.

### 1186. Full-screen accordion
What: each part takes the screen, the others wait as bars.
How: `flex: 0 1 74px`, the open one `flex-grow: 1`, in `100svh`. The big word rises, the picture opens from above 0.28 s later.
Rules: three to five parts. The bars name time or price, not only the title.

### 1187. Voices side by side
What: narrow columns with a face; the open one has room for the quote.
How: the name turns from upright to level with `rotate()`, the face moves to the corner.
Rules: real people and real words only. Ours are invented, and the page says so.

### 1188. Small interactions
What: the classic list, made with care.
How: the line above fills on hover, the question moves 16 px, plus turns into minus, words come 17 ms apart, a picture opens from the right.
Rules: the answer is complete for screen readers at once. Words, not letters. Related: #1048.

## Footers

The recipes are in `footers.md`. New from building them: letters that stretch are SVG with `preserveAspectRatio="none"` and a box cut to the ink; the blurred mark is **two layers**, one blurred once and one sharp, and only the opacity moves; a footer under the page must come into view when Tab reaches it; the picture at the pointer needs a mouse, so the words must say enough alone.

# Checked and not checked

Checked on 2026-12-29 in Edge on Windows: widths 320 to 1920, mouse, keyboard, a touch profile at 390 px, reduced motion. All seven transitions end without leftovers, also after four quick clicks. 95 % of frames within 18 ms on a Radeon 780M; the very first transition after a cold start stopped once for about 0.6 s.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
