# Effects catalogue LVI (#1351–#1360, #1361–#1370): ten headlines to play with and ten ways through pictures

Ready code: `references/design-terms/demos/words-that-play-ten.html` and `references/design-terms/demos/galleries-and-scroll-ten.html` (one file each, no library, no network). The ideas come from reading galleries and component libraries (list in `design-sources`, `libraries.md`); names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## Ten headlines you can play with

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1351 | Pluck it | `#strings` | music, events | Cut the word into 22 rows. Each row is a string whose swing dies out. Sound only after a press. |
| 1352 | Dust over a secret | `#specks` | surprise, spoilers, prices | Particles over the box of the hidden words. The words are a button and get read only after the press. |
| 1353 | She changes her mind | `#typist` | a promise with humour | A script of texts and numbers of letters to delete. Screen readers get the final sentence once. |
| 1354 | Iron filings | `#filings` | science, energy, tools | Needles outside the word turn across the field, needles inside along it. The word is only visible as direction and colour. |
| 1355 | A wheel in the sentence | `#wheel` | a firm with many services | A cylinder of words in the line. Arrow keys and drag. |
| 1356 | A word with depth | `#depth` | one strong word | Sixteen copies, each smaller and shifted by the pointer. |
| 1357 | Reads along | `#frame` | a short manifesto | Four corners move to the box of the next words; the rest is softly blurred, not hidden. |
| 1358 | Ribbon | `#ribbon` | bakery, fair, shop opening | Letters on a helix, sorted by depth, two bands half a turn apart. |
| 1359 | About us, as a crossword | `#cross` | team and values | Clues are buttons, the answer turns over tile by tile. |
| 1360 | Cut-out letters | `#cut` | posters, zines, second-hand | A random font, paper and edge for each letter, never the same twice in a row. |

## Ten ways through pictures

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1361 | Streaks at the edge | `#streaks` | portfolio, shop row | Where a round picture meets the margin, the last column of pixels is stretched to the edge. |
| 1362 | Torn off | `#torn` | before and after, two chapters | One jagged line moved by scroll, a second one a little lower for the white paper. |
| 1363 | A year on a dial | `#year` | seasons, calendars, harvest | Pictures sit on a large circle; one step is a month. |
| 1364 | Into the fog | `#fog` | change of place or mood | Lower the picture resolution, take the colour out, add soft puffs, switch pictures when nothing is visible. |
| 1365 | Horizon | `#horizon` | from a dark section to a light one | A very large circle rises; the light wipes down over it until the next section is reached. |
| 1366 | Numbers in a pill | `#pill` | three to five facts | A sticky stage; every digit rolls on its own. The sentence below carries the meaning. |
| 1367 | A wheel of titles | `#titles` | a list of projects | Titles turn on a circle outside the screen, the picture opens like a blind. |
| 1368 | The clothes rail | `#rail` | fashion, prints, posters | An ellipse seen from the side; pieces swing with the speed and are drawn from back to front. |
| 1369 | Cards that hold hands | `#stick` | price plans, bundles | Two Bézier curves between cards; the neck gets thinner and breaks at a distance. |
| 1370 | The contact sheet | `#sheet` | photographers, proofing | A wax-pencil circle drawn with a dash. Chosen pictures get their colour back. |

## Rules

1. **The words exist as text** next to every drawn word, once, for readers and search engines.
2. One of these per page, for the one word that matters.
3. Movement that starts by itself stops off screen, with Pause and with reduced motion.
4. Pinned scenes stay under three screens of scrolling; a caption on a picture gets its own ground, because the picture changes behind it.
5. The pictures are drawn in code to keep the file small. With photos, load them in the size shown and give each a description.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, every button and slider with mouse, touch simulation and reduced motion, the main answers of the page, and the canvases that take arrow keys. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
