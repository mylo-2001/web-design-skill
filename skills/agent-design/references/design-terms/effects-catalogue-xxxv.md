# Effects catalogue XXXV (#1013–#1026): seven footers and seven section transitions

Fourteen pieces in two sets. **Where the ideas come from:** a list the user gave on 2026-12-24, a few words per piece.
It named six footers; the seventh, falling links (#1019), is our own addition. The original sites were not named and
were not looked up. So this describes **what was asked for**, not how somebody's site is built. Code, pictures,
characters, names and texts are ours; the companies in the demos do not exist.

**Ready code, open and copy** (one file each, no library, no network):

| Set | Demo |
|---|---|
| Footers #1013–#1019 | `references/design-terms/demos/footers-seven.html` |
| Section transitions #1020–#1026 | `references/design-terms/demos/section-transitions-seven.html` |

## Which one to choose

| The page must… | Take |
|---|---|
| end on the name, for any brand with a short name | 1013 reveal footer |
| end with a smile: children, food, pets, games | 1014 peeking footer |
| end with a surprise after a calm page | 1015 lift-off footer |
| close a music, radio or event site | 1016 spinning record |
| close a theatre, a restaurant, a signature brand | 1017 curtain footer |
| leave one precious object in memory: jewellery, perfume | 1018 slide-over footer |
| make a long row of links worth touching | 1019 falling links |
| join two flat colours without a straight line | 1020 animated edges |
| lead from one picture or film into the next section | 1021 full-screen takeover |
| change mood softly, without an edge | 1022 seamless blend |
| go from one word into a coloured section | 1023 typography zoom |
| hint at what comes next, long before it comes | 1024 expanding panel |
| separate two chapters at almost no cost | 1025 push-back |
| show a product and then be inside it | 1026 shared element |

**One footer treatment per site. At most two pinned transitions on one page, never one right after the other.** Of the
transitions 1020 and 1025 are not pinned; they can be used more often.

## Rules for all of them

- The reader, the sticky screen, `svh`, the rest at the end and reduced motion: as in catalogue XXXIV, "Rules for all of them".
- **A footer's links are never late.** They are real links in the page from the start. Where something covers them (lid,
  curtain), the footer is `inert` until it is open, so the Tab key cannot land on something nobody sees.
- The legal line is plain text and does not move. Link targets are at least 44 px high.
- What moves by itself (record, film) has a button to stop it. Loops sleep when nothing changes and when they are off screen.
- **A section shorter than the screen has no pinned way**: its progress jumps to 1 at once. Measure the distance itself.
- The first time a large canvas comes on screen a browser may drop a few frames while it uploads the picture. Draw it once
  on load and keep it near 1.25 to 1.5 device pixels; the second pass is even.

# A. Footers

