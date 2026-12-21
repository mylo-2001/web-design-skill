# OGL

OGL wraps WebGL in a few small classes. You still write every shader yourself: there are no built-in materials,
lights or tone mapping. Library: https://github.com/oframe/ogl (Unlicense, public domain). Examples:
https://oframe.github.io/ogl/examples/. Version checked: npm `ogl` 1.0.11, ES modules only (`"type": "module"`).

Install: `npm i ogl`, then `import { Renderer, Program, Mesh } from 'ogl'`. Without a bundler, import from a pinned
CDN URL such as `https://cdn.jsdelivr.net/npm/ogl@1.0.11/src/index.js` (never an unpinned URL).

## The core classes

| Class | What it does |
|---|---|
| `new Renderer({ dpr, alpha, antialias, webgl })` | Makes canvas + context (`renderer.gl`, `gl.canvas`). WebGL2, else WebGL1. |
| `renderer.setSize(w, h)` | Sets canvas pixels to `w * dpr` x `h * dpr` and writes `style.width/height` in px. |
| `renderer.render({ scene, camera })` | Draws `scene` (a `Mesh` or a `Transform` tree). `camera` is optional. |
| `new Camera(gl, { fov, near, far })` | Perspective by default; `camera.perspective({ aspect })` after resize. |
| `new Transform()` | A scene-graph node: `position`, `rotation`, `scale`, `setParent()`, `addChild()`. |
| `new Geometry(gl, { position: { size, data } })` | Typed-array attributes. Ready-made: `Triangle`, `Plane`, `Box`, `Sphere`. |
| `new Program(gl, { vertex, fragment, uniforms })` | Compiles one shader pair. Uniforms are `{ name: { value } }`. |
| `new Mesh(gl, { geometry, program })` | Geometry plus program; extends `Transform`. |
| `new Texture(gl, { image })` | GPU texture. Set `texture.image = img` later; it uploads on the next draw. |

`Triangle` is one triangle larger than the screen (positions `-1..3`, uv `0..2`): use it for every full-screen
shader instead of a two-triangle plane.

## A reusable view: size, loop, pause, reduced motion, fallback, cleanup

Every effect below goes through this one helper. Give the container a real size in CSS.

<!-- file: view.js -->
```js
import { Renderer } from 'ogl';

const DPR_CAP = 2; // 3x phones would render 2.25x more pixels for no visible gain

export function hasWebGL() {
  const probe = document.createElement('canvas');
  const gl = probe.getContext('webgl2') || probe.getContext('webgl');
  gl?.getExtension('WEBGL_lose_context')?.loseContext(); // free the probe context at once
  return Boolean(gl);
}

export function createView(container, { setup, frame, resize }) {
  if (!hasWebGL()) {
    container.classList.add('no-webgl'); // CSS shows a poster image or gradient instead
    return null;
  }
  const renderer = new Renderer({ dpr: Math.min(devicePixelRatio, DPR_CAP), alpha: true });
  const gl = renderer.gl;
  gl.canvas.setAttribute('aria-hidden', 'true');
  gl.canvas.style.display = 'block';
  container.appendChild(gl.canvas);

  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let raf = 0, last = 0, time = 0, onScreen = true;
  const draw = () => { frame?.(state, time); renderer.render({ scene: state.scene, camera: state.camera }); };
  const invalidate = () => { if (!raf) draw(); }; // redraw once when not animating (texture loaded, resize)
  const state = setup(gl, { renderer, invalidate });

  const tick = (now) => {
    raf = requestAnimationFrame(tick);
    time += Math.min((now - (last || now)) / 1000, 0.1); // no jump after a pause
    last = now;
    draw();
  };
  const update = () => {
    const shouldRun = onScreen && !document.hidden && !reduce.matches;
    if (shouldRun && !raf) { last = 0; raf = requestAnimationFrame(tick); }
    if (!shouldRun && raf) { cancelAnimationFrame(raf); raf = 0; }
  };
  const onResize = () => {
    const { width, height } = container.getBoundingClientRect();
    renderer.dpr = Math.min(devicePixelRatio, DPR_CAP);
    renderer.setSize(Math.max(1, Math.round(width)), Math.max(1, Math.round(height)));
    resize?.(state, gl.canvas.width, gl.canvas.height);
    invalidate();
  };
  const ro = new ResizeObserver(onResize);
  const io = new IntersectionObserver(([entry]) => { onScreen = entry.isIntersecting; update(); });
  const onLost = (e) => { e.preventDefault(); cancelAnimationFrame(raf); raf = 0; }; // see Performance rules
  ro.observe(container);
  io.observe(container);
  document.addEventListener('visibilitychange', update);
  reduce.addEventListener('change', update);
  gl.canvas.addEventListener('webglcontextlost', onLost);
  onResize(); // first frame, also the still frame for reduced motion
  update();

  return {
    gl, renderer, state,
    get running() { return raf !== 0; },
    render: draw,
    destroy() {
      cancelAnimationFrame(raf); raf = 0;
      ro.disconnect(); io.disconnect();
      document.removeEventListener('visibilitychange', update);
      reduce.removeEventListener('change', update);
      gl.canvas.removeEventListener('webglcontextlost', onLost);
      state.dispose?.();
      gl.getExtension('WEBGL_lose_context')?.loseContext();
      gl.canvas.remove();
    },
  };
}
```

