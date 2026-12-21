# Babylon.js 9 for websites

Babylon.js is a complete 3D engine: renderer, scene graph, PBR, animation, physics (Havok), GUI, glTF loader,
inspector, WebXR and WebGPU. Library: https://github.com/BabylonJS/Babylon.js (Apache-2.0), docs:
https://doc.babylonjs.com. This skill was written and tested against **@babylonjs/core 9.40.0** and
**@babylonjs/loaders 9.40.0**. This skill's own text and code are MIT (see `LICENSE`).

**Source markers.** **[tested]** = run in `references/babylonjs/test/run.py` (headless Chromium, WebGL2 on SwiftShader).
**[docs]** = from doc.babylonjs.com. **[code]** = read in the 9.40.0 package. **[untested]** = not run here.

## When to use it, and when not
- Use it for a product configurator, a 3D shop viewer, a browser game, a digital twin: anything that needs
  picking, physics, GUI or the inspector from one engine with a stable API. three.js has the bigger ecosystem.
- Not for a hero blob, a particle background or one shader plane: a tree-shaken Babylon viewer is about 1.5 MB
  minified, 410 kB gzip [tested]; OGL or a CSS/SVG effect is 10–100× smaller.

## Imports: the rule that breaks builds
Never `import * as BABYLON from "@babylonjs/core"` or `@babylonjs/core/Legacy/legacy` in a site: both pull in the
whole engine (several MB) [docs]. Import each class from its own file. Many features are **added to classes by a
side-effect import**; without it the method is missing at runtime, often only on the code path that needs it:

| You call | Also import (deep imports) | Pure-barrel equivalent |
|---|---|---|
| `scene.pick`, `scene.createPickingRay`, pointer pick info | `@babylonjs/core/Culling/ray` | `RegisterRay()` |
| `scene.beginAnimation`, `beginDirectAnimation` | `@babylonjs/core/Animations/animatable` | `RegisterAnimatable()` |
| a mesh with no material (default material) | `@babylonjs/core/Materials/standardMaterial` | `RegisterStandardMaterial()` |
| `scene.createDefaultEnvironment` / `createDefaultSkybox` | `@babylonjs/core/Helpers/sceneHelpers` | — |
| `scene.debugLayer.show()` | `@babylonjs/core/Debug/debugLayer` + `@babylonjs/inspector` | — |
| shadows | `@babylonjs/core/Lights/Shadows/shadowGeneratorSceneComponent` | — |
| `scene.enablePhysics` | `@babylonjs/core/Physics/physicsEngineComponent` | `RegisterJoinedPhysicsEngineComponent()` |

Deep files such as `Culling/ray.js` are thin wrappers: `export * from "./ray.pure.js"; RegisterRay();` [code].
Version 9 adds a **pure barrel**, `@babylonjs/core/pure`: no side effects, you call `Register…()` yourself
(`references/babylonjs/references/imports-and-bundles.md`). The `.env`/`.ktx`/`.dds` loaders now load lazily via dynamic `import()`, so
the old `envTextureLoader` import is not needed [code, tested]; the bundler must split chunks (esbuild
`splitting: true`; Vite and webpack do by default).

## Engine: WebGL2 by default, WebGPU when asked
```js
// file: engine.js
import { Engine } from "@babylonjs/core/Engines/engine";

export async function createEngine(canvas, { preferWebGPU = false, maxDpr = 2 } = {}) {
  // canvasTabIndex 0: Babylon's default is 1, a positive tabindex that jumps the page's tab order.
  const options = { antialias: true, stencil: true, canvasTabIndex: 0, powerPreference: "high-performance" };
  let engine = null;
  if (preferWebGPU && "gpu" in navigator) {
    const { WebGPUEngine } = await import("@babylonjs/core/Engines/webgpuEngine");
    if (await WebGPUEngine.IsSupportedAsync) {
      try {
        engine = new WebGPUEngine(canvas, options);
        await engine.initAsync();
      } catch (err) {
        console.warn("WebGPU failed, using WebGL", err);
        engine?.dispose();
        engine = null;
      }
    }
  }
  if (!engine) {
    if (!Engine.isSupported()) throw new Error("WebGL is not available");
    engine = new Engine(canvas, true, options, false);
  }
  const dpr = Math.min(window.devicePixelRatio || 1, maxDpr);
  engine.setHardwareScalingLevel(1 / dpr); // level = CSS px per canvas px; 0.5 = 2x density
  return engine;
}
```
- WebGL2 is the default; WebGPU needs `await engine.initAsync()` [docs] and stays in a lazy chunk.
  `IsSupportedAsync` is a static **getter** returning a Promise: `await WebGPUEngine.IsSupportedAsync` [code].
