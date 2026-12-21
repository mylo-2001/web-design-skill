# anime.js 5

anime.js animates CSS properties, transforms, SVG, DOM attributes and plain JS objects with one `animate()` call,
and adds timelines, scroll sync, text splitting, dragging and layout transitions on top.
Library: https://github.com/juliangarnier/anime (MIT, by Julian Garnier), docs: https://animejs.com/documentation.
This skill was written against npm `animejs` **5.1.0**. Most blog posts and model memory describe v3 (`anime({...})`),
which no longer exists.

**Source markers.**
- **[tested]**: runs in `references/animejs/test/demo.html` and is checked by `references/animejs/test/run.py` (headless Chromium, also with
  reduced motion on).
- **[code]**: read in the 5.1.0 package (`dist/modules/**/*.d.ts`, `dist/bundles/anime.esm.js`).
- **[docs]**: what animejs.com or the GitHub release notes say.
- **[not run]**: shown for shape only; the test does not execute it.

## Install
```js
// npm i animejs@5.1.0
import { animate, createTimeline, stagger, spring, onScroll, splitText, utils } from 'animejs';
// no bundler: pin the version (the docs show unpinned URLs)
// import { animate } from 'https://cdn.jsdelivr.net/npm/animejs@5.1.0/+esm'; (or https://esm.sh/animejs@5.1.0)
```
- Both CDN URLs were checked to serve 5.1.0; the test itself loads the local bundle through an import map.
- For SRI, use the static `https://cdn.jsdelivr.net/npm/animejs@5.1.0/dist/bundles/anime.esm.min.js`. The `+esm`
  build is generated and must not carry SRI.
- Subpaths exist per module: `animejs/svg`, `animejs/text`, `animejs/waapi`, `animejs/layout`, `animejs/scope`,
  `animejs/draggable`, `animejs/events` [code]. The full bundle is about 46 KB gzipped; named imports tree-shake.

## animate() [tested]
```js
const anim = animate('.card', {
  x: 240,
  rotate: '1turn',
  opacity: [0, 1],
  duration: 800,
  ease: 'outQuad',
});
```
- Targets come first: a selector, element, NodeList, array or a plain object.
- `x`, `y`, `scale`, `rotate` are individual transforms.
- `[from, to]` sets both ends. An object form exists: `{ from, to, duration, ease, delay }`.
- Defaults [code]: `duration: 1000`, `ease: 'out(2)'`, `delay: 0`, `loop: 0`, `autoplay: true`.
- `loop: 2` means two repeats, three plays [docs]; `loop: true` is infinite. `alternate: true` ping-pongs.
- An animation is a thenable: `await anim` waits for completion [tested].

## Timeline [tested]
```js
const tl = createTimeline({ defaults: { duration: 600, ease: 'outExpo' } });
tl.add('.title', { y: [40, 0], opacity: [0, 1] })
  .add('.subtitle', { y: [20, 0], opacity: [0, 1] }, '-=300')
  .label('cta')
  .add('.cta', { scale: [0.8, 1], opacity: [0, 1] }, 'cta');
```
Here `tl.duration` is 1500 and `tl.labels.cta` is 900 [tested]. Positions [code]: a number in ms, `'+=100'`,
`'-=100'`, `'<'` (end of previous), `'<<'` (start of previous), `'<<+=250'`, or a label name.
Also `tl.set()`, `tl.call(fn, pos)`, `tl.sync(otherAnimation, pos)`.

## Stagger [tested]
```js
const anim = animate('.grid .cell', {
  scale: [0, 1],
  rotate: stagger([-20, 20]),
  delay: stagger(40, { grid: [6, 4], from: 'center' }),
  duration: 400,
});
```
`stagger(value, { from: 'first' | 'center' | 'last' | 'random' | index, grid: [cols, rows], axis, reversed, ease,
start })`. A `[min, max]` value spreads a range across the targets: here -20deg to 20deg [tested].