## Full-screen fragment shader

<!-- file: gradient.js -->
```js
import { Program, Mesh, Triangle, Vec2 } from 'ogl';
import { createView } from './view.js';

export const vertex = /* glsl */ `
  attribute vec2 position; attribute vec2 uv; varying vec2 vUv;
  void main() { vUv = uv; gl_Position = vec4(position, 0.0, 1.0); }
`;
const fragment = /* glsl */ `
  precision highp float;
  uniform float uTime;
  uniform vec2 uResolution;
  varying vec2 vUv;
  void main() {
    vec2 p = (gl_FragCoord.xy - 0.5 * uResolution) / uResolution.y;
    float r = length(p);
    vec3 col = 0.55 + 0.45 * cos(uTime * 0.6 + r * 6.0 + vec3(0.0, 2.0, 4.0));
    gl_FragColor = vec4(col, 1.0);
  }
`;

export function mountGradient(container) {
  return createView(container, {
    setup(gl) {
      const geometry = new Triangle(gl);
      const program = new Program(gl, {
        vertex, fragment, depthTest: false,
        uniforms: { uTime: { value: 0 }, uResolution: { value: new Vec2(1, 1) } },
      });
      return {
        scene: new Mesh(gl, { geometry, program }), program,
        dispose() { program.remove(); geometry.remove(); },
      };
    },
    frame(s, t) { s.program.uniforms.uTime.value = t; },
    resize(s, w, h) { s.program.uniforms.uResolution.value.set(w, h); }, // drawing-buffer pixels
  });
}
```

## Image distortion that follows the pointer

The texture starts as one empty pixel and uploads itself when `image` is set. Serve the image from the same origin or
with CORS headers (`crossOrigin = 'anonymous'`), or WebGL refuses it.

<!-- file: image.js -->
```js
import { Program, Mesh, Triangle, Texture, Vec2 } from 'ogl';
import { createView } from './view.js';
import { vertex } from './gradient.js'; // the same full-screen vertex shader
const fragment = /* glsl */ `
  precision highp float;
  uniform sampler2D uImage;
  uniform vec2 uMouse;      // 0..1, origin bottom-left
  uniform float uStrength;  // 0 at rest, 1 on hover
  uniform vec2 uCover;      // scales uv so the image covers the box (object-fit: cover)
  varying vec2 vUv;
  void main() {
    vec2 uv = (vUv - 0.5) * uCover + 0.5;
    vec2 d = vUv - uMouse;
    float falloff = smoothstep(0.35, 0.0, length(d));
    uv -= d * falloff * 0.25 * uStrength;
    gl_FragColor = texture2D(uImage, uv);
  }
`;

export function mountImage(container, src) {
  const target = { x: 0.5, y: 0.5, strength: 0 };
  return createView(container, {
    setup(gl, { invalidate }) {
      const texture = new Texture(gl, { generateMipmaps: false }); // no mips: works for any image size on WebGL1
      const program = new Program(gl, {
        vertex, fragment, depthTest: false,
        uniforms: {
          uImage: { value: texture }, uMouse: { value: new Vec2(0.5, 0.5) },
          uStrength: { value: 0 }, uCover: { value: new Vec2(1, 1) },
        },
      });
      const geometry = new Triangle(gl);
      const img = new Image();
      img.crossOrigin = 'anonymous';
      img.onload = () => { texture.image = img; fitCover(); invalidate(); };
      img.src = src;
      const fitCover = () => {
        if (!img.naturalWidth) return;
        const box = gl.canvas.width / gl.canvas.height, pic = img.naturalWidth / img.naturalHeight;
        program.uniforms.uCover.value.set(box > pic ? 1 : box / pic, box > pic ? pic / box : 1);
      };
      const onMove = (e) => {
        const r = container.getBoundingClientRect();
        target.x = (e.clientX - r.left) / r.width;
        target.y = 1 - (e.clientY - r.top) / r.height;
        target.strength = 1;
      };
      const onLeave = () => { target.strength = 0; };
      container.addEventListener('pointermove', onMove);
      container.addEventListener('pointerleave', onLeave);
      return {
        scene: new Mesh(gl, { geometry, program }), program, fitCover,
        dispose() {
          container.removeEventListener('pointermove', onMove);
          container.removeEventListener('pointerleave', onLeave);
          gl.deleteTexture(texture.texture); // Texture has no remove() in 1.0.11
          program.remove(); geometry.remove();
        },
      };
    },
    frame(s) {
      const u = s.program.uniforms; // ease toward the pointer: 12% of the gap per frame
      u.uMouse.value.x += (target.x - u.uMouse.value.x) * 0.12;
      u.uMouse.value.y += (target.y - u.uMouse.value.y) * 0.12;
      u.uStrength.value += (target.strength - u.uStrength.value) * 0.12;
    },
    resize(s) { s.fitCover(); },
  });
}
```

