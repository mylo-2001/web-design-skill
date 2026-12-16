# Effects catalogue XIV (#665–#684): sections that answer with a movement

Added 2026-12-16 after looking at the public examples of details.so in 48 categories, two moments each, and at four
section pages of MaxiBestOf. Only patterns these catalogues did not hold are numbered, described as general ideas.
**All code and wording is ours**; no site's graphics, texts or code were copied.

#665–#675 were built on one test page and run in Chrome at 1280 and 390 px and with reduced motion: no errors, no
sideways overflow. #676–#684 are UNTESTED. **ERP** = also right for business software.

## Contents
- A. Contact and sign-up (#665, #666, #670)
- B. Numbers and history (#667–#669)
- C. Steps, progress, text (#671–#673)
- D. Products and people (#674, #675)
- E. Short entries (#676–#684)
- Which section asks for which · Seen again, already here

## A. Contact and sign-up

**665. Headline that opens for the answer**:
- Looks like: two big words ("Say hello") slide apart and the phone and email stand between them.
- Build: a grid `auto 0fr auto`; opening changes the middle column to `1fr` over 550 ms `cubic-bezier(.16,1,.3,1)`. The middle cell has `overflow: hidden; min-width: 0; align-self: stretch`, and `visibility: hidden` while closed, so Tab does not enter it. Phone: the same with rows.
- Rule: a real button with `aria-expanded` opens it, not hover. The details are also plain links in the footer. If the visitor came to call, show the phone at once and skip the effect.

**666. Offices with their own clock** (**ERP**):
- Looks like: one small clock per office, the local time and "open" or "closed".
- Build: `new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Tokyo', hour: '2-digit', minute: '2-digit', weekday: 'short', hourCycle: 'h23' }).formatToParts(date)`; hour hand `h*30 + m/2`, minute hand `m*6` degrees. Open = weekday and minutes within the hours. Refresh once a minute.
- Rule: never add a fixed number of hours: summer time changes it. Public holidays come from data, or say "usual hours". The clock is `aria-hidden`, the time is text.

**670. The drawing writes what you type**:
- Looks like: the email you type appears on the envelope drawn beside the field.
- Build: on `input`, `svgText.textContent = value`, shortened from the front past 26 characters. `textContent`, never `innerHTML`.
- Rule: the drawing is `aria-hidden` and the field keeps its label and errors. Never with a password, card or tax number. Good where the copy teaches something: name on a card, text on a sign, plate on a van.

## B. Numbers and history

**667. Year ruler**:
- Looks like: cards with big years pass by; a ruler under them shows where you are and can be dragged.
- Build: cards in a `scroll-snap-type: x mandatory` row with side padding `calc(50% - half a card)`; a native `<input type="range">` with one step per year. Range → `scrollTo` the card's centre. Scroll → the nearest card sets the range. A flag, cleared on `scrollend`, stops the two from pushing each other.
- Rule: `aria-valuetext` = the year. Unequal gaps between years: one step per **event**, or a true scale with empty room; say which. Five events or fewer: a plain list.

**668. Number built from the thing it counts**:
- Looks like: a large "49%" made of leaves, screws, tiles or grains.
- Build: draw the number on an `OffscreenCanvas`, read its pixels once, throw random points and keep those inside the shape and at least 8 px apart, then draw a small rotated piece at each. About 1,800 pieces fill a 1,240 px canvas. Fixed random seed, so it is the same at every visit.
- Rule: pieces smaller than a quarter of the stroke, or the number cannot be read. `role="img"` with the value as its name, and the value also as text beside it. One per page, with a true, sourced number (#680).

**669. A share you can count** (**ERP**):
- Looks like: 100 dots, 17 filled; or six figures, one filled, for "1 in 6".
- Build: a CSS grid of `<i>`, the whole block `role="img"` with "17 of 100". Filling one after another is optional, under 600 ms in all.
- Rule: use 100, or the real small number. Fill in reading order, not scattered. Better than a ring when the reader must feel the size; for comparing three or more values use bars.

## C. Steps, progress, text

**671. Dashed route that draws itself**:
- Looks like: a dashed path winds from step to step and grows as you scroll.
- Build: `stroke-dashoffset` cannot both dash and draw, so the visible path is dashed and sits under a `<mask>` holding the **same path**, solid, wider, `pathLength="1" stroke-dasharray="1"`; scroll moves the mask path's `stroke-dashoffset` from 1 to 0. `vector-effect: non-scaling-stroke` on the visible path. Mask with `maskUnits="userSpaceOnUse"` larger than the drawing, or the ends are cut.
- Rule: the path never passes behind text. Reduced motion: drawn from the start. The steps are an `<ol>`. For: route, delivery, event day, site works.

**672. Menu that fills as you read**:
- Looks like: each item of the sticky bar fills from left to right while its section passes.
- Build: for each section `p = clamp((scrollY + innerHeight/2 - top) / height)`, set as `--p` on its link, background `linear-gradient(...) 0 0 / calc(var(--p)*100%) 100% no-repeat`. `aria-current="true"` where 0 < p < 1.
- Rule: long one-page stories with 4 to 7 named parts. Text contrast holds on both the filled and the empty ground. Differs from #92 (where am I) and #445 (how much is left): it shows both.

**673. Letters that settle into the line**:
- Looks like: a long sentence runs sideways; letters enter low and tilted at the right edge and settle as they come in.
- Build: split into letters. In the last 30 % of the width `t = (x - .7w)/.3w`, `translateY(t² · 46px) rotate(±t · 16deg)`. Read all positions first, then write. Add an empty 32 % at the end, or the last letters never settle.
- Rule: one visually hidden copy of the sentence, letters `aria-hidden`; the parent needs `position: relative`, or the hidden copy widens the page. Up to 60 letters, once per page. Reduced motion: straight line.

## D. Products and people

**674. The ingredient opens behind the product**:
- Looks like: on hover a rough shape in the product's own colour grows behind the jar.
- Build: `::before` with a `clip-path: polygon()` of eight points all at `50% 50%`, opening to eight uneven points in 500 ms. Same number of points on both sides, or it jumps. Colour from a per-product `--c`.
- Rule: also on `:focus-visible`. On touch show it open on the card in view or leave it out. Price and name stay readable on it.

**675. Portrait that opens its facts**:
- Looks like: a row of portraits; the active one widens and a panel beside the photo gives name, role and numbers.
- Build: each card is a button with grid `150px 0fr → 150px 1fr`, 500 ms, the text at a **fixed** width inside, so it does not re-wrap while opening.
- Rule: `aria-expanded`, one open at a time, the first open at the start. Real people, with their consent. Differs from #294: the photo does not change size.

## E. Short entries (UNTESTED)

| # | Pattern | What happens | Rule |
|---|---|---|---|
| 676 | Two products, one line | The screen splits in two equal halves, each turning its product by drag, with the same facts in the same order | only facts that differ are strong (#32); on a phone stacked, with the facts as one table |
| 677 | The scene follows the plan | The background of the prices changes with the plan under the pointer or focus | the plan's text never changes colour with it; no plan is made to look sad |
| 678 | Picture changes shape with the question | In an FAQ the photo beside it takes a new outline per open answer | `clip-path` with equal point counts; the picture must show the answer, otherwise leave it out |
| 679 | Only the phrase that matters | In a quote the key words are full strength, the rest dimmer | dimmed text still has 4.5:1; never cut a quote so that its meaning changes |
| 680 | Number with its proof (**ERP**) | Beside each figure: source, date, how it was counted | no source, no number. "Rated 4.6" links to the page that says so |
| 681 | One question at a time | The contact form asks name, then need, then phone, as a short talk | 3 to 5 questions, "2 of 4", back keeps the answers, Enter goes on; the plain form stays one click away |
| 682 | Menu you pull down | A paper tab at the edge is pulled and the menu follows the hand | also opens with a press and the keyboard; playful brands only |
| 683 | Footer that goes on | Scrolling past the end pulls up the next project or product | only with intent (about 120 px more), never traps the footer's links; see #372 |
| 684 | Piles by month | Photos lie in piles; a handle on a month line brings each pile forward | the handle is a range field as in #667; every photo has a text alternative |

## Which section asks for which
| Section | First choice | Already here |
|---|---|---|
| Contact | #666, #665 | #476 |
| Numbers | #669, #680 | #390 |
| History | #667 | #433 |
| Steps | #671 | #606–#612 |
| Team | #675 | #592, #595 |
| Products | #674, #676 | #586, #588 |
| Prices | #677 | #390 for the monthly or yearly switch |
| Reviews | #679 | #273 |
| Newsletter | #670 | #441 |

## Seen again, already here
Coloured sheets that stack #607, #183 · names that dim with a photo #404, #175 · rows that open pictures #595 · cards
that flip #401 · curved section edge #183, #439 · brush or heat wake #405 · photo letters #598 · morphing and drawer
menus #74–#83, #603 · zoom through a letter `references/hero-and-scroll-scenes/scroll-scenes.md` · letters that gain weight #550 · torn and jagged
edge #260 · marquees of reviews #134 · product card that grows into its page #20, #373.