## Easings and springs [tested]
```js
const pop = animate('.chip', { scale: [0.6, 1], ease: spring({ bounce: 0.4, duration: 500 }) });
const a = animate('.title', { x: 20, ease: 'inOut(3)', duration: 300 });
const b = animate('.subtitle', { x: 20, ease: cubicBezier(0.2, 0, 0, 1), duration: 300 });
const c = animate('.cta', { x: 20, ease: steps(4), duration: 300 });
```
- Ease strings have no `ease` prefix: `'outQuad'`, `'inOutExpo'`, `'outBack'`, `'outElastic(1, .3)'`, `'linear'`.
  `'out(3)'` and `'inOut(3)'` are power curves.
- A spring sets the animation's duration itself; `duration` in a spring is the *perceived* duration. With
  `bounce: 0.4, duration: 500` the animation runs 1240 ms until it settles [tested].
- `spring({ mass, stiffness, damping, velocity })` also works. `createSpring()` still exists in 5.1 but logs a
  deprecation warning: use `spring()` [code].
- `cubicBezier`, `steps`, `linear`, `irregular` are named imports [code].

## Scroll: onScroll [tested]
Progress bar tied to scroll position:
```js
const bar = animate('.progress-bar', {
  scaleX: [0, 1],
  ease: 'linear',
  autoplay: onScroll({ target: '.article', enter: 'top top', leave: 'bottom bottom', sync: true }),
});
```
One-shot reveal when the element enters:
```js
const reveal = animate('.reveal', {
  y: [40, 0],
  opacity: [0, 1],
  duration: 500,
  autoplay: onScroll({ target: '.reveal', enter: 'bottom-=15% top', repeat: false }),
});
```
- Thresholds are `'<container edge> <target edge>'`. `enter: 'top top'` starts when the article top reaches the
  viewport top. Defaults [docs]: `enter: 'end start'`, `leave: 'start end'`. Offsets like `'bottom-=15%'` work [tested].
- `sync: true` maps scroll progress to animation progress (half way through the article gave 0.50 [tested]).
  `sync: 0.5` smooths it: 0 to 1, closer to 1 follows tighter. Since 5.0, numeric smoothing differs from 4.x [docs].
  An ease string such as `sync: 'inOutQuad'` eases the progress [code].
- Without `sync`, the default is `'play pause'`: entering plays, leaving pauses [code]. Four method names set
  enter-forward, leave-forward, enter-backward, leave-backward, e.g. `'play pause reverse pause'` [code].
  `repeat: false` played the reveal once and kept it finished on scroll back [tested].
- `container` defaults to the document; pass a selector for an inner scroller. `debug: true` draws the markers.

## Text: splitText [tested]
```js
const split = splitText('.headline', { words: { wrap: 'clip' }, chars: true });
const anim = animate(split.chars, {
  y: ['100%', '0%'],
  opacity: [0, 1],
  delay: stagger(20),
  duration: 500,
  ease: 'out(3)',
});
```
- Returns a `TextSplitter` with `.lines`, `.words`, `.chars` arrays [code].
- `wrap: 'clip'` wraps each word in an `overflow: clip` box, so chars slide in from below a mask [tested].
- `accessible` defaults to `true`: a visually hidden copy of the text stays for screen readers [code, tested].
- Split pieces carry `data-word` and `data-line` and no class by default [tested]; `{ chars: { class: 'char' } }`
  adds one [code].
- A ResizeObserver re-splits lines on resize [code]. Wait for `document.fonts.ready` before splitting lines.

Cleanup [tested]: `anim.revert(); split.revert();` puts the original HTML back,
byte for byte. The older `text.split()` is deprecated [code].

## SVG [tested]
```js
const draw = animate(createDrawable('.line'), { draw: ['0 0', '0 1'], duration: 600, ease: 'inOut(2)' });
const morph = animate('#shape-a', { d: morphTo('#shape-b'), duration: 600 });
const { translateX, translateY, rotate } = createMotionPath('#track');
const ride = animate('.dot', { translateX, translateY, rotate, duration: 600, ease: 'linear' });
```
- `draw: 'start end'` takes fractions 0 to 1: `'0 1'` is the full line, `'1 1'` is erased [docs, tested].
- `morphTo(target, precision)` resamples both paths, so shapes with different point counts morph [tested].
- `createMotionPath(path)` returns function values for `translateX`, `translateY`, `rotate` [code, tested].
- All three are also on the `svg` namespace: `import { svg } from 'animejs'` then `svg.createDrawable()` [docs].
- `vector-effect: non-scaling-stroke` makes drawing slow [docs].