With reduced motion the loop never starts, so the image stays still and undistorted: that is the intended fallback.

## A small 3D scene

<!-- file: cube.js -->
```js
import { Camera, Transform, Box, Program, Mesh } from 'ogl';
import { createView } from './view.js';

const vertex = /* glsl */ `
  attribute vec3 position; attribute vec3 normal;
  uniform mat4 modelViewMatrix; uniform mat4 projectionMatrix; uniform mat3 normalMatrix;
  varying vec3 vNormal;
  void main() {
    vNormal = normalize(normalMatrix * normal);
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;
const fragment = /* glsl */ `
  precision highp float;
  varying vec3 vNormal;
  void main() {
    float light = dot(vNormal, normalize(vec3(0.4, 0.8, 0.6))) * 0.5 + 0.5;
    gl_FragColor = vec4(vec3(0.95, 0.45, 0.2) * light, 1.0);
  }
`;

export function mountCube(container) {
  return createView(container, {
    setup(gl) {
      const camera = new Camera(gl, { fov: 35 });
      camera.position.set(0, 1, 5);
      camera.lookAt([0, 0, 0]);
      const scene = new Transform();
      const geometry = new Box(gl);
      const program = new Program(gl, { vertex, fragment });
      const cube = new Mesh(gl, { geometry, program });
      cube.setParent(scene);
      return { scene, camera, cube, dispose() { program.remove(); geometry.remove(); } };
    },
    frame(s, t) { s.cube.rotation.y = t * 0.8; s.cube.rotation.x = t * 0.5; },
    resize(s, w, h) { s.camera.perspective({ aspect: w / h }); },
  });
}
```

Use it: `const view = mountGradient(document.querySelector('.hero-bg'))`; on route change or unmount call
`view?.destroy()`. `null` means no WebGL; the container then has the `no-webgl` class for a CSS fallback.

## Performance rules

- Cap DPR at 2 (1.5 for full-screen shaders on low-end phones). Pixel count drives the fragment cost.
- One `Renderer` per page where possible. Browsers allow about 16 live contexts; old ones get dropped.
- Stop the loop when the canvas is off-screen or the tab is hidden (done above). Never run an empty rAF.
- Change uniforms, not programs. Creating a `Program` compiles shaders; do it once in setup.
- Set `generateMipmaps: false` for textures that are never minified, and size images to the box (2x at most).
- Keep `antialias` off for full-screen shaders; it costs memory and does nothing for them.
- Many copies of one mesh: use `InstancedMesh` or an instanced attribute, not one `Mesh` each.

## Where agents get OGL wrong (three.js habits)

- There are no materials. `new Mesh(gl, { geometry, program })` needs your own GLSL; `MeshStandardMaterial` and
  lights do not exist. `NormalProgram` is the only ready-made program (debug normals).
- Every constructor takes `gl` first: `new Program(gl, {...})`, `new Box(gl)`. `Transform` is the exception.
- Uniforms are always `{ value }` objects. A missing one only logs a `console.warn` per frame (capped at 100).
- Shader compile and link errors are `console.warn`, not exceptions. Watch the console; a blank canvas is the only
  other sign.
- Matrix uniforms (`modelViewMatrix`, `projectionMatrix`, `normalMatrix`, `cameraPosition`) are filled only when a
  `camera` is passed to `render()`. Without a camera, the vertex shader must not use them.
- Geometry attributes are named by you; `Box`, `Plane`, `Sphere` provide `position`, `normal` and `uv`.
- `renderer.setSize()` writes inline `width`/`height` px on the canvas. Size the container, not the canvas.
- No `dispose()` on the renderer. Clean up with `program.remove()`, `geometry.remove()`,
  `gl.deleteTexture(texture.texture)` and `WEBGL_lose_context`, as in `destroy()` above.
- If no context can be made, `new Renderer()` logs an error and then throws a `TypeError`. Check first
  (`hasWebGL()`), do not rely on a try/catch alone.
- The default context is WebGL2, but GLSL ES 1.00 shaders (`attribute`, `varying`, `gl_FragColor`) work in it.
  Start a shader with `#version 300 es` only if you also write `in`/`out` and provide a WebGL1 fallback.
- Textures flip Y by default (`flipY: true`), so `uv (0,0)` is the image's bottom-left, as in three.js.

## When not to use OGL

- glTF models with PBR lights, shadows and a post-processing stack: three.js has the tooling and docs.
- A static gradient, blur or simple parallax: CSS is cheaper and needs no fallback.
- Ready-made animated backgrounds without writing GLSL: the `vanta` skill.
