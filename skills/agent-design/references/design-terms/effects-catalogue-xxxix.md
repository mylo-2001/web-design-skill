# Effects catalogue XXXIX (#1087–#1108): twenty-two pieces of our own

Four navigation bars, four footers, four heroes, four scroll texts and six buttons, thought up for this library.
**How they came about:** the user asked on 2026-12-26 for pieces "that do not exist, from our own imagination". We searched this
library first and found none of them in it. That says nothing about the whole internet: never tell a client that a piece exists
nowhere else. Everything is our own code, wording and drawing; the companies in the demos do not exist.

**Ready code, open and copy** (one file each, no library, no network; fonts: `OFL-fonts.txt` beside them):

| Set | Demo |
|---|---|
| Navigations #1087–#1090, footers #1091–#1094 | `references/design-terms/demos/own-navs-footers.html` |
| Heroes #1095–#1098, scroll texts #1099–#1102, buttons #1103–#1108 | `references/design-terms/demos/own-heroes-text-buttons.html` |

**The idea behind all of them:** take a thing from the client's own trade and let it do the job of the interface. The buoy marks
the page you are on, the receipt lists what you looked at, the wax takes as long as a signature should. A picture of the thing
that does nothing is decoration: leave it out. To invent the next one, ask three questions: what does this trade handle every
day, what does that thing do by itself (float, fold, tear, ring), and which job on the page is the same movement?

| The brand… | Navigation | Footer | Hero | Scroll text | Button |
|---|---|---|---|---|---|
| boats, hotels, the seaside | 1087 | 1094 | 1095 | 1099 | 1104 |
| food, cafés | 1088 | 1092 | 1096 | 1099 | 1105 |
| travel, museums, large sites | 1089 | 1092 | 1096 | 1100 | 1104 |
| clothes, textiles, children | 1090 | 1091, 1093 | 1098 | 1102 | 1107 |
| health, sport, movement | 1088 | 1094 | 1097 | 1102 | 1108 |
| insurance, law, public services | none | none | none | 1101 | 1103 |
| film, radio, events | none | 1094 | 1095, 1096 | 1100 | 1104, 1106 |

**Rules for all**
- One of these per page. Two compete, and the visitor remembers neither.
- Links are real links with readable words, in place before anything moves. The movement never decides whether they can be used.
- Same result by mouse, finger and keyboard; a visible stop for whatever moves for more than five seconds.
- Reduced motion: the finished state, standing still, with every sentence readable.
- Work only on what is on screen (IntersectionObserver, one shared loop), step time capped at 33 ms so nothing jumps after a pause.

# A. Navigation bars

### 1087. Buoys
What: the bar is the surface of the sea. Every link floats on it, the current page carries a flag, the mouse makes a wave.
How: the water is a row of springs (each point pulls its two neighbours), drawn on a canvas; a link reads height and slope at its own place and takes them as `translateY` and `rotate`. A click pushes its place down, so the wave runs through the others.
Rules: 4 to 6 links. Swell of a few pixels at rest, or nobody can hit them. The label stays on the light sky, never on the water.

### 1088. Hour of the day
What: the bar is the day from opening to closing. The sun stands at the real time, and the page shows what is served now: breakfast, lunch, coffee, dinner.
How: an `<input type="range">` lies over the line, so mouse, finger and arrow keys work without extra code. One function `set(hour)` moves the sun, mixes the sky colour and turns the shadows of the things on the table.
Rules: use the time of the place, not of the visitor's computer, for anything about opening hours. Say in words until when. When it is closed, say so and show the next opening.

### 1089. Folded map
What: a strip of a map hangs at the top. It unfolds, the pages are places on it, and a dashed line shows the way you have already gone.
How: four strips one inside the other, each hinged on the lower edge of the one before (`rotateX` from 180° to 0, delayed); the picture is cut with `background-position`. The contour lines are drawn once from a height function. The way is an SVG path through the pages visited.
Rules: closed means `visibility: hidden` for the links. Escape folds it and gives focus back to the button. At the right edge labels go to the left of their point. The page behind steps back while it is open.

