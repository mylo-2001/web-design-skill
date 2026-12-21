# Effects catalogue VI (#413–#439): mobile app motion, textures, landing-page effects

Added 2026-12-10 from three lists the user named: 10 mobile app motions, 10 textures and 19 landing-page web effects.
Items the catalogue already held are not repeated: they are mapped in the last section to their existing entry, and a
numbered entry here says "extends #N" where it adds a missing build. Motion values come from `emil-design-eng`:
- press feedback 100–160 ms
- dropdowns 150–250 ms
- sheets and drawers 200–500 ms
- stagger 30–80 ms
- ease-out on enter and exit, exit faster than enter
- gestures follow the finger with no added duration (0 ms direct manipulation, #143)

## Contents
- A. Mobile app motion (#413–#422)
- B. Textures (#423–#430)
- C. Landing-page effects (#431–#439)
- Already covered elsewhere
- Libraries for these effects

## A. Mobile app motion (#413–#422)
Every gesture needs a visible, tappable equivalent, because gestures are invisible and some users cannot perform them.
Reduced motion keeps the state change and drops the travel. Web builds use CSS scroll-driven animations
(`animation-timeline: scroll()`) where supported, with a small IntersectionObserver fallback.

**413. Shrinks on scroll** (extends #93 and #181; app UI: yes, the mobile header):
- The top bar shrinks rather than hiding: the logo scales down, the padding tightens and the title moves into the bar.
- It reverses on scroll up.
- Web: `animation-timeline: scroll(root)` over the first 80–120 px, transforming `scale` and `translateY` only.
- Reserve the bar's full height so nothing jumps (#10, layout shift).

**414. Floating pill** (extends #78 and #98):
- The primary navigation, or one main action, floats as a pill above the bottom safe area (`env(safe-area-inset-bottom)`).
- It shrinks to icons while scrolling down and expands to labels when scrolling stops or reverses.
- Keep the 44–48 px touch targets (#12) in both states.

**415. Grows into a menu** (extends #74 and #126):
- The pill or the button that was tapped becomes the menu panel, using the same element (FLIP or the View Transitions API). It does not open a new layer.
- The panel grows from the tapped origin (origin-aware, #18) within the drawer band, and closes faster than it opened.
- Focus moves into the menu; Esc and the back gesture close it.

**416. Swipe between tabs** (extends #89 and #91; app UI: yes, tabbed record views):
- Tab panels sit side by side on a horizontal `scroll-snap-type: x mandatory` track.
- The tab indicator follows the scroll position continuously, not only after the snap: its position is `scrollLeft / width`.
- Tapping a tab scrolls the track. Keep `role="tablist"` semantics and arrow-key navigation.
- Do not nest a swipeable carousel inside a swipeable tab panel.

**417. Animated icons** (extends #52; app UI: yes, the bottom tabs only):
- The tab icon plays one short state animation on selection: an outline that fills, a small bounce, or a line that draws. It lasts about 200–300 ms and then rests.
- Use SVG (`stroke-dashoffset`, a path morph) or Lottie or Rive for complex icons.
- Never loop. Never animate unselected icons. The label changes weight at the same moment, so colour is not the only signal.

**418. Search at the bottom** (extends #119 and #240; app UI: yes, on mobile):
- On phones the search field sits in the bottom bar, within thumb reach.
- On focus it lifts above the keyboard: `visualViewport` resize, or the `interactive-widget=resizes-content` viewport setting.
- Results fill the space above it, ordered from the bottom up toward the field.
- Recent searches show on focus before any typing.

**419. Push-over drawer** (differs from #83, which pushes content down):
- A full-height panel slides in from the edge OVER the current screen. The screen behind dims and recedes slightly (scale 0.96–0.98), like an iOS sheet stack.
- The sheet follows the finger while dragged, and the release velocity decides close or open.
- Restore the scroll position of the screen behind on close (#43).

**420. Hold for shortcuts** (long-press quick actions; related to #228 and #239):
- A long press of about 500 ms on an item or icon lifts it (scale 1.03, shadow), blurs the rest, and opens a short list of shortcuts next to it.
- Haptic tick where available (`navigator.vibrate(10)`; iOS web has no vibration).
- The same actions MUST exist in a visible overflow menu (⋯) and through keyboard (context-menu key, Shift+F10). Long press is an accelerator, never the only path.
- Suppress the system callout (`-webkit-touch-callout: none`) only on these items.

**421. Collapsing title** (app UI: yes, page headers on mobile):
- A large page title sits in the content. As it scrolls under the bar, it collapses into a small centred title in the bar: a cross-fade plus scale, driven by scroll progress over its own height.
- One `<h1>` only. The small bar title is decorative (`aria-hidden`) or the same element moved.
- Never shrink text below 16 px for reading.

**422. Swipe back anywhere** (app UI: yes, record detail views):
- A horizontal drag from anywhere on the screen, not only the edge, goes back.
- The current screen follows the finger and the previous screen shows behind it with a parallax lag. Past about 30–40% of the width, or a fast flick, it commits; otherwise it springs back.
- Use it only on screens with no horizontal gestures of their own (carousels, maps, tables): an axis lock decides after the first 10–15 px of movement.
- A visible back button always remains.

## B. Textures (#423–#430)
#194 still governs: textures are filters, not wallpapers.
- A static look is rendered ONCE to an image (WebP/AVIF) at build time or on upload.
- Only a texture that must react to something runs live, in one canvas or shader, paused off-screen.
- Text never sits on a busy texture without a scrim.
- #343 warns against dithered photos as a default style.

**423. ASCII gradient**:
- A gradient or noise field is drawn as characters: each monospace cell takes a glyph from a density ramp (` .:-=+*#%@`) by the field's value at that cell.
- Animated by moving the field (time-offset simplex noise), not by re-laying out the text.
- Canvas `fillText` per cell, or a shader with a glyph atlas texture.
- Provide one `aria-hidden` element per screen.

**424. 1-bit dither**:
- Every pixel becomes one of two colours by an ordered (Bayer 4×4 or 8×8) or error-diffusion (Floyd–Steinberg, Atkinson) threshold on luminance.
- Display at integer scale with `image-rendering: pixelated`.
- Atkinson keeps highlights clean (good for photos of people); Bayer gives the regular crosshatch look.

**425. Particle glow**:
- Points drawn with additive blending (`THREE.AdditiveBlending`, or canvas `globalCompositeOperation = 'lighter'`) using a soft radial sprite, so overlaps bloom.
- Cap the count to the device (for example 2–5 k on mobile, 20–50 k on desktop).
- Pause off-screen.
- A glow with no meaning behind a hero is #335.

**426. Sand grain**:
- Fine film or paper grain over a flat colour or photo: SVG `feTurbulence type="fractalNoise" baseFrequency≈0.8–1.2 numOctaves=2-3`, as a background image at 4–10% opacity with `mix-blend-mode: overlay` or `soft-light`.
- For live "film" grain, shift the noise tile position with `steps()` 8–12 fps. Use the static tile when reduced motion is on.

**427. Duotone dither**:
- Dither as in #424, then map the two levels to two brand colours instead of black and white (a gradient map).
- Or apply a duotone gradient map first and dither the result into 2–3 levels.
- One of the cheapest on-brand image treatments; render it static.

**428. LED screen**:
- An image or text sampled to a low-resolution grid. Each sample is drawn as a round "diode" with a gap, its colour at full saturation, plus a faint glow; unlit diodes stay visible at 10–15% so the grid reads.
- Optional row-scan flicker, off under reduced motion.
- Shader: `fract(uv * grid)` gives the cell, a circle mask lights the diode.
- Related to #169 and #202. This is the full-panel version.

**429. Dot matrix**:
- Equal-size dots on a fixed grid that are only ON or OFF (unlike halftone, #250, where the dot size varies with tone).
- Works for headlines, counters and loaders. A 5×7 dot font set in CSS grid or canvas keeps text crisp at any size.
- The reveal version is #258.

**430. Starlight stipple**:
- An image rebuilt from scattered points on a dark ground. Point density follows brightness (weighted Voronoi or blue-noise stippling, computed once).
- A small random subset twinkles: opacity 0.4↔1 over 1–3 s, desynchronised. No twinkle under reduced motion.
- Reads as a night sky or engraving. Keep the point count static after generation.

## C. Landing-page effects (#431–#439)

**431. Holographic card** (card version of #200):
- The card tilts toward the pointer (`rotateX/rotateY` ≤ 10–15°, spring back on leave).
- A rainbow `conic-gradient` plus a fine line or sparkle texture layer moves with the tilt, blended with `mix-blend-mode: color-dodge` or `overlay`, and is masked to the foil areas only.
- A glare highlight follows the pointer.
- Gyroscope on mobile only after a user gesture.
- Static foil under reduced motion.

**432. Liquid metal**:
- Chrome-like moving reflections on a shape or wordmark.
- Cheapest: a multi-stop grey-and-white `linear-gradient` with `background-clip: text`, its position animated slowly.
- Better: SVG `feTurbulence` → `feDisplacementMap` → `feSpecularLighting`, or a matcap or environment-mapped shader on a mesh.
- Use it for one wordmark or object, never body text. Keep contrast on the darkest reflection.
- Ready shader that takes your SVG logo, 11 KB, with tested code: `references/design-sources/glass-metal-gradient.md`.

**433. Scrollytelling (sticky graphic + steps)** (the general form of #184):
- One `position: sticky` graphic (chart, map, image) stays while text steps scroll past it.
- Each step, on entering the middle of the viewport (IntersectionObserver with `rootMargin: -50% 0`), sets the graphic's state.
- Every state is also reachable without scroll: each step's text says what the graphic shows. On narrow screens the graphic sits above each step.
- Hash links into steps need the pin fix.

**434. Magnetic button** (button version of #26 and #232):
- Within a radius of about 60–100 px, the button translates toward the pointer by 20–35% of the offset and its label by slightly more (depth). It springs back on leave.
- Use `quickTo`, or lerp in a single `requestAnimationFrame`.
- Fine pointers only (`(hover: hover) and (pointer: fine)`), one or two buttons per page, off under reduced motion.

**435. Cover flow**:
- A row of covers in 3D: the centre one faces front, and the side ones turn (`rotateY` ±45–60°), sit back on Z and overlap. A reflection is optional and dated.
- Drag, wheel, arrows and keys move the centre. Snap to an item, and lerp transforms from a continuous index.
- Use it for product or portfolio browsing with fewer than about 30 items.
- Related to #302 and #304 (rolodex, drum).

**436. Dock magnification** (the build for #97):
- Each icon's scale follows a smooth falloff of its distance d to the pointer: `scale = 1 + (max-1) * cos(min(d/R,1) * π/2)`, with `max` 1.6–2 and `R` about 2–3 icon widths.
- Neighbours grow, so the dock widens. Animate the width, not only the transform, so the icons do not overlap.
- No magnification on touch or keyboard: keyboard gets a focus ring and labels.

**437. FLIP animation** (the technique behind #20, #377 and #415):
1. First: measure the element's start box.
2. Last: apply the end layout.
3. Invert: transform it back to the start box.
4. Play: animate the transform to none.

- Layout changes then animate on transform only.
- Tools: GSAP Flip (`Flip.getState` → change → `Flip.from`), the View Transitions API, Framer Motion `layout`.
- Animate inner text inversely, or crossfade it, to avoid squashed text.

**438. Horizontal scroll section**:
- A pinned section whose track moves left as the page scrolls down.
- Build: GSAP `x: -(track.scrollWidth - innerWidth)` with `scrub` and `pin`, or a CSS sticky container plus a scroll-driven `translateX`.
- The track's content stays in DOM order and is reachable by Tab (focus scrolls it). Show progress.
- On mobile, prefer native horizontal `scroll-snap` without pinning.
- Section hash links need the pin fix ("Pinned scroll and fragment links" in `effects-catalogue-v.md`).

**439. Curved wipe transition**:
- A page or section transition where the covering panel's leading edge is a curve. An SVG path morphs from a bulging Bézier to flat as the panel crosses, then flattens again as it leaves.
- Build: a fixed overlay with one SVG `<path>` animated by its `d` attribute (GSAP `attr: { d }` or MorphSVG), timed inside the 200–500 ms overlay band (#363 rules).
- The section-top version is #183.

## Already covered elsewhere
| Asked for | Where it is |
|---|---|
| Image trail | #224 |
| Text roll on hover | #394 |
| Stacking cards | #134 (scroll stack), #183 (pinned deck) |
| Image sequence on scroll | #184; `hero-and-scroll-scenes` |
| Split-flap display | #29 |
| Scroll text reveal | #180 (scroll-lit), #54 (masks), #386–#389 |
| Hover image reveal | #175, #219, #362 |
| Reveal footer | #357 |
| CRT effect | #354 (style recipe), #247 (CRT dive) |
| Pinning | skills `gsap-scrolltrigger` and `lenis` (sticky pinning section); for hash links, "Pinned scroll and fragment links" in `effects-catalogue-v.md` |
| ASCII cutouts | #195 (glyphs only inside the subject mask) |
| Greyscale dither | #196 (multi-level ordered screen) |

## Libraries for these effects
- **Smooth scroll**: skill `lenis` (official, by the library's authors).
- **Timelines and scroll**: the 8 `gsap-*` skills (core, timeline, scrolltrigger, plugins incl. Flip and MorphSVG, utils, react, frameworks, performance).
- **Ready-made animated backgrounds**: skill `vanta` (14 WebGL/p5 effects).
- **Ready-made React components**: skill `react-bits`.
- Custom shaders: `threejs-*` skills.
