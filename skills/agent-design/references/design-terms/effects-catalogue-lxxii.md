# Effects catalogue LXXII (#1685–#1696): three colours and a logo from the brand

Ready code: `references/design-terms/demos/three-colours-that-fit.html` and `references/design-terms/demos/logos-from-the-brand.html` (one file each, no library, no network). The businesses are invented. The method behind them, with a command line tool: `references/brand-colours-and-logo/guide.md`.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1685 | A page in three colours | `three-colours-that-fit.html#pick` | any site, style guide, brand page | The page itself is the sample: three CSS variables and a readable text colour for each. New trios are made in OKLCH from a light plan and a hue relation, and kept only when a judge finds no clash. |
| 1686 | Why they hold | `three-colours-that-fit.html#wheel` | teaching, configurator | Hue is the angle, strength the distance from the middle. Dots are dragged, three sliders do the same. |
| 1687 | From equal parts to 60/30/10 | `three-colours-that-fit.html#share` | teaching, budgets, shares | Three flex widths follow one slider, and a sentence says what the eye does. |
| 1688 | A trio for each trade | `three-colours-that-fit.html#trade` | template shop, agency, onboarding | Ten trades, each with a known trio, one headline and one button in the same small page. |
| 1689 | Press to repair | `three-colours-that-fit.html#clash` | before and after, teaching | Each bad trio says what is wrong; the press keeps its strongest colour and takes the other two from the nearest good trio. |
| 1690 | Colours from a logo | `three-colours-that-fit.html#logo` | sign-up, white label, shop builder | The picture is drawn into a canvas of 160 px, its ground is ignored, pixels are grouped, and the page takes the nearest good trio. Nothing leaves the browser. |
| 1691 | Six businesses, six marks | `logos-from-the-brand.html#wall` | portfolio, agency, brand page | Each tile is a live SVG in one colour; a press dresses the whole page in that brand. |
| 1692 | Two facts become one shape | `logos-from-the-brand.html#idea` | case study, about page | The second fact is a mask that slides into the first. A mask keeps the mark one colour. |
| 1693 | Still itself at sixteen pixels | `logos-from-the-brand.html#size` | brand guide | One slider from 260 to 16 px, with five fixed sizes below. |
| 1694 | Try to break it | `logos-from-the-brand.html#test` | brand guide, logo review | Black, white, blurred and upside down with two variables and two filters. |
| 1695 | Then let it work | `logos-from-the-brand.html#use` | brand page, case study | Sign, app icon and a cropped poster from the same drawing. |
| 1696 | A first mark from one letter | `logos-from-the-brand.html#make` | sign-up, shop builder | A letter is cut out of a shape on a canvas; the file is traced from it, so the SVG holds one shape and no font. |

## Rules

1. Colour says what the business is; the accent says what can be pressed. Keep the two jobs apart.
2. A text colour is computed for each of the three, never guessed.
3. A picture chosen by the visitor is read in the browser; say so next to the button.
4. A logo maker makes a sketch. Say that no search for similar logos was made.

Related: colour worlds and palettes in `references/design-terms/palettes.md`.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; text contrast for every trio shown, fourteen trios per size, picture upload, a broken file, and the saved SVG files.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
