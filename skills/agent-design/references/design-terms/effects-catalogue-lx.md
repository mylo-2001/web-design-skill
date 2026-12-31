# Effects catalogue LX (#1414–#1418): five minimal looks

Ready code: `references/design-terms/demos/minimal-looks-five.html` (one file each, no library, no network). The ideas come from a short list of minimal styles the user sent; names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## One soap, five minimal looks

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1414 | Bauhaus | `#bauhaus` | design tools, schools, toys, events | Circle, triangle, square in red, yellow, blue and black on warm white. A corner is 0 or fully round. Thick black rules divide the page, one line of text stands on its side. The name is built from the shapes; a button rearranges them. |
| 1415 | Japandi | `#japandi` | care products, ceramics, small hotels, tea | One warm beige ground, one serif at 15 px, more than two thirds of the page empty. The only decoration is light: a soft leaf shadow and one object. The slider moves the time of day. |
| 1416 | Minimal bento | `#bento` | features, one product, a profile | One radius (28 px) and one gap everywhere, one message per box, one dark box for the action. Three boxes answer to a press or hover, the rest stay still. |
| 1417 | Utilitarian label | `#label` | tools, coffee, spare parts, streetwear, limited runs | A shipping label: 3 px ruled lines, a typewriter face, capitals, a barcode, one loud orange. The label feeds out of the printer in steps. Pieces change weight, price and code. |
| 1418 | Biomorphic | `#bio` | skin care, food, children, wellbeing | No corners, not even on the button. Drops are a field of sums; the outline is found on a grid and filled. Drag one and it pulls apart and flows back. |

## Rules

1. **One look per site.** What makes each one minimal is what it leaves out; mixing two puts it back.
2. Say the look by its rules in a prompt, not only by its name: "radius 0 or 50%, three colours, thick black lines" works better than "Bauhaus style".
3. When you look for references, add the word **branding** or **packaging**: "japandi" alone gives living rooms.
4. Japandi: small text still needs contrast (at least 4.5:1) and 15 px. The emptiness is around the text, not in its colour.
5. Label: every number on it must be true and useful. The code is written as Code 39 but was not read with a scanner; test it before you print it.
6. Biomorphic: keep the text on a calm area or check its contrast on every colour that can pass under it.
7. Bauhaus: yellow is a surface, never text on white.

Related: Bauhaus recipe #352 in `ui-styles.md`, minimal bento #1135, `poster-styles-twenty.html`, the fit matrix in `site-style-director`.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, the rearrange button, the light slider, the weeks, the pieces with weight, price and code, the shared bag, dragging the foam, also with touch simulation and reduced motion. The Japandi and biomorphic looks ran at 60 frames a second on the computer it was made on; the others were not measured. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
