# Film techniques for the web and for video

All the usual techniques of film and music video, each with what it is, what it becomes on a page, and how. Two uses:

1. **A page**: take the ones marked **★**. They work with layers, masks and scroll, and they solve a real problem.
2. **A film or an AI video shot** for the page: use the name and the plain description in the brief.

Written on 2026-12-17 in our own words after going through a public library of film techniques: the text of every technique
was read, most pages were also seen. No clip, picture or text was taken; footage in such libraries belongs to its makers,
so never use it on a site.

Built and tested here: match through an opening, miniature, focus change, frame change, kaleidoscope
(`references/design-terms/demos/effects-xvi.html`). Everything else is **UNTESTED**.

## Three rules

- **One technique per page or shot.** Say its purpose in one sentence ("the eye should go to the key"). No sentence, no effect.
- **The camera is one number.** Scroll, time or a button sets it; everything in the scene follows it.
- **Comfort:** spin, fast zoom, shake and tilt make some people ill, flashes can harm. Offer stillness
  (`prefers-reduced-motion`), never flash more than three times a second, never move a whole page that is being read.

## 1 Camera moves

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Dolly in or out** (also crash, endless, steady, crane) | the camera travels, so near things grow faster than far ones | 3 to 5 layers scaled at different rates from one number | into a place or a detail |
| ★ | **Dolly zoom** | travel one way, zoom the other: the subject stays, the place stretches | subject fixed, background 1 → 1.35 | one surprise |
| | **Double dolly** | camera and person ride on the same cart: they float | subject fixed, place slides past | dream, night |
| ★ | **Tracking** (toward, away, beside) | the camera follows someone | sticky subject, long background moves sideways | route, process |
| ★ | **Trucking** | sideways travel along a line | horizontal track in a pinned section | shelf, street, timeline |
| ★ | **Pedestal** | straight up or down | vertical strip with floors or levels | building, depth, layers |
| | **Pan** and yo-yo pan | turn on the spot, left or right, maybe back | wide picture moved in a window | place, view |
| ★ | **Whip pan** | a pan so fast it is only streaks | 260 ms with sideways blur, then rest | next project |
| | **Tilt** and whip tilt | turn up or down on the spot | tall picture moved in a window | tower, tree |
| ★ | **Arc** (spin, around X, around Y) | the camera circles the subject | 24 to 36 stills or a 3D model | product from all sides |
| ★ | **Turntable** (locked, camera still) | the thing or the table turns | same, constant speed, drag takes over | shoes, food, ceramics |
| | **Camera roll** and whip roll | turn around the line of sight | `rotate` on the stage, a few degrees | music, sport. Sparing |
| ★ | **Zoom** (in, out, crash, slow, very deep, endless, yo-yo) | the lens pulls near without travelling | `scale` from a chosen origin; endless = pictures nested in each other | detail, map, scale |
| | **Bolt** | robot arm, very fast and exact | 3D camera path with hard stops | product film |
| | **Flying drone, first person** | fast flight through a place | filmed take, scrubbed or played | hall, gym, estate |
| | **Aerial** | wide view from the air | photo with slow scale | area, site |
| | **Hand-held** | the small unrest of a hand | 1 to 2 px noise; on pages almost never | report, raw |
| | **Camera on the body** (front, back) | the person stays still in the frame, the world shakes | subject fixed, place moves with noise | dizziness |
| | **Camera on an object** | the camera is fixed to a car, door, suitcase | object fixed at the edge, road moves | transport, tools |
| ★ | **Locked on** (also as a lit box) | one part of the subject stays at the same point of the frame | align all pictures on one point, change the rest | hands, logo, product in many places |
| | **Wandering** | the camera looks about by itself | slow free path, no goal | mood |

