# Effects catalogue IV (#226–#343)

Load this file when a request names any effect below, or when building or reviewing a mobile/app-like
interaction, a brand landing page with a mascot or product, a gallery or carousel layout, or when auditing a page
for a generic "AI-made" look.

**Rules for every entry:**
- Durations, easing and stagger come from `emil-design-eng`, the owner of shared UI motion values. No entry here
  sets its own numbers.
- `prefers-reduced-motion: reduce` gives the final state, or an instant change.
- Pointer effects run only under `@media (hover: hover) and (pointer: fine)`. Touch gets a tap or static version.
- Animate `transform`, `opacity`, `clip-path`, masks and filters only.
- Pause rAF loops when the element is hidden or off-screen.
- WebGL and physics are lazy-loaded behind a poster image.
- **app UI** = acceptable inside the business app. Unmarked = public site only, one showpiece per page.
- **†** = the meaning was derived from the name alone, with no source to check. If the user's reference shows
  something else, the reference wins; correct the entry.

## A. Mobile & app micro-interactions (#226–#245)

**226. OTP fusion** (**app UI**: 2FA login): 6 separate digit cells. When the last digit is typed they slide together and
fuse into one pill that shows a spinner, then a check (or a shake plus clearing on error). How: one
`<input inputmode="numeric" autocomplete="one-time-code" maxlength="6">` drawn as cells (the real input is
transparent over them), so paste and SMS autofill work. The fusion is a `gap` → 0 and radius morph; the error is a
horizontal shake plus `aria-live` text.

**227. Liquid tabs** (**app UI**): the active-tab indicator stretches toward the new tab like a drop, then settles. The
leading edge moves first and the trailing edge follows. How: animate `left` and `right` (or `scaleX` plus origin)
of the indicator with two different delays, or an SVG gooey filter on the indicator only. Text stays crisp. Uses
`role="tablist"`.

**228. Reaction dock**: long-press or hover on a message or comment opens a row of reactions. Each icon magnifies
like a dock as the pointer or finger slides across it, and release picks one. How: scale each icon by its distance
from the pointer (a clamped curve), plus a haptic tick on mobile (`navigator.vibrate`, where available).
Keyboard: arrow keys and Enter. SVG icons only, no emoji.

**229. Liquid rating**: stars or a slider fill like liquid up to the chosen value, with a small wave on the surface;
hover previews the value. How: clip an SVG wave path by the value, with a gentle `translateX` loop on the wave. Use
`role="slider"` or radio inputs underneath.

