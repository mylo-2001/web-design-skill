// Test glue only. The modules under ./examples/ are written by run.py from the code blocks in SKILL.md and
// references/*.md, so the test runs the published code, not a copy of it.
import { mountViewer } from "./examples/main.js";
import { createEngine } from "./examples/engine.js";
import { loadModel } from "./examples/model.js";
import { stepQuality, autoQuality } from "./examples/quality.js";
import { PBRMaterial } from "@babylonjs/core/Materials/PBR/pbrMaterial";

const T = (window.T = { selected: [], errors: [] });

// Copy the WebGL canvas into a 2D canvas right after a render (no preserveDrawingBuffer needed).
T.sample = (scene, canvas) => {
  scene.render();
  const c = document.createElement("canvas");
  c.width = 64;
  c.height = 40;
  const ctx = c.getContext("2d");
  ctx.drawImage(canvas, 0, 0, 64, 40);
  const d = ctx.getImageData(0, 0, 64, 40).data;
  const colors = new Set();
  let warm = 0;
  for (let i = 0; i < d.length; i += 4) {
    colors.add(`${d[i] >> 3},${d[i + 1] >> 3},${d[i + 2] >> 3}`);
    if (d[i] > 90 && d[i] > d[i + 2] + 30) warm++; // gold-ish pixels of the product
  }
  return { distinct: colors.size, warm };
};

T.mount = async (opts = {}) => {
  const canvas = document.getElementById("viewer-canvas");
  const v = await mountViewer(canvas, { envUrl: opts.envUrl, onSelect: (name) => T.selected.push(name) });
  T.v = v;
  if (!v) return { mounted: false, fallbackVisible: !document.querySelector(".viewer-fallback").hidden };
  await new Promise((r) => v.scene.executeWhenReady(r));
  return {
    mounted: true,
    isWebGPU: v.engine.isWebGPU,
    meshes: v.scene.meshes.map((m) => m.name),
    lights: v.scene.lights.map((l) => `${l.name}:${l.getClassName()}`),
    productMaterial: v.product.material.getClassName(),
    allPbr: v.scene.meshes.every((m) => m.material instanceof PBRMaterial),
    envReady: !!v.scene.environmentTexture && v.scene.environmentTexture.isReady(),
    hwLevel: v.engine.getHardwareScalingLevel(),
    tabIndex: canvas.tabIndex,
    wheelInput: !!v.camera.inputs.attached.mousewheel,
    keyboardInput: !!v.camera.inputs.attached.keyboard,
    inertia: v.camera.inertia,
  };
};

T.waitEnv = async () => {
  const env = T.v.scene.environmentTexture;
  for (let i = 0; i < 100 && !env.isReady(); i++) await new Promise((r) => setTimeout(r, 50));
  return env.isReady();
};

// Find a CSS-pixel point on the canvas where a ray hits the product.
T.findProductPoint = () => {
  const { scene, product, engine } = T.v;
  const canvas = engine.getRenderingCanvas();
  const rect = canvas.getBoundingClientRect();
  for (let y = 0.15; y < 0.9; y += 0.02) {
    for (let x = 0.3; x < 0.7; x += 0.02) {
      const px = rect.width * x;
      const py = rect.height * y;
      const hit = scene.pick(px, py);
      if (hit.hit && hit.pickedMesh === product) return { x: rect.left + px, y: rect.top + py };
    }
  }
  return null;
};

T.state = () => {
  const { camera, product, engine, life } = T.v;
  return {
    alpha: camera.alpha, beta: camera.beta, radius: camera.radius,
    rotY: product.rotation.y, posY: product.position.y,
    frameId: engine.frameId, running: life.running,
    canvasW: engine.getRenderingCanvas().width, renderW: engine.getRenderWidth(),
    tabIndex: engine.getRenderingCanvas().tabIndex, active: document.activeElement?.id || null,
    scrollY: window.scrollY,
  };
};

T.forceCamera = async (props) => {
  Object.assign(T.v.camera, props);
  for (let i = 0; i < 3; i++) T.v.scene.render();
  return T.state();
};

T.hideTab = (hidden) => {
  Object.defineProperty(document, "visibilityState", { configurable: true, get: () => (hidden ? "hidden" : "visible") });
  document.dispatchEvent(new Event("visibilitychange"));
};

T.quality = () => {
  const e = T.v.engine;
  const start = e.getHardwareScalingLevel();
  const down = [stepQuality(e, 20), stepQuality(e, 20), stepQuality(e, 20), stepQuality(e, 20)];
  const up = [];
  for (let i = 0; i < 10; i++) up.push(stepQuality(e, 60));
  const stop = autoQuality(e, {}, 50);
  stop();
  return { start, down, up };
};

T.loadModel = async (url) => {
  const { scene, camera } = T.v;
  const r = await loadModel(scene, camera, url);
  return {
    meshes: r.meshes.map((m) => m.name),
    groups: r.animationGroups.length,
    target: camera.target.asArray(),
    radius: camera.radius,
    lower: camera.lowerRadiusLimit,
    upper: camera.upperRadiusLimit,
    boxMaterial: scene.getMeshByName("Cube")?.material?.getClassName() ?? null,
  };
};

T.dispose = () => {
  const { engine, scene } = T.v;
  const before = engine.frameId;
  T.v.dispose();
  return { engineDisposed: engine.isDisposed, sceneDisposed: scene.isDisposed, loops: engine.activeRenderLoops.length, before };
};

T.webgpuProbe = async () => {
  const c = document.createElement("canvas");
  c.width = 32;
  c.height = 32;
  document.body.appendChild(c);
  const e = await createEngine(c, { preferWebGPU: true });
  const out = { hasNavigatorGpu: "gpu" in navigator, isWebGPU: e.isWebGPU };
  e.dispose();
  c.remove();
  return out;
};
