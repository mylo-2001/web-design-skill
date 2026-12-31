# Effects catalogue LXI (#1419–#1428): a landing page in ten sections

Ready code: `references/design-terms/demos/slow-post-ten.html` (one file each, no library, no network). The ideas come from looking at section galleries, mostly landing.love (list in `design-sources`, `libraries.md`); names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## A landing page in ten sections

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1419 | Headline brought by carriers | `#carriers` | hero of a delivery, moving, events or craft business | Each letter has its own little figure that walks in with it over its head, puts it down and leaves on the other side. Letters fall the last bit with a squared ease. The pointer makes a standing letter jump. The h1 stays as real text. |
| 1420 | Steps as a train | `#train` | how it works, three to six steps | One wagon per step, each with an object that explains it. One spring moves the whole train, so wheels turn by distance divided by radius and the load leans with the speed. The step text stands under the train as text. |
| 1421 | Facts on a drum | `#drum` | numbers, awards, a year in review | Lines of text on a cylinder: rotateX for each line, pushed out by the radius. Drag, buttons or arrow keys; it always stops on a line. Lines at the back are hidden, not only faded. |
| 1422 | Prices as a hand of cards | `#cards` | three plans, memberships, tickets | Three buttons turned around one point far below them. The chosen card rises and the others make room. Price and what is included stand beside it, large, for one plan at a time. |
| 1423 | Quotation mark from dots | `#quotes` | reviews, press | 900 dots, each with its own spring, form the opening mark; with the next quote they burst and form the closing one. The quote itself is plain text and is never animated letter by letter. |
| 1424 | Desk clocks | `#clocks` | teams in several towns, support hours, hotels | Real time per town from Intl.DateTimeFormat with a time zone, so summer time is right without a table. The face turns yellow in working hours and the line under it says the same in words. |
| 1425 | Questions as a chat | `#chat` | FAQ with four to eight questions | The questions stay visible as a list; a press sends one to the phone and the answer arrives after a short typing sign. Answers queue, so fast presses keep their order. The box is a log that is read out. |
| 1426 | Mailbox that watches the form | `#box` | contact, newsletter, booking | The flag rises with every field that is filled in correctly, the door opens, the letter slides in; after sending the door shuts and the flag is up. Errors are said in words and the first wrong field gets the focus. |
| 1427 | Menu of bands | `#bands` | end of a page, few big choices | Four full-width coloured links. The one under the pointer grows, the rest keep their height. Only ordinary links; on touch they are simply large. |
| 1428 | Waste basket footer | `#basket` | footer, 404, writing tools | Paper balls you can pick up and throw into a wire basket, drawn in two layers so the ball is seen through it. A button throws one with a computed arc, so nobody has to aim. |

## Rules

1. **Take two or three, not ten.** The page shows all so they can be compared; a real page with ten games has no message.
2. Every drawn section keeps its content as text: headline, step, price, quote and time are readable without the canvas.
3. A thing people throw or drag always has a button that does it for them.
4. The object must explain the step. A wagon with a stamp says "stamped"; a wagon with an abstract icon says nothing.
5. One spring for the whole train or the whole hand. Several timers drift apart after the third press.
6. A card that lifts on hover needs an invisible strip under it, or the pointer falls off its edge and it flickers.
7. The chat is for answers you wrote. If a program answers, say so.
8. All numbers, quotes and people in the page are invented. Replace them or leave the section out.

Related: FAQ and testimonials in the earlier catalogues, footers LVIII, headlines LVI.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, the buttons of every section, the drum with arrow keys, the form with missing, wrong and right fields, the clocks against the real time of each zone, two throws into the basket and one drag, also with touch simulation and reduced motion. The train and the basket ran at 60 frames a second on the computer it was made on; the others were not measured. Swiping the train and throwing a ball by hand into the basket were not tested. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
