# Effects catalogue XVII (#732–#735): seven services sections with ready code

Added 2026-12-17 from a list of seven services sections. Four were not held here and are numbered. Three were held as
instructions only and now have code. **All code, drawings and wording are ours.**

**Ready code, open and copy:** `references/design-terms/demos/services-seven.html`. Change two lists (services, client
types) and every section follows. The moving drawings stand in for your own short muted videos; the file says where they go.

Run in Chromium at 1280 and 390 px, with the Tab key and with reduced motion: no errors, no sideways overflow. Other browsers, real
videos, a real touch screen and screen readers are UNTESTED.

## Which one to choose

| Section | Number | Choose it when | Avoid it when |
|---|---|---|---|
| Playing cards | #732 | 4 to 7 services, a playful brand, the visitor has time | people compare services side by side |
| Oversized list with video | #175 | short names, good footage, a confident studio | the names are long or there is no footage |
| Shuffling deck by client | #733 | the work is better sorted by kind of client than by service | fewer than 3 projects per kind |
| Notepad | #734 | each service has a real quote and two projects | quotes or projects are missing |
| List that makes room for an arrow | #593 | any business; the safest of the seven | never wrong, sometimes plain |
| Crooked cards that push back | #735 | 3 to 6 services, strong colours, video | a serious or very long page |
| Folding list | #588 | 4 to 6 services that fit in one screen together | more than 6: the list no longer fits |

One of these per page. Two scroll-driven ones in a row tire the visitor.

## The four new ones

**732. Playing cards, the next one turns over**:
- Looks like: the services are a deck. You drag the top card away and the one under it, face down until then, turns over and lands in place.
- Build: two faces per card, `rotateY(180deg)` for every card but the first. Release past 90 px, or a quick flick, throws the card out on that side; the next turns to 0 in 620 ms at the same time; after 430 ms the thrown card goes to the bottom, face down.
- Rule: buttons do the same job as the drag, and the full list of names stays beside the deck, so nobody has to go through the cards to find one. `touch-action: pan-y` keeps the page scrolling. One extra press is remembered while a card is flying. Use your own signs in the corners, not the suits.

**733. Shuffling deck by client type**:
- Looks like: a small deck stands in the middle, one card per kind of client. Choose another and the top card slides out and goes under, while the projects around it are pulled in and different ones come out.
- Build: position in the deck is one number `--k` that sets offset, angle and size. The old card plays a short path: out to the side, then under, with `z-index` changing at the far point. Projects shrink towards the centre, change while small (420 ms) and grow back 50 ms apart.
- Rule: normal buttons with the names choose the kind; the deck is the picture, not the only control. On phones the projects stand in two columns under the deck.

**734. Notepad, pages flip up**:
- Looks like: each service is a page of its own colour on a pad. As you scroll, the page lifts from the bottom edge and goes over the binding. Every page holds the service, two projects and what a client said.
- Build: pages lie on each other in a sticky screen. Scroll turns `rotateX(0 → 178deg)` with the origin on the top edge and a far `perspective` (2200 px, nearer looks swollen). The back of the page is a lighter tone without text. The order changes at half way, and each page rests flat for a quarter of its scroll so it can be read.
- Rule: only a real quote with a name; without one leave the place out. Keyboard focus on a covered page's link must scroll that page to the front. With reduced motion the pages stand one under the other. Not the same as a calendar or split-flap: there the digit changes, here the whole page leaves.

**735. Crooked cards that push the last one back**:
- Looks like: big cards in different colours, each with a tilted video. A card rises crooked, straightens as it lands, and the one before it shrinks, darkens and moves away.
- Build: `position: sticky` per card, one scroll reader sets two numbers: `--e` (how far it has arrived: angle −7° to 9° down to 0) and `--b` (how far the next has covered it: scale .91, brightness .6). The video keeps its own 3.5° tilt. Calmer relatives: #134, #467, #469 and recipe 8 in `references/scroll-effects/guide.md`.
- Rule: card height at most 76 % of the screen, text contrast checked on every colour, and a button that pauses the videos.

## Ready code for three that were already here

| Section | Entry | What the code adds |
|---|---|---|
| Oversized list, video preview | #175 | names up to 118 px, the preview follows with a small delay, stays inside the window, opens on keyboard focus too; phones show a small picture on each row |
| Text makes room for the arrow, picture changes | #593 with #175 | text moves 42 px, the arrow takes the place, the new picture rises over the old one with no empty moment |
| Folding list | #588, second version | a plain list in a sticky screen. Each panel is four strips that lean away in turn; height = cosine of the angle, so the edges always meet and the total height of the list stays the same while one folds and the next opens. The names are buttons that go to their panel |
