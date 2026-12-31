# Effects catalogue LIX (#1404–#1413): ten scenes for one small shop

Ready code: `references/design-terms/demos/kite-shop-ten.html` (one file each, no library, no network). The ideas come from a screen recording of a public gallery of landing pages, looked at one frame per second; names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## Ten scenes for one small shop

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1404 | Tiles that make pictures | `#tiles` | brands with a simple shape language | A canvas grid. Each tile has a shape, a colour and a delay; it narrows to a line, changes and opens again. Pictures are rows of letters in the code, so a new one takes a minute. |
| 1405 | A year as a colour fan | `#fan` | weather, harvest, archives, yearly reviews | 52 blades in three rings around a point below the edge. One spring turns them, the blade in the middle grows. It is a slider: drag, arrow keys, Page Up. |
| 1406 | Photos form a number | `#number` | anniversaries, counts, community | Draw the number once, find the largest step that still gives 90 places inside it, send one picture to each place with its own spring. |
| 1407 | Lines that make room | `#rules` | two to five equal choices | A CSS grid whose column and row sizes change. The thick lines are the gaps, so they slide by themselves. On a phone it is one column. |
| 1408 | A winding road of steps | `#road` | how it works, a roadmap, a history | A sticky stage. Scroll moves the camera along a curve and rests a little at each step. With reduced motion it is a plain list of cards. |
| 1409 | A figure of round dots | `#figure` | people without stock photos | Points on simple rounded limbs are turned and dropped into a coarse grid; the nearest point in a cell gives the colour, its light the size of the dot. |
| 1410 | A headline on the wind | `#wave` | one short line, up to seven words | Each word rides one wave by its place on the page and bends away from the pointer. The heading stays normal text. |
| 1411 | A signpost | `#post` | contact, areas, departments | Buttons cut to arrows, turned around one pole. The chosen one faces you and its text appears beside it. |
| 1412 | A ring of products | `#ring` | six to fourteen things of one kind | Places on an ellipse, drawn from back to front, paler at the back. The kites swing with the speed of the ring. |
| 1413 | Cables you connect | `#cables` | matching a need to a product, integrations | Each cable is 18 points held at equal distance. Drag a plug, or press the name on the left to try the next socket. |

## Rules

1. **Three of these per page at most**, and one of them moving by itself. The demo shows ten so you can compare.
2. The text is in the page, not only in the canvas: the chosen week, price, distance and pair are written out.
3. Everything that is dragged also has a button or arrow keys.
4. The number made of photos must be true, and it is also written in the sentence below it.
5. Cables suit a choice with a right answer. For a plain form use a list.
6. The road needs four to seven steps; more is a list.

Related: planisphere #1156, wheel in a sentence #1355, `charts-that-answer-ten.html`, `galleries-and-scroll-ten.html`.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, every button, the arrow keys, dragging the fan and a cable, the text answers, also with touch simulation and reduced motion. The photo number, the dot figure and the cables ran at 60 frames a second on the computer it was made on; the other scenes were not measured. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