## Draggable [tested]
```js
const knob = createDraggable('.knob', {
  container: '.track',
  y: false,
  snap: 20,
  releaseEase: spring({ bounce: 0.3 }),
  onDrag: self => { document.querySelector('.knob').textContent = Math.round(self.progressX * 100); },
});
```
A simulated mouse drag moved the knob 200 px on x, kept y at 0 and snapped to 20 px steps [tested]. Add
`touch-action: none` on the handle. Also [code]: `trigger`, `containerPadding`, `containerFriction`, `dragThreshold`,
`cursor`, `onGrab`, `onRelease`, `onSettle`, `onSnap`; methods `setX()`, `setY()`, `disable()`, `enable()`, `revert()`.

## Layout transitions: createLayout [tested]
```js
const layout = createLayout('.gallery', { duration: 500, ease: 'outExpo' });
const toggle = () => layout.update(({ root }) => root.classList.toggle('is-list'));
```
- `update(callback)` records the layout, runs your DOM change, and animates from old to new. It returns a
  timeline [tested]. The long form is `layout.record()`, change the DOM, `layout.animate()` [docs].
- It handles changes CSS cannot animate: grid columns, flex direction, display, DOM order [docs].
- During the transition, children are set to `position: absolute` and animated with the CSS `translate`,
  `width` and `height` properties [tested]. Do not put your own transitions on those children while it runs.
- `enterFrom`, `leaveTo`, `swapAt` style entering, leaving and swapping elements; `children` and `properties`
  pick what is tracked [code].

## waapi.animate() [tested]
```js
const a = waapi.animate('.waapi-chip', {
  scale: [0.9, 1],
  opacity: [0, 1],
  duration: 400,
  ease: 'out(3)',
});
```
This creates native Web Animations (`el.getAnimations()` is non-empty) with anime.js syntax and eases [tested].
- Prefer it [docs] for a few DOM elements animating transforms or opacity while the CPU is busy (the browser can
  run them hardware-accelerated), and when bundle size matters (about 4.7 KB against 13.6 KB gzipped).
- Use `animate()` for JS objects, canvas or WebGL values, SVG or DOM attributes, more than about 500 targets,
  complex timelines and richer callbacks.
- `waapi.convertEase(fn)` turns any easing into a CSS `linear()` string [code].

## createScope: React cleanup, media queries, reduced motion [tested]
```js
const scope = createScope({
  root: rootEl,
  mediaQueries: { reduce: '(prefers-reduced-motion: reduce)', wide: '(min-width: 800px)' },
}).add(self => {
  const { reduce, wide } = self.matches;
  animate('.box', reduce
    ? { opacity: [0, 1], duration: 200 }
    : { opacity: [0, 1], x: wide ? 200 : 80, duration: 800 });
});
// on unmount or route change:
scope.revert();
```
- Selectors inside `add()` resolve within `root` only. When a media query changes, the scope reverts and runs
  `add()` again with new `self.matches` [code: `refresh()` on `change`; tested by flipping reduced motion live].
- With reduced motion the box only fades (x stays 0); without it moves 200 px. `scope.revert()` removed every inline
  style it wrote [tested].
- `self.add('name', fn)` registers a method callable as `scope.methods.name()` from event handlers [docs].

React [not run: React is not in the test; the scope part above is tested]:
```jsx
const root = useRef(null);
const scope = useRef(null);
useEffect(() => {
  scope.current = createScope({ root }).add(self => { /* animate(...) here */ });
  return () => scope.current.revert();
}, []);
```
`root` accepts a React ref object directly [code: `ScopeParams.root` takes `ReactRef`].

