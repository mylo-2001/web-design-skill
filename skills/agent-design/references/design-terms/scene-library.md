# Scene library: ideas by trade (SL001–SL300)

Three hundred scenes for first screens, sections, footers, loaders and dashboards, grouped by trade. Written on 2026-12-17
after looking through a large public gallery of web designs. Each distinct idea is written once, in our words, as a general
pattern; names, texts, images and prompts of the gallery are not here.

**Status: ideas, UNTESTED**, except where a ready file is named. Take the idea, then build it with the recipe the key
points to, test it and only then call it done.

**How to choose:** go to the trade, read ten lines, pick the one that shows **this client's real thing**. One scene per page.
If the idea would fit a competitor just as well, take another. When a pattern is wanted with rules and values, search the
catalogues by name first.

## Build keys

| Key | Means | Cheapest way | Reduced motion |
|---|---|---|---|
| **L** | layers at different depth | 2 to 4 cut-outs, `translate3d` from one number | still picture |
| **M** | mask or opening | `clip-path` or `mask`, one progress number | the end state |
| **P** | pinned scroll | sticky stage in a 200–300vh section | sections one after the other |
| **F** | film frames | 40–120 stills on a canvas, or a short scrubbed video | first or best frame |
| **G** | glide between states | FLIP, 300–600 ms | instant change |
| **S** | spring or physics | exact spring, small number of bodies | at rest |
| **C** | canvas or shader | canvas 2D first, WebGL if it must | one drawn frame |
| **3** | real 3D model | `react-three-fiber`, GLB under 2 MB | a rendered still |
| **V** | drawn vector | SVG paths, `stroke-dashoffset` | finished drawing |
| **H** | plain HTML and CSS | hover, transition, grid | no movement |

## Contents
1 Fashion · 2 Shoes, glasses, accessories · 3 Food and cooking · 4 Drinks · 5 Sweets, bakery, honey · 6 Beauty and scent ·
7 Homes, hotels, building · 8 Furniture, light, objects · 9 Travel and nature · 10 Cars, bikes, flight · 11 Technology and AI ·
12 Money and trade · 13 Health and science · 14 Art, studio, portfolio · 15 Music, film, events, sport · 16 Children, pets, play ·
17 Flowers, gifts, weddings · 18 Books, learning, history · 19 Footers · 20 Loaders and 404 · 21 Menus and small parts ·
22 Backgrounds · 23 Dashboards and apps

## 1 Fashion
| SL | Scene | Key |
|---|---|---|
| 001 | Looks on a turning ring, pieces sold beside it. **Ready:** `references/product-stages/demos/outfit-ring.html` | L S |
| 002 | Clothes rail, the chosen hanger turns to the front. **Ready:** `references/product-stages/demos/rail-and-builder.html` | H |
| 003 | Garment dragged from the rail onto the person, who then wears it | G |
| 004 | Tops and bottoms as two strips, the body in the middle changes with each | G |
| 005 | Shirts circle a person; the one that stops in front is on them | L S |
| 006 | Mirror: the reflection wears the next outfit, the person does not | M |
| 007 | The same couple in the same place, dressed for the next season | G |
| 008 | Tall columns, one per hoodie colour; the chosen one floods the page | M |
| 009 | Jacket in the middle of a row is lit and has the basket button; the rest wait in shade | H |
| 010 | Figure turns front, side, back while the names of the pieces run behind | F |
| 011 | Whole page takes the colour of the outfit; a receipt prints at the side | G |
| 012 | Zip runs down the screen and the two halves open on the collection | M |
| 013 | Pointer leaves a trail of ink that shows the second outfit underneath | M C |
| 014 | Portrait cut into tall strips; each strip changes look a little later | M |
| 015 | Person in front of a huge word; the word is behind the shoulders, not the face | L |
| 016 | Men in a row, all in one colour; the colour changes along the row | G |
| 017 | Tiny shirts on a washing line become the category menu | H S |
| 018 | Runway queue: the front model leaves, the next one steps up | G |
| 019 | Photo that bends like fabric while it is dragged | C |
| 020 | Lookbook with numbered pins, 01 of 12, names behind the figure | L |

