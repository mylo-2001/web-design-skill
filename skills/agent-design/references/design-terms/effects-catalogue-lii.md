# Effects catalogue LII (#1297–#1308): twelve words that make 3D look real

Ready code: `references/design-terms/demos/render-words-twelve.html` (one file, raw WebGL2, no library, no network). One house by a pool, twelve switches. `#0` is the bare model, `#12` has all words on; the number is how many are on.

"Make it look real" leaves everything open. Each word says exactly what to add. **Use them one at a time and in this order**, and look at the picture after each: light first, then surfaces, then air, then the film look.

| # | Word | What it does | In three.js |
|---|---|---|---|
| 1297 | HDRI sky | A round picture of the sky that also lights the scene. Without it, light comes from nowhere. | `scene.environment` and `scene.background` from one .hdr (Poly Haven, CC0) |
| 1298 | Water shader | Waves and depth. Blue paint becomes water you can look into. | `Water` from the three.js addons, or two moving normal maps |
| 1299 | Planar reflection | The surface repeats the house and the trees, upside down. | `Reflector`, or render the scene mirrored; screen-space reflections lose what is off screen |
| 1300 | Textures | Stone, wood and leaves instead of flat colours. | colour, roughness and height from the same set; real size in metres |
| 1301 | Normal maps | Small bumps that catch the light. The shape itself does not change. | `normalMap`, with `normalScale` low; made from the same photo as the colour |
| 1302 | Soft shadows | The sun gets a direction, and things stand on the ground. | `PCFSoftShadowMap`, a tight shadow camera, `normalBias` |
| 1303 | Ambient occlusion | Corners get darker, so every joint has depth. | GTAO in post-processing, or baked into the model |
| 1304 | Particles | Thousands of falling drops instead of a blue sheet. | instanced points; soft edge, size falls with distance |
| 1305 | Environment map | The glass shows the sky and what stands in front of it. | the same .hdr, blurred by roughness (`PMREMGenerator`) |
| 1306 | Volumetric light | You see the sun in the air, between the leaves and the roof. | light shafts in post-processing, or a few planes with a gradient |
| 1307 | Path tracing | Light bounces from wall to wall. Hold still: the picture gets cleaner while you wait, and time stops. | `three-gpu-pathtracer`, for stills only |
| 1308 | Colour grade | The last touch: contrast, warm light, cool shadow. A render becomes a film. | tone mapping first (ACES or AgX), then a small curve or LUT |

A prompt that works: "Add only an HDRI sky. Do not change the camera, the model or the materials. Show me the same view before and after."

## What building it taught us

- **Path tracing is for a still.** The picture gets cleaner while nothing moves. Offer it as "hold still", not as a mode of a page that scrolls.
- **One march, one shadow, one surface call per loop.** Our first shader repeated them, and the browser on Windows needed more than 30 seconds to prepare it or gave up. Noise read from a small 3D texture instead of computed noise helped as much.
- **Say what is happening.** The first start takes 8 s here and the path tracer about 18 s; the page writes it and stays usable. Handle a lost graphics context with a message.
- With ten words on, it ran at 43 to 47 frames per second on a Radeon 780M; it lowers its own resolution when frames run late.
- For a product page make the good picture beforehand (`blender-rendering`) and show an image or a short film. A live scene is worth its cost only when the visitor turns or changes something.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320 to 1920, mouse, keyboard, reduced motion. Dragging and the arrow keys turn the view.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
