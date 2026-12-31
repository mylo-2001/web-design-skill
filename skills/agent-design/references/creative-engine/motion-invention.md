# Inventing a motion

A new motion is rarely a new property. It is a known part, driven by an unusual thing, following the rules of a
material, with a meaning that belongs to the business.

**Motion = subject + parts + driver + material + end.** Write the five words before any code.

## The parts

| Part | Says | Careful |
|---|---|---|
| Position | arrives, leaves, belongs with | the cheapest and the most used; needs a reason |
| Rotation | is held at one point, can fall, can be turned | set the pivot where a hand or nail would be |
| Scale | comes nearer, grows, breathes | never from 0; things do not appear from a dot |
| Skew | is dragged, is soft, is late | few degrees, only while moving |
| Opacity | is not there yet | alone it says nothing: use it with another part |
| Blur | is far, fast or not in focus | expensive on large areas; short |
| Mask, clip-path | was there all along, something uncovers it | text stays readable at every stop |
| Perspective | has a back side | the back needs content too |
| Distortion | is liquid, hot, behind glass | keep words legible at rest |
| Displacement | is pushed by something else | show the something |
| Morphing | is the same thing in another state | same point count, or cross at the simplest shape |
| Lighting | time passes, attention moves | contrast must hold in the darkest state |
| Camera | the visitor moves, the world stays | one camera per page |

## The drivers

Time · scroll position · scroll speed · pointer place · pointer speed · drag · press and hold · typing · the value of a
field · sound level (only after a press) · hour of the day · live data · the previous state.
The usual page uses time and scroll position. **Change the driver first**: it gives the most new results for the least work.

## The materials

| Material | Behaviour | Start with |
|---|---|---|
| Paper | folds on a line, never stretches, slows in air | steps of one fold each, small bounce of 0 |
| Cloth | follows late, waves run to the edge | chain of points, each follows the one before |
| Wood, stone | starts late, stops at once, one knock | stiffness 300, damping 30, tiny shake at the end |
| Rubber | goes too far, comes back | stiffness 200, damping 12 |
| Water | keeps moving after the hand has left | height grid with a wave equation, damping .98 |
| Sand, grain | falls, piles up, does not return by itself | particles with friction |
| Metal sheet | bends, then springs with light running over it | light moves more than the shape |
| Liquid thick | catches up slowly, ends without a bounce | critically damped, long tail |
| Machine | even speed, exact stops | linear, steps, small gear play |

Values are first guesses for a spring with mass 1 and pixels as unit. Set them by eye on the real object.

## Six ways to a new motion

1. **Take the trade's own movement.** Watch what the hands do: knead, plane, pour, stamp, thread, weigh.
2. **Swap the driver.** The same fold, driven by the price slider instead of scroll.
3. **Swap the material.** A menu of thick honey; a table of cloth.
4. **Make the result remain.** The motion leaves a trace: a fold line, a stain, a tick, a worn path.
5. **Give the job to something else.** The headline does not come in; the shadow leaves.
6. **Run it backwards, or stop it half way.** Half open is often the better resting state.

Cross them: write three subjects from the business down the side, three drivers across the top, fill nine cells, and
cross out the ones you have seen. Usually two are left. Build the cheaper one as a rough version first.

## Worked example: a frame maker

Facts: cuts at 45°, tests the corner with a square, offers 60 profiles. Idea: *the visitor closes the last corner and
understands that nothing shows a gap.* Subject: four pieces of moulding. Parts: position, rotation, light on the edge.
Driver: drag of one piece. Material: wood, stops at once with one knock. End: the picture inside straightens, the piece
stays closed, the price of that profile stands beside it. By keyboard: a button "Close the corner". Reduced motion: the
closed frame, with the open one as a second picture. It would mean nothing for a bank. That is the test.

## Limits

- One invented motion per page. Everything else stays short and ordinary: 120 to 250 ms, ease out.
- Answer a press within 100 ms, even when the whole motion takes longer. It can be interrupted and turned round.
- Move transform and opacity; anything else needs a measurement on the slowest device that matters.
- No flashing above three times a second, no large moving background behind text.
- If it must be explained, the driver is wrong. A short label is fine; a paragraph is not.

**It is invented if** you can say which fact it came from, it breaks when the logo is changed, and `design-terms` has no
entry with the same subject and driver. Otherwise call it a variation, which is often the right choice.
