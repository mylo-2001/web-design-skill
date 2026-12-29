# Effects catalogue XLV (#1168–#1182): fifteen scroll effects

From a list of twenty names without pictures; what is built is our reading of the name. Ready code: `references/design-terms/demos/scroll-fifteen.html`, one page of an invented ice-lolly shop
(one file, no library, no network). A real page takes two or three of these.

**The other five were here already:** sticky headers #609, #182 · footer reveal #1013, #1137 · expanding video #1021, #990 · text mask window #994, #995 · scrub sequence #184.

| You need… | Take |
|---|---|
| a loud beginning | 1168, 1177 |
| to show a family of things | 1169, 1171, 1178, 1180 |
| to explain steps | 1172, 1175 |
| rhythm in a long page | 1170, 1173 |
| a bridge to the next section | 1174, 1176, 1179 |
| the way and the next step always at hand | 1181, 1182 |

**One engine.** A scene is a tall section with a sticky stage; `p = (scroll - top) / (height - window)` runs from 0 to 1. Positions are measured on load and resize, not in every frame.
Keep the last 10 to 20 % of `p` still, so the result can be read. Under 480 px of window height, or with reduced motion, nothing is pinned and every scene shows its end.
A link or dot must lead to the moment worth seeing (`p` about .85), not to the empty beginning.

### 1168. Scale-up headline
What: one word grows until it fills the screen.
How: the type is set at its final size and **shrunk** with `scale(.34)`, so it stays sharp at the end. The text under it is gone after 30 %.
Rules: one word, five to seven letters. It is the `h1`. The button returns as #1182.

### 1169. Cards fan out
What: a stack opens like a hand of cards.
How: all cards share a pivot far below (`transform-origin: 50% 260%`); only the angle grows, 11.5° apart, 7° on a phone.
Rules: five to nine cards. What is said on them must exist elsewhere: the inner ones are half covered. Related: #289.

### 1170. Skew scroll
What: tiles lean with the speed of the scroll and stand up when it stops.
How: speed divided by 420, at most 7°, smoothed with `1 - exp(-11·dt)`; each column leans a little less.
Rules: never on long text. The loop must stop at zero. Related: #315.

### 1171. Card flip in
What: cards come as pictures and turn to their text, one after the other.
How: `rotateY(180deg)` to 0 over 40 % of the window height, 7 % later per column; `backface-visibility: hidden`.
Rules: the readable side is the end state. The picture side is `aria-hidden`. Related: #301.

### 1172. Timeline fill
What: a line fills beside the steps; each dot lights when the line arrives.
How: one bar with `scaleY`; it follows a point at 62 % of the window. Steps not reached are at 45 % opacity, not hidden.
Rules: a real order, or it is only decoration. It is an `ol`.

### 1173. Zigzag slide-in
What: rows come from left and right by turns.
How: `translateX` from ±75 % of the width to 0, finished when the row is 46 % up the window. Section `overflow: clip`.
Rules: the text stays left-aligned in both. Not for more than six rows.

### 1174. Depth tunnel
What: things fly past you out of the depth, words stay in the middle.
How: `perspective: 700px`, 26 pieces on a spiral, each moved in `translateZ` and put back at the end. They fade in from far and out at the glass.
Rules: keep a free zone round the words: far pieces gather in the middle. Related: photo tunnel in `hero-and-scroll-scenes`.

### 1175. Pinned phone
What: the phone stays, its screens and the words beside it change.
How: screens lie on each other and slide up in short moves (`p` × 3, each move takes a third of its step). Text changes at whole steps, with a fade.
Rules: without motion the three texts must stand **under each other**: they share one grid cell, and ours lay on top of each other until we looked. Related: scroll-triggered demo in `scroll-effects`.

### 1176. 3D tilt flatten
What: a board lies back in space and comes up flat.
How: `rotateX(58deg) scale(.72)` to flat, pivot at the lower edge, `perspective: 1300px`.
Rules: for one wide thing: map, dashboard, table. Flat before anybody needs to read it.

### 1177. Letter spread
What: the letters of a word move apart and something takes the gaps.
How: `translateX` per letter from the middle, not `letter-spacing`, which lays out the line in every frame.
Rules: the whole word goes in one label for screen readers. Four to seven letters.

### 1178. Scatter gallery
What: pictures lie all over the place and fall into a grid.
How: the grid is the real layout; each tile starts with an offset, turn and size taken from its number, 1.8 % apart.
Rules: tidy at the end, never the other way round. Related: #377.

### 1179. Collapsing strips
What: a picture is cut into upright strips that fold away and show what is behind.
How: 12 boxes, each with the whole picture shifted by its number; `scaleX` to 0 towards one side, 2.8 % apart.
Rules: the picture is `aria-hidden`; the text behind is in the page from the start. Related: #376, #989.

### 1180. Zoom-out grid
What: you stand in one tile, step back, and it is one of fifteen.
How: the grid is finished in CSS; only `scale(5.4)` to 1 on the whole.
Rules: the middle tile holds the words. Related: #412.

### 1181. Section dots
What: a dot per section at the right edge; the current one is long, a name appears on hover.
How: real links with `aria-label` and `aria-current`; the targets are 30 px, the dots 10 px.
Rules: on a white pill, because the ground changes. Not on phones: the edge belongs to the thumb. Up to about twelve.

### 1182. Sticky button
What: when the first button has gone, a small bar with price and button comes up. It goes again at the form.
How: compare the scroll with two positions; `translateY` and `visibility`.
Rules: never two of the same button on the screen. Leave room under the content for it.

# Checked and not checked

Checked on 2026-12-29 in Edge on Windows: widths 320 to 1920, mouse, keyboard, a touch profile at 390 px, reduced motion. Scrolling the whole page in 11 s: 95 % of frames within 17 ms on a Radeon 780M; on a cold start 6 to 8 of about 600 frames were longer than 34 ms, the longest 0.33 s.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
