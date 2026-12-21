// Test harness: imports the code blocks extracted from SKILL.md (build/src/*.js) and exposes them to Playwright.
import { createView, hasWebGL } from './src/view.js';
import { mountGradient } from './src/gradient.js';
import { mountImage } from './src/image.js';
import { mountCube } from './src/cube.js';

// Render one frame and read a grid of pixels in the same task (preserveDrawingBuffer is off).
function sample(view) {
  view.render();
  const gl = view.gl;
  const w = gl.drawingBufferWidth, h = gl.drawingBufferHeight;
  const out = [];
  const px = new Uint8Array(4);
  for (let iy = 1; iy <= 5; iy++) {
    for (let ix = 1; ix <= 5; ix++) {
      gl.readPixels(Math.floor((w * ix) / 6), Math.floor((h * iy) / 6), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
      out.push(...px);
    }
  }
  return out;
}

window.T = { createView, hasWebGL, mountGradient, mountImage, mountCube, sample };
