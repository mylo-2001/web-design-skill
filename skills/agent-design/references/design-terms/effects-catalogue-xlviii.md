# Effects catalogue XLVIII (#1210–#1219): ten small worlds that feel huge

Ten small playable scenes, each built on one idea that makes a world feel large. Ready code: `references/design-terms/demos/worlds-ten.html` (one file, raw WebGL2, no library, no network).
The ten names come from a list the user pasted on 2026-12-30. The pack behind that list was not found, so everything here is our own reading of the names, not its content.

## The rule behind all ten

1. **Put the camera somewhere tiny.** Low, narrow or enclosed. Size is felt against something known: a person, a door, a boat.
2. **Give one landmark that is still visible after three turns.** High, one shape, one colour that nothing else has.
3. **Hide the next thing once.** A hill, a bend, a tree. What was hidden and comes back looks bigger.
4. **Let the world answer.** A wake, a card that rises, a house that appears. Ten answers beat a kilometre of empty ground.
5. **Fog the edge.** The end of the map is never seen; the fog has the colour of the sky just above the horizon.

| # | World | Address | What you feel | How | Landmark |
|---|---|---|---|---|---|
| 1210 | Hedge camera | `#hedge` | the eye at beetle height; grass is a forest | camera .4 above the ground, blades 3 to 6 high, wide lens; blades near the eye shrink out of the way | a flower pot above everything |
| 1211 | Glass palace | `#dome` | a roof seen over a hill, lost, then filling the sky | one hill between start and goal; ribs of a known size; a tree inside; a real door | the dome |
| 1212 | Lake wake | `#lake` | the water remembers your way | the last 20 places of the boat; each lifts a ring that widens and fades with age | snow peak and lighthouse |
| 1213 | River to the sea | `#river` | a river that carries you and hides the next bend | one curve decides river, valley and boat; the player only steers across it | a lighthouse on the same line |
| 1214 | Canopy city | `#canopy` | a town on rope bridges with no ground in sight | trunks repeat on a grid and leave the picture at both ends; the walker is held to the planks | one tree with a great light |
| 1215 | Season shift | `#seasons` | one road, one year | place on the road mixes four sets of colours and the shape of the trees | a windmill that never changes |
| 1216 | Shoal depth | `#shoal` | pale water is shallow, blue is deep | light loses red first, by the metres of water it crosses; moving light net on the sand | an island with an arch |
| 1217 | Farm roads | `#farm` | you lay a road and houses follow | 12 × 12 cells hold one bit; the others look at their four neighbours | a water tower in the corner |
| 1218 | Paper forest | `#paper` | a pop-up book that opens round you | each tree is a card hinged at its foot; the angle comes only from the distance | a castle card that always stands |
| 1219 | Bottomless shaft | `#shaft` | the same floor again and again, darker each time | one ring repeated without end; fog eats the light before the repeat can be counted | your lift, and the daylight above |

## What building them taught us

- **One canvas, one scene at a time.** The shader of a scene is compiled when it is opened, without freezing the page (`KHR_parallel_shader_compile`). Show "Building the world…": the lake needed 7 s the first time on our laptop.
- **Fewer pixels before fewer things.** Draw at 62 % of the window and go down in steps when frames run late.
- **Repeat, do not place.** One tree in a cell plus a random number per cell is a forest. Keep the shift small enough that nothing crosses its cell, or trees get cut.
- **Thin gaps cost steps.** Noise far away in a ray-marched scene is mostly rays that ran out of steps: raise the count, or make the step limit at cell borders larger.
- **Until someone plays, the figure walks to the landmark by itself.** With reduced motion it waits, and moves only when asked.
- **Walls need a test, not a look.** Run the walk 60,000 steps with random turns and count how often it leaves the path.
- A real game with many objects belongs in an engine; this is a way to try a feeling in one file.

## Checked and not checked

Checked on 2026-12-30 in Edge on Windows: widths 320 to 1920, mouse, keyboard, a touch profile at 390 px, reduced motion. 60 frames per second in all ten on a Radeon 780M at 1280 × 760. A weak phone was not measured.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
