# Theatre.js

Theatre.js has two packages. `@theatre/core` (Apache-2.0, about 20 KiB compressed) holds projects, sheets, objects
and sequences and plays them. `@theatre/studio` (AGPL-3.0-only) is the editor UI that runs inside your page while you
author. Docs: https://www.theatrejs.com/docs/latest. Versions checked: both 0.7.2 on npm.

```
npm i @theatre/core@0.7.2
npm i -D @theatre/studio@0.7.2   # dev dependency: the editor never ships
```

**Studio stays out of production.** The docs' production step says: remove the Studio imports and every
`studio.initialize()` call so the animation still plays but the editor does not appear, and with a bundler do not
import Studio in production builds. The AGPL licence is a second reason: shipping AGPL code to users brings source
obligations you do not want for a marketing page. Use it on your own machine only.

## Model

- **Project** `getProject(id, config?)`: id 3-32 chars. Calling it twice with the same id and a different config
  throws in development. It holds all state.
- **Sheet** `project.sheet(name)`: a group of objects with one **sequence** (a timeline in seconds, default 10 s).
- **Object** `sheet.object(key, props)`: named props with types; Studio shows each prop as a track.
- **Values** reach your code through `object.onValuesChange(fn)` (called once synchronously when you subscribe,
  then on changes, batched to animation frames) or `onChange(object.props.x, fn)` for one prop. Read the current
  value with `object.value` or `val(pointer)`.

## Objects, prop types and the DOM

`types` is a named export of `@theatre/core`. Version 0.7.2 exports `number`, `compound`, `rgba`, `boolean`, `string`,
`stringLiteral`, `image` and `file`. A plain nested object is a compound; a plain number is `types.number`.

<!-- file: hero.js -->
```js
import { getProject, types } from '@theatre/core';

export function createHero(card, config = {}) {
  const project = getProject('Landing Hero', config);
  const sheet = project.sheet('Intro');
  const obj = sheet.object('Card', {
    y: types.number(40, { range: [-200, 200] }), // px
    opacity: types.number(0, { range: [0, 1] }),
    tint: types.rgba({ r: 0.1, g: 0.35, b: 0.9, a: 1 }), // channels 0..1
    shadow: types.compound({ blur: types.number(0, { range: [0, 60] }), alpha: 0.2 }),
    visible: types.boolean(true),
    label: types.string('New'),
    align: types.stringLiteral('start', { start: 'Start', center: 'Center' }),
  });

  const unsubscribe = obj.onValuesChange((v) => {
    card.style.transform = `translateY(${v.y}px)`;
    card.style.opacity = String(v.opacity);
    card.style.backgroundColor = v.tint.toString(); // '#1959e5' (alpha dropped when 1)
    card.style.boxShadow = `0 12px ${v.shadow.blur}px rgb(0 0 0 / ${v.shadow.alpha})`;
    card.hidden = !v.visible;
    card.dataset.label = v.label;
    card.style.textAlign = v.align;
  });

  return {
    project, sheet, obj, unsubscribe,
    destroy() {
      unsubscribe();
      sheet.sequence.pause();
      sheet.detachObject('Card');
    },
  };
}
```

Rules: write to `transform` and `opacity` where possible; never read layout inside the callback. Colour values are
objects `{ r, g, b, a }` whose `toString()` returns hex, and Theatre blends them in OKLab, not sRGB.

## Playing, seeking, reduced motion

<!-- file: play.js -->
```js
import { val } from '@theatre/core';

export async function playIntro(sheet) {
  const seq = sheet.sequence;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    seq.position = val(seq.pointer.length); // jump to the final pose, no motion
    return false;
  }
  return seq.play({ range: [0, val(seq.pointer.length)], rate: 1 }); // resolves true when finished
}
```

Other `play()` options: `iterationCount` (use `Infinity` for a loop), `direction` (`'normal'`, `'reverse'`,
`'alternate'`, `'alternateReverse'`) and `rafDriver`. `pause()` stops. Setting `sequence.position` pauses playback and
jumps; positions beyond the length are clamped. Watch state with `onChange(seq.pointer.playing, fn)`.

## Scroll-scrubbed timeline

