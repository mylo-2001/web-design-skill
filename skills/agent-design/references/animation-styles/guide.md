# Animation styles

Each style is a system: shape, colour, light, line, **timing**. Getting the look right with the wrong timing is the usual
failure (smooth 60 fps claymation reads as plastic CGI). Pick one style per piece and apply all five.

## Choosing

| The message needs | Style |
|---|---|
| Warm, handmade, friendly product | claymation, storybook |
| Energy, speed, emotion | anime, comic book |
| Nostalgia, games, dev tools | pixel art, retro low-poly |
| Clear explanation, business UI | flat vector |
| Premium product, depth | 3D animation |
| Humour, mascot | cartoon |
| Building, modular, kids, construction | toy bricks |

For a serious business UI, use the style only in illustrations, empty states, loaders and onboarding — never in tables and forms.

## The ten styles

### 1. Claymation
- **Look:** rounded lumps, fingerprints, slight asymmetry, matte surface, soft studio light with one warm key and a contact shadow.
- **Motion:** "on twos or threes" — 8–12 fps in steps, tiny random offset every pose (boil), squash on landing. No easing curves between poses.
- **Web:** `animation-timing-function: steps(8)`; SVG `feTurbulence` + `feDisplacementMap` (scale 3–6) with the seed switched every 120 ms for boil; `inset` shadows for volume.
- **Prompt:** "stop-motion claymation, plasticine texture with fingerprints, soft studio key light, shallow depth of field, animated on twos, handmade miniature set".

### 2. Anime
- **Look:** clean tapered line, two-tone cel shading with a hard terminator, saturated sky gradients, detailed eyes/hair highlights, painted backgrounds.
- **Motion:** hold, anticipation, then 3–4 frames of very fast action with smears and speed lines; hair and cloth keep moving after the body stops.
- **Web:** layered parallax background, character on `steps(3)`, speed lines as a `conic-gradient` mask flashing for 120 ms, impact frame (inverted colours) for one frame.
- **Prompt:** "modern anime key visual, cel shading, clean line art, painted cloud background, rim light, dynamic foreshortening". Do not name a living studio, artist or existing character.

### 3. Pixel art
- **Look:** fixed low grid (16/32/64 px sprites), 8–32 colours, no anti-aliasing, dithering instead of gradients, 1 px outline in a darker hue than the fill.
- **Motion:** 4–8 frame sprite loops, integer positions only.
- **Web:** `image-rendering: pixelated`; sprite sheet with `background-position` and `steps(n)`; scale only by whole numbers; move with `transform: translate()` rounded to the grid.
- **Prompt:** "32x32 pixel art sprite sheet, 16-colour palette, crisp pixels, no anti-aliasing, transparent background".

### 4. Flat vector
- **Look:** geometric shapes, 4–6 flat colours, no outline or one uniform stroke, long soft shadow at most.
- **Motion:** shape-led: scale/rotate from a clear origin, stagger 40–80 ms, ease-out-expo 300–500 ms, path drawing (`stroke-dashoffset`), morphs.
- **Web:** inline SVG + CSS/motion; animate `transform`, `opacity`, `stroke-dashoffset`, `d` only between paths with the same commands.
- **Prompt:** "flat vector illustration, geometric, limited palette of five colours, no gradients, clean negative space".

### 5. Comic book
- **Look:** thick variable ink line, halftone dots, offset CMY misregistration, panels with gutters, sound-effect lettering, flat blacks.
- **Motion:** panel to panel: snap cuts, shake, zoom into a panel, lettering that pops with overshoot (`cubic-bezier(.34,1.56,.64,1)`).
- **Web:** halftone `radial-gradient(circle, #0003 30%, transparent 32%) 0 0/6px 6px`; misregistration with two `text-shadow`s; panels as CSS grid with rotated clip-paths.
- **Prompt:** "comic book panel, bold ink outlines, halftone shading, limited four-colour print look, dramatic angle". Never an existing hero or publisher look.