- **WebGPU is [untested]**: headless SwiftShader has no adapter, so only the WebGL fallback ran [tested].
- Hardware scaling level is CSS px per canvas px: `1` = 1×, `0.5` = 2× density. Cap DPR at 2 (1.5 on mid-range
  phones) [tested with DPR 3 → level 0.5].

## Scene, camera, lights, PBR, environment
```js
// file: scene.js
import { Scene } from "@babylonjs/core/scene";
import { ArcRotateCamera } from "@babylonjs/core/Cameras/arcRotateCamera";
import { HemisphericLight } from "@babylonjs/core/Lights/hemisphericLight";
import { DirectionalLight } from "@babylonjs/core/Lights/directionalLight";
import { Vector3 } from "@babylonjs/core/Maths/math.vector";
import { Color3, Color4 } from "@babylonjs/core/Maths/math.color";
import { CreateTorusKnot } from "@babylonjs/core/Meshes/Builders/torusKnotBuilder";
import { CreateGround } from "@babylonjs/core/Meshes/Builders/groundBuilder";
import { PBRMaterial } from "@babylonjs/core/Materials/PBR/pbrMaterial";
import { CubeTexture } from "@babylonjs/core/Materials/Textures/cubeTexture";

export function createScene(engine, canvas, { envUrl } = {}) {
  const scene = new Scene(engine);
  scene.clearColor = new Color4(0.06, 0.07, 0.09, 1);

  const camera = new ArcRotateCamera("camera", -Math.PI / 2, 1.1, 6, Vector3.Zero(), scene);
  camera.lowerRadiusLimit = 3.5;          // never inside the model
  camera.upperRadiusLimit = 10;           // never lose it
  camera.lowerBetaLimit = 0.25;           // not straight down from the top
  camera.upperBetaLimit = Math.PI / 2 - 0.05; // not under the floor
  camera.panningSensibility = 0;          // no panning: the model stays centred
  camera.wheelDeltaPercentage = 0.01;     // gentle zoom, if you keep the wheel input
  camera.minZ = 0.1;
  camera.attachControl(canvas, true);
  // A canvas inside a scrolling page: let the wheel scroll the page, not zoom.
  camera.inputs.removeByType("ArcRotateCameraMouseWheelInput");

  const sky = new HemisphericLight("sky", new Vector3(0, 1, 0), scene);
  sky.intensity = 0.4;
  sky.groundColor = new Color3(0.1, 0.1, 0.12);
  const sun = new DirectionalLight("sun", new Vector3(-0.5, -1, 0.6), scene);
  sun.intensity = 2;

  if (envUrl) {
    scene.environmentTexture = CubeTexture.CreateFromPrefilteredData(envUrl, scene);
    scene.environmentIntensity = 0.9;
  }

  const metal = new PBRMaterial("metal", scene);
  metal.albedoColor = Color3.FromHexString("#c9a227");
  metal.metallic = 1;
  metal.roughness = 0.25;
  const product = CreateTorusKnot("product", { radius: 1, tube: 0.3, radialSegments: 128, tubularSegments: 32 }, scene);
  product.material = metal;
  product.position.y = 1.4;

  const matte = new PBRMaterial("matte", scene);
  matte.albedoColor = new Color3(0.2, 0.21, 0.24);
  matte.metallic = 0;
  matte.roughness = 0.9;
  const floor = CreateGround("floor", { width: 8, height: 8 }, scene);
  floor.material = matte;

  return { scene, camera, product };
}
```
- Give every mesh a material, or import `standardMaterial` for the default one.
- A metallic PBR surface with no `environmentTexture` renders almost black: metals show only reflections. Ship a
  prefiltered `.env` file, made from an `.hdr` with Babylon's IBL tooling (see
  `references/babylonjs/references/environment-and-models.md`). Host it yourself; it is usually 100–600 kB.