### 1090. Washing line
What: the pages hang on a line by their pegs. Scrolling is wind.
How: one pendulum per garment; the scroll speed of each frame pushes them, the pegs sit on a curve that sags a little. The bar is sticky and has its own ground, so text never runs behind the clothes.
Rules: the word is on a white tag, not on the cloth. Limit the swing to about 30°. No more pages than there are garments that fit the phone.

# B. Footers

### 1091. Zip
What: the end of the page is a closed jacket. Scrolling pulls the zip down, and the footer is the lining.
How: a section of 260svh with a sticky inside; the slider follows the scroll, the opening above it is a curve that gets wider with the distance, teeth are drawn along it. The canvas lies over the real links and lets clicks through.
Rules: open fully by the last pixel of the scroll. When a link gets focus, scroll to the end at once. Reduced motion: open from the start.

### 1092. Receipt
What: a printer gives out the receipt of the visit: what you looked at and for how long, then address and hours. You tear it off.
How: count half a second for the section that fills most of the screen; print by moving the paper in steps of one line. Pull it with the mouse or a finger, or press the button. The number of visits is in `localStorage`.
Rules: the figures stay in the browser: do not send them, and say so in the privacy notice if you change that. Draw the barcode as an SVG path: as one gradient with 130 stops it cost a pause of 0.3 s here. A code that looks scannable must not promise a discount the till does not know.

### 1093. Garden
What: you leave a flower where you click. At the next visit it has grown.
How: place, kind and date of each flower in `localStorage`; the height follows its age and is full after three days. Heads and leaves are drawn on a canvas, the stalk bends in a slow wind.
Rules: a button "Plant one" for those who do not find out that the ground can be clicked, and one to take them all out again. Do not write that other visitors planted them unless a server really knows it. Keep the lowest strip free for text.

### 1094. Wind chimes
What: the links hang as metal tubes. They swing, strike each other and, if you want, ring.
How: pendulums that exchange their speed when two neighbours come too close; the pointer pushes the tube it passes. The tone comes from WebAudio: a few sine waves of a tube, longer tubes lower.
Rules: silent until the visitor turns the sound on, and the button says which state it is in. Cap the speed, or a hard push throws links out of a phone's screen.

# C. Heroes

### 1095. Shadow word
What: cut-out pieces hang in the room and look like nothing. When the lamp stands in the right place, their shadows make the name.
How: every piece has a depth `z` between lamp and wall. Its shadow is moved by `(home − lamp) × (1/z − 1)`: at home all shifts are zero and the word is whole. The lamp follows the pointer with a spring and snaps to the right place within 46 px. Without a pointer it finds the place by itself every nine seconds.
Rules: the name also stands in the page as a real `h1`. The word must appear by itself in the first seconds, or half the visitors leave without having read it.

### 1096. Turning billboard
What: the board with three-sided slats from the main road. Each turn shows the next evening.
How: 10 to 32 narrow prisms with three faces at 120°; the radius is width × 0.2887. Each poster is drawn once and cut with `background-position`; the slats start 26 ms apart.
Rules: three messages, no more. The text of the current one stands below in normal letters. Hold each for at least five seconds and offer a button.

### 1097. Ball over the letters
What: a ball jumps over the headline, the letters give way like keys, and the last jump lands on the button.
How: measure the top of every letter, then one parabola from each to the next with the same gravity (`time = (v + √(v² + 2g·drop)) / g`), so it feels like one ball. Every letter is a spring.
Rules: it leads the eye to one action, so it needs exactly one button. Pause two seconds between rounds. Words stay whole at the line break: wrap the letters of a word in one `inline-block`.

### 1098. Loom
What: the headline is woven row by row while you watch. You choose the yarn for the next rows.
How: write the text once on a tiny canvas and read it: one pixel is one crossing. Woven rows go into a picture of their own that only moves up, so each frame draws one row, the shuttle and the threads.
Rules: start with nearly half already woven. For a real shop let the chosen colours become the product ("order this one").