<!-- file: scroll.js -->
```js
import { val } from '@theatre/core';

// Maps how far `section` has scrolled through the viewport (0..1) onto the sheet's timeline.
export function scrubOnScroll(sheet, section) {
  let ticking = false;
  const apply = () => {
    ticking = false;
    const r = section.getBoundingClientRect();
    const distance = r.height - innerHeight;
    const progress = distance > 0 ? Math.min(1, Math.max(0, -r.top / distance)) : 0;
    sheet.sequence.position = progress * val(sheet.sequence.pointer.length);
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(apply); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  apply();
  return () => { removeEventListener('scroll', onScroll); removeEventListener('resize', onScroll); };
}
```

Make the section tall (for example `height: 300vh`) with a `position: sticky` child. Scrubbing follows the user's own
scroll, so it can stay on with reduced motion; drop large movement such as parallax in that mode. If Lenis or GSAP
ScrollTrigger already owns scroll, set `sequence.position` from their progress callback instead.

## Driving three.js or OGL objects

The callback only copies numbers, so any scene graph works. This example uses the `position.set` / `rotation.y`
shape that three.js `Object3D` and OGL `Transform` both have.

<!-- file: object3d.js -->
```js
import { types } from '@theatre/core';

export function bindObject3D(sheet, key, target) {
  const obj = sheet.object(key, {
    position: { x: 0, y: 0, z: 0 },
    rotationY: types.number(0, { range: [-Math.PI, Math.PI] }),
  });
  return obj.onValuesChange(({ position: p, rotationY }) => {
    target.position.set(p.x, p.y, p.z);
    target.rotation.y = rotationY;
  });
}
```

Render your scene in your own rAF loop as usual; Theatre only changes the values. For React Three Fiber there is a
separate package, `@theatre/r3f`, not covered here.

## Author in Studio, ship JSON

1. Development only: load Studio with a dynamic import behind a dev flag, before creating the project.
2. Animate in the Studio panel. State is kept in `localStorage` while you work.
3. Click the project name in the outline panel, then the Export button. Save the downloaded JSON in your source
   tree, for example `src/animation/hero-state.json`. Re-export after every change: production reads only this file.
4. Production: pass it as `state`. Without `state`, objects show their default values and sequences are empty.

<!-- file: studio-dev.js -->
```js
// Vite: import.meta.env.DEV is replaced at build time, so the import below is dropped from production bundles.
// webpack / Next.js: use process.env.NODE_ENV !== 'production' instead.
export async function loadStudioInDev() {
  if (import.meta.env.DEV) {
    const { default: studio } = await import('@theatre/studio');
    studio.initialize(); // call once per page; later calls are ignored
  }
}
```

<!-- file: production.js -->
```js
import { createHero } from './hero.js';
import { playIntro } from './play.js';
import { loadStudioInDev } from './studio-dev.js';
import heroState from './hero-state.json'; // exported from Studio

export async function startHero(card) {
  await loadStudioInDev();
  const hero = createHero(card, { state: heroState });
  await hero.project.ready; // resolves at once without Studio; waits for Studio's state when it is loaded
  playIntro(hero.sheet);
  return hero;
}
```

The JSON must carry `"definitionVersion": "0.4.0"` (the format version of 0.7.2); `getProject` throws on any other
value. Keep the project id, sheet names and object keys identical between Studio and production, or the saved
tracks are silently ignored.

## Cleanup

- Every `onValuesChange` and `onChange` returns an unsubscribe function. Call it on unmount.
- `sequence.pause()` before leaving; `sheet.detachObject(key)` drops the object from the sheet.
- Remove your own scroll listeners (the `scrubOnScroll` return value).
- React: create objects in `useEffect` (or `useLayoutEffect`) and return the cleanup; with StrictMode, effects run
  twice in development, so cleanup must be complete.

## Bundling notes

- `@theatre/core` is CommonJS and reads `process.env.NODE_ENV`. Vite, webpack and esbuild (browser builds) replace
  it for you. Make sure release builds set it to `"production"`.
- Development mode adds argument checks (name lengths, prop types, `getProject` config clashes). Production mode skips
  most of them, so test in development first.
- Without a bundler, the docs load a pinned CDN build: `core-and-studio.js` while authoring and `core-only.min.js` in
  production, through a global `Theatre` (`Theatre.core`, `Theatre.studio`).

## When not to use Theatre.js

- One hover, focus or enter transition: CSS transitions or Motion are smaller and simpler.
- Motion that reacts to velocity, drag or springs: use a physics library; keyframes cannot follow a finger.
- Nobody will open the editor: timelines written as code read better in GSAP.
- Bundle budget under 25 KiB for all motion: core alone is about 20 KiB compressed.
