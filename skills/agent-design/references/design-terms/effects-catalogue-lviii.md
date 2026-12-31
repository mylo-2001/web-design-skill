# Effects catalogue LVIII (#1397–#1403): seven footers that go on

Ready code: `references/design-terms/demos/footers-endings-seven.html` (one file each, no library, no network). The ideas come from a list of seven footer types the user sent; names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## Seven footers that go on

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1397 | Scroll into the product | `#inside` | software people can try at once | A sticky stage after the footer. The editor grows from 78% to full size, grey blocks give way to the real thing, and it is `inert` until then. Dragging, arrow keys and undo work. |
| 1398 | A small drawn world | `#world` | honey, farms, toys, holiday homes | One canvas with a list of hit circles. Day and night is one spring that mixes every colour. Buttons do the two main things. |
| 1399 | A logo made of dots | `#dots` | a short name in a heavy typeface | Draw the word once, keep a dot where the pixel is filled, pull each dot home with a spring and push it from the pointer. The colour follows the distance from home. |
| 1400 | The page lifts off its logo | `#lift` | hotels, restaurants, fashion | The logo waits in a sticky layer under the page; the picture and the footer scroll away above it. No script moves it. |
| 1401 | The photo steps back | `#back` | two clear next steps and one strong picture | One scroll value shrinks the picture and gives its height to the name. The two links stay where they are. |
| 1402 | Your cursor is a lamp | `#beans` | coffee, jewellery, night brands | WebGL2, 1,500 instanced flat pieces with a normal worked out in the shader and one warm light. Without a pointer the lamp wanders by itself. |
| 1403 | The menu opens by itself | `#menu` | sites with four to six main links | When the footer fills the screen, the normal menu button opens. Closed by hand or with Escape it stays closed until the next visit to the end. |

## Rules

1. **The footer still has the plain things**: contact, address, legal links. They come before the surprise, never after it.
2. Nothing after the footer is needed to buy, book or write.
3. A menu that opens by itself does not take the focus, and closing it is respected.
4. One ending per site, under two extra screens of scrolling.
5. What cannot be seen yet cannot be reached with Tab (`inert`).
6. Without WebGL2 the lamp footer is dark with readable text; put a still picture behind it if the beans carry the message.

Related: the revealing footer #1137, `footers-live-seven.html`, `footers-scenes-eight.html`.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, the planner (add, seats, undo, drag, arrow keys), night and train buttons, the menu opening, staying closed and opening again, also with touch simulation and reduced motion. The lamp footer ran at about 60 frames a second on the computer it was made on. The other scenes were looked at, not measured. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
