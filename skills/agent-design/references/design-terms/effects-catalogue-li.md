# Effects catalogue LI (#1255–#1296): twenty-two small rules and one poster in twenty styles

Ready code: `references/design-terms/demos/small-rules.html` and `references/design-terms/demos/poster-styles-twenty.html` (one file each, no library, no network; fonts: `OFL-fonts.txt`).

## Twenty-two small rules

Every rule has a before and after on the page. The first twelve are about movement and choice, the last ten about type.

| # | Rule | Address | Why | Start with |
|---|---|---|---|---|
| 1255 | Let success breathe | `#breathe` | Good news needs a second on the screen. Then it may leave. | on the screen for about 3 s, then it leaves; errors stay until they are read |
| 1256 | Grow, do not swap | `#grow` | The thing you pressed becomes the thing you wanted. | one element changes size (FLIP or a view transition), so the eye never loses it |
| 1257 | Blur between icons | `#blur` | A short blur hides the moment when one shape is not yet the other. | `filter: blur(4px)` and scale .8 at the crossing, 200 ms |
| 1258 | Stretch at the end | `#stretch` | A little too far, then home. It feels like weight. | the last 15 % of the way, 2 to 4 % too large, then rest |
| 1259 | Wipe it in | `#wipe` | A fade says “loading”. An edge that travels says “look here”. | `clip-path: inset()` from one side, 450 ms |
| 1260 | One star per screen | `#star` | When three things shout, none is heard. | one strong colour, one large thing; the rest in grey and regular |
| 1261 | Boring is good | `#boring` | For a number of tickets, use the control everyone knows. | `<input type="number">` or minus and plus, never a dial |
| 1262 | Big and close | `#close` | A target is quicker when it is larger and nearer (Fitts’s law). | at least 44 px high, next to what it belongs to |
| 1263 | Fewer options | `#fewer` | Each choice costs time (Hick’s law). Show three, keep the rest one step away. | three choices, then "More" |
| 1264 | Under 400 ms | `#fast` | Below that the person and the machine keep pace (Doherty threshold). | answer at once with a pressed state; show the wait only after 300 ms |
| 1265 | Pulse to confirm | `#pulse` | One ring from the button: it was heard. | one ring, .6 s, once; with text for screen readers |
| 1266 | Stage the focus | `#focus` | Do not make one thing louder. Make the others quieter. | the others to 45 % opacity, not the one thing larger |
| 1267 | Curly quotes | `#quotes` | “ ” and ’ belong to text. Straight ones belong to code. Greek uses « ». | “ ” ’ and « »; straight ones only in code |
| 1268 | No orphans | `#orphans` | Never leave one word alone on the last line. CSS: text-wrap: balance or pretty. | `text-wrap: balance` for titles, `pretty` for text |
| 1269 | Two weights | `#weights` | Regular and bold are enough. The rest is size and space. | 400 and 700 of one family |
| 1270 | En dashes | `#dashes` | A range takes –, not a hyphen. | 9–17, 12–40: `&ndash;`, no spaces around it |
| 1271 | 16 px body | `#size` | Smaller text saves no space that anyone needs. | 16 px or more, line height about 1.5 |
| 1272 | Darker grey | `#grey` | Pale grey on pale grey is the first thing a tired eye loses. Aim for 4.5 to 1. | 4.5 to 1 for text, measured |
| 1273 | One type family | `#family` | One family, used well, looks more certain than three. | one family with sizes; a second one needs a job |
| 1274 | Left-aligned text | `#left` | The eye goes back to the same edge. Centre a title, not a paragraph. | left for text, centred only for a few short lines |
| 1275 | Units together | `#units` | A number and its unit never part. Use a no-break space. | `&nbsp;` between number and unit: 5 l |
| 1276 | Underlined links | `#links` | Colour alone does not say “press me” to everyone. | `text-underline-offset: .15em`; colour as a second sign |

**These are defaults, not laws.** Two weights and one family are a good start, not a reason to undo a brand that already has more. "Rubber band past the edge" and "reveal with masks" from the same lists are #1204 and #1194.

## One poster, twenty styles

The same café, the same cup and the same three facts, so only the style changes. Use it to let a user choose a direction by pointing.