### 6. 3D animation
- **Look:** stylised proportions, subsurface skin/plastic, soft area lights, bounce light, shallow depth of field.
- **Motion:** full 12 principles: anticipation, overlap, arcs, slow in/out, weight; camera moves slower than the subject.
- **Web:** three.js/R3F, GLB under 2 MB (Draco/KTX2), one environment map, baked shadows; pause off-screen; a still image under reduced motion.
- **Prompt:** "stylised 3D animated film look, soft global illumination, subsurface scattering, expressive proportions, cinematic lens".

### 7. Cartoon
- **Look:** simple silhouettes readable at thumbnail size, big shapes, limited detail, bold colour blocking.
- **Motion:** exaggerated squash & stretch (volume preserved), long anticipation, takes, follow-through; 12–24 fps.
- **Web:** `scale(1.15, .87)` on contact → `scale(.9, 1.1)` in the air; spring with low damping; eyes blink every 3–6 s at random.
- **Prompt:** "classic 2D cartoon, bold silhouette, rubber-hose limbs, thick outline, playful exaggerated pose".

### 8. Retro low-poly
- **Look:** 200–1500 triangles, flat shading, affine-warped low-res textures (64–256 px), vertex colours, fog, dithering, 320×240 feel.
- **Motion:** snap vertices to a grid (jitter), 15–30 fps, abrupt camera cuts.
- **Web:** three.js `flatShading: true`, render to a small target and upscale with `NearestFilter`, snap positions in the vertex shader (`floor(p * 160.) / 160.`), ordered dithering in the fragment shader.
- **Prompt:** "late-90s low-poly 3D, 500 polygons, pixelated textures, vertex lighting, fog, dithered, no anti-aliasing".

### 9. Storybook
- **Look:** watercolour/gouache edges, paper grain, hand lettering, vignettes with white space, soft limited palette.
- **Motion:** slow: page turn, ink bleeding in, gentle parallax between paper layers, breathing (1–2 % scale over 4 s).
- **Web:** paper texture with `feTurbulence` at low opacity + `mix-blend-mode: multiply`; reveal with a brush-shaped `mask-image` animated over 1.2 s; page turn with `rotateY` and a gradient shadow.
- **Prompt:** "children's storybook illustration, watercolour and gouache on textured paper, soft edges, warm light, lots of white space".

### 10. Toy bricks
- **Look:** modular plastic blocks with studs, small bevels, glossy ABS highlights, hard-edged primary palette, slight scale imperfections.
- **Motion:** pieces fly in and **snap** with a 1-frame overshoot and a click; on twos; assembly from the bottom up with stagger; nothing bends.
- **Web:** three.js `InstancedMesh` for bricks, `MeshPhysicalMaterial` with `clearcoat: 1`; CSS version with isometric `transform` and `radial-gradient` studs.
- **Prompt:** "built from generic interlocking toy bricks, visible studs, glossy plastic, macro photography, stop-motion". Say "toy bricks"; never a brand name or logo.

## Seven film looks

**Load `references/animation-styles/film-looks.md` when** the user wants a short film or video prompt: exploding product, drone flythrough, a building
that builds itself, glass and mist reveal, anime action, light painting, moving oil paint. Each with shots, a prompt with [brackets],
the way in code and what usually goes wrong. The prompts were not run.

## Rules for every style

1. **Frame rate is part of the style.** Stepped styles (clay, pixel, bricks, low-poly, anime action) use `steps()` or a fixed-rate ticker, not easing.
2. **Reduced motion:** show the final still pose. No boil, shake or flashes. Nothing flashes more than 3 times a second.
3. **Performance:** animate `transform`/`opacity`; stop when off-screen (`IntersectionObserver`) and on `visibilitychange`.
4. **No imitation of a specific film, game, studio, artist or character.** Describe technique and materials, not names.
5. One style per page. Use one accent of it in the UI (texture, easing, icon line), not everywhere.

## Pre-flight

- [ ] Shape, colour, light, line and timing all match the chosen style.
- [ ] Correct frame rate; stepped where needed.
- [ ] Reduced-motion still exists and looks intentional.
- [ ] No brand, studio or character names in prompts or output.
- [ ] Off-screen animation pauses.
- [ ] For an app UI: SVG only, no emojis, light and dark checked.

Related: `motion-design`, `animate`, `emil-design-eng` (UI timing), `threejs-*`, `gsap-*`, `scroll-effects`.
