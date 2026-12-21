# Environment lighting and glTF models

## The `.env` environment
- `CubeTexture.CreateFromPrefilteredData(url, scene)` loads a prefiltered `.env` file and is the fastest way to
  light PBR materials [code, tested]. Assign it to `scene.environmentTexture`; scale with
  `scene.environmentIntensity` (0.6–1.2 is a normal range).
- In 9.40 the `.env` loader is fetched with a dynamic `import()` the first time a `.env` URL is used
  (`Materials/Textures/Loaders/textureLoaderManager.js`) [code]. No side-effect import is needed [tested], but the
  bundler must emit the extra chunk and the server must serve it.
- `scene.createDefaultEnvironment()` (needs `import "@babylonjs/core/Helpers/sceneHelpers"`) downloads Babylon's
  default `environmentSpecular.env` from `assets.babylonjs.com` [code]. Do not depend on a third-party asset host in
  production: copy an `.env` you have the right to use into your own `public/` folder.
- To make an `.env`: start from an `.hdr` you are licensed to use (for example a CC0 HDRI), and convert it with
  Babylon's IBL tooling. `CreateEnvTextureAsync(cubeTexture)` in `@babylonjs/core/Misc/environmentTextureTools`
  writes the bytes of any loaded HDR cube texture [code]; the test suite uses it to make its fixture from an
  unfiltered reflection-probe capture, which is fine for a test but not a correctly prefiltered production file.
- A background that matches the lighting: `scene.createDefaultSkybox(scene.environmentTexture, true, 100, 0.3)`
  (needs the `sceneHelpers` import) [code, untested]. For a product page, a flat `clearColor` usually looks cleaner.

## Loading glTF / GLB
```js
// file: model.js
import { ImportMeshAsync } from "@babylonjs/core/Loading/sceneLoader";
import { registerBuiltInLoaders } from "@babylonjs/loaders/dynamic";

registerBuiltInLoaders(); // registers every format; each loader downloads on first use

export async function loadModel(scene, camera, url) {
  const result = await ImportMeshAsync(url, scene);
  const root = result.meshes[0]; // "__root__": flips glTF's right-handed axes into Babylon's left-handed space
  const { min, max } = root.getHierarchyBoundingVectors(true);
  const size = max.subtract(min).length();
  camera.setTarget(min.add(max).scale(0.5));
  camera.radius = size * 1.4;
  camera.lowerRadiusLimit = size * 0.7;
  camera.upperRadiusLimit = size * 3;
  result.animationGroups.forEach((group) => group.stop()); // glTF clips auto-play; start them when you mean to
  return result;
}
```
- `ImportMeshAsync(source, scene, options)` returns `{ meshes, transformNodes, animationGroups, skeletons,
  lights, geometries, particleSystems }` [code]. The options object takes `rootUrl`, `pluginExtension` (needed when
  the URL has no file extension, e.g. `".glb"` for a blob URL) and `pluginOptions` [docs].
- Also exported: `AppendSceneAsync`, `LoadAssetContainerAsync` (load now, `container.addAllToScene()` later) and
  `LoadSceneAsync` [docs]. The `SceneLoader.*Async` statics still exist but are marked deprecated [code].
- Static alternative: `import "@babylonjs/loaders/glTF"` registers only glTF and bundles it eagerly [docs].
- Imported meshes carry a `rotationQuaternion`; set it to `null` before you animate `rotation` [docs].
- Compress models: Draco or Meshopt geometry and KTX2 textures. Draco and KTX2 decoders download from Babylon's CDN
  by default; self-host them for production (`DracoDecoder.DefaultConfiguration`, `KhronosTextureContainer2`)
  [untested].
- Show a poster or a progress text while loading; a 5 MB GLB on a phone takes seconds.
