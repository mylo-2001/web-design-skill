# Effects catalogue XXXIV (#992–#1012): seven text, seven scroll and seven team sections

Twenty-one pieces in three sets. **Where the ideas come from:** a list the user gave on 2026-12-23, one or two sentences
per piece, with one company named (Apple, for the masked headline). The original sites were not named and were not
looked up. So this describes **what was asked for**, not how somebody's site is built. Code, pictures, characters,
names and texts are ours.

**Ready code, open and copy** (one file each, no library, no network):

| Set | Demo |
|---|---|
| Text #992–#998 | `references/design-terms/demos/text-scroll-seven.html` |
| Scroll #999–#1005 | `references/design-terms/demos/scroll-seven.html` |
| Team #1006–#1012 | `references/design-terms/demos/team-seven.html` |

The same list also asked for image sections, services and testimonials. Those exist already: #872–#878 in catalogue XXIII,
#175 #588 #593 #732–#735 in XVII, #767–#771 and #773 in XIX.

## Which one to choose

| The page must… | Take |
|---|---|
| break a calm page with one loud line | 992 scatter type |
| give one short sentence energy, once | 993 highlight flicker |
| go from a full film or photo to a headline | 994 masked headline |
| go from a headline into a coloured section | 995 fly through |
| make people read a paragraph to its end | 996 colour sweep |
| explain what an acronym stands for | 997 collapsing title |
| show a playful brand, with four to eight words | 998 elastic type |
| show three to five services with one good picture each | 999 pinned carousel |
| sell travel, delivery, anything that flies | 1000 flyover |
| lead to one action in the middle of a page | 1001 expanding card |
| tell three short steps over one picture | 1002 stepped transition |
| give a first screen depth at almost no cost | 1003 parallax hero |
| tie a gallery to the features under it | 1004 travelling photo |
| reveal one number that matters | 1005 media scale |
| present a small team without photos | 1006 illustrated avatars |
| let personality show, up to eight people | 1007 featured profile |
| show that the team belongs together | 1008 group shot |
| list many people, find one quickly | 1009 directory |
| the safe choice for four to twelve people | 1010 staggered grid |
| three to seven partners who are the product | 1011 portrait slider |
| close an "about" page with a smile | 1012 parallax line-up |

**At most two pinned pieces on one page, never one right after the other.** 996, 1003, 1007, 1009 and 1010 are quiet enough for any site.

## Rules for all of them

- **One scroll reader for the whole page.** It turns the way through a tall section into one number from 0 to 1, and calls only
  the sections near the screen. The section is tall (260 to 460 vh), its content is `position: sticky`. The page's own scroll is never taken over.
- Everything is a function of that number. So it runs backwards by itself, a reload in the middle is right, and nothing piles up.
- Sizes are measured once and again on resize and when fonts are ready, never inside the frame.
- `svh` and not `vh` for the pinned screen, or a phone's address bar cuts the bottom.
- The end of a section rests: the movement finishes at 75 to 95 % and the visitor gets a moment to read.
- Split text is `aria-hidden`; the full sentence stands beside it for screen readers, or as `aria-label` on the heading.
- Reduced motion: normal height, no pin, everything visible in its final place.
- **Decode the pictures before they are needed** (`img.decode()` after load). Without it the first pass stalls on each large picture.

# A. Text

### 992. Scatter type
What: one huge line crosses the screen while you scroll. Each letter drops from above or rises from below and lands in the line.
How: the line moves by `translateX` from 72 % of the screen to its own end. A letter's progress depends on **where it is on the screen**, not on time: it starts at the right edge and has landed 44 % of the width later. Odd letters come from below, even ones from above, with a tilt up to 24° that ends at 0.
Phone: same, letters 31vw with a floor of 9rem. Traps: `letter-spacing` below −.06em makes letters collide; measuring positions while transforms are on.

### 993. Highlight flicker
What: words light up like marker strokes in several colours and go out again, in waves; then the sentence stands in full white.
How: one `animate()` per word with its own keyframes, order from `(i*7+3) % n`, so it looks random and is always the same. Two waves of about 700 ms, then one from left to right.
Rules: **no word lights more than twice in a second and a word is a small area**, which keeps it away from flashing. It plays once when half of it is in view, with a button to repeat it. Before the end the text is dim but readable (contrast 6 or more).
Not: long text, serious news, more than once per page.

