# Rive on the web

The official `rive` skill makes the `.riv` (Rive CLI, editor). This one is the page side: load, size, drive, make
accessible, free. API names come from the `@rive-app/canvas` 2.61.0 types and rive.app/docs. Every block marked
`// ex:` is run by `references/rive-web/test/run.py`; the React block is not.

## 1. Pick a package (all share one API)

- `@rive-app/webgl2`: the docs' default; Rive Renderer, same as the editor. Browsers cap WebGL contexts per page,
  so set `useOffscreenRenderer: true` when you show several.
- `@rive-app/canvas`: Canvas2D, no context limit; good for many small graphics. A few renderer features are missing.
- `@rive-app/canvas-lite`: smallest; no text, layout, audio, scripting or vector feathering.
  `@rive-app/canvas-single`: wasm inlined in the JS (one request, bigger bundle).
- `@rive-app/webgpu` and `@rive-app/webgl2-threads` exist (2.61.0) but are advanced. `@rive-app/webgl` is
  deprecated (frozen at 2.37.0); switch to `webgl2` or `canvas` with no code change.
- React: `@rive-app/react-canvas`, `react-webgl2`, `react-canvas-lite` (4.45.0) re-export their vanilla package.
  Pin exact versions: the `.wasm` you host must match the JS version.

## 2. Self-host the wasm (do this first)

By default the runtime fetches `rive.wasm` from `https://unpkg.com/@rive-app/canvas@<version>/rive.wasm`, and on
failure `rive_fallback.wasm` from jsdelivr. Copy both files from `node_modules/@rive-app/canvas/` into your static
folder at build time, then point the loader at them before the first `new Rive(...)`:

```js
// ex:wasm
import { RuntimeLoader } from "@rive-app/canvas";
RuntimeLoader.setWasmUrl("/rive/rive.wasm");
RuntimeLoader.setWasmFallbackUrl("/rive/rive_fallback.wasm"); // or null to have no fallback
```

- Serve it as `application/wasm`, versioned, `Cache-Control: max-age=31536000, immutable`. Start early with
  `<link rel="preload" as="fetch" crossorigin href="/rive/rive.wasm">` (exactly the `setWasmUrl` URL).
- CSP, tested: `default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; connect-src 'self'`. Without
  `'wasm-unsafe-eval'` nothing loads (`onLoadError` fires). Move the inline `style` attributes below into a
  stylesheet. Assets on Rive's CDN need `https://cdn.rive.app` (or `enableRiveAssetCDN: false`); text that falls
  back to system glyph fonts fetches from `cdn.jsdelivr.net`.

## 3. Load a file

Size the canvas with CSS. `resizeDrawingSurfaceToCanvas()` sets its `width`/`height` to CSS size x devicePixelRatio;
without it the graphic is blurry.

```html
<div class="rive-box" style="position: relative; width: min(100%, 480px); aspect-ratio: 1">
  <canvas id="rating" style="width: 100%; height: 100%; display: block"></canvas>
  <img id="rating-fallback" src="/img/rating-still.png" alt="Five empty stars" hidden>
</div>
```

```js
// ex:load
import { Rive, Layout, Fit, Alignment } from "@rive-app/canvas";
const canvas = document.getElementById("rating");
const r = new Rive({
  src: "/rive/rating.riv",
  canvas,
  artboard: "New Artboard",        // omit for the file's default artboard
  stateMachine: "State Machine 1", // always name it: without it v2 plays the first timeline, not the machine
  autoplay: true,
  layout: new Layout({ fit: Fit.Contain, alignment: Alignment.Center }),
  onLoad: () => { r.resizeDrawingSurfaceToCanvas(); canvas.dataset.ready = "true"; },
  onLoadError: () => { // missing file, bad bytes, or the wasm failed
    canvas.hidden = true;
    document.getElementById("rating-fallback").hidden = false;
  },
});
```

- Names are case-sensitive; list them after load with `r.contents`. Switch with `r.reset({ artboard, stateMachine })`.
- `Fit`: `Contain` (default), `Cover`, `Fill`, `FitWidth`, `FitHeight`, `ScaleDown`, `None`, `Layout` (artboards
  built with Rive layouts reflow; `layoutScaleFactor`). `Alignment`: `Center`, `TopLeft` ... `BottomRight`.
  Replace it with `r.layout = new Layout({...})`.
- Callbacks are camelCase (`onLoad`, `onLoadError`, `onPlay`, `onPause`, `onStop`, `onAdvance`); `onload` is
  deprecated. `pause()` keeps the frame, `stop()` restarts. `isPaused` throws before load.

## 4. Drive it: data binding first

2.61 deprecates state machine inputs, Rive Events and `statechange`. New files expose a view model instead.

