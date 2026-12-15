# Effects catalogue V (#363–#412): page and section transitions, intros, text reveals, buttons, pointer, galleries

Harvested 2026-12-09 from the public previews of details.so Inspo (3,451 clips from 771 sites) and Vault (77 items).
Only patterns NOT already in catalogues I–IV, `footers.md` or `hero-and-scroll-scenes` are listed; an entry that
extends an older one names it. Every entry was seen in preview frames. The build notes are inferred from those frames:
no source code was read (the Vault code is paid and was not fetched). Motion values come from `emil-design-eng`, not
from these clips: press feedback 100–160 ms, dropdowns 150–250 ms, modals and drawers 200–500 ms, stagger 30–80 ms,
ease-out on enter and exit, exit faster than enter. Source slugs are `details.so/inspo/<slug>` or `details.so/vault/<slug>`.

## Contents
- Rules for this catalogue
- A. Page transitions (#363–#373)
- B. Section boundaries and pinned scenes (#374–#379)
- C. Intros as brand moments (#380–#385)
- D. Text reveals (#386–#389)
- E. Numbers, media and surfaces (#390–#393)
- F. Buttons (#394–#400)
- G. Pointer, hover and menus (#401–#407)
- H. Galleries and carousels (#408–#412)
- I. Conventions by style and industry
- Where these fit

## Rules for this catalogue
- **Public site only** unless "app UI: yes" is stated. The app UI keeps motion functional (`emil-design-eng`: frequency decides).
- **One of a kind per site**: one page-transition family, one section-boundary treatment, one text-reveal mode (#149, #342).
- **Reduced motion**: every entry below has a static or crossfade fallback. Write it before the animated version.
- **Real content first**: text stays real text (split copies `aria-hidden`), links stay real links, and numbers exist as text.
- **Pinned scroll and fragment links**: pin spacers are added after the browser's jump to `#id`, so
  a link lands short. After `ScrollTrigger.refresh()`, re-scroll to the target's current position, and give targets
  `scroll-margin-top` for the fixed header.

## A. Page transitions (#363–#373)
Shared build: the View Transitions API (`document.startViewTransition`, or cross-document `@view-transition { navigation: auto }`
with `::view-transition-old(root)` / `::view-transition-new(root)` keyframes). Fallback: Barba.js or Swup on multi-page sites,
or a router hook in an SPA. On arrival, move focus to the new `<h1>`, update `document.title`, and announce the new title.
Keep the whole switch under ~1 s and each overlay leg in the 200–500 ms band. Never flash white between pages (#316).
Under reduced motion use a plain crossfade or nothing.

- **#363 Blur-fade page** (vault page-transition-01/02). The old page fades while blurring (and optionally greys); the new page fades in,
  optionally rising 8–16 px. The quietest family member and the safest default. app UI: yes (as a ≤200 ms crossfade only).
- **#364 Overlap with parallax** (vault page-transition-03). The new page slides up over the old one; the old one dims and moves up more slowly.
- **#365 Angled overlap** (vault page-transition-05, -12). As #364, but the incoming page's leading edge is skewed or diagonal
  (`clip-path: polygon()`), so both pages share a diagonal seam. Extends #80 from menus to pages.
- **#366 Blinds** (vault page-transition-04). N horizontal strips, each clipping the new page at its own offset, open with a staggered `scaleY`.
- **#367 Shutter, cover then reveal** (vault page-transition-06). Dark slats close over the page; navigation happens while the screen
  is covered; the slats then open on the new page. The covered moment hides the load.
- **#368 Staircase shutter** (vault page-transition-07). As #367, but the blocks sweep horizontally with a stepped edge (per-column delay).
- **#369 Inset clip-reveal** (vault page-transition-08). A hairline appears, grows into an inset rectangle, then fills the page:
  `clip-path: inset(50% 0 50% 0)` → `inset(30% 20%)` → `inset(0)`, in two stages.
- **#370 Framed card swap** (vault page-transition-13). The current page shrinks into a rounded card on a dark backdrop, the next card
  slides up beside it, then grows to full bleed. Related to #95 (off-canvas page-as-card), applied to navigation.
- **#371 Dropping sheet** (inspo itsasidejob). A coloured sheet with a shaped (toothed or blocky) bottom edge drops from the top,
  carrying the new page and pushing the old one down. Back navigation reverses it. #82 is the menu version.
- **#372 Endless case study** (inspo studio-onto). At the end of a project the next project's title and image scroll in and become
  the next page, with no button: `history.pushState` on threshold plus a real "Next project" link as fallback.
  Extends #308 ("Next stop") with the automatic continuation.
  Second version: #596 in `effects-catalogue-x.md` (scroll returns to the overview).
- **#373 Media to hero across pages** is already #20 (shared element). Listed only so a search for "page transition" finds it.

## B. Section boundaries and pinned scenes (#374–#379)
Scroll-scrubbed and decorative. Content stays readable at every scroll position; under reduced motion it is a plain boundary.

- **#374 Column cover** (vault section-transition-02). 4–6 solid columns rise with a stagger to cover the boundary between sections.
  Modes: centre-out, shuffled order, cover-then-pull-back, reveal instead of cover.
- **#375 Pixel-block cover** (vault section-transition-03). A grid of square blocks (≈20 across; fewer = chunkier) in mixed tones of
  one hue covers or reveals in random order. Related to #183 tile-flip and #217 pixelate.
- **#376 Shutter slats** (vault section-transition-04). Horizontal slats (≈16) close or open with scroll; the section version of #367.
- **#377 Card joins the grid** (inspo pda-b82df6). A full-bleed hero image with its title shrinks into a card that lands as the first
  cell of a scattered project grid (FLIP inside a pinned section). Extends the "Shrinking hero" scene.
- **#378 Shrink into a marquee gap** (inspo realevate). The full-bleed image shrinks to a small centred card while a giant title
  scrolls horizontally behind it, the card sitting in the gap between words. Extends #180.
- **#379 Scroll accordion strips** (vault accordion-strips). A pinned section: sticky text on the left changes title per step; on the
  right a vertical stack of image strips where the active one expands and the rest shrink to slivers; a progress ring marks the step.
  #294 is the horizontal, click-driven version.

## C. Intros as brand moments (#380–#385)
`references/hero-and-scroll-scenes/hero-anatomy.md` rule 8 still governs: a preloader plays over content that is already rendered,
lasts about 1 s, never gates content, plays once per session, and can be skipped. The clips that run 3–10 s and block the page
are examples of what NOT to copy. Each intro below ends on the real hero, with the real `<h1>` in the DOM from the start.

- **#380 Wordmark splits into the hero** (inspo casamomo). The two words of the logo slide apart to the edges; between them the hero
  video opens in a rounded frame (`clip-path: inset(… round)`) that expands to full bleed; the words stay in the corners as the h1.
- **#381 Frame plus counter becomes the hero** (inspo mvplogistics). A small centred video frame with a 0→100 counter (real progress
  only, #44; tabular numbers, #8); at 100 the frame scales to full bleed and becomes the hero.
- **#382 Photo deck intro** (inspo doemedia). A stack of tilted photo cards shuffles between "A × B"; the last card becomes the hero.
  #293 riffle deck is the in-page version.
- **#383 Layout draws itself** (inspo oddcommon). The grid's horizontal rules draw first (`scaleX` 0→1, staggered), then the text
  rises from masks (#54). Reads as "the page is being typeset"; cheap and calm.
- **#384 Lights on** (inspo wawww). A product is lit out of black, then the camera settles into the hero. Cheap version: a video or
  still with `filter: brightness()` from 0.
- **#385 Sliver to full bleed** (vault hero-01; flip-book variant hero-section-3). An image starts as a thin vertical sliver, widens
  into a portrait card, then fills the hero, followed by the headline. The load-time sibling of #181 (which runs on scroll).

## D. Text reveals (#386–#389)
Split with SplitText or a small splitter; drive with ScrollTrigger (`once` or scrub) or IntersectionObserver; keep the
original text for screen readers. Pick ONE reveal mode per site (#149). Reduced motion shows the final text.

- **#386 Colour wave** (vault text-reveal-03). An accent band (e.g. red into orange) travels across the characters: letters behind
  it are full colour, letters ahead are dim. Per-character colour from distance to a moving head index (window ≈6–10 characters).
- **#387 Strip / highlighter reveal** (vault text-reveal-04, inspo heimdallpower). A solid block crosses each line left to right,
  then retracts to the right, revealing the text; staggered per line. `::after` with `scaleX` 0→1 (origin left), then 1→0
  (origin right), text opacity switching at the midpoint. Variants: reversed, vertical. Doubles as a real highlight. app UI: yes,
  as a static highlight on the single key figure of a report.
- **#388 Gradient sweep** (vault text-reveal-06). A vivid multi-stop gradient sweeps across selected words, then settles to the body
  colour: `background-clip: text` with an oversized gradient and animated `background-position`.
- **#389 Own-letter scramble** (vault text-reveal-05). The line first shows an anagram of its own letters, then settles. Because the
  letters are the same, width and colour stay stable, unlike random-glyph scrambles (#29, #259).

## E. Numbers, media and surfaces (#390–#393)
- **#390 Number flow (odometer)** (vault number-flow). Each changed digit rolls vertically: one masked 0–9 column per digit,
  `translateY(-n × 1em)`, tabular numbers, and the width animates when the digit count changes. Use cases: a live counter,
  a monthly/yearly price switch, a slider value, a countdown. A11y: `aria-live="polite"` on a visually hidden final value;
  columns `aria-hidden`. Differs from #131 count-up and #168 stepped ticker. app UI: yes (KPI changes, price toggles).
- **#391 Custom video player** (vault media-01). A pill opens a modal player; the scrub bar has chapter marks and shows a thumbnail
  plus chapter title on hover; volume expands from its icon; speed, picture-in-picture and fullscreen controls. A11y: the scrub bar is
  `role="slider"` with `aria-valuetext` ("0:50, Filtering"), arrow-key seeking, a captions track, Esc closes and focus returns.
  app UI: yes (training videos).
- **#392 Progressive blur edges** (vault blur-01). Content blurs more and more toward the top and bottom of a scroller: 4–8 stacked
  layers with increasing `backdrop-filter: blur()`, each masked to a band with `mask-image`, `pointer-events: none`. #72 masked
  scroll edges fades opacity; this blurs. Mind the cost on long lists. app UI: yes (sticky headers over scrolling tables, sparingly).
- **#393 Screen-edge glow** (vault aurora-glow). A multicolour glow inside a rounded frame around the viewport: an inset
  `box-shadow` or masked gradient on a fixed `pointer-events: none` layer; palettes crossfade. Use it only as an AI "working"
  state, alongside #109/#173. As ambient decoration it is an AI tell (#335).

## F. Buttons (#394–#400)
Hover and press feedback stay in the 100–160 ms band; a per-letter roll staggers at the low end of 30–80 ms. The label is real text
(`aria-label` when the visible text is split). Everything works with `:focus-visible` too, and touch devices get the plain state.

- **#394 Letter roll** (vault button-01). On hover each letter is replaced by a copy rising from below, staggered left to right:
  two stacked copies in an `overflow: hidden` box, each letter `translateY(-100%)`. Works on links too.
- **#395 Arrow detach** (vault button-02). A dot separates from the end of the pill and grows into its own circle with an arrow while
  the pill tightens; it merges back on leave. Use it on one CTA only (#326: an arrow on every button is an AI tell).
- **#396 Directional fill** (vault button-04). The fill enters from the bottom on hover and leaves through the top on hover-out:
  a pseudo-element from `translateY(100%)`, exiting to `-100%`. Extends #170.
- **#397 Arrow shift** (vault button-05). The leading arrow slides out, the label shifts, and an arrow slides in on the other side.
- **#398 Goo button** (vault button-06). Pill and arrow circle joined by a gooey neck that stretches as the circle separates: an SVG
  goo filter (`feGaussianBlur` + `feColorMatrix` alpha threshold) on the shape layer only; text stays outside the filter.
- **#399 Hover scramble** (vault button-03). The label scrambles into tinted random glyphs and settles left to right; fixed width
  so nothing jumps. #29 and #259 are the non-hover versions.
- **#400 Dot becomes square** (inspo itsasidejob). The leading dot morphs into a rounded square on hover and back (`border-radius`
  plus scale). A quiet detail that pairs with #52.

## G. Pointer, hover and menus (#401–#407)
Pointer effects only under `(hover: hover) and (pointer: fine)`. None of them may be the only sign that something is clickable.

- **#401 Hover-flip card row** (inspo emblematica). A row of tilted cards; each turns over on hover AND focus (`rotateY(180deg)`,
  `backface-visibility: hidden`) to show its description. The back face must be readable without the animation.
- **#402 Cursor-following label** (inspo casamomo). A small pill ("Details ↗") trails the cursor over cards (`pointermove` + lerp).
  The card's own link and text remain the real affordance.
- **#403 Fan spread on hover** (inspo truus). Overlapping fanned cards; neighbours move apart and the hovered card straightens.
  Extends #289 peacock fan.
- **#404 Dim the siblings** (inspo pda; vault footer-1, morphing-navigation). Hovering one link in a list dims the others:
  `ul:has(a:hover, a:focus-visible) a:not(:hover, :focus-visible) { opacity: .4 }`. Works in footers, menus and indexes. app UI: yes,
  in long side menus, at a mild opacity.
- **#405 Pixel / ASCII cursor wake** (inspo pheratech; vault ascii-cursor). The cursor leaves a glow quantised to square cells or
  ASCII characters that decays each frame (canvas buffer, travel gate #148). Combines #135 trails with #139 glyph fields.
- **#406 Shared morphing menu panel** (vault navigation-01, flood-navigation). One dropdown panel serves all top-level items and
  morphs its size between them; the flood variant fills the panel with a full-bleed image per tab and crossfades links and image.
  Extends #75/#87/#96. Per #74, keep the panel inside the 150–250 ms dropdown band.
- **#407 Sliding indicator in a vertical menu** (vault section-03, morphing-drawer). An inverted pill (or a round chevron bubble
  for rows with children) slides between hovered rows of a drawer menu; submenus open inline or as a second floating card.
  The vertical sibling of the sliding tab indicator.

Small detail worth keeping (inspo emblematica): a full-screen menu whose backdrop colour changes on every opening, from a fixed
palette of brand colours.

## H. Galleries and carousels (#408–#412)
- **#408 Card unfold** (vault card-unfold). Scroll-scrubbed: a full-bleed photo shrinks into a card, splits into 4 tilted slices,
  and each slice flips (`rotateY`) to show a numbered coloured card. Each slice shows its part of the image via `background-position`;
  front and back faces use `backface-visibility: hidden`.
- **#409 Infinite 2D gallery** (vault infinite-gallery). A grid of images draggable in any direction that wraps forever (modulo
  positioning on both axes, drag inertia); a click zooms the image into a lightbox (FLIP) while the rest dim. Provide a normal,
  keyboard-reachable list as well. #220 is one axis only.
- **#410 Inner-image parallax carousel** (vault parallax-carousel). In a draggable carousel the image moves against its frame
  (an oversized image translated opposite to the track) for depth without 3D.
- **#411 Concave cylinder carousel** (vault cylindrical-carousel). Cards on the inside of a 3D cylinder, so the edge cards turn
  toward the viewer. #302 and #304 are the convex outside view.
- **#412 Mosaic zoom-out** (vault mosaic-reveal-scroll). A full-bleed photo zooms out to become the centre tile of a collage grid.
  The reverse of #261 (collage assembles inward).

## I. Conventions by style and industry
Observed in the tagged Inspo previews. These describe what the field does; they are not prescriptions. Pick the style itself
with `site-style-director`.

- **Brutalist**: black ground, uppercase grotesk with ©/symbol marks, dot-matrix or pixel loaders, greyscale video, small mono labels.
- **Corporate / SaaS**: cream or dark ground, bento cards with one dark and one bright accent card, plain rise-in cards, mega-dropdowns.
- **Editorial** (the most common tag): large serif or grotesk, asymmetric grids, scroll-lit statements (#180), image-led heroes.
- **Experimental**: WebGL, cursor play. The 404 page is where sites experiment most (7 of 8 tagged 404s are Experimental).
- **Luxury / real estate**: serif capitals on black or deep green or purple, night photography, cylinder galleries, contextual zoom.
- **Playful / food**: pills, stickers, tilted cards, pink or lime, handwritten accents, chunky capitals, marquees.
- **Retro / dev tools**: dot grids, ASCII, colour-block glitch, mono boxes.
- **Industrial**: road and fleet video, grey with one red accent, technical drawings, highlighter reveals (#387). Closest to G&V.
- **Studio / portfolio / music / fashion**: the most intros and page transitions. These are the sectors where #363–#385 belong.
- **Architecture**: cream, small grotesk, large photography, image carried between pages (#20), scattered project grids (#377).

## Where these fit
- Public sites: A, B, C, D, F, G, H. Pick one item per family.
- app UI: only #363 (as a short crossfade), #387 (static highlight), #390, #391, #392 and #404. The rest are showpieces.