### 994. Masked headline
What: a full-screen film or photo. The letters of a word close in around it until the picture is only inside the word, and the word is the headline of the next section.
How: a canvas above the picture is filled with the page colour and the word is **cut out** (`destination-out`). Size runs from "one stroke covers the screen" to 1. The scale is a power, `max^(1-e)`, so the speed looks even; a linear scale rushes at the end.
The point to zoom at is **found, not guessed**: draw the word small, look for the roomiest point of ink (distance transform), aim there. Works for any word, font and language.
Why canvas: `mask` or `mix-blend-mode` on text scaled 60 times is blurred or slow. Canvas draws the letters sharp at each size.
Rules: a heavy font, 5 to 12 letters. The real `<h3>` lies in the same place, transparent, so it can be read and selected. With a film: `muted playsinline`, a pause button and a poster.

### 995. Fly through
What: the opposite. The word grows until you are inside a letter; its colour is now the background, and the next section stands on it.
How: the same function without the cut. **When the stroke covers the screen, fill the whole canvas**: a small miss leaves a corner of the old colour. The next text comes only after that.
Rule: letter colour = background of the next section, exactly the same value.

### 996. Colour sweep
What: a paragraph in grey fills with a green gradient, word by word.
How: each word has two backgrounds clipped to the text: the gradient with `background-size: calc(var(--f)*100%) 100%`, and grey below. `--f` runs from 0 to 1 with an overlap of 1.4 words.
Rules: the grey itself has contrast 4.5, since people read ahead. Add `padding-bottom: .12em` or the tails of g and y are cut. Take the count to `n + 1.4`, not `n`, or the last word never fills.
Nearest: scroll-lit paragraph (XVIII), which changes brightness only.

### 997. Collapsing title
What: five words, one per line. All letters except the first of each fade, and those five fly together: HERON.
How: the short form stands in place, invisible, and is only measured. Each initial moves from its own box to that box with a small arc, 18 ‰ of the scroll apart.
Rules: only for a real acronym. `aria-label` holds both, the long and the short form.

### 998. Elastic type
What: four rows of words fill the screen. While you scroll, one word swells and its neighbours give way.
How: rows share the height, words share the width; shares come from sine waves of the scroll. **Each word is scaled to fill its box exactly**, with the real ink box from `measureText` (`actualBoundingBox…`), not the line box, so the gaps stay even.
Rules: capitals, a very heavy font, short words. It is a poster, not a text to read: the sentence stands in a hidden heading.

# B. Scroll

### 999. Pinned carousel
What: text on the left, pictures passing on the right, and the text always belongs to the picture in front.
How: the track rests on each picture for about a third of its way (`t = k + ease(…)`), so nobody stops between two. The picture inside each frame moves a little against the frame.
Rules: old text leaves in 140 ms, **then** the new one enters; at the same time they are unreadable. Phone: text above, pictures below at 76 % width, so the next one shows.

### 1000. Flyover
What: the view pulls back from a landscape, clouds pass, then a plane crosses and wipes in the next section behind its wings.
How: landscape 2.3 → 1.02. Five clouds start large and near and become small, each on its own part of the scroll. The next section lies on top with a `clip-path: polygon()` whose edge **has the angle of the wings** and follows the plane, so the edge is never seen as a line.
Pictures: plane and clouds are drawn by us, with transparency. For another trade take another thing that can wipe: a truck, a brush, a wave.
Rules: 460 vh is the limit. A dark area lies behind the headline.

### 1001. Expanding card
What: a small card in the corner of a calm section grows into a full-screen call to action; then the page goes on.
How: the card is full-size from the start and cut with `clip-path: inset(… round …)`. No layout, and the text does not wrap again. The title is scaled and moved to the middle of the visible part.
Rules: the link appears only when the card is at least 86 % open, and is not reachable before. One per page.

### 1002. Stepped transition
What: the picture stays, three lines are lit one after the other, then the next section rises as a staircase.
How: 8 columns (5 on phones), each `scaleY` from below with a delay by position. Neighbours overlap by 1 px against hairlines.
Rules: lines that are not lit still have contrast 3 as large text. Darken the photo (`brightness(.4)`), not the text.

### 1003. Parallax hero
What: headline and background leave at different speeds.
How: picture +16 % of the scroll, headline +52 %, both `translateY`. The picture is 112 % high so no edge shows.
Rules: the difference is the effect; above 60 % the headline seems stuck. The cheapest of all: about 10 lines.

### 1004. Travelling photo
What: one photo leaves the gallery and becomes the main picture of the features under it.
How: gallery and features leave an empty place each. The photo is **one element** above both, blended between the two measured boxes. Width and height change, not scale, so the crop stays right. A 5° tilt in the middle.
Rules: both places have the same proportions. Reduced motion: it switches place at the half.

