# Effects catalogue XVI (#700–#731): pictures that rebuild, doors, focus, camera moves and new scenes

Added 2026-12-17 after looking through three public galleries of web designs, animated components and motion graphics, and
a library of film techniques. Only patterns these catalogues did not hold are numbered, described as general ideas.
**All code, drawings and wording are ours**; nothing was copied from a site.

#700–#709 were run in Chrome at 1280 and 390 px and with reduced motion: no errors, no sideways overflow. Other browsers
were not tried. #710–#731 are UNTESTED. **ERP** = also right for business software.

**Ready code, open and copy:** `references/design-terms/demos/effects-xvi.html` (one block per number).
Shop scenes from the same search have their own module: `references/product-stages/guide.md`. Films made of code:
`references/code-motion/guide.md`.

## Contents
- A. Pictures and rooms (#700–#706)
- B. Waiting, playing, opening (#707–#709)
- C. Camera moves that work on a page (#710–#719)
- D. Scenes (#720–#731)
- Seen again, already here

## A. Pictures and rooms

**700. Picture rebuilt from tiles**:
- Looks like: the next photo arrives as small squares that grow from the place that was pressed.
- Build: a 12 × 6 grid; each cell has the new photo as background at its own position. Delay = distance from the press × 45 ms. When the last one lands, remove the grid and show one whole picture, otherwise hairlines stay between the squares on some screens.
- Rule: product colours, projects, rooms. Up to about 80 tiles. Not on every swipe of a long gallery: it takes a second.

**701. The house through the day**:
- Looks like: a slider moves the sun over a house. After dusk the windows light up one by one.
- Build: one drawing or 3 to 4 photos from the same tripod. One number (the hour) sets sky, walls and how many windows are lit. With photos, crossfade the two nearest. Extends #553, where the season changes.
- Rule: homes, hotels, lighting, blinds, solar. A real `input type="range"` that says the time and how many windows are lit. Photos must be of the real place at that hour.

**702. Cupboard footer**:
- Looks like: the page ends at two cupboard doors. They open and the shelves hold the links.
- Build: the links are normal HTML; two decorative panels on top with `rotateY` ±112° and `pointer-events: none`, opened once by an observer and by keyboard focus.
- Rule: kitchens, furniture, carpenters, delicatessens. The doors open by themselves: never ask for a click to reach the phone number. Reduced motion: no doors.

**703. Look through, then walk in**:
- Looks like: a round window in a wall shows a small piece of the next scene. Scrolling brings it closer until you are in it.
- Build: sticky stage in a 260vh section, the next scene above with `clip-path: circle()`, the wall scaled 1 → 6 from the same centre. Both use one progress number, so the frame and the opening stay together.
- Rule: the opening belongs to the trade: porthole, keyhole, lens, oven door, arch. One per site. Reduced motion: the next scene simply follows.

**704. Kaleidoscope**:
- Looks like: one small moving picture mirrored into a turning rosette.
- Build: draw shapes in a thin wedge on a hidden canvas, then stamp it 24 times, every second one mirrored. Overlap the wedges by about 0.01 rad against hairlines. The source may be a product photo.
- Rule: perfume, textiles, music, tiles, sweets. Slow. As a picture or a section divider, never behind text.

**705. Toy town**:
- Looks like: a real place from above looks like a model on a table.
- Build: two layers with `backdrop-filter: blur(7px)` masked to the top and bottom, plus `saturate(1.35)`. The photo must be taken from above at about 45°.
- Rule: estates, sites, campuses, events, city guides. The thing being sold stays in the sharp band. Not for evidence photos: it changes how big things look.

**706. Focus moves**:
- Looks like: two things in one picture, one near and one far. The sharp one is the one being talked about.
- Build: two layers, `filter: blur(11px)` on the one that is not active, 700 ms, a scale of 3 % on the far one. Buttons or the scroll decide.
- Rule: two related facts only (key and house, part and machine). The words change with the focus. Blur on a large area is heavy: keep both layers to one screen.

## B. Waiting, playing, opening

**707. A count that says what it is doing** (**ERP**):
- Looks like: a large number climbs and one short sentence says the real step: "Measuring the rooms".
- Build: a list of `[sentence, promise]`. Each finished step moves the goal; the shown number follows softly, never goes back and reaches 100 only when the work is done.
- Rule: only for a wait that exists and lasts over a second. Never a fake count before a page that is ready. The sentence is announced, the number is not.

**708. A word becomes a garden**:
- Looks like: the visitor types a name and each letter grows its own flower.
- Build: the letter's code sets height, petals, size and colour, so the same word always gives the same picture. SVG paths draw with `stroke-dashoffset`, then the flower opens. Works with Greek.
- Rule: florists, gifts, baby names, weddings, a brand's own "make yours" page. Offer to save it. Change the plant for the trade: buildings, notes, stars.

**709. The frame opens**:
- Looks like: a film starts as a narrow strip in the dark and widens to the full screen.
- Build: sticky stage, `clip-path: inset()` from 40 % / 8 % to 0 on one scroll number. The media never changes size, so nothing jumps.
- Rule: one picture worth the whole screen. The title stays readable in the strip and in full.

## C. Camera moves that work on a page

Film grammar, kept only where a web page gains from it. One per page.

| # | Name | What happens | Build | Use it for |
|---|---|---|---|---|
| 710 | **The product stays, the world changes** | the item is fixed at the centre, the place behind it changes with each step | sticky product, backgrounds as sections behind it, same light direction | one bag, shoe or bottle in four situations |
| 711 | **Turntable** | the thing turns on a plate at constant speed; a drag takes over, then it goes on | 24 to 36 stills or a 3D model, one frame number | shoes, ceramics, cakes. Give left and right buttons |
| 712 | **Whip to the next** | a very fast sideways sweep with streaks, then rest | both panels move one width in 260 ms with `blur` 0 → 14 px → 0, sideways only (SVG `feGaussianBlur` with `stdDeviation="14 0"`) | project to project. No fades. Off in reduced motion |
| 713 | **Trail that catches up** | 4 to 6 pale copies follow a moving figure and join it when it stops | the same element at `t - 60 ms`, `t - 120 ms`…, opacity 40 % down to 8 % | dance, sport, a word that moves once |
| 714 | **The background pulls away** | the subject keeps its size while the place behind stretches | scale the background 1 → 1.35 while the subject layer stays, centre on the subject | one moment of surprise; a price, a date |
| 715 | **Pixels drag along** | the old picture melts in the direction of the movement and the new one comes out of it | fragment shader with a feedback buffer and a flow map; fall back to a cut | music, fashion, night. Public pages only |
| 716 | **Wrong size** | a tiny person works on a huge product, or the reverse | one composed photo; small parts may move | cleaning, repair, food, toys. One look at the shadow decides if it is believable |
| 717 | **Place inside a profile** | a landscape or work scene lives inside the outline of a person or product | `mask` with the silhouette, slow drift inside | founder story, travel, craft |
| 718 | **Two eyes** | 2 to 4 photos from slightly different places loop and the scene gets depth | `steps()` over the frames, 90 ms each, forward and back, aligned on the subject | portraits, dishes. Plays on hover or once; a constant shake is tiring |
| 719 | **Held frames** | the movement runs in jumps of 8 to 12 pictures a second | `steps(n)` on purpose | hand-made, craft, retro. Not for interface feedback |

## D. Scenes

| # | Scene | Idea | Watch out |
|---|---|---|---|
| 720 | **The queue, live** | figures wait in line; the sign says how many are before you and for how long | real numbers from the booking system, with the time of the last update. No figures if the system is down |
| 721 | **Signs on the street** | the menu is the shop signs of a street at night; the one under the pointer lights up | a normal list for keyboard and phone, same order |
| 722 | **Map that stands up** | a folded map opens on a table and the places rise from it as small models | 5 to 8 places, each a link; a plain list under it |
| 723 | **Crane builds the number** | containers, bricks or floors are stacked until they reach the true figure | one block = one stated unit; write it |
| 724 | **Beam that converts** | a line of light passes over a drawing and leaves the finished thing, code or plan behind it | both sides must be the same object at the same scale |
| 725 | **The light sets the page** | the colour of the light on the portrait becomes the page's background, and changes with the next person | take the colour from the photo once, at build time, and check contrast |
| 726 | **Neighbours at the edges** | the current item fills the middle; the previous and next show a slice at the sides and are the buttons | at least 44 px of each visible, with names |
| 727 | **Letter of the page** | each page owns one huge letter or sign that stays behind the text and morphs at the change | decoration: `aria-hidden`, low contrast, no text over busy parts |
| 728 | **Data on the real place** (**ERP**) | the numbers sit on a photo or plan of the room, machine or field they belong to | a table with the same data beside it; no number without its unit and time |
| 729 | **A 404 with a broken road** | the bridge has a gap, the train waits before it, and the sign shows the way back | search and 3 useful links first, the joke second. Answer with status 404 |
| 730 | **Something crosses the footer** | a train, boat or cart passes once over the last line of the page | once, 6 to 10 s, starts when seen, carries no information |
| 731 | **Wall of photos on a curve** | work stands on the inside of a curved wall and slides past as you drag | `rotateY` per column, flat grid on phones, each photo a link |

## Seen again, already here

| Pattern | Where |
|---|---|
| Receipt that prints | #648 |
| Season or time of day changes | #553 |
| Exploded product, before and after, split-flap, shatter | hero effects in the `design-terms` guide |
| Drawing becomes photo, lit dot grid | catalogue II, #142–#206 |
| Image trail, draggable stickers, hand behind glass | #216–#225 |
| Virtual try-on | #251 |
| Cover flow, dock, card with holographic foil, horizontal scroll | #413–#439 |
| Loader with logo and percent, column split | #440–#463 |
| Warp stars, falling digits, games on a 404 | catalogue VIII |
| Damaged film, glitch, CRT, dither, ASCII, halftone | #139, #426 and `references/design-terms/ui-styles.md` |
| Crossed ribbons, hero in chapters, two doors | #687–#691 |
| Ready React parts for text, cursors, backgrounds | `react-bits`: all 237 names checked again on 2026-12-17, none missing |