- Limits: `lower/upperRadiusLimit` and `lower/upperBetaLimit` clamp drag, wheel and keyboard [tested].
  `lower/upperAlphaLimit` stop the turntable at an angle.
- `attachControl` also adds arrow-key rotation and `+`/`-` zoom on the focused canvas [code, tested].
- Babylon sets `touch-action: none` on the canvas [code]. On a phone, a full-width canvas then blocks page scroll.
  Keep the canvas shorter than the viewport, or show a "tap to interact" overlay that attaches control on tap.

## Picking and pointer events
```js
// file: picking.js
import "@babylonjs/core/Culling/ray"; // side effect: scene.pick and pointer pick info
import { PointerEventTypes } from "@babylonjs/core/Events/pointerEvents";

export function onMeshTap(scene, mesh, handler) {
  const observer = scene.onPointerObservable.add((info) => {
    if (info.type !== PointerEventTypes.POINTERTAP) return; // a tap, not the end of a drag
    const pick = info.pickInfo;
    if (pick?.hit && pick.pickedMesh === mesh) handler(pick);
  });
  return () => scene.onPointerObservable.remove(observer);
}
```
`POINTERTAP` fires only when the pointer did not move much, so a drag to rotate does not count as a click.
`mesh.isPickable = false` keeps floors and decorations out of picking.

## Motion and reduced motion
`motion.js` (in `references/babylonjs/references/motion.md`, [tested]) gives three helpers used below: `addTurntable` (an `Animation`
on `rotation.y` started with `scene.beginAnimation`, which needs `import "@babylonjs/core/Animations/animatable"`),
`addFloat` (a time-based `scene.onBeforeRenderObservable` update) and `followReducedMotion` (a `matchMedia`
listener). Under reduced motion pause both, keep drag and keys, and set `camera.inertia = 0`.

## Lifecycle: resize, pause off-screen, dispose
```js
// file: lifecycle.js
export function manageLifecycle(engine, scene, canvas) {
  let visible = true;
  let running = false;
  const renderFrame = () => scene.render();
  const update = () => {
    const shouldRun = visible && document.visibilityState === "visible";
    if (shouldRun && !running) engine.runRenderLoop(renderFrame);
    if (!shouldRun && running) engine.stopRenderLoop(renderFrame);
    running = shouldRun;
  };
  const io = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    update();
  }, { rootMargin: "200px" });
  io.observe(canvas);
  const ro = new ResizeObserver(() => engine.resize());
  ro.observe(canvas);
  document.addEventListener("visibilitychange", update);
  update();
  return {
    get running() { return running; },
    dispose() {
      io.disconnect();
      ro.disconnect();
      document.removeEventListener("visibilitychange", update);
      engine.stopRenderLoop();
      scene.dispose();
      engine.dispose(); // frees the GL context; browsers allow only ~16 live contexts per page
    },
  };
}
```
- Babylon keeps rendering off-screen: `engine.renderEvenInBackground` defaults to `true` [code] and nothing watches
  the viewport. The observers above stop the loop off-screen and in hidden tabs [tested].
- `engine.resize()` reads the canvas CSS size; size the canvas in CSS (`width: 100%; aspect-ratio: 16/10`).
- React/Vue: mount in the effect, `dispose()` in its cleanup. `mountViewer` is async, so in the cleanup set a
  `cancelled` flag and dispose the result when it resolves late (strict mode mounts twice) [untested].