```js
// ex:binding
import { Rive } from "@rive-app/canvas";
const card = new Rive({
  src: "/rive/card.riv",
  canvas: document.getElementById("card"),
  stateMachine: "State Machine 1",
  autoplay: true,
  autoBind: true, // binds the artboard's default view model with its default instance
  onLoad: () => {
    card.resizeDrawingSurfaceToCanvas();
    const vmi = card.viewModelInstance; // null when the artboard has no view model
    const title = vmi?.string("title"); // null when the property name is wrong
    if (!title) return;
    title.value = "Hello from the page";
    vmi.string("badge/label").value = "New"; // nested view model: "/" path
    title.on(() => (document.getElementById("card-title").textContent = title.value)); // event has no value
  },
});
```

To pick the instance, leave `autoBind` off and bind in `onLoad`:

```js
// ex:binding-manual
const vm = card2.viewModelByName("Card") ?? card2.defaultViewModel();
// instanceByName() logs a console error for an unknown name, so check instanceNames first
const chosen = vm.instanceNames.includes("Dark") ? vm.instanceByName("Dark") : vm.defaultInstance() ?? vm.instance();
card2.bindViewModelInstance(chosen);
chosen.string("title").value = "Bound by hand";
```

- Accessors: `number`, `string`, `boolean`, `color` (ARGB int; `rgb()`, `opacity()`), `enum` (`.values`), `trigger`
  (`.trigger()`), `list`, `image`, `font`, `artboard`, `viewModel`. Values apply on the next frame.
- `prop.on(cb)` fires on every change, your own writes included; `prop.off(cb)` / `prop.off()`. A trigger with
  `.on(cb)` replaces a Rive Event (untested: the sample has no trigger).
- `bind()` is expensive: batch `setViewModelInstance()` / `setGlobalViewModelInstance()`, then one `bind()`.
- `autoBind: true` on an artboard with no view model logs a console error.

### Older files: state machine inputs and Rive Events (deprecated, still work)

```js
// ex:legacy
import { EventType, RiveEventType } from "@rive-app/canvas";
const status = document.getElementById("rating-status");
function onRiveEvent(event) {
  const e = event.data; // { name, type, properties } for General; { name, url } for OpenUrl
  if (e.type === RiveEventType.General && "rating" in e.properties) {
    status.textContent = `Rated ${e.properties.rating} of 5`;
  }
}
r.on(EventType.RiveEvent, onRiveEvent);
const ratingInput = r.stateMachineInputs("State Machine 1")?.find((i) => i.name === "rating");
if (ratingInput) ratingInput.value = 4; // Number/Boolean: set .value; Trigger: ratingInput.fire()
```

- `stateMachineInputs()` is `undefined` before load. Nested artboards: `setNumberStateAtPath(name, value, path)`.
- OpenUrl events do nothing unless handled (or `automaticallyHandleEvents: true`); check the URL first.
- Accepted warnings: `Rive.suppressDeprecationWarnings = ["state-machine-inputs", "rive-events"]`.

## 5. Size, pixel ratio and the render loop

```js
// ex:resize
const ro = new ResizeObserver(() => r.resizeDrawingSurfaceToCanvas());
ro.observe(canvas.parentElement);
let dprQuery;
function watchPixelRatio() {
  dprQuery = matchMedia(`(resolution: ${devicePixelRatio}dppx)`); // fires when the window changes screens
  dprQuery.addEventListener("change", () => { r.resizeDrawingSurfaceToCanvas(); watchPixelRatio(); }, { once: true });
}
watchPixelRatio();
```

```js
// ex:offscreen
const io = new IntersectionObserver(([entry]) => {
  if (entry.isIntersecting) r.startRendering();
  else r.stopRendering(); // no advance, no draw; state is kept
});
io.observe(canvas);
```

- The runtime resizes itself only when the canvas leaves `display: none`, and pauses while the tab is hidden.
  Cap huge surfaces: `r.resizeDrawingSurfaceToCanvas(Math.min(devicePixelRatio, 2))`.
- `enableSettling: true` stops the loop when nothing animates and wakes on input, data or resize (`r.isSettled`).

## 6. Reduced motion

Rive ignores `prefers-reduced-motion`. For a decorative loop, skip autoplay; the first frame still draws.

```js
// ex:reduced-motion
import { Rive } from "@rive-app/canvas";
const reduce = matchMedia("(prefers-reduced-motion: reduce)");
const calm = new Rive({
  src: "/rive/rating.riv",
  canvas: document.getElementById("calm"),
  stateMachine: "State Machine 1",
  autoplay: !reduce.matches,
  onLoad: () => calm.resizeDrawingSurfaceToCanvas(),
});
reduce.addEventListener("change", () => (reduce.matches ? calm.pause() : calm.play()));
```

Pausing an interactive file freezes its feedback too. Better: a `prefersReducedMotion` boolean in the view model,
set from `reduce.matches` in `onLoad`, so the file switches to calm states.

## 7. Accessibility

A canvas is one opaque box to assistive tech: give it a role and name, a text alternative, and keys for whatever
pointer users can click.

