# Design terms — what each means and how to apply it

Each term: **meaning** → **rule** → **how** (CSS/React unless noted). Apply them by default when building
or reviewing UI; name the term when you report a fix ("tabular numbers on the totals column").
Project rules win over these defaults (theme tokens, existing components, reduced-motion policy).
Timings in the catalogues are tested starting values; where one differs from `emil-design-eng`, emil decides.

## Full index (what this skill holds)

Working vocabulary of UI, typography and motion craft, each with a concrete rule and code: craft terms (kerning, tracking, leading, line length, tabular numbers, OKLCH, layout shift, touch targets, safe area, stagger, origin-aware and interruptible animation), hero effects, 20 UX rules (labels above inputs, errors explain the fix, undo instead of confirm, empty states teach), motion and polish rules, navigation patterns, effects catalogues I to XI (loaders, buttons, AI state orbs, scroll and pointer galleries, shaders, textures and dithers, mobile app motion, page and section transitions, intros, text reveals, number flow, scroll types like fade up and parallax, loading screens, fluid sim, pond ripple, glass shatter, pour and sunset scroll, shake on error, instant theme switch, velocity springs, services-section patterns from studio sites, portfolio sections, expanding and hover services rows, second versions of footers, heroes and menus, "how it works" step sections, toggle squash, skeleton handoff, button to progress, velocity tilt, liquid heart), everyday site patterns (site search, cookie banner, FAQ, skip link, print stylesheet, back to top, updated-on dates, UTM), surface details (matched icon weight, blurred modal backdrop, dynamic viewport units, multiply-blended product photos, OKLCH gradients), background materials (ornamental rug pattern, marbled paper, crushed velvet, pressed flowers, paper comb, damaged film, foggy window), playful 404 pages (mini-games, starfield, maze, number rain, hidden-object), recognition over recall and inline validation, AI-made design tells to avoid, 12 UI style recipes (neumorphism, neo-brutalism, Bauhaus, risograph...), footer patterns (frosted, curtain reveal, stretching letter...) and form and layout hacks, 220 colour palettes with measured contrast and a typography library with Greek support.


Also held, with letter codes: loading and waiting states P001–P100, navigation by job and sector N001–N100, footers by job and sector F001–F100 (heroes H001–H100 are in `hero-and-scroll-scenes`, the 20 sector briefs in `site-style-director`).

## Typography

**1. Kerning** — spacing between a *specific pair* of letters (AV, To, Γ/Τ + vowel).
Rule: leave font kerning on; never kern by hand in body text. Fix only large display headings.
How: `font-kerning: normal; text-rendering: optimizeLegibility;` (default on most fonts). Logos/headlines: adjust single pairs with a `<span style="letter-spacing:-0.02em">`.

**2. Tracking** (letter-spacing) — uniform spacing across a whole word/line.
Rule: large headings slightly tighter (−0.01 to −0.03em); ALL-CAPS labels and small text looser (+0.04 to +0.12em); body text 0.
How: `h1{letter-spacing:-0.02em}` · `.eyebrow{text-transform:uppercase;letter-spacing:.1em;font-size:.75rem}`.

**3. Leading** (line-height) — vertical distance between lines.
Rule: body 1.45–1.65; headings 1.05–1.25; the longer the line, the more leading. Unitless values only.
How: `body{line-height:1.55} h1{line-height:1.1}`.

**4. x-height** — height of lowercase letters (x) relative to capitals.
Rule: fonts with a large x-height read bigger at the same px → when swapping or mixing fonts, match by x-height, not font-size. Small UI text (≤13px) needs a font with a generous x-height.
How: `font-size-adjust: from-font;` (or a numeric value like `0.52`) keeps fallback fonts the same apparent size.

**5. Line length** (measure) — characters per line.
Rule: 45–75 characters for body text (≈66 ideal); narrower in multi-column layouts, never full-width paragraphs on desktop.
How: `p{max-width:65ch}`.

**6. Widow** (and orphan) — a single word left alone on the last line of a paragraph/heading (or a lone line at the top/bottom of a column/page).
Rule: no single-word last lines in headings, cards, buttons, captions; no lone lines across print pages.
How: `h1,h2,h3{text-wrap:balance}` · `p{text-wrap:pretty}` · print: `p{orphans:3;widows:3}` · in a fixed string join the last two words with `&nbsp;`.

