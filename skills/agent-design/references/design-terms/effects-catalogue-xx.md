# Effects catalogue XX (#779–#798): twenty animated hero sections

Added 2026-12-18 from a list of the user. Every entry is a **whole first screen**: header, headline, one line of text, one
button and one moving idea. Two of the techniques were here already as parts (globe #137 and #756, kinetic rows #738);
here they are complete heroes. **Code, drawings, brands and wording are ours**, no library.

**Ready code, open and copy:** `references/design-terms/demos/heroes-twenty.html`. One hero = its CSS block + its section + its script
block, with the base styles and the helpers.

Run in Chromium at 1280 and 390 px and with reduced motion, and checked for overflow at 320, 768 and 1920 px: no errors.
Every pause and replay button, the prompt box, the calendar file and the page without JavaScript were tried. Other
browsers, real phones and screen readers are UNTESTED.

## Which one to choose

Start from what the visitor must believe after three seconds, not from the effect.

| The visitor must believe | Use | Not for |
|---|---|---|
| This is how the product looks | #783 dashboard rise, #781 floating cards, #796 floating phone, #794 code typing | a product whose screen is not ready |
| I can try it now | #789 prompt box | a form that does not answer |
| Others trust it | #780 logo marquee | fewer than six real clients: show them still |
| It brings a result | #787 chart grow | a number without a source |
| It connects things | #788 orbiting icons, #785 grid beams | one single service |
| It reaches far | #784 globe | one town: use a map |
| There is a lot to choose from | #791 card columns, #798 bento | one product |
| It is an event | #792 kinetic rows, #795 countdown | an offer with no real end |
| It is alive right now | #793 notifications | messages that are made up and shown as real |
| It has two sides | #782 split screen | three or more audiences |
| A mood or a place | #779 orb, #790 shooting stars, #797 waves | a page where people come to do a task |
| Craft and calm | #786 load-in sequence | nothing: it fits almost everywhere |

## Rules for all twenty

- **One idea moves.** The headline stands still and can be read from the first moment. Put it in the HTML as the `h1`.
- The headline appears within 1 s, and everything that enters once is finished by about 1.5 s (the typed code, #794, takes longer, but headline and button are there from the start).
- A loop longer than 5 s has a **visible pause button**, stops out of view and in a hidden tab (helper `loop`, class `.l`).
- Reduced motion: the finished picture, standing still, with nothing missing.
- The button is above the fold at 390 × 800. The moving part goes under or behind the text on phones, smaller.
- Do not paint every frame with `filter`, `box-shadow`, `width` or `top`. Move `transform` and `opacity`, or use one canvas at most 2× dense.
- Real logos, figures, messages and screens only, or the words "sample" beside them. Write the headline for the trade, not "the future of".
- One of these per page. The sections after it stay calm.

## The twenty

**779. Floating orb**: one glossy ball floats in the middle, its colours flow inside, its shadow shrinks as it rises, and it leans a little to the pointer. Build: a circle with `overflow: hidden`, three blurred discs roaming inside, a highlight and an inset shadow on top; 24 px up and down in 6 s. Rule: give it warm or brand colours and real weight; a purple glowing ball on black is the most worn picture of AI. Relative: state orb #109, when it must mean something.

**780. Logo marquee**: a strong still hero, and along its foot a slow strip of client logos that fades at both ends. Build: the list twice in one track, `translateX(-50%)` in about 38 s, mask at the edges. Rule: real clients with permission, one colour, equal optical height. The copy is `aria-hidden`. It stops under the pointer and with the button.

**781. Floating UI cards**: four small pieces of the product float at different depths beside the headline and shift with the pointer. Build: an outer box moves by `--x × depth`, an inner one bobs 4.4 to 6.5 s, so the two never fight. Rule: cards that tell one story (booking, table, message, kitchen), with readable words, never grey bars.

**782. Split screen slide-in**: two halves come from opposite sides, meet in the middle, then the pictures and the two half-sentences arrive. Build: `translateY(-101%)` and `(101%)` to 0 in 0.8 s, `cubic-bezier(.75,0,.15,1)`; on phones one above the other, from left and right. The ground behind has a third colour, or one half seems not to move. Rule: the halves belong to one sentence and one table line. Both sides must be equally true choices; one button for both.

**783. Dashboard rise**: the headline on top, and the product screen comes up from below, lying back, then straightens as you scroll. Build: `perspective: 1500px`; enters from `rotateX(58deg)` to 24°, then scroll takes it to 0° over 40 % of a screen. Rule: a real screen or honest sample data, and text in it that can be read. It is cut by the fold on purpose, so people scroll.

**784. Globe spin**: a dotted globe turns slowly, with routes that light up from town to town; it can be dragged. Build: canvas, 5,200 points by golden angle, kept on land, sorted by `z > 0`; routes are great circles lifted by 22 %. Rule: the demo planet is invented, so take the land from public-domain data such as Natural Earth, and show only places you serve. Scroll-driven version: #756.

**785. Grid beams**: light runs along the lines of a dark grid, turns at the crossings and leaves a short glow there. Build: canvas; each beam walks cell by cell, turns left or right 42 % of the time, never back, and keeps 34 points of tail. Rule: the grid is nearly invisible, and a dark patch stays behind the text. It must mean something: power, data, roads.

**786. Load-in sequence**: the parts arrive in the order they should be read: header, headline line by line, picture from below, text, button, facts. Build: one `--i` per line, masks with `translateY(112%)`, picture with `clip-path`; complete at 1.55 s. Rule: the same easing and direction for all. Nothing waits for a click. If only one thing of this list is used on a company page, use this one.

**787. Chart grow**: the hero is the chart. Bars grow from left to right behind one clear claim, and the second line draws itself over them. Build: `scaleY` from the foot, 45 ms apart; the line is uncovered with `clip-path`, because dashes break on a stretched SVG. Rule: label the axis, name both series, say whose day it is. The claim must be visible in the bars without reading.

**788. Orbiting icons**: icons travel on two rings in opposite directions, upright all the time, round the headline. Build: positions by cosine and sine on an **ellipse** that follows the screen; on phones the rings are wider than the screen, so nothing crosses the text. Rule: 6 to 10 tools people know, with their own marks if allowed. One full turn takes about 39 s.

**789. AI prompt box**: the field is the hero. Examples type themselves until the visitor touches it; small buttons fill it; the answer opens underneath. Build: a real `textarea` with label, the typed example in a separate `aria-hidden` layer, Enter sends and Shift + Enter makes a line, result in `<output>`. Rule: it must answer. Say what happens to the text. Put answers in with `textContent`. Empty, waiting and error have their own words. The demo answers with samples.

**790. Shooting stars**: a night sky with stars that breathe, and a shooting star every 1.4 to 3.6 s over a hill with one lit window. Build: canvas; 260 stars, denser above; each streak 950 ms with a tail that grows and fades. Rule: streaks stay in the empty part of the sky. For places, nights and calm; not as a ready background for software.

**791. Scrolling card columns**: the headline on one side, a tilted wall of cards on the other, the middle column going the other way. Build: three lists, each doubled, `translateY(-50%)` in 29 to 42 s, the wall turned 7°. Rule: real things from your shop or magazine, not the same card again. Behind it the links are still in a normal list further down.

**792. Kinetic type rows**: the name in giant rows that run left and right, the middle one in outline, and a solid block with the facts. Scrolling pushes them faster. Build: one width measured per row, position modulo that width, extra speed that fades in 300 ms. Rule: rows are decoration (`aria-hidden`); date, place and button stand still in the block.

**793. Notifications stack**: messages arrive one by one on top, push the others down, and the oldest slip behind. Build: five elements at most; place by order with `transform`, 550 ms, a new one every 2.3 s. Rule: short messages that show the use, from invented but believable people. Not in a live region, because a screen reader would never stop talking.

**794. Code editor typing**: code is typed, and after each finished line the result beside it changes. Build: 24 to 58 ms per character, 260 ms at the end of a line, colours by one small pattern; the result is real HTML. Rule: under 8 lines, code that really runs, once and not in a loop. There is a way to copy it.

**795. Launch countdown**: giant digits that roll to the next number until a real moment. Build: each digit is a column 0 to 9 moved by `--n` em, tabular figures; time is taken from the clock every second, never counted down by one. Rule: **one fixed date for everybody**; a timer that starts again for each visitor is a lie. Say what happens after zero, offer a calendar file, and tell screen readers the time once a minute.

**796. Floating phone**: a phone with real thickness floats, turns a little to the pointer, and its list scrolls by itself. Build: nine layers 2 px apart with `preserve-3d`, the screen on top, a shadow that shrinks as it rises. Rule: the real app, with text large enough to read at this size. The phone is a picture; the store buttons are beside it.

**797. Layered waves**: five layers of sea move at different speeds in opposite directions, with a small boat between them. Build: SVG paths that repeat exactly every 600 units, width 200 %, moved by half; 14 s in front, 46 s at the back. Rule: near is darker and faster. Something must float in it, or it is only a divider.

**798. Bento build**: blocks fly in from different sides, turned, and lock into a tight grid; the headline is the largest block. Build: the grid is finished in CSS, and each block only has a start (`--fx`, `--fy`, `--fr`) 95 ms apart, with a tiny overshoot. Rule: every block says one different thing. No block exists only to fill a hole. Works once.
