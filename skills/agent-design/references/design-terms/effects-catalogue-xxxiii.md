# Effects catalogue XXXIII (#985–#991): seven hero sections

Seven complete first screens, each with one idea. **Where the ideas come from:** a list the user gave on 2026-12-23, one
or two sentences per hero, with one company named (Microsoft, for the moving light). The original sites were not named
and were not looked up. So this describes **what was asked for**, not how somebody's site is built. Code, pictures,
names and texts are ours.

**Ready code, open and copy:** `references/design-terms/demos/heroes-seven.html` (one file of 1 MB, no library, no
network). The ten pictures inside were drawn by our own shader, so they are free to use, but they are **not real
places**: put the client's own photos there.

## Which one to choose

| The page must… | Take | Weight |
|---|---|---|
| speak to two to four kinds of customer at once | 985 headline that picks the picture | none |
| show a product screen, and arrive with energy once | 986 burst that becomes the product | canvas, 2 s |
| sell a material, relief, lamp, tile, type | 987 the pointer holds the lamp | WebGL, only while it moves |
| sell water: pool, spa, boats, drinks | 988 water you can touch | WebGL, all the time |
| show several places or rooms of equal rank | 989 blinds between places | none |
| lead from a quiet first screen into one strong picture | 990 picture that grows into the next section | none |
| give one good photo an entrance | 991 picture that rolls open | WebGL, 2 s |

One per page. 985, 989 and 990 are plain CSS and a little script: take these first when the site must be light.

## Rules for all seven

- **The headline is real text and is there at first paint.** No effect waits in front of it, and no effect bends it.
- White or dark text over a picture is measured on the picture, at the worst moment, not judged by eye.
- A loop runs only on screen, in a visible tab, and while there is something to draw. Canvas pixels are capped.
- Reduced motion shows the end state. Without WebGL the section still has its text, colour and buttons.
- Anything that moves by itself for more than five seconds has a pause button (988, 989).

### 985. Headline that picks the picture
What: "The forecast for sailors, growers and climbers." Point at a word and the whole background becomes that world. The sentence says who the company is for, and the picture proves it.
Use: one service, two to four audiences. Not: features ("fast, simple, safe"): those words have no picture of their own.
How:
- Each word is a `<button aria-pressed>` inside the `<h1>`; the heading still reads as one sentence. One word is always chosen.
- All pictures lie on top of each other; opacity 500 ms, and the new one settles from `scale(1.045)` in 1.1 s.
- **Wait 70 ms before switching**, or the picture flickers when the pointer only crosses the line. Leaving a word changes nothing.
- The chosen word also changes one line of text and the link below. Without that the hover is only a trick.
- Every word is underlined, the chosen one thicker, so people see that the words can be pressed.
Pictures: same horizon height and a calm area where the headline stands, in **all** of them. Ours have the sky moved up for that.
Phone: a tap picks. Keyboard: focus picks. Reduced motion: the picture changes at once.
Traps: loading the second picture on the first hover (load them after the page is ready); colour alone to mark the word.
Nearest: a list of names that shows a small picture at the pointer. There the picture is an item; here it is the audience.

### 986. Burst that becomes the product
What: a small explosion of flour and sparks. The grains slow down, turn, and land exactly where the product panel is. The panel appears under them.
Use: SaaS and app pages where the screen is the argument. Once per visit. Not: when the panel is only decoration.
How:
- **The targets are read from the real panel**: `getBoundingClientRect()` of every bar, row and title, with its colour. Change the panel and the burst follows.
- 5200 grains (2600 on phones), each a square from a table made at the start. Position is a formula of time, so a slow frame never breaks the path.
- Flight out: `1 − e^(−5.2t)`. Return: own start between 0.5 and 0.9 s, 0.86 s long, ease in-out. Panel fades in from 1.5 s, grains gone at 2.15 s.
- Sort the grains by colour, because changing `fillStyle` is the slow part.
- A press on the panel, or a resize, ends it at once.
Reduced motion: no burst, the panel is there. No script: put the `wait` class on by script only, as here, so the panel can never stay hidden.
Traps: starting before the panel is on screen; covering the call to action for long (here the first grains pass it in under half a second).
Nearest: #25 dither explosion, #24 particle portrait (both end in a picture, not in working HTML).

### 987. The pointer holds the lamp
What: a wall of relief tiles in one blue. The pointer is a lamp close to the wall: every shadow turns, stretches and shortens, and the letters of the headline throw shadows too.
Use: tiles, plaster, paper, jewellery, lamps, type. Not: over photos; the shadows would contradict the light in the photo.
How:
- Draw the shapes once on a canvas as a **height map** (red = height). The shader walks from each point toward the lamp in 44 steps; if something is higher than the line, the point is in shadow. Near objects give sharp shadows, far ones soft.
- The headline is drawn into the same map, word by word, at the places that `Range.getBoundingClientRect()` reports. The real text stays on top.
- The lamp follows with `1 − e^(−9·dt)`, about a third of a second. When it arrives, drawing stops.
- Cap the brightness of the wall, so white text keeps 4.5 to 1 even right under the lamp.
Phone: a finger moves it, `touch-action: pan-y` keeps scrolling. Keyboard: a slider, "Move the lamp".
Traps: heights have 256 steps, so take the slope over about 3 pixels or round shapes show rings; draw the map again after fonts load and on resize.
Nearest: #27 spotlight cursor (brightness only, no shadows).

