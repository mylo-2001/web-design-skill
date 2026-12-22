# Effects catalogue XXXI (#968–#977): ten pieces with a material you can feel

Fur, fire, torn paper, ice, crumpled sheets, cloth, brass, leaves, steel and a moving belt. The ideas were seen on
21st.dev on 2026-12-22, in public previews only. **Code, drawings, layout, names and wording are ours.** No component
page was opened and no code, text, title or image was taken. Every entry names the component that gave the idea. The
licences of those components were not checked, so build from the behaviour described here, not from their source.

**Ready code, open and copy:** `references/design-terms/demos/plus-ten.html` (#968–#977, one file, no library, no network). Shops,
prices and people in it are invented.

UI timings follow `emil-design-eng`: press `scale(.97)` in 160 ms, `--eo` = `cubic-bezier(.23,1,.32,1)` for things that
arrive. Scene timings belong to the scene.

## Shared rules

- **One of these per page.** Each is a main signature effect. Two together compete.
- **The result comes first, the show second.** Undo, total, notice and order are set by the press. The animation only
  plays on top, so leaving the page half way never leaves a half state.
- **Objects that hold still are pictures.** Lock, caliper, bonsai, window, village and dishes were rendered once with
  our own small path tracer over signed distance fields and embedded as WebP: 15 pictures, 6 to 98 KB each. Only what
  changes is live. On a real site use photographs or your own renders in the same way.
- **One loop per piece.** It runs while the step function returns `true`, the piece is on screen and the tab is visible.
  When a piece leaves the screen, a one-shot effect is finished at once: phones scroll away from it all the time.
- Canvas scale is capped at 2, at 1600 px wide for the frost. Setup waits until a piece is within 700 px of the screen,
  then for an idle moment.
- **The first WebGL context is the slowest thing here:** the browser itself took 175 to 500 ms on the test PC. Ask for it
  while the visitor reads a question (#969) or in idle time, never in the click that should show fire.
- Do not ask for `COMPILE_STATUS` right after compiling: the question waits for the compiler. Compile, poll
  `COMPLETION_STATUS_KHR` every 30 ms, draw then. Long drawing work is cut into short pieces with idle time between.
- Reduced motion: end states at once, no loop. Nothing is hidden.
- Every target is at least 44 px. Hover always has focus and tap beside it.

## Which one to choose

| The page should… | Take |
|---|---|
| end warmly, with something to touch | 968 brushable fur footer |
| delete something and make the undo obvious | 969 burn-away confirm |
| make a discount felt, to the cent | 970 coupon into the total |
| slow people down in front of one picture | 971 frosted glass |
| reveal a short word or a set of rules | 972 crumpled paper |
| carry one notice without covering the page | 973 roller blind notice |
| explain password rules while typing | 974 lock pins |
| show a year of a habit | 975 year as a bonsai |
| guide through one long text | 976 section caliper |
| let people browse up to ten dishes for fun | 977 sushi belt menu |

### 968. Brushable fur footer
What: the end of the page is one continuous pelt with the shop's name dyed into it. A stroke combs the hair the way
you drag, it stays combed for some seconds and then settles. Three pairs of eyes in the fur follow the pointer.
Use: toys, wool, pets, sweets, a studio with humour. Not: banks, health, or a footer people need for finding an address
quickly.
How:
- Hair is instanced: one triangle strip of 14 points per hair, a root every 4.9 px (4.1 on phones), sorted from top to
  bottom so lower hair covers upper hair. Lengths 46 and 34 px.
- The comb is a small texture, 160 × 56, with direction x, y and strength. A stroke writes a soft spot of 46 px radius
  (34 on phones). The vertex shader bends each hair towards it: `mix(growth, comb, strength × .93)`.
- Memory: every cell holds for 5 s after the last stroke, then fades over 2.6 s. That pause is the whole effect.
- Tufts: hairs share a point per 17 px cell and lean towards it at the tip. Without it the pelt looks like grass.
- The name is a mask, not a layer: it only changes the hair's colour and shortens it by a third, which keeps the letters
  readable. Use a name of four or five letters on phones.
- Light: hair shines across its direction (`sqrt(1 − dot(T, H)²)` to the power 26). Combed areas turn light or dark by
  themselves.
- Eyes sit between two layers of hair. Hair near them grows away and is cut at the rim, so they look set in.
Links stay normal links above the fur. Two buttons, "Comb it smooth" and "Ruffle it", do the same for the keyboard.
Phone: `touch-action: pan-y`, so a sideways stroke combs and an upward one scrolls.
Reduced motion: strokes and buttons work and stay; nothing settles by itself, eyes jump to the pointer.
Traps: a random direction per hair is noise; let slow noise turn whole areas. Do not keep the loop alive for the eyes.
Tested: a stroke combs only its own path; still combed 1.2 s later; fully settled and asleep about 8 s after; eyes turn both ways;
the button combs everything; 60 fps. Control: untouched, no loop.
Nearest: #937 fuzzy critters (single creatures with bodies that lean and blink; here one surface that keeps strokes),
#702 cupboard footer.
Idea seen on 21st.dev: <https://21st.dev/@systra-tools/components/living-fur-footer>, 2026-12-22; our own code and design.

### 969. Burn-away confirm
What: a sheet asks "Burn this sheet?". On yes it burns from one corner like paper: scorched band, glowing edge, flames,
sparks. A heap of ashes stays in its place with an Undo that runs the fire backwards.
Use: deleting notes, drafts, archived mail, a goodbye page. Not: legal records, other people's work, or lists where
people delete dozens in a row.
How:
- Two steps. The question opens in the sheet and focus goes to "Keep it".
- State first: the item is marked deleted, the sheet hidden, the message sent, then the fire plays.
- **Undo has no clock.** It stays until "Sweep up the ashes" is pressed. The heap marks the place and takes the focus.
- Fire: one distance field F = distance from the corner + noise − progress. F below 0 is gone, 0 to .02 glows, up to .085
  is charred, up to .24 is brown. Flames look up the same field 13 times below the pixel, so they rise from the
  edge and nowhere else. 2.1 s, progress to the power 1.25.
- The words burn too: the browser's own text positions are read with a `Range` and drawn into the texture.
- One WebGL canvas is shared by all sheets and copied into a 2D overlay 36 px wider than the sheet, 96 px above.
- Undo: the same field backwards in 1.05 s without flames.
Announce the delete in a live region and say how long undo lasts.
Phone: sheets in one column, same fire.
Reduced motion, or no WebGL: sheet and ashes swap at once; undo is identical.
Traps: a five-second toast is not an undo. A burn that starts everywhere looks like a filter; start in one corner.
On a server, delete on sweep, or after a stated number of days.
Tested: keep, burn, leave the screen in mid fire, return after 4 s, undo by keyboard and tap, sweep; message and focus after each.
Control: nothing burns alone.
Nearest: #646 undo with a burning fuse (there the time runs out), #290 page peel, #459 glass shatter.
Idea seen on 21st.dev: <https://21st.dev/@louisstudios/components/burn-confirm>, 2026-12-22; our own code and design.

### 970. Coupon into the total
What: press "Use this coupon" and the printed ticket cracks into 110 pieces. They fall on the total, and each one takes
its own cents off. The last piece lands on the exact price.
Use: checkout, a voucher page, gift cards. Not: a discount the shop may still refuse. Ask the server first.
How:
- **Whole cents everywhere.** 15 % of 11385 is `Math.round(1707.75)` = 1708. Every piece carries `floor(1708 / 110)` = 15,
  the first 58 carry 16. The total is `full − landed`, so it can never miss.
- Say what the coupon covers. Here the items, not the delivery.
- Cracks: a grid of 11 × 5 with shaken points, each cell cut along one diagonal. All pieces are cut from a picture of the
  real ticket, text and barcode included.
- .16 s crack, then pieces leave from the bottom row up. Each flies .62 to .96 s on a curve that rises a little
  first, tumbles and shows its pale back. The target is measured in every frame, so scrolling does not break it.
- A landing piece leaves a thin ring and pushes the total down 3 px.
- The live region speaks once, with the final total. Never let it read the falling numbers.
"Take it off again" restores the price at any moment, also in mid fall.
Phone: ticket above, receipt below. The press scrolls the total into view first, otherwise people miss the point.
Reduced motion: ticket gone, total changed.
Traps: float money. A counter that runs on its own clock and not on the pieces. Confetti that lands nowhere.
Tested: pieces add up to 1708; the total only falls and ends at 10272; undo in mid fall; leaving in mid fall ends exact; total on
screen at 390 and 320 px. Control: total still.
Nearest: #953 chores that burst into minutes, #459 glass shatter, the scratch voucher in catalogue XXVIII.
Idea seen on 21st.dev: <https://21st.dev/@kedhareswer/components/coupon-dust-checkout>, 2026-12-22; our own code and design.

### 971. Frosted glass
What: a window grown over with ice ferns. Behind it, three houses with lights on, only as colour. The pointer is a warm
hand: it melts a path, drops run down, and the ice grows back from the edges in about 20 s.
Use: winter offers, hotels, a slow opening picture. Not: over text or anything people need. It has to be a bonus.
How:
- Two numbers per cell on a 200 × 120 grid: ice and water. Pointer radius 11.5 % of the height, strongest in the middle.
- Freezing is not a timer. Each cell moves towards the average of its neighbours and grows faster beside ice, so the
  hole closes from its rim as real frost does.
- Ferns are drawn once into a height map. In the shader its slope bends and lights the view, and its height decides which
  parts melt last. The edge of the clear area gets feathery for free.
- Behind ice: a blurred copy from mip levels plus the picture's own colours. That is why red, yellow and green glow
  through before anything is wiped.
- Drops: up to 7, .03 to .34 of the height per second, each melts a thin trail.
Alt text describes the picture. "Breathe on the glass" clears the middle, "Let it freeze" closes it, arrow keys move the hand.
Phone: `pan-y`, so sideways wiping melts and the page still scrolls.
Reduced motion: wiping works, but nothing drips or freezes again.
Traps: plain blur reads as a broken image; frost needs structure. An even fade back looks like opacity, not ice.
Tested: wiping, freezing again, both buttons, arrow keys, 60 fps at 1280 and at 390 with a device scale of 3. Without WebGL the clear picture
is shown. Control: stays frozen and draws nothing.
Nearest: #225 hand behind the glass, #222 frosted glass glow, #356 frosted glass footer, #140 glass blocks (all of them CSS blur).
Idea seen on 21st.dev: <https://21st.dev/@rama/components/fancy-frost-glass>, 2026-12-22; our own code and design.

### 972. Crumpled paper
What: five balls of paper in a row. Press one and it opens into a sheet with a large letter. Together they read DRAFT.
Press again and it is thrown back.
Use: writing, workshops, "what we rejected" stories, a short word of 4 to 7 letters. Not: long text, or a headline
people must read at once.
How:
- Each sheet is a mesh of 34 × 42 cells. 26 random planes fold it, twice: every point beyond a plane is mirrored back. As
  the planes move outwards the sheet opens along real straight creases, which a noise bend cannot do.
- Flat facets: the normal comes from screen derivatives, so one crease has two clean tones.
- A small part of the fold stays when open (.034). A perfectly flat sheet looks like a new object.
- Spring: 30 / 9.6 to open, 46 / 13 to close, 90 ms between sheets for "Open them all". The ball gives by 10 % on hover.
- The shadow changes from round to square only between 42 and 95 % of the opening.
The buttons carry the content: `aria-label="Sheet 2, letter R: Read it aloud"` with `aria-pressed`. The rule is
printed under each ball in both states.
Phone: rows of three and two.
Reduced motion: ball or sheet, no movement between.
Traps: if the letter shows on the ball, there is nothing to reveal; if nothing shows, nobody knows it is paper with
print. Let a dark corner peek out.
Tested: one press opens one sheet; open all; space closes; loop asleep after. Control: balls stay shut.
Nearest: #952 sealed letter sign-up, #290 page peel.
Idea seen on 21st.dev: <https://21st.dev/@kedhareswer/components/crumpled-paper-reveal>, 2026-12-22; our own code and design.

### 973. Roller blind notice
What: a window with a view and a rolled-up blind. Pull the red bead and the cloth comes down with the notice on it. The
room gets darker and the sun shows the window bars through the cloth. Pull again and it rolls up.
Use: holiday closing, a sale, one short notice on a home page with a strong photograph. Not: legal or urgent
messages, those must be visible without a pull.
How:
- One spring for the blind (58 / 10.5 down, 44 / 12 up). At the end stop it bounces 18 % and the cloth swings: `rotateX`
  with its own slow spring.
- The cord is an SVG path with round dots (`stroke-dasharray: 0 8.5`) and three points: roller, middle, bead. The
  middle lags behind, so the cord bends.
- While pulling, the cloth follows the hand (150 px of pull is the full way). Released above 44 px it goes on, below that
  it returns. A tap or Enter does the same as a pull.
- Cloth: weave from alternating pixels, two noise directions, darker under the roller, window bars as soft shadows.
- The words are HTML on top, clipped by the roller, and `visibility: hidden` while up.
`aria-expanded` sits on the bead, the live region reads the notice, "Roll it up" on the cloth gives focus back to the bead.
Phone: the picture is 480 px high, the text keeps clear of the cord.
Reduced motion: up or down at once.
Traps: `touch-action: none` belongs on the bead only. Do not lower it by timer. A visible button beside the picture is
needed, because not everybody will try the cord.
Tested: button, Enter, a 20 px pull (nothing), a 90 px pull by mouse and finger, page does not scroll meanwhile, text inside
the cloth and clear of the bead. Control: stays up.
Nearest: #950 lamp that lights the room (also a cord), #846 zipper reveal, #702 cupboard footer.
Idea seen on 21st.dev: <https://21st.dev/@deliverwebsite/components/roller-blind-announcement-bar>, 2026-12-22; our own code and design.

### 974. Lock pins for a password
What: a brass padlock cut open. Five sprung pins, one per rule. Typing lifts the pins whose rules are met to the shear line.
At five the line lights up and the shackle opens.
Use: sign-up, vaults, admin access. Extends #33 (list the rules first, tick them while typing). Not: sign-in, where the rules
are none of the visitor's business.
How:
- **The rules are a text list with a tick and a hidden "met" or "not met".** The lock is `aria-hidden`. It repeats the list and
  never replaces it.
- One pin is one rule, not one fifth of a score. Rule 4 can be met before rule 2.
- Rules: 12 characters or more, a capital and a small letter, a number, a symbol or a space, no obvious word. Letters are tested
  with `\p{Lu}` and `\p{Ll}`, so Greek counts. Length helps most; follow your own policy and check known leaks on the server.
- Key pins have different lengths, so their tops only line up when all are lifted, as in a real lock.
- The spring is squeezed by `scaleY` from its top end, 520 ms. The shackle moves only after the last pin.
- The submit button is never disabled. A press with rules missing says which ones and puts focus in the field.
The password stays in the field: `type="password"`, `autocomplete="new-password"`, no log, no storage, no copy in the page.
A show button is left out here; add one if your policy allows it, it helps people who mistype.
Phone: lock above the form. It may scroll away while typing; the list is what counts.
Reduced motion: pins and shackle jump.
Traps: blocking paste breaks password managers. Announce the count of pins, not every letter.
Tested: five inputs give 0, 1, 2, 4, 5 pins; an obvious word drops one; pins measured at the line; after sending, the password is not
in the page, storage, address or console. Control: pins still.
Nearest: #33 show password rules.
Idea seen on 21st.dev: <https://21st.dev/@aashirzayd/components/tumbler-password>, 2026-12-22; our own code and design.

### 975. A year as a bonsai
What: a small tree in a pot. Twelve branches are the months, from the lowest to the top. Every day of practice is a leaf, larger and
darker for longer days; a day off is a bare bud.
Use: habits, training, learning, open-source work, a year in review. Not: comparing exact values. The table does that.
How:
- Trunk, pot and moss are one picture. Only leaves are drawn, on twelve known branch tips.
- Leaves sit in three rows per branch, back to front, days from left to right. Position is by date, never random, so a
  gap in the tree is a gap in the month.
- Two scales for one value: size .29 to .48 of a unit, and three greens (under 30, 30 to 59, 60 minutes or more). Buds are drawn,
  otherwise a lazy month looks like missing data.
- Growing: 75 ms per branch and 18 ms per day, 1.8 s in all, when the year changes.
- A month button, or a click on its leaves, fades the other branches to 26 % and writes the numbers.
**The twin is a real table** with caption, column and row headers, 12 × 31 days, days and minutes per month. The first
column stays in place when it scrolls sideways.
Phone: tree on top, months in two rows of six.
Reduced motion: the tree is simply full.
Traps: do not sell a bare tree as failure. Keep the picture's light and the leaves' light on the same side.
Tested: 212 leaves for 212 days in 2025, another count for 2024, month choice, table numbers counted. Control: no loop at rest.
Nearest: #667 year ruler, the calendar heat map in the chart entries (better for spotting weekdays).
Idea seen on 21st.dev: <https://21st.dev/@aashirzayd/components/commit-bonsai>, 2026-12-22; our own code and design.

### 976. Section caliper
What: a steel caliper lies across the top of a long text. Its jaws hold the part you are reading: their distance is that
part's length, their position is where it sits in the whole. A red needle shows how far you are.
Use: guides, manuals, long reports with 4 to 8 parts of different length. Not: short pages or more than 8 parts.
How:
- The scale is reading time, not pixels: words / 200 per minute, one mark for 5 s. Pictures and screen width then do
  not distort it.
- The current part is the last one whose top has passed a line 28 % below the bar.
- Two springs: the fixed jaw 210 / 25, the sliding jaw 150 / 20. It arrives a little later, as if pushed by a thumb. The
  needle follows scrolling directly.
- The marks are links to the parts. They scroll there and move the focus; the bar's height is added so the heading stays free.
- Text above the scale: "2 of 5: Measure the top" and "50 s, 34 % read".
It is a `<nav>` with links and `aria-current="location"`. Each link's name holds the number, title and reading time.
Phone: numbers move into an even row of five under the caliper, 44 px high. At their true places they would be 28 px apart.
Reduced motion: jaws jump, scrolling jumps.
Traps: a label under the sliding jaw cannot be read; put the names below the beam. Do not hijack the wheel.
Tested: each link brings its part under the bar and the jaws match the word counts within .4 %; follows backwards.
Control: page still, jaws still.
Nearest: #667 year ruler, #638 slider whose ruler bends over the knob, a table of contents with a progress line.
Idea seen on 21st.dev: <https://21st.dev/@nikolas-sapa/components/scroll-caliper>, 2026-12-22; our own code and design.

### 977. Sushi belt menu
What: eight dishes ride round a wooden counter on a dark belt. Pick one and it glides to the front with name, price and an Add
button. Ordered plates stack up beside the total.
Use: sushi bars, tapas, tasting menus, a small collection. Not: the only menu, or more than ten dishes.
How:
- One angle moves everything. Position is an ellipse, size .60 at the back to 1 in front, order by depth. One turn takes
  52 s: slow enough to read and to hit.
- The belt's 56 slats turn with the same angle, otherwise plates slide on it.
- Dishes are small renders of 400 × 280 px. Plates keep their colour: the rim gives the price, as in the real thing.
- Picking stops the belt and turns the shorter way round in .35 s plus .28 s per radian. A mouse on a dish or keyboard focus
  also holds the belt.
- "Stop the belt" is always visible. Things that move longer than 5 s need it (WCAG 2.2.2).
- **A plain list below has every dish, price and Add button.** It works without looking at the belt.
- Money in whole cents; the live region says "Prawn added. 3 plates, €10.80."
Phone: the belt is 330 px high, the dish's name and button sit under it.
Reduced motion: the belt stands; "Next plate" moves it by one.
Traps: dishes that must be caught; pause on hover alone (a finger does not hover); order numbers only in the picture.
Tested: speed, stop, pick, next, order and removal in cents, same prices in the list, asleep off screen and in a hidden tab, 60 fps.
Control: after stop nothing moves.
Nearest: #904 diagonal conveyor, scene 052 in `references/design-terms/scene-library.md` (plates on a straight belt).
Idea seen on 21st.dev: <https://21st.dev/@dhxwhy/components/sushi-conveyor-menu>, 2026-12-22; our own code and design.

## What was run
Chromium on Windows, 2026-12-22, on the final file: 512 checks in 12 runs, each under a minute. 1280 px (92), 390 px touch (87),
320 px touch (86), reduced motion at 1280 (84) and at 390 touch (81), no WebGL at 1280 (82). They cover what each entry lists
under "Tested", plus: no sideways scroll, every control at least 44 px and named, no text under 14 px, canvas scale
at most 2, no console message, no network request. Page width was also checked at 768, 900, 1024 and 1920.
Text contrast was measured on screenshots at 1280 and 390 px, before and after using the pieces: lowest 4.62 to 1, disabled
buttons left out.
Speed on one desktop PC (AMD Radeon 780M, Direct3D 11): burn 55 to 61 fps, frost, paper, blind, leaves, belt and fur 58 to 61.
**One check is not stable:** our own code should not block the page for more than 200 ms. It took 150 to 200 ms in most runs, at
load; one run on the busy computer showed 830 ms and six repeats did not. Waiting for the browser to start WebGL comes on
top, 175 to 500 ms, once 1.06 s in that same busy run.

UNTESTED: Firefox, Safari, real phones, slow devices, screen readers, forced colours, 200 % zoom, a lost WebGL context, printing,
and undo against a real server.