## Putting it together (and accessibility)
```html
<!-- file: viewer.html -->
<figure class="viewer">
  <canvas id="viewer-canvas" aria-label="3D model of the gold knot sculpture"
          aria-describedby="viewer-help"></canvas>
  <figcaption id="viewer-help">Drag or use the arrow keys to turn the model. Press + or − to zoom.</figcaption>
  <div class="viewer-fallback" hidden>
    <img src="knot-poster.jpg" alt="Gold knot sculpture on a dark floor" width="800" height="500" loading="lazy">
  </div>
</figure>
```
```js
// file: main.js
import { createEngine } from "./engine.js";
import { createScene } from "./scene.js";
import { onMeshTap } from "./picking.js";
import { addTurntable, addFloat, followReducedMotion } from "./motion.js";
import { manageLifecycle } from "./lifecycle.js";

export async function mountViewer(canvas, { envUrl, onSelect } = {}) {
  let engine;
  try {
    engine = await createEngine(canvas);
  } catch {
    canvas.hidden = true; // no WebGL: show the poster image instead
    canvas.parentElement.querySelector(".viewer-fallback").hidden = false;
    return null;
  }
  const { scene, camera, product } = createScene(engine, canvas, { envUrl });
  const offTap = onMeshTap(scene, product, () => onSelect?.(product.name));
  const turntable = addTurntable(scene, product);
  const float = addFloat(scene, product);
  const offMotion = followReducedMotion((reduce) => {
    if (reduce) { turntable.pause(); float.pause(); } else { turntable.restart(); float.resume(); }
    camera.inertia = reduce ? 0 : 0.9;
  });
  const life = manageLifecycle(engine, scene, canvas);
  return {
    engine, scene, camera, product, turntable, life,
    dispose() { offTap(); offMotion(); float.dispose(); life.dispose(); },
  };
}
```
- The canvas is focusable (`canvasTabIndex: 0`), named by `aria-label`, and explained by visible text. Keyboard users
  get arrow keys and `+`/`-` from `attachControl` [tested]. Any choice made by clicking a mesh (pick a colour, open a
  hotspot) also needs a real `<button>` outside the canvas.
- Screen-reader twins for meshes exist in the separate `@babylonjs/accessibility` package
  (`HTMLTwinRenderer.Render(scene)`, `mesh.accessibilityTag = { description }`) [docs, untested].
- No WebGL: the poster shows [tested]. A lost context fires `engine.onContextLostObservable` [code, untested].

## Loading glTF
`@babylonjs/loaders` 9.x registers loaders with `registerBuiltInLoaders()` from `@babylonjs/loaders/dynamic`; each
format downloads only when first used [docs]. Load with the module function `ImportMeshAsync(url, scene)`;
`SceneLoader.ImportMeshAsync` is deprecated [code]. Tested example and framing: `references/babylonjs/references/environment-and-models.md`.

## Adaptive quality
Start at DPR ≤ 2; raise the hardware scaling level while FPS stays low, lower it when FPS recovers
(`stepQuality` in `references/babylonjs/references/performance.md` [tested]). Then freeze static materials and world matrices,
set `scene.skipPointerMovePicking = true` without hover effects, and instance repeated meshes.

## Inspector: development only
`@babylonjs/inspector` 8.49+ is Inspector V2; `scene.debugLayer.show()` still works through a compatibility layer
[docs]. Load it only in development, with a dynamic import inside `if (import.meta.env.DEV)` that imports
`@babylonjs/core/Debug/debugLayer` and `@babylonjs/inspector`, then calls `scene.debugLayer.show()`. It is large
(React, Fluent UI); never let it reach the production bundle [untested: the package was not installed here].

## Bundle size (esbuild, minified, measured)
`main.js` with deep imports: **1478 kB minified, 408 kB gzip** initial, plus lazy chunks (`.env` loader, shaders,
WebGPU) [tested]. Seven classes from the root barrel: 7394 kB / 1864 kB. Table: `references/babylonjs/references/imports-and-bundles.md`.
Load the viewer with `import()` when the section nears the viewport, behind a poster image.

## Checklist
- Deep or pure imports only; the side-effect import (or `Register…()`) for every augmented method.
- `canvasTabIndex: 0`, `aria-label`, visible instructions, a button for every pick action, a poster fallback.
- Camera radius and beta limits; wheel input removed when the canvas sits in a scrolling page.
- DPR capped; render loop stopped off-screen and in hidden tabs; `engine.dispose()` on unmount.
- Turntable and float paused under `prefers-reduced-motion`.
- Metals have an `.env` environment; hosted yourself.
- Inspector loaded only in development.
