# Effects catalogue XXXVIII (#1065–#1086): seven card effects and fifteen design styles

Seven things a card can do when you point at it, and fifteen styles with their recipe and one finished first screen each.
**Where the ideas come from:** a list the user gave on 2026-12-26: a sentence or two per card effect, only the names of the
styles. Everything here is our own code, wording and drawing; the companies in the demos do not exist.

**Ready code, open and copy** (one file each, no library, no network):

| Set | Demo |
|---|---|
| Cards #1065–#1071 | `references/design-terms/demos/cards-seven.html` |
| Styles #1072–#1086 | `references/design-terms/demos/styles-fifteen.html` (its fonts: `OFL-fonts.txt` beside it) |

# A. Seven card effects

| The card must… | Take |
|---|---|
| show what the product does, on a photo of where it is used | 1065 UI overlay |
| stay quiet and still have a picture | 1066 image reveal |
| look made for this brand, with almost no code | 1067 shape change |
| hold a quote, a short biography or one loud sentence | 1068 text reveal |
| give a cut-out product a stage | 1069 background change |
| feel well made without being noticed | 1070 micro interactions |
| choose what a large picture shows | 1071 linked preview |

**Rules for all seven**
- Hover is an extra. Name, price and what a click does are visible before it; nobody has to discover them.
- Three ways in, one class: the mouse enters, the keyboard focuses, a finger taps. On touch the first tap opens the effect and
  the second follows the link; or show the opened state from the start on phones.
- One effect per section, and only one card open at a time. Escape closes.
- In 0.45 to 0.9 s, out faster (0.25 to 0.5 s). Animate `transform`, `opacity`, `clip-path`; `filter` only on one picture at a time.
- Text that arrives on hover is real text in the page, so a screen reader has it all the time.
- Reduced motion: the same end state, at once.

### 1065. UI overlay
What: the photo goes soft and a small piece of interface stands on it: a chart, a checklist, a curve.
How: `filter: blur(9px) brightness(.86)` and `scale(1.07)` on the picture, so no clear edge shows at the border; the panel rises 26 px and grows from .95. Then its content plays: bars grow 35 ms apart, ticks draw one after the other, the line draws with `pathLength="1"`.
Rules: the panel says something true about this picture and has one message. Its text stays at 15 px or more: a shrunken screenshot is not interface. Keep the photo's mood; blur, do not black out.

### 1066. Image reveal
What: at rest the card is a number and a line of text. A photo opens in a circle from the point where the mouse came in, until it fills the card.
How: `clip-path: circle(0 at var(--x) var(--y))` to `circle(150% at …)`, 0.95 s. Set `--x` and `--y` on enter **and** on leave, so it closes where you left. The picture settles from 1.18 to 1 meanwhile. Keyboard: from the middle.
Rules: the number means something (kilometres, price, year), it is not 01, 02, 03. The words stay where they are and need contrast on both grounds: a gradient at the top and bottom of the photo.

### 1067. Shape change
What: the card loses a corner, gets a notch at the side, or is cut like a ticket.
How: `clip-path: polygon()` with **the same number of points in both states**; at rest several points lie on top of each other (`100% 0, 100% 0`) and part on hover.
Rules: use the free place: the cut corner makes room for the "add" button. `clip-path` also cuts shadows and focus rings: put the shadow on the parent (`filter: drop-shadow`) and the ring inside (`outline-offset: -8px`). Keep 30 px between cut and text.

### 1068. Text reveal
What: a nearly empty card. The content comes when you ask: a quote line by line, a biography next to the person, or one sentence in giant letters running through the card.
How: each line sits in a box with `overflow: hidden` and rises from 105 %, 60 ms apart. The running sentence stands there twice and moves by `-50 %`, only while the card is open.
Rules: the closed card says what is inside ("What a parent says"), or it looks broken. No more than 40 words. Lines that are split by hand break on a phone: check the narrowest width, or split by measuring.

### 1069. Background change
What: the product stays, its ground changes: a moving pattern, a warm glow, or a shape that drops in behind it.
How: cut-out picture above a layer with `z-index: -1` in an isolated card. Pattern: a wide striped layer that moves by exactly one stripe. Glow: three radial gradients, from `scale(1.35)`. Shape: falls from -150 % with a small overshoot (`cubic-bezier(.3,1.45,.5,1)`).
Rules: name and price keep their contrast on both grounds, or get a small plate. A white product needs a tinted card at rest: ours was invisible at first. Moving stripes stop when the pointer leaves.

