# Footer patterns (#356–#362)

Seven footer treatments, by name, in our own words. **Rules for all of them:**

- The footer's job comes first: contact, legal and the few links people look for (orders, shipping, returns,
  contact). A treatment decorates it and never hides a link or delays it.
- Pick ONE treatment per site. Two (glass + parallax + giant word) read as a demo.
- Durations and easing come from `emil-design-eng`; no numbers are set here.
- `prefers-reduced-motion: reduce` → the static footer, fully laid out. Pointer effects only under
  `(hover: hover) and (pointer: fine)`.
- Every link keeps a visible focus ring (#37) and ≥ 44 px tap height on mobile (#12); contrast is checked over
  whatever sits behind the footer (#38).
- The legal line (company name, tax IDs, ©) stays plain text, never animated.

---

**356. Frosted glass footer** — the footer is a translucent frosted panel over a photo or the page behind it:
`backdrop-filter: blur() saturate()`, a 1 px alpha border (#69) and a faint top highlight.
How: a full-bleed photo (or the last section) behind, the footer as a panel with a semi-opaque fill plus blur;
`@supports not (backdrop-filter: blur(1px))` → a solid fill. Trap: small link text over a busy photo fails
contrast — raise the fill opacity until links pass 4.5:1 everywhere; blur alone does not fix contrast.
Fit: brands with strong photography and a short footer. One blurred layer only (GPU cost on phones).
Related: frosted glass glow (#222), glass blocks (#140), liquid glass (`references/design-terms/ui-styles.md`).

**357. Background reveal footer** (curtain / sticky reveal) — the page content lifts away like a curtain and
the footer is already sitting underneath, fixed in place, revealed as you reach the end.
How: footer `position: sticky; bottom: 0; z-index: 0` (or fixed) after `main`; `main` gets `position: relative;
z-index: 1`, a solid background and a bottom shadow/radius so it reads as a sheet over the footer. Pure CSS.
Must: the footer must be **shorter than the viewport** (otherwise its top is never seen on small screens) —
on mobile or when the footer is tall, fall back to a normal footer (`@media (max-height: …)` / a class set from
its measured height). Keyboard focus inside the footer must scroll it fully into view.

**358. Stretching letter footer** — the brand name set as one giant word across the full width at the bottom;
the letters stretch (scale on one axis, or a variable font's width/weight axis) as the footer scrolls in, or
per letter under the pointer.
How: fit the word to the width (`font-size` from container query units, e.g. `cqi`, or measured once); stretch
with `transform: scaleY()` per letter from `transform-origin: bottom`, scrubbed by a scroll timeline, or a
variable font `font-variation-settings: "wdth"`. The word is `aria-hidden`; the real brand name is in the text
above it. Same family as the full-width wordmark footer (#183) — this entry adds the stretch.

**359. Parallax footer** — the footer content moves slower than the page as it scrolls in, so it seems to rise
from behind the last section.
How: `translateY` on the footer's inner wrapper from ~−20 % to 0 over the footer's entry
(`animation-timeline: view()`, or ScrollTrigger scrub, ease none). Lighter cousin of #357 that works with a tall
footer. Never move the links while they can be clicked: the motion ends before the footer is fully in view.

**360. Blurred logo footer** — a very large, soft-blurred brand mark (logo or monogram) behind the footer
content as an atmosphere layer.
How: an inline SVG/PNG of the mark, `filter: blur()` and low opacity, `aria-hidden`, positioned off-centre and
cropped by the footer edge; render it once as a static blurred image rather than live CSS blur on big areas.
Trap: this is close to the "blurry glow" AI tell (#335) — use only when the mark is the brand's real asset and
it is not already used as a watermark elsewhere on the page.
Second version: #597 in `effects-catalogue-x.md` (only the half behind the footer blurs).

**361. Staircase footer** — the footer is built from horizontal bands that step in like stairs: each row
(newsletter → link columns → legal → wordmark) is offset or slides in one step after the previous, or the
columns sit at stepped heights.
How: rows with increasing left inset (or decreasing width) aligned to the grid, revealed with a short stagger
(#17) as the footer enters; static layout is the stepped arrangement itself. Keep reading order = DOM order.
Fit: editorial/architectural brands with few links; with 20+ links the steps turn into clutter.

**362. Hover image footer** — hovering or focusing a footer link shows a small image of where it leads (a
collection, a product, a store photo) floating near the pointer or in a fixed slot in the footer.
How: the hover-reveal list technique (#175) scoped to one column (e.g. collections); images preloaded and small
(thumbnail size), shown on `:hover` AND `:focus-visible`, fixed slot rather than pointer-following on keyboard;
off on touch (the link just navigates). Links never depend on the image to be understood.
Second version: #598 in `effects-catalogue-x.md` (letters of the brand name turn into photos).

---

**What goes in it** for each kind of business (orders, RFQ, next slot, certificates, opening hours…):
`footers-by-job.md` (F001–F100).

**Seven more, with ready code:** reveal with a wave of letters, peeking character, lid, spinning record, curtain and pen,
slide-over with a chrome heart, falling links: #1013–#1019 in `effects-catalogue-xxxv.md`.

**Choosing:** a short footer and a strong brand mark → #357 + #358 together count as one treatment (reveal,
with the word as its last row). A long footer with many links → shorten it first; otherwise #359 or no
treatment. Photography-led brands → #356. Avoid #360 if the logo already appears as a watermark on the page.
