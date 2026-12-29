# Effects catalogue XLIV (#1163–#1167): five navigations that open well

From a list the user collected on 2026-12-29. Ready code: `references/design-terms/demos/navigations-five.html` (one file, no library, no network; fonts: `OFL-fonts.txt`).
Each menu lives in a stage; on a real site `position: absolute` on the menu becomes `fixed`. The companies are invented.

| The site… | Take |
|---|---|
| has a few groups and good pictures of each thing | 1163 |
| has five big links and three things to show | 1164 |
| wants a calm surprise, few links | 1165 |
| is an app or shop with a second level of links | 1166 |
| is used with the thumb | 1167 |

What all share: the button has `aria-expanded`; the closed panel is `inert` and `visibility: hidden`; the covered page is `inert`; Escape closes and gives the focus back.
**Tab goes from the button to the first link, wherever the panel stands in the code.** In three of the five it stood before the button, and Tab left the menu.
Transitions, not keyframes, so a second press turns it round half way. Size changes are `clip-path` on a panel that already has its full size: nothing is laid out again.

### 1163. Morphing drop-down with pictures
What: one panel changes shape from menu to menu, and inside it the picture follows the link you point at.
How: panel as #1133. The new picture lies on top and opens with `clip-path` from below when you go down the list and from above when you go up, 520 ms, with a scale from 1.12.
Rules: the picture also follows keyboard focus. On a phone the first picture stays. Each picture must show that link, not mood. Related: #1059, #1133.

### 1164. Expanding header
What: the bar itself grows into a big panel; links rise one by one, then the pictures open.
How: header and panel are one element, closed with `clip-path: inset(0 0 calc(100% - 68px) 0 round 14px)`. 0.85 s with `cubic-bezier(.76,0,.24,1)`. Links rise 115 % out of a clipped line, 75 ms apart from 0.26 s; pictures open from below 110 ms apart from 0.34 s while they shrink from 1.35.
Rules: name and button never move. Closing is 0.6 s and nothing leaves one by one. Related: #75.

### 1165. Reveal navigation
What: the page moves a little to the left and is cut at its edge; the links were lying under it.
How: the links are below the page all the time. The page gets `translateX(-30 %)` of the menu width **and** a `clip-path: inset()` that cuts the rest; the headline moves back by nearly the same amount, so it is not cut. The menu comes from 34 % to the right, slower than the edge.
Rules: a normal push would throw the page out; here most of it stays readable. A press on the page closes. Related: #419.

### 1166. Morphing drawer with a bubble
What: a round button becomes the drawer. Next to a link with a second level a small bubble appears; press, and the bubble becomes the second menu.
How: drawer: `inset(0 0 calc(100% - 64px) calc(100% - 64px) round 32px)` to `inset(0 round 24px)`. Bubble and second menu are **one element** at full size; only its clip changes, from a 44 px circle beside the row to the whole card.
Rules: the row is a real button with `aria-expanded`; the bubble is only a sign. Escape closes one level at a time. On a phone the bubble sits in the row and the second menu covers the drawer, with Back on top. Related: #407.

### 1167. Bottom bar
What: the bar at the bottom opens upwards, links come one after another.
How: `clip-path` from the bar to the panel; links from 150 px below, 60 ms apart, with a `linear()` curve that goes 2 % too far and settles. In the demo you can switch to `ease` and `linear` and feel what the curve does.
Rules: open and close stay under the thumb. `env(safe-area-inset-bottom)`. Not together with a cookie bar on the same edge. Related: #1064 (there the bar turns into the close button).

# Checked and not checked

Checked on 2026-12-29 in Edge on Windows: widths 320 to 1920, mouse, keyboard, a touch profile at 390 px, reduced motion. Turned back half way, every link pressable at 390 px. Opening: 95 % of frames within 17 ms on a Radeon 780M; the first opening after a cold start had one long frame, up to about 0.3 s, once 1.1 s.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