**230. Split confirm** (**app UI**: destructive or irreversible actions): one button splits in two ("Άκυρο" | "Επιβεβαίωση")
in the same spot on first click, then collapses back after a timeout or on blur. How: width morph with the label
crossfading (#52). The second click target sits where the first was not, so a double-click cannot confirm by
accident. Prefer undo where it is possible (UX rule "undo, don't confirm").

**231. Live download** (**app UI**: exports, Πακέτο λογιστή): the button becomes its own progress bar (fill plus %), then a
check, then "Άνοιγμα". How: the button background fills by `scaleX` (progress from the stream's
`content-length`, or indeterminate). The label is a live region. Do not resize the button.

**232. Magnetic save** (**app UI**, subtle): the save button pulls slightly toward the pointer when it is near. On success
the icon morphs into a check and a pulse confirms (#50). How: translate by (pointer − centre) × a small factor
inside a radius, with a spring back. Off on touch and when the form is invalid (and the disabled reason is
explained).

**233. Dynamic call** (extends #127): an incoming call or live session shows as the island pill. It expands with the
caller, accept/decline and a timer, collapses to a pill with a waveform during the call, and morphs back.
Suits voice and AI bot calls.

**234. Liquid copy** (**app UI**: copy IBAN, ΑΦΜ, links): the copy icon fills like liquid, morphs into a check with a
tiny "Αντιγράφηκε" tooltip, and reverts. How: `navigator.clipboard.writeText`, icon crossfade, `aria-live`
"Αντιγράφηκε".

**235. Hold to delete** (**app UI**): pressing and holding fills the button over time. Release before the end cancels
with a snap back. Completion deletes. How: the owner's asymmetric enter/exit pattern
(`emil-design-eng` §Asymmetric enter/exit timing): progress is linear while held, release is eased. Keep a
keyboard path (Enter held, or a confirm dialog).

**236. Slide to pay** (extends #115): a knob dragged across a track to authorise a payment, with the amount on the
track. Threshold, then a lock-in and a success seal; short of the threshold it springs back. **app UI**: authorising
a payment batch. A plain button alternative is required for keyboard users.

**237. Voice note** (**app UI**: AI chat): hold the mic to record while a live waveform from the
`AnalyserNode` scrolls in. Slide left to cancel, slide up to lock hands-free. Release sends a bubble with a
playable waveform. Recording permission is asked at first use, and recording only runs on the user's action.

**238. Elastic volume**: a slider whose track bends toward the finger past the ends (rubber band, #53) and snaps
back. The icon changes with the level. `role="slider"`, arrow keys.

**239. Share bloom**: the share button blooms into a small radial or arc set of targets (copy link, email, WhatsApp)
from the button's origin. How: transform-origin at the button, items staggered (owner values). On mobile, prefer
`navigator.share`.

**240. Live search** (**app UI**): results update as you type (debounced), matches highlighted, a skeleton keeps the
height stable, and recent searches show when the field is empty. Greek folding (tonos/case) is required
(an accent-insensitive search helper). Results are announced with `aria-live` counts. Never shift the layout.

**241. Cart stepper** (**app UI**: quantities in procurement/warehouse): a −/number/+ control. The number rolls (owner:
roll numbers, don't swap). At 0 the control collapses back into an "Add" button. Holding +/− repeats with
acceleration. Typing the number directly is allowed.

**242. Book flip**: pages turn with a curl and a shadow along the fold (brochure/catalogue viewer). How: CSS 3D
`rotateY` on page halves with a gradient shadow, or a page-flip library on canvas. Keyboard arrows. Reduced
motion: crossfade.

**243. Walkthrough zoom** (**app UI**: onboarding tour): the screen zooms or spotlights onto the element being explained
(a dimmed scrim with a cut-out), then pans to the next. How: a scrim with a `clip-path` hole animated between
element rects (`getBoundingClientRect`), with the tooltip anchored at the hole. Esc and Skip always visible.

**244. Face ID unlock**: see #128. Unlock variant: scan line → check → the lock icon opens and the content behind it
un-blurs in place.

**245. Theme switch**: see #118 (control) and #248 (page-level night switch scene).

## B. Hero scenes & transitions (#246–#265)

**246. Lantern arcade** †: Guess from the name; source not found on 2026-12-21. A row of arches or lanterns that light up one by one as you scroll or hover. Each lit
lantern reveals the image or project inside it (warm glow, dark page). How: masked cards with a radial glow
layer whose opacity is driven by scroll progress or hover.

**247. CRT dive**: the page turns into an old CRT screen (scanlines, curvature, RGB split) and the camera dives into
it into the next section. How: CSS scanline overlay plus `filter`, or a WebGL barrel-distortion pass; the "dive" is
a scale on the screen frame. One per site.

**248. Night switch**: the whole scene (sky, lit windows, street lights, building model) moves between day and night
with the theme toggle, so the theme change is a story. How: two palettes as tokens, scene layers crossfade, and
windows light up staggered (owner values). Must not delay the real theme change (#118: no flash).

**249. Levitating object set** †: Guess from the name; source not found on 2026-12-21. A product or object set (tools, materials, helmet) floats with a slow bob and
parallax tilt toward the pointer, with soft shadows that shrink as items rise. How: per-object `translateY` sine
loop with different phases, plus a shadow scale tied to height.

**250. Halftone hero**: the hero photo is drawn as halftone dots whose size follows the image luminance. On hover or
scroll the dots grow into the full photo. Uses #139 (textures) as the material.

**251. Virtual try-on**: the user places a product on their own photo or camera feed (e.g. a facade colour on a
house photo, a tile on a floor). How: the camera stays on-device (`getUserMedia`), with an overlay that can be
dragged or scaled, or a segmentation model running locally. Nothing is uploaded without explicit consent.

**252. Print ring**: a photographer's portfolio where portrait prints stand on a slowly turning ring, seen from the
front as a curved band: prints near the centre are large and flat to the viewer, prints at the ends turn edge-on and
shrink. A small index number sits over each print on a dotted track. The pointer or a drag turns the ring. Clicking a
print flattens the ring away and opens that photo as a detail view (series, mood, year, a short caption, a strip of
sibling thumbnails, "back to prints"). How: prints placed by angle on a cylinder (`rotateY(θ) translateZ(r)`) inside a
`perspective` stage, the ring angle eased toward a target set by drag; the open step is a shared-element move (#20)
of the clicked print into the detail layout. Each print is a button; arrow keys turn the ring. Source:
motionsites.ai/design/print-ring, checked 2026-12-21; idea only, our own code.

**253. Film box set** †: Guess from the name; source not found on 2026-12-21. Projects presented as a boxed set of films. Box spines line up on a shelf; hover pulls a box
out and click opens it (the cover flips to show details). How: 3D boxes from 6 faces or a fake 3D (#314), with a
pull-out `translateZ`.

**254. Specimen corridor** †: Guess from the name; source not found on 2026-12-21. A perspective corridor of glass cases (specimens: materials, samples) that the camera
walks through as you scroll. Each case labels its item. How: cards on two walls in CSS 3D, with camera
`translateZ` driven by scroll.

**255. Furnace gate**: a dark storytelling hero built around one glowing gate: a lattice gate in a stone hall, lit
orange from inside, braziers burning on both sides, the glow reflected in a wet floor. The gate does not open: the
light is the subject. On scroll the camera pushes in a little, a giant cream word rises from behind a dark ridge at
the bottom, then a short text block and a row of three image cards slide in over the same scene. How: one still or
looping scene image as the stage, a slow `scale` push tied to scroll, the big word revealed by `clip-path`/`translateY`
from below the ridge mask, the glow kept alive with a slow opacity flicker on a blurred orange layer (off under reduced
motion). One per site. Source: motionsites.ai/design/forge-gate (listed there as "forge gate", so the match is
probable, not certain), checked 2026-12-21; idea only, our own code.

**256. Record wall**: a wall of record-like covers (projects, clients). Hover pulls one out and spins its disc
half-out of the sleeve. How: a grid of sleeves, with the disc `translateX` plus `rotate` on hover.

**257. Particle morph**: particles form one shape (logo), dissolve, and re-form into the next (building, number,
word) as you scroll. How: WebGL points with positions lerped between sampled target shapes (sample SVG/text into
point sets of equal size).

**258. Dot-matrix reveal**: text or an image appears as an LED dot matrix lighting up in a sweep or random order,
then resolves to the real text. How: a canvas grid sampled from text rendered offscreen. The real text exists in
the DOM (`aria-label`).

**259. Floral scramble** †: Guess from the name; source not found on 2026-12-21. A headline whose letters scramble through decorative glyphs or flourishes (ornaments,
leaves) before settling. A decorative variant of the text scramble in #192/#111. The final text sits in the DOM
from the start.

**260. Rift transition**: a page/section transition where the screen tears along a jagged line and the halves pull
apart, revealing the next page through the rift. How: two `clip-path: polygon()` halves of a screenshot or overlay
moving apart, the new page underneath.

**261. Grid collage**: an asymmetric collage of images in a CSS grid (mixed spans) that assembles on enter (tiles
fly in from small offsets) and reshuffles on filter change (FLIP). Captions on hover or focus.

**262. Warped grid**: a background or gallery grid that bends like fabric around the pointer or by scroll velocity.
How: a WebGL plane with vertex displacement, or an SVG grid with displaced points. The content on top stays
undistorted.

**263. Warm blush canvas**: a soft warm gradient background (peach/rose blush blobs drifting very slowly behind the
content) for friendly, human pages. How: 2–3 blurred radial gradients animating `background-position`. Watch the
cream/beige tell (#329): pick it for a reason, not by default.

**264. Giant display type**: a headline set at viewport scale (letters run edge to edge or past it, sometimes cropped),
used as the main visual. How: `font-size: clamp(..., 18vw, ...)`, fit-text, tight tracking (#2), and
`text-wrap: balance`. Pairs with #319.

**265. Liquid distortion**: see #23. Pointer variant: the ripple follows the cursor with velocity-scaled strength.

## C. Mascot-led brand page (#266–#287)

This is a pattern seen on a playful snack-brand site. **Adapt it to the site's own brand and its own mascot, never
copy its characters, artwork or copy.** For a construction company that could be a hard-hat character or a small crane. It fits a
public or recruitment site, never the app UI.

**266. Animated winking mascot**: the mascot idles (blink, breathe) and winks at random intervals or on hover. How:
an SVG or Lottie/Rive with an idle loop and a wink state machine. Pause when off-screen.

**267. Cursor-reactive mascot**: the mascot's eyes or head follow the cursor, it leans away when the cursor comes too
close, and it reacts to clicks. How: angle from mascot to pointer, clamped, eased (Rive state machine or
transforms on SVG parts).

**268. Below the fold** (rule): the first screen is one clear promise (mascot + headline + one CTA). Everything else
(range, story, stats) lives below the fold and is revealed by scroll, never crammed above it.

**269. Full-screen flavour blast**: selecting a variant (flavour, colour, product line) floods the whole screen with
its colour and material (ingredients or textures flying in), and the page re-themes. How: a radial `clip-path`
from the click point with theme tokens swapped underneath. For a building-materials supplier: material families (concrete, steel, wood).

**270. Live 3D pack flip**: the product pack (bag, pouch, box; for a building-materials supplier a brochure or sample box) rotates in 3D with
drag and flips to show the back (spec sheet). How: a glTF with drag rotation, or a two-face CSS 3D card for the
fake-3D version (#314).

**271. Sliding folder drawers**: sections stacked like folders in a drawer. Each tab sticks out, and clicking slides
its folder up into view while the others tuck down. How: sticky stacked panels or an accordion with `translateY`.
Each tab is a button with `aria-expanded`.

**272. Peeking mascot arch**: the mascot peeks over or around an arched frame (or the edge of the section) and ducks
back when scrolled past. How: an arch mask (`border-radius` top) with the mascot `translateY` scrubbed by section
progress.

**273. Rotating gossip deck** †: Guess from the name; source not found on 2026-12-21. A deck of speech-bubble cards (reviews, testimonials, "what people say") that
rotates: the top card tilts off and the next comes up. Auto-advance pauses on hover or focus, with manual controls.

**274. Censored diva finale** †: Guess from the name; source not found on 2026-12-21. A cheeky end section where a word or image is "censored" (a black bar or pixel
block) until hover or click reveals it. The punchline CTA. How: a pixelate/bar mask (#217) removed on interaction.
Keep it tasteful and on brand.

**275. Centered hero box**: the hero sits in a centred, bordered box (paper card) on a coloured page instead of
full-bleed. Tight, poster-like composition, with the mascot breaking out of the box edge (#321).

**276. Elastic arched paper hero**: the hero is a paper sheet with an arched top that stretches elastically with the
pointer or scroll velocity and wobbles back. How: an SVG path with a top-edge control point following the
pointer, with a spring back.

**277. Boxed about section**: the "about" story in a set of bordered boxes (like a cardboard box or labelled crates)
with stamp-style labels, instead of a paragraph wall.

**278. Scrapbook + peeling tape**: photos and notes taped onto the page at slight angles. Tape corners peel up a
little on hover. How: rotated cards, tape as semi-transparent rectangles with a torn edge (`mask-image`), and the
peel as a small `rotate` of a corner piece.

**279. Tiny swatch dots**: small colour dots under a product or project that switch its variant (colour or finish)
in place. The selected dot has a ring. Buttons with `aria-pressed` and labels, not colour alone.

**280. Radial dial + curtain sweep**: a big rotary dial picks a category, and the content changes with a curtain
sweeping across from the dial's direction. How: the dial rotates to the nearest detent (drag, arrows), and the
curtain is a full-height panel `translateX` covering then uncovering.

**281. Pinned multi-axis story track**: a pinned section where the story moves horizontally, then vertically, then
zooms, as you keep scrolling one direction. How: one ScrollTrigger timeline with segments mapping progress to x,
then y, then scale. Provide a "skip" link past the pin.

**282. Split squircle + peeling tape**: two squircle (superellipse) cards split from one, each held by a tape strip
that peels on hover. How: squircles via an SVG path or `corner-shape: squircle` where supported; tape as in #278.

**283. Real dropping physics discs**: a handful of discs (badges, products, logos; about 7) fall from the top on
entry, collide, bounce, and pile at the bottom; the visitor can grab and throw them. How: a 2D physics engine
(Matter.js) on canvas or bodies mapped to DOM elements. The final pile is the static fallback.

**284. Expanding label**: a small label or tag that expands into a full description card on hover or focus, growing
from its own position (origin-aware, #18).

**285. Floating notch**: a small floating pill at the top or bottom (like a phone notch) that holds the nav or CTA and
expands on interaction (see #127, #98).

**286. Gooey split**: one blob (button or badge) splits into two or more with a gooey neck that stretches and snaps,
e.g. a CTA splitting into two options. How: an SVG gooey filter (`feGaussianBlur` + `feColorMatrix` alpha
threshold) on the shapes. Text sits outside the filter.

**287. Sticker**: a die-cut sticker (white border, shadow) that can be peeled off its spot (the corner curls following
the pointer) and stuck elsewhere. Combines with #218. Decorative only.

## D. Gallery formations (#288–#306)

All are presets of one gallery engine (cards + an index of focus). Each card's transform comes from its offset to
the focused index: `t = i − focus`. The same data and the same keyboard model (arrows move focus, Enter opens)
apply to all. Reduced motion means a plain grid or row. See #176 for the scroll-driven engine.

**288. Lens strip**: a horizontal strip where the card under a moving "lens" magnifies (scale up by distance) and the
neighbours shrink, like a dock.

**289. Peacock fan**: cards fan out from a bottom pivot like a peacock tail (`rotate(t × step)` around
`transform-origin: bottom`), and the focused one lifts.

**290. Page peel**: each card or page peels from a corner to reveal the next (corner curl with a shadow). Drag the
corner or click.

**291. Lens arc**: cards along an arc (a circle segment), with the card at the top of the arc magnified.

**292. Swipe stack**: a stack of cards. Swipe the top card left or right (it rotates as it flies off), and the next
scales up. Buttons for non-swipe users.

**293. Riffle deck**: hovering or scrolling riffles through a deck like thumbing cards; each card lifts briefly in
sequence.

**294. Accordion**: tall panels side by side; the focused panel expands to show its image while the others compress
to thin slices with vertical titles.

**295. Runway**: cards on a perspective floor receding into depth; the focused card walks forward to the front.

**296. Lens column**: the lens strip, vertical. Cards in a column with the centred one magnified.

**297. Spotlight grid**: a grid where the hovered or focused card stays lit and the rest dim under a soft
spotlight that follows the pointer.

**298. Breathing deck**: a loose stack that slowly expands and contracts (breathes) at idle, and fans open on hover.

**299. Tide** †: Guess from the name; source not found on 2026-12-21. Rows of cards that rise and fall in a travelling wave, like a tide, as you scroll. Delay is set by
column; the speed comes from scroll velocity (#315).

**300. Double helix**: two strands of cards winding around a vertical axis. Scroll rotates the helix (cards
positioned by angle and height on two phase-shifted spirals).

**301. Domino flip**: cards flip one after another like falling dominoes when the section enters or the filter
changes (stagger from the owner).

**302. Rolodex**: cards on a horizontal cylinder axis flipping over the top like a rolodex. Wheel or drag flips one
at a time.

**303. Lens twin**: two lenses magnify two focused cards at once (compare mode: before/after, two offers).

**304. Drum**: cards on a vertical cylinder (a slot-machine drum) rotating around the x-axis, with the front card
facing the viewer.

**305. Lens bloom**: the focused card blooms (scales up while the neighbours spread radially away from it).

**306. Lens diagonal**: cards on a diagonal line with the lens magnifying along the diagonal; good for portrait
images.

## E. Direction rules (#307–#325)

**307. Built for the apps world** †: Guess from the name; source not found on 2026-12-21. Design the site like a native app (bottom tab bar on mobile, sheets instead of
pages, gestures, instant transitions), because people now judge every interface against their phone apps.

**308. Next stop** †: Guess from the name; source not found on 2026-12-21. End every page or project with a big "next" teaser (next project, next step) that previews and
leads into the following page, like the next station on a line. No dead ends.

**309. Frog** †: Guess from the name; source not found on 2026-12-21. "Frog leap" transition: an element jumps along an arc to its new place (shared element following a
curved path, #20 + #64) rather than sliding in a straight line. If the user's reference meant a design studio's
style, replace this entry.

**310. Spotlight** †: Guess from the name; source not found on 2026-12-21. One thing per section gets the light (size, contrast, motion); everything else steps back.
Visually: a soft cursor spotlight on a dark surface (see hero effect "spotlight reveal").

**311. Liquid glass**: translucent material that refracts and bends the content behind it at its edges (lens-like
rims, specular highlight), not just blur. How: SVG `feDisplacementMap` with a rim map, or WebGL. Contrast on text
≥ 4.5:1. Use for floating controls, not big text areas. Material reference: #140.

**312. Kill the card grid**: avoid the default 3×N equal card grid; use a lead item plus supporting ones, a list with
hover-reveal (#175), or a formation (#288–#306).

**313. Break the flat row**: rows of equal items read as a template. Vary size, offset or rhythm (one wide, two
narrow; staggered baselines).

**314. Fake 3D in a 2D canvas**: get depth without WebGL. Layered parallax planes, scale plus shadow for height, and
2D canvas projection of a few points (`x/z, y/z`). Cheap and robust on phones.

**315. Tie motion to scroll speed**: ambient motion speeds up or skews with scroll velocity and settles when
scrolling stops. How: velocity from Lenis/ScrollTrigger `getVelocity()`, lerped, clamped.

**316. Never reload white** (**app UI** too): page changes never flash white. Use client routing, a background colour
set on `html` before the CSS loads, view transitions, and skeletons in the final layout (#10).

**317. Morph details** (**app UI**): opening an item morphs the card or row into its detail view (shared element: image
and title move into place) instead of navigating to a blank page. View Transitions API or `layoutId`.

**318. Radial curtain menu**: the menu opens as a circular curtain expanding from the burger button
(`clip-path: circle()` from the button's position), with links staggered in. See #133 for the straight curtain.

**319. Monumental type scale**: a type scale with a huge jump between display and body (e.g. display many times body
size), so the hierarchy is unmistakable. Body stays readable (≤ 75ch).

**320. Image over text**: let an image overlap the headline (partly covering letters), or put type behind the
subject cut-out of a photo. How: z-order with the subject cut-out as a separate layer; the text still exists in the
DOM.

**321. Break the z-axis**: an element breaks out of its frame (a mascot arm over the card edge, a building above the
hero box) so the layout gains depth. How: overflow visible, cut-out layer above the frame.

**322. Studio light, real shadow**: product or object shots lit like a studio (one key light, soft fill) with a
physically believable contact shadow, instead of flat cut-outs with a generic drop shadow. Layered shadows (#70)
for UI.

**323. Swiss grid, 60% empty**: a strict column grid where most of the space is deliberately empty and content
aligns to the grid lines. Confidence through whitespace.

**324. Liquid glass control dock**: a floating dock of controls (media, tools, filters) in liquid glass (#311) at the
bottom, magnifying on hover (dock scaling, #228). **app UI**: a compact version for tools only.

**325. One living hero moment**: the hero has exactly one thing that moves or reacts (a mascot, a sky, a product),
not five. Everything else is still.

## F. Generic "AI-made" tells to avoid (#326–#343)

Each is fine when chosen for a reason. As a default, each makes a page look generated. In a review, flag any that
appears without a reason.

**326. An arrow in every button**: keep arrows for navigation or "go" actions only, not on every CTA.
**327. Little dots between words**: "Fast · Reliable · Secure" separator strings as decoration.
**328. Overusing eyebrows**: an uppercase kicker label above every section heading. Use one where it adds context.
**329. Cream/beige background** as the default "tasteful" colour.
**330. One italic word in the headline** ("Build *better* things") as a reflex.
**331. Sparkle icons** for anything AI. No emoji either; use a meaningful SVG icon.
**332. The word "quiet"** ("quiet luxury", "quietly powerful") and similar mood words without content.
**333. Numbered sections** (01 / 02 / 03) when the order means nothing.
**334. Pulsing green dots** ("live", "available") that are not tied to a real live state.
**335. Blurry glows behind the hero**: coloured blobs behind the headline for no reason.
**336. Instrument Serif** (or one trendy display serif) as the automatic "elegant" choice.
**337. Coloured left borders** on cards or callouts as the only styling.
**338. Three icon cards in a row** (icon + title + 2 lines × 3) for features.
**339. Pills above the headline** ("New ✦ v2 is out" badges) by default.
**340. Made-up stats** ("10k+ happy clients", "99.9%") without a real source. **Never**: only real counts.
**341. Two-word sentences.** Punchy. Everywhere. Like this.
**342. Every section fading up on scroll**: the same reveal on everything. Reveal only what benefits.
**343. Dithered photos** as a style default. Keep #139 textures for a concept that needs them.
