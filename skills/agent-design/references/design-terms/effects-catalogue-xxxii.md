# Effects catalogue XXXII (#978–#984): seven everyday tools

Seven pieces that ordinary apps need and that are easy to get slightly wrong: a bill that loses a cent, a timer that is
late after a nap, a gift code that sits in the page source. These are **common patterns**, not somebody's idea. The
design, drawing, names and code are ours, made on 2026-12-22 from the task the person has. No site or component was copied.

**Ready code, open and copy:** `references/design-terms/demos/everyday-seven.html` (one file, no library, no network). Add
`?now=2026-12-22T08:09:36Z` to move the clock of #983 and `?codefail=1` to see #981 refused by the server.
All pure functions hang on `window.e7`, so a test can call them.

Shared rules in the demo:
- **The number comes first, the picture follows it.** Money is whole cents, time is the difference of two clock readings,
  a sum is a fraction. The drawing never keeps its own count.
- Movement 140–380 ms: `cubic-bezier(.23,1,.32,1)` for things that arrive, `cubic-bezier(.77,0,.175,1)` for things that
  travel (`emil-design-eng`). Buttons press with `scale(.97)`. Changes made with the keyboard are instant.
- Loops stop off screen, in a hidden tab and when there is nothing left to draw. Canvas pixels are capped at 2 per CSS pixel.
- Each piece has its own palette and object: tablecloth, theatre curtain, swimming-bath card, cinema ticket, lamp-lit
  shelf, wall, desk. Take the piece, then **change the object to your client's world**.

## Which one to choose

| The person must… | Take |
|---|---|
| pay their part of a shared bill | 978 split the bill by person |
| see who has too much work and look at only their jobs | 979 workload strip |
| pick the look of a gift or loyalty card before buying | 980 choose your card's face |
| uncover a code with a little fun | 981 scratch to show a code |
| sit down and work for a set time | 982 hourglass focus timer |
| choose the finish of a product and see it on the real thing | 983 one clock, several finishes |
| add things up and be able to check it later | 984 calculator with its working |

Work tools: 978 (shared costs, also invoices split between departments), 979 and 984 (**ERP**). For a shop: 980, 981, 983.
980 or 983? 980 changes a **picture and the words around it**, 983 changes the **material of one drawing**.
981 or #944? #944 can be covered again, which suits public places; 981 is opened once.

