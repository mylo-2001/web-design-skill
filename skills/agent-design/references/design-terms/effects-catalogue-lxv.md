# Effects catalogue LXV (#1450–#1459): ten lessons at a sailing school

Ready code: `references/design-terms/demos/sailing-school-ten.html` (one file, no library, no network). The starting points were kinds of charts and maps seen in the example gallery of Apache ECharts (its 329 examples were looked at as pictures); subject, drawing, texts and code are ours. School, prices, votes, sea and planet are invented.

## Ten lessons at a sailing school

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1450 | A wind you can turn | `#wind` | weather, sailing, ventilation, any invisible flow | Streaks follow a flow that bends around each island (uniform flow plus a dipole). They are drawn on their own canvas that fades a little every frame. A slider and a drag turn it; the boat and one sentence say what it means. |
| 1451 | Seat plan with "sit us together" | `#seats` | boat, theatre, cinema, bus, restaurant | Seats are real buttons over a drawing. The button tries every free set of places and keeps the one with the smallest sum of distances. Taken places are outlined and disabled, not only paler. |
| 1452 | Chart above, cut below | `#chart` | sea, mountain, garden, pipes, soil | One height function draws both: the map with its contour lines and the section under the line you move. The two can therefore never disagree. |
| 1453 | A knot that ties itself | `#knot` | instructions, craft, assembly | A knot is a closed curve in space. Cut it at an outer point, lead the ends away, draw the pieces from back to front with a dark edge: the over and under come out by themselves. The slider is the time. |
| 1454 | Your name in signal flags | `#flags` | sailing club, invitation, name badge, children | All 26 letter flags of the international code, painted once and waved in thin strips. Greek letters are written the way they sound. |
| 1455 | A year as a spiral that unrolls | `#year` | climate, seasons, sales over a year | Each day has two places, on the turn and on the straight line, and one spring moves between them. Rolled up it shows that December meets January, unrolled it can be compared. |
| 1456 | Votes that change their shape | `#vote` | election, survey, team, budget | Every dot keeps its voter. Half circle for majority, ring for shares, rows for counting. The sentence changes with the shape. |
| 1457 | Circles inside circles | `#hold` | stock, categories, budget, ingredients | Circles are pushed apart until none overlap. A press moves the camera into one group; the same groups are buttons and the content is a sentence. |
| 1458 | A planet with lines of equal warmth | `#warm` | climate, travel, reach, coverage | A shader on a sphere: lines from the slope of the field, so they stay equally thin. The slider moves the limit, the lit area follows, and the share is counted on 6,000 evenly spread points. |
| 1459 | A picture made of bars | `#bars` | portfolio, data story, headline picture | 36 by 40 pixels, each a bar as tall as it is bright, sorted from back to front on a plain canvas. From above it is the picture. |

## Rules

1. A chart becomes memorable when it is **the thing itself**: the seat plan is the boat, the scale is the sea.
2. Every scene ends in one sentence that says what the picture means now. That sentence is the accessible version.
3. Two views of one thing must come from one function or one list, never from two drawings.
4. Changing the shape of a chart is worth it only if each point keeps its identity on the way.
5. A knot, a flag code or a depth is a fact someone may rely on. Check it against a real source before real use; the chart here is invented and the knot steps are a sketch, not training.
6. Nothing here needs a chart library. With thousands of points, zoom and many chart types in one product, use one (`design-sources`, `libraries.md`).

Related: charts that answer back (#1329), walking-time map (#1449), topics for ordinary charts in `parts-handbook.md`.

## Checked and not checked

Checked on 2027-01-01 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; every button, slider and field, and drags on wind, chart and planet. All ten ran at 60 frames a second on the computer they were made on. No script errors.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
