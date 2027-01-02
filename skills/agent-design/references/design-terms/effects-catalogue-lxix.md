# Effects catalogue LXIX (#1653–#1662): ten scenes for a moving company

Ready code: `references/design-terms/demos/moving-day-ten.html` (one file, no library, no network). The company, prices and numbers are invented. Several ideas were noted while looking at website sections in public galleries; drawings, code and words are our own.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1653 | A signpost that points at you | `#sign` | several destinations, contact, 404 | Boards turn around the pole: width is the cosine, order is the sine, so the near one covers the far one. Each has its own soft spring, so they overshoot one after the other. |
| 1654 | A menu shaped like a key | `#key` | rooms, hotels, real estate, categories | Every entry has five tooth lengths. The teeth move on springs to the next set, the name stands in the bow. |
| 1655 | A box that packs itself | `#box` | how it works, delivery, product sets | One progress per thing. The path is a straight line plus a hop; the front of the box is drawn last, so things really go in. |
| 1656 | Numbers on a cube | `#cube` | facts, results, yearly review | Four real sides in CSS 3D, turned by drag or buttons and caught by the nearest side. The sentence next to it is the readable version. |
| 1657 | Prices that lean when you hurry | `#price` | services, menus, fees | Scroll speed becomes a skew that dies out at once. At rest the rows are straight and open to a short explanation. |
| 1658 | Pictures that form a house | `#form` | portfolio, team, collection | Each picture has a seat in every pattern (rows of # signs). Different springs make the crowd look alive. |
| 1659 | A letter that rises and signs itself | `#letter` | invitation, contact, founder note | Flap, paper and signature wait for each other. The signature is one path with a growing dash. |
| 1660 | A ball that hops from town to town | `#towns` | route, tour dates, steps | The ball lands on the last or first letter of each name and the line gives a little. A new wish during the trip changes the route at the next stop. |
| 1661 | Answers that drip | `#drip` | questions, paint, food, children | Uneven columns run down and close. The answer appears when its ground is covered. |
| 1662 | A plan with slanted panels | `#plan` | phases, timeline, services | Buttons with a slanted `clip-path` overlap a little; the chosen one grows with `flex-grow`. On a phone they lie on top of each other. |

## Rules

1. A shape may be funny, the words may not: the same information stands as text next to it.
2. Nothing follows the pointer without a second way for touch and keyboard.
3. Lean, hop and drip must end. At rest everything is straight and the loop sleeps.
4. A second press during a movement is never lost: it continues from where things are.
5. One of these per page is a signature, three are a fair.

Related: prices as a hand of cards and steps as a train in the landing page catalogue, night radio LXVIII.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; drags, keys and every button. It ran at about 60 frames a second on the computer it was made on.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