### 1013. Reveal footer
What: the last section slides up and off; the footer lies still behind it, and the name comes up letter by letter like a wave.
How: footer `position: sticky; bottom: 0`, the section above it `position: relative; z-index: 1` with a solid background (#357). Each letter sits in its own box with `overflow: clip` and rises from 112 % with a small overshoot, 8 % of the way after its neighbour. With a mouse, a letter starts a small wave to both sides.
Rules: progress is measured on the **sheet above**, not on the footer, which does not move. Taller than the window → normal footer. The big name is `aria-hidden`; the name also stands in the text.

### 1014. Peeking footer
What: somebody looks over the edge of the footer, holds on with two paws, follows the pointer with the eyes and ducks when it comes close.
How: the figure belongs to the section above and is cut by it; the paws belong to the footer and lie in front of its edge. That is what makes the edge an edge. One spring moves the height; pupils move at most 9 px.
Rules: no blinking contest: one blink every 2.4 to 5 s. The figure never covers a link. Touch: it ducks on a tap. Reduced motion: it simply sits there.

### 1015. Lift-off footer
What: the last screen is a lid. It opens upwards on a hinge and the footer lies in the box below.
How: `rotateX(0 → 94deg)`, `transform-origin: 50% 0`, `perspective: 1500px` with its eye at 30 % height. The lid darkens from the top as it turns; the box has inner shadows and becomes brighter as light falls in.
Rules: 250 svh is enough. After 94° the lid is `visibility: hidden`, or its edge stays as a line.

### 1016. Spinning record
What: the name stands together, then a record rolls in from nothing in the middle and pushes the two halves apart.
How: the two halves start at the centre line and move out by half the record plus a gap. The record is drawn **once** on a canvas (grooves, three gaps, a label) and only turned. The light on it is a second picture that does **not** turn. Speed is 200° a second, more while the page scrolls; it can be turned by hand and keeps its swing.
Rules: a name that splits in two parts of similar length. On narrow screens the halves are scaled to the room that is left: scale and shift in one `transform`, or the shift is scaled too. Button: stop the record.

### 1017. Curtain footer
What: a curtain opens and a pen writes the name on the lit wall behind it.
How: folds are a sine of a sine, painted small on a canvas and stretched. Each half moves 68 % out **and** gets narrower, so the folds gather. The name is one line of curves; `stroke-dasharray` is its length and `getPointAtLength` gives the pen its place.
Rules: the name must be **one line drawn for this name**. A font has outlines, and a pen that runs along outlines looks wrong. Under a `skewX` the pen's place has to be skewed by hand. The drawing has `role="img"` and the name as label.
Handwriting for any text and font: `gkurt/tegaki` (MIT).

### 1018. Slide-over footer
What: the page stays and moves back a little; the footer comes over it as a rounded sheet; then a chrome heart drops in, bounces once and stands still.
How: page sticky at the top, footer `z-index: 1`. The heart is one shader: a heart distance field with a rounded thickness, 64 steps, and a painted studio (dark floor, bright horizon, one softbox) as reflection. The canvas itself falls, so it can come from above the edge; a spring squeezes the shape on landing.
Rules: chrome lives from **what it mirrors**: put the footer's own colour in the lower half. It draws only while it moves. It can be turned with a finger and turns back. Another shop takes another distance field: a drop, a key, a star. Without WebGL a drawn heart stands there.

### 1019. Falling links
What: the links drop into the footer as round tags, pile up, and can be picked up and thrown. A click still opens them.
How: round bodies are enough: gravity, floor, two walls, and pairs pushed apart, four small steps per frame. About 40 lines, no engine. It sleeps after 0.6 s of rest.
Rules: a drag of more than 8 px is not a click. The order in the page stays the reading order, and Tab makes them fall if they have not yet. Reduced motion: a plain row of tags. Boxes, ropes or motors need an engine: `p2.js` is no longer developed (last change 2022), take `matter-js` or `rapier`.

# B. Section transitions

### 1020. Animated edges
What: the border between two sections is alive: bubbles rise from it, or pixels take over, or it comes in as a slope.
How: a canvas strip of half a screen stands on top of the next section, in **its** colour, and is painted from the scroll. Bubbles: a row of discs of different size on the edge plus loose ones that rise and shrink. Pixels: each cell has a fixed random threshold that is easier near the edge. Diagonal: a triangle whose height follows a half sine.
Rules: `pointer-events: none`. Fixed random numbers, or it flickers. One kind per site. The strip overlaps by 1 px against hairlines. It must not cover text while that text is being read.

### 1021. Full-screen takeover
What: a small film in one section grows until it fills the screen, and the next section's words appear on it.
How: the film is full-size from the start and only cut with `clip-path: inset(… round …)`; the picture inside goes from 1.16 to 1, so it seems to come closer. The headline leaves upwards at the same time.
Rules: a dark veil below the words, not over the whole film. With a real film: `muted playsinline`, a poster, and the pause button that appears when it is full. Near: #1001 (a card with text), #994 (into a word).

### 1022. Seamless blend
What: clouds gather until everything is white, and out of the white comes the next section.
How: one small shader. The clouds are noise with a **threshold that falls with the scroll**, lower at the bottom first, so they grow together instead of fading in. Rendered at 60 % size. The old text leaves while it is covered, the new one comes when all is white.
Simple version: the same timing with a plain white layer and `opacity`. It is also what runs without WebGL.
Rules: the last colour of the clouds is **exactly** the background of the next section. No flashes: the way to white takes at least half a screen of scroll. Realistic volume clouds: `lovisdotio/cloud-lab` (MIT).

### 1023. Typography zoom
What: the word grows until a single letter is the background of the next section.
How: the function of #995; here with a short, heavy word and its own colour pair. The canvas draws the letters sharp at every size, aims at the roomiest point of ink and fills everything once the stroke covers the screen.
Rule: letter colour = background of the next section.

### 1024. Expanding panel
What: the next section is there already, as a small square in its colour. While you scroll it grows over everything.
How: the section lies on top, cut to the square with `inset()`; centre and size are blended, the size with a square, so it starts slowly. Its text comes after 70 %.
Rules: let the text before it **mention** the square: then it is a promise, not a decoration. Contrast of the square to the ground at least 3.

### 1025. Push-back
What: the section that is left gets darker and a little smaller, as if it moved away, while the next one comes in below it.
How: old section `position: sticky; top: 0`, new one `z-index: 1`. Scale 1 → .9, dark layer to 62 %, corners to 18 px. `transform-origin: 50% 38%`. The cheapest of all, and it works between any two sections.
Rules: the ground behind is nearly black, or the shrinking section shows a pale frame. Several cards in a row: #735.

### 1026. Shared element: the screen becomes the page
What: a laptop shows a page. You scroll into its screen, and that page is now the page.
How: the page is laid out **once at full size** and only scaled down into the frame, never a picture of it. The screen has the shape of the window, so a laptop appears on wide windows and a phone on tall ones. Zoom is a power, `(1/z)^e`, so the speed looks even; the place is computed from the zoom, so the screen's corner and the frame never separate.
Rules: until it is open the page is `inert`. Text that is small in the frame is not there to be read. Cards or pictures that travel from one section into another: #1004 and #20.
