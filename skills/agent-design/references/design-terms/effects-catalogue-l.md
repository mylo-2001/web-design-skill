# Effects catalogue L (#1246–#1254): eight crafted footers and a menu made better in nine steps

Ready code: `references/design-terms/demos/footers-scenes-eight.html` and `references/design-terms/demos/menu-nine-steps.html` (one file each, no library, no network; fonts: `OFL-fonts.txt`).

## Eight crafted footers

Each one is a picture with a reason: it says what the business does. One per site, and the links stay ordinary links that can be read without the picture.

| # | Footer | Address | Idea | How |
|---|---|---|---|---|
| 1246 | Sky swap | `#sky` | a flight that takes off at your hour | hot-air balloons at different depths; four skies (dawn, noon, dusk, night) that mix colour by colour when the visitor picks the hour; stars and lit balloons at night |
| 1247 | High key | `#high` | white porcelain: nothing added | three white pots in SVG with one gradient; the light comes from the side of the pointer and the shadows move the other way; the words carry the contrast |
| 1248 | Speed lines | `#speed` | a courier who is already there | 150 black wedges round an empty middle that follows the pointer; redrawn about 14 times a second, like a drawn comic; one still picture for reduced motion |
| 1249 | Golden hour | `#gold` | a field kitchen at sunset | grass against a low sun; the big word throws a long shadow made from a second copy (`aria-hidden`) that leans away as the sun follows the pointer |
| 1250 | Duotone | `#duo` | the B side of a record label | one grey picture mapped to two inks; three pairs to choose from, and the text uses the same two inks |
| 1251 | Oil painting | `#oil` | olive oil pressed the same day | up to 3,600 strokes that follow sky and field, large first, small on top; they sway a little, 24 times a second |
| 1252 | Starfield | `#star` | an observatory | the links are the stars of one constellation; the lines to the one under the pointer or in focus light up |
| 1253 | Hatching | `#hatch` | a bookbinder | shade is made of pen lines in four directions, each added only where it is darker; the light follows the pointer |

Put the address, hours and phone on the plain part of the picture and measure the contrast there. Draw once and stop; move only while the footer is on screen.

## #1254 A menu made better in nine steps

`menu-nine-steps.html#0` is the crowded default, `#9` the finished menu. Show it to a user who says "the menu looks cheap": they can point at the step they mean.

| Step | What changes |
|---|---|
| 1. Declutter | Eyebrow, subtitles, badge and the extra button are gone. The five places are still there. |
| 2. Remove the icons | The words already say it. Icons beside every row only add shapes to scan. |
| 3. Merge the bar and the panel | Two boxes with a gap become one thing that can grow. |
| 4. Change the typeface | A face with character, and links at 44 pixels. The menu becomes the design. |
| 5. Add more padding | Air around the words. They can breathe now that there are few of them. |
| 6. Round the corners | 32 pixels on the panel, a full pill for the button. |
| 7. Make it frosted glass | Almost black with a blur behind it. The place stays in view and the text stays readable. |
| 8. Animate the opening | It opens wide first, then grows down 0.12 s later. The links rise one after another, 0.06 s apart. Press the button in the menu to see it again. |
| 9. Fade out the other links | Point at a link and the rest step back a little. |

Values of the opening, in this order:

```css
.panel { transition:
  width  .65s cubic-bezier(.2, 0, 0, 1),
  height .65s cubic-bezier(.3, .65, .05, 1) .12s; }
.panel a { transition: opacity 1s cubic-bezier(.19, 1, .22, 1), transform 1s cubic-bezier(.19, 1, .22, 1);
  transition-delay: calc(var(--i) * 60ms); }
.panel ul:has(a:hover) a:not(:hover) { opacity: .42; }
```

- `height: auto` does not animate: measure the content and set the number in a variable.
- The links can be pressed from the first frame; the long movement is only for the eye. Closing is much shorter.
- "Remove the icons" is for a site menu with a few words. In an app with many tools, icons help people find their way.
- Dimmed links still need to be readable, and keyboard focus dims them the same way as the pointer.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320 to 1920, mouse, keyboard, reduced motion. Escape closes the menu and the focus returns to its button.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
