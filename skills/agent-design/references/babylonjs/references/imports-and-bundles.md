# Imports, side effects and bundle size

## Three import styles in 9.x
| Style | Example | Tree-shaking | Side effects |
|---|---|---|---|
| Root barrel | `import { Scene } from "@babylonjs/core"` | poor | all run |
| Legacy namespace | `import * as BABYLON from "@babylonjs/core/Legacy/legacy"` | none | all run |
| Deep imports | `import { Scene } from "@babylonjs/core/scene"` | good | each file runs its own |
| Pure barrel | `import { Scene, RegisterRay } from "@babylonjs/core/pure"` | best | none; you call `Register…()` |

Sources: https://doc.babylonjs.com/setup/frameworkPackages/es6Support,
https://doc.babylonjs.com/setup/frameworkPackages/es6Support/treeShaking and its child pages.

- Deep imports are the style in `SKILL.md`. Most deep files in 9.40 are wrappers: they re-export `<file>.pure.js`
  and call its `Register…()` function [code]. That is why importing a file "for its side effect" works.
- Missing side effects show up as `TypeError: scene.pick is not a function`, as an error that says
  "X needs to be imported before as it contains a side-effect required by your code", or as black materials after
  loading a serialized scene [docs].
- Development helpers [docs, untested]: `CheckMissingImports()` from `@babylonjs/core/Misc/checkMissingImports`
  lists unregistered side-effect modules; `SetMissingSideEffectWarningsEnabled(true)` from
  `@babylonjs/core/Misc/devTools` logs each missing stub once. Neither belongs in production.
- Both `RegisterPBRMaterial` and `RegisterPbrMaterial` exist in 9.40 [code]. `RegisterPbrMaterial` is the one the
  deep `pbrMaterial.js` wrapper calls; the docs list `RegisterPBRMaterial` for deserialization.

## Pure barrel example
```js
// file: pure-scene.js
import {
  Engine, Scene, ArcRotateCamera, HemisphericLight, Vector3, Color3, Color4,
  CreateSphere, PBRMaterial, PointerEventTypes,
  RegisterStandardEngineExtensions, RegisterRay,
} from "@babylonjs/core/pure";

RegisterStandardEngineExtensions(); // textures, alpha, render targets, uniform buffers; call before new Engine()
RegisterRay();                      // picking

export function createPureScene(canvas, onPick) {
  const engine = new Engine(canvas, true, { canvasTabIndex: 0 });
  const scene = new Scene(engine);
  scene.clearColor = new Color4(0.06, 0.07, 0.09, 1);
  const camera = new ArcRotateCamera("camera", -Math.PI / 2, 1.2, 5, Vector3.Zero(), scene);
  camera.lowerRadiusLimit = 3;
  camera.upperRadiusLimit = 8;
  camera.attachControl(canvas, true);
  new HemisphericLight("sky", new Vector3(0, 1, 0), scene);
  const ball = CreateSphere("ball", { diameter: 2, segments: 32 }, scene);
  const mat = new PBRMaterial("ball-m", scene);
  mat.albedoColor = new Color3(0.85, 0.3, 0.2);
  mat.metallic = 0;
  mat.roughness = 0.5;
  ball.material = mat;
  scene.onPointerObservable.add((info) => {
    if (info.type === PointerEventTypes.POINTERTAP && info.pickInfo?.pickedMesh === ball) onPick?.(ball.name);
  });
  engine.runRenderLoop(() => scene.render());
  return { engine, scene, camera, ball };
}
```
- Call `Register…()` functions once, at the top of the entry module, before any engine exists. They are idempotent.
- The pure barrel and deep imports can be mixed: a deep import simply runs its own registration.
- The loaders package has its own `@babylonjs/loaders/pure`; with the pure core, the glTF loader also needs
  `RegisterEnginesExtensionsEngineRawTexture()` [docs, untested].

## Measured bundle sizes
esbuild 0.28, `bundle: true, minify: true, format: "esm", splitting: true`, @babylonjs/core 9.40.0. Gzip with
Python's `gzip` at level 9. Lazy chunks (the `.env` loader, glTF loader, WebGPU engine) load only when used.

| Entry | What it contains | Initial load, minified | Gzip | Lazy chunks |
|---|---|---|---|---|
| viewer | `main.js` from SKILL.md: engine, scene, PBR, `.env`, picking, animation, lifecycle | 1478 kB | 408 kB | 32 |
| test harness | viewer + `model.js` (loaders registry) + `quality.js` | 1504 kB | 417 kB | 90 |
| pure barrel | `pure-scene.js` above: sphere, camera, light, PBR, picking | 1433 kB | 394 kB | 31 |
| root barrel | `Engine, Scene, ArcRotateCamera, HemisphericLight, Vector3, CreateSphere, PBRMaterial` from `@babylonjs/core` | 7394 kB | 1864 kB | 443 |

- The root barrel costs about 5× the deep-import viewer for fewer features. Never use it in a site.
- The pure barrel was only 3% smaller than the deep-import viewer here, for a smaller scene. Most of the 1.4 MB is
  the engine, scene, PBR material and shader code that any lit scene needs. Pick the pure barrel for its explicit
  registration, not for a big size win.
- Registering loaders with `registerBuiltInLoaders()` plus `quality.js` added 26 kB minified to the first load; the glTF loader
  itself stays lazy until the first `.gltf`/`.glb` request.

## Keep it out of the first load
- Render a poster `<img>` in the HTML. Import the viewer module with `import()` when an IntersectionObserver
  says the section is within one viewport of the screen, or on the first tap.
- Prefer `@babylonjs/core` over the UMD `babylonjs` package in any bundled site; the UMD build is not tree-shakeable.
