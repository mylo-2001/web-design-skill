# Effects catalogue XV (#685–#699): eleven button hovers, edges, ribbons and living demos

From seven public sites (a software company, an animation studio, a bakery, a food grower,
a housing development, a coffee brand, an open-source design tool). Only patterns these catalogues did not hold are
numbered, described as general ideas. **All code and wording is ours**; nothing was copied from a site.

The eleven buttons and #685–#692 were run in Chrome at 1280 and 390 px and with reduced motion: no errors, no sideways
overflow. Other browsers were not tried. #693–#699 are UNTESTED. **ERP** = also right for business software.

**Ready code, open and copy:** `references/design-terms/demos/button-hovers.html` (the eleven buttons) ·
`references/design-terms/demos/effects-xv.html` (#685–#692, one block per number).

## Contents
- A. Eleven button hovers
- B. Edges and shapes (#685, #686)
- C. Ribbons and choices (#687, #688)
- D. Navigation, demos, links (#689–#692)
- E. Short entries (#693–#699)
- Seen again, already here

## A. Eleven button hovers

They all share one base button; each class works alone with it. Choose **one** per site, for the main action, and keep the
rest plain: eleven different hovers on one page look like a sample sheet.

| Button | Class | What happens | Good for |
|---|---|---|---|
| Stretch arrow (older version of #523; the real one is a liquid bubble, see catalogue IX) | `liquid-arrow` | the shaft stretches, the head leads, small overshoot | "see the work" |
| Fast forward (#524) | `fast-forward` | the arrow runs out and a second one runs in | next project, skip |
| Arrow shift (#397) | `arrow-shift` | the arrow leaves on the left, arrives on the right, the label makes room | booking, contact |
| Bouncy | `bouncy` | squash, stretch, settle in 480 ms, once | add to basket, playful brands |
| Side swap (#525) | `side-swap` | label and icon change places | download, share |
| Pixel dissolve | `pixel` | square cells switch on in a mixed order until the colour has changed | games, retro, tech |
| Rollover (#394) | `rollover` | the letters roll up one after another, the same word follows | menus, studios |
| Viewfinder (#526) | `viewfinder` | four corners close in | photography, portfolio |
| Dock (#436) | `dock` | the icon under the pointer grows and its neighbours a little less | a few tools (**ERP**: no, the targets move) |
| Liquid glass (#344) | `glass` | clear glass with a bright rim, light follows the pointer | one button over a photo or film |
| Arrow reveal (#395) | `arrow-reveal` | a dot grows into the arrow's own circle | the one main call |

Rules that are already in the code:
- Movement runs only with a real pointer (`hover: hover`) and when the visitor has not asked for less motion. Nothing waits for a hover to be understood: on touch the revealed arrow is simply there.
- Every button has a visible focus ring. Colour and corner changes also show on keyboard focus.
- The button's own box never changes size, so the text beside it does not jump (the dock is the exception: give it room).
- Rollover: the letters are `aria-hidden` and the button carries the whole word as its name. Greek works, also with accents. For Arabic or other joined scripts leave it out.
- Side swap measures its label, so it fits any language. Pixel dissolve and the dock need JavaScript; without it they are plain buttons.
- Liquid glass: text contrast must hold over the **brightest** part of the photo. Solid when the visitor asks for less transparency.
- A hover shows that something can be pressed. It is never the only sign: label, shape and place say it first.

## B. Edges and shapes

**685. One stepped shape everywhere**:
- Looks like: the brand's stepped shape cuts the hero photo, the top of a section and the icons. At load the stairs run open and show the photo.
- Build: `clip-path: polygon()` with two variables, step height `--s` and step width `--w`. For the opening, animate from a polygon with the **same number of points**, all at the right edge, 900 ms. Phone: `--s` 20 px instead of 44.
- Rule: take the shape from the logo or the trade (steps, roof, wave, gear), one for the whole site. Add the height of the cut to the section's top padding. No shadow on the cut element: `clip-path` removes it.

**686. Awning edge**:
- Looks like: a striped shop awning with round scallops hangs at the top of the page or closes a section.
- Build: no image. `repeating-linear-gradient` for the stripes and `mask` with two layers: a flat part on top and a `radial-gradient` repeated along the bottom. One radius `--r` drives both; a stripe is exactly `2 * --r` wide, so every scallop has one colour.
- Rule: bakery, café, kiosk, ice cream. One awning per page. It is decoration: no text on it.

## C. Ribbons and choices

**687. Crossed ribbons**:
- Looks like: two bands with running words cross at a small angle and run in opposite directions.
- Build: both bands in the same grid cell, `rotate: -5deg` and `4deg`, 110vw wide, parent `overflow: clip`. The words are repeated an even number of times and the strip moves by exactly half its width (`translateX(-50%)`), so there is no jump. 20 to 30 s a turn.
- Rule: a pause button, because it moves for more than 5 seconds. One copy is read aloud, the others are `aria-hidden`. Nothing important only here: part of the text is always covered. One per page.

**688. Two doors with an ink shape**:
- Looks like: the first screen asks one question with two large words ("Villas", "Homes"). The side you point at opens its photo inside a rough ink stain.
- Build: two real links side by side. The photo is a `::before` with an SVG `mask` (an ellipse roughened by `feTurbulence` and `feDisplacementMap`), `mask-size: 0% → 100%` in 700 ms. The stain is fixed, so it opens the same way each time. Phone: one above the other, the one in the middle of the screen is open.
- Rule: only when the visitor really is one of two kinds. Give a way to change later and a link past the question; search engines and shared links go straight to the inner page. The word must be readable open and closed.

## D. Navigation, demos, links

**689. Floating pieces that know the ground** (**ERP**, the build for #182):
- Looks like: logo and menu are two small floating plates; over a dark section they become dark, over a light one light.
- Build: `data-ground="light|dark"` on **every** section and one `IntersectionObserver` whose `rootMargin` leaves a 2 px line at the middle of the menu. The section on that line decides. Set it again on resize. 220 ms on colour only.
- Rule: mark every gap too, otherwise the plate keeps the last colour. The plates have their own background, so the text is readable even in the moment of change. Better than `mix-blend-mode: difference` when the brand colours must stay true.

**690. The product shows its own work** (**ERP**):
- Looks like: the hero's product window plays a short real case: the alarm arrives, the connected orders appear, the cause is found, the repair is booked.
- Build: real HTML, not a video: an ordered list whose rows appear every 900 ms, started once when half of it is in view, with "Play again". 4 to 6 steps, under 8 seconds, and it ends on the result. Reduced motion: everything is there at once.
- Rule: the room is kept from the start, so nothing jumps. Only things the product really does, with sample data that is marked as such. No fake cursor, no numbers made up to impress.

**691. Hero in chapters**:
- Looks like: three short films behind the headline; three named tabs below with a line that fills, as in picture stories.
- Build: one clock in `requestAnimationFrame` that counts only while the hero is in view and not paused (add at most 50 ms per frame, so a hidden tab does not jump ahead). At the end of the time the next chapter comes. A press on a tab goes there. Line = `transform: scaleX()`.
- Rule: a pause button that stays paused. Load only the first film, the next one when its turn comes near. The headline stays the same, or each chapter has its own text in the page. Reduced motion: still pictures, changed by hand.

**692. Pen line that is drawn again**:
- Looks like: a hand-drawn line under a link is always there and is drawn again when you point at it.
- Build: SVG path with `pathLength="1"`, `stroke-dasharray: 1`, and a 600 ms animation of `stroke-dashoffset` from 1 to 0 on hover and focus.
- Rule: differs from the squiggle in `effects-catalogue-ix.md`: the line is visible at rest, so the link is known as a link also on a phone. For single links, not for every link in a text.

## E. Short entries (UNTESTED)

| # | Pattern | What happens | Rule |
|---|---|---|---|
| 693 | Soft photo as the mat | A blurred photo or gradient lies like a mat behind a screenshot of the product | blur the file beforehand, not with CSS; the screenshot keeps a solid ground |
| 694 | Name as a sticker | Each team member's name is drawn as their own small sticker on the photo | real text beside it or as `alt`; photos with consent |
| 695 | From the street to the hill | While you scroll, the aerial film moves away from one house to the whole place, then the pins appear | pins are buttons with names; on a phone three still pictures instead of the film; see #160, #161 |
| 696 | The button knows the computer (**ERP**) | The download button says "for Mac" or "for Windows" | the other versions stay one click away; when unsure show all, never a wrong guess |
| 697 | Shortcuts on the film | A small group of tiles floats on the hero film: nearest shop, new product, careers | 3 or 4, each a real destination; on a phone below the film |
| 698 | The history as an archive | Old photos and objects lie scattered; one press brings one forward with year and story | the same in order as a plain list for keyboard and screen readers; rights to the photos |
| 699 | Last card asks for all | A row of cards ends with a card of the same size: "All services and prices" | also a link at the top of the row, for those who do not reach the end |

## Seen again, already here
Heading that forms out of dots #258 · letters that gain weight near the pointer #550 · image trail behind a headline #224 ·
framed cards that fall from a stack #607 and `effects-catalogue-viii.md` · fanned cards #289, #403 · cards on an arc #291 ·
label at the pointer #472 · steps that light up as you read #606–#612 ·
accordion whose picture changes shape #678 · section that slides away from the footer `footers.md` · logo with percent #455 ·
number shown in dots #669 · menu that follows the ground #182.
