# Effects catalogue XLI (#1133–#1137): five details that make a page feel expensive

A menu that changes shape, an edge that glows in the colour of the photo, a quiet bento grid, big tilted panels and a
footer that lies under the page. From a list the user collected on 2026-12-28.

**Ready code, open and copy:** `references/design-terms/demos/premium-details-five.html` (one file, no library, no network;
fonts: `OFL-fonts.txt` beside it). The company in the demo is invented.

| You need… | Take |
|---|---|
| a menu with a few groups that differ in size | 1133 |
| a dark photo first screen that meets a light section | 1134 |
| to explain four to six features | 1135 |
| to show three to five services one at a time | 1136 |
| an end people remember | 1137 |

Use two or three of them on one page. All five together is a demo, not a site.

### 1133. Morphing menu with shifting content
What: going from one item to the next, the panel does not close. It changes into the next one, and everything inside shifts a little as it comes in.
How: the panel has a set width, height and `translateX` with one transition (0.5 s, `cubic-bezier(.32,.72,0,1)`), taken from the natural size of the next pane. The old pane leaves 30 px in 170 ms; the items of the new one come from 46 px on the side you are going to, 32 ms apart.
Rules: the first opening only fades. Hover opens after 110 ms and closes after 260 ms; a click right after the hover must not close it. Tab goes button, its links, next button; Escape gives focus back. The panes inside use `visibility: inherit`, never `visible`: a visible child of a hidden panel cannot be seen but still catches the clicks meant for the page under it. On a phone the width stays and only the height changes. Related: #1059, #406.

### 1134. Glowing edge
What: the next section comes up over the photo as a big soft curve. Its edge is blurred and glows in the colour of the photo, so the two melt into each other.
How: the photo is `position: sticky; top: 0`. On top of the next section sits one wide element with a `radial-gradient(ellipse 84% 100% at 50% 100%, …)`: section colour, half mix, glow, transparent. It grows with `scaleY` from .2 to 1 while you scroll. No `filter: blur()`, which is slow at this size. The glow is read from the picture: the average of its pixels, weighted by how bright and coloured they are, in a `--glow` registered with `@property`, so it can fade when the photo changes.
Rules: the ellipse must hold the section colour all the way to both corners, or a straight line shows. A photo from another domain cannot be read by a canvas without CORS: then set `--glow` by hand. At rest the curve must not cover the text or buttons of the photo. Related: #183, #439.

### 1135. Minimal bento grid
What: each card has a title, one short line and one small picture that reacts when you point at it. No glow, no border, no shadow.
How: one large dark card and four quiet ones in the same tone. The picture shows what the title says: lamps go out, people gather round a fire, a day moves in the calendar. One movement per card, 0.25 to 1.1 s.
Rules: the title and the line say everything; the picture is `aria-hidden`. Without a mouse it plays when the card reaches the middle of the screen. If you cannot draw what the card says, the card says nothing yet. Related: #798.

### 1136. Stacking panels from both sides
What: every service is one big coloured panel. The first comes from the left, the next from the right, slightly tilted, and they pile up.
How: a pinned stage; scroll gives each panel its own part. It takes 74 % of that part to arrive (`1-(1-t)^3`) and rests for the remainder, so it can be read. From ±118 vw and 13° extra turn to a resting tilt of 1.4 to 3° and 9 px lower than the one before.
Rules: tilt under 3° where there is text. Tab must bring its panel on stage. Under 560 px of height, or with reduced motion, it is a plain list. Three to five panels. Related: #134, #183.

### 1137. Revealing footer with coloured strips
What: the footer lies under the page and the last section lifts to show it, dragging coloured strips behind.
How: footer `position: sticky; bottom: 0; z-index: 0`, page above it with a solid background. Four strips hang under its lower edge. Each one keeps part of the distance scrolled and lets it go at its own speed (`exp(-k·dt)`, k from 17 to 4.4), so a quick scroll opens them and a stop gathers them to 7 px each. The loop sleeps when they are still.
Rules: only if the footer fits the window, otherwise a normal footer. When Tab reaches the footer, scroll to the end and keep the strips closed, or the link stays hidden. Big letters over links need `pointer-events: none`: their line box is taller than the ink. Related: #1013, #357.

# Checked and not checked

Checked on 2026-12-28 in Edge on Windows: widths 320 to 1920, mouse, keyboard, reduced motion, a 390 px high window. While scrolling,
95 % of frames took 17 ms or less on an AMD Radeon 780M; the first scroll in a newly started browser had a few long ones, up to
about 0.4 s. **Not checked:** Safari, Firefox, a real phone, a screen reader.
