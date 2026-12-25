# Effects catalogue XXXVII (#1058–#1064): seven navigations

Seven menus where the way they open is the design. **Where the ideas come from:** a list the user gave on 2026-12-25, with a
few spoken sentences per menu. No site was copied; the code, the drawings and the wording are our own, and the companies in
the demo do not exist.

**Ready code, open and copy** (one file, no library, no network): `references/design-terms/demos/navigations-seven.html`.
Each menu sits in its own small website inside a stage. On a real page `position: absolute` on the menu becomes `fixed`.

## Which one to choose

| The site… | Take |
|---|---|
| has few pages and a strong voice (studio, club, event) | 1058 full screen |
| has several groups with different content each | 1059 morphing panel |
| is one long page | 1060 expanding notch |
| has 8 to 12 links and should stay in view | 1061 top drawer |
| has 3 to 6 pages that look different from each other | 1062 page switcher |
| sells a small family of products | 1063 expanding bar |
| is used mostly on a phone | 1064 bottom floating |

A shop with many categories, a public service or an application takes none of these: see `navigation-by-sector.md`.
One of them per site.

## What all seven share

- The trigger is a `button` with `aria-expanded` and `aria-controls`. Its name changes to "Close" when open.
- The closed panel is `inert` and `visibility: hidden`: otherwise Tab walks through invisible links.
- The page behind gets `inert` while a menu covers it. Escape closes and gives the focus back to the button.
- **Transitions, not keyframes.** Somebody who presses twice quickly turns the menu around half way; a keyframe animation jumps.
- Opening takes 0.6 to 0.95 s, closing about a third less, and the links do not leave one by one: whoever closes wants to go on.
- Links may be pressed from the first moment, also while they are still arriving.
- Reduced motion: the same states without the way between them.
- Measured on one laptop (AMD 780M): in a browser that had just started, the first opening paused once for up to 0.45 s, later ones did not. `will-change` made no difference, so it is not in the code.
- The menu button is part of the picture behind it. Look at it on the busiest place of the page.

### 1058. Full-screen navigation
What: a coloured sheet comes down from the top and pushes the page a little down in front of it.
How: the sheet opens with `clip-path: inset(0 0 100%)` to `inset(0)`; the page moves 16% down with the same curve (`cubic-bezier(.76,0,.24,1)`, 0.95 s) and gets darker; the list inside starts 22% higher, so it travels slower than the edge. The letters rise out of their line 14 ms apart, the lines 70 ms apart.
Small things that make it: "Menu" rolls over to "Close", the two lines become a cross, a pointed-at link rolls its letters once and the others step back, and every link carries one useful fact (time, tide, price).
Rules: letters in separate boxes are read one by one, so the whole word goes into `aria-label`. The header sits above the sheet and changes colour when the edge has passed it. The links that step back keep a readable contrast. Related: #404.

### 1059. Morphing navigation
What: one panel for all menu items. Going from one to the next, its width, height and place change, and the content slides in from the side you are going to.
How: every pane lies at the top left at its natural size; measure it, then set width, height and `translateX` on the panel (0.5 s, `cubic-bezier(.32,.72,0,1)`). The first opening does not morph, it only fades in: morphing from nothing looks like a mistake.
Rules: hover opens after 110 ms and closes after 260 ms, and a click works as well. A click right after a hover must not close what the hover just opened. Tab goes button, its panel, next button. On a phone the width stays and only the height changes. Width and height cost layout; that is fine for one small panel, not for a page. Older, shorter entry: #406.

### 1060. Expanding notch
What: a small black notch at the top edge with the name. After the first bit of scrolling it gets wider, shows the sections, and a marker moves along with the reading.
How: `position: sticky` with height 0, so it takes no room. The width follows a class, not the scroll. The marker follows the scroll: progress in sections times the width of a cell, written once per frame as `transform`. The two inner corners are small radial gradients.
Rules: the links are there for the keyboard even while the notch is small: `:focus-within` opens it. The current section has `aria-current`. Four or five short words, or it does not fit on a phone. Content under the notch needs `scroll-margin-top`.

### 1061. Top drawer
What: a sheet covers only the upper part, the website behind it gets dark, and the links drop into place one after the other.
How: `translateY(-101%)` to 0 in 0.85 s with `cubic-bezier(.32,.72,0,1)`; the dark layer fades at the same time. The links come from 46 px above, 55 ms apart, in reading order: big links first, then both short columns side by side, half a step apart.
Rules: the sheet is as high as its content. A click on the dark part closes it. The order of the entrance is the order of importance; more than about twelve links and the last one comes too late. On closing the links leave together with the sheet.

### 1062. Page switcher
What: the page gets smaller and turns out to be one of several that stand side by side. You choose a page, not a word, and it opens to full size.
How: all pages are laid out next to each other all the time: `translateX(offset × 104%)`. Open is the same row with `scale(.56)`. Choosing changes only the offset, so the chosen page grows from its place without any measuring.
Rules: names under the row, because small pages are hard to read and to reach by keyboard. Arrow keys and swiping look at the next page, a click or Enter opens it. Closed pages are `visibility: hidden` and `inert`. With real pages use pictures of them or `<iframe loading="lazy">` only after the first press; more than six pages: take another menu. For the change of address use the View Transitions API. Related: #367.

### 1063. Expanding bar
What: a bar with the product's name, its price and "Buy". It opens into a panel; name and button move to their new place, everything else arrives around them, and from there one can go through the whole family.
How: name and button are **the same two elements** in both states and only their `transform` changes (the name also grows 2.2×). The rest fades in 160 to 240 ms later. Bar width and height change with the same curve and time, or the button seems to swim.
Rules: "Buy" is on top and can be pressed in both states, always for the product that is shown. Choosing a product changes name, price, picture and the page's colour together. Everything that stays must lie above the panel (`z-index`): in our first version the panel covered the close button and only the keyboard could close it.

### 1064. Bottom floating navigation
What: a bar floating above the lower edge. On opening it becomes the round close button, and the menu grows out of it.
How: the bar goes from 260 to 60 px wide while its words fade out and its two lines become a cross. The menu above opens with `clip-path: inset(100% 36% 0 round 30px)` to `inset(0 round 30px)` and moves up 62 px, so it starts where the bar was. The links come from the bottom up, 45 ms apart.
Rules: the thumb does not move: open and close are at the same place. `bottom: max(22px, env(safe-area-inset-bottom))`. The bar says where you are ("Pitches"). Not together with a cookie bar or a chat button at the same edge. Looks and other bottom bars: N041–N050.