| # | Style | Address | Good for | What makes it | Mind | Colours |
|---|---|---|---|---|---|---|
| 1277 | Minimalism | `#minimalism` | A brand that is sure of itself | One small object, one line of text, most of the sheet left empty. | Nothing left to remove, and the empty side is on purpose. | `#ffffff` `#111111` |
| 1278 | Maximalism | `#maximalism` | Parties, fashion, food with a loud voice | Pattern on pattern, type over type, every corner filled. One colour family ties it. | One thing must still be the largest, or it is only noise. | `#ff3d6e` `#ffc400` `#0b6e4f` `#3d1a78` |
| 1279 | Futuristic | `#futuristic` | Tech, mobility, science events | Thin lines, wide letters, cool light on dark. The object as a scan. | Give numbers a meaning. Fake data looks fake. | `#071420` `#7fe3ff` `#e8fbff` |
| 1280 | Vector art | `#vector` | Guides, apps, travel | Flat shapes, clean curves, four to six colours, one light side and one dark side. | Keep one corner radius and one light direction. | `#ffb35c` `#ef5d4a` `#234e6f` `#fff2dc` |
| 1281 | Collage art | `#collage` | Culture, music, magazines | Torn paper, a dotted photo, tape. Pieces overlap and cast small shadows. | Use your own pictures. Cut edges must look cut. | `#e9dfc9` `#d8402b` `#2a5fa8` `#1b1b1b` |
| 1282 | Retro | `#retro` | Coffee, records, summer | Warm browns and orange, thick bands that bend, soft heavy letters. | Pick one decade and stay in it. | `#f6e3b8` `#e2711d` `#a63c06` `#4a2410` |
| 1283 | Cyberpunk | `#cyberpunk` | Games, night events | Black, two neon colours, cuts through the letters, warning marks. | Glow only on the edges. The text itself stays solid. | `#0a0612` `#ff2a8a` `#19f0e0` `#f8f400` |
| 1284 | Pop art | `#popart` | Snacks, sales, comics | Printed dots, black outlines, flat primary colours, the thing repeated. | Dots carry the shade. Do not add gradients. | `#ffde00` `#e4002b` `#00a3e0` `#ffffff` |
| 1285 | Glassmorphism | `#glass` | Apps, calm tech | A pane of milk glass over strong colour. A bright top edge, a soft shadow. | Without colour behind it there is no glass. Check the text over the lightest spot. | `#3b1d8f` `#ff7ab8` `#5be0ff` `#ffffff` |
| 1286 | Clay style | `#clay` | Children, friendly tools | Fat round forms, matte surface, one soft light, a coloured shadow. | No sharp corner anywhere, not even in the type. | `#ffd3c2` `#ff8a70` `#7a4bd1` `#fff3ea` |
| 1287 | Pixel art | `#pixel` | Games, clubs, stickers | A small grid, few colours, every square placed. Enlarged without smoothing. | One pixel size for the whole sheet. | `#1a1c2c` `#f4f4f4` `#ef7d57` `#ffcd75` |
| 1288 | Editorial | `#editorial` | Magazines, wine, architecture | A strong serif, columns, a picture that owns the page, small notes in the margin. | The grid is felt, not drawn. Leave one column empty. | `#f3eee6` `#1d1a17` `#8a2b1d` |
| 1289 | Y2K | `#y2k` | Fashion, pop, party | Chrome letters, bubbles, ice blue and pink, stars that flash. | The shine needs a dark line in the middle of the letter. | `#bfe3ff` `#ff9fe0` `#7a8cff` `#ffffff` |
| 1290 | Swiss design | `#swiss` | Information, institutions, transport | A grid, one sans serif, left edges that agree, one strong colour. | Size and place do the work. No ornament at all. | `#e30613` `#ffffff` `#111111` |
| 1291 | Surreal design | `#surreal` | Theatre, perfume, albums | Ordinary things at the wrong size in the wrong place, painted as if true. | One impossible thing. Everything else obeys. | `#f3c9a5` `#2c6e7f` `#f7f1df` `#1c2d3a` |
| 1292 | Bohemian | `#bohemian` | Handmade, wellness, travel | Earth colours, a half sun, leaves by hand, shapes that are not quite even. | Let edges wobble. Perfect circles break it. | `#f1e2cf` `#c8643c` `#7d8a5c` `#5a3327` |
| 1293 | Victorian style | `#victorian` | Spirits, barbers, circus | A frame inside a frame, many faces of type, all centred, fine engraved lines. | Change the letter on every line, keep one ink. | `#efe2c4` `#2a1a12` `#8c1c13` |
| 1294 | Graffiti | `#graffiti` | Street food, skate, youth | Letters like bodies: fat, leaning, outlined twice, with drips and spray mist. | Write it on a wall, not on white. | `#9a5b46` `#ffe500` `#ff3d8b` `#00d0ff` |
| 1295 | Aurora | `#aurora` | Music, sleep, new tech | Curtains of light that melt into each other over a dark sky. Very little type. | Three neighbours on the colour wheel, not the whole wheel. | `#04121f` `#19d3a2` `#3f7bff` `#b06bff` |
| 1296 | Handwritten | `#handwritten` | Menus, invitations, small makers | One pen, real pressure, lines that miss their ends. Corrections may stay. | Use it for a few words. Long text goes to a printed face. | `#fbf8f0` `#20344f` `#d9482b` |

A poster can shout, a page has to be used: take the colours, the type and one device from the style, and keep forms, prices and menus calm.
The recipes for whole interfaces in such styles are in `references/design-terms/ui-styles.md`.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320 to 1920, mouse, keyboard, reduced motion. Text in the posters is drawn, so each poster also has a name for screen readers.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
