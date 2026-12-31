# Original pictures

Good code around common stock photos looks common. Decide the picture language before the layout.

## Choose the source

| There is | Do |
|---|---|
| Real photos, good | crop boldly, one light, one distance; few and large |
| Real photos, mixed | one treatment for all: same crop, duotone, or cut out on one ground |
| A real object, no photos | ask for ten phone photos with the list below; until then draw it |
| Only an idea | draw it in SVG or compute it on canvas; type can be the picture |
| Real data | show the data itself; it is the picture nobody else has |
| Budget for generation | generate scenes and materials, never proof: no invented staff, customers, rooms or finished work |

Never present a generated or drawn picture as a photograph of the business. Label samples until real ones arrive.

## Shot list for a client with a phone

Daylight from one side, flash off, lens wiped. 1 the hands at work, close · 2 the material alone, filling the frame ·
3 the tool that only you use · 4 the place, empty, early · 5 the finished thing on a plain ground · 6 the same from
above · 7 a detail with a scale beside it · 8 the door from the street · 9 something unfinished · 10 the end of the day.
Upright and wide of 1, 4 and 5. Leave empty room on one side for text.

## Prompt for a generated picture

Subject and what it is doing · material and wear · place and time · where the light comes from · lens and distance ·
what is empty and where · palette in words · what must not appear. Example:

> An oak plane shaving a pale board, curls of wood on the bench, worn brass, small workshop at eight in the morning,
> low sun from the left window, 85 mm, close, shallow focus, right third empty and dark, browns with one blue cloth, no
> text, no people's faces.

Set: keep light, lens and palette lines the same in every prompt and change only subject and action. Ask the price
before paid generation. Check hands, text, tools and reflections at full size; a wrong tool is noticed by the very
customers the page is for.

## Things made in code

- **SVG drawing:** one line weight, one corner style, at most four colours from the palette. Draw the client's object, not
  a symbol for it. Parts that move are their own groups with a set pivot.
- **Icons:** only where they are faster than a word. Draw the three that are special; take the rest from one set.
- **Texture:** made from the material of the trade: weave, grain, salt, plaster. Small tile, low contrast behind text.
- **3D object:** when turning it answers a question. Give weight limits and a still picture first (`threejs-asset-pipeline`).
- **Cut-out product:** real alpha edge, its own contact shadow, checked on the light and the dark ground.
- **Film:** 4 to 8 seconds, one movement, first and last frame alike, no sound, still picture for reduced motion.
- **Brand element:** one form taken from the business that can be a mask, a pattern, a cursor and a loading sign.

**Test:** put five pictures of the page side by side without text. Do they come from one hand? Could they be on a
competitor's page? Then start again at the shot list, not at the filter.
