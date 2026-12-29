# Effects catalogue XLVII (#1189–#1209): twenty-one design words, shown on one pear

Words people use when they ask for a look. Ready code: `references/design-terms/demos/design-words.html` (one file, no library, no network; fonts: `OFL-fonts.txt`).
Every word has a **Without / With** switch, so the user can point at what they mean. Address per word: `design-words.html#scrim`.

**Use it to settle a word before building.** When a request says "make it glassmorphism" or "more negative space", open the word, show the two states, then build.

| # | Word | Address | What it is | How | Mind | See also |
|---|---|---|---|---|---|---|
| 1189 | Kinetic typography | `#kinetic` | words move the way they mean | one move per word, tied to its meaning | not for text people read in peace; it must make sense standing still | #1177 |
| 1190 | Chromatic aberration | `#aberration` | red, green and blue slip apart at the edges | three copies with `mix-blend-mode: screen`, 6 to 10 px apart | big shapes only; on small text it reads as a print fault |  |
| 1191 | Glassmorphism | `#glass` | a pane of frosted glass | `backdrop-filter: blur(16px) saturate(1.5)`, a light top edge, a dark tint | it needs something colourful behind it; measure contrast over the brightest spot | skill `liquid-glass` |
| 1192 | Optical alignment | `#optical` | placed where it looks right, not where the ruler says | a play triangle moves about 6 % of its box to the right | arrows, quotes, round shapes next to square ones |  |
| 1193 | Squircle | `#squircle` | the corner starts to bend early | `corner-shape: squircle` with a larger `border-radius`; plain radius first as fallback | the same corner on every nested box; the difference is small, do not promise more |  |
| 1194 | Masked reveal | `#masked` | lines rise from behind an edge you cannot see | `overflow: hidden` per line, `translateY(108%)` to 0, 110 ms apart | leave room for the tails of g and p | #1164 |
| 1195 | Mesh reveal | `#mesh-reveal` | a picture on a net that pulls itself flat | 12 × 8 points, each eased on its own delay; every cell is two triangles with an affine transform | grow each triangle by .8 px or seams show; the still picture is the default |  |
| 1196 | Mesh gradient | `#mesh-gradient` | colours melt from many points | weight = 1 / distance³, drawn at 64 × 40 px and enlarged by the browser | colours of one family, or it turns to mud | skill `web-backgrounds` |
| 1197 | Parallax | `#parallax` | near things pass faster than far things | three or four layers, `translateX` by depth | nothing people read should move | #1112 |
| 1198 | Dithering | `#dithering` | few colours in a fine pattern look like many | 4 × 4 Bayer table: pixel + threshold, light or dark | whole pixels: `image-rendering: pixelated` |  |
| 1199 | Bento grid | `#bento` | boxes of different sizes; size says what matters | four columns, one cell of 2 × 2 | one message per cell; four equal boxes are not a bento | #1135 |
| 1200 | Stagger | `#stagger` | the same move, a moment later for each | `animation-delay: calc(var(--i) * 45ms)` | 30 to 60 ms; a long row needs a smaller step |  |
| 1201 | Overshoot | `#overshoot` | a little too far, then back | `cubic-bezier(.34, 1.9, .5, 1)` | small, happy things; not errors or prices |  |
| 1202 | Duotone | `#duotone` | the picture in two inks | shadow + (light - shadow) × brightness, per pixel | two inks far apart in brightness |  |
| 1203 | Tabular figures | `#tabular` | digits of equal width, so changing numbers stay still | `font-variant-numeric: tabular-nums` | check that the font has them; a subset must keep the `tnum` feature |  |
| 1204 | Rubber banding | `#rubber` | past the end it follows less and less, then springs back | `(1 - 1 / (x * .55 / size + 1)) * size` | drag and arrow keys do the same; the end is felt, never blocked |  |
| 1205 | Halftone | `#halftone` | shades made from dots | radius = √(1 - brightness) × cell × .7 on a grid turned by 22° | a grid that is not turned shows as rows |  |
| 1206 | Variable font | `#variable` | one file holds every weight, so weight can move | `font-variation-settings: "wght" 200…800` per letter | letters get wider: give them room |  |
| 1207 | Skeuomorphism | `#skeuomorphism` | it looks and behaves like the real thing | `conic-gradient()` for brushed metal, one light for all shadows | one object per screen; the control needs a real label |  |
| 1208 | Scrim | `#scrim` | a soft shade between picture and words | `linear-gradient(0deg, #0a160de6, transparent 72%)` | 4.5 to 1 at the brightest spot under the text |  |
| 1209 | Negative space | `#negative` | the empty part tells the eye where to look | take things away until it hurts, then stop | empty is a choice: one clear thing must remain |  |

## Checked and not checked

Checked on 2026-12-30 in Edge on Windows: widths 320 to 1920, mouse, keyboard, a touch profile at 390 px, reduced motion. "Without" and "With" differ for all twenty-one.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