### 1005. Media scale
What: the frame closes faster than the picture in it shrinks, then the frame folds to a line and a huge number stands there.
How: frame `inset()` from 0 to 62 % width, picture 1.35 → 1. Then top and bottom meet while the number grows from .82 to 1.
Rules: only a **true number with its source and period**. Ours says on the page that it is made up.

# C. Team

**The seven people are drawn by our own shader and do not exist.** For a client use real photos with permission, or have
their people drawn in one style. Never show generated faces as staff. All seven sections work with cut-out photos on a transparent ground.

### 1006. Illustrated avatars
What: the team stands close as one group. As you scroll each one becomes small and takes the place in front of the own name.
How: the list is the real layout. The group is only a transform on the same pictures, from their feet (`transform-origin: 50% 100%`), one after the other. Lines and names arrive with them.
Rules: seven rows must fit in one screen: more people need another section.

### 1007. Featured profile
What: a row of narrow panels; the chosen person takes six times the width and gets room for a few words.
How: `flex-grow` 1 → 6.4 in 700 ms, text after 280 ms. Each panel is a button with `aria-expanded`; arrow keys go round.
Phone: panels stand under each other, 76 px with face and name, 430 px open.

### 1008. Group shot
What: one picture fills the screen. Choose a person: the light stays on that one, the rest goes dark, the text is on the picture.
How: invisible buttons lie over the people, placed from the picture's own coordinates with the same maths as `object-fit: cover`. The dark layer is one radial gradient that moves.
Phone: the picture slides so that the chosen person is in the middle; two buttons go to the previous and the next.
Rules: names are always visible, not only on hover. **After changing the photo set the seven positions again.**

### 1009. Directory
What: a plain list with a fine hover; a click opens a drawer with portrait, words and facts.
How: a real `<dialog>` with `showModal()`: focus stays inside, Escape works, focus returns to the row. In 500 ms, out 220 ms.
Rules: the page behind does not scroll. On phones the drawer is the full screen with a 48 px close button.

### 1010. Staggered grid
What: normal cards, each column a step lower. On hover a round button rises, opens to "Say hello", and its plus turns.
How: the button's width opens with `grid-template-columns: 0fr → 1fr`, so no width is written by hand.
Rules: touch screens have no hover: there the round button is always visible. The whole card is the button.

### 1011. Portrait slider
What: full screen, the own office behind. The old person shrinks and is cut away from one side, the new one comes in larger from the other.
How: two `clip-path: inset()` that meet on the same line, plus scale .84 and 1.28 → 1. The office moves 1.6 % per person.
Rules: a new press finishes the running change first, so five quick presses never leave two people. Buttons, arrow keys and swipe. A dark gradient under the name, since clothes can be white.

### 1012. Parallax line-up
What: people rise from below at different speeds and sizes, overlap, and end in one row.
How: far people are small and slow, near ones large and fast; all feet end on nearly the same line.
Rules: name tags must not cover each other in the end state. Phone: rows of two, three and two, not one crowded row.

## What was run, in one place

Playwright with Chromium on Windows, on the computer's own graphics chip. **393 checks, all pass**, in six settings: 1280 × 800, 1920 × 1080,
390 × 844 and 360 × 640 with touch, and reduced motion at two sizes. Among them: letters land within 2 px of the acronym; the zoomed letter covers
every measured point; the travelling photo equals both places within 2 px; no gap at the edges of the parallax; the profile text fits for all
seven people; the light is on the chosen person; the drawer returns focus; fast presses leave one person; layout shift 0; no sideways scroll; no
errors, no request. Three copies with faults put in on purpose failed the matching checks.

Contrast behind the text, worst 2 % of the points, at 390, 1280 and 1920 px: small text at least 4.5, large at least 3.
Time per frame while scrolling the whole page: median 16.6 ms, 95 % under 19 ms, on an AMD
Radeon 780M at 1280 × 800. **In a freshly started browser the first pass had single stalls of 0.1 to 0.7 s**, once 1.2 s, while it prepared
pictures and graphics code; they stayed when the clouds or `will-change` were removed, and the second pass had none.

**UNTESTED:** Safari and Firefox, real phones, weak graphics chips, screen readers, high-contrast mode, browser zoom, right-to-left pages, Greek
headlines in 992, 994 and 995 (the code does not depend on the language), real films instead of pictures, and photos of real people.
