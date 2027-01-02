# Effects catalogue LXVI (#1460–#1477): ten fine effects, seven page transitions, one page repainted

Ready code in `references/design-terms/demos/`: `photo-lab-ten.html`, `ice-cream-transitions-seven.html`, `colour-worlds-fourteen.html` (one file each, no library, no network). Brands, prices and answers in them are invented.

## A photo lab that listens (`photo-lab-ten.html`)

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1460 | Two photos that melt together | `#melt` | photo service, couples, mixing, collaboration | A shader joins two rounded shapes with a smooth minimum, so a neck of liquid forms before they touch. Let go on top of each other and they stay as a double exposure. A button does the same as the drag. |
| 1461 | A glow that follows your voice | `#voice` | voice assistant, dictation, call, language lesson | Five soft colour fields rise with five bands of loudness: quick up, slow down. It starts with a prepared silent sample. The microphone is asked for only after a press; only the loudness is read, and it stops when the tab is hidden. |
| 1462 | Picture accordion | `#acc` | films, rooms, destinations, collections | Strips share the width with `flex-grow` 1 and 6.5. The picture keeps its size and is only uncovered. Opens on hover, focus and press; on a phone it stands upright. |
| 1463 | Light around the prompt while it works | `#beam` | AI prompt, search, long task | A conic gradient with a registered angle, masked to a 3 px frame. It runs only while work runs, next to a sentence that says what is happening and a Stop button. |
| 1464 | Create button that becomes the menu | `#make` | new item, dashboard, editor | One element: the button itself grows in width and height on two springs, the plus turns into a close sign, the lines follow. Escape, a press outside and the arrow keys work. |
| 1465 | Liquid metal button | `#metal` | one premium action on a page | A distance field of a pill with slow noise, lit like chrome. Near the pointer the rim swells and leans. The button in the middle is an ordinary button with a flat, readable face. |
| 1466 | A ring that speaks | `#ring` | voice assistant that answers | Four uneven circles get wider and rougher with each syllable, and the words light up at the same time. The text is always there, so nothing depends on the ring. |
| 1467 | Divider whose ends come later | `#bend` | before and after, comparison | The line is a chain of 26 points. The hand holds one, the others are pulled along by their neighbours. A range input does the same. |
| 1468 | Dots that show what is happening | `#orbs` | AI agent, sync, import | 48 dots with one identity and six ways to move: turning sphere, reading lines, sorting, writing, breathing, and a tick when it is done. The word next to them carries the meaning. |
| 1469 | A wave of colour to the next view | `#wave` | order confirmed, sign-up finished | Both views are painted to pictures, a shader bends them around a ring that grows from the pressed button. Below it the real page has already changed and has the focus. |

## Seven ways from page to page (`ice-cream-transitions-seven.html`)

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1470 | Rainbow wipe | `#rainbow` | children, food, festival, toy | Five curved stripes come down one after the other, the page changes while it is covered, and they go up again. The curve is greatest in the middle of the way. |
| 1471 | Layered slide | `#layers` | calm sites, apps, magazines | The old page goes up 14% and fades, the new one comes over it from below. Content follows 90 ms apart. |
| 1472 | Content swap | `#swap` | same layout on each page, portfolio | No page moves. The things on it leave one by one, the ground changes colour, the new things arrive. |
| 1473 | Vertical wipe | `#down` | architecture, fashion, menu | `clip-path: inset()` opens from the top to the bottom while the old page is pushed down 12%. |
| 1474 | Letters between two pages | `#letters` | brand with a strong typeface | A panel with the name of the next page, letter by letter in and out. About two seconds: only for few, large steps. |
| 1475 | Shrinking page | `#shrink` | portfolio, case studies, showroom | The site becomes 66% small, the name of the next page stands above it, the next page moves in, and it grows again. |
| 1476 | Upward wipe | `#up` | landing pages, campaigns | A curved edge comes from below and lifts the old page a little, which gets darker. |

## Fourteen colour worlds (`colour-worlds-fourteen.html`)

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1477 | One page, repainted | `#warm` … `#plum-dark` | brand choice, theme switch, product colours | The View Transition API keeps a picture of the old page; the new one opens over it as a circle from the pressed colour. Without support it changes at once. The palettes are P-D01 to P-D14 in `palettes.md`. |

## Rules

1. Voice: ask for the microphone only after a press, say what is read and what is not, show when it is on, and give a way without it.
2. A light that runs around a field means "I am working". Stop it at the moment the work stops, never use it as decoration.
3. A transition needs **two** things to be finished: the old page is out of reach (`hidden`, `inert`) and the focus is on the title of the new one.
4. Presses during a transition must not be lost or pile up: remember only the last wish and play it afterwards.
5. Keep the animations in a list and cancel all at the end, so that no style stays on the page.
6. One kind of transition per site. 0.7 to 1 second for pages visited often; the letters and the shrinking page only for few, large steps.
7. With reduced motion the page simply changes.

Related: page transitions in `page-transitions-seven.html`, AI motion, `palettes.md` Set D.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; every button and field, drags by mouse, two quick presses during each transition, a refused microphone and a simulated one. All ran at 60 frames a second on the computer they were made on. No script errors.
**Not checked:** a real microphone, Safari, Firefox, a real phone, a screen reader, a slow computer.
