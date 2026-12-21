# Product stages: shop scenes for any shop's own products

A stage is the first screen of a shop, a category or one product, where **choosing the product is the animation**. This
module has four tested stages to copy and fourteen more to build. Every stage takes its content from one data block, so
the same file sells clothes, juice, lamps or tools.

All code, drawings and wording are ours. The patterns were studied on public galleries on 2026-12-17; nothing was copied
from them.

## Ready code: open, copy, change the data

| File | Stage | Best for | You give it |
|---|---|---|---|
| `references/product-stages/demos/outfit-ring.html` | **Outfit ring**: whole looks stand on a turning ring. The front one carries numbered pins; the panel beside it sells each piece or the full look | clothes, shoes, uniforms, work gear, furniture sets, anything sold as a set | looks with their pieces, prices, sizes, pin positions |
| `references/product-stages/demos/colour-flood.html` | **Colour flood**: one product, one colour, one huge word. The next flavour floods the screen from the side it comes from | drinks, cosmetics, candles, sweets, paint, one product in 3 to 6 variants | word, colour, short text, price, pack photo |
| `references/product-stages/demos/rail-and-builder.html` (top) | **Rail**: pieces hang sideways; the chosen one turns to face you and swings | clothes, bags, towels, rugs, fabric samples | name, price, photo or colour |
| `references/product-stages/demos/rail-and-builder.html` (below) | **Builder**: every choice fills its own part of the drawing and the price follows | bowls, pizza, gift boxes, flowers, bouquets, kitchens, sets with options | parts, their share, options with price |

Run in Chrome at 1280 and 390 px and with reduced motion: no errors, no sideways overflow. Also run: arrows, drag and
arrow keys on the ring, "add the full look" with and without sizes, two fast presses on the flood, the builder with a
missing choice. Other browsers, a real cart and a screen reader were **not** tried.

### From demo to a real shop

1. **Fill the data block from the catalogue**, never by hand: name, price, sizes and stock come from the shop's API or CMS.
   Keep `sold out` visible and disabled; do not hide it.
2. **Photos.** One cut-out per item (transparent AVIF or WebP), the same light, camera height and scale in all. For looks:
   the whole person, 3:7, feet on the same line, about 900 px high. Set `img` and the drawing disappears.
   Budget: first item under 120 KB, the rest load after the page is usable.
3. **Pins are percentages of the photo**, so they stay right at every size. Check them once per photo.
4. **Colour.** In the flood give only the background: the code measures contrast and picks white or dark text (4.5:1 or
   more). Do not override it by eye.
5. **The server decides the price.** The page shows the bundle saving; the cart API works it out again and the answer wins.
   Show the old price only when it was really charged.
6. **Every product also has its own normal page and link.** The stage is a way in, not the only way: search engines, shared
   links and people in a hurry use the list.

### Rules built into the code, keep them

- The slides move on by themselves only until the visitor touches anything. Then they stop for good. There is a pause button.
- "Add the full look" never guesses a size. It opens the first piece that needs one and says which are missing.
- Movement has one owner: one number (`pos`) drives the ring. A fast second press joins the same movement.
- What is off screen, or in a hidden tab, does not run.
- Vertical swipes scroll the page (`touch-action: pan-y`); only sideways ones turn the stage.
- Buttons, tabs and arrow keys do everything the drag does. Changes are announced only when the visitor caused them.
- Reduced motion: no autoplay, no spring, no floating. The choice and the colour still change, at once.

## Fourteen more stages

UNTESTED: described from the idea, build and test before use. "Phone" says what changes on a small screen.

