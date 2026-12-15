# Effects catalogue VIII (#464–#499): motion hacks, services sections, everyday site patterns, surface details, background materials, playful 404 pages

Added 2026-12-10 from three lists the user named (10 animation hacks, 5 UX laws, 10 "services section" studio
references), a second batch of 20 everyday UI patterns a third batch of 9 surface details a fourth batch of 15 background designs and a fifth of 7 playful 404-page patterns. Only what no design skill held yet is numbered here;
everything else is mapped in "Already covered elsewhere" at the end. Motion values come from `emil-design-eng`.
Every entry: `prefers-reduced-motion: reduce` → the final state with no movement.

## Contents
- A. Motion hacks (#464–#466)
- B. Services-section references (#467–#474)
- C. Everyday site patterns (#475–#483)
- D. Surface details (#484–#487)
- E. Background materials (#488–#492)
- F. Playful 404 pages (#493–#499)
- Already covered elsewhere

## A. Motion hacks (#464–#466)

**464. Shake on error**:
- Meaning: a short horizontal shake of a field, a code input or a whole form when the input is rejected, like a head shaking "no".
- Rule: only after a submit or a completed entry is rejected (wrong code, wrong password), never while typing. `translateX` only (no rotate, no scale), 2–3 small swings of 4–8 px, about 240 ms (#143; never above ~400 ms). The shake never carries the message alone: the text from #42 appears with it and focus stays in (or moves to) the field.
- How: `@keyframes shake{0%,100%{transform:none}20%,60%{transform:translateX(-6px)}40%,80%{transform:translateX(6px)}}`; add the class, remove it on `animationend` so it can replay. Reduced motion: no shake, the error text and `aria-invalid` only.

**465. Instant theme switch**:
- Meaning: when the user toggles light/dark, every colour changes at once instead of each element fading at its own transition speed.
- Rule: theme changes are instant. Components that have `transition: background-color/color/border-color` must not animate during the swap, or the page "melts" unevenly. The toggle control itself may animate (#118); the page does not. First paint is #208.
- How: add a class that kills transitions, swap the theme, force a style flush, remove the class on the next frame:
  `root.classList.add('no-transitions'); root.dataset.theme = next; getComputedStyle(root).opacity; requestAnimationFrame(() => root.classList.remove('no-transitions'))` with `.no-transitions *, .no-transitions *::before, .no-transitions *::after { transition: none !important }`. (`next-themes`: `disableTransitionOnChange`.)

**466. Velocity springs (gesture handoff)**:
- Meaning: when a drag or swipe is released, the spring that settles the element starts with the speed the finger had, instead of from zero.
- Rule: the release must look continuous: no stop-then-start. The target (snap point, open/closed, next slide) is chosen from the projected position (`x + velocity × ~0.2 s`), so a fast flick goes further than a slow drag; a fling still moves at most one slide (#143). Owner of the principle: `emil-design-eng` (springs keep velocity when interrupted; velocity-based dismissal).
- How: track pointer velocity from the last ~50–100 ms of samples; on release `animate(x, target, { type: "spring", velocity, bounce: 0 })` (Motion), or GSAP InertiaPlugin / `Draggable` with `inertia: true` and `snap`. Clamp the velocity so one wild flick cannot overshoot. Reduced motion: jump to the target.

## B. Services-section references (#467–#474)

Patterns read from each studio's live markup, CSS and inline scripts on 2026-12-10 (not from screenshots, so
colour and feel are not judged). Technique only, in our own words: never their copy, images or code. A services
section answers "what do you do?": the list must stay readable as plain text (headings + short lines) with the
effect switched off.

**467. Deck drop on scroll (Graphic Hunters)**: a pinned section; four numbered service rows (number · title ·
tags · one sentence · image) start stacked, and as you scroll each later card drops in from above with a small
rotation pivoting from its top-right corner (-5°, -10°, -15°), while a dark layer on the card beneath fades in.
How: sticky wrapper + GSAP ScrollTrigger timeline, scrubbed, `from({ yPercent: -100·n, rotate: -5·n, transformOrigin: "right top" })`
per card plus a `.dark` overlay `opacity` tween. Fallback: the rows simply listed.
Row version: #588 in `effects-catalogue-x.md` (unfolding rows).

**468. Self-drawing icon tiles (Vooban)**: services as 4 equal tall tiles in a grid (alpha 1 px border via
`color-mix`, title top, small arrow button bottom, the whole tile one link with an `sr-only` label). On hover a
large line icon behind the text draws itself (`stroke-dashoffset` from its length to 0, slow ease-out), and
disappears instantly on leave (transition 0 s out). How: SVG icon in a background layer, `--stroke-dasharray`
per icon. Calm and reusable: app UI-capable for a settings or modules index.
Row version: #590 in `effects-catalogue-x.md` (horizontally expanding rows).

**469. Sticky stage stack (OH Architecture, process page)**: six stages, each a full-width block (huge index
number, uppercase heading, balanced paragraph ≤ 54ch, a wide image). Every block is `position: sticky; top: 0`,
so the next one slides over the previous; each carries a black overlay (starts at opacity 0) and `perspective`
for a slight depth effect as it is covered. Same family as scroll stack (#134); this version uses full-height
blocks on a black ground. Motion script is external and was not read: the sticky stack and overlay are verified,
the exact tween is not.

**470. Services as one sentence (DHK Architects)**: no list at all. A small label column ("services") at 1/8 of
the grid and one sentence in the other 7/8 naming the disciplines, under a short values list ("we … stay curious,
collaborate …"). The pattern: for a firm with few, well-known disciplines, a sentence beats cards. How: a 1 + 7
column grid; no motion needed. Fits brands whose restraint is the message.
Row version: #591 in `effects-catalogue-x.md` (vertically expanding rows with parallax).

**471. Three-column scrollytelling index (United Carriers, /services)**: left, a sticky full-height index of the
service names (hover darkens, active one inverted); middle, a sticky full-viewport image stack where all images
share one grid cell and the next is revealed by `clip-path: inset(var(--clipPath) 0 0 0)` driven by scroll;
right, the long content list (title, one-line promise, icon, body text, a button that fades in when the item is
active). The section background switches to dark via a colour transition. How: CSS sticky + one scroll-progress
variable per item; index items are links to the item anchors. Good for 6–12 deep services.
Row version: #592 in `effects-catalogue-x.md` (dark hover with hidden image).

**472. Cursor label over offer cards (Paris by Emily)**: the offers are a few large cards with looping video
(here: city experiences). Over an active card the cursor gains a small card containing a marquee of the card's
label (text duplicated for a seamless loop); targets switch it with `data-cursor-marquee-status="active"`.
How: one fixed element moved with `transform` (lerp), text set per target from a data attribute; hidden on touch
and keyboard focus — each card has its own visible title and focus style. Built with GSAP (Observer, Draggable,
Inertia) and Lenis.

**473. Card deck with line reveal (Estrela Studio)**: desktop (≥ 1100 px) stacks the numbered services (title +
number on one line, paragraph, image) as absolutely positioned cards in a fixed-height container, each a step
darker in the same warm neutral (four tints); the active card's paragraph rises line by line (`.line-inner`
translateY → 0, 1.2 s, 60 ms between lines) while inactive text sits at 50 % opacity. Below 1100 px the cards
fall back to a normal stacked list. Tints from one hue are a neat, calm way to separate cards without borders.
Row version: #594 in `effects-catalogue-x.md` (collapsed rows).

**474. Grouped service index with sub-lists (Griflan)**: three groups (Branding, Digital, Motion), each heading a
link to its service page and followed by 6–10 short sub-services. The plain list is kept in an `sr-only` block
while the visible version is drawn by script (not verified — it needs a rendered page). Lesson that is verified:
when a section is visually rendered by script or canvas, keep the real heading + list in the DOM for screen
readers and search.
Row version: #595 in `effects-catalogue-x.md` (extra images on hover).

Not entered: **Grail** (grail-app.com is a 3D app landing page with quests, stats and guilds; no services section
was found) and **Kaleida** (kaleida.com now redirects to an education product page; the studio site could not be
identified). Nothing was written for them.
Since 2026-12-15 both have an entry written from a written description, not from the sites: #589 and #593 in
`effects-catalogue-x.md`.

## C. Everyday site patterns (#475–#483)

**475. Site search**:
- Meaning: a search field that finds products, pages and articles across the site.
- Rule: a visible field (not only an icon) on desktop; results on a real URL (`/search?q=`) so back and sharing work; accent-, case- and typo-tolerant (Greek τόνοι, greeklish); suggestions after 2 characters as a combobox (#14); the no-results page offers a spelling fix, popular categories and the clear-search action (#47); the query stays in the field.
- How: `<search><form role="search"><input type="search" name="q" enterkeyhint="search">`; normalise both sides with `s.normalize('NFD').replace(/\p{Diacritic}/gu,'').toLowerCase()`; debounce 150–250 ms; result count in `aria-live="polite"`. In-app variant: live search #240.

**476. Contact button**:
- Meaning: one obvious way to reach a person.
- Rule: present in header or footer on every page and close to where people get stuck (product questions, checkout help, order tracking). The label names the channel ("Καλέστε μας", "Στείλτε email"), with hours or reply time. A floating button only on mobile, never over the primary CTA, the cookie banner or a bottom bar.
- How: real `tel:`/`mailto:`/form links, `env(safe-area-inset-bottom)` for a floating one; hide it on the payment step and while the on-screen keyboard is open.

**477. Cookie banner**:
- Meaning: the consent prompt for non-essential cookies (GDPR / ePrivacy).
- Rule: nothing non-essential loads before consent; "Απόρριψη όλων" is as easy and as prominent as "Αποδοχή όλων"; no pre-ticked categories; settings by category; a footer link reopens it. A bar or corner card, not a wall over the content; it takes no layout space (no shift, #10) and does not steal focus.
- How: tag scripts `type="text/plain" data-category="analytics"` and enable them after consent; Google Consent Mode v2 with everything `denied` by default; store the choice with a date and a version.

**478. FAQ section**:
- Meaning: answers to the questions customers actually ask, on one page or under the related content.
- Rule: questions in the customer's words, grouped, most asked first; each answer complete with a link to the full policy; several items can be open at once; each question has its own link (`id`); add a filter when there are more than ~15. `FAQPage` structured data only for text that is visible on the page.
- How: `<details name?><summary>` (no `name` if several may stay open); `hidden="until-found"` so in-page find opens it; open the item that matches `location.hash`; smooth height with `interpolate-size: allow-keywords` or the grid `0fr → 1fr` trick (#83).

**479. Back to top button**:
- Meaning: a shortcut to the top of a long page.
- Rule: only on long pages (more than ~3 screens), shown after the visitor has scrolled about 2 screens; bottom corner, ≥ 44 px, never covering content or another floating control; it moves focus to the top, not only the scroll.
- How: `<a href="#top" aria-label="Επιστροφή στην αρχή">` targeting the skip link or `<h1 tabindex="-1">`; with Lenis `lenis.scrollTo(0)`; instant under reduced motion.

**480. "Updated on" dates**:
- Meaning: the date a page's content last changed (policies, guides, prices, shipping terms).
- Rule: shown on legal, policy and guide pages ("Τελευταία ενημέρωση: 3 Δεκεμβρίου 2026"); it changes only when the content materially changes, never on every deploy; policies keep a short change log.
- How: `<time datetime="2026-12-03">` formatted with `Intl.DateTimeFormat('el-GR', { dateStyle: 'long' })`; `dateModified` in the page's structured data.

**481. Print stylesheet**:
- Meaning: CSS that makes pages people print (order confirmation, invoice, care guide, policies) come out clean.
- Rule: hide navigation, footer, banners, buttons, video and decoration; black text on white; external link URLs printed after the link; cards, table rows and figures never split across pages; headings stay with their text.
- How: `@media print { nav, footer, .cookie, button, video { display:none } body { color:#000; background:#fff } a[href^="http"]::after { content:" (" attr(href) ")" } tr, figure, .card { break-inside:avoid } h2, h3 { break-after:avoid } }` + `@page { margin:15mm }`; `print-color-adjust: exact` only on the logo. Orphans/widows: #6.

**482. Skip to content link**:
- Meaning: the first focusable link on the page, jumping past the header and navigation to the main content (WCAG 2.4.1).
- Rule: first in the tab order, visible when focused, text "Μετάβαση στο περιεχόμενο"; the target is `<main id="main" tabindex="-1">` with `scroll-margin-top` equal to a sticky header's height.
- How: `.skip{position:absolute;left:8px;top:-100px} .skip:focus{top:8px}` (high contrast, above the header's `z-index`).

**483. UTM tracking**:
- Meaning: `utm_source`, `utm_medium`, `utm_campaign` (+ `utm_content`, `utm_term`) query parameters that tell analytics where a visit came from.
- Rule: only on links that point INTO the site from outside (newsletters, ads, social posts), never on internal links (they overwrite the real source). One lowercase naming scheme kept in a shared sheet. No personal data in UTM values. The canonical URL carries no UTM parameters.
- How: `<link rel="canonical">` without query parameters; capture the values on landing (after consent, #477) into `sessionStorage`, attach them to the order server-side for attribution, optionally `history.replaceState` to clean the address bar.

## D. Surface details (#484–#487)

**484. Matched icon weight**:
- Meaning: an icon's stroke looks as heavy as the text beside it, so icon and label read as one unit.
- Rule: one icon set per product with one stroke width per size; next to 14–16 px regular text use ~1.5 px strokes, next to bold or large text 2 px; icon height ≈ cap height (or 1–1.25 × the font size) and aligned as in #7. Never mix outline and filled styles in one row except for the selected state (#45).
- How: icons as `currentColor` SVG with `stroke-width` from a token (`--icon-stroke: 1.5`); Lucide/Phosphor accept a stroke/weight prop; keep `vector-effect: non-scaling-stroke` off so strokes scale with the icon.

**485. Blurred modal depth**:
- Meaning: the page behind an open modal or sheet is dimmed and slightly blurred, so the dialog reads as a layer above it.
- Rule: dim first, blur lightly (4–8 px): the blur is a depth hint, not a way to hide content. One blurred layer at a time (GPU cost, #222); the backdrop fades in with the dialog and out faster (#60). Fallback where `backdrop-filter` is unsupported or under `prefers-reduced-transparency`: the dim alone.
- How: `dialog::backdrop { background: oklch(0.2 0.02 60 / .35); backdrop-filter: blur(6px) }`; animate with `@starting-style` + `transition: overlay .2s allow-discrete, display .2s allow-discrete, opacity .2s`. Never blur the dialog itself.

**486. Dynamic viewport units**:
- Meaning: `svh` (smallest viewport: mobile browser bars shown), `lvh` (largest: bars hidden) and `dvh` (follows the bars as they move); `100vh` on mobile equals `lvh` and hides content under the bars.
- Rule: full-screen heroes and sticky panels use `100svh` (stable, never covered); full-screen overlays and menus that must fill exactly use `100dvh`; avoid `dvh` on large scroll-linked layouts because it changes while scrolling and causes reflow/layout shift (#10). Same for `svw/dvw` and `*vi/*vb`.
- How: `.hero { min-height: 100vh; min-height: 100svh }` (fallback first); `.menu { height: 100dvh }`; drop JS `--vh` hacks.

**487. Multiply blending for product photos**:
- Meaning: a product shot on a white background placed on a tinted page with `mix-blend-mode: multiply`, so the white turns into the page tint and the object seems to sit on the page.
- Rule: only for photos shot on pure white/near-white with no white inside the product that must stay white (white candle wax, white labels, glass highlights darken too — check each); only on light tints (on dark backgrounds multiply turns the photo black); keep the image's real background for zoom and in the cart if it looks wrong. Better long-term: cut-outs (transparent WebP/AVIF) or photos shot on the brand tint.
- How: `.product-card { background: var(--cream) } .product-card img { mix-blend-mode: multiply }`; the card needs its own background (blend with what is directly behind); `isolation: isolate` on the card so the image does not blend with layers further back.

## E. Background materials (#488–#492)

Rules for all five (same as the texture entries #139–#141 and #423–#430): a background, never behind body text
without a solid or centre-dimmed scrim (#203) and contrast ≥ 4.5:1 checked on the busiest spot; at most ONE material
per page; render it ONCE to a static image (AVIF/WebP, ≤ ~150 KB, `background-image` or a decorative `<img alt="">`)
unless the motion is the point; any live version is lazy, starts after the headline has painted (never the LCP
element), pauses off-screen, and shows the static frame under `prefers-reduced-motion`. Generated art is our own:
never trace a real rug, herbarium sheet or marbling artist's work.

**488. Ornamental pattern (Persian-rug style)**:
- Meaning: a dense, symmetric ornamental field (medallion, borders, repeating motifs) like a woven rug, used as a background or a framed panel.
- Rule: brand or editorial sections only (a story page, a gift-card or packaging panel), at low contrast (tone-on-tone, or the motif at 6–12 % opacity); borders frame content, the dense field never sits under text. Pick motifs from the brand's own culture (e.g. a Greek meander) instead of borrowing another tradition's sacred or regional patterns as decoration.
- How: one SVG tile built with mirror symmetry (draw a quarter, `<use>` it flipped ×4) as a `background-image` repeat; borders as `border-image` from the same SVG; a woven feel with a faint noise layer (`feTurbulence`) on top. Static.

**489. Marbled paper**:
- Meaning: the swirled, combed colour veins of hand-marbled endpapers.
- Rule: static, as an endpaper-like band, a section divider, a card back or a packaging panel; 2–3 brand colours; never animate continuously (a one-time slow "settle" on first view at most).
- How: generate once — domain-warped noise (`fbm(p + fbm(p))`) mapped through a 2–3 colour ramp in a fragment shader or canvas, then a combing pass (offset by `sin(y·k)` along one axis) — and export to an image. CSS-only approximation: SVG `feTurbulence` + `feDisplacementMap` over stripes. Real marbling photographed is better still.

**490. Crushed velvet**:
- Meaning: a deep pile fabric whose sheen shifts in irregular crushed patches.
- Rule: dark, luxurious sections (a membership/club band, a premium collection header), with light text on it; the sheen may follow the pointer very subtly on desktop, static elsewhere.
- How: base colour + a soft-light layer of large, low-frequency noise (the crushed patches) + a fine high-frequency noise for the pile; the sheen = a wide `radial-gradient` highlight at `--x/--y` with `mix-blend-mode: soft-light` (pointer, rAF-throttled, `@media (hover:hover) and (pointer:fine)`). Static export for everything else.

**491. Pressed flowers**:
- Meaning: flattened dried flowers and leaves laid on paper like a herbarium sheet.
- Rule: editorial and botanical stories (ingredients, scent notes, seasonal collections), as a few scattered elements in margins or around a heading, not a full wallpaper; real photographed or scanned specimens on transparent backgrounds look right, generated ones usually don't.
- How: transparent WebP cut-outs with a soft contact shadow (`filter: drop-shadow(0 1px 1px rgb(0 0 0 / .15))`) on a paper texture; position with CSS grid in the margins; `aria-hidden` / `alt=""`. Optional: a very slow parallax of a few px (#444), off under reduced motion.

**492. Wasp nest / paper comb**:
- Meaning: the layered, papery hexagon cells of a wasp nest (or a honeycomb), as a texture.
- Rule: subtle and static, for a section tied to the theme (beeswax, nature, craft); hexagon lines at low contrast, irregular rather than a perfect vector grid, so it reads as material, not as a tech/"hexagon UI" motif.
- How: a hexagonal tiling in SVG with each cell slightly jittered and the stroke varied, plus paper striations (stretched `feTurbulence`, `baseFrequency="0.02 0.4"`) multiplied over a warm base; or a hex distance field in a shader (`hexDist(p)` → edge mask + noise) baked to an image.

## F. Playful 404 pages (#493–#499)

Generic genre patterns, drawn with our own art. Never recreate a named game: no game names in titles or copy, no
their characters, sprites, sounds, level layouts, palettes or look. The page is a 404 first, a toy second.

Rules for all seven:
- Plain HTML first, before any script: a clear message ("Η σελίδα δεν βρέθηκε"), a link home, a search field (#475)
  and 2–4 useful links (bestsellers, collections, contact). The server returns status 404 and `noindex`.
- The game is optional: it starts on a visible "Παίξε" button or the first key/tap inside it, never on load, never
  steals focus or scroll, and the way out stays visible and clickable the whole time (no full-screen trap).
- Keyboard-playable (arrows/space, Esc stops), touch-playable where it makes sense, a visible pause, pauses
  off-screen and in hidden tabs (`visibilitychange`), fixed-timestep loop (#145).
- `prefers-reduced-motion: reduce` → a static illustrated scene with the same message; no audio by default
  (opt-in toggle, off).
- Tiny: vanilla canvas or DOM, ~5–15 KB of JS, lazy-loaded after the page is interactive; the canvas is
  `aria-hidden` with a one-line text description, and a score/state line in `aria-live="polite"` only when the
  player acts.
- Win or lose ends with the same exit: "Πίσω στην αρχική" and search, never "game over" alone.

**493. Fixed-shooter of digits**:
- Meaning: the "4", "0", "4" are formations of small blocks that drift side to side and step down; the player's marker at the bottom moves left/right and fires to clear them.
- Rule: slow, short (under a minute), blocks are the digit shapes in our own geometric style; clearing them reveals the home link underneath as the reward.
- How: digits sampled from a 5×7 bitmap into block entities; formation moves as one offset (`x += dir·v`, step down at the edges); projectiles as short rects; AABB collision; canvas 2D.

**494. Paddle-and-ball through "404"**:
- Meaning: a ball bounces off a paddle and breaks the bricks that spell "404".
- Rule: the ball speeds up only slightly; a missed ball respawns (no lives screen); bricks use the brand's surface tints, not rainbow rows; when the digits are gone, the message and home link take their place.
- How: bricks from the digit bitmap; reflect the ball's velocity on the hit axis; paddle angle = offset from paddle centre; paddle follows pointer x (immediate, #143) or arrow keys.

**495. Falling-block puzzle**:
- Meaning: shapes made of 4 squares fall into a well; full rows clear.
- Rule: our own shapes and colours, a small well beside the message (never covering it), speed constant and slow; it can also run as an idle demo that places pieces by itself until the visitor presses Play.
- How: grid array (10×16), active piece as a 4-cell matrix with rotation by index transform, wall-kick by trying ±1 offsets, row check after lock; step every ~600 ms; arrows/space or swipe/tap.

**496. Warp-speed starfield**:
- Meaning: points of light streak outward from the centre as if travelling fast; "404" floats in the middle ("you went too far").
- Rule: decorative only — no score; it eases to a calm drift after ~1–2 s instead of streaking forever; holding a key or the button "accelerates" as the only interaction; respects reduced motion strictly (a still star scene) because large radial motion can cause discomfort.
- How: each star has `(x, y, z)`; each frame `z -= speed`; project `sx = x/z·f + cx`; draw a line from the previous to the current projected point for streaks; respawn at far `z`; 300–800 stars, DPR capped at 1.5.

**497. Find the way home (maze)**:
- Meaning: a small maze where the visitor guides a marker from "you are here" to a house/home icon; reaching it navigates home.
- Rule: small (about 8×8 to 12×12), always solvable, a "show the way" button that draws the path; the plain home link is still there for anyone who doesn't want to play.
- How: generate with recursive backtracking (seeded, so it is the same per visit if wanted); draw walls in SVG; move with arrows/WASD/swipe; solver = BFS for the "show the way" path, drawn with `stroke-dashoffset` (#185).

**498. Falling digits / number rain**:
- Meaning: columns of digits (mostly 4s and 0s) drift down and settle, or stack up into the shape of "404".
- Rule: ambient, not a game; slow and sparse, low contrast so the message stays primary; it stops after it has formed the shape. Use our own font and colour, never a green-on-black "code rain" look.
- How: per-column streams of glyphs on canvas with `fillText`, speed per column; for the forming variant, each glyph gets a target cell from the "404" bitmap and eases there with a gravity curve (#142) and a soft landing.

**499. Hidden-object search**:
- Meaning: an illustration (a room, a shelf, a market) where the visitor looks for the one lost item; finding it is the way home.
- Rule: the illustration is original; the item is findable (visible, not pixel-hunting) within ~30–60 s, with a "hint" button (a soft spotlight #27 near it) and a "give up" that reveals it; the object is a real `<button>` reachable by Tab, so keyboard and screen-reader users can "find" it too.
- How: one SVG or layered image with the target as a positioned button (`aria-label`); click → a short reveal (pulse #50, then the message "Το βρήκατε!" and the home link); pan/zoom on small screens only if the scene is large, otherwise a cropped mobile version.

## Already covered elsewhere
| Asked for | Where it is |
|---|---|
| Scale from 0.97, never 0 | #18 (start popovers at ~0.95), #443 (never `scale(0)`), #73 |
| Press feedback (`:active` scale ~0.97, ~100 ms) | #73 tactile buttons, #13, #113 |
| Directional slides (next from the right, back from the left) | #157 stepper with directional content, #421/#422 (catalogue VI) |
| Smooth `height: auto` (`interpolate-size`, `grid-template-rows 0fr → 1fr`) | #83 push-down drawer (the technique), used again by #478 |
| Transform, not top/left/width | #10 layout shift ("animate transform/opacity, never top/height") |
| Tooltip skip delay (first waits, the next open instantly) | #125 tooltips |
| Rubber banding | #53 (formulas `limit + over·0.3` or `over / (1 + over/200)`) |
| Hick's law | #57; full entry in `ux-laws` §3 |
| Doherty threshold (< 400 ms) | #58; full entry in `ux-laws` §5 |
| Postel's law | `ux-laws` §6 (format leniency is also #36) |
| Tesler's law | `ux-laws` `references/ux-laws/more-laws.md` #22 |
| Goal-gradient effect | `ux-laws` `references/ux-laws/more-laws.md` #19 |
| Dark mode toggle | #118 switch, #208 no theme flash, #248 night switch scene, #465 instant switch |
| Loading animations | #102–#108, #206, #446–#455 |
| Sticky headers | #75, #93 hide-on-scroll, #182 section-aware, #413 shrinks on scroll |
| Hover states | #13 affordance, #38 contrast every state, #73, #400 dim siblings (catalogue V) |
| Progress bars | #44 show progress, #123 stepper, #150 tick ring, #445 scroll progress bar |
| Password toggle (show/hide) | #33 (extended with the toggle's how) |
| Mobile menus | #74–#101, #89 bottom tab bar, #413–#422 |
| Copy buttons | #234 liquid copy (catalogue IV), #143 ("Copied" only after the write succeeds) |
| Confirm modals | #31 undo, don't confirm; #46; #115 slide to confirm |
| Error states | #42, #47 (error loading vs empty), #441 inline validation, #464 |
| Success states | #50 pulse to confirm, #114, #128, #441 |
| Concentric radius | #68 |
| Alpha borders | #69 |
| OKLCH palettes | #9 (and #212 tinted text on colour in `practical-hacks.md`) |
| OKLCH gradients | #9 (extended with `linear-gradient(in oklch, …)`) |
| Masked edges on scroll containers | #72 masked scroll edges; progressive blur #392 (catalogue V) |
| Thermal gradients | #139 (gradient map: thermal/infrared/solarize, `feColorMatrix`) |
| 3D particles | #24 particle portrait, #136 particle shapes, #425 particle glow, #137 |
| Fluted glass | #140 glass blocks |
| ASCII and pixels | #139, #423 ASCII gradient, #428 LED screen, #429 dot matrix, #217 pixelate on move |
| CRT scanlines | #139, #247 CRT dive, #354 CRT terminal style |
| Damaged film (grain, scratches, light leaks) | #139 (extended with the damaged-film build), #426 sand grain for grain alone |
| Water ripples | #458 pond ripple, #23 liquid distortion, #105 ripple ring |
| Iridescent shapes | #141 iridescent flow, #200 holographic foil, #431 holographic card |
| Foggy windows (wipe the condensation) | #225 (extended with the wipe variant), technique #190 decaying mask |
| Liquid metal | #432, #141 |
| Falling text (loader, letters falling in) | #107 — different from #498, which is an ambient 404 scene |
| 404 pages as the place sites experiment | catalogue V "Conventions" (most tagged 404s are experimental) |
