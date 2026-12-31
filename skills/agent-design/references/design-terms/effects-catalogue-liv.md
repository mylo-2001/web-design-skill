# Effects catalogue LIV (#1329–#1338, #1381–#1390): ten charts that answer back and ten little tools

Ready code: `references/design-terms/demos/charts-that-answer-ten.html` and `references/design-terms/demos/little-tools-ten.html` (one file each, no library, no network). The ideas come from reading galleries and component libraries (list in `design-sources`, `libraries.md`); names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## Ten charts that answer back

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1329 | Race through the years | `#race` | ranking that changes over time | Draw bars from interpolated values, but move the **rank** with a spring, so bars pass each other. A slider is the real control; play only moves it. |
| 1330 | Boxes, ring, bars | `#shapes` | the same parts seen three ways | Each part keeps its colour and index. Boxes and bars mix x, y, width and height; the ring is drawn from strips so a box can bend into an arc. |
| 1331 | River of time | `#river` | rhythm of several series | One stack, three baselines: centred, zero, or one each. Only the baselines move. |
| 1332 | Who sends to whom | `#trade` | flows between 4 to 8 places | Arc length is the sum of a place, ribbons are Bézier curves through the centre, dots run along them to show the direction. |
| 1333 | A lens over the year | `#lens` | many days in little width | Width of a day grows near the finger and shrinks elsewhere so the sum stays the same. Say the date and value in text. |
| 1334 | Drag the forecast | `#drag` | plans and goals | A month pulls its neighbours with a falling weight. Show the total and the distance to the goal at once. Arrow keys do the same. |
| 1335 | The honest tear | `#torn` | one value far above the rest | Cut the axis with a visible zigzag, write between which values, and offer the true scale with one button. |
| 1336 | One dot, one guest | `#dots` | survey answers, up to about 500 | Give every person a fixed dot. On a new question compute new places and let springs carry them. |
| 1337 | Choose by brushing | `#lines` | choosing one item by many numbers | Parallel axes. A drag on an axis makes a range; lines outside fade. Ready-made choices help people who will not brush. |
| 1338 | The week as a clock | `#clock` | opening hours, busy hours | 24 sectors and 7 rings with one colour scale. A chosen day unfolds into bars on the same circle. |

## Ten little tools

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1381 | Which seat stays in the shade? | `#train` | trains, buses, terraces | Sun direction minus travel direction gives the side. A strip under it shows the whole trip. The numbers here are an example, a real one needs the route and date. |
| 1382 | Moon to sun | `#sleep` | hotel times, shifts, alarms | Two handles on a 24-hour ring in 15-minute steps, and two sliders for keyboard and screen readers. |
| 1383 | The gate has changed | `#pass` | tickets, orders, bookings | Roll only the characters that changed, keep the field marked with the old value beside it until it is confirmed. |
| 1384 | How far is ten minutes? | `#walk` | places near a hotel or flat | Shortest paths over the street graph, not a circle. Streets fill as far as the time reaches; the river needs the bridge. |
| 1385 | What does it cost in hours? | `#hours` | prices, saving, subscriptions | Price divided by pay per hour, drawn as clocks. Keep the money price visible, never shame the buyer. |
| 1386 | Mix your trip | `#desk` | budgets that must add up | When one fader moves, the others are scaled so the sum stays 100. |
| 1387 | Pour for how many? | `#pour` | recipes, dosing, paint | Level is amount divided by cup size. The stream stops when the spring arrives; the number is always written. |
| 1388 | Feel the hill first | `#trail` | walks, runs, bike tours | Colour by slope measured over about 300 m, not point to point. The figure leans with the slope. |
| 1389 | A room in a book | `#book` | furniture, rooms, exhibitions | Flat pieces stand up with one angle: height times sine, depth times cosine. The slider opens the book. |
| 1390 | What the small number does | `#lens` | lessons, cameras, any setting with a trade | Blur size follows the aperture; the seven blades are drawn from the same number, so cause and effect stay together. |

## Rules

1. **The text gives the answer, the picture shows why.** Every chart and tool writes its result in one sentence that is read out.
2. **A slider or button first, dragging second.** The hand on the picture is faster, the control is for everybody.
3. **Never hide a cut axis, an estimate or an invented number.** Label it where it is read.
4. Keep the colour of a thing through every change of shape.
5. One question per tool. If the text needs two sentences to explain the control, make two tools.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, every button and slider with mouse, touch simulation and reduced motion, the main answers of the page, and the canvases that take arrow keys. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