| # | Stage | What the visitor sees | Build | Phone | Not for |
|---|---|---|---|---|---|
| S1 | **Mix and match** | top, bottom and shoes are three strips; each slides alone and the figure in the middle is dressed by the three centres | three `scroll-snap` rows over one figure, same scale and waist line in all photos | strips stay, figure 60 % of the height | photos with different poses |
| S2 | **Shelf** | products stand on a shop shelf; the chosen one steps forward, the others dim, its label turns to the visitor | one photo per item, `translateZ` + scale, shared shadow under all | two rows, swipe | more than about 12 items |
| S3 | **Fridge** | two doors open on load; the drinks inside are the menu | two panels with `rotateY`, the list is real links behind them | one door | anything not sold cold |
| S4 | **Vending machine** | press a code, the item drops in the tray, the tray is the basket | grid of buttons, FLIP from the cell to the tray, 500 ms, one bounce | grid of 2 | expensive or serious products |
| S5 | **Sphere to grid** | all products float as a globe, then lay out flat as a normal catalogue | positions on a Fibonacci sphere, interpolate to the grid; at the end switch to real HTML cards | start at the grid | under 20 products |
| S6 | **Columns of colour** | one tall column per colour; the chosen one widens until it fills the page | `flex-grow` or `clip-path`, text only in the open column | rows instead of columns | more than 6 colours |
| S7 | **Queue of models** | people stand in line; the front one walks off and the next steps up | one strip, shift by one place, front one larger and sharp | front one + half of the next | where each needs reading time |
| S8 | **Product in parts** | the product opens into layers, each with a line and one sentence, then closes | image sequence or separate cut-out layers on one scroll number | fewer parts, text under the picture | parts you cannot name or prove |
| S9 | **Drawing becomes product** | a line drawing fills in and becomes the photo | two exact overlays, mask wipe along the drawing | same | drawing and photo that do not match to the pixel |
| S10 | **Switch the light** | a row of lamps; each lights with a press and the page takes its warmth | two photos per lamp (off, on), crossfade, page background from a token | swipe, one lamp at a time | false brightness or colour: use real photos |
| S11 | **Opening of the pack** | wrapper, lid, product: three moments on scroll | 3 to 5 stills with masks, or a scrubbed film; last frame = the product photo | shorter, no pin | pages people return to daily |
| S12 | **Word behind, product in front** | the name runs behind the product and shifts with the pointer | two layers, 8 to 16 px of travel | no pointer: still | names over 8 letters |
| S13 | **Goods on ropes** | products hang and swing a little when the page moves | `rotate` around the knot, angle from scroll speed, damped | half the angle | heavy or precious things |
| S14 | **Try it in your place** | the visitor's own wall, table or face with the product on it | photo upload or camera, kept on the device; see #251 in `references/design-terms/effects-catalogue-iv.md` | camera first | promising an exact size or colour |

## Choosing

1. **Is it sold alone, in variants or as a set?** Alone: S8, S11, S12. Variants: colour flood, S6, S10. Set: outfit ring,
   builder, S1.
2. **How many items?** 3 to 6: one at a time, full screen. 7 to 20: rail, shelf, queue. More: S5 or a plain grid with good
   filters, which beats every stage for someone who knows what they want.
3. **One stage per shop**, on the home page or the campaign page. Category and checkout pages stay plain and fast.
4. **The price and the main button are visible without waiting for a movement.** Test: freeze the first frame. Can it be
   bought from there?
5. Check the speed on a mid-range phone with real photos before showing it: LCP under 2.5 s, no layout shift.

## A whole shop, worked through

`references/product-stages/editorial-boutique-shop.md` is a complete, shipped e-shop written down as a recipe: a
small premium boutique (handmade candles and home fragrance) in a calm "journal" style. Case, direction, light and
dark tokens, fonts with the Greek fallback, navigation, page set, product and checkout patterns, images, motion,
forms, trust and a delivery checklist. Read it when the job is a whole small shop, not one first screen.

## Related

`site-style-director` (which look) · `design-terms` (palettes, buttons, #648 receipt for the order summary) ·
`hero-and-scroll-scenes` (pinned scenes) · `ux-laws` (number of choices) · `react-three-fiber` (a real 3D product) ·
`frontend-a11y` (the floor for a carousel).
