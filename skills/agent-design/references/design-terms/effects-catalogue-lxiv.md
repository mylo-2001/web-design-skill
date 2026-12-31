# Effects catalogue LXIV (#1445–#1449): five hotels that share nothing

Ready code: `references/design-terms/demos/five-hotels.html` (one file, no library, no network). Hotels, prices and people are invented.

The page answers one question: can the same trade get five different sites, and not one site in five colours? The five
plans were made and compared with the module `creative-engine`, and none was a repeat. Four came out as
different from everything; the quiet one is "close" to two of our showcase sites, because one column of text is an old form.

## Five hotels that share nothing

| # | Name | Address | First step | Good for | How it is made |
|---|---|---|---|---|---|
| 1445 | The Last Ferry | `#film` | Fullscreen film, camera from the ferry into one lit window | a place that lives from an hour of the day | One canvas scene drawn from the scroll position. Sky, sea and page background come from the same colour table, so **the colour of the whole page shifts with the hour**. The lines of text are real text, one per stretch of the way. |
| 1446 | Kolumne | `#cover` | Magazine cover, vertical index, rooms as articles that run sideways | a house with a trade behind it, few rooms or items | The width of an article follows the area of the room, and a small plan stands above each. A sticky track moves sideways with the scroll; the index marks the part being read. |
| 1447 | Four Rooms | `#quiet` | One sentence, then a paper screen that slides open | little to say, much to show; the opposite of a feature list | A drawn tree and its shadow on the paper. The shadow is drawn small and scaled up, which blurs it for almost nothing (a blur filter on the whole canvas took 75 ms a frame, this takes under 17). A button and a drag do the same. |
| 1448 | Stack | `#stack` | A house of blocks that comes apart, round menu, windows to switch off | youth, hostel, modular product | Isometric blocks on canvas, sorted back to front, spread with the scroll while the letters of the name make room. Every block is also a number button with name and price. |
| 1449 | Casa Levante | `#island` | A walking-time map instead of a picture, a dock, layered hills | places near a house, tours, estate | One slider in minutes grows the reach on the map and lists in words what lies within it. Hills are layers at different speeds. |

## What differs, and must differ

| | Film | Cover | Quiet | Stack | Island |
|---|---|---|---|---|---|
| First thing seen | a scene | a word | a sentence | an object | a question |
| Way around | one link | index at the side | links inside the sentence | round menu | dock at the bottom |
| Scroll | camera journey | sideways | normal | one object changes | layers |
| What you do | travel | read | open | take apart | choose a distance |
| Last thing seen | the morning boat | the name again | the day's hours | lights out | the way there |

Change a row and you have another site. Change only colours, photos and fonts and you have the same one.

## Rules

1. Begin with a fact of the house (the last ferry leaves at ten past seven), not with a style.
2. One idea carries the page. The other four ideas belong to other hotels.
3. The page colour may shift with the scroll only where the contrast of the text was checked along the whole way.
4. Name, price, room and way are always text and never only a drawing.
5. Every drag, scroll scene and round menu has a plain button or link beside it.

## Ten named website effects, where they are

Text mask, sideways scroll (#438), sticky stack (#134, #183), image trail (#224), marquee (#315), scroll scrub (#412),
tilt card (#314), film grain and cursor label (#472) are in the earlier catalogues. **Colour shift** on scroll is #1445.

## Checked and not checked

Checked on 2027-01-01 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; menus, forms, drags, slider and keyboard steps of all five. All five scrolled at 60 frames a second on the computer they were made on. No script errors.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
