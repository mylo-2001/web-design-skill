// Test fixture only: bakes a small studio-like .env from a reflection probe so the test needs no downloaded asset.
// The probe's mip chain is not roughness-prefiltered, so this is not a production-quality environment.
import { Engine } from "@babylonjs/core/Engines/engine";
import { Scene } from "@babylonjs/core/scene";
import { Vector3 } from "@babylonjs/core/Maths/math.vector";
import { Color3, Color4 } from "@babylonjs/core/Maths/math.color";
import { CreatePlane } from "@babylonjs/core/Meshes/Builders/planeBuilder";
import { StandardMaterial } from "@babylonjs/core/Materials/standardMaterial";
import { ReflectionProbe } from "@babylonjs/core/Probes/reflectionProbe";
import { FreeCamera } from "@babylonjs/core/Cameras/freeCamera";
import { CreateEnvTextureAsync } from "@babylonjs/core/Misc/environmentTextureTools";

window.bakeEnv = async () => {
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 64;
  document.body.appendChild(canvas);
  const engine = new Engine(canvas, false);
  const scene = new Scene(engine);
  scene.clearColor = new Color4(0.12, 0.13, 0.16, 1);
  new FreeCamera("cam", new Vector3(0, 0, -1), scene); // scene.render() needs an active camera
  const boxes = [];
  const softbox = (name, pos, color) => {
    const p = CreatePlane(name, { size: 6 }, scene);
    p.position = pos;
    p.lookAt(Vector3.Zero());
    const m = new StandardMaterial(name + "-m", scene);
    m.emissiveColor = color;
    m.disableLighting = true;
    m.backFaceCulling = false;
    p.material = m;
    boxes.push(p);
  };
  softbox("top", new Vector3(0, 8, 0), new Color3(1, 1, 1));
  softbox("key", new Vector3(-8, 3, -4), new Color3(1, 0.92, 0.8));
  softbox("rim", new Vector3(8, 2, 5), new Color3(0.6, 0.7, 1));
  const probe = new ReflectionProbe("bake", 128, scene, true, true);
  probe.renderList.push(...boxes);
  await new Promise((r) => scene.executeWhenReady(r));
  scene.render();
  scene.render();
  const buffer = await CreateEnvTextureAsync(probe.cubeTexture, { imageType: "image/png" });
  const bytes = new Uint8Array(buffer);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  engine.dispose();
  return btoa(bin);
};