```html
<canvas id="rating" tabindex="0" role="slider" aria-label="Rating" aria-valuemin="0" aria-valuemax="5"
        aria-valuenow="0" aria-valuetext="No rating" aria-describedby="rating-help"></canvas>
<p id="rating-help">Use the arrow keys to choose 1 to 5 stars.</p>
<p id="rating-status" role="status"></p>
```

```js
// ex:keys
const stars = ratingInput; // from the block above, or a view model number property
canvas.addEventListener("keydown", (e) => {
  const next = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
  if (!stars || next === undefined) return;
  e.preventDefault();
  stars.value = Math.min(5, Math.max(1, stars.value + next));
  canvas.setAttribute("aria-valuenow", String(stars.value));
  canvas.setAttribute("aria-valuetext", `${stars.value} of 5 stars`);
});
```

- Decorative: `aria-hidden="true"`, no `tabindex`. Static but meaningful: `role="img"` + `aria-label`. Text drawn
  in the file is invisible to screen readers. Give the canvas a `:focus-visible` outline.
- Files authored with Rive semantics/focus nodes: `semanticsMode: SemanticMode.Enabled` and
  `semanticsOptions: { riveCanvasLabel }` build an ARIA overlay; `tabIndex` / `focusOptions` wire Rive focus.
  Experimental, and untested here (the sample has no semantic nodes).

## 8. Clean up

`cleanup()` frees the artboard, state machine, renderer and the file it loaded. Call it whenever the canvas leaves
the page (route change, modal close, unmount), after removing your own observers.

```js
// ex:cleanup
function teardownRating() {
  ro.disconnect();
  io.disconnect();
  r.off(EventType.RiveEvent, onRiveEvent);
  r.cleanup(); // the instance is dead after this; make a new Rive to show it again
}
```

## 9. One file, many canvases

Parse once with `RiveFile`, hand it to each instance; clean the instances, then the file.

```js
// ex:shared
import { Rive, RiveFile } from "@rive-app/canvas";
const file = new RiveFile({ src: "/rive/rating.riv" }), cards = [];
file.init().then(() => {
  for (const c of document.querySelectorAll("canvas.rating-card")) {
    const inst = new Rive({ riveFile: file, canvas: c, stateMachine: "State Machine 1", autoplay: true,
      onLoad: () => inst.resizeDrawingSurfaceToCanvas() });
    cards.push(inst);
  }
}).catch(() => document.body.classList.add("rive-failed"));
function teardownCards() {
  cards.forEach((inst) => inst.cleanup());
  file.cleanup();
}
```

## 10. React (`@rive-app/react-canvas`; not run by the test)

```jsx
import { useEffect } from "react";
import { useRive, useViewModel, useViewModelInstance, useViewModelInstanceString } from "@rive-app/react-canvas";

export function ProfileCard({ name }) {
  const { rive, RiveComponent } = useRive({ src: "/rive/card.riv", stateMachine: "State Machine 1", autoplay: true });
  const vm = useViewModel(rive, { useDefault: true });
  const vmi = useViewModelInstance(vm, { useDefault: true, rive }); // passing rive binds it
  const { setValue: setTitle } = useViewModelInstanceString("title", vmi);
  useEffect(() => { if (vmi) setTitle(name); }, [vmi, name, setTitle]);
  return <div style={{ width: 320, height: 320 }}><RiveComponent role="img" aria-label={`Card for ${name}`} /></div>;
}
```

- `useRive(params, opts)` returns `{ rive, RiveComponent, canvas, container, setCanvasRef, setContainerRef }`,
  sizes the canvas to its parent (`opts`: `shouldResizeCanvasToContainer`, `useDevicePixelRatio`,
  `customDevicePixelRatio`, `shouldUseIntersectionObserver`) and calls `cleanup()` itself on unmount.
- Keep the hook and `<RiveComponent />` in one small wrapper so parent re-renders do not remount the canvas.
- Also: `useViewModelInstanceNumber/Boolean/Color/Enum/Trigger/List/Image`, `useRiveFile` (freed on unmount),
  `onRiveReady` (a `useRive` param), `useStateMachineInput(rive, sm, input)` (deprecated).

## 11. Performance and when not to use Rive

- Cost grows with drawn pixels: size to the box, cap the ratio, stop off-screen, share one `RiveFile`. Preload a
  hero `.riv` (`<link rel="preload" as="fetch" crossorigin>`) and pass `buffer`. Measure: `r.enableFPSCounter(cb)`.
- Skip Rive for a simple hover or fade (CSS, no 2.4 MB wasm), for text that must be indexed or translated, for
  footage or photos, for static art (SVG), or when nobody can maintain the `.riv` in the editor or CLI.

Docs: rive.app/docs/llms.txt and runtimes/web/{web-js, canvas-vs-webgl, layouts, state-machines, data-binding,
rive-events, semantics, preloading-wasm, caching-a-rive-file, faq}, runtimes/react/{react, data-binding}.
