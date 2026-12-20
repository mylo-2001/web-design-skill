# Effects catalogue XXII (#829–#858): fifteen animated charts and fifteen creative effects

Added 2026-12-21. The second half of the libraries named in catalogue XXI: evilcharts.com and boardui.com for charts and
dashboards, originkit.dev and awesmos.com for creative effects. Only their public names and free previews were looked
at; no paid or signed-in code was opened, and nothing was copied. **Code, drawings and wording here are ours**, no chart
or animation library.

Already here before, and so left out: sparkline, count-up number, bar race, line draw, KPI glow cards (#119), the
animated chart skill (`animated-chart`), tilt cards, magnetic buttons, marquee, image trail, cursor spotlight, liquid
distortion and particle portrait. This catalogue keeps **only what was missing**.

**Ready code, open and copy:**
- `references/design-terms/demos/charts-fifteen.html`: #829–#843, light page, SVG and HTML.
- `references/design-terms/demos/creative-fifteen.html`: #844–#858, dark page, CSS, SVG and canvas. Pictures are drawn by the page.

One tile = its CSS block + its markup + its script block, with the base styles and the helpers (`loop`, `fit`, `pic`).

Run in Chromium at 1440 and 375 px and with reduced motion, and checked for overflow at 320 px: no errors. Each button,
key, drag and field was tried by a script (55 checks for the charts, 65 for the creative page, including solving the
puzzle from its shuffle). Other browsers, real phones and screen readers are UNTESTED.

**Slide, lean in, colour wave.** "Slide the button and the whole page leans in while a wave of colour sweeps across to
take you inside" is the slide to confirm (#130) followed by a page transition. Ready React code for it lives in the
companion skill `liquid-glass` (its slide to confirm and page sweep). Without React: on release, give `body` a
`transform: perspective(1200px) rotateX(2deg) scale(.98)` for 250 ms, and grow a fixed full-screen layer with
`clip-path: circle(0 at <thumb>)` to `circle(150% at <thumb>)` in 600 ms; navigate when it covers the screen. With
reduced motion: a 150 ms fade.

## Which one to choose

| The reader must… | Take |
|---|---|
| read an exact value at any point of a trend | 829 area with crosshair |
| feel that one live number is alive | 830 glowing line, 843 KPI |
| compare parts of a whole over time | 831 stacked bars |
| see who moved up or down in a ranking | 832 bar list, 840 bump chart |
| see the share of each part | 833 donut |
| see progress towards a few goals | 834 activity rings |
| see one load or level against a limit | 835 gauge |
| compare two profiles of six scores | 836 radar |
| see where people drop out of a process | 837 funnel |
| follow where an amount goes | 838 sankey |
| see a habit or activity over months | 839 contribution heatmap |
| tell fact from forecast | 841 actual and forecast |
| choose a time span on a long series | 842 range brush |

| The page should… | Take |
|---|---|
| show many photos as one object to play with | 844 photo globe |
| feel like a book or a printed story | 845 page curl |
| reveal a launch or a gift | 846 zipper reveal |
| show a code or number with ceremony | 847 counter rings |
| move between big photos with a pointer-led transition | 848 circle wipe gallery |
| hide a small playful game in a portfolio | 849 slide puzzle |
| give a headline light and direction | 850 long shadow |
| have a calm living background | 851 wave grid, 852 cursor ring field |
| reveal a photo under the pointer | 853 dot image reveal, 854 droplet lens |
| answer the pointer with physics | 855 light cables, 856 line ripple |
| let the visitor make something and let go of it | 857 dandelion, 858 zen sand |

Every chart: a text label with all its numbers (`role="img"` and `aria-label`, or a table), the entrance only once when
it comes into view, then motion only as an answer. Every creative effect: one per page, it stops off screen and in a
hidden tab, and with reduced motion it shows one still frame.

## Charts and dashboards

**829. Area with crosshair**: the area wipes in from the left; hover or focus and the arrows move a line, a dot and the
value. Build: the area sits in a group revealed by `clip-path: inset()` over 1.2 s; the nearest point by x; the chart is
focusable and Left/Right step one point. Rule: the value label never leaves the box (flip it to the other side near the
edge).

**830. Glowing line**: on a dark tile the line draws itself with a soft glow and the last value pulses slowly. Build:
`pathLength="1"`, `stroke-dasharray:1`, offset from 1 to 0; the glow is two `drop-shadow` filters; the pulse is a ring
scaling to 3× and fading. Rule: one glowing line per screen; the glow must not hide the shape.

**831. Stacked bars**: segments grow up one by one; legend buttons turn a series off and the rest close the gap. Build:
HTML columns, each segment's height a share of the tallest visible stack, grown in turn; the axis numbers follow; legend
buttons with `aria-pressed`. Rule: the last visible series cannot be turned off; faded legend items only while something
is off.

**832. Bar list**: a ranked list; a new period changes bar lengths and rows slide to their new rank. Build: FLIP:
measure the old top, re-order, invert with `translateY`, play to 0 in 500 ms with the Web Animations API; widths animate
at the same time. Rule: ties keep their order; the period buttons are a segmented control.

**833. Donut**: segments sweep round in turn; pointing at a legend item lifts its segment and shows its number in the
middle. Build: circles with `pathLength="100"`, `stroke-dasharray: share 100`, offset by the running sum, 180 ms apart;
the lift is a wider stroke while the others fade. Rule: at most five segments; the middle shows the total when nothing
is chosen.

**834. Activity rings**: three goals as rings that fill one after another with rounded ends. Build: three circles,
`stroke-linecap:round`, a pale full ring under each; 1.4 s each, 250 ms between rings. Rule: a legend with each
percentage in words; past 100 % show the number, do not draw a second lap.

**835. Gauge**: an arc follows the value and a needle springs to it with a small overshoot. Build: half circle with
`pathLength`, needle `rotate(p × 1.8° − 90°)` with an overshooting cubic-bezier; a range input sets it; amber above 65
%, red above 85 %. Rule: the number in words under the arc, e.g. "Server load at 72 % of capacity".

**836. Radar**: six scores as one shape; switching year morphs the shape point by point. Build: six points on axes at
60°, each radius eased from the old value to the new one over 450 ms; four faint rings mark 25 to 100. Rule: same scale
on every axis, labels outside the web.

**837. Funnel**: each step opens from the middle; the share that went on appears between steps. Build: HTML bars
centred, width `40 + 60 × √share` % so small steps stay readable, `scaleX` from 0, 110 ms apart. Rule: print the real
share, not the drawn width.

**838. Sankey**: flows draw from source to result, thick as their numbers; pointing at or focusing a flow keeps it
alone. Build: SVG cubic paths, `stroke-width` = value × scale, draw with `pathLength`; flows are focusable and pointing
at a source keeps its flows. Rule: at most three columns; every flow has a name and number in its label.

**839. Contribution heatmap**: twenty weeks fill in week by week; hover a day for its count. Build: a 7 × 20 CSS grid,
five shades by count, columns appear 28 ms apart; one tooltip element moved to the hovered cell. Rule: a legend from
"less" to "more"; the shades pass contrast against the background.

**840. Bump chart**: team ranks over six weeks; the lines draw in, and choosing a team fades the others. Build: SVG
lines with round ends and a dot per week, rank 1 at the top; team buttons with `aria-pressed`, pressed again to show
all. Rule: at most eight lines; the label lists the final ranks.

**841. Actual and forecast**: what happened is solid; what is expected is hatched with a dashed edge after a "Today"
line. Build: one SVG `pattern` for the hatch, two paths sharing the "today" point. Rule: never the same fill for fact
and forecast; say "forecast" in the label.

**842. Range brush**: a small chart under a big one; drag the window or its ends and the big chart shows only that span.
Build: the window is `role="slider"` with `aria-valuetext`; Left/Right move it, Shift plus arrows resize; the big chart
redraws and rescales on each change. Rule: a minimum window (8 % here) so the big chart never empties.

**843. KPI with sparkline**: the number counts up with ease-out, the change pops in as a pill, the line draws under it.
Build: count over 900 ms with a cubic ease-out and `tabular-nums`; the pill scales from 0.6 with an overshoot; period
buttons count from the shown value to the new one. Rule: the pill carries + or − as text, not only colour.

## Creative effects

**844. Photo globe**: photos sit on a slowly turning sphere; drag to spin it and it keeps the push and slows down.
Build: CSS 3D, 30 cards placed by the golden angle, each `rotateY(lon) rotateX(lat) translateZ(r)`; dragging sets the
speed, which eases back to a slow idle turn; tilt is held within ±60°; arrows turn it. Rule: at most 40 photos.

**845. Page curl**: the corner lifts on hover; a press turns the whole page and shows the next one. Build: a registered
`@property --c` (corner size) grows on hover; a press adds a class that turns the page for 780 ms, then the pictures
swap and it snaps back unseen. Rule: the page is a button (Enter and Space too); with reduced motion the next page
simply replaces it.

**846. Zipper reveal**: pull the tab down (or use the arrow keys) and the two halves part in a V; near the end they open
all the way. Build: `--p` from 0 to 1 drives the two halves' `clip-path`; the tab is `role="slider"`; above 0.94 the
class `open` finishes it. Rule: a "Close it again" button; the content under it is also in the page for readers.

**847. Counter rings**: four rings of digits turn like a combination lock, each at its own pace, until the number sits
under the mark. Build: SVG text placed round four circles; each ring rotates to `-digit × 36°` plus one or two whole
turns, 1.1 s for the outer ring up to 2.15 s for the inner. Rule: the number is also written as text beside it.

**848. Circle wipe gallery**: the next photo grows as a circle from the point you pressed; the buttons grow it from the
middle. Build: the new image on top with `clip-path: circle(0 at x y)` to `circle(150% at x y)`, 750 ms; the old one
removed after. Rule: "n / total" beside the buttons; the index wraps both ways.

**849. Slide puzzle**: a 3 × 3 picture puzzle; press a tile next to the gap or use the arrows; when solved the gaps
close into one picture. Build: tiles placed by `top`/`left` in %, shuffled by 80 legal moves from the solved state so it
is always solvable; "Solved in N moves". Rule: a Shuffle button and a short goal, never a timer.

**850. Long shadow**: a long flat shadow falls away from the pointer, like low sun on a sign. Build: 36 stacked
`text-shadow` steps along the direction opposite to the pointer, darker at the start. Rule: for one short word only;
with reduced motion the shadow stays at 45°.

**851. Wave grid**: a field of dots rolls with a slow wave from the middle; the pointer pushes a bump through it. Build:
canvas, 26 × 18 dots; size, lift and hue from `sin(distance − t)` plus a Gaussian bump at the pointer. Rule: under 1,000
dots; behind text only at low contrast.

**852. Cursor ring field**: small rings turn to face the pointer and swell as it comes near, like iron filings to a
magnet. Build: canvas grid of ellipses, angle `atan2`, size by distance; idle, the target drifts in a slow circle. Rule:
one colour, thin lines.

**853. Dot image reveal**: the photo is drawn as dots; under the pointer the real picture shows through a soft circle.
Build: every 7 px a dot in the picture's colour, sized by its brightness; the circle is the picture drawn through a
radial gradient mask; idle, the circle drifts. Rule: the picture must read as dots too; a bright photo works best.

**854. Droplet lens**: a drop of water slides over a picture and magnifies it, with a bright rim and a coloured edge.
Build: canvas, the picture drawn again inside a circle clip at 1.7× round the drop's centre, a red and a blue ring a
pixel apart in `screen` mode, and a white highlight. Rule: one drop; it follows the pointer with easing, idle it
wanders.

**855. Light cables**: glowing cables hang from the top; push them with the pointer and they swing and settle. Build:
Verlet points (14 per cable, 7 cables), gravity, length constraints solved 6 times per frame, the pointer pushes points
within 36 px; `shadowBlur` for the glow. Rule: under ten cables; reset `shadowBlur` after drawing.

**856. Line ripple**: horizontal lines bend away from the pointer; a press sends a ring of ripples through them. Build:
16 lines of 65 points, offset by a Gaussian at the pointer plus `sin` rings from press points that fade in 2 s; idle, a
ring every few seconds. Rule: thin, light lines; the effect is a background, not the message.

**857. Dandelion**: sweep the pointer over the head or press "Blow": the seeds drift off on the wind and the head grows
back. Build: 70 seeds, each a stalk and a tuft; most let go when the pointer sweeps fast over the head or on Blow, then
drift with wind plus a wobble and fade; once they are gone the head grows back after 1.5 s. Rule: a button does the same
as the gesture.

**858. Zen sand**: drag to rake curves into sand; new lines cut through the straight ones already there. Build: an
offscreen buffer with straight furrows and a stone; dragging first smooths a 40 px band, then draws five parallel dark
and light lines into it; one curve is drawn at the start so the idea is clear. "Smooth the sand" redraws the furrows.
Rule: set `touch-action:none` on the box so a finger rakes instead of scrolling.

