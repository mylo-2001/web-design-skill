# Background effects - technique, cost, fallback

Effects are decoration: they must never carry information, never sit under small body text without a solid
backing layer, and must always have a static fallback. Names below describe technique families (galleries and
generators use similar names for presets); verify any specific preset's licence before copying its code.

## Contents
1. Cost scale and rules
2. Effect catalogue
3. Minimal WebGL fragment-shader pattern (reusable)
4. Fallbacks and performance checklist

## 1. Cost scale and rules

- **CSS-only** (cheap): gradients, blurred blobs, `backdrop-filter`, noise image. Prefer when it looks the same.
- **SVG filters** (medium): `feTurbulence`, `feDisplacementMap` - fine for small areas, heavy full-screen.
- **WebGL fragment shader** (medium-high): one full-screen quad, all work in the shader. Use when motion must be fluid and organic.
- **three.js scene** (high): only when real 3D geometry, lights or models are needed.

Rules: one effect per viewport; pause when off-screen (`IntersectionObserver`) or tab hidden; cap pixel ratio at
`Math.min(devicePixelRatio, 2)`, 1.5 for heavy 3D/shader scenes (or render at 0.5-0.75 scale and upscale for soft effects); stop the animation
loop entirely under `prefers-reduced-motion` and render one still frame.

## 2. Effect catalogue

| Effect | What it looks like | Technique | Cost | Fallback |
|---|---|---|---|---|
| **Linear** | crisp diagonal/vertical colour gradients, sometimes moving slowly | CSS `linear-gradient` + `background-position` animation | low | static gradient |
| **Aurora** | soft colour clouds drifting | 3-5 blurred radial gradients animated with transform, or noise-based shader | low (CSS) / medium (shader) | static blurred gradient |
| **Glass (glass dash)** | frosted panels, light streaks across glass | `backdrop-filter: blur()` + gradient border + moving specular highlight (CSS gradient on `::before`) | low-medium (blur is GPU heavy on large areas) | solid semi-opaque panel (`@supports not (backdrop-filter: blur(1px))`) |
| **Silk** | flowing satin folds with soft highlights | shader: layered sine/noise waves -> fake normal -> lighting | medium | static gradient image (export one frame) |
| **Bands** | wide flowing colour stripes | shader: `sin()` of rotated UV + time, smoothstep edges; or CSS repeating gradients | low-medium | static stripes |
| **Smoke (smokescreen)** | drifting volumetric haze | shader: fractal Brownian motion (fbm) noise with domain warping | medium-high | blurred image / video poster |
| **Rings** | concentric pulsing circles, sonar/HUD feel | shader: `fract(length(uv) * k - time)` with smoothstep; or CSS `repeating-radial-gradient` | low-medium | static rings |
| **Grid shader** | perspective or flat grid lines, glowing intersections, sometimes reacting to cursor | shader: `abs(fract(uv*N)-0.5)` line mask + fade with distance; cursor uniform | low-medium | CSS grid lines via `background-image` |
| **Pixel beam** | pixelated light beams / dissolving pixel blocks | shader: quantise UV (`floor(uv*N)/N`) + noise threshold over time | medium | static pixel pattern |
| **Noise / grain** | film grain over everything | tiny tiled noise PNG at 3-6 % opacity, `mix-blend-mode: overlay` | very low | none needed |

## 3. Minimal WebGL fragment-shader pattern

One canvas, one full-screen triangle, uniforms for time, resolution and pointer. Replace `main()` per effect.

```html
<canvas id="fx" aria-hidden="true"></canvas>
<script type="module">
const c = document.getElementById("fx");
const gl = c.getContext("webgl", { antialias: false, premultipliedAlpha: false });
if (!gl) c.replaceWith(Object.assign(document.createElement("div"), { className: "fx-fallback" }));
else {
  const vs = `attribute vec2 p; void main(){ gl_Position = vec4(p, 0., 1.); }`;
  const fs = `precision mediump float; uniform vec2 r; uniform float t;
    void main(){ vec2 uv = gl_FragCoord.xy / r; float b = 0.5 + 0.5 * sin((uv.x + uv.y) * 6.0 + t * 0.6);
      gl_FragColor = vec4(mix(vec3(0.06,0.09,0.16), vec3(0.20,0.45,0.95), b), 1.0); }`; // "bands"
  const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const uR = gl.getUniformLocation(pr, "r"), uT = gl.getUniformLocation(pr, "t");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let visible = true, raf = 0;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible && !raf && !reduce) raf = requestAnimationFrame(frame); }).observe(c);
  function size() { const d = Math.min(devicePixelRatio, 2) * 0.75; c.width = c.clientWidth * d; c.height = c.clientHeight * d; gl.viewport(0, 0, c.width, c.height); gl.uniform2f(uR, c.width, c.height); }
  addEventListener("resize", size); size();
  function frame(ms) { raf = 0; gl.uniform1f(uT, ms / 1000); gl.drawArrays(gl.TRIANGLES, 0, 3); if (visible && !reduce && !document.hidden) raf = requestAnimationFrame(frame); }
  frame(0); // reduced motion: exactly one still frame
}
</script>
```

Shader building blocks: `fract`, `smoothstep`, rotation `mat2(cos a, -sin a, sin a, cos a)`, value noise / fbm for
smoke and silk, `floor(uv*N)/N` for pixelation, `length(uv - center)` for rings. For three.js-based scenes use the
threejs-shaders / threejs-postprocessing skills if installed.

## 4. Fallbacks and performance checklist

- [ ] Static fallback exists (CSS gradient or a 1-frame image) and shows when WebGL is missing or blocked.
- [ ] Canvas is `aria-hidden`, behind content (`position: fixed|absolute; inset: 0; z-index: -1`), `pointer-events: none` unless interactive.
- [ ] Animation stops off-screen, in background tabs and under reduced motion.
- [ ] Measured: no long frames (>50 ms) on a mid-range phone profile in DevTools; GPU memory stable after 60 s.
- [ ] Text contrast measured on the brightest/darkest frame of the effect, not the average.