## 2 Shoes, glasses, accessories
| SL | Scene | Key |
|---|---|---|
| 021 | Colour dial under the shoe; the page takes the chosen colour | H G |
| 022 | Shoe opens into sole, foam, upper with one line of text each | F P |
| 023 | Wall of shoes; one leaves the shelf and becomes the product page | G |
| 024 | Ball drops on the floor and the bounce throws the shoe into view | S |
| 025 | Glass panels with size and price stand in front of a photo of the shop | L |
| 026 | Glasses turn slowly; the lens shows the place in its tint | 3 M |
| 027 | All glasses as a globe, then a flat grid, then one large | G |
| 028 | Goggles: five lenses as swatches, the landscape changes tint | G |
| 029 | Backpack from three sides; parts come off with a line to their name | F V |
| 030 | Ring box opens, the ring flies to a hand | F G |
| 031 | One line of light cuts a stone open; inside is the finished ring | M |
| 032 | Charms hang from a chain and swing; a press hooks one more on | S |
| 033 | Watch or crank mechanism from very near, turning with the scroll | 3 F |
| 034 | Gloves in a vending machine: choose, an arm brings it to the tray | G |
| 035 | Totem: objects on top of each other, each slice changes alone | M |

## 3 Food and cooking
| SL | Scene | Key |
|---|---|---|
| 036 | Build your own bowl. **Ready:** `references/product-stages/demos/rail-and-builder.html` | V |
| 037 | Plate taken apart: every ingredient floats with its name, then it is served | F P |
| 038 | Burger opens in layers; the sauce wipes to the next section | F M |
| 039 | Pancakes pile up as the order grows, the price climbs with them | S |
| 040 | Pour and stir: the scroll fills the bowl | F P |
| 041 | Tools and ingredients circle the cook; a press sends one to the order | S G |
| 042 | Plates hang on the kitchen wall and are the menu | H |
| 043 | Food on a table at the front, the huge word slides behind it | L |
| 044 | Hills of the land become the dish that grows there | G |
| 045 | Fruit frozen inside a glass block, the word bends behind it | L C |
| 046 | Counter seen from the cook's side: seats are the booking | V |
| 047 | Chilli, lemon, herb: the product stands between two lines of words and each ingredient crosses them | L |
| 048 | Spice thread breaks into grains that draw the next word | C |
| 049 | Lunch box with compartments, each a choice with calories that are really measured | V |
| 050 | Net or rope bags of kitchen goods hang against the sky | S |
| 051 | Tin opens, its lid is the flavour picker | F H |
| 052 | Queue of plates on a belt, the one in the middle is today's dish | H |

