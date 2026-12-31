# Effects catalogue XLIX (#1220–#1245): sixteen ways to wait and ten details of touch

Ready code: `references/design-terms/demos/waiting-sixteen.html` and `references/design-terms/demos/touch-details-ten.html` (one file each, no library, no network; fonts: `OFL-fonts.txt`).

## Sixteen ways to wait

**Choose by what the wait is, not by looks.** Known end: show the number. Known shape: skeleton. Answer to a press: in the button. Nothing under 300 ms at all. One family per product.

| # | Wait | Address | Use it when | How |
|---|---|---|---|---|
| 1220 | Comet ring | `#comet` | Unknown wait, one or two seconds. Beside the thing that waits. | one ring with a conic gradient, masked to a thin line; 1.15 s a turn, steady |
| 1221 | Elastic dots | `#elastic` | Someone is writing back. Three dots, one that stretches. | the bar grows over two dots, then lets go of the first; one easing for both ends |
| 1222 | Liquid fill | `#liquid` | Real progress with a known end. The level is the number. | a wave path twice as wide as the glass slides sideways; `translateY` is the real percentage |
| 1223 | Odometer | `#odometer` | A count that is still growing: rows read, files sent. | one column of digits per place, moved by `translateY`; .7 s with a slight overshoot |
| 1224 | Skeleton sweep | `#skeleton` | You know the shape of what will arrive. One light crosses all of it. | one gradient sized to the whole block, so a single light crosses all shapes |
| 1225 | Halftone blob | `#halftone` | A picture or sound is being made. Calm, no promise of time. | dots on a turned grid, radius from a slow noise; canvas |
| 1226 | Tilted orbit | `#orbit` | Two sides talk to each other: sync, pairing, search. | a circle turned in 3D with `preserve-3d`; the two balls stay upright |
| 1227 | Pulse bars | `#bars` | It is listening or playing. Only next to sound. | `scaleY` with a negative delay per bar, so it starts in the middle of the movement |
| 1228 | Check morph | `#check` | The ring that waits becomes the ring that says done. | `stroke-dashoffset`: the ring closes, then the tick is drawn |
| 1229 | Button morph | `#button` | The answer comes where the finger was. Press it. | width goes to a circle, the ring turns, then the tick |
| 1230 | Hourglass flip | `#hourglass` | A slow job you may leave: export, long upload. | sand is two moving shapes behind a clip; the turn comes once, at the end |
| 1231 | Infinity trace | `#infinity` | Something that keeps running: watching, live, always on. | a dash of 28 on a path with `pathLength` 100 |
| 1232 | Card shuffle | `#shuffle` | Choosing from many: matches, ideas, results. | three cards with one keyframe and a shifted delay |
| 1233 | Grid ripple | `#grid` | Many small parts work at once: a map, a batch, a scan. | delay = distance from the centre × 130 ms |
| 1234 | Thinking text | `#thinking` | An assistant works. Say the real step, not “loading”. | a light across the letters; the words are the real step |
| 1235 | Newton’s cradle | `#newton` | A steady handover between two ends. Good for a playful brand. | only the outer balls move; ease-out going up, ease-in coming down |

Always: a text for screen readers (`role="status"`), a way to pause anything that runs longer than five seconds, a still state for reduced motion that still says "waiting", and a stop when the thing is off screen. After ten seconds say what is happening or offer a way out.

## Ten details of touch

Movements people know from their phone, rebuilt for the web in our own code and shapes. They are ideas, not a copy of a system: use your own icons and colours.

| # | Detail | Address | What it is | How |
|---|---|---|---|---|
| 1236 | Pill split | `#pill` | one button opens into its choices from its own place | the first button becomes **Close**, the others slide out from behind it; Escape closes and the focus returns |
| 1237 | Dock wave | `#dock` | neighbours grow with distance from the pointer | size = 1 + .75 · e^(-(d / 1.15 widths)²); the row is pushed apart by the same amount, so nothing overlaps; works with keyboard focus |
| 1238 | Header shake | `#shake` | a wrong code shakes its head | short and sideways, once, together with the words "Wrong code"; never the shake alone |
| 1239 | Step back | `#step` | the page sinks behind the sheet | scale and rounded corners on the page, `inert` while the sheet is open, focus goes in and comes back |
| 1240 | Card tuck | `#tuck` | messages slide under the newest one | each card gets its own `--i` for its place; a button with `aria-expanded` |
| 1241 | Glass lens | `#lens` | a reading glass over small print | a second copy of the text at 1.75, cut by `clip-path: circle()`, `aria-hidden`; arrow keys move it |
| 1242 | Jiggle | `#jiggle` | loose things can be moved or removed | starts from an **Edit** button as well as a long press; the gap closes with FLIP in 420 ms; Undo |
| 1243 | Wheel picker | `#wheel` | spin, let go, it lands on a value | a real list with `scroll-snap`; `rotateX` and opacity come from the scroll place; a `listbox` with arrow keys |
| 1244 | Ripple | `#ripple` | the picture takes the touch like water | up to four rings; each pixel is moved along the ring by a sine that fades with time; the loop stops when the last ring is gone |
| 1245 | Dust | `#dust` | gone for good looks different from closed | the card is cut into grains on a canvas that leave from one side; focus goes to **Undo** |

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320 to 1920, mouse, keyboard, reduced motion. Escape, arrow keys and Undo were tried on the parts that have them.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