## Reduced motion
anime.js has no global reduced-motion switch [code: no reference to it in the bundle]. Choose per animation:
- Inside a scope, use the `reduce` media query above. It re-runs live when the user changes the setting.
- Outside a scope: `const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;` and pass
  shorter, movement-free params.
- Under reduce: keep opacity fades of 200 ms or less. Drop translation, rotation, scale-up, parallax, scroll-synced
  motion and looping. A scroll reveal should simply show its content.

## Cleanup [tested]
```js
const anim = animate('.panel', { x: 100, opacity: 1, duration: 400 });
```
- `anim.revert()` stops it and restores the inline style it started from [tested].
- `anim.cancel()` stops it where it is and leaves the current values [tested].
- `pause()`, `resume()`, `play()` (forward), `reverse()` (backward), `alternate()`, `restart()`, `seek(ms)`,
  `complete()` [code].
- Every instance has `revert()`: timelines, scroll observers, draggables, text splitters, layouts, scopes [code].
- `utils.set(targets, { opacity: 0.5 })` sets values instantly. `utils.remove(targets)` removes targets from
  running animations [tested].
- On route change or unmount, revert the scope, which reverts everything created inside it [tested].

## Performance
- Animate `x`, `y`, `scale`, `rotate` and `opacity`. Avoid `width`, `height`, `top`, `left`, margins and
  `box-shadow` in loops and scroll-synced animations; they lay out or repaint every frame.
- Add `will-change: transform` only to a few large elements while they animate. Remove it after.
- Scroll work belongs in `onScroll`, not in your own scroll listener calling `animate()` per event.
- For hundreds of particles, animate a JS object and draw to canvas in `onRender`, or use `waapi.animate()` for
  a few dozen DOM nodes.
- `engine.pauseOnDocumentHidden` is `true` by default, so hidden tabs stop ticking [code].

## Names that changed (agents get these wrong)
| Old | Now (5.1) |
|---|---|
| `anime({ targets: '.a', ... })` | `animate('.a', { ... })` |
| `anime.timeline()`; `tl.add({ targets, ... })` | `createTimeline()`; `tl.add(targets, { ... }, position)` |
| `easing: 'easeOutQuad'` | `ease: 'outQuad'` |
| `easing: 'spring(1, 80, 10, 0)'`; v4 `createSpring()` | `ease: spring({ mass: 1, stiffness: 80, damping: 10 })` |
| `direction: 'alternate'` / `'reverse'` | `alternate: true` / `reversed: true` |
| `{ value: 1 }`; `endDelay` | `{ to: 1 }`; `loopDelay` |
| `begin` / `update` / `complete` | `onBegin` / `onUpdate` / `onComplete` |
| `anim.finished.then()` | `anim.then()` or `await anim` |
| `anime.stagger`, `anime.set/get/random` | `stagger`, `utils.set/get/random` |
| `anime.path()`; `anime.setDashoffset` | `createMotionPath()`; `createDrawable()` + `draw` |
| v4: assign `anim.duration` | read-only in 5.x; `anim.stretch(ms)` |

Full table and the 5.0/5.1 behaviour changes: `references/animejs/references/migration.md`.

## When not to use it
- One animation library per job. If the project already uses GSAP, Motion (Framer Motion) or React Spring, use that.
  Two engines mean two tickers and conflicting writes to the same `transform`.
- For a simple hover or state change, a CSS transition is enough.
- For scroll-linked effects that only need CSS, `animation-timeline: view()` costs no JS (check browser support).
- For long scroll scenes with pinned sections, GSAP ScrollTrigger fits better: `onScroll` has no pin option [code].

## Before you finish
1. `npm ls animejs` shows 5.x, and imports are named imports (no `anime(` call anywhere).
2. Every scope, observer, draggable and splitter is reverted on unmount or route change.
3. With reduced motion emulated in DevTools, nothing moves or loops; content is visible.
4. Only transforms and opacity animate in scroll-synced or looping animations.
5. No console warning such as "No target found" or "createSpring() is deprecated".
6. Run `python -X utf8 references/animejs/test/run.py` after editing an example in this file, and keep `references/animejs/test/demo.html` in step.
