# Effects catalogue LXIII (#1435–#1444): ten things in a small hotel

Ready code: `references/design-terms/demos/small-hotel-ten.html` (one file, no library, no network). The ideas come from looking at component libraries and section galleries (list in `design-sources`, `libraries.md`); names, pictures, texts and code are ours and nothing was copied. The hotel, prices, books and people are invented.

## Ten things in a small hotel

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1435 | Headline on the pool floor | `#pool` | hero of a hotel, spa, swimwear or summer event | WebGL2. A small height grid runs the wave equation on the processor; its slope bends the picture of the letters and draws the light lines. The pointer and a button push the surface. The h1 stays as real text. |
| 1436 | Fogged window | `#fog` | reveal of one picture, greeting, winter offer | A blurred, pale copy of the picture lies over the sharp one and is erased with soft round strokes. Fog returns slowly. Buttons wipe it and breathe on it, so nobody has to draw. |
| 1437 | Lamp with a pull cord | `#lamp` | light and dark theme, day and night offer | The cord is a real button on a spring. Pull it past a point or press it: the room colour, the light cone and the text change together. |
| 1438 | Swinging room key | `#key` | room, plan or size picker | A tag on a string as a pendulum you can push. Choosing a room changes the tag, its colour and the facts beside it, which are a plain list. |
| 1439 | Record player | `#vinyl` | playlist, episodes, a menu with a side A | The arm moves to the ring of the chosen track, then the record starts turning. The list is made of buttons and one line says in words what is playing. |
| 1440 | Spines that turn | `#shelf` | books, magazines, case studies, menus | Thirteen boxes in CSS 3D, each with a spine and a cover. The chosen one turns to show the cover and its neighbours make room. |
| 1441 | Letters as a sundial | `#sun` | opening hours, a programme of the day | One time slider moves the sun. The shadow is the word drawn many times along one direction; its length follows the height of the sun, and word, colour and sentence follow the hour. |
| 1442 | Number from foil balloons | `#foil` | birthday, years in business, sale, countdown | Digits inflated in a shader: distance to the edge gives the height, the height gives the light. Each hangs on a string and can be pulled. The number is also said in text. |
| 1443 | Peeling stickers | `#trunk` | places served, skills, badges | A sticker folds along the line halfway between the grabbed point and the pointer, with its white back and a shadow, and sticks where you let go. A button moves one for you. |
| 1444 | Postcard that becomes a plane | `#post` | contact form, invitation, newsletter | A real form. After a valid send the card folds step by step into a paper plane and leaves a dashed loop. A missing field is named in words and gets the focus. |

## Rules

1. **One object per page, two at most.** The page shows ten so they can be compared.
2. The object must belong to the business. A key suits a hotel; on an accounting site it is decoration.
3. Whatever can be wiped, pulled, peeled or thrown also has a button that does it.
4. Price, time, number and choice are always text next to the drawing.
5. The pool needs WebGL2. Keep the headline in the HTML so it is there without it.
6. A record or a player starts silent. If you add sound, start it only after a press.
7. Refraction makes letters harder to read: keep the word short, heavy and large, and the waves low at rest.

Related: waste basket and mailbox LXI, headlines LVI, one small shop LIX.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; the buttons of every scene, dragging of the cord, key, balloon and sticker, the form with a missing and a filled name. Pool, fog and balloons ran at 60 frames a second on the computer it was made on; the others were not measured. No script errors.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
