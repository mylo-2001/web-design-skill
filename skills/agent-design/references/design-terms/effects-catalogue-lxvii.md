# Effects catalogue LXVII (#1478–#1642): 42 controls, 56 loops, 20 app moments, a legend poster, 10 page cuts, 36 word effects

Ready code in `references/design-terms/demos/`: `abc-forty-two.html`, `tiny-loops-fifty-six.html`, `tiny-taps-twenty.html`, `legend-poster.html`, `film-days-transitions-ten.html`, `text-on-stage-thirty-six.html` (one file each, no library, no network). Names, prices, films and numbers in them are invented.

## The ABC of controls (`abc-forty-two.html`)

| # | Group | Address | In it | Remember |
|---|---|---|---|---|
| 1478–1484 | On and off | `#switch` | Toggle, like burst, checkbox, radio group, menu to close, day and night, unlock | state lives in `aria-checked`, `aria-pressed` or `aria-expanded`; the style reads it from there |
| 1485–1491 | Please wait | `#wait` | Spinner, progress bar, dot loader, skeleton, progress ring, connecting, typing | each one has an end: a tick, a number or the finished content |
| 1492–1498 | Files on the move | `#files` | Download, upload, open folder, document preview, send, copy, trash | the icon becomes the result; "Copied" appears only when the browser really copied |
| 1499–1505 | Lists and windows | `#lists` | Search opens, grid and list, accordion, window pops, toast, drag to sort, swipe to delete | sorting works with the arrow keys too; the window takes the focus, closes with Escape and gives the focus back |
| 1506–1512 | How many | `#count` | Star rating, range slider, tab switch, stepper, avatar stack, charging, bar chart | numbers roll in the direction they change; the slider is a real range input |
| 1513–1519 | Seen and heard | `#media` | Notification, ripple, equaliser, play and pause, card flip, floating label, carousel | the count of news is also in the name of the button |

## Fifty-six small loops (`tiny-loops-fifty-six.html`)

CSS only. Press one: it is shown large and its complete code can be copied.

| # | Group | Address | In it |
|---|---|---|---|
| 1520–1527 | Rings | `#rings` | Sweep, chase, orbit, split, spokes, trail, dash, spark |
| 1528–1535 | Dots | `#dots` | Wave, fade, steps, scale, merge, trio, shuffle, switch |
| 1536–1543 | Pulses | `#pulses` | Pulse, bloom, hollow, zoom, halo, beat, ripple, echo |
| 1544–1551 | Balls | `#balls` | Bounce, drop, hop, float, squash, spin, roll, twin |
| 1552–1559 | Controls | `#controls` | Toggle, check, radio, slider, counter, heart, star, bell |
| 1560–1567 | Signals | `#signals` | Wi-Fi, battery, signal, pin, volume, mic, radar, broadcast |
| 1568–1575 | Icons | `#icons` | Search, mail, send, home, download, trash, cart, lock |

## Twenty small moments of an app (`tiny-taps-twenty.html`)

| # | Group | Address | In it | Remember |
|---|---|---|---|---|
| 1576–1580 | Start | `#start` | Pull to refresh, passcode, hold to confirm, tab bar, drop a file | hold works with the space bar; the file can also be placed with a press |
| 1581–1585 | Touch | `#touch` | Voice note, dial, show password, slide to unlock, pick a colour | the dial is a slider for the keyboard; slide to unlock also opens with Enter |
| 1586–1590 | Answer | `#answer` | Count up, undo, zoom, react, face scan | undo comes instead of "Are you sure?"; the face is a drawing, no camera is used |
| 1591–1595 | Choose | `#choose` | Pick a date, add a tag, compare, price range, done | the two price handles cannot pass each other |

## A poster for the greatest of all time (`legend-poster.html`)

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1596 | Legend poster | `#goat` | champion, anniversary, employee or product of the year | One hero in front of a giant word, crossed spotlights, confetti, three numbers that count up. Blue, yellow and white only. "GOAT design" is not a fixed style name; this is our reading of it. |

## Ten cuts between four films (`film-days-transitions-ten.html`)

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1597 | Curved wipe | `#curve` | festival, food, launch | A canvas band with two curved edges crosses the page; the page changes while it is covered. |
| 1598 | Torn paper | `#torn` | film, music, magazine | One random line cuts a copy of the page in two. A wider white copy behind each half is the paper edge. The halves fall apart. |
| 1599 | Block wipe | `#blocks` | technology, games, data | A grid of squares grows from one corner with a little chance in the order, then shrinks again. |
| 1600 | Gradient melt | `#melt` | drinks, music, beauty | Two sine waves draw a dripping edge filled with a gradient of the next colours. |
| 1601 | Label curtain | `#labels` | brand with a strong name | Strips that carry the name of the next page fall one after the other and leave below. |
| 1602 | Panel slide | `#panels` | portfolio, architecture | Copies of the old page are cut to columns and leave up and down in turn. |
| 1603 | Picture first | `#picture` | films, products, case studies | The picture of the next page slides in full size, then shrinks to its place in the layout. |
| 1604 | Stretched title | `#stretch` | posters, fashion, events | Each letter of the title is measured and stretched to the height of the screen, one after the other. |
| 1605 | Soft wipe | `#soft` | calm sites, wellness, photo | A slanted mask with a wide soft edge; the old page goes a little out of focus. |
| 1606 | Liquid title | `#liquid` | film titles, portfolio | Both titles are blurred against each other under a filter that hardens the edge, so one word flows into the other. |

## Thirty-six words that move (`text-on-stage-thirty-six.html`)

| # | Group | Address | In it |
|---|---|---|---|
| 1607–1612 | Press | `#press` | Roll over, AI stream, dock, autocorrect, word wheel, to tag |
| 1613–1618 | Draw | `#draw` | Underline, magnetic, unmask, tab slide, width wave, circle it |
| 1619–1624 | Shape | `#shape` | Repel, soft reveal, reflow, brackets, copied, slices |
| 1625–1630 | Change | `#change` | Case shift, resize, typing dots, compare, focus, cursor trail |
| 1631–1636 | Mark | `#mark` | Find, on a path, edits, hover fill, voice, open up |
| 1637–1642 | End | `#end` | Lean, skeleton, ripple, expand, repeat, scroll fill |

## Rules

1. A loop says "still working" or "look here once". Next to text that people read, stop it after a few rounds.
2. One moving word per screen. The word must be readable before, after and, for anything longer than a second, during the movement.
3. Split letters only for the eye: screen readers get the whole word once.
4. A window that fades in must be `visibility: visible` from the first frame, otherwise it cannot take the focus. Put the delay on closing only.
5. Every drag has a second way: arrow keys, a button or a range input.
6. During a page cut the old page is out of reach; afterwards the focus is on the title of the new page, and no copy or style stays behind.
7. With reduced motion the loops stand still, words are simply there and pages change at once.

Related: page transitions in `ice-cream-transitions-seven.html` and `page-transitions-seven.html`, the 20 graphic styles #1277–#1296.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; every control, the code of all 56 loops pasted into an empty page, hurried presses during each page cut. The page cuts and the word board ran at 60 frames a second on the computer they were made on.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