### 988. Water you can touch
What: a tiled pool from above. The pointer pushes the surface, rings spread, meet and die, and the tiles bend under them. A press is a stone.
Use: pools, spas, sailing, drinks. Not: as decoration for a bank.
How:
- Two half-float textures of about 480 × 300 keep height and speed (wave equation, 120 steps per second of real time, so it is the same on fast screens). Damping 0.9925, plus 4.5 % smoothing, or the rings turn into noise.
- Between two pointer events add several small pushes along the way, or a fast stroke becomes dots.
- Refraction moves the point where the floor is read. Light: brighter where the surface bends together, a darker and a lighter side on each ring, one sharp highlight.
- Five slow waves by formula keep the pool alive when nobody touches it.
- Behind small text the water is calmer and darker. The text itself never bends.
Pause button: it stops the slow waves, and the loop ends when the last ring is gone. Reduced motion: a still pool. Keyboard: "Drop a stone".
Traps: float textures need `EXT_color_buffer_float` (or half float), without it show the plain colour; do not run it next to another WebGL scene on a phone.
Nearest: #458 pond ripple (the idea), #23 liquid distortion (a filter, no physics).

### 989. Blinds between places
What: the next place enters in nine vertical strips, one after the other, while every picture slowly moves closer to rest. A still photo feels like film.
Use: travel, hotels, rooms, projects of equal rank. Three to five. Not: for messages people must read: most see only the first.
How:
- Nine strips (five on phones), each with the full picture shifted by its own place. `clip-path: inset(0 100% 0 0)` to `0`, 900 ms, 55 ms apart, `cubic-bezier(.77,0,.175,1)`.
- The zoom `1.14 → 1` runs on all strips together for the whole stay (8.6 s), with the picture's centre as origin, so no seams appear. Make strips 1 px wider than their share.
- Wait for `img.decode()` before the first strip moves. Fast presses: the last one wins, old layers are removed.
- Name, one sentence and the choice stand on a solid bar in the colour of the place, so the text never depends on the photo.
Stops by itself: 6.5 s per place, shown as a line under the name; pause button; keyboard focus pauses it too.
Reduced motion: no slide show, no zoom, the picture changes at once.
Nearest: #366 blinds (page change, horizontal), Ken Burns zoom.

### 990. Picture that grows into the next section
What: a quiet hero with a headline and one small picture. Scrolling holds the screen while the picture grows to fill it, and the next section begins inside the picture.
Use: architects, hotels, products with one strong photo.
How:
- Section 260 vh, inside it a `position: sticky` screen. The picture is full size and is **scaled down** at the start, so it is sharp at the end. Scale from what is left under the headline (28 to 62 %) to 1.
- Growth ends at 72 % of the way; the rest holds the full picture and brings the new heading in.
- The picture pushes the headline out in front of it and never covers it. The radius is divided by the scale, so corners look the same size all the way.
- The photo itself goes from `1.12` to `1`: the frame opens and the house stays calm.
Reduced motion: not pinned, headline, then the full picture.
Traps: a parent with `overflow: hidden` breaks sticky; one picture per page like this, or scrolling feels heavy.
Nearest: Expanding hero reveal in `hero-and-scroll-scenes` (starts almost full width, `clip-path`, no second section).

### 991. Picture that rolls open
What: the photo comes up from the bottom like a sheet over a large cylinder. Its upper edge is an arc, bends away and gets darker, and at the end it lies flat.
Use: one good photo and a short sentence. Once, about 1.9 s.
How:
- One rectangle and one texture. Below the front the photo lies still. In the last part `r` before the front the point is read at `a + r·asin((y − a)/r)`, which presses the picture together toward the edge, and it is shaded with the cosine.
- The front is a parabola. Bow and `r` go to 0 at the end, so the last frame **equals** the `<img>` below. Then the canvas is hidden and only the image is left.
- The colour behind is taken from the photo's own dark part, so the white headline is readable before, during and after.
- A portrait picture for phones with `<source media="(max-aspect-ratio: 1/1)">`; the script takes whichever is loaded.
Reduced motion or no WebGL: the picture is simply there.
Traps: WebGL cannot read a photo from another domain without CORS, or from `file://`; inside the page as data it works.
Nearest: #290 page peel, circular hero reveal.

## What was run, in one place

Playwright with Chromium on Windows, headless, on the computer's own graphics chip. **158 checks, all pass**, in six settings: 1280 × 800,
1920 × 1080, 390 × 844 and 320 × 640 with touch, reduced motion, and WebGL switched off. Among them: quick pass over a
word does not switch; the lamp stops drawing at rest; waves appear, die and stay finite after 40 stones; five fast
presses end on the right place with one layer left; the growing picture never covers the headline; the last rolled
frame equals the photo; targets 44 px; no sideways scroll; layout shift 0; no errors and no request. A copy with two
faults put in on purpose failed the two matching checks.

Contrast on the moving picture, for the worst 2 % of the points behind the text: small text at least 4.5, headlines at least 3.
Time per frame 16.7 ms on an AMD Radeon 780M at 1280 and 1920 px.

**UNTESTED:** Safari and Firefox, real phones, weak graphics chips, battery, screen readers, high-contrast mode, browser zoom,
right-to-left pages, and other people's photos in place of ours: measure the contrast again after changing a picture.