### 1070. Micro interactions
What: the layout moves by a few pixels and the small things in it do what they stand for: the sun rises, the needle turns, drops fall, the arrow gets longer.
How: card -4 px, text -10 px, icon `scale(1.14)` from its top left corner; the inner movement takes a little longer than the outer one.
Rules: the movement comes from the meaning of the icon. Everything the same bounce on every card is noise. Nothing changes size in the layout, so the neighbours stand still.

### 1071. Linked preview
What: the card itself hardly moves. On the other side of the page the matching picture comes in.
How: the new picture opens with `clip-path` from the side you are going to (down the list: from below) while the old one moves 14 % away. Wait 70 ms before changing, so a fast mouse does not start five films. Load all pictures beforehand.
Rules: the chosen card stays marked (`aria-pressed`) after the mouse has left; the preview never becomes empty. On a phone the picture stands above the list and sticks. Related: #175 (picture at the cursor).

# B. Fifteen design styles

Which style fits a brand is decided in `references/site-style-director/styles.md`; here is how to build it well.
**The common mistake is the costume:** the surface of a style laid over a normal page. Each entry therefore starts with the
one idea that carries the style. One style per site, one signature movement, body text always calm and at 4.5 : 1.

| Style | Fits | Stay away when |
|---|---|---|
| 1072 Constructivism | schools, unions, theatre, print, sport events | the brand is soft or private |
| 1073 Wabi-sabi | ceramics, tea, small hotels, slow craft | much has to be compared |
| 1074 Acid graphics | clubs, music, streetwear | anyone has to read for longer than ten seconds |
| 1075 Surrealism | hotels, perfume, culture, campaigns | the picture must prove what is sold |
| 1076 Psychedelic | concerts, records, drinks | health, money, dense information |
| 1077 Luxury typography | fashion, jewellery, one expensive product | many products, small budget for words |
| 1078 Memphis | furniture, toys, ice cream, design events | seriousness is part of the offer |
| 1079 Victorian | tins, spirits, barbers, books | the history would be invented |
| 1080 Cybercore | repair, hardware, sound, technical fashion | visitors are not at home with technology |
| 1081 Grunge | bands, skate, flea markets, zines | trust and tidiness sell |
| 1082 Bohemian | textiles, guest houses, festivals by day | the pattern has no origin you can name |
| 1083 Synthwave | radio, arcades, night events | it only means "technology" |
| 1084 Swiss design | transport, museums, public service, reports | there is no clear information to order |
| 1085 Maximalism | wallpaper, fashion, restaurants | visitors come to finish a task quickly |
| 1086 Ethereal | meditation, skin care, choral music | the message is urgent |

### 1072. Constructivism
Idea: a poster that calls. Everything obeys one diagonal.
Build: rotate one group (-17°) and put all lines of the headline in it; no second angle. Red `#d3221b`, black, unbleached paper. Bold condensed capitals, sizes 1 : 2 : 5. Circle, wedge, bars; the picture is built from them (here a welding torch).
Rules: the diagonal is for the headline, body text and button stay level. The words are the offer, not a slogan. Leave out the political signs of the time.

### 1073. Wabi-sabi
Idea: worn, uneven and unfinished things are complete.
Build: one object, off centre, much empty wall. Texture from `feTurbulence` with `feDiffuseLighting`: a real surface, not grain on top. Three mineral tones that belong to one stone. A book face at a normal size. The mended crack is the only bright line.
Rules: uneven by decision: one side of the bowl is lower. No movement. Not "Japanese" signs as decoration.

### 1074. Acid graphics
Idea: liquid metal and one poisonous colour.
Build: chrome from a small shader: metaballs, a normal from the field, bands from the reflected direction. Black, `#c8ff00`, and what `mix-blend-mode: difference` makes of it. A heavy face stretched 1.7 times (4 times on a phone), technical small print, one four-pointed star.
Rules: only the name may lie in the chrome; date and place get a black plate. The ground colour is there without WebGL too.

### 1075. Surrealism
Idea: one impossible thing in an otherwise believable picture.
Build: a real place, one light direction, correct shadows; then change scale, place or material of one to three things (a door in the dunes with the sea behind it, an egg as the sun). The impossible thing can be used: the door opens and closes.
Rules: the joke belongs to the offer (a hotel, breakfast). Everything else on the page is ordinary. A quiet face.

### 1076. Psychedelic
Idea: letters fill the space until there is none left, and the outline goes on.
Build: draw each line column by column into a curved band (`drawImage` with 1 px strips), then measure the distance of every pixel to the letters once; a shader turns distance into rings of four colours that travel slowly outwards.
Rules: neighbouring colours of the same brightness only in the rings, never for words. Slow (about one ring in three seconds), no flashing, and a visible button that stops it. The name also stands in the page as text.