## 4 Drinks
| SL | Scene | Key |
|---|---|---|
| 053 | One colour, one word, one bottle. **Ready:** `references/product-stages/demos/colour-flood.html` | M L |
| 054 | Glass split in two flavours, a drag moves the border | M |
| 055 | Text set on the curve of the bottle turns with it | V 3 |
| 056 | Ice and bubbles rise when the sugar-free version is chosen | C |
| 057 | Two fridge doors open, the drinks are the links | H |
| 058 | Carton tumbles once, its colour and the page change while its back is seen | 3 |
| 059 | Row of bottles; the camera goes near one and the others blur | L |
| 060 | Tea bowl seen from above, the sun is mirrored in it and moves with the hour | L |
| 061 | Arc of packs, the next number stands as an outline | H G |
| 062 | Coffee: plant, drum, cup in three chapters (#691) | P |
| 063 | Vineyard model with its rows; choose a slope and its bottle rises | 3 V |

## 5 Sweets, bakery, honey
| SL | Scene | Key |
|---|---|---|
| 064 | Bean cracks and milk pours through | F |
| 065 | Wrapper slides off, the lid lifts, the pieces are the menu | F G |
| 066 | Honey runs from the top edge and the drop lands in the jar | V S |
| 067 | Honeycomb breaks, the cells are the products | M S |
| 068 | Doughnut stands before a strip of short films | L |
| 069 | Biscuit crumbs fall when a logo made of dough is bitten | S C |
| 070 | Gingham table, the polaroids are pinned and slightly turned | H |
| 071 | Cake on a turntable; a cut slice shows the layers with names | F |
| 072 | Cream falls on a surface and settles into the product's name | F |
| 073 | Awning over the door of the page (#686) | H |

## 6 Beauty and scent
| SL | Scene | Key |
|---|---|---|
| 074 | Liquid in a lab glass becomes the perfume bottle | F G |
| 075 | Bottles in a line, sharp in the middle, the outer ones only colour | L |
| 076 | Petals fall and clear the text under them | S |
| 077 | Round lens over a face shows the skin from near | M |
| 078 | A drop on skin; the circle that spreads opens the product | M |
| 079 | Soap on a wet stone, rain runs down the glass in front | C |
| 080 | Ring of soap film holds the headline | C |
| 081 | Row of people of all ages, the light moves along them | H |
| 082 | Candle lights by itself and the page gets its warmth | L |
| 083 | Shelf of candles; the chosen one lifts and the smoke writes its scent | S V |
| 084 | Curved gallery of hands, each with one nail colour | H |

## 7 Homes, hotels, building
| SL | Scene | Key |
|---|---|---|
| 085 | House through the day. **Ready:** #701 in `references/design-terms/demos/effects-xvi.html` | V |
| 086 | Walk in through a round window. **Ready:** #703, same file | M P |
| 087 | Village street: each house carries a pin with its price | L |
| 088 | Cabin: the walk through the rooms moves a dot on the small plan | F P |
| 089 | Facade of rooms, each window is a room type; press to go in | M G |
| 090 | Gate covered in ivy opens to the garden | M |
| 091 | Floor plan from above, rooms fill with furniture as you scroll | V P |
| 092 | Tower built floor by floor; each floor is a service | S P |
| 093 | Letters made of the client's material: brick, wood, stone | 3 F |
| 094 | Crane lifts the next project box into place | S |
| 095 | Tall slices of one building; the open slice tells its story | M |
| 096 | Wireframe building fills with walls, then light | G 3 |
| 097 | Wall of lit and dark windows as a list of free flats | H |
| 098 | A corridor of rugs that unroll toward you | P |
| 099 | Bridge that closes the gap between two sections | V P |
| 100 | Skyline drawn by the bars of a chart, then back to the city | G |
| 101 | City block from above with light running on its streets | V |
| 102 | Cooling or heat drawn as a line through the rooms of one photo | V L |
| 103 | Walls slide away like a doll's house | 3 F |

## 8 Furniture, light, objects
| SL | Scene | Key |
|---|---|---|
| 104 | Lamps as line drawings; each press fills one with its photo and light | G V |
| 105 | Wall of lamps, all off; they light where the pointer goes | H |
| 106 | Vases on a shelf, drag one under the spot | S L |
| 107 | Kitchen tool laid out in all its parts on a table | F |
| 108 | Motorbike, chair or tool: pencil sketch, colour, product | G |
| 109 | Chair turns in an empty hall, the light comes from one door | 3 |
| 110 | Cupboard doors at the end of the page. **Ready:** #702 | H |
| 111 | Candle, cup, book on floating slabs at different heights | L |
| 112 | Small crew of workers repairs a giant product | F |
| 113 | Wood, cloth and metal samples in a fan; the product takes the touched one | G |
| 114 | Product carved from stone, the letters cut in its side | 3 |

## 9 Travel and nature
| SL | Scene | Key |
|---|---|---|
| 115 | City name stays, the city behind it changes | L G |
| 116 | Plane window: near it, then through it into the sky | M P |
| 117 | Train window with sea, field, snow | F L |
| 118 | Folded map opens, the places stand up | 3 P |
| 119 | Mountain: the tent lights up as night falls, then morning | G |
| 120 | Animals as silhouettes at dusk, the camp lamp shows them | M |
| 121 | Skyline table: choose the seat, get the boarding card | V G |
| 122 | Lift goes up, the height scale runs beside it | P |
| 123 | Train from above cuts the page in two | F |
| 124 | Cliff terrace, the sea moves under the text | F |
| 125 | Ice cave, the walls come closer as you scroll | P L |
| 126 | Old gate with fire bowls opens to the site | F M |
| 127 | Torn sky or paper shows the next place | M |
| 128 | Coast from above with lines to the bays | V |
| 129 | River mouth branches like a tree, each arm is a route | V |
| 130 | Island map with a dotted path and stops | V P |
| 131 | Tree ring of birds: choose a feather, meet the bird | G |
| 132 | Looking up between trees; a plane crosses the headline | L |
| 133 | Grass grows over the lower edge of the window | L |
| 134 | Small planet rolls under a walking person | 3 |
| 135 | Dunes at night with one lit card | L |
| 136 | Glass jar with a small forest, weather changes inside | 3 C |

## 10 Cars, bikes, flight
| SL | Scene | Key |
|---|---|---|
| 137 | Dark garage, the lights of each car turn on in turn | H |
| 138 | One light passes over the body and draws its outline, then the car is there | M |
| 139 | Car stays, the road and place run under it | L |
| 140 | From above, then a low side view in one move | F |
| 141 | Parts drawer: wheels, colour, seat change on the car in view | G 3 |
| 142 | Dial of speed moves with the scroll and the text lies on its arc | V P |
| 143 | Engine apart, each piece with its job | F |
| 144 | Driver card with the track drawn behind it | V |
| 145 | Helmet opens under the pointer and shows the face | M |
| 146 | Rocket starts, the numbers rise out of the smoke | F P |
| 147 | Turbine in front of a word that turns with it | F L |
| 148 | Folding bike closes in four steps beside its measures | F |
| 149 | Old car, the list of its years changes the photo on hover | H |
| 150 | Map of flights with callouts that follow the planes (real data only) | V |
| 151 | Tunnel, the bike comes out of the letter O | M L |

## 11 Technology and AI
| SL | Scene | Key |
|---|---|---|
| 152 | Many fibres of light run into one line and come out as the product | V C |
| 153 | Scanner line turns a page into its code | M |
| 154 | Blocks on an island, each block a part of the system with a label | V |
| 155 | City of blocks with light that carries a request from door to door | V |
| 156 | Robot head follows the pointer, only a few degrees | 3 |
| 157 | Face that changes its look as the text changes | F G |
| 158 | Face assembles from separate parts | G |
| 159 | Hand of points and hand of skin meet, one spark | C |
| 160 | Screens stand in a curve round a laptop | L |
| 161 | Octopus or many-armed figure, each arm holds one tool | 3 V |
| 162 | Old computer says the headline, letter by letter | H |
| 163 | Server opens like a drawer, rows light up | H |
| 164 | Two beams draw the frame of a window, then the window starts | V |
| 165 | Wire form becomes a solid head or machine | G 3 |
| 166 | Mark of the brand holds connected points on its orbits | V |
| 167 | Cubes in a desert form the letter of the product | 3 |
| 168 | Figure made of blocks is put together, then waves | 3 |
| 169 | Terminal that fills in a real form | H |
| 170 | Head of glass that warms where the pointer is | C |
| 171 | Three circles come together, the shared part is the offer | V |
| 172 | Robot works through a field; done rows become a chart | F G |
| 173 | Folder, letters and calls fall into one tray and come out in order | S G |

## 12 Money and trade
| SL | Scene | Key |
|---|---|---|
| 174 | Card falls over a landscape and becomes a door to it | 3 M |
| 175 | Coins slide on a path, each stop is a fee that is gone | V S |
| 176 | Globe half above the edge, three real numbers beside it | 3 C |
| 177 | Net of the world with the routes that exist | V |
| 178 | Trees as price plans: seedling, tree, forest | V |
| 179 | Price sheets lie in a fan, one comes up | G |
| 180 | Subscription cards fly in and add up to one sum | G |
| 181 | Containers stacked by crane, the truck leaves with the order | S F |
| 182 | Parcel seen through all the stations of its way | P V |
| 183 | Table of live rows with liquid shapes as their picture | H C |
| 184 | Conveyor with the stages of the work, one item goes through | V |

## 13 Health and science
| SL | Scene | Key |
|---|---|---|
| 185 | Strand of DNA near, each step opens one result | 3 |
| 186 | Branch becomes a tree, each flower one finding | V P |
| 187 | Points form a brain, then a heart, then people | C |
| 188 | Heart with words passing behind it | 3 L |
| 189 | Tooth from inside, then the finished one | F |
| 190 | New hand closes, the parts light where they work | F |
| 191 | Tablet or drop opens and shows what is inside | F |
| 192 | Breathing circle that sets the pace of the page | H |
| 193 | Sensor in moss or skin with one line to the number | V |
| 194 | Eye opens through a narrow slit that widens | M |

## 14 Art, studio, portfolio
| SL | Scene | Key |
|---|---|---|
| 195 | Strip of portraits; the chosen one widens to the full screen | G |
| 196 | Ring of cards that turns like a flip book | L 3 |
| 197 | Ribbon of projects winds through the room, a person stands before it | L 3 |
| 198 | Projects fall as boxes and pile up; pick one out | S |
| 199 | Sculpture turns with the scroll, the light stays | F |
| 200 | Photo built of horizontal slices that slide into line | M |
| 201 | Wall of small colours that turn over and become photos | H |
| 202 | Letters of the name push apart for the picture | G |
| 203 | Portrait of dots that answers the pointer | C |
| 204 | Cat, face or tool drawn with signs and scan lines | C |
| 205 | Cube, ball and cone carry the projects, each side one | 3 |
| 206 | Camera prints photos that fan out | F G |
| 207 | Long strip of film bends, its end curls | 3 |
| 208 | Gallery hall with a curved wall | 3 |
| 209 | Eyes of the portrait follow, very little | V |
| 210 | The word is torn and the work is in the gap | M |
| 211 | Prism: the beam splits into the brand's colours | C V |
| 212 | Metal hand holds one real flower | F |
| 213 | Pixels fall from the top edge and build the picture | C |
| 214 | Open windows of an old desktop, each a project | H S |
| 215 | Mural or type made of people seen from above | F |
| 216 | Fur, balloon or cloth letters that move when touched | 3 S |

## 15 Music, film, events, sport
| SL | Scene | Key |
|---|---|---|
| 217 | Shelf of records: choose a cover, the disc slides out | G |
| 218 | Shelf of tapes or books seen by their spines | H |
| 219 | Table of dates, hover shows the place | H |
| 220 | Halftone portraits, each city its own colour | C |
| 221 | Ring of portraits on strong yellow | H |
| 222 | Ticket is torn along its line and gives the code | M |
| 223 | Stage light finds the speaker, then the next | M |
| 224 | Comic page: the runner crosses the panels | P V |
| 225 | Pitch with moving depth, the ball leads to the next match | L P |
| 226 | Press-fast race with a gauge, one minute of play | S |
| 227 | Gym flown through in one take | F |
| 228 | Skier, surfer or climber stays, the slope moves | L |
| 229 | Night city with drones that write the date | C |
| 230 | Mask split in two halves, each side one evening | M |

## 16 Children, pets, play
| SL | Scene | Key |
|---|---|---|
| 231 | Toys in their own lit boxes, one steps forward | L |
| 232 | Toy changes colour, small copies stand at its feet | 3 G |
| 233 | New toy drops in and the others jump | S |
| 234 | Character chooser as in a game, with three true qualities | G |
| 235 | Fruit figures with faces, each a flavour | V |
| 236 | Balloon animal drifts through a soft tunnel | 3 |
| 237 | Sandbox or diorama that the pointer tips a little | 3 |
| 238 | Tiles with animals light up when touched | H |
| 239 | Mascot dances when the basket fills, once | F |
| 240 | Puppets or paper shapes behind a lit cloth | V L |
| 241 | Drawn path from lesson to lesson, the next stop shines | V |

## 17 Flowers, gifts, weddings
| SL | Scene | Key |
|---|---|---|
| 242 | A word becomes a garden. **Ready:** #708 | V |
| 243 | Flower opens from above and fills the page | F |
| 244 | Bouquet built stem by stem, the price with it | G |
| 245 | A code made of squares grows into a tree in blossom; it still scans | V C |
| 246 | Flowers frame the form, they open as fields are completed | V |
| 247 | Butterflies close their wings and are letters | V |
| 248 | Envelope and name being typed (#670) | V |
| 249 | Palm leaves part and the invitation is there | L |
| 250 | Ring of hands or ribbons that ties itself | V |

## 18 Books, learning, history
| SL | Scene | Key |
|---|---|---|
| 251 | Shelf: the middle book opens to its page | 3 G |
| 252 | Pages lift and fly as a ribbon | 3 |
| 253 | Case file opens, the notes are pinned | G |
| 254 | Corridor of paper, each sheet a chapter | P L |
| 255 | Family line down the page, houses and people grow older | V P |
| 256 | Old device, its screen shows the years | F |
| 257 | Star map, lines join the subjects | V C |
| 258 | Lamp on a desk lights the paragraph being read | M |

## 19 Footers
| SL | Scene | Key |
|---|---|---|
| 259 | The scene was under the page all the time; the last section lifts off it | H |
| 260 | Two hands come in from the sides and hold the word | L |
| 261 | Ink landscape with birds, the phone number in its sky | V |
| 262 | Carriage or train passes once on a bridge | V |
| 263 | Moon and dunes, the light follows the time of day at the office | L |
| 264 | Camp with a small fire that stays lit | F C |
| 265 | Huge word, the streets of the town are drawn in it | V |
| 266 | Goods of the shop stand on a shelf, each a link | H |

## 20 Loaders and 404
| SL | Scene | Key |
|---|---|---|
| 267 | Count with its step. **Ready:** #707 | H |
| 268 | Zip, shutter or lid opens by the real share that has loaded | M |
| 269 | Eye, lens or iris of thin lines opens | V |
| 270 | Small character works while you wait, and stops when it is ready | F |
| 271 | The product fills like a glass | M |
| 272 | 404: bridge with a gap | V |
| 273 | 404: the fox, sheep or parcel that lost its way | F |
| 274 | 404: a beam from above takes the zero away | V |
| 275 | 404: empty shelf with "look next to it" links | H |

## 21 Menus and small parts
| SL | Scene | Key |
|---|---|---|
| 276 | Street signs as the menu | H |
| 277 | One letter or object for each page, in the same place | G |
| 278 | Billboard whose plates turn over between pages | H |
| 279 | Planets: the edge shows the next one | H G |
| 280 | Wide word with a small photo inside, as a pill | H |
| 281 | Ruler under a row of colours, drag to move | S |
| 282 | Handle on each panel, pull it open | M S |
| 283 | Light that runs round the edge of the search field | H |
| 284 | Sign-up with one scene per answer | G |
| 285 | Basket that is drawn as the real bag and gets fuller | V |

## 22 Backgrounds
| SL | Scene | Key |
|---|---|---|
| 286 | Folded silk with one moving light | C |
| 287 | Star field on long rails | C |
| 288 | Curve of the earth with the line of morning | C |
| 289 | Field of thin pins that lean in the wind | C |
| 290 | Glass ball with two orbits | 3 |
| 291 | Fine lines that make way for the pointer | C V |
| 292 | Nebula with slow words between | C |
| 293 | Hill of grass, the sky is the space for the text | L |
| 294 | Liquid with a pane of another time of day | M C |

## 23 Dashboards and apps
| SL | Scene | Key |
|---|---|---|
| 295 | The thing itself in the middle, its numbers around it on lines (**app UI**) | V |
| 296 | Use of energy drawn on the photo or plan of the rooms (**app UI**) | L |
| 297 | Terrain of the fields with state by colour and label (**app UI**) | 3 V |
| 298 | Weather: the sky of the card is the sky outside | C |
| 299 | Book or course progress as its cover filling with colour | M |
| 300 | Three phone screens side by side show one task from start to end | H |

## Before you build one

- [ ] It shows something true about this client; nothing is invented to fit the scene.
- [ ] The headline, the price or phone and the main button are there before the movement starts.
- [ ] Own or licensed pictures. A scene seen elsewhere is not rebuilt with the same objects, colours and words.
- [ ] Phone version decided first: what stays, what becomes a still.
- [ ] One heavy key per page (F, C or 3).