# D. Text on scroll

### 1099. Sand and tide
What: a sentence is written in the sand. The water comes, and when it goes the next one is there.
How: the front of the water follows the scroll up and down once per sentence; the text changes while it is fully covered. Behind the retreating water the sand is dark and dries.
Rules: two to four short sentences. The writing needs a dark groove and a light rim, colour alone is too weak on sand.

### 1100. Radio dial
What: scrolling turns the dial. Between two stations there is noise, on a station the sentence is clear.
How: `clear = 1.55 − 13 × distance to the nearest station`, held between 0 and 1. Below 1, that share of the letters is right and the rest are signs from a fixed series, so the same scroll position always looks the same.
Rules: give each station at least a tenth of the way. The scrambled text is `aria-hidden`; the clear sentences stand in the page for screen readers.

### 1101. Plain-words lens
What: small print runs past under a magnifying glass. In the glass you read what the clause means.
How: a sticky ring in the middle; inside it a second list, moved so that the sentence belonging to the clause in the middle is in the centre. Ease between two of them, so a sentence rests and then changes.
Rules: the translation must be true: a lawyer reads both. Never hide a disadvantage; one clause that speaks against you makes the others believable. The original stays selectable.

### 1102. Dominoes
What: the headline stands as tiles. Scrolling gives the first a push, and the last one leaves the next sentence on stage.
How: every tile turns around its lower right corner to 63°, the last to 90°; each starts when the one before reaches it.
Rules: all gaps are equal, so mark the words by colour. Up to 16 tiles on a wide screen, 7 on a phone: use a shorter sentence there. Reduced motion: they stay standing.

# E. Buttons

One rule for all six: the movement tells something (how far, how long, done), the label changes with it, and the new state is
announced (`aria-live`). In the demo they return to the start after a few seconds; a real one keeps its state.

### 1103. Wax seal, press and hold
What: for a step that counts. While you hold, the wax grows; then the stamp comes down and the time stands there.
How: 1.1 s to fill, 0.35 s to flow back. Pointer, Space and Enter all go through the same two functions; ignore `keydown` with `repeat`.
Rules: only for signing, sending or deleting for good. Offer a normal confirmation too for people who cannot hold a key.

### 1104. Ticket stub
What: the stub tears off and falls; what remains says "Seat 14 is yours".
How: two parts with a dashed line; the stub lifts 7° on hover and drops with an accelerating curve. Rules: tear only when the booking has really gone through.

### 1105. Kettle, while you wait
What: a loading state with a small story: the water rises, the kettle shakes, steam comes, the answer is there.
How: the water rises slowly over the usual waiting time; steam starts after 1.2 s, so a fast answer never shows it. Rules: `aria-busy` while waiting, and words that say what is happening. After ten seconds say more, or give a way out.

### 1106. Clapperboard
What: the board opens on hover and claps when you press; then it is the stop button with the time.
Rules: the clap is the start of the film, so start it on the same frame. The label says what the next press does.

### 1107. Price tag with a second look
What: the first press turns the tag over and asks, the second puts the thing in the bag.
How: a pendulum around the nail plus a turn of 180°. Rules: the accessible name changes with the side that is up. If nobody answers in six seconds, it turns back.

### 1108. Door
What: the door is ajar on hover; on login it opens and light falls across the button.
How: `rotateY` around the left edge, −34° and then −98°, with a cone of light behind. Rules: a wrong password leaves it closed and says why; no shaking.

# Tested

Edge on Windows with a real graphics chip (AMD Radeon 780M), 1280 × 800: the moving sections ran at 55 to 61 frames per second. After a
page load the lens (#1101) paused once for about a quarter of a second when jumped to. Checked by script: mouse, keyboard, touch for #1089 and #1103, reload of the
garden, sound button, stop button, reduced motion, no sideways scrolling at 1280 and 390 px, contrast of the text at rest.
**Not tested:** Safari, Firefox, a real phone, a screen reader.
