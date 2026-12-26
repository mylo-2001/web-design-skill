# UI styles: build recipes (#344–#355)

Load this file when a request names one of these styles, or when building a page or component in one of them.

**Choosing a style is not done here.** Which style fits a brief (best for / avoid when / fit matrix) is decided by
`references/site-style-director/styles.md`. This file only says how to build the chosen one well.

Fifteen more styles, each with a finished first screen (constructivism, wabi-sabi, acid graphics, surrealism, psychedelic, luxury
typography, Memphis, Victorian, cybercore, grunge, bohemian, synthwave, Swiss, maximalism, ethereal): #1072–#1086 in
`references/design-terms/effects-catalogue-xxxviii.md`.

**Rules for every style:**
- Each recipe is a set of tokens (colour, type, radius, border, shadow, texture) plus the signature CSS.
- Text contrast is ≥ 4.5:1 for body text and ≥ 3:1 for large text and UI boundaries, in every state. A style is
  never an excuse.
- Motion values come from `emil-design-eng`.
- A style is applied through tokens (CSS custom properties), never pasted per component.
- **Business app UI:** clarity first. Only #344 (sparingly, for floating controls) and #353 (as a layout discipline) fit the
  business app. The rest are for the public site, campaigns, or one illustrative section.

**344. Liquid glass**: glass that bends what is behind it at its rims, with a specular highlight that moves; more
than frosted blur.
- Tokens: surface `rgb(255 255 255 / .08–.18)` (dark mode `rgb(255 255 255 / .06)`); border is a 1px alpha white
  top/left plus a darker bottom; radius is large and concentric (#68).
- CSS: `backdrop-filter: blur(14px) saturate(1.6)`, a highlight gradient on `::before`, and the rim refraction via an
  SVG filter (`feDisplacementMap` with a rim-shaped map) on the backdrop layer or a WebGL lens.
- Text sits on a near-solid inner layer when the background is busy.
- Fallback `@supports not (backdrop-filter: blur(1px))` → an opaque surface.
- See #311 (rules) and #324 (control dock). The WebGL library liquid-glass-js and its limits: `references/design-sources/glass-metal-gradient.md`.

**345. Neumorphism (soft UI extrusion)**: shapes pushed out of (or pressed into) a background of the same colour
using a light and a dark shadow.
- Tokens: one mid-light base (e.g. `oklch(0.93 0.01 250)`); shadow pair
  `-6px -6px 14px rgb(255 255 255 / .8), 6px 6px 14px rgb(0 0 0 / .12)`; pressed state uses the same pair `inset`.
- Weakness: boundaries fail 3:1. Real controls need a visible border or an accent fill, a focus ring, and a state
  that does not rely on shadow alone.
- Use for decorative surfaces and a few large controls, not for forms or data.

**346. Neo-brutalism**: flat bright colours, thick black outlines, hard offset shadows with no blur, chunky type;
friendly-raw, not the bare HTML of classic brutalism.
- Tokens: `border: 3px solid #000`; `box-shadow: 6px 6px 0 #000`; radius 0–12px; saturated fills (yellow, pink,
  mint, blue) on a white page, or cream when the brand asks for it (never cream as the default); a grotesk or mono for headings.
- Interaction: on press the element moves into its shadow (`translate(6px,6px)` and the shadow goes to 0). Tactile
  and very clear.
- Black outlines give contrast almost for free; check the colour fills behind text.
- For a full raw/industrial build, use the `industrial-brutalist-ui` skill.

**347. Claymorphism**: puffy, soft, inflated shapes, like modelling clay.
- Tokens: big radius (24–40px), pastel fills, a double inner shadow (light top-left `inset`, dark bottom-right
  `inset`) plus a soft outer drop shadow
  (`box-shadow: 12px 12px 24px rgb(0 0 0 / .12), inset -6px -6px 12px rgb(0 0 0 / .08), inset 6px 6px 12px rgb(255 255 255 / .6)`).
- Best carried by 3D clay renders as hero art, with flatter UI around them.
- Playful only. Not for corporate or finance screens.

**348. Plasma glow**: dark surfaces with flowing, luminous colour fields (plasma or aurora energy) that light the
edges of the UI.
- Tokens: near-black base `oklch(0.16 0.02 270)`; 2–3 saturated glow hues; borders as gradients
  (`border-image` or a masked gradient layer).
- CSS: a plasma shader or animated blurred radial gradients behind the content; glowing borders via a conic
  gradient rotating slowly (border glow ring, #110).
- Glow is never behind body text, which sits on a solid dark panel. Pause off-screen. Very slow ambient motion.
- Mind the "blurry glows" tell (#335): the glow must carry meaning (an AI state, live energy), not decoration.

**349. Skeuomorphic hardware**: UI built like physical devices: knobs, switches, LED meters, brushed metal, screws,
VU needles.
- Tokens: metal via layered linear and conic gradients plus fine noise; LEDs as small radial gradients with a glow;
  bevels with paired highlight and shadow.
- Controls behave like hardware: a knob turns by vertical drag (direct manipulation, #143) with detents; a toggle
  clicks with a short scale and a sound only if the user enabled sound.
- Every control still has its ARIA role (`slider`, `switch`), keyboard steps and a visible value.
- Textures are small optimised images, or CSS only.

**350. Retro OS**: interfaces in the style of an early desktop OS: bevelled grey windows with title bars, pixel or
bitmap fonts, chunky scrollbars, dialog boxes, a desktop with icons.
- Tokens: grey `#c0c0c0`-like face; 2px bevels (white top/left, dark bottom/right); title bar gradient; a
  pixel-style font for chrome only; body text in a readable font.
- Windows can be dragged (Pointer Events), focused and stacked; minimise/close are real buttons.
- Evoke an era without reproducing a specific vendor's trademarked UI, icons or sounds.
- Fun for a campaign, a 404 page or an "about our history" section.

**351. Hand-drawn sketch**: UI that looks drawn by hand: wobbly outlines, marker fills, hatching, handwriting
accents.
- CSS/SVG: borders as SVG paths with slight jitter (rough.js-style generation, seeded so it does not reshuffle on
  every render); `feTurbulence` + `feDisplacementMap` for a wobble; marker highlight behind words
  (`background: linear-gradient(transparent 60%, color 60%)`, slightly rotated).
- Handwriting font for headings or annotations only, never body text (see "Hand-written" in site-style-director).
- Good for explaining a process (how a project goes from sketch to building; see #187 sketch→photo).

**352. Bauhaus**: geometric primaries and pure shapes: circles, squares, triangles, quarter-circles; red, yellow,
blue, black on off-white; asymmetric balance; bold sans type.
- Tokens: red `oklch(0.58 0.2 28)`, yellow `oklch(0.86 0.17 95)`, blue `oklch(0.48 0.15 260)`, black, off-white;
  radius is either 0 or 50%, nothing in between.
- Grid of shape compositions (CSS grid + `clip-path`/`border-radius` shapes), large geometric sans headings,
  type sometimes rotated 90°.
- Motion: shapes slide or rotate into composition on enter, then stay still.
- Check yellow against white (it fails): yellow is a fill, never text.

**353. Swiss editorial**: Swiss grid discipline meets a magazine reading experience: strict columns, big grotesk
headlines flush-left, generous whitespace (#323), captions, rules (hairlines), real typographic hierarchy.
- Tokens: a 12-column grid with a baseline rhythm; a grotesk family in 2–3 weights; one accent colour (often red);
  hairline rules `1px solid currentColor` at low alpha.
- Long text at ≤ 75ch with a hanging pull quote; captions in small caps or a smaller size, tracked (#2); numbers
  tabular (#8).
- **app UI-fit as a layout discipline** for reports, PDF packs and the accountant's pages: clarity through grid and
  type, not decoration.

**354. CRT terminal**: green or amber phosphor text on black, scanlines, a slight screen curvature and glow, a
blinking cursor, typed-out text.
- Tokens: phosphor green `oklch(0.85 0.2 145)` or amber `oklch(0.8 0.15 75)` on `#050805`; a monospace font;
  `text-shadow` glow small enough to keep the text crisp.
- CSS: scanlines via a `repeating-linear-gradient` overlay at low alpha; curvature and vignette via a radial
  gradient or a WebGL barrel pass (#247 CRT dive).
- The typing effect reveals text that is already in the DOM; no flicker under reduced motion (flicker is also a
  seizure risk, so keep it under 3 flashes/s, or omit it).
- Good for a developer, status or "system" story section. Not for long reading.

**355. Risograph**: the look of riso printing: 2–3 spot inks overprinting (multiply), visible grain, slight
misregistration, halftone.
- Tokens: spot inks such as fluorescent pink `#ff48b0`, blue `#0078bf`, yellow `#ffe800` on off-white paper.
- CSS: separate layers per ink with `mix-blend-mode: multiply`, offset 1–3px (misregistration), a grain texture
  overlay, and halftone on images (#139, #199 riso compositing).
- Good for posters, campaign or recruitment pages, and illustrations. Body text in a solid ink, not
  overprinted.
