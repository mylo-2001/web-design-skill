# Effects catalogue X (#583–#605): portfolio sections, services rows, second versions of footers, heroes and menus

Portfolio, footer, hero, services and navigation designs from a written list. Everything here is
written **from a written description**; the studio sites named were not opened for it, so values are our starting
points, not measurements. Technique only: never a studio's copy, images or code.

Entries #596–#605 are **second versions** of patterns other entries already hold. Both stay valid: the older entry is
version A, the one here is version B. Ask for, or pick, one per site.

## Contents
- Shared rules
- A. Portfolio sections (#583–#587)
- B. Services rows (#588–#595)
- C. Second versions (#596–#605)
- Choosing
- Already covered elsewhere

## Shared rules
1. **The plain list is the base.** Projects and services are real links with headings in the HTML; with no JS or under
   `prefers-reduced-motion: reduce` the visitor gets the final, laid-out list or grid with no pin.
2. **Hover reveals are extras.** Put hover effects inside `@media (hover: hover) and (pointer: fine)` and give the same
   result on `:focus-visible`. On touch, the hidden image or text is simply visible, or opens on tap.
3. **Pinned sections** use one ScrollTrigger timeline with `ease: "none"`, about 60–100 % of the viewport height per
   item, and a way past them (a skip link, or short enough). Links to ids below a pin need the fix in
   `references/hero-and-scroll-scenes/scroll-scenes.md`.
4. **Move `transform`, `clip-path` and `opacity`.** Where a row's height must change, use `grid-template-rows: 0fr → 1fr`
   or FLIP (#437), and call `ScrollTrigger.refresh()` after it settles.
5. **Sizes are reserved** (`aspect-ratio`) and the next image is decoded (`img.decode()`) before a transition starts, so
   no swap shows an empty frame.
6. One showpiece per page. Public site only: none of these belong in the app UI, except #594 as a plain accordion.

## A. Portfolio sections (#583–#587)

**583. Photo row with expanding project**:
- Looks like: one horizontal row of project photos that scrolls sideways with a slight parallax inside each frame. Clicking a photo grows it into the project view, while all the others slide down and gather as a small row at the bottom.
- Build: the row is a native horizontal scroller (`overflow-x: auto`, snap `proximity`) or a pinned track; each image is ~115 % wide and shifts −7 % to +7 % with its frame's position (#410). On click, FLIP (`Flip.getState` → change layout class → `Flip.from`): the chosen card goes to the stage, the rest to a bottom thumbnail strip, stagger 20–30 ms, 700–900 ms `cubic-bezier(.76,0,.24,1)`. Title and text fade in after the photo lands.
- Rule: the thumbnails stay clickable and switch the project; Esc or "Πίσω" reverses the same movement to the same scroll position (#43). Update the URL so the open project can be shared. Interruptible: a second click redirects the running FLIP.
- Trap: `object-fit: cover` crops differently at the two sizes. Animate a wrapper and counter-scale the image, or let Flip use `absolute: true` with matching aspect ratios.

**584. Circle selector (clock)**:
- Looks like: the section pins; a dial sits in the centre with the project names or numbers around it, and scrolling turns it like a clock hand from project to project while the photo and title change with it.
- Build: pin for `N × 80vh`; `progress × (N − 1)` gives a float index; the ring rotates `−index × 360/N` deg and each label counter-rotates to stay upright. Snap to whole items (`snap: 1/(N-1)`, 0.2–0.4 s). Images are stacked and switch by rounded index with a crossfade or clip.
- Rule: 5–10 items; fewer look empty, more are unreadable. Labels are buttons that scroll to their item, with `aria-current` on the active one. On phones use half a dial at the edge, or a plain list.
- Related: #280 (radial dial) is turned by hand and changes categories; this one is driven by scroll.

**585. Hotel slider (varying heights)**:
- Looks like: a simple carousel where every slide has a slightly different height; moving on, the heights ease into each other, the title and text animate in and the whole thing feels fluid.
- Build: one carousel engine (`t = i − focus`, as #288–#306). Height is faked with `clip-path: inset(h% 0)` per slide, interpolated by distance from focus (for example 0 % at focus, 8–14 % for neighbours, alternating), so nothing below shifts. Text: line masks (#54), 500–600 ms, 50 ms stagger, starting when the slide is ~60 % in. Drag keeps release velocity (#466).
- Rule: the details carry it: same easing for image, text and counter; the counter uses number flow (#390); the section has a fixed height. Arrows and dots are buttons, no autoplay.

**586. Picture in picture showcase**:
- Looks like: a fullscreen project photo with a smaller picture of the same project in the centre. Switching project, the background and the centre picture both change with a clip effect, slightly apart in time.
- Build: two stacks (background, centre) with the same index. Incoming layer above, `clip-path: inset(100% 0 0 0)` → `inset(0)` in the direction of travel; the centre runs the opposite way or 80–120 ms later; inside each, the image scales 1.15 → 1. 900–1100 ms, strong ease-in-out.
- Rule: lock input to one queued step while it runs, never ignore it entirely. The centre frame needs separation from the background: dim the background 20–35 % rather than adding a border. Title contrast is checked on every photo (#38).

**587. Thumbnail strip showcase**:
- Looks like: another fullscreen showcase, with a small strip of thumbnails at the bottom right. Choosing one changes the background with a soft blur.
- Build: crossfade two layers: outgoing `opacity 1 → 0, blur(0 → 12px), scale 1 → 1.03`; incoming the reverse, 500–700 ms. Blur costs GPU on full-screen images: animate at most two layers, and on phones use opacity only.
- Rule: thumbnails are buttons ≥ 44 px high with the project name as label; the active one is marked by more than colour (ring plus name). Arrow keys move. Keep the strip inside the safe area (#11) and clear of the cookie banner.

## B. Services rows (#588–#595)
All eight are the same content: a numbered or plain list of services, each with a title, one or two lines and a photo.
They differ only in how a row opens. The sites are the user's names for the idea.

**588. Unfolding rows (Graphic Hunters)**:
- Looks like: scrolling down, each service row literally unfolds like a folded sheet.
- Build: each row has `transform-origin: top; rotateX(-90deg → 0)` under a parent `perspective: 1200px`, scrubbed from "top 90%" to "top 45%", with a dark overlay fading from 35 % to 0 to read as a fold. For a two-panel fold, split the row in halves that turn ±90°.
- Rule: the row's space is reserved, so the page does not grow while scrolling. Version seen in their markup: deck drop, #467. Ready code, second version: `references/design-terms/demos/services-seven.html`.

**589. Diagonal entry with scaling rows (Grail)**:
- Looks like: the section arrives on a diagonal, its rows scale into place and the images react to the cursor.
- Build: section edge `clip-path: polygon(0 18%, 100% 0, 100% 100%, 0 100%)` → straight, scrubbed; rows `scale(.86 → 1)` from alternating sides with opacity; images tilt or shift ≤ 10 px toward the pointer (`gsap.quickTo`).
- Rule: only the edge is diagonal. Text stays horizontal and readable throughout.

**590. Horizontally expanding rows (Vooban)**:
- Looks like: each row starts as a narrow band and widens to full width as it scrolls in.
- Build: `clip-path: inset(0 30% round 20px)` → `inset(0 0 round 0)`, scrubbed per row, alternating left and right anchors if wanted. Use clip, not `width`, so the text never re-wraps; hold the text back until the band is ~70 % open. CSS only: `animation-timeline: view(); animation-range: entry 10% cover 45%`.
- Their tile grid is #468.

**591. Vertically expanding rows with parallax (DHK Architects)**:
- Looks like: thin rows open vertically as you scroll and uncover the project photo, which drifts slower than its frame.
- Build: the frame has its full height reserved; the photo opens with `clip-path: inset(42% 0)` → `inset(0)` while the image inside moves `yPercent −12 → 12`. Title sits on the visible band from the start.
- Rule: keep 1–2 open at a time. Good for architecture and interiors, where the photo is the argument. Their one-sentence version is #470.

**592. Dark hover row with hidden image (United Carriers)**:
- Looks like: hovering a row turns its background black and a photo appears that was not there before.
- Build: background through a `::before` with `transform: scaleY(0 → 1)` from the edge the pointer entered (200–250 ms), text colour crossfades to light, the image opens by clip at the right with a slight scale. Exit faster than entry.
- Rule: check contrast in the middle of the change too (#38). Reserve the image slot so the row does not jump. Use the site's own darkest tone instead of pure black. Their scroll index is #471.

**593. Content shift with appearing button (Kaleida)**:
- Looks like: on hover the text moves a little and a button slides in.
- Build: text `translateX(0 → 16–24px)`, button `opacity 0 → 1, translateX(-8px → 0)`, 200 ms ease-out, 40 ms apart.
- Rule: the quietest of the eight and the safest default. The whole row is the link, so the button is a cue, not the only target; on touch and keyboard focus it is always visible. Ready code with an arrow and a changing picture: `references/design-terms/demos/services-seven.html`.

**594. Collapsed rows that open on hover (Estrela Studio)**:
- Looks like: only the titles show; hovering a row opens more about that service.
- Build: `grid-template-rows: 0fr → 1fr`, 300 ms ease-out, text fading in slightly later; hover intent 100–150 ms so passing over the list does not open everything.
- Rule: it must also open by click, tap and Enter, so build it as a disclosure (`<button aria-expanded>` or `<details>`) and let hover be a shortcut. Keep one open at a time and give the list a `min-height`, so the page below does not jump. Their tinted deck is #473.

**595. Hover row with extra images (Griflan)**:
- Looks like: hovering a row enlarges its picture and more pictures of the same service come out beside it.
- Build: the row holds 3–4 small images, one visible; on hover the first scales 1 → 1.6 from the row's edge and the others fan out (`translateX(i × 110%)`, small rotation, 40 ms stagger); siblings dim (#404).
- Rule: load the extra images on first hover intent or when the section nears the viewport, at thumbnail size. Keep them inside the section so they never cover the next title. On touch, show a small swipeable strip. Their grouped index is #474.

## C. Second versions (#596–#605)

| # | Name | Version A (already held) | Version B (below) |
|---|---|---|---|
| 596 | Invisible page change | #372: the next project opens by itself | scroll returns to the overview |
| 597 | Blurred logo footer | #360: the whole mark is blurred | only the half behind the footer blurs |
| 598 | Hover image footer | #362: image for a hovered link | each letter turns into a photo |
| 599 | Animated logo reveal | `references/hero-and-scroll-scenes/heroes.md`: the logo draws itself | letters slide in, logo lifts off |
| 600 | Minimal hero reveal | `references/hero-and-scroll-scenes/heroes.md`: headline lines rise | small logo, swipe, hero fades in |
| 601 | Bold typography reveal | `references/hero-and-scroll-scenes/heroes.md`: masked or scaling type | logo fills the loader, slides up |
| 602 | Abstract video hero | `references/hero-and-scroll-scenes/heroes.md`: video behind the title | video on the right |
| 603 | Layered drawer | #76: panels from the right | layers from the top |
| 604 | Diagonal full screen | #80: only the menu moves | the whole site moves diagonally |
| 605 | Page drop navigation | #82: the menu falls like a curtain | the page drops, other pages show above |

**596. Invisible page change, round trip**:
- Looks like: the overview scrolls with parallax; opening a project changes page without any visible cut, and scrolling on to the end of the case study lands you back in the overview.
- Build: open = shared element (#20): the clicked photo becomes the project's hero with `view-transition-name` or FLIP, then `history.pushState`. End = the last screen of the case study is a copy of the overview at that project's position; when it fills the viewport, swap to the real overview at the matching scroll offset and `replaceState`/`pushState`. Both states must be pixel-identical at the moment of the swap: same image, crop and scroll velocity (Lenis `scrollTo(y, { immediate: true })`).
- Rule: real URLs, titles and focus for every page (catalogue V, section A); Back returns to the overview at the same place; a visible "Όλα τα έργα" link does the same without scrolling. Never trap the visitor in a loop: after the swap, normal scrolling continues.

**597. Half-blurred logo footer**:
- Looks like: a huge, sharp logo sits half above and half behind the footer; the footer blurs only the part it covers.
- Build: the logo is in a wrapper before the footer, pulled down by half its height; the footer has `z-index` above it, a semi-transparent fill and `backdrop-filter: blur(16–24px)`. `@supports not (backdrop-filter: blur(1px))` → a more opaque fill.
- Rule: footer text ≥ 4.5:1 over the darkest and lightest part of the logo. One blurred layer only. The logo is `aria-hidden` when the name is also in the footer text.

**598. Letters that turn into photos**:
- Looks like: the brand name in giant letters; each letter you hover becomes a photo.
- Build: per-letter `<span>` with two layers in one grid cell: the glyph, and the photo. Either the photo fills the letter shape (`background-clip: text; color: transparent`, crossfade) or the letter's box becomes a photo tile (`clip-path: inset(50%) → inset(0)`). 250 ms in, 400–600 ms out so a trail remains.
- Rule: fixed box per letter, so the word never re-flows. Photos ≤ 400 px wide, preloaded when the footer nears. `aria-label` on the word, letters `aria-hidden`. On touch: run one slow pass across the letters once, or leave it static.

**599. Logo letters slide in, then the logo lifts**:
- Looks like: the letters slide into place one by one, then the whole logo moves up and uncovers the site beneath.
- Build: letters `yPercent 110 → 0` (or from the sides) in a mask, 30–40 ms stagger, ~500 ms; then the cover moves `yPercent 0 → −100`, ~500 ms ease-in-out, the logo travelling with it or landing in the header by FLIP.
- Rule: intro rules of catalogues VII and IX apply: the page is already rendered beneath, once per session, skippable, about 1 s plus the exit. Close relatives: #500 (sliced letters), letter assembly in catalogue VII.

**600. Small logo, swipe, hero fades in**:
- Looks like: a little logo movement in the centre, a short swipe across the screen, and the hero fades in.
- Build: logo `opacity/scale .96 → 1` 300 ms → cover `clip-path: inset(0) → inset(0 0 0 100%)` 400 ms → hero content `opacity 0 → 1, y 12 → 0` 400 ms overlapping the swipe.
- Rule: the hero image is loaded and painted under the cover, so LCP does not wait for it.

**601. Logo fills the loader, then massive type**:
- Looks like: the logo fills up on the loading screen, the screen slides up and giant typography greets you.
- Build: two copies of the logo, an outline and a filled one clipped from the bottom (`inset(100% 0 0 0) → inset(0)`), tied to real progress (fonts and hero `decode()`), then the cover slides up 500 ms while the headline's lines rise from masks, starting 150 ms before it clears.
- Rule: if loading finishes at once, skip to the slide; never fake a wait. Related: water fill logo in catalogue VII. Greek headlines are longer: test breaks at each width.

**602. Abstract video on the right**:
- Looks like: text on the left on a calm ground; an abstract looping video occupies the right half.
- Build: grid `1fr 1fr` (or 5/7), video `object-fit: cover` at full height, optionally bleeding off the right edge or with a soft `mask-image` toward the text. Same encoding, poster and pause rules as version A.
- Why choose it: the text sits on a plain colour, so contrast is safe and no darkening layer is needed. On phones the video goes below the headline at a fixed `aspect-ratio`, or becomes the poster.

**603. Layered drawer from the top**:
- Looks like: the menu comes down from the top in several layers of colour, one after another.
- Build: 3–4 full-width panels, `translateY(-100% → 0)`, 70–90 ms apart, 450–550 ms strong ease-out; the last layer holds the links, which rise from masks when it lands. Close in reverse, faster.
- Rule: layers are tints from the site's own palette, not new colours. Shared menu rules (focus trap, Esc, `aria-expanded`) as in the navigation patterns of `guide.md` (#74–#101).

**604. Whole-site diagonal**:
- Looks like: the entire website slides away diagonally and the menu arrives on the same diagonal.
- Build: page wrapper `translate(-30%, 30%) rotate(-4deg)`, menu from `translate(100%, -100%)` to 0 on the same axis and easing, 600–700 ms ease-in-out. At scroll positions below the top, set `transform-origin` to the centre of the viewport, not of the page (`50% calc(scrollY + 50vh)`).
- Trap: a `transform` on the wrapper breaks `position: fixed` and `sticky` inside it and ScrollTrigger pins. Apply it only while the menu is open, keep fixed elements outside the wrapper, and remove it completely on close. On a site that forbids a transformed scroll wrapper, use version A.

**605. Page drops, other pages appear above**:
- Looks like: the current page slides down to the lower part of the screen, and the site's other pages appear above it as previews to choose from.
- Build: page wrapper `translateY(60–70vh)` with a slight scale and rounded top corners; above it a row of page cards (screenshot or key photo plus title) entering from the top with a 40 ms stagger. Choosing a card grows it to full screen (#20/#51), then navigates; clicking the lowered page closes.
- Rule: 3–6 pages, static lightweight previews, never live iframes. Cards are ordinary links. The lowered page is `inert`. The same `transform` trap as #604 applies.

## Choosing
- Few strong photos → #583 or #586. Many projects → #587 or arc carousel (`scroll-effects` 6). A story per project → #596.
- Services people must compare quickly → #593 or #594. Services sold by image → #591, #592 or #595. Only one scrubbed row effect (#588–#591) per page.
- E-shops: product lists stay plain grids. Use these for collections, journal or "about" pages, never between the customer and the cart or checkout.
- Intros (#599–#601): only if the site has no intro yet.

## Already covered elsewhere
| Name in the list | Entry |
|---|---|
| Arc scroll | `scroll-effects` 6 (card arc carousel), #291 lens arc |
| OH Architecture stacking rows | #469, #134 scroll stack |
| Paris by Emily cursor image reveal | #175 hover-reveal list (their cursor label: #472) |
| Frosted glass, background reveal, stretching letters, parallax, staircase footer | #356, #357, #358, #359, #361 |
| Shrinking, expanding, circular hero | `references/hero-and-scroll-scenes/heroes.md` |
| Morphing, top morphing, right side, bottom morphing, serif, minimal top morph, push-down | #74, #75, #77 (pushing the page: #95), #78, #79, #81, #83 |