### 1077. Luxury typography
Idea: one word, drawn with great care, and nothing that competes.
Build: the name across the full width (here 30.6 % of the width per em) in a high-contrast face, cut off by nothing; two short texts in the upper corners. One pale colour and one near-black. The letters rise once, 90 ms apart.
Rules: thin strokes need size: this face not under 28 px. Small text in a sturdy sans. State facts (weight, flock, number of pieces), not "exquisite". Not black with gold.

### 1078. Memphis
Idea: things that do not match, put together on purpose.
Build: flat colour, black outline of 5 px, hard shadow, one squiggle pattern, one stripe pattern, one dot pattern. Large solids at the edge, headline in a wide grotesk. Shapes follow the mouse by 8 to 44 px, each in its own direction.
Rules: at most five shapes and three patterns, and a calm field for the text. Only the button looks pressable: same outline, but with a shadow that gives way.

### 1079. Victorian
Idea: a label. Everything is in one frame, on the axis, each line in another face.
Build: three nested rules, one corner drawn once and mirrored three times, a ribbon, an engraving made only of lines. Four faces, one role each; sizes in `cqh`, so the label always fits its height. One deep colour, one red, one paper.
Rules: no invented year, medal or royal warrant. Ornament stops where the text begins.

### 1080. Cybercore
Idea: the machine shows its inside: cold light, wires, clear plastic.
Build: pale silver to steel, one electric blue. A tube drawn as a net on canvas: sort the faces by depth and fill them, so the back does not shine through. Plates with cut corners, thin technical face, real readings.
Rules: every number is one the customer cares about. Light, not black with neon: that is cyberpunk. Thin type from 18 px up.

### 1081. Grunge
Idea: made by hand, copied too often, stuck up in the rain.
Build: torn paper with `feDisplacementMap` at the edge, letters eaten by two thresholds of noise (large holes, fine grain), tape with `mix-blend-mode: multiply`, handwriting for one note. Mud yellow, black, copy white.
Rules: never put the filter on a button or on body text: our first button could not be read. The holes stay out of the strokes that tell letters apart.

### 1082. Bohemian
Idea: one textile, made by somebody.
Build: the pattern is made of bands (triangles, diamonds, zigzag, an eye in the middle), each a small function, under a fine weave line. Clay red, ochre, indigo, sage, wool. It hangs from a pole and moves by 0.7°.
Rules: say who makes it and where; do not mix signs of several peoples into a "tribal" look. One piece large instead of a border around everything.

### 1083. Synthwave
Idea: driving into a sunset that a computer drew in 1984.
Build: sun with slits (`mask` with hard stops), floor: a tile grid under `rotateX(72deg)` that moves by exactly one tile, two mountain lines, chrome letters as a gradient with a hard horizon in the middle.
Rules: the horizon of floor, mountains and chrome lies at a plausible height together. Small print on the dark floor with a dark plate. The grid stops with the stop button. Related: #629 for the older future.

### 1084. Swiss design
Idea: information is the picture.
Build: twelve columns, everything flush left, two sizes and nothing between them. The number that matters is taller than the screen and runs out of it. One colour over the whole surface, a table with rules of 2 px and `tabular-nums`.
Rules: no ornament, no icon, no centre axis. If the number says nothing, the style is empty. Related: #353, #630.

### 1085. Maximalism
Idea: a lot, from very little: many patterns, six colours.
Build: SVG patterns that share one palette and one black outline: flowers, leopard, stripes, checks, scallops. Large, middle and small pattern next to each other, never two of the same size. In the middle a framed quiet field.
Rules: the words stand on the quiet field only. One button. Patterns are drawn in code: sharp at every size and a few kilobytes.

### 1086. Ethereal
Idea: light through thin cloth.
Build: folded veils in a shader: five soft lines with a sharp inner edge, added to a pale ground, one move in about forty seconds. Peach, mist blue, warm white; dark slate for the words. A light but not thin face.
Rules: pale ground, dark text: the picture whispers, the words must not. No violet, no sparkles. Lighter behind the text than elsewhere.

## Tested

Edge on Windows, AMD Radeon 780M: 58 to 60 pictures a second in the moving styles. Mouse, keyboard, touch (emulated phone),
Escape, stop button and reduced motion were tried; words on pictures were measured against the worst pixel behind them.
Untested: Safari, Firefox, real phones, screen readers.