**Type scale (#736)** — choose one base size and get every other size from it, so the levels are clearly apart.
Rule: base 16 px, ×1.5 going up (24, 36), small steps down (13, 11). Never neighbours such as 20, 18, 16, 15, 14. Five sizes, one job each. Dashboards use ×1.2–1.25.
How: `--text-xs:.6875rem; --text-sm:.8125rem; --text-base:1rem; --text-lg:1.5rem; --text-xl:2.25rem`. Full rule and demo: `references/design-terms/typography-library.md`.

**7. Optical centre** — the point that *looks* centred, which is slightly above (and for asymmetric shapes, offset from) the mathematical centre.
Rule: vertically centred content in heroes/cards/modals sits ~2–5% above true centre; play/arrow icons are nudged toward their heavy side; icons next to text are aligned to the cap height, not the box.
How: `padding-bottom` a little larger than `padding-top`; play icon `translateX(1–2px)`; `align-items:center` then `transform:translateY(-0.05em)` on icons if they look low.

**8. Tabular numbers** — digits of equal width so columns and changing values don't jiggle.
Rule: every number that is compared vertically or updates live (tables, prices, totals, timers, counters, KPIs) uses tabular figures; prose numbers can stay proportional.
How: `font-variant-numeric: tabular-nums;` (+ `text-align:right` for amount columns).

## Colour

**9. OKLCH** — perceptual colour space `oklch(L C H)`: Lightness 0–1, Chroma (saturation), Hue angle.
Rule: build palettes and tints in OKLCH so equal L steps *look* equally light across hues; derive hover/active/disabled by changing L (and a little C), not by mixing with black/white; keep contrast checked (WCAG) after conversion.
How: `--brand: oklch(0.72 0.17 150); --brand-hover: oklch(0.66 0.17 150);` · `color-mix(in oklch, var(--brand) 20%, transparent)` · provide a hex fallback only if old browsers matter.
Gradients: interpolate in OKLCH so the middle does not go grey or muddy (sRGB blends between distant hues pass through grey): `linear-gradient(in oklch, var(--a), var(--b))`; for hue sweeps choose the path, `in oklch shorter hue` (default) or `longer hue`; keep the stops close in L so it does not band. Fallback: the same gradient without `in oklch` first.

## Layout & stability

**10. Layout shift** (CLS) — content jumping after first paint (images, fonts, async data, banners).
Rule: reserve space for everything that loads later; never insert content above what the user is reading.
How: `width`/`height` or `aspect-ratio` on images/video/embeds; skeletons with the final size; `font-display:optional|swap` + size-adjusted fallback; `scrollbar-gutter:stable`; animate `transform`/`opacity`, never `top/height` of in-flow content.

**11. Safe area** — screen area not covered by notches, rounded corners, home indicator, or (in print/video) the zone safe from trimming/cropping.
Rule: fixed headers, bottom bars, FABs and full-bleed layouts respect the insets; print keeps text ≥ 5 mm (ideally 10 mm+) inside the trim.
How: `<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">` + `padding-bottom: max(16px, env(safe-area-inset-bottom));`.

**12. Touch target** — the tappable area of a control (can be larger than what is drawn).
Rule: ≥ 44×44 px (Apple) / 48×48 dp (Material); WCAG 2.2 minimum 24×24 with spacing; ≥ 8px between targets.
How: pad the hit area, not the icon: `.icon-btn{min-width:44px;min-height:44px;display:grid;place-items:center}` or an `::after{inset:-10px}` hit-slop.

## Interaction patterns

**13. Affordance** — visual cues that say what an element does (it looks pressable / draggable / editable).
Rule: buttons look like buttons (fill or border, `cursor:pointer`, hover + pressed + focus-visible states); links are distinguishable without colour alone; disabled looks disabled and explains why when possible.
How: `:hover`, `:active{transform:scale(.97)}`, `:focus-visible{outline:2px solid; outline-offset:2px}`; drag handles show a grip icon and `cursor:grab`.

**14. Combobox** — a text input combined with a filtered listbox of options (autocomplete / searchable select).
Rule: use it when there are >7–10 options or free search is useful; keyboard: ↑↓ move, Enter selects, Esc closes, typing filters; show "no results"; accessible per WAI-ARIA combobox pattern.
How: prefer the project's existing component (or a headless one: Radix/Base UI/Downshift/cmdk) over hand-rolled; roles `combobox` + `listbox` + `option`, `aria-expanded`, `aria-activedescendant`.

**15. Progressive disclosure** — show the essentials first, reveal advanced/rare options on demand.
Rule: primary task visible, secondary behind "More options", accordions, tabs, drawers or step-by-step flows; don't hide things users need every time.
How: `<details><summary>Advanced</summary>…</details>`, collapsible sections, wizards; remember the open state if users keep reopening it.

**16. Optimistic update** — update the UI immediately as if the server call succeeded, then reconcile.
Rule: for fast, likely-to-succeed, reversible actions (like, toggle, rename, reorder, mark done); on failure roll back and show a clear error (toast + retry). Not for payments or destructive/irreversible actions. Also never optimistic for: placing an order, stock or reservation counts, order/refund status changes that notify a customer, coupon or gift-card redemption, and anything whose server validation often fails — show a pending state (busy button, #102) and the real result instead.
How: React Query `onMutate` (cancel queries, snapshot, set new data) → `onError` (restore snapshot) → `onSettled` (invalidate); or React `useOptimistic`.

## Motion

**17. Stagger** — list items/cards animate in one after another with a small delay.
Rule: the owner, `emil-design-eng` §Stagger Animations, sets 30–80 ms between items, non-uniform, and never blocks interaction while it plays. Local defaults inside that range: rows of a list/table use 30 ms and the whole stagger stays near 300 ms so long lists don't crawl; stagger only on first reveal, not on every re-render.
How: `style={{ animationDelay: `${Math.min(i, 10) * 30}ms` }}` · Motion: `transition={{ staggerChildren: 0.03 }}` · GSAP `stagger: 0.03`.

**18. Origin-aware animation** — an element grows/appears from the place that triggered it (dropdown from its button, popover from its anchor, menu from the click point).
Rule: set `transform-origin` to the trigger side; scale from ~0.95 + fade, not from 0 and not from the centre.
How: `transform-origin: var(--radix-popover-content-transform-origin)` (Radix) or `top left`/`bottom center` by placement; `@starting-style{opacity:0;transform:scale(.96)}`.

**19. Interruptible animation** — an animation that can be reversed or redirected mid-way without jumping or waiting.
Rule: user input always wins; opening then quickly closing must reverse from the current position. Prefer CSS transitions or spring-based libraries over keyframes for state changes; never block clicks until an animation ends.
How: CSS `transition` (not `@keyframes`) for toggles; Motion/react-spring springs; GSAP `tween.reverse()`. Always honour `@media (prefers-reduced-motion: reduce)`.

**20. Shared element transition** — the same element visually travels/morphs between two views (thumbnail → detail, card → modal, tab underline).
Rule: use for continuity between list and detail; keep it short (200–350 ms) and give both ends the same identity.
How: View Transitions API — `view-transition-name: product-42;` on both ends + `document.startViewTransition(() => update())` (React: `<ViewTransition>`); Motion: same `layoutId` on both elements.

## Hero effects (website "wow" sections)

Use at most ONE per page, in the hero or one showcase section; each must have a static fallback (`prefers-reduced-motion`, no WebGL, low-end mobile) that still shows the content, and must not delay LCP — the headline text renders first, the effect enhances after.

**21. Exploded view** — a product/object separates into its parts along their axes as the user scrolls, then reassembles.
Rule: parts move along real assembly axes, ≤ 3–5 layers, labels appear once separated. Scroll-linked, never autoplay looping.
How: layered PNG/SVG parts or a GLTF model; GSAP ScrollTrigger `scrub: true` timeline moving each part `y/z`; Three.js: tween each mesh `position` along its local axis. Fallback: one static exploded illustration.

**22. Before/after hero** — two states of the same image (before/after renovation, raw/finished) compared with a draggable divider.
Rule: same framing and size for both images; handle is keyboard-operable (`role="slider"`, arrows move 5%), starts at ~50%, labels "Πριν/Μετά" on each side.
How: stack two images, clip the top one with `clip-path: inset(0 calc(100% - var(--pos)) 0 0)`; pointer + keyboard update `--pos`. Native `<input type="range">` overlaid is the simplest accessible control.

**23. Liquid distortion** — the hero image ripples/warps like liquid under the cursor or on transition.
Rule: subtle (displacement ≤ ~20px), only on hover/transition, never on text you must read.
How: SVG `feTurbulence` + `feDisplacementMap` animated `baseFrequency`/`scale`, or a WebGL fragment shader with a displacement texture (curtains.js/Three.js). Disable on touch and reduced-motion.

**24. Particle portrait** — an image/logo/portrait drawn by thousands of particles that scatter on cursor and settle back.
Rule: particles sampled from the image's bright pixels; ≤ ~10k on desktop, fewer on mobile; settle to a fully legible image when idle.
How: draw image to an offscreen canvas → `getImageData` → sample every n px → particles with home position + spring back; Canvas 2D or Three.js `Points`. Fallback: the plain image.

**25. Dither explosion** — an image rendered as a 1-bit dither pattern that bursts/assembles (pixels fly in or blow apart).
Rule: use a strong ordered (Bayer) or Floyd–Steinberg dither with a limited palette (brand colours); play once on load or on scroll, then rest.
How: dither in a shader (Bayer matrix threshold) or precompute; animate per-cell offset from a random vector × progress `t` (GSAP tween 0→1). Pixelated scaling `image-rendering: pixelated`.

**26. Magnetic type** — letters/buttons that pull toward the cursor when it comes near and spring back.
Rule: max pull ~0.3 of the distance (≤ 10–20px), only within a radius; never move a target the user is about to click so far that it's missed.
How: on `pointermove`, per element `dx = (x - cx) * 0.3` → `transform: translate(dx,dy)`; spring back on leave (Motion `useSpring`, GSAP `quickTo`). Split headline into `<span>` per letter with `aria-label` on the parent.

**27. Spotlight reveal** — a dark/blurred layer where a circular spotlight follows the cursor and reveals the image or text beneath.
Rule: the content must also be fully readable without the spotlight (keyboard, touch, reduced-motion → reveal all).
How: overlay with `mask-image: radial-gradient(circle 160px at var(--x) var(--y), transparent 0, #000 100%)`; update `--x/--y` on `pointermove` (rAF-throttled).

**28. Gravity headline** — headline letters fall with physics, bounce and pile up, and can be thrown/dragged.
Rule: start with the headline legible (letters fall in and land readable, or fall only on interaction); real text stays in the DOM for SEO/screen readers.
How: Matter.js bodies per letter synced to absolutely positioned spans (or canvas), `Engine.update` in rAF; keep an `sr-only` `<h1>` with the full text.

**29. Split-flap headline** — letters flip through characters like an airport departure board until they land on the word.
Rule: each character cycles a few random glyphs (≈ 6–12 flips, 40–60 ms each), staggered left→right; monospace / tabular figures so width doesn't jump.
How: per-character span with top/bottom halves rotating `rotateX` (perspective on parent) or a simple text scramble; final text set in `aria-label`, animation `aria-hidden`.

## UX rules (forms, content, accessibility)

**30. Text before assets** — the text content (headings, copy, key numbers, buttons) shows immediately; images, video, 3D and fonts load after without blocking it.
How: server-render the text; `loading="lazy"` + `decoding="async"` on below-fold images, `fetchpriority="high"` only on the LCP image; `font-display: swap`; reserve sizes (no layout shift).
Images: every image below the fold gets `loading="lazy" decoding="async"` plus `width`/`height` (or `aspect-ratio`) and `srcset`/`sizes`; NEVER `loading="lazy"` on the LCP or any above-the-fold image (it delays it) — that one gets `fetchpriority="high"` and, if it is a CSS background, a `<link rel="preload" as="image">`. Iframes/maps/videos below the fold: `loading="lazy"` or a click-to-load poster. An image inside a hidden menu or drawer is lazy too, but must have a real `src` when it is shown. Check: Lighthouse "LCP image was lazily loaded" must be absent.

**31. Undo, don't confirm** — for reversible actions (delete, archive, move) do it immediately and offer "Αναίρεση" in a toast for ~5–10 s, instead of an "Are you sure?" dialog.
Rule: confirm dialogs only for irreversible/destructive actions with real cost (payments, permanent deletes, sending to third parties). Implement as soft delete / delayed commit.

**32. Highlight differences only** — in comparisons (plans, versions, offers, law versions) emphasise what differs; identical rows are hidden or muted.
How: toggle "μόνο διαφορές", diff highlighting (added green / removed red with strikethrough, plus a non-colour cue).

**33. Show password rules** — list the password requirements up front and tick each live while typing; never reveal them only after a failed submit.
How: list under the field linked by `aria-describedby`, each rule with ✓/✗ icon + text (not colour alone); show/hide password toggle.
Show/hide toggle: a `<button type="button" aria-pressed="false" aria-label="Εμφάνιση κωδικού">` inside the field's box that switches `type="password"` ↔ `"text"`, keeps focus and the caret in the input, keeps `autocomplete="current-password"`/`"new-password"`, and resets to hidden on submit; eye / eye-off icon swap (#52).

**34. Mark optional fields** — mark the few optional fields "(προαιρετικό)" rather than starring every required one; ask only for what's needed.
How: required by default; `required` attribute on inputs; optional label suffix in muted text.

**35. Descriptive button text** — the button says what will happen: "Αποθήκευση προσφοράς", "Λήψη PDF", "Διαγραφή 3 αρχείων" — not "OK", "Υποβολή", "Click here".
Rule: verb + object; dialog buttons repeat the action from the title; links describe their destination.

**36. Format hints upfront** — show the expected format before typing (placeholder is not enough): "ΗΗ/ΜΜ/ΕΕΕΕ", "ΑΦΜ 9 ψηφία", "IBAN GR…".
How: hint text under the label with `aria-describedby`; accept lenient input (spaces, dashes) and normalise; right `inputmode`/`autocomplete`.

**37. Visible keyboard focus** — every interactive element has a clearly visible focus indicator when navigated by keyboard.
How: `:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px }`; never `outline: none` without a replacement; focus ring contrast ≥ 3:1 against neighbours.

**38. Contrast every state** — text and controls meet contrast in ALL states: default, hover, focus, active, selected, disabled-but-meaningful, error, and both light/dark themes.
Rule: text ≥ 4.5:1 (large ≥ 3:1), UI boundaries/icons ≥ 3:1; check placeholder text and text over images/gradients too.

**39. Readable mobile tables** — on small screens, tables stay readable: either horizontal scroll with a sticky first column, or rows become stacked cards (label: value).
How: wrapper `overflow-x:auto` + `position: sticky; left:0` on first cell; or at `max-width: 640px` `display:block` rows with `td::before { content: attr(data-label) }`; keep key columns, hide secondary behind "περισσότερα"; numbers `tabular-nums`, right-aligned.

**40. Main button, same spot** — the primary action sits in the same place on every screen/dialog/step (e.g. bottom-right of forms, right of the dialog footer), so users find it without looking.
Rule: one primary button per view; secondary actions beside it in a consistent order; on mobile a sticky bottom bar (with safe-area inset).

**41. Labels above inputs** — every field has a visible label above it (not only a placeholder, not floating-inside text that disappears).
How: `<label for>` above the input, hint below it; one column for forms; placeholder only for an example value.

**42. Errors explain the fix** — an error says what went wrong AND how to fix it, next to the field: "Ο ΑΦΜ έχει 9 ψηφία — λείπει 1", not "Μη έγκυρη τιμή".
How: inline message under the field (`aria-describedby`, `aria-invalid`), error summary at top with links on submit, keep the user's input, validate on blur not on every keystroke.

**43. Preserve scroll position** — going back from a detail view, closing a modal, refreshing data or paging returns the user to where they were.
How: keep list state in the URL/query cache; restore `scrollY` on back (React Router `<ScrollRestoration>`); refetch without unmounting the list (keep previous data); don't scroll to top on filter unless the result set changed.

**44. Show progress** — any wait > ~1 s shows progress; long jobs show what step and how much (determinate bar, "3 από 12", ETA) and can continue in the background.
Rule: < 300 ms nothing; 0.3–1 s spinner/skeleton; > 1 s skeleton or bar; > 10 s determinate progress + cancel/continue-in-background; multi-step forms show "Βήμα 2 από 4".

**45. Selected states** — the currently selected item (tab, nav link, row, filter chip, option) is unmistakable, using more than colour alone.
How: `aria-selected`/`aria-current="page"`; combine background + weight/underline/check icon; contrast ≥ 3:1 vs unselected.

**46. Separate destructive actions** — Delete/Remove/Cancel-subscription are visually distinct (danger style) and placed away from the primary action, never the default focused button.
How: danger button on the left of a footer or in an overflow menu, spacing from "Αποθήκευση"; name the object ("Διαγραφή προσφοράς"); pair with Undo (#31) or a typed confirmation when irreversible.

**47. Empty states teach** — an empty list/page explains what will appear there, why it's empty and gives the action to fill it ("Δεν υπάρχουν προσφορές ακόμα — Νέα προσφορά").
Rule: distinguish "nothing yet" vs "no results for this filter" (offer "Καθαρισμός φίλτρων") vs "error loading" (offer retry).

**48. Explain disabled buttons** — a disabled button tells why it's disabled and what unlocks it ("Συμπληρώστε το ΑΦΜ για να συνεχίσετε").
How: helper text next to it, or keep it enabled and show the validation errors on click; `aria-disabled` + tooltip that is also reachable by keyboard (plain `disabled` buttons can't be focused, so their tooltip is unreadable).

**49. Readable line length** — see #5: body text 45–75 characters per line (`max-width: 65ch`), also inside wide dashboards, modals and on large screens; longer only for tables/code.

## Motion & polish (timing, physics, surface detail)

Defaults: UI motion 150–300 ms; enter ease-out, exit faster; reduced-motion → fades only (or nothing). Already covered above: stagger list rows (#17), tabular numbers (#8), optical centering (#7), origin-aware popovers and "start popovers at 0.95, not 0" (#18), interruptible (#19).

**50. Pulse to confirm** — a short scale/glow pulse on the element that just changed (saved, copied, added to cart) confirms the action in place.
How: `scale 1 → 1.06 → 1` or ring glow, 200–300 ms, once; pair with text/icon change ("Αντιγράφηκε").

**51. Expand the same element** — a card/button grows into its detail/modal instead of a new panel popping elsewhere (continuity).
How: Motion `layout`/`layoutId`, View Transitions (#20), or FLIP (measure first/last, invert, play).

**52. Crossfade icons with blur** — when an icon swaps (copy → check, play → pause, menu → close) fade+scale both with a slight blur instead of an instant switch.
How: both icons stacked; outgoing `opacity 0, scale .8, filter: blur(4px)`, incoming the reverse, ~150–200 ms.

**53. Rubber band past the edge** — dragging/scrolling beyond the limit moves with resistance and springs back, telling the user "this is the end".
How: offset = `limit + (over * 0.3)` or `over / (1 + over/200)`; spring back on release. Native on iOS; for custom drag (sheets, carousels) implement it, `overscroll-behavior` to control the page.

**54. Reveal with masks** — content appears by animating a mask/clip (text sliding up from behind a line, image wiping in) rather than only fading.
How: wrapper `overflow:hidden` + child `translateY(100%) → 0`; or `clip-path: inset(0 0 100% 0) → inset(0)`; ease-out, 400–700 ms for hero, shorter in UI.

**55. Stage the focus** — animate one thing at a time in order of importance (headline → supporting text → CTA → decoration) so the eye follows the intended path; don't move everything at once.

**56. Fitts's law** — time to hit a target grows with distance and shrinks with size → make frequent/primary targets big and close to where the pointer/thumb already is; use screen edges/corners; full-width tap areas on mobile; ≥ 44px (#13).

**57. Hick's law** — decision time grows with the number of choices → fewer options per view, group and chunk them, highlight a recommended default, progressive disclosure (#15) for the rest.

**58. Doherty threshold** — productivity stays high when the system responds in < 400 ms → acknowledge every action within ~100 ms (pressed state, optimistic update #16, skeleton), and show progress (#44) when real work takes longer.

**59. Dropdowns in ~250 ms** — menus/dropdowns/selects open in 150–250 ms, ease-out (owner: `emil-design-eng` §How fast should it be — UI stays under 300 ms); anything slower feels laggy on a control used many times a day.

**60. Make exits shorter** — closing/leaving runs faster than entering (e.g. enter 250 ms, exit 200 ms), and still ease-out — never ease-in on UI (owner: `emil-design-eng` §3 easing and §Asymmetric enter/exit timing: fast where the system responds); the user already decided to go. The exit leaves toward the origin it came from.

**61. Squash & stretch** — an object compresses on impact/press and stretches in fast motion to feel elastic. UI: only subtle (button press `scaleY .96`, a dropped item flattening slightly); keep the volume roughly constant.

**62. Anticipation** — a small move in the opposite direction before the main motion (button dips before launching, card pulls back before flying out). Use sparingly in playful/marketing contexts, not on frequent controls.

**63. Follow-through** — parts keep moving slightly after the main motion stops and settle (a panel's content lags a few ms, a tag swings). Do it with offsets/delays or a gentle spring, ≤ 1 small overshoot.

**64. Move in arcs** — natural movement follows curved paths, not straight lines (an item flying to the cart). How: animate x and y with different easings, or an offset-path (`offset-path: path(...)`), or GSAP MotionPath.

**65. Ease-in-out for moves** — an element that moves from A to B on screen (reorder, slide between positions) uses ease-in-out; entering and leaving both use ease-out, the exit shorter (#60). Never linear for spatial motion (linear only for spinners/progress).

**66. No bounce on everyday UI** — springs without overshoot (critically damped) for menus, dialogs, toasts, tabs; bounce only for playful or celebratory moments. Motion: `{ type: "spring", bounce: 0 }`, `duration: 0.25`.

**67. Strong ease-out** — the default UI ease is a strong ease-out: fast start, long gentle settle — `cubic-bezier(0.23, 1, 0.32, 1)` (or `0.16, 1, 0.3, 1`); the built-in `ease-out` is too weak.

**68. Concentric radius** — nested rounded shapes share a centre: inner radius = outer radius − padding (card 16px with 8px padding → inner 8px). Avoids the "pinched" corners of equal radii.
How: `--r-outer: 16px; --pad: 8px; inner: calc(var(--r-outer) - var(--pad))`.

**69. Alpha borders** — borders/dividers as semi-transparent black/white (`oklch(0 0 0 / .08)`, `rgb(255 255 255 / .1)`) instead of solid greys, so they adapt to any background and to dark mode.

**70. Layered shadows** — realistic elevation from 2–4 stacked shadows (tight dark contact + wide soft ambient), not one big blur.
How: `box-shadow: 0 1px 1px oklch(0 0 0/.06), 0 2px 4px oklch(0 0 0/.06), 0 8px 16px oklch(0 0 0/.06), 0 16px 32px oklch(0 0 0/.04)`; combine with an alpha border (#69).

**71. Balanced headlines** — multi-line headlines break into lines of similar length, no orphan word on the last line: `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs (#6).

**72. Masked scroll edges** — a scrollable area fades out at the edges where more content continues, hinting scrollability without hard cut-offs.
How: `mask-image: linear-gradient(to bottom, transparent, #000 24px, #000 calc(100% - 24px), transparent)`; show the fade only on the side that can still scroll (scroll-driven animation or JS toggling classes).

**73. Tactile buttons** — buttons respond physically: press state `scale(.97)` or 1px down + shadow shrink in ~100 ms, release springs back; hover lifts subtly on pointer devices only (`@media (hover:hover)`).
How: `button:active { transform: scale(.97); transition-duration: 80ms }`; keep the hit area unchanged.

## Navigation patterns (menu / nav bar)

Common to all: a real `<nav aria-label>` with `<ul>` of links; the toggle is a `<button aria-expanded aria-controls>`; an open overlay/drawer traps focus, closes on Esc, outside click and route change, returns focus to the toggle, locks body scroll (`overflow:hidden` + `scrollbar-gutter: stable` to avoid layout shift); current page `aria-current="page"` (#45); motion interruptible (#19), reduced-motion → fade only; keep the nav usable without JS (links visible or `<details>`). Pick ONE pattern per site, same on every page. What to put in the menu for each kind of site: `references/design-terms/navigation-by-sector.md`.

**74. Morphing navigation** — the menu button itself morphs into the menu panel (pill → panel, icon → close) instead of opening a separate layer.
How: one element animated with Motion `layout` / `layoutId` (or FLIP) from button size to panel size; `border-radius` animated with it; content fades in after the shape settles (stage the focus #55); hamburger lines morph to ✕ (rotate ±45°, middle fades).

**75. Top morphing navigation** — a bar at the top that expands downward into a large menu (mega panel) from the same bar; on scroll the bar shrinks to a compact pill.
How: sticky header; expand `height`/`clip-path` from the bar's bottom edge (origin-aware #18); compact state via scroll-driven CSS (`animation-timeline: scroll()`) or IntersectionObserver; reserve the header height (no layout shift).

**76. Layered drawer** — the menu opens as 2–3 stacked panels sliding in with a slight stagger (colour layers), the last one holding the links; submenus open as a further layer.
How: panels `translateX(100% → 0)` with 40–80 ms stagger (#17), strong ease-out (#67); close in reverse and faster (#60); back button inside sub-layers.
Second version: #603 in `references/design-terms/effects-catalogue-x.md` (layers from the top).

**77. Right side drawer** — a panel slides in from the right over a dimmed page (≈ 320–420 px, full width on mobile).
How: native `<dialog>` with `showModal()` (gives focus trap, Esc, `::backdrop`) styled as a side sheet, `translateX(100%) → 0` 250–300 ms; respect `env(safe-area-inset-*)`; swipe-to-close on touch with rubber band (#53).

**78. Bottom morphing navigation** — a floating pill/tab bar at the bottom (thumb zone, Fitts #56) that morphs upward into a sheet with the full menu.
How: fixed bottom bar with `padding-bottom: env(safe-area-inset-bottom)`; the bar expands into a bottom sheet (`layoutId` / height + radius morph); drag handle, snap points, swipe down to close; ≥ 44 px targets (#13); main items (≤ 5) always visible in the bar.

**79. Serif side drawer** — editorial side drawer: large serif link typography (e.g. 40–72 px), generous whitespace, small sans meta (contact, socials) below; for brand/portfolio sites.
How: `font-family` display serif, tracked-in large headings (#2), `text-wrap: balance`; links reveal with masks (#54) and stagger; hover shows an image preview or underline sweep; keep line length and contrast (#38).

**80. Diagonal full screen** — a full-screen menu that enters with a diagonal wipe (skewed panel or angled `clip-path`), links revealed after it covers the page.
How: `clip-path: polygon(...)` animated from a corner (e.g. `polygon(100% 0,100% 0,100% 100%,100% 100%)` → full) or a skewed layer `skewX(-10deg)` sliding across; 500–700 ms max then links stagger; reduced-motion → plain fade.
Second version: #604 in `references/design-terms/effects-catalogue-x.md` (the whole site moves diagonally).

**81. Minimal top morph** — a tiny top bar (logo + "Menu" word or two-line icon) where the label/icon morphs ("Menu" ↔ "Close", lines ↔ ✕) and a light panel drops under it; for minimalist sites.
How: text swap with crossfade+blur (#52) or split-flap style roll; panel `clip-path: inset(0 0 100% 0) → inset(0)`; keep the trigger in the same spot in both states (#40).

**82. Page drop navigation** — the menu drops down from the top covering the page like a curtain (full-height panel falling in), often with a slight overshoot-free settle.
How: panel `translateY(-100%) → 0` with ease-out (no bounce on everyday UI #66) or `clip-path` from top; page behind can scale to 0.96 and dim for depth; links stagger after the drop.
Second version: #605 in `references/design-terms/effects-catalogue-x.md` (the page drops, other pages show above).

**83. Push-down drawer** — the menu opens in the document flow at the top and PUSHES the page content down (no overlay), good for simple sites and when context must stay visible.
How: animate `grid-template-rows: 0fr → 1fr` on a wrapper (or `height: auto` with `interpolate-size: allow-keywords`), content `overflow:hidden`; no focus trap needed (not modal) but `aria-expanded` and Esc to close; avoid on long pages where it shifts the reading position — or keep the scroll anchored (#43).

### Application navigation (app UI / dashboards)

**84. Collapsible sidebar rail** — a side nav that collapses to an icon-only rail (≈ 56–72 px) and expands to full width (≈ 240–280 px) by button, keyboard shortcut or hover-intent.
Rule: collapsed icons keep tooltips (also on keyboard focus) and `aria-label`; remember the state per user (localStorage); content area resizes without layout jump (animate `grid-template-columns`); on mobile it becomes a drawer (#77). Hover-expand only with a delay (~150 ms) and only as an overlay, so the page doesn't reflow.

**85. Command palette (Ctrl/⌘+K)** — a searchable dialog that jumps to any page, record or action from the keyboard.
Rule: combobox semantics (#14) inside `<dialog>`: `role="combobox"` input + `role="listbox"` results, ↑↓ to move, Enter to run, Esc to close; groups (Σελίδες / Εγγραφές / Ενέργειες), recent items when empty, fuzzy + accent-insensitive Greek/greeklish search; show the shortcut in the UI; destructive actions still confirm/undo (#31).
How: `cmdk` or a small custom list; debounce server search 150–200 ms; open in ≤ 100 ms (Doherty #58).

**86. Priority+ navigation** — a horizontal nav shows as many items as fit, in priority order, and moves the rest into a "Περισσότερα" dropdown.
How: ResizeObserver measures item widths; overflow items render in a menu button; never wrap to two lines; the active item stays visible even if low priority.

**87. Mega menu** — a large panel under a top-nav item with columns, group headings, icons and short descriptions.
Rule: open on click (and hover-intent on pointer devices), not on plain hover; full keyboard support (Tab through, Esc closes, arrow keys optional); ≤ ~4 columns, Hick's law (#57) — group and label; one panel open at a time.

**88. Safe-triangle dropdown** — submenus stay open while the pointer moves diagonally from the trigger toward the submenu (menu-aim).
How: an invisible triangle (`clip-path` polygon from the pointer to the submenu's near corners) on a pseudo-element, or a short close delay (≈ 300 ms) cancelled when the pointer enters the submenu. Radix/Headless UI menus handle it.

**89. Bottom tab bar** — 3–5 primary destinations as tabs fixed at the bottom on mobile.
Rule: icon + label always (not icon only), active tab clear (#45), `env(safe-area-inset-bottom)`, ≥ 44 px targets; the rest under a "Περισσότερα" tab; hide only with care (keep it on primary screens).

**90. Breadcrumbs** — the path "Αρχική › Έργα › Έργο Χ" showing where you are and letting you go up a level.
How: `<nav aria-label="Διαδρομή"><ol>` with links, last item `aria-current="page"` (not a link); separators via CSS, `aria-hidden`; on mobile collapse middle items to "…" or show only "‹ Γονικό".

**91. Sliding tab indicator** — the underline/background of the active tab slides to the newly selected tab instead of jumping.
How: Motion shared `layoutId` on the indicator, or one absolutely positioned element moved via `transform: translateX(left) scaleX(width)` measured from the active tab; 200–250 ms strong ease-out (#67); tabs use `role="tablist"/"tab"` with arrow-key navigation.

**92. Scrollspy / table of contents** — a side index of the page's sections that highlights the section currently in view and scrolls to it on click.
How: IntersectionObserver on section headings (`rootMargin: "-40% 0px -55% 0px"`), `aria-current="location"` on the active link; `scroll-margin-top` = sticky header height; smooth scroll only without reduced-motion.

**93. Hide-on-scroll header** — the header slides away when scrolling down and returns on scroll up (or at the top).
How: compare scroll direction with a threshold (~10 px) in a rAF-throttled listener, toggle `transform: translateY(-100%)`; never hide while a menu inside it is open or an input has focus; keep its space reserved (no layout shift).

### Expressive navigation (marketing / brand sites)

**94. Circular reveal** — the full-screen menu opens as a circle growing from the menu button until it covers the screen.
How: `clip-path: circle(0 at X Y) → circle(150% at X Y)` with X/Y = button centre (origin-aware #18), 400–600 ms ease-out; or a View Transition with the same clip-path; close in reverse, faster.

**95. Off-canvas reveal** — the page itself slides (and optionally scales/rotates slightly) aside to reveal the menu that sits behind it.
How: menu fixed underneath; page wrapper `transform: translateX(70%) scale(.9)` + rounded corners + shadow; clicking the page area closes; lock scroll; the page wrapper becomes `inert` while open.

**96. Split-screen menu** — a full-screen menu split in two: links on one side, a large image/preview on the other that changes per hovered/focused link.
How: preload preview images; crossfade (#52) on hover AND focus; mobile shows links only; images decorative (`alt=""`) unless they carry info.

**97. Floating dock** — a floating bar of icons that magnify as the pointer approaches (macOS-dock style).
How: per icon scale from pointer distance (`scale = 1 + 0.5 * max(0, 1 - d/150)`) with springs (Motion `useSpring`); labels as tooltips; no magnification on touch or reduced-motion; keep hit areas stable.

**98. Glass / dynamic-island nav** — a small floating translucent capsule (backdrop blur) that expands and morphs to show menus, status or actions (Dynamic Island style).
How: `backdrop-filter: blur(16px) saturate(1.4)` over a semi-transparent background with an alpha border (#69); morph size/radius with `layout`; ensure text contrast over any content behind (#38) — add a stronger tint fallback where `backdrop-filter` is unsupported.

**99. Radial menu** — options fan out in a circle/arc around the trigger button.
How: position items with `rotate(θ) translate(r) rotate(-θ)`, stagger outward; ≤ 6–8 items; keyboard order follows the arc; use for playful/creative contexts or quick actions on touch, not for primary site navigation.

**100. Stacked cards menu** — pages/sections shown as a stack of cards (3D perspective) that fan out; picking one brings it forward and opens it.
How: cards with `perspective` + `translateZ`/`rotateX` offsets, hover lifts one; selection expands that card into the page (shared element #20 / #51).

**101. Grid overlay menu** — a full-screen menu laid out as a grid of tiles (image + title) for each section.
How: CSS grid, tiles reveal with stagger and mask (#54); tiles are real links with visible focus (#37); on mobile a single column list; images lazy and sized (no layout shift).

## Micro-interactions, loaders & effects catalogue

Pattern names as used in component galleries (e.g. HorizonX). Only the *technique* is recorded here, in our own words —
never copy a gallery's paid source. **app UI** = proven fit for dashboards/apps; **brand** = marketing/hero only.

### Loaders & progress (pick ONE family per product)

Which state suits which wait (cart, booking, upload, RFQ, search, offline…): `references/design-terms/loading-states.md`.

**102. Arc spinners** — classic spinner, ring sweep, dual arc, comet spinner (one arc fading into a tail), swirling, concentric rings, morph ring.
How: an SVG `<circle>` with `stroke-dasharray`/`stroke-dashoffset` animated + `rotate`; comet = `conic-gradient(transparent, currentColor)` masked to a ring (`mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 0)`). **app UI**: inline in buttons (`busy`), 16–20 px, `currentColor`.

**103. Orbit spinners** — orbiting dot/circles, twin orbit, intersecting rings, dots ring, radar sweep, clock, gears, cross/line/square.
How: children rotated around a centre (`rotate(θ) translateX(r)`), staggered `animation-delay`; radar = rotating `conic-gradient` wedge with a fading tail. **brand** except radar (fits a “scanning sources” state).

**104. Dot loaders** — pulse, bounce, bobbing, wave, fade, swapping, trailing, triple, grid, liquid (gooey merge), magnetic, drop dot.
How: 3 dots, same keyframe, delays 0/120/240 ms (wave = `translateY`, fade = `opacity`, pulse = `scale`); liquid = `filter: url(#goo)` (blur + alpha threshold). **app UI**: “AI is typing” = triple/wave dots inside the message bubble.

**105. Breathing / pulse glow** — breathing glow, Apple breathe/pulse, scale pulse, ripple, smooth shift.
How: `scale` 1→1.06 + `box-shadow` alpha, 1.6–2.4 s ease-in-out infinite; ripple = expanding ring `scale(0→2.4)` + `opacity 1→0`. **app UI**: live/recording indicators, “clocked in” dot.

**106. Skeleton loaders** — profile/card/table skeletons with a moving sheen.
How: blocks sized like the real content (no layout shift #10), `background: linear-gradient(90deg, base, highlight, base)` with `background-size: 200%` sliding; show only if the wait > 300 ms. **app UI**: default for lists and cards.

**107. Text loaders** — word carousel loader, text loop, falling text.
How: words stacked in a fixed-height mask, `translateY(-100% * i)` steps; falling text = letters with staggered `translateY` + rotate on enter. **app UI**: status lines that cycle (“Διαβάζω ΚΗΜΔΗΣ… Συγκρίνω τιμές…”) — real steps only, never fake progress.

**108. Brand loader / entrance sweep** — a one-off logo animation or a full-screen sweep on first load.
How: SVG stroke draw of the logo or a clip-path wipe, ≤ 800 ms, skipped on repeat visits and under reduced motion. **brand**.

### AI state orbs (one orb, many states)

**109. State orb** — a single orb whose motion tells the AI state: *listening* (reacts to mic level), *thinking/solving* (slow inner swirl), *searching* (scanning sweep), *generating/composing/weaving/shaping* (particles gathering into form), *connecting* (orbiting nodes link up), *working* (steady pulse), *breathing* (idle).
How: one canvas/WebGL or layered `radial-gradient` blobs with blur; drive speed/scale/hue from a `state` prop + audio RMS; transitions between states are interpolated, not cut. Variants by material: prism, crystal, spike, amber/ember sphere, singularity/black hole, tide, particle galaxy. **app UI**: voice assistant and AI chat header — keep it small, pause when tab hidden.

### Buttons & glow

**110. Border glow / rotating ring** — a light travels around the border like a comet.
How: `@property --a { syntax:'<angle>'; inherits:true; initial-value:0deg }`, animate `--a` 0→360deg; ring = `background: <bg> padding-box, conic-gradient(from var(--a), transparent 0 60%, accent, white, transparent) border-box; border: 2px solid transparent`; glow = same conic on a `::before` with `filter: blur(10px)` behind a `::after` that carries the fill (`isolation:isolate`). Speed up while busy. **app UI**: ONE attention item at a time (update banner, “new result”), never on every card.

**111. Halo drift buttons** — a soft light halo follows the pointer inside the button; variants on click: sparks, shatter, shockwave, gravity, decode (text scramble), ripple, calm.
How: pointermove → `--x/--y` → `radial-gradient(circle at var(--x) var(--y), …)`; click effect = short particle/ring burst ≤ 400 ms. **brand** (calm/ripple acceptable for one primary CTA).

**112. Spectrum / neon edge / halo / glow box buttons** — gradient or neon outline with outer glow, often animated hue.
How: gradient border trick from #110 without rotation, `box-shadow` in the accent at 30–50 % alpha; hover raises glow. Check contrast in both themes (#38).

**113. Tactile buttons** — relief (pressed-in), jelly (squash & stretch on press), magnet (pulls toward pointer), interactive hover (icon slides in, label slides out).
How: `:active { transform: scale(.96) }` (jelly = scaleX 1.06 / scaleY .94 then spring back); magnet = translate up to 6–10 px toward pointer within a radius, spring back on leave. **app UI**: press feedback yes; magnet/jelly only on a hero CTA.

**114. Action-confirm buttons** — generate (sparkle shimmer while running), save slide (label slides to a check), join, signal buttons.
How: label + icon in an overflow-hidden track, `translateY` swap on state; success morph to check then back after 1.5 s (#50 pulse to confirm). **app UI**: Save/Generate/Send.

**115. Slide to send / slide to confirm** — drag a knob across a track to confirm an action.
How: pointer drag with `touch-action: none`, threshold 85 %, spring back if released early, keyboard fallback (Enter on the knob = confirm). **app UI**: deliberate mobile actions (clock-in, send payroll, sign) — instead of a confirm dialog.

### Inputs & controls

**116. Effort / range sliders** — sleek, glass, precision (ticks + value bubble), pixel, overdrive (glow grows past a threshold).
How: native `<input type=range>` styled (`::-webkit-slider-thumb`, `::-moz-range-thumb`), fill with `background-size: var(--p)% 100%`, value bubble follows the thumb; ticks for precision. Keep the native element for keyboard/a11y.

**117. Animated checkboxes** — diagonal fill, prism, cross morph, task checkbox (strike-through the label), firework todo (tiny burst on done).
How: real `<input type=checkbox>` visually hidden + styled sibling; SVG check with `stroke-dashoffset` draw 200 ms; burst = 6–8 small dots `scale/translate` outward ≤ 450 ms. **app UI**: task done → check draw + strike; firework only on “all tasks done”.

**118. Switches** — theme switch (sun↔moon morph), neumorphic LED switch, 3D switch, glass radio, glass keys.
How: `role="switch"` + `aria-checked`, thumb `translateX` with spring ease, icon crossfade with blur (#52); neumorphic = paired light/dark inset shadows (needs contrast check). **app UI**: theme switch morph.

**119. Expanding search** — an icon button that expands into a full input in place.
How: animate `width`/`grid-template-columns` 40px→100%, focus the input after expand, Esc collapses and returns focus (#51 expand the same element). **app UI**: toolbars on mobile.

**120. AI chat input / prompt composer** — auto-growing textarea with attachments, model/tool chips and a send button that morphs to stop while generating.
How: `field-sizing: content` (fallback: scrollHeight), max ~8 lines; send→stop icon crossfade; drafts persisted (a draft-saving hook). **app UI**.

**121. Spring tag input** — typed values become chips that pop in with a small spring.
How: Enter/comma creates a chip, Backspace on empty removes last; chip enter `scale(.6→1)` spring 250 ms. **app UI**: skills, keywords, CPV codes.

**122. Option wheel** — a vertical picker wheel (iOS style) with 3D perspective.
How: scroll-snap list, items `rotateX` by distance from centre; keyboard ↑/↓. Use for time/number pickers on touch only.

**123. Stepper** — multi-step progress with a filling connector line and morphing step dots.
How: connector `scaleX` from 0→1 to the current step, done steps become checks; steps are buttons when back-navigation is allowed. **app UI**: payroll/onboarding steps.

**124. Liquid pagination / beacon tabs / morph breadcrumb** — the active marker stretches like liquid between positions; beacon tabs pulse a dot on the active tab; breadcrumb segments morph when the path changes.
How: one shared indicator element moving with `left/width` (stretch = width grows first, then left follows — two staggered transitions); see sliding tab indicator (#91). **app UI**.

### Overlays & feedback

**125. Tooltips** — rise (slides up 4 px + fade), signal (small pulse on the anchor), bounce (spring scale). How: 125–200 ms in (owner: `emil-design-eng` duration table), shorter out; a delay on the first hover (~400 ms), then instant — no delay, no animation — while another tooltip is already open; instant on focus. **app UI**: rise only.

**126. Morph dialog** — the clicked card/button morphs into the dialog (shared element #20). How: View Transitions API (`view-transition-name`) or FLIP; Esc/close morphs back to the origin. **app UI** for detail views.

**127. Dynamic island** — a pill at the top that expands to show live status (call, timer, upload, AI working) and shrinks back.
How: one element animating `width/height/border-radius` with spring; content crossfades; `aria-live="polite"`. **app UI**: background jobs, active clock-in timer.

**128. Face ID / haptic ring / success seal** — biometric-style scan line then a check; a ring that “ticks” on press.
How: SVG paths drawn in sequence; pair with `navigator.vibrate(10)` on supported mobiles. **app UI**: after 2FA/passkey success only.

**129. Pull to refresh (with stats)** — pull down beyond a threshold to reload; the header shows what changed.
How: only at `scrollTop === 0`, resistance (#53 rubber band), threshold ~70 px, spinner then “3 νέα”; never fight native browser pull-to-refresh (`overscroll-behavior-y: contain`). **app UI** on mobile lists.

**130. Unlock wave card** — a locked card reveals content with a wave/liquid wipe after an action. How: `clip-path` path or mask animated. **brand**.

### Cards, menus & content

**131. Glow cards** — luminous card, neon glass card, pixel card (pixel grid lights up on hover), wallet/balance card (number counts up, sparkline draws).
How: spotlight following pointer (`radial-gradient at var(--x) var(--y)` on `::before`), glass = `backdrop-filter: blur()` over a gradient; balance = tabular numbers (#8) + count-up ≤ 800 ms. **app UI**: KPI cards (count-up + subtle spotlight), not neon.

**132. Ticket / wallet visuals** — cinema ticket (perforated edge, tear), ember wallet (stacked cards fan).
How: `mask` with radial-gradient holes for perforation; stacked cards with `translateY/scale` offsets. **brand**.

**133. Menus** — flowing menu (rows reveal a marquee image band on hover), curtain menu (panels drop like a curtain), orbit nav (items on a circle).
How: see navigation patterns #74–#101; marquee = duplicated track `translateX(-50%)` loop. **brand**.

**134. Testimonials / galleries** — (seven full sections with code: #767–#773 in `references/design-terms/effects-catalogue-xix.md`) stagger testimonials, switcher, accordion gallery (panels widen on hover), orbit cards, scroll stack (cards pin and stack while scrolling), skewed carousel, motion ticker.
How: accordion = flex-grow transition; scroll stack = `position: sticky` with increasing `top` + scale on the covered card; ticker = infinite marquee, pause on hover/focus. **brand** (scroll stack OK for onboarding).

### Pointer, physics & 3D (brand only unless noted)

**135. Pointer physics** — fluid cursor, trails (persistence, velocity, exiting, spin, flow follow, tile apart, innerscape), pixel drift, magnetic dots, spring matrix (grid of dots that springs away from the pointer), wave physics, symmetric wave.
How: canvas loop with `requestAnimationFrame`, spring per point (`v += (target - x) * k; v *= damping`), pause when off-screen (IntersectionObserver), disabled on touch and reduced motion.

**136. Particle shapes** — particle winding, pulse, wobble, galaxy; origami (folding planes).
How: canvas/WebGL points along parametric curves; cap ~2–5k points on mobile.

**137. 3D & perspective** — dotted/mirror globe, grid dive, grid tunnel, grid sweep, opal loop, gallery rise/zoom/orbit.
How: CSS `perspective` + `translateZ` for simple ones; three.js for globes (points on a sphere from lat/lon). **app UI exception**: a dotted globe/map for geographic data only if it shows real data.

**138. Comparison slider** — before/after with a draggable divider (see #22 before/after hero). How: `clip-path: inset(0 0 0 var(--p))`, range input for keyboard.

### Textures & shaders (image / background treatments — brand)

**139. Print & screen textures** — dither (Bayer/blue-noise), halftone, ASCII/braille glyph fields, line screen/engraving/linocut, mezzotint/stipple, riso offset/screen print (misregistered colour layers), letterpress/emboss, xerox, newsprint, CRT phosphor/scanlines, VHS tracking, pixel sort, slit scan, chroma shift/anaglyph, light leak, gradient map (thermal/infrared/solarize), blueprint/ink crosshatch, stained glass (Voronoi cells), knit/cross-stitch, mosaic, contour map.
How: a fragment shader or `<canvas>` pass over an image/video: sample luminance → map to pattern (threshold matrix for dither, cell size for halftone, glyph ramp for ASCII). CSS-only approximations: `mix-blend-mode`, `filter: url(#svg-filter)` (feTurbulence for grain, feColorMatrix for gradient maps). Render once to a static image when it does not move. Damaged film (grain + scratches + light leaks): grain from `feTurbulence` (or a small noise tile) at 4–8 % opacity; scratches = 1–3 thin vertical lines at random x that jump every few frames (stepped, not smooth); light leak = a warm `radial-gradient` at a corner with `mix-blend-mode: screen` that drifts slowly; optional gate weave (±1 px `translate`) and a faint flicker in brightness. Live only in a hero or video frame, never on UI; static frame under reduced motion.

**140. Glass blocks** — fluted glass (vertical ribs refracting what is behind), frosted glass, liquid glass strips.
How: fluted = repeated `linear-gradient` highlights + `backdrop-filter: blur()` per strip with slight horizontal offset; costly — use on one hero area.

**141. Animated gradient & line shaders** — mesh/stripe gradients, grain gradient, iridescent/liquid-metal flow, halo drift, topographic contour lines, filament/silk lines, comet streaks, light warp, dot-grid lit by moving light fields, Siri-style voice wave, neural-noise lines bending around the pointer, liquid surface.
How: full-screen quad fragment shader (time-based noise: simplex/fbm → colour ramp), or CSS: layered `radial-gradient`s with animated `background-position` + SVG grain overlay at 4–8 % opacity. Limits: pause offscreen, cap DPR at 1.5, static poster under reduced motion, never behind body text without a solid scrim. **app UI exception**: a very subtle grain/dot-grid gradient in page heroes; Siri-style wave for the voice assistant.

## Effects catalogue II — motion galleries, explore library, textures

Second, complete pass over a commercial effects gallery (tools 326 items, explore library 521, textures 76, shaders 33). Technique only, in our own words — never the vendor's code. Fallback rule for EVERY entry: under `prefers-reduced-motion` show one readable static frame (no substitute animation), pause offscreen (IntersectionObserver) and in hidden tabs.

### Motion tokens & rules seen across the whole library
**142. Two-curve loop tokens** — almost every loop uses ONE ease-in-out cubic `cubic-bezier(.65,0,.35,1)` at 1.2–2 s; anything that falls uses a gravity curve `cubic-bezier(.55,0,1,.45)`; constant spins/scans are `linear`. UI transitions take their durations and curves from the owner, `emil-design-eng` (UI under 300 ms, ease-out for enter AND exit — never ease-in on UI — exit a little faster than enter). Keep all curves in one tokens file.
**143. Direct manipulation = 0 ms** — whatever follows the finger/pointer (slider thumb, drag) is linear and immediate; easing only on keyboard steps and on release. A fling carries at most ONE slide. Context menus scale .98→1 from the pointer; palette travels ≤ 12 px; validation shake 240 ms (none under reduced motion); "Copied" announced only after the clipboard write succeeds.
**144. Springs as CSS `linear()`** — compute a critically damped spring (e.g. stiffness 320, damping 36) once and export it as a `linear(...)` easing, so CSS transitions get spring settle with no JS.
**145. Fixed-timestep canvas loops** — simulate at a fixed 60 steps/s and interpolate drawing, so 120 Hz screens don't run 2× fast; stop on `visibilitychange`.
**146. Visible pause for ambient motion** — any autoplay/ambient loop > 5 s gets a Pause control (may be visually hidden until focused) — WCAG 2.2.2.
**147. Forceable states** — every component can be forced into idle/hover/active/busy/done for review, so each state's contrast is checked on its own.
**148. Travel gate for pointer emitters** — trails/particles emit only after N px of pointer travel, with an enter/hold/exit lifecycle; idle jitter emits nothing.
**149. Reveal mode, chosen once per site** — once / reversible (scrubbed) / directional (different enter vs scroll-back). Content readable if the effect never runs.

### Controls & data UI (app UI-relevant)
**150. Tick-ring progress** — a ring of ~72 ticks around an upload button; tick *i* lights when progress ≥ i/72; the same button changes role pick files → "Αποστολή N" → done. SVG/CSS only. app UI: PDF upload to OCR.
**151. Morph breadcrumb** — a long trail collapses into "⋯"; it unfolds one level at a time (crumbs blur in staggered) and a highlight slides between crumbs. app UI: Έργα › Έργο › Φάκελος › Αρχείο.
**152. Hide-then-reveal numbers** — sensitive totals/IBAN masked by default, revealed on press/hover-and-focus (or after re-auth), "lock again" reverses. app UI: payroll, banks.
**153. Liquid pagination window** — the current-page marker stretches toward the target, thins in flight, lands with a tail; the number window re-centres (5/7/9 slots).
**154. Glass segmented control** — the selected pill slides to the option; arrow keys move it. Period filters (Μήνας/Τρίμηνο/Έτος); no overshoot on everyday UI (#66).
**155. Named-stop slider with "recommended"** — 5–6 labelled stops, one badged as recommended; colour builds per stop. For AI effort/cost tier. No sound, no burst in an app UI (sound always opt-in, off by default).
**156. Pull-refresh KPI card** — pull a KPI card: ring of dots fills, number counts up, dot-matrix mini chart regrows, sheen passes, and a polite live region announces "Ενημερώθηκε: …". Dot-matrix charts (columns/waffle/heatmap) also work statically on dashboards.
**157. Stepper with directional content** — step content slides in from the side it comes from (forward → from right, back → from left), 0.4 s; Back/Next/Complete.
**158. Gantt with touch-safe manipulation** — drag a bar or its edges, plus keyboard and date fields; on touch a swipe scrolls the timeline and a TAP opens the date fields (bars never trap scrolling); a dropped bar settles with a short spring; today line + dependency arrows. app UI: construction schedules.
**159. Accessible reorder / kanban** — drag by handle + keyboard pickup + visible up/down buttons; every move announced in a live region; on touch drag starts after a long press; WIP limits announced when exceeded.
**160. Linked hover list ↔ plan** — hovering/focusing a row lights its pin on a plan/map/photo and vice versa (CSS `:has()`); on narrow screens the list moves under the image. app UI: defects/rooms/equipment on a floor plan.
**161. Pin-and-zoom inspection** — numbered pins on a photo/plan; tap zooms ~2–2.3× and pans to it, another pin pans across, tap outside zooms out; side list synced. app UI: snag list on site photos.
**162. Calendar heatmap ↔ isometric skyline** — one dataset, two views: day grid, toggled into extruded isometric bars on canvas 2D (drag to rotate); legend hover isolates a band. app UI: attendance, daily production, hours per project.
**163. Filter shuffle (FLIP) + count** — chips toggle; remaining cards glide to new places (measure–invert–play), removed fade, the result count is announced politely.
**164. Swipe-to-delete with Undo** — row past threshold collapses (height then opacity, 180 ms ease-out (#60)), short swipe springs back; delete button for mouse/keyboard; Undo toast restores.
**165. Stacked attachments spread** — photos/attachments rest as a small stack and spread into a row on hover/focus, hovered one lifts.
**166. Front item opens a detail panel** — selecting an item lifts it into a fixed-size focus frame beside the list (number + title), never fullscreen.
**167. Sheet stack / what's-new deck** — three cards in perspective; the front sheet slides away and the rest rise; dots, drag, keyboard.
**168. Stepped ticker** — hold N ms, then move exactly one slot with a chosen ease; pause on hover/focus, real arrows. app UI: new tenders / alerts feed.
**169. Status LED in toggles** — a small LED in the switch thumb changes colour: a second, non-positional on/off cue.
**170. Small-button motions** — dot-fill hover (a dot at the edge grows to fill the button while the label swaps), letter-by-letter state change ("Παρακολούθηση" → "Παρακολουθείται", 25 ms/letter), 3-width search (rest → hover wider → focus widest).
**171. Three-meaning tooltip** — default / info / alert, each with its own accent; fade only under reduced motion.

### AI transparency (AI chat, AI Team, bots)
**172. Agent-transparency set** — reasoning steps (current spins, done get ✓, under "Σκέφτηκε 12″"), tool-call card (status, duration, expands to input/output), approval gate (allow once / for session / deny + locked record of who and why), checkpoint restore with diff, cost meter vs budget, numbered citations previewed on hover AND focus, chat auto-scroll stops when the user scrolls up + "jump to latest", live log where stream and autoscroll pause independently.
**173. Thinking-orb meanings** — map each real step to one orb motion: searching = dotted globe with scan band, solving = sphere slices turning a quarter at a time, connecting = drifting graph with signals along links, listening = rings on two out-of-phase sines, "generating" = word whose letters pop in sequence. Never decorative — only real `ai:step`s.
**174. Prompt composer details** — one action button that is send / record / stop; voice meter with separate attack and release so it doesn't flicker; example prompts drifting in the empty field to teach what to ask.

### Galleries, scroll & pointer (mostly public website)
**175. Hover-reveal list** — large text rows (projects); hover/focus shows a floating image card near the cursor. One family, variants differ only in entrance: curtain, diagonal, wipe, seam, shutter (masks); placard/column (panel then image); swing/bloom/pivot/squash (rotation/spring); deal/fan/cascade/spiral/swarm (many copies). Pick ONE calm variant.
**176. Scroll formation engine** — one scrubbed engine with presets: depth (resolve from deep Z), fan, stack→fan, shuffle, sweep; grid bloom/deck/split; helix (cards around a turning column). Final grid state = fallback.
**177. Self-scrolling 3D column** — constant px/s seamless loop; each card's rotateX/translateZ from distance to centre; variants: hard hinge, three-state flare, speed blur, hold-to-read.
**178. Door-fold / glass-rim sliders (WebGL)** — centre card flat, neighbours rotate away like doors with velocity smear + RGB fringe; or cards seen through a curved glass band at the frame edge; velocity-reactive bend (bends more the faster you drag). Public portfolio only, one per page.
**179. Rings & decks** — perspective rings where the front item lifts into a focus frame; tumble ring (drag tumbles, eases back to idle turn); lanyard cards that swing (pendulum spring) and flip to a details back; orbiting entrance (stack blooms then orbits, re-flips every few s) for client logos.
**180. Type reveal / media from the headline** — an image frame opens inside a line of type as it crosses the viewport; or media grows from a small shape in the headline to full bleed (`clip-path: inset()` scrubbed); scroll-lit statement (words go dim→lit with scroll).
**181. Scroll expand header** — clipped media (~44 % width, large radius) opens to full bleed as you scroll past, with title/scrim/alt.
**182. Section-aware header** — sticky header inverts as it crosses dark/light sections (`data-theme` + IntersectionObserver, or `mix-blend-mode: difference`).
**183. Pinned deck over a giant word; curved section tops** that flatten as they enter; tile-flip section transition (7×7 tiles flip in a diagonal stagger); full-width wordmark footer (fit-text, letters rise).
**184. Frame-sequence scrollytelling** — 100–400 pre-rendered frames on canvas by scroll progress or one step per wheel tick; separate portrait/landscape sets, keyframes preloaded first, AVIF/WebP. Drone/BIM walkthroughs.
**185. Self-drawing technical drawing** — SVG line art draws itself (`stroke-dashoffset`), layers separate along their axes, numbered callouts and dimension lines appear; one CSS variable recolours line/solid/glow looks. Both app UI (explainers, empty states) and public ("how we build").
**186. Causal isometric scenes** — isometric SVG where motion follows real cause and effect (trucks drive cab-first and turn at junctions, packets stop at each layer) via `offset-path`. Workflow/logistics explainers.
**187. Sketch → photo reveal** — pencil draws the sketch (~3 s, with counter), the photo spreads from the centre, then the pointer drags a fading mist that shows the sketch through; toggle button "σχέδιο / ολοκληρωμένο" as non-pointer path. Ideal construction hero.
**188. 3D build-sequence explorer** — model assembles on arrival, explodes into layers; side rail flies the camera to parts, numbered pins, presets assembled/exploded/profile; building variant isolates a floor and toggles structure/MEP/heatmap. Lazy three.js, poster + parts list fallback.
**189. Video projection on cubes** — one video sliced across a field of cubes (each samples its own UV), a mask image decides which cubes build (logo/building silhouette).
**190. Liquid reveal & depth scan** — pointer paints a second photo over the first, the paint slowly dries back (decaying mask canvas) — organic before/after next to a keyboard slider; depth scan = luminous grid sweeping a photo via a depth map ("surveying" look).
**191. Light rays** — one volumetric-shaft shader with presets (paper light with mullion/leaf shadows, golden hour, sunrise driven by scroll, flashlight on pointer, eclipse, prism). Public hero; static gradient poster.
**192. Logo intros & kinetic type** — liquid glass lens rolling over a logo; ASCII that bends then decodes into the logo; wordmark opening into rows of kinetic type on scroll; text ring (phrase repeated so the lap closes exactly: repeats = circumference / phrase width); text on an SVG path (`textPath` + animated `startOffset`); "appear text" wall of one word wiped until one survives. Once per session at most.
**193. Cursor-lit lattice** — line lattice whose cells light within a radius of the pointer (linear/smooth/sharp falloff), click sends a ring pulse. At ~5 % opacity usable for an app UI login/empty-state background.

### Textures & shaders (beyond #139–#141)
**194. Textures are filters, not wallpapers** — the "texture" looks are live image/video filters (~12 engines behind 76 names). Render static looks ONCE to an image; never run them live in an app.
**195. Text-in-tone and subject masks** — dither dots replaced by real characters (digits, company name) placed only in shadows or highlights; glyphs only inside the subject mask with a flat field around; glyphs on lit tiles over a dark lattice.
**196. Multi-level ordered screen** — Bayer threshold quantised to 4 grey levels (softer than 1-bit). Brand-consistent treatment for site/project photos; cheap, static.
**197. Directional contour glyphs / line engraving** — Sobel edges → line glyphs (/ \ | –) rotated to edge direction; reads as an architectural drawing. Strong for building photos.
**198. Contours from images & topographic flow** — iso-bands of luminance drawn as arrows/digits; or `fract(height)` contour lines of slowly advected noise with distance-based blur. Projects map / Radar header (very dim).
**199. Riso compositing & star flares** — two halftone plates offset a few px, mixed additively (glow) or multiply (overprint) or knocked out; echo/fading blur ghosts; cross flares on the brightest N pixels.
**200. Holographic foil** — view-angle/pointer-driven rainbow ramp masked by facets/moiré/weave/strands, sparkles on highlights only. Certificates/ISO badges on a public site; never in the app UI.
**201. Baked emboss/deboss** — brightness as height → normals → one light angle → paper-fibre noise; bake to a static image. Blind-embossed logo on the login card or a PDF cover (zero runtime).
**202. Lit dot grid** — fixed dot grid whose radius/brightness come from 2–4 slowly drifting soft light fields + edge fade (CSS: dot `radial-gradient` masked by animated blurred blobs). Best app UI background for login/empty states.
**203. Centre-dimmed shader** — multiply the flowing shader by a radial dim where the text sits, instead of a solid scrim (contrast still ≥ 4.5:1).
**204. Dithered fill level / halftone ring** — plasma or wave height field through a Bayer matrix into 2 colours with a fill level ("% complete" as a dithered water line); halftone dots around a ring whose size follows a travelling wave (AI/loading emblem).
**205. Rain reveal, motion-trace memory, ink-current lines** — falling streaks whose splashes build a reveal mask (once); frame-difference buffer fading over N ms coloured by age (video); parallel lines swelling with brightness and drifting on slow noise. Public only.

### Small loaders not in #102–#105
**206.** Wave physics (a dot runs along bars; bars near it grow and leave a wake — delay by index), symmetric wave (bars from the centre outward — delay = distance from centre), spring matrix (3×3 dots scale in a diagonal wave — delay = row + column), morph ring (4 dots merge and split), drop dot (gravity curve + squash on landing).

**app UI shortlist from this pass:** #142–#149 as rules; #150 OCR upload, #151 breadcrumb, #152 payroll/IBAN masking, #156 KPI refresh, #158 Gantt, #160–#162 plans/defects/attendance, #163 filters, #172–#174 AI transparency, #202 login/empty-state background. Everything in #175–#201 is for a public company site (one WebGL effect per page, headline rendered first, static poster).

## Practical hacks and layout tips (#207–#215)

**Load `references/design-terms/practical-hacks.md` when** building or reviewing any form or submit button (disable on submit, Enter to submit), theme switching or dark mode (no theme flash), button sizing and padding, body text weight, text on coloured panels, heading spacing, or a landing-page CTA vs an in-app button — and on every full UI review. Each entry: rule, why, how, check.

## Effects catalogue III (#216–#225) — public-site showpieces

**Rules for all ten:** public company site only unless the entry says otherwise; at most ONE showpiece per page, and the headline/content renders before it. Durations, easing and stagger come from `emil-design-eng` (the owner of shared motion values) — no numbers are set here. `prefers-reduced-motion: reduce` → the static final frame. Pointer-driven effects run only under `@media (hover: hover) and (pointer: fine)`; touch gets the static or tap version. Animate `transform`/`opacity`/`clip-path`/masks only; pause the rAF loop when the tab is hidden or the element is off-screen (IntersectionObserver); WebGL is lazy-loaded with a poster image.

**216. Layered image reveal** — one picture split into depth layers (background · subject cut-out with alpha · foreground/text) that reveal one after another as the section enters, each with a small parallax offset, so the photo "assembles" in depth. How: 2–4 stacked images, each `clip-path: inset(100% 0 0 0)` → `inset(0)` in sequence (stagger from the owner), scrubbed by a scroll timeline (`animation-timeline: view()` or ScrollTrigger). Use: project hero (site → structure → people). Fallback: the flattened single image; `alt` on the base layer only, the rest `alt=""`.

**217. Pixelate on move** — an image turns blocky (pixelated) while the pointer moves over it and resolves back to sharp at rest — or the inverse: pixelated at rest, sharp under the cursor. How: canvas/WebGL fragment shader `uv = floor(uv * cells) / cells`, with cell size driven by smoothed pointer velocity (lerp, decays to sharp) or by distance from the pointer; no reliable CSS-only version. Use: portfolio thumbnails, a reveal of a finished project. Never on text, figures or ERP data. Related: dither (#139) is a fixed texture; this one reacts to movement.

**218. Draggable stickers** — badges scattered over a hero (ISO certificates, "since 19xx", awards, client logos) that the visitor can pick up and throw: lift shadow + scale on grab, rotation from drag velocity, inertia on release, raise z-index of the last one touched. How: Pointer Events + `setPointerCapture`, position via `transform` only, inertia = velocity × decay per frame, clamp to the container (optional spring back home). `touch-action: none` on the sticker only — never on the page. A11y: purely decorative (`aria-hidden="true"`) or keyboard-movable with arrow keys; information never lives only in a sticker.

**219. Hero hover reveal** — the hero shows image A; a soft circle (or blob) following the cursor reveals image B underneath (render → finished building, sketch → photo, day → night). How: top layer `mask-image: radial-gradient(circle var(--r) at var(--x) var(--y), transparent 98%, #000)` (or the inverse on the lower layer), pointer sets `--x/--y` through rAF, `--r` grows on enter and shrinks on leave. Touch: tap-and-hold, or fall back to the before/after slider. Same family as the spotlight-reveal hero effect; this one swaps two images instead of lighting a dark one.

**220. Endless panels** — a horizontal (or vertical) row of panels/cards that scrolls with wheel or drag and wraps seamlessly forever, with a little skew/scale from velocity. How: render the set twice, position with modulo `((x % w) + w) % w`, wheel + drag feed a target that the current position lerps to (GSAP `horizontalLoop`/Observer, or hand-rolled). Must: a visible pause control, keyboard focus brings the focused panel into view, no auto-scroll under reduced motion, and never hijack vertical page scroll except inside a pinned section the user can scroll out of.

**221. Moving sky** — a slow, living sky behind the hero (clouds drifting at different depths, optional time-of-day gradient), e.g. a building photographed against a sky that keeps moving. How: building/foreground as a cut-out over 2–3 cloud layers looping `translateX` at different speeds (parallax), or an fbm-noise cloud shader; time-of-day colour optional from local time. Ambient only — very slow, no attention grab; pause off-screen; reduced motion = one still frame. Keep the layer count low (each is a full-width composited layer).

**222. Frosted glass glow** — a frosted panel (`backdrop-filter: blur() saturate()`, 1px alpha border, inner top highlight) with a soft light that follows the pointer across its surface and rim. How: `background: radial-gradient(<size> circle at var(--x) var(--y), rgb(255 255 255 / .12), transparent 40%)` over the blur, rim glow through a masked border layer; `@supports not (backdrop-filter: blur(1px))` → solid semi-opaque fill. **The one app UI-usable entry here**, sparingly (login card, command palette): text over the blur still ≥ 4.5:1, never stack several blurred layers (GPU cost), glow off on touch. Material reference: #140.

**223. Live design file** — a section staged as a design-tool canvas: frames, a selection box with handles, measurement labels, and named cursors that move, edit text and change colours on a scripted loop — "this is how we plan and design". How: DOM/SVG scene driven by one timeline (GSAP), cursors are absolutely positioned elements with name tags; the content is real (our own drawings/projects). Name cursors by role ("Μηχανικός", "Αρχιτέκτονας"), never real people (GDPR). Public only — in the app UI it would read as real collaboration. Pause off-screen; reduced motion = the final composed frame.

**224. Image trail** — moving the cursor leaves a trail of photos (projects) that pop in at the pointer and fade/scale away. How: a pool of 8–12 reused `<img>` (round-robin), a new one placed when the pointer has travelled more than a distance threshold since the last (distance, not time — so a still cursor leaves nothing), enter/exit timings from the owner, images preloaded and small (thumbnail size). Off on touch and under reduced motion. Use: projects/portfolio hero; never over text the visitor is reading.

**225. Hand behind the glass** — the illusion of a hand (or object) pressed against the back of frosted, misted glass: blurred and pale everywhere, sharp and darker where it "touches", the contact point following the pointer, with a condensation texture. How: two copies of the same image — blurred behind, sharp on top masked by a radial gradient at the contact point — under a frosted overlay with a noise/droplet texture; WebGL refraction for the full version. Theatrical: one per site, hero or teaser only, static poster fallback, never in the app UI. Foggy-window wipe variant: the glass starts fully misted (blurred copy + pale tint + droplet texture) and the pointer wipes clear streaks that slowly fog over again — a decaying mask canvas as in #190 (paint with a soft brush, fade the mask a little each frame), droplets as a static normal-mapped texture; touch = drag to wipe; a "clear the glass" button as the non-pointer path; reduced motion = the clear image.

**app UI shortlist from this pass:** only #222, sparingly. #216–#221 and #223–#225 are public-site only.

## Effects catalogue IV (#226–#343)

**Load `references/design-terms/effects-catalogue-iv.md` when** a request names any of these, or when building or reviewing a mobile/app-like interaction, a brand landing page with a mascot or product, a gallery or carousel, or auditing a page for a generic AI-made look. Durations come from `emil-design-eng`; † marks entries defined from the name only.

- **A. Mobile & app micro-interactions #226–#245:** OTP fusion, liquid tabs, reaction dock, liquid rating, split confirm, live download, magnetic save, dynamic call, liquid copy, hold to delete, slide to pay, voice note, elastic volume, share bloom, live search, cart stepper, book flip, walkthrough zoom, Face ID unlock (→ #128), theme switch (→ #118).
- **B. Hero scenes & transitions #246–#265:** lantern arcade, CRT dive, night switch, levitating object set, halftone hero, virtual try-on, print ring, film box set, specimen corridor, furnace gate, record wall, particle morph, dot-matrix reveal, floral scramble, rift transition, grid collage, warped grid, warm blush canvas, giant display type, liquid distortion (→ #23).
- **C. Mascot-led brand page #266–#287** (adapt to the own brand and mascot, never copy): winking mascot, cursor-reactive mascot, below the fold, full-screen flavour blast, live 3D pack flip, sliding folder drawers, peeking mascot arch, rotating gossip deck, censored finale, centred hero box, elastic arched paper hero, boxed about section, scrapbook + peeling tape, tiny swatch dots, radial dial + curtain sweep, pinned multi-axis story track, split squircle + tape, dropping physics discs, expanding label, floating notch, gooey split, sticker.
- **D. Gallery formations #288–#306** (one engine, `t = i − focus`): lens strip, peacock fan, page peel, lens arc, swipe stack, riffle deck, accordion, runway, lens column, spotlight grid, breathing deck, tide, double helix, domino flip, rolodex, lens twin, drum, lens bloom, lens diagonal.
- **E. Direction rules #307–#325:** built for the apps world, next stop, frog leap, spotlight, liquid glass, kill the card grid, break the flat row, fake 3D in 2D canvas, tie motion to scroll speed, never reload white, morph details, radial curtain menu, monumental type scale, image over text, break the z-axis, studio light real shadow, Swiss grid 60% empty, liquid glass control dock, one living hero moment.
- **F. AI-made tells to avoid #326–#343:** arrow in every button, dots between words, overused eyebrows, cream background, one italic headline word, sparkle icons, the word "quiet", numbered sections, pulsing green dots, blurry hero glows, Instrument Serif by default, coloured left borders, three icon cards in a row, pills above the headline, made-up stats, two-word sentences, everything fading on scroll, dithered photos by default.

## UI styles: build recipes (#344–#355)

**Load `references/design-terms/ui-styles.md` when** a request names one of these styles or a page is being built in one: liquid glass, neumorphism, neo-brutalism, claymorphism, plasma glow, skeuomorphic hardware, retro OS, hand-drawn sketch, Bauhaus, Swiss editorial, CRT terminal, risograph. Each entry gives tokens, signature CSS, the contrast trap and where it fits. **Which** style suits a brief is decided by `site-style-director` (fit matrix); this file says **how** to build it. app UI: only liquid glass (floating controls, sparingly) and Swiss editorial (layout discipline).

## Footer patterns (#356–#362)

**Load `references/design-terms/footers.md` when** building, restyling or reviewing a site footer, or a request names one: frosted glass footer, background reveal (curtain/sticky) footer, stretching letter footer, parallax footer, blurred logo footer, staircase footer, hover image footer. Rule: one treatment per site, the links and legal line work without it, static under reduced motion. Hero parts (eyebrow, declutter, typeface, font size, imagery, layout, header, preloader, text reveal, media switch) live in `references/hero-and-scroll-scenes/hero-anatomy.md`.

## Site parts by job and sector (P, N, F codes)

These say **what** a part contains for each of 20 sectors; the numbered entries say **how** it looks and moves. `= #NN` in a line points back to the technique held here.

**Load `references/design-terms/loading-states.md` when** choosing what to show during a real wait: skeleton by content type, determinate progress, indeterminate wait, logo drawing, image reveal, button and action states, backend stages, small spatial objects, view changes, or slow network, offline, cancel and retry. Default is P000: no page cover.

**Load `references/design-terms/navigation-by-sector.md` when** planning a header, mega menu, double navigation, sidebar, bottom bar, full-screen menu, in-page links, search-led navigation, an adaptive header or a guided route, for any kind of site.

**Load `references/design-terms/footers-by-job.md` when** deciding what a footer contains: site map, final invitation, local presence, trust, sign-up, after-sales support, typographic signature, next item, settings and company details, or a visual close.

## Effects catalogue V (#363–#412): transitions, intros, text reveals

**Load `references/design-terms/effects-catalogue-v.md` when** building or reviewing a page transition (blur-fade, overlap, blinds, shutter, staircase, inset clip-reveal, framed card swap, dropping sheet, endless case study), a section boundary (column cover, pixel blocks, slats, card joins the grid, scroll accordion strips), a preloader or intro, a text reveal (colour wave, highlighter strip, gradient sweep, own-letter scramble), number flow (odometer digits), a custom video player, progressive blur, a screen-edge AI glow, a button hover (letter roll, arrow detach, directional fill, goo), dim-the-siblings lists, a shared morphing menu panel, or a 2D infinite gallery. It also holds conventions by style and industry. Rules: one item per family per site; intros obey hero-anatomy rule 8 (about 1 s, over rendered content, skippable); pinned scenes need the fragment-link fix. app UI: only #363, #387, #390–#392 and #404.

## Effects catalogue VI (#413–#439): mobile app motion, textures, landing effects

**Load `references/design-terms/effects-catalogue-vi.md` when** building or reviewing mobile app motion (shrinks on scroll, floating pill, grows into a menu, swipe between tabs, animated tab icons, search at the bottom, push-over drawer, hold for shortcuts, collapsing title, swipe back anywhere), a texture (ASCII gradient, 1-bit dither, particle glow, sand grain, duotone dither, LED screen, dot matrix, starlight stipple), or a landing effect (holographic card, liquid metal, scrollytelling, magnetic button, cover flow, dock magnification, FLIP, horizontal scroll, curved wipe). It also maps names already covered elsewhere (image trail, text roll, stacking cards, split-flap, CRT, pinning...) to their entries, and points to the library skills `lenis`, `gsap-*`, `vanta` and `react-bits`. Rules: every gesture has a visible equivalent; textures render once (#194); app UI: #413, #416–#418, #421, #422.

## Effects catalogue VII (#440–#463): UX rules, scroll types, loading screens, website effects

**Load `references/design-terms/effects-catalogue-vii.md` when** applying recognition over recall or inline validation (timing: blur first, then live while fixing), building a scroll type (fade up, scale in, parallax speed layers, scroll progress bar), a loading screen (push reveal, orbiting text, aurora ring, water fill logo, letter assembly, column split, ring counter, sliding counter, split-line reveal, logo + percent), or a website effect (fluid simulation, scroll-driven 3D object, pond ripple, glass shatter, silk page, pour scroll, sunset scroll, follow text). It also maps names held elsewhere (chunking and change blindness in `ux-laws`, 3D carousel, mask reveal, halftone, text scramble, hover preview, flashlight, book flip, liquid glass) to their entries. Rules: loaders never gate content, ≤ 1 s or real progress, once per session; scroll types decorate an already laid-out final state. Construction fit: #449, #455, #457, #461.

## Effects catalogue VIII (#464–#499): motion hacks, services sections, everyday site patterns, surface details, background materials, playful 404 pages

**Load `references/design-terms/effects-catalogue-viii.md` when** a field shakes on error, the theme is toggled (instant switch, no colour transitions), a drag or swipe hands off to a spring (velocity springs), a services/expertise section is designed (deck drop, self-drawing icon tiles, sticky stage stack, one-sentence services, three-column scrollytelling index, cursor label over offer cards, tinted card deck with line reveal, grouped service index), or when building site search, a contact button, a cookie banner, an FAQ, a back-to-top button, "updated on" dates, a print stylesheet, a skip link or UTM tracking, matching icon weight to text, a blurred modal backdrop, dynamic viewport units (`svh/dvh/lvh`), multiply-blended product photos, or a background material (ornamental rug pattern, marbled paper, crushed velvet, pressed flowers, wasp-nest paper comb), or a playful 404 page (fixed-shooter of digits, paddle-and-ball through 404, falling-block puzzle, warp starfield, maze home, number rain, hidden-object search — generic genres with own art, never a named game's look). It also maps names held elsewhere (scale from 0.97, press feedback, directional slides, `height: auto`, tooltip skip delay, rubber banding, Hick/Doherty/Postel/Tesler/goal-gradient in `ux-laws`, dark mode toggle, loaders, sticky headers, hover/error/success states, confirm modals, concentric radius, alpha borders, OKLCH, masked edges, thermal gradients, 3D particles, fluted glass, ASCII/pixels, CRT, damaged film, water ripples, iridescent shapes, foggy windows, liquid metal) to their entries.


## Effects catalogue IX (#500–#582): intros, page transitions, micro-interactions, UX principles, polish, cookie banners

**Load `references/design-terms/effects-catalogue-ix.md` when** building or reviewing an intro or preloader (sliced letters, icon steps aside, blurred clip, hero drop, focus pull, liquid typography, film frame, grid collapse, origami, portfolio intro, image flip, slot stop, lightning, chromatic align), a page transition (scribble, colour stack, logo cover, bending images, brushstroke), a micro-interaction or button (success check, avatar group, card stack hover, input clear dissolve, liquid arrow, fast-forward, side swap, viewfinder), a UX principle (user control, system status, feedforward, poka-yoke, hover intent, illusion of completeness, object constancy, common fate, inertial scroll, toast stacking, pose to pose, visual hierarchy), a polish or spacing rule (alignment lines, og:image, 24 fps, group fades, hanging quotes, spacing scale, sticky action bar, total price, live preview), an effect (magnifier, text pressure, video ribbon, pixel creatures, season swap), the text animation set, or the terms drop cap, ligature, truncation, lightbox, ink trap, badge, bottom sheet, swipe to delete, above the fold, floating action button, segmented control and infinite scroll, or a cookie banner style (13 looks from floating card to preference dashboard, with measured contrast and the consent rules). Its last table maps every other name from the author's notes to its existing entry.

## Effects catalogue X (#583–#605): portfolio sections, services rows, second versions

**Load `references/design-terms/effects-catalogue-x.md` when** designing a portfolio or projects section (photo row with expanding project, circle/clock selector, hotel slider, picture in picture, thumbnail strip), services rows (unfolding, diagonal entry, expanding horizontally or vertically, dark hover with hidden image, content shift, collapsed until hover, extra images on hover), or when a name has two versions and the second is wanted: round-trip page change, half-blurred logo footer, letters that turn into photos, logo letters slide in and lift, small-logo swipe hero, logo-filled loader with massive type, video on the right, layered drawer from the top, whole-site diagonal, page drop with page previews. Its tables set version A against version B and map names held elsewhere. Rules: one scrubbed row effect per page, hover reveals also work on focus and touch, public site only (app UI: #594 as a plain accordion).

## Effects catalogue XI (#606–#617): "how it works" sections, high-craft micro-transitions

**Load `references/design-terms/effects-catalogue-xi.md` when** designing a process, steps or "how it works" section (dial with progress ring, stacking step cards, spotlight steps, sticky list with a moving dot, staircase, behind the scenes footage, tilted cards) or a micro-transition: toggle squash, skeleton handoff, button to progress, velocity tilt, liquid heart. It also maps hold to confirm, magnetic button, tap pill glide, origin-aware menu and search expand to their entries. Rules: steps are a real ordered list, one pinned section per page, progress is real.

## Effects catalogue XII (#618–#632): text, portfolio ideas, website scenes, styles, copy tells

**Load `references/design-terms/effects-catalogue-xii.md` when** building a variable weight wave, text on a path or an image inside letters; a portfolio that is more than a grid (carousel that unfolds into a gallery, throwable cards, fabric sheets, story in episodes); a showpiece scene (spine with projects, directing hand, dust hologram, zero gravity, room whose objects are buttons); the styles retro-futurism, neo-Swiss, kinetic type or mesh gradient; or when checking copy for AI-made figures of speech (chiasmus, asyndetic tricolon, parataxis, the -ing tail, negative parallelism). It also maps 18 text animations to their entries.

## Effects catalogue XIII (#633–#664): scroll ideas, form and photo tools, live status, AI chat and agents

**Load `references/design-terms/effects-catalogue-xiii.md` when** building text that parts around an image, a match-cut slider, a headline that changes colour over photos, dappled leaf light, an elastic divider; a bending slider, marking menu, price histogram, signature field, focal point picker, photo straightening; a toast that follows a task, save status, undo fuse, characters that roll only when changed, printed receipt, day rail, smart empty state or alert; or **any AI chat or agent screen** (thread that keeps your place, folding reasoning, plan, tool calls, approval, diff review, sources, context meter, queue, checkpoints, drafts, handover).

## Effects catalogue XIV (#665–#684): sections that answer with a movement

**Load `references/design-terms/effects-catalogue-xiv.md` when** designing a contact section (headline that opens for the answer, offices with their own clock, one question at a time), a sign-up field whose drawing writes what is typed, a history with a year ruler, numbers (number built from the thing it counts, a share you can count, number with its proof), a dashed route through steps, a menu that fills as you read, letters that settle into a line, a shape opening behind a product, a portrait that opens its facts, two products side by side or a scene that follows the plan. It also says which section asks for which pattern.

## Effects catalogue XV (#685–#699): eleven button hovers, edges, ribbons and living demos

**Load `references/design-terms/effects-catalogue-xv.md` when** building a button hover (liquid arrow, fast forward, arrow shift, bouncy, side swap, pixel dissolve, rollover, viewfinder, dock, liquid glass, arrow reveal: **ready tested code** in `references/design-terms/demos/button-hovers.html`), a stepped or awning edge, crossed ribbons, a first screen with two doors, a menu that changes over dark sections, a product window that shows its own work, a hero in chapters or a hand-drawn link line (ready code in `references/design-terms/demos/effects-xv.html`).

## Effects catalogue XVI (#700–#731) and scene library (SL001–SL300)

**Load `references/design-terms/effects-catalogue-xvi.md` when** building a picture that rebuilds from tiles, a house through the day, a footer behind cupboard doors, a walk through an opening, a kaleidoscope, a miniature look, a focus change, a counter with real steps, a word that grows a garden, a frame that opens (**ready tested code** in `references/design-terms/demos/effects-xvi.html`), a camera move on a page (locked on, turntable, whip, trail, dolly zoom) or a scene such as a live queue, a standing map or data on a real photo.

**Load `references/design-terms/scene-library.md` when** looking for the idea of a first screen, section, footer, loader, 404 or dashboard: 300 scenes by trade (fashion, food, drinks, homes, travel, cars, technology, health, children and more), each with a key to how it is built.

## Effects catalogue XVII (#732–#735): seven services sections

**Load `references/design-terms/effects-catalogue-xvii.md` when** designing a services, expertise or "what we do" section: playing cards that turn over, an oversized list with video on hover, a deck that shuffles by kind of client, notepad pages that flip up, a list that makes room for an arrow, crooked colourful cards that push the last one back, a list that unfolds (**ready tested code** for all seven in `references/design-terms/demos/services-seven.html`, with a table for choosing).

## Effects catalogue XVIII (#737–#744): eighteen text animations

**Load `references/design-terms/effects-catalogue-xviii.md` when** animating a headline, word, paragraph or number: falling text, split-flap, glitch, letter dodge, photo mask, kinetic rows, text on a path, handwriting, outline fill, 3D flip letters, ink bleed, inline photos, split headline, text pressure, weight wave, signature draw, scroll-lit paragraph, number roll (**ready tested code** for all eighteen in `references/design-terms/demos/text-eighteen.html`, with a table for choosing).

## Effects catalogue XIX (#754–#778): page effects, testimonials, portfolio

**Load `references/design-terms/effects-catalogue-xix.md` when** building a full-screen project reel, a footer that takes over the screen, a globe or character that turns with the scroll, colours that change by section, a picture that breaks up on hover, a sliced or 3D trail behind the pointer, a clip in every letter, elastic letters, a card wheel, an intro where a stack flies out, a pixel storm; **seven testimonial sections** with a table for choosing (clip reveal, masked panels, logo switcher, diagonal slider, stat cards, two in one, tilted stack); or **a portfolio** (one-sentence intro, something playable, real stats, guestbook, own face). **Ready tested code:** `references/design-terms/demos/effects-xix.html`, `references/design-terms/demos/testimonials-seven.html`, `references/design-terms/demos/portfolio-five.html`. They also hold code for #24, #27, #175 and #219.

## Effects catalogue LXXVI (#1741–#1747): seven ways to open a site

**Load `references/design-terms/effects-catalogue-lxxvi.md` when** a **hero or first screen** needs a memorable opening: **line preloader**, **morphing notch**, **orbiting images**, **word moving in brackets**, **video between letters that scales up**, **cards that follow the scroll**, **headline preloader**, **paint to reveal colour**. Ready code: [heroes-seven-openings.html](demos/heroes-seven-openings.html). Greek: αρχική οθόνη, εισαγωγή, preloader, βίντεο ανάμεσα στα γράμματα, κάρτες που ακολουθούν, ζωγραφίζεις το χρώμα.

## Effects catalogue LXXV (#1733–#1740): sections that answer the client

**Load `references/design-terms/effects-catalogue-lxxv.md` when** an **accountant, estate agent, school, restaurant, gym, garage, pharmacy or insurer** needs a section that answers a real question: **what is left of an invoice**, **sunlight in a floor plan**, **student progress**, **allergen filter**, **quiet hours**, **service by mileage**, **pharmacy on duty**, **what is covered**. Ready code: [trade-sections-eight.html](demos/trade-sections-eight.html). Greek: λογιστής, μεσιτικό, φροντιστήριο, εστιατόριο και αλλεργιογόνα, γυμναστήριο, συνεργείο, εφημερεύον φαρμακείο, ασφάλειες.

## Effects catalogue LXXIV (#1725–#1732): sections for serious companies

**Load `references/design-terms/effects-catalogue-lxxiv.md` when** a **hotel, watchmaker, fashion house, builder, law firm, magazine, architect or clinic** needs a calm section: **photo at different hours**, **product that opens**, **recolour a photo**, **construction progress by week**, **contract explained**, **text around a moving picture**, **project list**, **open now**. Ready code: [company-sections-eight.html](demos/company-sections-eight.html). Greek: επαγγελματικές ενότητες, ώρες λειτουργίας, πρόοδος έργου, αλλαγή χρώματος προϊόντος, λίστα έργων.

## Effects catalogue LXXIII (#1697–#1724): cookie banners

**Load `references/design-terms/effects-catalogue-lxxiii.md` when** a site needs a **cookie banner**, **consent panel**, **cookie settings** or **privacy choices**. Ready code: [cookie-banners-professional.html](demos/cookie-banners-professional.html), [cookie-banners-by-trade.html](demos/cookie-banners-by-trade.html). Greek: cookies, banner cookies, συγκατάθεση, απόρρητο, ρυθμίσεις cookies.

## Effects catalogue LXXII (#1685–#1696): three colours and a logo

**Load `references/design-terms/effects-catalogue-lxxii.md` when** a page should **change into three colours** live, show a **colour wheel**, **60/30/10 shares**, a **trio per trade**, **repair a clash**, take **colours from a logo picture**, show a **logo in tests and in use**, or offer a small **logo maker**. Ready code: [three-colours-that-fit.html](demos/three-colours-that-fit.html), [logos-from-the-brand.html](demos/logos-from-the-brand.html). Greek: τρία χρώματα, συνδυασμοί χρωμάτων, 60/30/10, χρώματα από λογότυπο, λογότυπο, σήμα.

## Effects catalogue LXXI (#1673–#1684): a science club

**Load `references/design-terms/effects-catalogue-lxxi.md` when** a page needs **ink in water**, a **cockpit** as a menu, a **circuit** that lights up, **folders with tabs**, a survey as **a hundred figures**, answers on a **film strip**, a **television** with channels, a **tunnel of pictures**, a figure mixed from **three parts**, **animals made of dots**, a **town that builds itself** or things that **burst out of a word**. Ready code: [science-club-twelve.html](demos/science-club-twelve.html). Greek: μελάνι στο νερό, πιλοτήριο, κύκλωμα, φάκελοι, ανθρωπάκια, φιλμ, τηλεόραση, τούνελ εικόνων, ζώο σε τρία μέρη, κουκκίδες, πόλη που χτίζεται, έκρηξη γύρω από λέξη.

## Effects catalogue LXX (#1663–#1672): a lost property office

**Load `references/design-terms/effects-catalogue-lxx.md` when** a page needs a headline with **eyes**, **round windows** with products, a **thumb wheel** to browse, a **jigsaw** to solve, a **fan of colours**, a **board with red thread**, **binoculars** over a wide scene, a **curtain** to push aside, **letters that float** on water or a **belt with an X-ray**. Ready code: [lost-things-ten.html](demos/lost-things-ten.html). Greek: μάτια, φινιστρίνια, ροδέλα, παζλ, βεντάλια χρωμάτων, κόκκινη κλωστή, κιάλια, κουρτίνα, γράμματα στο νερό, ακτίνες.

## Effects catalogue LXIX (#1653–#1662): a moving company

**Load `references/design-terms/effects-catalogue-lxix.md` when** a page needs a **signpost** that turns to the pointer, a **menu shaped like a key**, a **box that packs itself** in steps, **numbers on a cube**, a **price list that leans** with the scroll, **pictures that form a shape** (wall, house, heart, pile), a **letter from an envelope**, a **ball that hops** along a route, **dripping answers** or **slanted panels** for phases. Ready code: [moving-day-ten.html](demos/moving-day-ten.html). Greek: πινακίδες, κλειδί, μετακόμιση, κουτί, κύβος, γράμμα, φάκελος, σταγόνες, διαδρομή.

## Effects catalogue LXVIII (#1643–#1652): a night radio station

**Load `references/design-terms/effects-catalogue-lxviii.md` when** a page needs a headline that can be **plucked like strings**, a **radio dial** that turns noise into words, a **lamp board** with the visitor's message, a shelf of cassettes, a **transcript that follows**, **rings that line up**, a **contact sheet with a loupe**, a photo to straighten, a **focal point** for several formats, or **coins in a jar**. Ready code: [night-radio-ten.html](demos/night-radio-ten.html). Greek: ραδιόφωνο, χορδές, κασέτες, φωτεινή επιγραφή, απομαγνητοφώνηση, φακός, κουμπαράς.

## Effects catalogue LXVII (#1478–#1642): controls, loops, app moments, page cuts, moving words

**Load `references/design-terms/effects-catalogue-lxvii.md` when** a page needs a small movement for a **control** (switch, checkbox, upload, copy, toast, stepper, rating, carousel), a **CSS loop or animated icon** with code to copy, an **app moment** (passcode, hold to confirm, dial, slide to unlock, undo, price range), a **champion poster**, a **page cut** (curved, torn paper, blocks, melting gradient, labels, panels, picture first, stretched title, soft, liquid title) or a **word that moves** (36 kinds). Ready code: [abc-forty-two.html](demos/abc-forty-two.html), [tiny-loops-fifty-six.html](demos/tiny-loops-fifty-six.html), [tiny-taps-twenty.html](demos/tiny-taps-twenty.html), [legend-poster.html](demos/legend-poster.html), [film-days-transitions-ten.html](demos/film-days-transitions-ten.html), [text-on-stage-thirty-six.html](demos/text-on-stage-thirty-six.html). Greek: μικροκινήσεις, κουμπιά, διακόπτες, φόρτωση, εικονίδια που κινούνται, σκισμένο χαρτί, κινούμενα γράμματα, αφίσα.

## Effects catalogue LXVI (#1460–#1477): photo lab, page transitions, colour worlds

**Load `references/design-terms/effects-catalogue-lxvi.md` when** a page needs one of these: two photos that **melt together**, a **glow or ring that follows a voice**, picture accordion, **light around a prompt** while it works, a **Create button that becomes a menu**, liquid metal button, divider that bends, dots that show searching, reading, sorting or writing, a wave of colour after a confirmation; or a **page transition** (rainbow wipe, layered slide, content swap, vertical wipe, letters in between, shrinking page, upward wipe); or a page that is repainted from the pressed colour. Ready code: [photo-lab-ten.html](demos/photo-lab-ten.html), [ice-cream-transitions-seven.html](demos/ice-cream-transitions-seven.html), [colour-worlds-fourteen.html](demos/colour-worlds-fourteen.html). Greek: φωνή, μικρόφωνο, λάμψη, λιώσιμο, μεταβάσεις σελίδων, υγρό μέταλλο, αλλαγή χρώματος.

## Effects catalogue LXV (#1450–#1459): ten lessons at a sailing school

**Load `references/design-terms/effects-catalogue-lxv.md` when** a number, map or instruction should become **the thing itself**: wind field, seat plan that finds places together, depth chart with a cut below, rope that ties a knot, name in signal flags, year as a spiral that unrolls, votes as half circle, ring or rows, circles inside circles with zoom, planet with lines of equal warmth, picture made of bars. Ready code: [sailing-school-ten.html](demos/sailing-school-ten.html). Greek: άνεμος, θέσεις, πλάνο θέσεων, βάθος, χάρτης, κόμπος, σημαίες, σπιράλ, ψηφοφορία, θερμοκρασία, ιστιοπλοΐα.

## Parts handbook: parts that must work

**Load `references/design-terms/parts-handbook.md` when** building or checking a **working part** and not an effect: shop (quantity stepper, mini cart, stock, delivery estimate, guest and express checkout, engraving, compare), booking (calendar, party size, seat map, waitlist), forms and accounts (password, magic link, address lookup, save and resume, editor), app screens (split panes, treegrid, bulk edit, activity log, permissions, conflicts), navigation and search (priority plus, language switcher, breadcrumb overflow, Greek search, no results), heroes by role, place or time, page types (restaurant menu, careers, maintenance, course player, municipality), 17 chart types with their trap, maps, AI screens (plan, diff, retry, hand over), 22 historic and net styles, type names, modern CSS. Open only the section you need. Greek: καλάθι, ποσότητα, ολοκλήρωση αγοράς, κράτηση, ημερολόγιο, κωδικός, λογαριασμός, φίλτρα, αναζήτηση, γλώσσα, διάγραμμα, χάρτης, κατάλογος εστιατορίου.

## Effects catalogue LXIV (#1445–#1449): five hotels that share nothing

**Load `references/design-terms/effects-catalogue-lxiv.md` when** several sites for **one trade** must really differ, or a page needs: a film scene that ends inside a window, a page colour that shifts with the scroll, a magazine cover with rooms as articles, a paper screen that opens, a house that comes apart, a map by walking time. Ready code: [five-hotels.html](demos/five-hotels.html). Greek: ξενοδοχείο, διαφορετικά σχέδια, αλλαγή χρώματος στο scroll, εξώφυλλο περιοδικού, χάρτης με τα πόδια, ισομετρικό.

## Effects catalogue LXIII (#1435–#1444): ten things in a small hotel

**Load `references/design-terms/effects-catalogue-lxiii.md` when** a page needs **one real object to play with**: headline on a pool floor, fogged window to wipe, lamp with a pull cord for light and dark, swinging key as a picker, record player, book spines that turn, letters as a sundial, foil balloon numbers, peeling stickers, a form that folds into a paper plane. Hotel, spa, travel, birthday, playlist, opening hours, contact. Ready code: [small-hotel-ten.html](demos/small-hotel-ten.html). Greek: πισίνα, νερό, θολό τζάμι, λάμπα με κορδόνι, κλειδί δωματίου, πικάπ, βιβλιοθήκη, ηλιακό ρολόι, μπαλόνια, αυτοκόλλητα, χάρτινο αεροπλάνο, ξενοδοχείο.

## Effects catalogue LXII (#1429–#1434): six interactive website sections

**Load [effects-catalogue-lxii.md](effects-catalogue-lxii.md)** for studio portfolio reels that align by project, a full-screen menu with inline previews, campaign art direction across aspect ratios, a SaaS headline that splits a chart, fragrance notes over time or a responsive logo system. [Try the six sections](demos/studio-sections-six.html).

## Effects catalogue LXI (#1419–#1428): a landing page in ten sections

**Load `references/design-terms/effects-catalogue-lxi.md` when** a landing page needs a **section with its own idea** instead of another card row: headline carried in, steps as a train, facts on a drum, prices as cards in a hand, quotes from dots, desk clocks, FAQ as a chat, a mailbox that watches the form, a menu of bands, a waste basket footer. Demo: `references/design-terms/demos/slow-post-ten.html`.

## Effects catalogue LX (#1414–#1418): five minimal looks

**Load `references/design-terms/effects-catalogue-lx.md` when** a page should be **minimal but not anonymous**, or the user names Bauhaus, Japandi, bento, utilitarian (shipping label, barcode, typewriter) or biomorphic (blobs, no corners). The same product in all five, with the rules of each. Demo: `references/design-terms/demos/minimal-looks-five.html`.

## Effects catalogue LIX (#1404–#1413): ten scenes for one small shop

**Load `references/design-terms/effects-catalogue-lix.md` when** a landing page of a **shop, studio or small brand** needs a scene of its own: tiles that turn into pictures, a year as a colour fan, photos that form a number, thick lines that slide to make room, a winding road of steps, a turning figure of dots, a headline on the wind, a signpost, a ring of products, cables to connect. Demo: `references/design-terms/demos/kite-shop-ten.html`.

## Effects catalogue LVIII (#1397–#1403): seven footers that go on

**Load `references/design-terms/effects-catalogue-lviii.md` when** the **end of a page** should be remembered: scroll past the footer into the working product, a drawn scene to press, a logo of dots, the page lifting off a huge logo, a photo that shrinks for the name, a cursor that lights WebGL beans, a menu that opens by itself. Demo: `references/design-terms/demos/footers-endings-seven.html`.

## Effects catalogue LVII (#1371–#1380): ten parts for AI products

**Load `references/design-terms/effects-catalogue-lvii.md` when** a product has an **assistant or agents inside** and people must see and steer it: uncertain words with alternatives, a tree of answers, agents with a budget, names hidden before sending, a receipt read into fields, a threshold for asking a person, effort, memory, cost before the run, a prompt with gaps. Demo: `references/design-terms/demos/ai-parts-ten.html`.

## Effects catalogue LVI (#1351–#1360, #1361–#1370): ten headlines to play with and ten ways through pictures

**Load `references/design-terms/effects-catalogue-lvi.md` when** a **headline should be touched** (strings, dust, a typist, iron filings, a word wheel, depth, moving frame, ribbon, crossword, cut-out letters), or **pictures and sections need a crossing** (edge streaks, torn paper, year dial, fog, planet horizon, number pill, title wheel, clothes rail, sticky cards, contact sheet). Demo: `references/design-terms/demos/words-that-play-ten.html`, `references/design-terms/demos/galleries-and-scroll-ten.html`.

## Effects catalogue LV (#1339–#1350, #1391–#1396): twelve controls from real objects and six lost pages

**Load `references/design-terms/effects-catalogue-lv.md` when** a plain control should **feel like a thing people know** (blinds, sling, patch cable, claw machine, golf putt, darts, eraser, growing dog, key, emergency glass, balloon pump, pinball plunger), or you build a **404 page** worth finding (snow globe, cat, baggage belt, television, vending machine, fishing). Demo: `references/design-terms/demos/controls-from-objects-twelve.html`, `references/design-terms/demos/lost-pages-six.html`.

## Effects catalogue LIV (#1329–#1338, #1381–#1390): ten charts that answer back and ten little tools

**Load `references/design-terms/effects-catalogue-liv.md` when** data should be **questioned, not only shown** (bar race, treemap to ring, river, chord, fisheye days, draggable forecast, broken axis, dots per person, parallel axes, 24-hour clock), or a page needs a **small calculator or planner** (shady seat, sleep, changed gate, walking distance, price in hours, budget faders, recipe, trail, room, aperture). Demo: `references/design-terms/demos/charts-that-answer-ten.html`, `references/design-terms/demos/little-tools-ten.html`.

## Effects catalogue LIII (#1309–#1328): ten 3D scenes to touch and ten worlds for a team of agents

**Load `references/design-terms/effects-catalogue-liii.md` when** a hero, product story or playful page needs a **small 3D scene that answers to swipe, steer or tap**, or AI agents, a team or tasks should become a place: quarry bridge, rainbow race, shoe in midair, orbit, crowd, towers, capsule, storm, inbox cards, lanterns, galaxy, watch, wave, bot city, robot, code city, desks, floor plan, pencil race, bike ride. Demo: `references/design-terms/demos/interactive-3d-ten.html`, `references/design-terms/demos/agent-worlds-ten.html`.

## Effects catalogue LII (#1297–#1308): twelve words that make 3D look real

**Load `references/design-terms/effects-catalogue-lii.md` when** a 3D scene **looks flat, fake or like plastic**, or the user asks to "make it look real": HDRI sky, water shader, planar reflection, textures, normal maps, soft shadows, ambient occlusion, particles, environment map, volumetric light, path tracing, colour grade. Has the order and the three.js name of each. Demo: `references/design-terms/demos/render-words-twelve.html`.

## Effects catalogue LI (#1255–#1296): twenty-two small rules and one poster in twenty styles

**Load `references/design-terms/effects-catalogue-li.md` when** you check small things of a finished screen (**quotes, orphans, dashes, units, links, one star per screen, pulse, focus**), or the user must choose a **graphic style** by pointing: minimalism, maximalism, futuristic, vector, collage, retro, cyberpunk, pop art, glass, clay, pixel, editorial, Y2K, Swiss, surreal, bohemian, Victorian, graffiti, aurora, handwritten. Demo: `references/design-terms/demos/small-rules.html`, `references/design-terms/demos/poster-styles-twenty.html`.

## Effects catalogue L (#1246–#1254): eight crafted footers and a menu made better in nine steps

**Load `references/design-terms/effects-catalogue-l.md` when** a footer should be **a picture with a reason** (sky swap, high key, speed lines, golden hour, duotone, oil painting, starfield, hatching), or a **menu looks crowded or cheap** and has to become a calm glass panel; has the exact easings. Demo: `references/design-terms/demos/footers-scenes-eight.html`, `references/design-terms/demos/menu-nine-steps.html`.

## Effects catalogue XLIX (#1220–#1245): sixteen ways to wait and ten details of touch

**Load `references/design-terms/effects-catalogue-xlix.md` when** you need a **loading or progress state** that fits the job (comet ring, elastic dots, liquid, odometer, skeleton sweep, halftone, orbit, bars, check morph, button morph, hourglass, infinity, card shuffle, grid ripple, thinking text, Newton’s cradle), or a **phone-like detail**: pill split, dock wave, header shake, step back, card tuck, lens, jiggle, wheel picker, ripple, dust. Demo: `references/design-terms/demos/waiting-sixteen.html`, `references/design-terms/demos/touch-details-ten.html`.

## Skin, eyes, hands and a character from Blender

**Load `references/design-terms/realistic-people-and-turntables.md` when** a rendered person looks like plastic, a scene needs **skin, eyes, hands or cloth**, or a **character should turn 360°** out of Blender. Techniques and values, not tried by us.

## Ten names people ask for, and what to take from them

**Load `references/design-terms/ten-reference-names.md` when** the user says **"like Apple, Duolingo, Linear, Pentagram, Muji, Airbnb, Aesop, Notion, Stripe or Framer"**: what they mean by it, what to take and what to leave.

## Effects catalogue XLVIII (#1210–#1219): ten small worlds that feel huge

**Load `references/design-terms/effects-catalogue-xlviii.md` when** a page or browser game needs a **3D world you can walk or sail in**, or a place must feel large: hedge camera, glass palace, lake wake, river to the sea, canopy city, season shift, shoal depth, farm roads, paper forest, bottomless shaft. Has the five rules for size and what ray-marched scenes cost. Demo: `references/design-terms/demos/worlds-ten.html`.

## Effects catalogue XLVII (#1189–#1209): twenty-one design words, shown on one pear

**Load `references/design-terms/effects-catalogue-xlvii.md` when** the user names a look with one word and you must agree what it means, or you need its value: **kinetic typography, chromatic aberration, glassmorphism, optical alignment, squircle, masked reveal, mesh reveal, mesh gradient, parallax, dithering, bento grid, stagger, overshoot, duotone, tabular figures, rubber banding, halftone, variable font, skeuomorphism, scrim, negative space**. Each with and without. Demo: `references/design-terms/demos/design-words.html`.

## Effects catalogue XLVI (#1183–#1188): page transitions, accordions and footers, live

**Load `references/design-terms/effects-catalogue-xlvi.md` when** you want ready code for a **page transition (bending images, scribble, clip reveal, fade and sweep, colour stack, diagonal clip, logo cover)**, an **accordion (image panels, product features with hover, full screen, testimonials side by side, small interactions)** or one of the **seven footers #356–#362** (frosted glass, background reveal, stretching letters, parallax, blurred logo, staircase, hover image). Demo: `references/design-terms/demos/page-transitions-seven.html`, `references/design-terms/demos/accordions-five.html`, `references/design-terms/demos/footers-live-seven.html`.

## Effects catalogue XLV (#1168–#1182): fifteen scroll effects

**Load `references/design-terms/effects-catalogue-xlv.md` when** a page should react to the scroll: **scale-up headline, cards fan out, skew scroll, card flip in, timeline fill, zigzag slide-in, depth tunnel, pinned phone, 3D tilt flatten, letter spread, scatter gallery, collapsing strips, zoom-out grid, section dots, sticky call-to-action button**. Has a table by need, one engine for all, and where sticky headers, footer reveal, expanding video, text mask and scrub sequence are. Demo: `references/design-terms/demos/scroll-fifteen.html`.

## Effects catalogue XLIV (#1163–#1167): five navigations that open well

**Load `references/design-terms/effects-catalogue-xliv.md` when** a menu should open like a choreography: **morphing drop-down whose picture follows the link, header that expands into a panel, page that moves and is cut to reveal the links under it, round button that becomes a drawer with a bubble that becomes the second menu, bottom bar that opens upwards**. Has a table by need. Demo: `references/design-terms/demos/navigations-five.html`.

## Effects catalogue XLIII (#1148–#1162) · Physical phenomena

**Load [effects-catalogue-xliii.md](effects-catalogue-xliii.md)** for Lenticular, Thermochromic print, Scanimation, Guilloché, Jacquard, Zoetrope, Volvelle, Kinetic sand, Planisphere, Pinhole camera, Thermal receipt, Seismograph, Kamishibai, Guillotine, Tidal interface. [Interactive studies](demos/physical-phenomena.html).

## Effects catalogue XLII (#1138–#1147): ten high-craft transitions

**Load `references/design-terms/effects-catalogue-xlii.md` when** a change of state should feel made by hand: **screen-edge glow while an app is working (as with Siri), arc path into the basket, squash and stretch, text morph where shared letters slide, staggered fan of buttons, genie effect into a button, icon swap with blur, odometer digits, icon that opens into a search bar, loading ring that becomes a ticked checkbox**. Has a table by moment and the rule that every motion can be interrupted. Demo: `references/design-terms/demos/transitions-ten.html`.

## Effects catalogue XLI (#1133–#1137): five details that make a page feel expensive

**Load `references/design-terms/effects-catalogue-xli.md` when** a page should feel premium without looking busy: **morphing menu whose content shifts, glowing curved edge in the colour of the photo between two sections, minimal bento grid with one reacting picture per card, big tilted panels that stack from left and right, revealing footer that drags coloured strips**. Demo: `references/design-terms/demos/premium-details-five.html`.

## Effects catalogue XL (#1109–#1132): nine scenes and fifteen small motions

**Load `references/design-terms/effects-catalogue-xl.md` when** the page wants one strong scene (**link preview, logo that becomes the menu, letter parallax, ASCII preloader, curl-noise particles, colour waves with rim light or holo shader, posters drawn on canvas in 3D, god rays from a sine, domain warping**) or an interface wants small motions (**wide ticket, plus to minus, drag cursor, cursor line on a chart, line hand-off in a menu, row inset, dial step, progress strip, short burger, hue rotation, flipping chevron, reasoning scroll for AI, overshoot switch, badge pop, dot-field photo reveal**). Has a table by need. Demos: `references/design-terms/demos/scenes-nine.html`, `references/design-terms/demos/small-motions-fifteen.html`.

## Effects catalogue XXXIX (#1087–#1108): twenty-two pieces of our own

**Load `references/design-terms/effects-catalogue-xxxix.md` when** the user wants something of their own, never seen or invented for the brand, or when one of these fits: navigation as **buoys on water, hour of the day, folded map, washing line**; footer as **zip, receipt of the visit, garden that grows, wind chimes**; hero as **shadow word, turning billboard, ball over the letters, loom**; scroll text as **sand and tide, radio dial, plain-words lens, dominoes**; button as **wax seal (hold), ticket stub, kettle (loading), clapperboard, price tag, door**. Has a table by trade and three questions for inventing the next one. Demos: `references/design-terms/demos/own-navs-footers.html`, `references/design-terms/demos/own-heroes-text-buttons.html`.

## Effects catalogue XXXVIII (#1065–#1086): seven card effects and fifteen design styles

**Load `references/design-terms/effects-catalogue-xxxviii.md` when** cards should react to hover, focus or tap (**UI overlay** on a blurred photo, **image reveal** in a circle, **shape change** with a cut corner or notch, **text reveal**, **background change** behind a product, **micro interactions**, **linked preview** on the other side of the page), or when a page is built in **constructivism, wabi-sabi, acid graphics, surrealism, psychedelic, luxury typography, Memphis, Victorian, cybercore, grunge, bohemian, synthwave, Swiss design, maximalism or ethereal**: idea, build and limits per style, with a table of where each fits. Demos: `references/design-terms/demos/cards-seven.html`, `references/design-terms/demos/styles-fifteen.html`.

## Effects catalogue XXXVII (#1058–#1064): seven navigations

**Load `references/design-terms/effects-catalogue-xxxvii.md` when** a menu's opening should be part of the design: **full screen** that pushes the page down, **morphing** panel that changes size per item, **notch** that widens on scroll and marks the section, **top drawer** with links in a staggered order, **page switcher** that shows the real pages side by side, **product bar** that expands around its name and buy button, **bottom floating** bar that becomes the close button. Has a table by kind of site and the keyboard rules for all. Demo: `references/design-terms/demos/navigations-seven.html`. For the choice of navigation by trade: `navigation-by-sector.md`.

## Effects catalogue XXXVI (#1027–#1057): app screens, twelve app parts, one long zoom

**Load `references/design-terms/effects-catalogue-xxxvi.md` when** an **app screen looks unfinished** (eighteen rules: real app icon, status bar, one-line titles, left-aligned text, no text on gradients, one icon set, short labels, real photos, same crop, names wrap, same gaps, one card style, fewer lines, human dates, keyboard-safe, tap states, grouped settings, colour last), when building one of **twelve app parts** (picker wheel, tooltip, rating stars, accordion, search bar, action sheet, avatar stack, switch, breadcrumbs, slider, modal, context menu), or for a **continuous zoom across scales** (forest to atom, watch to gear, country to door). Demos: `references/design-terms/demos/app-screen-eighteen.html`, `references/design-terms/demos/app-parts-twelve.html`, `references/design-terms/demos/forest-to-atoms.html`.

## Effects catalogue XXXV (#1013–#1026): seven footers and seven section transitions

**Load `references/design-terms/effects-catalogue-xxxv.md` when** a page needs a **memorable footer** (page slides off and the name rises like a wave, a character peeks over the edge, the page lifts like a lid, a record spins in between the name, a curtain opens and a pen writes the name, a sheet slides over and a chrome heart drops in, links that fall and can be thrown) or **a transition between two sections** (edge of bubbles, pixels or a slope, film growing to full screen, clouds or a fade to white, zoom into a letter, small square that becomes the next section, old section pushed back and darkened, laptop or phone whose screen becomes the page). Has a table for choosing and shared rules. Demos: `references/design-terms/demos/footers-seven.html`, `references/design-terms/demos/section-transitions-seven.html`.

## Effects catalogue XXXIV (#992–#1012): seven text, seven scroll and seven team sections

**Load `references/design-terms/effects-catalogue-xxxiv.md` when** a page needs a **team or "about us" section** (illustrated avatars that shrink into a list, featured profile that takes more room, one group photo with names on it, directory with a drawer, staggered cards, full-screen portrait slider, line-up with parallax); **big text driven by scroll** (letters falling into a line, words that flicker like marker strokes, a picture masked by a headline, flying through a letter into the next section, paragraph filling with colour, long name collapsing to its acronym, words that stretch around each other); or **a transition between two sections** (services with pinned pictures, clouds and a plane, small card growing to a full-screen call to action, staircase, parallax hero, a gallery photo that travels to the features, frame closing to one huge number). Has a table for choosing and the shared rules for pinned scroll. Demos: `references/design-terms/demos/text-scroll-seven.html`, `references/design-terms/demos/scroll-seven.html`, `references/design-terms/demos/team-seven.html`.

## Effects catalogue XXXIII (#985–#991): seven hero sections

**Load `references/design-terms/effects-catalogue-xxxiii.md` when** a hero should react or arrive in a special way: the background changes with the word of the headline that is pointed at (one word per audience), a particle burst turns into the product screen, the pointer is a lamp and real shadows move, water with real waves reacts to the pointer, pictures change like blinds with a slow zoom (destinations, rooms, projects), a small picture grows with the scroll until it fills the screen and starts the next section, or a photo rolls open along a curve. Each is a complete first screen with keyboard, phone, reduced motion and no-WebGL versions. Demo: `references/design-terms/demos/heroes-seven.html`.

## Effects catalogue XXXII (#978–#984): seven everyday tools for apps and shops

**Load `references/design-terms/effects-catalogue-xxxii.md` when** an app or shop needs one of these to be exactly right: splitting a bill or cost by person to the cent, showing each person's workload against capacity and filtering a task list by them, choosing the design of a gift or loyalty card, a scratch-off code with an equal button, an hourglass or focus timer that survives a hidden tab and sleep, one product drawing in several materials (clock, metal, wood, enamel, stone), a calculator that shows its working on a paper strip. Demo: `references/design-terms/demos/everyday-seven.html`.

## Effects catalogue XXXI (#968–#977): ten pieces of real material

**Load `references/design-terms/effects-catalogue-xxxi.md` when** a page or app wants a brushable fur footer, a burn-away delete with undo, a coupon that breaks into the total, frosted glass that melts and freezes, crumpled paper that opens, a roller blind notice with a cord, password rules as lock pins, a year of activity as a bonsai, a section caliper as navigation, or a sushi belt menu. Demo: `references/design-terms/demos/plus-ten.html`.

## Effects catalogue XXX (#958–#967): ten website sections built on one physical idea

**Load `references/design-terms/effects-catalogue-xxx.md` when** a complete website section should turn on one physical idea: a sign-up field whose giant word makes room for the typing, testimonials as a jigsaw with a free space for the visitor, colour variants repainted in one brush stroke, a comparison table where each row lands a hit for its winner, a token that hops between pricing plans, a loupe that finds hidden marks and stamps a seal, a dotted countdown swept by a metronome, a pendulum wave, client logos as a turning coin rosette, or a relief map of pins that press in. Demo: `references/design-terms/demos/demo-sections-ten.html`.

## Effects catalogue XXIX (#948–#957): ten sections with an object in them

**Load `references/design-terms/effects-catalogue-xxix.md` when** a section should be carried by one object: a map pin that opens into a photo, a product unwrapped by scroll, a lamp that lights the room, a card window in register over a photo, a sealed letter as newsletter sign-up, chores that burst into saved minutes, a lift-door gallery for floors, prints tucked behind a footer, a candle as quota meter, or a sun dragged along its arc to choose an hour. Demo: `references/design-terms/demos/object-sections-ten.html`.

## Effects catalogue XXVIII (#938–#947): ten app controls you can feel

**Load `references/design-terms/effects-catalogue-xxviii.md` when** an app, staff tool or shop needs an input with a hand feel that stays correct and accessible: a meeting time across time zones, shares or budgets that must total 100, ticking many rows by dragging, a date typed in words (English and Greek), number-matching sign-in against push fatigue, a tear-off wall calendar, a gift code under a peel strip, showing which text was typed, pasted or written by an assistant, a rejected password that falls out of the field, a length pulled from a tape measure. Demo: `references/design-terms/demos/app-controls-ten.html`.

## Effects catalogue XXVII (#932–#937): glass folders, warp carousel, tilted grid, liquid glass logo, peak chart, fuzzy critters

**Load `references/design-terms/effects-catalogue-xxvii.md` when** a request names glassmorphism folder cards, a warp carousel, a tilted grid hero (curved panorama of pictures), a liquid glass logo reveal, a peak chart or a fuzzy critter footer, or a page needs files shown as glass folders, a carousel whose lens bends with speed, a drop that becomes a glass tile over the logo, one record number with its curve, or real fur that reacts to the pointer. Demo: `references/design-terms/demos/named-six.html`.

## Effects catalogue XXVI (#912–#931): twenty features a finished app has

**Load `references/design-terms/effects-catalogue-xxvi.md` when** building or finishing an app or installed web app: settings, account, haptics, Sign in with Apple, swipe to delete, share, offline and retry, recent searches, deep links, widget, icon shortcuts, text size, delete account, export, help chat, version, languages, alerts by type, Next key, Spotlight, Stories. Demo: `references/design-terms/demos/app-features-twenty.html`.

## Effects catalogue XXV (#902–#911): carousels with speed, a light-leak switch, scroll product films

**Load `references/design-terms/effects-catalogue-xxv.md` when** a carousel should feel fast and physical (speed smear with colour fringe shared by a carousel family, axle rolodex, diagonal conveyor with a glass exit, wave ribbon, fold carousel), a theme switch should be a small scene (glyph-light rocker, day to night), or a product page tells its story with scroll (exploded product, fly-in from outside into rooms, hero shrinking into a card with scattered objects, badge unlock with a light burst). It also corrects #559–#561. Demo: `references/design-terms/demos/carousels-ten.html`.

## Effects catalogue XXIV (#879–#901): WebGL scene effects, small app details, a checked colour rule

**Load `references/design-terms/effects-catalogue-xxiv.md` when** a scene needs a physical or cinematic reaction (grass the cursor dents, motion-blur smear, orb that morphs into a spiral galaxy on scroll, ragged pixel-wipe transition, letter-by-letter scroll fill, cursor-memory reveal, duotone band displacement), or an interface needs one small detail that makes it feel cared for (tab shows progress, separators that hop into place, magnetic drop target, item flies to where it went, send folds into a plane, marker ducks under the playhead, upgrade previews the new limits, back to today, empty results fall into a pile, picture follows the value, reconnecting with a countdown, caret in brand colours, secret sequence, seasonal logo hover, mascot covers its eyes), or someone proposes the Fibonacci HSB palette rule (#901 says what it leaves out). Demos: `references/design-terms/demos/webgl-seven.html`, `references/design-terms/demos/details-fifteen.html`.

## Effects catalogue XXIII (#859–#878): menus, button states, image sections, and where the tools are

**Load `references/design-terms/effects-catalogue-xxiii.md` when** a page needs a menu or state that moves with meaning, an image section that moves with scroll, or a choice between animation tools and component sites: filter reflow, spotlight border, sticky header shrink, cascade dropdown, context menu, drill-down menu, kebab pop, label tab expand, chop scroller, pattern unlock, battery charge, the seven button states, slide in with lean and colour wave; floating gallery, zoom reveal, exploding grid, edge to edge, diagonal carousel, photo orbit, image trio. It also lists what the rest of the user's list maps to, the twenty tools and which skill covers each, component sites by licence, galleries and GitHub projects. **Ready tested code:** `references/design-terms/demos/menus-and-states-thirteen.html` and `references/design-terms/demos/image-sections-seven.html`.

## Effects catalogue XXII (#829–#858): fifteen animated charts and fifteen creative effects

**Load `references/design-terms/effects-catalogue-xxii.md` when** a dashboard or report needs a chart that moves with meaning, or a portfolio, studio or launch page needs one playful effect: area with crosshair, glowing line, stacked bars, bar list (FLIP re-rank), donut, activity rings, gauge, radar, funnel, sankey, contribution heatmap, bump chart, actual and forecast, range brush, KPI with sparkline; photo globe, page curl, zipper reveal, counter rings, circle wipe gallery, slide puzzle, long shadow, wave grid, cursor ring field, dot image reveal, droplet lens, light cables, line ripple, dandelion, zen sand; and the "slide, lean in, colour wave" page entry (with the `liquid-glass` companion). Two tables start from what the reader must see and what the page should feel like. **Ready tested code:** `references/design-terms/demos/charts-fifteen.html` and `references/design-terms/demos/creative-fifteen.html`.

## Effects catalogue XXI (#799–#828): fifteen small UI motions and fifteen AI motions

**Load `references/design-terms/effects-catalogue-xxi.md` when** a form, list, menu or button needs a small motion, or an assistant or AI tool needs to show its state: card resize, banner stacking, magnetic slider, floating label, loading button, clear with dissolve, table sort (FLIP), file drop zone, wet paint, marquee button, draw outline, beam input, bubble text, bar poll, flyout link; agent eyes, dot agent, paint to change (inpainting), streaming answer, typing indicator, answer versions, agent cursor, slash menu, model switcher, context meter, Newton cradle, Lissajous and braille loaders, picture from noise, soft mascot. a table starts from what the visitor must do. **Ready tested code:** `references/design-terms/demos/ui-motion-fifteen.html` and `references/design-terms/demos/ai-motion-fifteen.html`.

## Effects catalogue XX (#779–#798): twenty animated hero sections

**Load `references/design-terms/effects-catalogue-xx.md` when** designing a first screen that moves: floating orb, logo marquee, floating UI cards, split screen slide-in, dashboard rise, globe spin, grid beams, load-in sequence, chart grow, orbiting icons, AI prompt box, shooting stars, scrolling card columns, kinetic type rows, notifications stack, code editor typing, launch countdown, floating phone, layered waves, bento build. Whole heroes with header, headline, text and button, and a table that starts from what the visitor must believe. **Ready tested code:** `references/design-terms/demos/heroes-twenty.html`.

## Interface tips (#745–#753) and the six UI states

**Load `references/design-terms/interface-tips.md` when** building a data list, a form, a sheet or a phone screen, or checking if a screen is finished: blurred image placeholder (BlurHash), stale while revalidate, pre-rendering the next page, predictive back, swipe to dismiss a sheet, code from SMS, shortcut hints, idempotency keys, continuous corners, and the **six states** every screen needs (empty, loading, error, success, disabled, offline). **Tested code** for the browser parts: `references/design-terms/demos/interface-tips.html`.

**Load `references/design-terms/palettes.md` when** choosing or reviewing a colour palette: 248 palettes (bg/text/accent, 60·30·10, one per sector P-C01–P-C20, and 14 colour worlds in light and dark P-D01–P-D14) with measured contrast, named trios, construction-fit picks, token roles, states and dark mode; ✗ marks a pair that fails contrast.

**Load `references/design-terms/typography-library.md` when** choosing fonts or a pairing: 44 fonts and 26 pairings with Greek support checked (Lato, Space Grotesk, Sora, Outfit, Rubik and IBM Plex Mono have no Greek), picks by site type, size scale (mobile to desktop) and bilingual rules.

**Adding entries from a gallery or studio site:** collect them with `references/design-sources/harvesting.md` (machine-readable layer first, raw source for motion, SEEN vs INFERRED), then check every name against these catalogues before numbering anything new. **Never write an entry from its name alone.** Search for the real source first (the gallery, studio or post that named it) and describe what is seen there. If nothing is found, the entry carries † and starts with "Guess from the name; source not found on <date>", and nothing in it may look tested. In past checks most name-only entries turned out wrong once the source was found.

## Quick review checklist

- [ ] None of the AI-made tells (#326–#343) without a reason, at most one figure of speech per page (catalogue XII, E); one living hero moment, not five
- [ ] Body ≤ 75ch, line-height ~1.5, headings `text-wrap:balance`, no widows
- [ ] Caps labels tracked out, big headings tracked in, numbers `tabular-nums` where they align/update
- [ ] Colours/tints in OKLCH tokens; contrast checked
- [ ] No layout shift: sizes reserved for images, skeletons, fonts
- [ ] Touch targets ≥ 44px; safe-area insets on fixed bars
- [ ] Clear affordances + focus-visible; combobox for long option lists; advanced options disclosed progressively
- [ ] Optimistic updates only for reversible actions, with rollback
- [ ] All six states drawn: empty, loading, error, success, disabled, offline (`references/design-terms/interface-tips.md`)
- [ ] Motion: origin-aware, interruptible, short staggers, shared element where views connect, reduced-motion respected
- [ ] Hero effect: one per page, text first, static/reduced-motion fallback, no LCP delay
- [ ] Forms: password rules shown live, format hints upfront, optional fields marked, descriptive button text
- [ ] Reversible actions use Undo, not confirm dialogs; comparisons highlight differences only
- [ ] Focus visible everywhere; contrast in every state and theme; mobile tables readable
- [ ] Primary button in the same spot; destructive actions separated; disabled buttons explain why
- [ ] Labels above inputs; errors say how to fix; progress shown for waits; scroll position preserved
- [ ] Selected states unmistakable; empty states teach the next action; text ≤ 65–75ch
- [ ] Motion: strong ease-out, dropdowns ≤ 250 ms, exits shorter, no bounce on everyday UI, moves ease-in-out/arcs, focus staged
- [ ] Feedback: tactile press, pulse to confirm, icon crossfades, response < 400 ms (Doherty)
- [ ] Surfaces: concentric radii, alpha borders, layered shadows, masked scroll edges, balanced headlines
- [ ] Effects: one loader family; glow/rotating ring on ONE attention item; orbs/shaders paused offscreen, static under reduced motion; gallery code never copied, only the technique
- [ ] Navigation: one pattern site-wide; `<nav>` + `aria-expanded` toggle; focus trap/Esc/return focus for overlays; scroll lock without layout shift; reduced-motion fallback
- [ ] Catalogue II: two-curve tokens, 0 ms direct manipulation, fixed timestep, Pause for loops > 5 s; sensitive numbers masked; AI steps transparent (tool cards, approvals, cost); public-site effects stay off the app UI
- [ ] Practical hacks (#207–#215): no double submit, no theme flash, Enter/Ctrl+Enter submit, button padding wider than tall, body 400, tinted text on colour, more space above headings, landing CTAs larger than app buttons
- [ ] Catalogue VIII: theme switch instant (no colour transitions), error shake only with a message, release springs keep gesture velocity; skip link first, cookie "reject" as easy as "accept", print stylesheet on printable pages, UTM only on inbound links; icon strokes match text weight; heroes `100svh`; gradients `in oklch`
