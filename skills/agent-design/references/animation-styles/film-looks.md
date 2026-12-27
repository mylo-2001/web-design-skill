# Seven film looks

Seven ideas for a short film (5 to 10 seconds) of a product, a place, a building or a logo. Replace the [brackets].
**The prompts were not run**: generating costs money, so they are a starting structure (subject, action, camera, light, end)
and not a promised result. Say the price and get a yes before generating.

| You have | Look |
|---|---|
| a product with parts worth showing | 1 exploding product |
| a place, a hotel, a shop in a city | 2 drone flythrough |
| a building, a kitchen, anything that is assembled | 3 self-build |
| perfume, drinks, cosmetics | 4 glass reveal |
| a character of your own, a game, a sports brand | 5 anime action |
| a logo, an animal, a simple outline | 6 light painting |
| a calm scene, wine, books, travel | 7 moving oil paint |

**Two ways to make each.** *Code* when shape and lettering must be exact, or when the page has to steer it by scroll. *Video model*
when it should look photographed. A model invents: parts that do not exist, wrong letters, other colours. For a real product give it
real photos as first and last frame, and compare the result part by part.

### 1. Exploding product
Shots: whole and still (1 s) → parts glide apart along one axis (2 s) → the camera flies between them (3 s) → everything snaps back (0.5 s) → hold.
Prompt: "[Product] on a plain [colour] background, studio light. It separates into its real parts, which hang in mid-air in their order of assembly. The camera moves slowly between the parts, close to [part 1] and [part 2]. Then all parts snap back together and the product stands complete. No text."
In code: `product-stages`; three.js with one group per part and one value from 0 to 1 that also drives the scroll. The snap needs a short overshoot and a sound.
Watch: never show an inside you have no drawing or photo of.

### 2. Drone flythrough
Shots: over the roofs at first light → down between two buildings → along the street at head height → stop in front of [the door].
Prompt: "One unbroken drone shot, photorealistic. Starts above the rooftops of [city or kind of town], early morning, dives between buildings to street level, passes moving traffic and people walking, and slows in front of [place]. Natural motion blur, 24 mm lens."
In code: `blender-camera-framing` for a path through a model; a map flight for a real place.
Watch: a model does not know the real street. Do not present the film as footage of the place, and do not show a real shop beside an invented one. For a hotel or a property fly a real drone, with its permits.

### 3. Self-build
Shots: empty plot at dawn → floors rise one after the other while the camera spirals up → glass and light last → the finished building at night.
Prompt: "[Building] assembles itself floor by floor on an empty plot: foundation, columns, slabs, walls, windows, roof, each part sliding into place. The camera circles upwards around it in one move while the light goes from day through sunset to night and the windows light up. The structure stays the same throughout."
In code: `blender-hardsurface-modeling` with `blender-lighting-lookdev`, or three.js instances sorted by height. Light and camera share the same clock as the floors.
Watch: follow the real order of building; an engineer will notice. Use the approved drawings.

### 4. Glass reveal
Shots: macro of liquid moving behind glass → the cap lifts → one spray, mist in back light → the bottle, still, with its label.
Prompt: "Macro product film of [product] in clear glass. [Colour] liquid moves gently inside and bends the light. A hand-free cap lifts straight up. One press releases a fine mist that glows in warm low sunlight from behind. The mist clears and the bottle stands still, label facing the camera."
In code: `threejs-materials` (transmission) with the label as a texture of the real artwork; mist as soft particles.
Watch: the label. Put the real one on afterwards if the model changes a single letter.

### 5. Anime action
Shots: wide, the street rushes past (2 s) → side view with speed lines (1.5 s) → one white frame → close-up of the eyes with the city reflected in them (2 s).
Prompt: "2D anime action scene. [Character: clothes, hair, colours] runs through a neon city at night in the rain, fast tracking shot from the side, speed lines, smears on the fast frames. Hard cut to an extreme close-up of the eyes: neon signs reflected in them, a slow blink. Hand-drawn look, cel shading."
In code: style 2 in the guide of this folder for timing and line; layered backgrounds with `scroll-effects`.
Watch: your own character, not one from a series, and no living artist or studio in the prompt. Keep one reference sheet for every shot. No flashing more than three times a second.

### 6. Light painting
Shots: darkness → one point of light draws the outline → the figure moves for a moment → it bursts into sparks that fall and go out.
Prompt: "Long-exposure light painting in complete darkness. A single point of [colour] light draws the outline of [logo, animal or product] in one continuous line. The finished drawing comes alive and [turns its head / opens its wings], then bursts into sparks that fall and fade. Black background, faint reflection on a wet floor."
In code: the better way for a logo, because the shape stays exact: `stroke-dashoffset` or a point running along the SVG path with a fading trail, then the same points as particles with gravity.
Watch: at the end hold the logo whole for at least a second, before or after the sparks.

### 7. Moving oil paint
Shots: one slow camera move; wind goes through the picture, light changes from cool to warm.
Prompt: "[Scene] as a living oil painting. Every brushstroke is visible and moves with the wind: grass, clouds and water flow along the direction of the strokes, and the light slowly turns golden. Thick paint, canvas texture, one slow push-in. The strokes stay on the things they belong to."
In code: a paint shader over video or picture; `oil-motion-effect` or `web-backgrounds` (impressionist paintings), strokes along a flow field.
Watch: strokes that stay fixed to the screen while the picture moves underneath look like a dirty window. Do not name a living painter.

## Before it goes on a page

- Muted, `playsinline`, with a poster; a still picture for reduced motion; under about 4 MB for a first screen.
- Cut the ends so that the loop closes, or do not loop.
- Say it is generated wherever people could take it for a photo of the real thing. The law may ask for it as well; check.
- Tools, licences and which models may not be used in the EU: `references/design-sources/video-and-3d-tools.md`.
- For directing a longer film: `cinetic-studio`, `lemo-opuscar`, `film-techniques`.
