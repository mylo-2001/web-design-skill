# Product and object 3D: from concept to delivery

For a hero or product section where the visitor turns, opens or configures **one object** (H041–H050 in
`heroes-by-job.md`). Walking through a space is `references/signature-web-experiences/navigable-3d.md`; loader, texture
and disposal code is in `threejs-loaders`, `threejs-textures` and `threejs-fundamentals`. Source: the user's Web Design
Atlas (2026-12-15). Budgets below are starting points to measure, not results.

## Contents
- Start with the smallest thing that answers the need
- Build order
- Check

## Start with the smallest thing that answers the need

| Need | Smallest useful answer | Upgrade | Alternative |
|---|---|---|---|
| Depth in typography | light gradient and contact shadow | CSS perspective | flat composition |
| Garment material | macro shot and a second view | short video of the fabric falling | two photos |
| Checking a jewel's angles | 3 views | rotating GLB | photos to scale |
| Understanding a mechanism | numbered SVG | exploded view with part selection | list of part codes |
| Checking a space | floor plan with photos | panorama or section cut | accessible description |
| Configuring a vehicle | version swatches | PBR materials under one shared light | one render per variant |

## Build order

1. **Write what the visitor will understand by turning the object.** No answer means a static composition. Confirm the
   model's licence, and remove internal or confidential CAD detail.
2. **Prepare the model:** real units, origin, a pivot per moving part, normals, UVs, names that match the SKU. A door
   pivots on its hinge; a component follows its disassembly axis; fabric never rotates as a rigid body.
3. **Frame the bounding box** in landscape and portrait. Perspective 30–45° for a product, orthographic for technical
   views that are compared. Check near/far clipping, zoom limits and reset. Hotspots sit in model coordinates, hide
   when covered, and have a parallel HTML list.
4. **Light:** large soft key, weaker fill, distinct back light, contact shadow. Judge metal through environment
   reflections and roughness. sRGB for colour maps, linear data for normal, roughness and metallic. Compare every
   colour with a real photo.
5. **Export GLB:** simplify unseen surfaces, reuse geometry, use instancing. Compare Meshopt and Draco including the
   decoder's cost. Try KTX2 and several texture sizes. One uncompressed 2048² RGBA8 texture is 16 MiB on the GPU before
   mipmaps, so a small download does not mean small GPU use.
6. **First budget for an optional phone viewer:** 2 MB initial scene, 1K textures, pixel ratio up to 1.5, render only
   when the view changes. Measure on a real device before raising it. 60 fps is about 16.7 ms per frame, 30 fps about
   33.3 ms. Cut postprocessing, shadows and resolution before cutting a function.
7. **Load on intent:** poster with a fixed aspect ratio, import after «Προβολή 3D», checks for support and failure.
   Pause off screen and in a hidden tab. On close, clean up RAF, observers, listeners, textures, materials, geometry
   and renderer. On a lost WebGL context, bring back the poster and the visitor's choices.
8. **Controls:** one finger still scrolls the page vertically; mouse, keyboard, previous/next view buttons, zoom and
   reset all work. Drag is never the only way. Price, availability, specifications and CTA live in the DOM.

## Check

- [ ] The sentence from step 1 exists, and a still image could not have said it.
- [ ] Every view is reachable without dragging; the hotspot list reads the same as the hotspots.
- [ ] WebGL off, context lost, reduced motion, slow network: poster, choices and CTA still there.
- [ ] Open the viewer ten times: memory returns to its starting level.
- [ ] Low use of the viewer: look at opens, time to ready and errors, then compare with static views.
