// Test glue for the pure-barrel example in references/imports-and-bundles.md.
import { createPureScene } from "./examples/pure-scene.js";

const P = (window.P = { picked: [] });
P.run = async () => {
  const canvas = document.getElementById("viewer-canvas");
  const r = createPureScene(canvas, (name) => P.picked.push(name));
  P.r = r;
  await new Promise((res) => r.scene.executeWhenReady(res));
  r.scene.render();
  const c = document.createElement("canvas");
  c.width = 64; c.height = 40;
  const ctx = c.getContext("2d");
  ctx.drawImage(canvas, 0, 0, 64, 40);
  const d = ctx.getImageData(0, 0, 64, 40).data;
  let red = 0;
  for (let i = 0; i < d.length; i += 4) if (d[i] > 80 && d[i] > d[i + 2] + 30) red++;
  const rect = canvas.getBoundingClientRect();
  return { red, meshes: r.scene.meshes.map((m) => m.name), center: { x: rect.left + rect.width / 2, y: rect.top + rect.height / 2 } };
};