## 2 Angle and frame

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **From above** (bird, near, belt, following) | straight down | flat arrangement on a surface, parts are links | table, plan, food |
| | **High angle** | looking down at an angle | photo choice | small, calm, overview |
| | **Low angle**, from inside a boot | looking up | photo choice | strength, buildings |
| | **Worm's view** | straight up from the ground | round opening with sky, text in it | trees, courtyards |
| | **Ground level**, water level | the camera lies on the floor | low horizon, big near things | roads, sport, pools |
| | **Tilted horizon** | the frame leans | 3 to 6° on one picture, not on text | unrest, games |
| ★ | **Near and very near** | only a part is seen | full-width detail before the whole | material, craft |
| | **Wide and very wide** | small person, large place | one line of text in the free space | scale, quiet |
| | **Two people**, over the shoulder, profile, central | who is seen and from where | photo choice | talks, team |
| ★ | **Staged picture** | everything placed like a painting, camera still | full-screen photo, points to press | shop window, set |
| ★ | **Frame changes its shape** | narrow strip to full picture, or tall to wide | `clip-path: inset()` (#709) | chapter, memory |
| ★ | **Split screen**, divided frame | two or more pictures at once | grid, same moment or same movement | compare, day in parallel |
| ★ | **Matched split** | two halves make one thing | two photos aligned on one line | then and now, two people |
| | **Cut-ins** | small pictures laid on the main one | cards over the film | details |
| ★ | **Picture in a screen** (also full frame) | the scene is on a phone or old set | product picture with a real film in the screen; zoom into it | app, archive |
| | **Vignette** | dark edges | radial gradient under 20 % | calm, portrait |
| | **Looking in secretly** | through a door, leaves, a gap | near blurred layer with an opening | preview. Never spy on people |

## 3 Lens and focus

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Shallow focus** (blurred lights, focus shift) | only one depth is sharp | two layers, blur changes place (#706) | two facts |
| | **Split lens** | near and far are both sharp, with a soft seam | two photos joined with a soft mask | link between two people |
| ★ | **Miniature look** | blur above and below | masked `backdrop-filter` (#705) | city, site, event |
| | **Fisheye**, extreme wide, no-distortion wide | strong curve, or very wide and straight | shader or photo choice | sport, small rooms |
| | **Probe lens** | between tiny things, all sharp | filmed macro, scrubbed | food, machines |
| ★ | **Magnifier** | a round lens shows detail | mask with a scaled copy that follows the pointer; also by buttons | fabric, map, print |
| | **Focus drift** | sharpness comes and goes | 1 short blur at a cut | memory |
| | **All around** (360°), small planet | the whole room in one picture | viewer with drag; planet as a picture | tour |
| | **Distortion** | the picture is bent | displacement map in SVG or a shader | water, heat, music |
| | **Haze**, soft picture | light in the air | pale gradient layers with drift | morning, scent |

## 4 Time

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Frozen moment, moving camera** | the world stops, the view turns | 12 to 24 stills from an arc | splash, jump, action |
| ★ | **Freeze with a title** | the film stops, the name appears | pause on a frame, cut the figure out, lay type behind it | team, cast |
| ★ | **Speed change** | slow, fast, slow in one take | curve on the time of a scrubbed film | product moment |
| | **Slow and very slow** | more pictures than shown | filmed at 120 or more a second | liquid, cloth |
| ★ | **Fast** (travelling, hours in seconds, strips of hours) | fewer pictures than shown | day in 6 s; or one photo cut in strips, each another hour | building site, light |
| | **Held frames**, low rate | pictures repeat, movement has steps | `steps()`, 8 to 12 a second | night, hand-made |
| | **Stutter** | a few frames repeat | 3 short repeats on a beat | sport, music |
| | **Forward and back** | plays, then runs in reverse | `alternate` | small accent |
| ★ | **Loop without an end** | end and start are the same | rules in `references/code-motion/guide.md` | header, icon |
| | **Living photo** | one part moves, all else is still | still photo + small masked loop | steam, water, flag |
| | **Trail** | older pictures stay and catch up | 4 to 6 pale copies (#713) | dance |
| | **Slit** | each line of the picture is from another moment | canvas, one column per frame | abstract, sport |
| | **Motion blur** | fast things smear | average of moments, export only | film |

## 5 From one to the next

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Matching shape** | cut between two things of the same form | same box, same centre, change the picture | product and its origin |
| ★ | **Matching movement** | the movement goes on in the next scene | same direction and speed over the border | projects |
| ★ | **Through an object** (or its frame) | enter a window, eye, screen, come out elsewhere | growing mask (#703) | next chapter |
| ★ | **Passing by** | something near covers the view, the scene changes behind it | a near layer crosses, swap at full cover | people, doors, cars |
| ★ | **Belt** | the new scene pushes the old one on the same track | both move one width together | steps, flavours |
| | **Crash into it** | fast zoom ends in the next scene | scale 1 → 3 in 200 ms, cut, 1.2 → 1 | sport, drop |
| | **Seamless, by shape, arc, roll, screen, whip, wipe, endless** | kinds of change | choose one for the site | rhythm |
| ★ | **The set changes** | walls and furniture change, the person stays | layers of the room swapped in order | seasons, styles |
| | **Jump** | same shot, a piece of time missing | quick steps of one figure | process in short |
| | **Fast cuts**, flashes of pictures | very short shots | 4 to 6 pictures, 250 ms or more each | opener. Flash rule |
| | **Light burst** | white or colour between two shots | one soft bright frame, once | camera, party |
| ★ | **Change of form** | one thing becomes another by itself | same number of points, or state list | logo, icon, product |
| | **Transformation** | a person or place becomes another | before, between, after | renovation |

## 6 Light and colour

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Spotlight** | one round of light in the dark | radial mask, pointer or scroll moves it | headline, product |
| | **Hard light** | sharp shadows | photo choice; one long CSS shadow | fashion, summer |
| ★ | **Outline** and shadows | dark shape on light | flat shape layer, mask with a film inside | people without faces, theatre |
| | **Red glow round lights** | old film lets bright light bleed | blurred copy of the highlights, warm, `screen` | night, nostalgia |
| ★ | **Colour change** | one colour moves to another by itself | tokens or `hue-rotate` on one layer | variants |
| | **Heat picture**, **night sight**, **x-ray** | false colours of a device | gradient map; x-ray as a second photo under a lens | science, play. Only if true |
| ★ | **Pictures on things** (moving murals) | film thrown on walls or bodies | photo with perspective + film in `multiply` | event, facade |
| ★ | **Reflection** (mirror, window) | the second picture lives in glass | flipped copy with mask; other content in it | two sides, inside and outside |
| | **Empty space**, light or dark | nothing but the subject | one colour, one shadow | product |

## 7 Picture treatment

| | Technique | What it is | On a page | Use |
|---|---|---|---|---|
| ★ | **Mask** (other background, film in a form, window) | part of the picture is replaced | `mask`, cut-out person | nearly everything |
| ★ | **Double exposure**, cross-fade | two pictures in one | silhouette + landscape, `screen` or mask | portrait, origin |
| ★ | **Kaleidoscope** | mirrored wedges | canvas (#704) | pattern, scent |
| | **Pixels drag**, glitch, picture noise, tape, damaged film | the faults of machines | shader or short CSS steps | music, retro. Not for a bank |
| | **Feedback** | the picture films itself | canvas drawn into itself, scaled | trance |
| ★ | **Copies** of one person or thing | many of the same | one cut-out in a grid with offsets | quantity, team |
| ★ | **Scale play** (giant, tiny, big head) | the size is wrong on purpose | one composed photo | food, repair, toys |
| | **Two eyes** | a few angles in a loop | 2 to 4 photos, 90 ms | portrait |
| ★ | **Scan of a place**, from photos | a 3D copy with its gaps | point cloud or splat viewer, still first | heritage, rooms |
| ★ | **Parallax** | near moves more than far | 2 to 3 layers, 10 to 60 px | depth |
| | **Pixel picture**, people as pixels | coarse squares | `image-rendering: pixelated` | games |
| ★ | **Collage**, mixed media, too much of everything | cut paper, photo, drawing together | cut-outs, slight turns, one order | culture, festival |
| ★ | **Floating interface** | messages and data in the air of the scene | HTML on a photo, tied to its object | app story |
| | **Hand gestures on the real world** | swipe the street like a phone | filmed hand + picture that obeys | app film |
| | **Made by AI** | pictures from a model | say so where it could mislead | mood, never proof |

## 8 Type in the picture

| | Technique | On a page |
|---|---|---|
| ★ | **Title card** | one line on one colour between two sections |
| ★ | **Moving type** | words move with their meaning, one movement |
| ★ | **Type in the scene**: on walls, road, signs | photo with type in perspective; the same text in HTML |
| ★ | **Subtitles** as design | one short line low in the frame, in time with the film |
| | **Text boards** of silent film, **credits**, **old titles** | closing page, team, culture |
| | **Written by hand** | one word, drawn as a path |

## 9 Drawn and built by hand

Stop motion (clay, people moved step by step) · film leader wheel and spinning disc · model or diorama · lit box with figures ·
paper, pencil, charcoal, colour sketch, oil, water colour, doodle, scribble, line, comic, rubber limbs, drawn over film, flat
vector, 3D · real film with drawings on it. **On a page:** `steps(8)` to `steps(12)`, paper texture, edges that change a
little every third frame. Looks and recipes: `references/animation-styles/guide.md`.

## 10 Story and mood

| | Technique | What it is | On a page |
|---|---|---|---|
| ★ | **Through someone's eyes** (animal, straight to you) | we see what they see | first person process: your hand, your order |
| ★ | **View of a thing** (mirror, screen) | the camera is inside the fridge, the bag, the phone | hero from inside the product |
| ★ | **Speaks to you** (aside, straight, picture in itself, plays with frame or lens) | the film knows you are there | figure leans out of its frame over the next section |
| | **Moment of seeing** | the face when it becomes clear | portrait before the answer |
| | **Interview, news** | a person answers | real quote with name and role |
| ★ | **Behind the scenes**, taken apart | how it was made | process pictures, how we work |
| | **Things that speak** | animals or objects with a voice | mascot, used rarely |
| | **Falling, flying, floating** | no ground | things that hang and turn slowly |
| | **Under water** | slow, blue, light from above | one section, light pattern on a canvas |
| | **Dream, strange, empty rooms, dark future, magic in daily life** | worlds with a mood | direction for pictures, not an effect |
| | **Trip** | senses out of order | music only; comfort rule |
| | **Dance**, living portraits, photo as a theme | bodies and faces lead | film with sound off, captions |
| | **Games** | looks and rules of a game | chooser, score, levels with real goals |
| | **Badly made on purpose** | charm of the clumsy | one brand in a hundred |

## Choosing in one minute

| The page should… | Take |
|---|---|
| sell one product in many uses | locked on, the set changes |
| show size | scale play, very wide, pedestal |
| show quality | very near, turntable, magnifier |
| explain a place | from above, miniature, through an object |
| compare | matched split, focus shift |
| move on to the next project | whip pan, matching movement, belt |
| feel hand-made | held frames, collage, stop motion |
| open a film | frame changes its shape, freeze with a title |

## A shot in words (for a film crew or a video model)

`subject and what it does` + `one technique from here` + `angle and distance` + `light` + `what must not change` + `length`.
Example: "A white cup turns once on a wooden plate, camera still, from table height, hard light from the left, the logo stays
readable, 4 seconds, the last picture equals the first."
