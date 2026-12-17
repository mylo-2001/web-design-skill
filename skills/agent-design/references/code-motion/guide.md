# Code motion: a film made of one function

Short films drawn by code: product loops, launch clips, animated headers, explainers, title cards. The whole film is
**one function, `seek(t)`, that draws the frame of second `t` and remembers nothing**. From that come the good things: you
can drag through it, export it frame by frame without dropped frames, repeat it without a seam, and correct second 4
without watching seconds 0 to 3.

**Ready code:** `references/code-motion/demos/loop.html` (own code, MIT): an 8 second loop where one shape is a dot, a button, a
progress bar, a card and a message, then a dot again, with player, scrubbing and motion blur. Run in Chrome at 1280 and
390 px and with reduced motion. Measured there: the last frame and the first are identical, and the same second drawn
twice in a different order gives the same pixels. Export to a file from this demo is UNTESTED.

Use this for a film made from scratch. For React video open `remotion-motion-graphics`, for HTML to video with ready blocks
`hyperframes`, for a brief `motion-brief-writer`.

## The seven rules

1. **Time comes in, a picture goes out.** Inside `seek(t)`: no `Date`, no `Math.random()`, no "previous position", no CSS
   transitions. Random looks come from a seeded function of the index.
2. **Springs with a formula**, not a simulation. A simulation needs every earlier frame; the formula answers for any second:
   `1 - e^(-d·w·t) · (cos(q·t) + d·w/q · sin(q·t))`, `q = w·√(1-d²)`. `w` 12 to 18, `d` 0.6 (lively) to 1 (calm).
   Let the size overshoot, not the colour or the corner radius.
3. **A grid of beats.** Pick a tempo (120 BPM = 0.5 s a beat) and start every change on a beat or half beat. It feels
   deliberate even without sound, and music fits later.
4. **One thing changes into the next.** The same shape, colour or word carries over each cut. If you need a fade to black,
   two scenes have nothing to do with each other.
5. **A loop without a seam:** the first and the last state are the same, at rest, and length is a whole number of bars. Check:
   compare the pixels of `seek(0)` and `seek(LEN - 1 frame)`.
6. **Motion blur is an average**: draw 8 moments inside half a frame and mix them. Export only, and only while something is
   fast. Give counters the time of the whole frame, or the digits smear into each other.
7. **Read time.** A short line stays at least 1 s plus 0.3 s a word. Leave a quarter of the film still.

## Timeline by length

| Length | Shape | Use |
|---|---|---|
| 3 to 4 s | one object, one change, back | loader, icon, header accent |
| 6 to 10 s | 4 to 5 states of one shape, loop | product header, social loop |
| 15 to 20 s | problem, act, result, name | feature clip |
| 30 to 45 s | hook in 2 s, three proofs, name and address | launch |

## Scene kinds to choose from

Pick two or three for one film, not ten. Each is described as a general idea.

**Interface:** a button becomes the window it opens · a typed request builds the screen it describes · code on the left, its
result on the right, in step · the design tool zooms out until the artboard is the page · a slider pulls a number and a
chart together · a search pill with a light that runs round its edge · notes fly in and settle into order.

**Type:** a word stretches to hold the next one · one word is struck out and the right one written above · lines of huge type
run in opposite directions · letters stand up as solid blocks · a word is a window with a picture inside · letters on a
ruler that measures them · lyrics or speech lit word by word.

**Objects and places:** a train window where the seasons pass · a curtain or a paper shadow theatre opens the film · a map line
draws the route and the places rise on it · a landscape drawn by one moving line · a stamp, a ticket, a boarding pass as
the closing card · reels that stop on the right word.

**Explaining:** a bucket that fills and drains for limits and queues · dots as requests, boxes as servers · branches that split
and join · a whiteboard where the hand stays out of the way · before and after with one thing changed.

**Rhythm:** ball that bounces and plays a note each time · rings with one opening to escape through · bars that answer the beat ·
film leader with countdown as a start.

## On a web page

- Player: a canvas or SVG driven by `seek`. Start when it is on screen, stop when it is not and in a hidden tab.
- Longer than 5 s and moving by itself: give a pause button (WCAG 2.2.2).
- Reduced motion: show the one frame that says the most (`seek(5)`), with the play button.
- A loop of 8 s as code is often a few KB. As a video it is several hundred. Prefer a video only for photos or film.
- Text that matters is also in the HTML. A canvas is invisible to search and screen readers; give it a label.
- On phones draw at the size it is shown, not 1920 px wide, when the scene is heavy.

## Export

`film.seek(frame / FPS, 8)` for every frame, save PNGs from a headless browser, then:

```bash
ffmpeg -framerate 60 -i f%05d.png -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart film.mp4
```

Wait for `document.fonts.ready` before the first frame. For 9:16 lay the scene out again; do not crop 16:9.

## Check before delivery

- [ ] Frames at 0, 25, 50, 75 % and the last one looked at, at full size: nothing cut, no text over text.
- [ ] Seam and repeatability measured (rules 1 and 5), not judged by eye.
- [ ] Watched once without sound and once at phone size.
- [ ] No claim, number, client or interface that does not exist. Invented data is marked as a demo.
- [ ] Music, fonts and pictures have a licence for this use.
- [ ] Nothing flashes more than three times a second.
