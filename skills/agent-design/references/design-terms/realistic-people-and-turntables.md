# Skin, eyes, hands and a character from Blender

What to ask for, in order, when a rendered person looks like plastic, and how to get a turning character out of Blender. Techniques and starting values from general practice; **nothing here was built or measured by us**, unlike the effects catalogues.

## Eleven things that make a person look alive

| Technique | What it does | Start with |
|---|---|---|
| Subsurface scattering | light enters skin and comes out nearby, red travels farthest; hard shadow edges get a warm line | Blender: Principled BSDF, Subsurface weight about .1 to .2, scale in real size (skin works in millimetres). Compare on and off at the lips and nose |
| Light through thin parts | ears and nostrils glow when the lamp is behind | three.js: `MeshPhysicalMaterial` with `transmission` is glass, not skin; use a thickness map in the shader |
| Two layers of shine | skin is a rough layer with a thin oily one above | roughness about .5 with a weaker second shine near .3; less on cheeks, more on nose and forehead |
| Pores and fine lines | small bumps break the shine | a detail normal map that repeats, faded out with distance |
| Fingerprint ridges | seen only in close-up | ridges about half a millimetre apart; along the finger, never as noise |
| Skin colour from melanin and blood | tone varies: redder at ears, knuckles and nose | two maps (melanin, blood) mixed to colour, not one flat tint. Works for every skin tone |
| Veins | faint and blue under thin skin | a very weak colour change, almost no height |
| Iris with depth | the iris lies behind a clear dome | bend the view ray at the cornea (index about 1.376), then draw the iris; a dark ring at its edge |
| Pupil that reacts | small in light, large in dark | change the radius slowly, faster when closing than when opening; both eyes together |
| Wet line and tiny movement | the eye is never still | a thin shiny strip on the lower lid; small quick jumps, blinks at uneven times |
| Hands that hold | fingers do not go through things | limits per joint, then push the fingertips out of the surface; the thumb moves first |

Cloth in wind: a grid of points with springs, small fixed time steps, collision with simple capsules instead of the full body.

**Order:** light, skin scattering, roughness, eyes, small bumps, movement. Bumps on wrong light only make it look dirty.
**The face of a real person** needs that person's permission. Scanned heads, hands and motion recordings have their own licence and usually ask for a credit: write it down before you use them.

## A character that turns, from Blender

1. **Blender first.** With Blender 5.2 or newer start at `blender-core`; the other `blender-*` skills follow from it. That way needs no add-on.
2. **Or a live connection.** `ahujasid/mcp-for-blender` (GPL-3.0) lets an agent work in an open Blender. It can run any code inside Blender: save the file first, use it only on your own files, read the code it wants to run.
3. **A model from a picture** (optional). Such services cost money and get your picture: ask first and read who owns the result. `Hunyuan3D` may not be used in the EU. Without a service: `blender-sculpting`, `blender-hardsurface-modeling` or a CC0 model.
4. **Clean it.** Size in metres, feet on zero, normals outwards, fewer polygons (`blender-retopology-uv`), one material per kind of surface, a skeleton only if it moves (`blender-character-rigging`).
5. **The turntable.** 360° in 120 frames at 30 per second, last frame at 357° so the loop has no double picture; camera slightly below the eyes, one large soft light, one from behind, neutral background. Turn the object, not the lights, to show the shape; turn the camera to show it in its light.
6. **For a web page.** A film for a hero; 36 pictures for a product you drag; a compressed GLB (`threejs-asset-pipeline`) only when visitors need to look closely.

Prompt: "In Blender, load character.glb, put its feet on the ground, light it with one soft key and one rim light, turn it 360 degrees in 120 frames, render frames 1, 31, 61 and 91 first and show me those before the full film."