### 978. Split the bill by person
What: a receipt where each dish has one button per person. Each person has a plate with their share, a coloured arc for
their part of the bill, and a note when they got a spare cent.
Use: restaurant and group-trip apps, shared flats, one invoice for several departments. Not: equal split only (one division), or shares in percent (#939).
How:
- Store whole cents. A dish for k people gives each `cents / k` **as a fraction**. Use a common denominator (the least
  common multiple of 1…n) and `BigInt`, so nothing is rounded on the way.
- **Round once, at the end.** Cut every share down to whole cents. Hand the missing cents out one by one: first to the
  share that lost most, and on a tie to the one higher in the list. Write that rule on the page. The shares then always equal the total.
- The tip is a whole number of cents (half a cent goes up), then shared in proportion to what each person had. Whoever had nothing pays no tip.
- A dish nobody took goes to an extra share, "nobody yet". So the sum is right at every moment, and "Copy the shares" waits until that share is 0.
- When somebody leaves, their dishes go back to the others or to "nobody", and the page names them.
Look: gingham from two repeating gradients, a paper slip turned −0.6° with a sawtooth `clip-path`, plates from one radial
gradient. The arc is an SVG circle with `pathLength="100"`, 320 ms.
Accessibility: each dish is a `group` named by the dish, with toggle buttons (`aria-pressed`) named by the person. One
status line says what is still open; the plates are not live, or every press would read out all the shares. Two people with the same first letter get two letters.
Phone: name and price on one line, buttons below at 44 px, plates two by two without cutlery.
Reduced motion: arcs and numbers change at once.
Traps: rounding each dish (10.00 for three gives 9.99); `10.1 * 100` in floating point; tip taken on already rounded
shares; the same rule must run on the server if money moves.
Tested: 4000 random bills (1 to 8 people, 1 to 14 dishes, tips) equal to an independent version in Python fractions, always
exact and within one cent of the true share; 120 random presses in the page; printed plates and copied text add up too.
It does not know discounts, currencies without cents (JPY) or with three decimals, or who has already paid.
Nearest: #939 Shares that always make 100 (percent, one amount).

### 979. Workload strip
What: one ring per person over a task list. The ring fills with hours taken against hours available; above 100 % a second,
yellow lap starts outside it. Press a person to see only their jobs, and the rows that stay travel to their new place.
Use: team planning, workshops, salons, delivery rounds. Not: performance ranking, or more than about 8 people (use a table with bars).
How:
- Capacity is per person: 20 hours for a part-timer, 0 for someone away. With 0 do not divide: show a dotted ring, "Away" and "2 h to hand over".
- Percent: round **down** below 100 and **up** above it, so "100 %" appears only when it is exactly full.
- Inner ring = `min(1, load / capacity)`, outer = the part above 1, at most one lap; the words carry the rest ("7 h too many").
- The reorder: read every row's top **on screen now**, also in the middle of a movement; cancel old animations; change the
  list; read the tops again; play `translateY(difference)` to `none` in 300 ms. Rows that leave stay as an `inert` copy for 140 ms. New rows fade in.
- Handing a job over is a native `<select>` in the row, and both rings answer. This makes it a tool and not a chart.
- Each hour is one block in the bar, so the length of a job is visible without reading.
Accessibility: a ring is a button with `aria-pressed` ([APG button](https://www.w3.org/WAI/ARIA/apg/patterns/button/)) whose
name says it all: "Danai, 47 of 40 hours, 118 percent, 7 hours too many". One status line gives the name and the count. When the last job leaves a filtered list, focus goes to "Show everyone".
Phone: the strip scrolls sideways with the next person half visible; a row becomes two lines.
Reduced motion: the list changes at once.
Traps: colour alone for overload; measuring rows after cancelling the old animation (they jump); a leftover copy that
still catches focus (our first version did this and a test found it); hours that count finished jobs.
Tested: 99.75 %, 100 %, 125 %, 325 % and capacity 0; filter by mouse, key and tap; turned back in the middle without a
jump; hand-over; control: pressing a job name does nothing.
Nearest: #163 Filter shuffle, #437 FLIP, #805 Table sort. The gauge that says it in words is in catalogue XXII.

### 980. Choose your card's face
What: five drawn faces for a gift card. The large card, the wall behind it, the button colour and the button's words follow the choice, and the name appears on the card as you type.
Use: gift, loyalty and member cards, book covers, phone cases. Not: colour variants of one product (#279), or one design only.
How:
- **Real radio buttons** in a `fieldset` with a `legend`: one tab stop, arrows move and choose, as in the
  [APG radio group](https://www.w3.org/WAI/ARIA/apg/patterns/radio/), and it works in a form without script. The input lies transparent over the picture.
- Each face is one record: drawing, strip, strip text, wall, wall text, button, button text. The contrast of the three pairs is measured once per face and not hoped for.
- The name sits on a plain strip (22 % of the card), never on the drawing, so any drawing works. 24 letters at most, three type sizes by length.
- Change: the new face is laid over the old one and opened with `clip-path: inset()` from the side you came from, 380 ms. The old one is removed after. A new choice finishes the running one first.
- The button repeats the choice: "Buy the Tiles card, €60". That is the last check before paying.
Phone: faces three in a row, full-width button.
Reduced motion and arrow keys: no wipe.
Traps: `div`s with a click handler; a selected state only in colour (here: outline and bold name); printing the name as HTML; a print file needs the real font and a check for letters it lacks.
Tested: pointer, arrows, going round at the end, five fast changes, 24 letters, empty name, `<b>` typed as a name; strip, button and wall at least 4.5:1 on all five; control: a click on the big card does nothing.
Nearest: #279 Tiny swatch dots, #270 Live 3D pack flip, #431 Holographic card.

### 981. Scratch to show a code
What: a silver field on a ticket. Rub it off with a coin or a finger, or press "Show the code". Then copy.
Use: launch offers, cinema, club and shop vouchers. Not: a code everybody gets, sign-in codes, or real gambling (rules and age limits apply).
How:
- **A real code must come from the server only after the reveal.** In the demo a small function plays the server. Before
  the reveal there is no code in the page: not in the DOM, not in an attribute, not drawn under the foil. Under it are printed lines and nine empty boxes.
- Half rubbed counts as revealed: a grid of 22 × 7 cells marks what the brush (radius 21 px) touched. That is cheaper than reading pixels back. Then ask, show the code with a 320 ms wipe and let the rest of the foil fade in 260 ms.
- Foil: a canvas with seven silver stops, hatching and fine grain. Rubbing draws with `globalCompositeOperation = 'destination-out'`: a thick line plus small random circles for a torn edge. Use `getCoalescedEvents()` for fast strokes, and keep the strokes as shares of the width, so a resize can redraw them.
- Crumbs: at most about 140 small pieces with gravity, 0.8 s, in their own canvas; the loop ends with the last one.
- If the server refuses: no code, "Your ticket is still valid", and the button works again.
Accessibility: the foil is `aria-hidden`; the button is the same way in, not a poorer one. After the button, focus lands on
the code in a read-only field. After rubbing, focus stays and the page only says "Code shown", so nobody has a code read out by surprise.
Phone: [`touch-action`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action)`: pan-y`: a stroke that starts sideways rubs, a vertical swipe scrolls the page. The coin is for the mouse only.
Reduced motion: no crumbs, no wipe.
Traps: scratching on hover; `touch-action: none` on a tall field; "Copied" when the browser refused; thinking the foil protects the code (the server must tie it to an owner and to one use).
Tested: no code in the page before and at one third; half rubbed, button, keyboard, copy, refusal, second ticket, finger, vertical swipe; controls: passing over it or one click reveals nothing.
Nearest: #944 Peel strip over a code (can be covered again).

### 982. Hourglass focus timer
What: a wooden hourglass that empties in 1, 5, 15 or 25 minutes, with large digits beside it. "Flip and restart" turns it over.
Use: focus sessions, breaks, a studio's or tea shop's site. Not: seconds that matter (cooking, sport: digits first), or an exam clock.
How:
- Store only the end: `end = Date.now() + left`. Every picture asks `left = end − Date.now()`, kept between 0 and the full
  time. Never add up frames and never count ticks: a hidden tab stops frames and [slows timers down](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API), and a sleeping computer stops both.
- One `setTimeout` for the end, so it ends off screen too. When it wakes it only reads the clock again. After sleep it says "Finished at 10:25", the promised minute, not the minute of waking.
- **Sand by volume, not by height.** The glass is a curve r(z); volume grows with r². Find the level whose volume fits the
  share of time (halving, 30 steps). So the sand sinks slowly in the wide part and fast at the neck, as in a real glass, and what leaves above arrives below.
- Top surface with a dip, bottom with a heap (slope 0.24 and 0.44). The stream and rolling grains are decoration on top.
- Flip: 800 ms, 180°, a little smaller in the middle (scale 0.66) to stay off the buttons; the full time starts at the press.
- Digits round up: 25:00 at the start, 00:01 in the last second.
Accessibility: the digits are `role="timer"` (not announced each second). Said aloud: started, paused, one minute left, time is up. The glass is `aria-hidden`.
Phone: glass above, digits and buttons centred.
Reduced motion: no stream, no turn; the sand is redrawn once a second.
Traps: `performance.now()` may stand still during sleep in some browsers, while `Date.now()` follows the system clock,
which the user can set back (then it shows at most the full time); no sound and no notification here, so tell people or ask for permission; a reload forgets the timer unless you save `end`.
Tested: 25 minutes on a sped-up clock, 4 minutes hidden, a 5-minute sleep, 5 hours asleep past the end, 15 minutes paused, off screen, clock set back 2 hours; drawn sand within 3 px of the calculated level at 60 %; sand above and below always sum to the same within 1 %.
Nearest: #956 Candle quota (an amount, not time), #953 Chores that burst into minutes, #795 Launch countdown.

### 983. One clock, several finishes
What: one wall clock in brushed steel, walnut, blue enamel, brass, terrazzo and slate. It shows the right time in the
chosen city; the second hand sweeps, ticks or is off; with the lights off the hands glow.
Use: product pages where only the material changes (clocks, handles, lamps, taps), offices' local time. Not: when the shape changes too, or as the only place where the time can be read.
How:
- One drawing and about nine CSS variables: `--case`, `--dial`, `--mark`, `--hand`, `--sec`, numerals or batons on and off. A finish is a class with those values. The small previews are **the same component**, so they cannot disagree with the large one.
- Metal: `conic-gradient` with 10 to 12 uneven stops. Wood: `feTurbulence` with very different base frequencies (.006 and .09) over a brown gradient. Slate: the same noise through `feDiffuseLighting`. Terrazzo: a small SVG tile of chips. All are data URIs.
- Size everything in `cqw` (container units), then shadows and bevels scale with the clock. One light, from the top left, for every finish.
- Time: [`formatToParts`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatToParts) with `timeZone` and `hourCycle: 'h23'`. Never add fixed hours: Kolkata is +5:30 and Athens changes twice a year. Print the offset (UTC+2) next to the date.
- Tick: one timer aimed at the next full second, a 130 ms move with a small overshoot, and turns counted up, so 59 → 0 does not spin back. Sweep: frames, only on screen. None: one timer a minute.
- Dark: starts with the system setting, and a button changes it. Case and dial are dimmed with a filter, marks and hands get a light green.
Accessibility: drawing `aria-hidden`; time and date in text; finishes are radio buttons; the time is not a live region, or it would speak every minute.
Phone: clock on top, six finishes in two rows.
Reduced motion: tick is the start setting and the hand jumps.
Traps: gradients with even stops look like a pie chart; a shadow per finish from different sides; a photo is still needed before somebody pays for real walnut.
Tested: 543 moments in nine zones equal to Python's zone data, also around the clock change of 28 March 2027; steps of exactly 6°; the sweep within 2° of the true second; right at once after 3 hidden hours; visitors in Kathmandu and New York.
Nearest: #666 Offices with their own clock, #279 Tiny swatch dots, #118 Switches.

### 984. Calculator with its working shown
What: a desk calculator with a paper roll. The sum stays on the display, and each finished sum is printed with its steps:
"10% of 200 is 20, 200 + 20 = 220". Press a line to bring it back.
Use: price, VAT and quantity work inside a staff tool, quotes, till closing. Not: a single multiplication (do it in the field), or scientific functions.
How:
- **No `eval`, no `Function`.** A small parser of about 60 lines: read the signs and numbers, then sum → product → sign → percent → number or bracket. What it cannot read, it quotes: Cannot read “abc”.
- Numbers are fractions of two [`BigInt`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt)s. 0.1 + 0.2 is 0.3, 1 ÷ 3 × 3 is 1. Shown: 12 digits. **A cut result ends in "…"**, and the exact fraction stays behind that text when you go on with it.
- **The percent rule, written on the page:** after + or − a percent is taken from what stands before it (200 + 10% = 220, 100 + 50 + 10% = 165). After × or ÷, in brackets or alone it is a hundredth (200 × 10% = 20). Calculators differ here, so say yours.
- × and ÷ before + and −. Cheap desk calculators work left to right; the printed steps make the difference visible.
- The display is a real `<input inputmode="none">`: caret, selection and paste of the browser stay (Ctrl+Z does not, because a script edits the field), and no keyboard slides up on a phone. Keys work while focus is in the machine, not everywhere on the page.
- Decimal sign: both the dot and the comma key write the chosen one, because the numeric keypad sends either. Grouping is read when pasted (1,234.50 or 1.234,50) and printed on the paper.
- Errors are words and keep the sum: "You cannot divide by zero", "Something is missing after +". While typing, an unfinished sum shows the last part that works and no error.
Accessibility: `aria-label` for signs; only a finished sum or an error is announced. Buttons use `pointerdown` without taking focus, so Enter after a mouse click means "equals" and not "the last key again".
Phone: machine directly under the heading, keys 54 px high.
Reduced motion: the paper does not slide. With the keyboard it never slides.
Traps: "1.234" is 1234 in Greek and 1.234 in English, so show which one is on; the result of a money sum still needs rounding to cents and a rule for it; results above 10¹⁵ or below about 10⁻¹³ are refused.
Tested: 3000 random sums equal to Python fractions; 54 written cases in both languages; keypad, keyboard, paste, caret, repair after an error, change of language in the middle of a sum; 50 lines kept; controls: plain JavaScript gives 0.30000000000000004, and keys pressed elsewhere on the page do nothing.
Nearest: #939 Shares that always make 100, #947 Tape-measure field (typed units). No calculator existed in the catalogues.

## What was run, in one place

One file, the demo, with Python Playwright and Chromium, headless (`--use-angle=d3d11 --enable-gpu`), Athens time zone.
**250 checks, all pass:** 90 on the functions, 94 at 1280 × 800 (each piece by mouse and keyboard, six of the seven
(not #983) with a control where the wrong input gives no effect, contrast on every card face and in both lights, Tab order, focus
style, CLS 0), 20 at 390 and 20 at 320 px with touch (taps, finger strokes, targets of 44 px, no sideways overflow before and after),
26 with reduced motion, sped-up clocks, hidden tab and sleep. No console errors, no network request. Screenshots were looked at in 320, 390, 820, 1280 and 1920 px and in the middle of the movements.

**UNTESTED:** Safari and Firefox; real phones and real fingers; a really sleeping computer (the clock was moved forward
instead) and a really hidden tab (the browser's signal was imitated); screen readers (names and live regions were only read from the DOM);
frame rate and battery; text over gradients and patterns was judged by eye or against the gradient's stops; Windows high-contrast mode; browser zoom; right-to-left
pages; any real server, payment or voucher system. On computers without Bahnschrift the headings fall back to another font.
