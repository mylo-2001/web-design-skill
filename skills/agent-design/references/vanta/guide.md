# Vanta.js

Vanta mounts one animated background canvas inside a container element; the container's other children stay in
front as normal content. Effects are rendered with three.js (WebGL), except `topology` and `trunk`, which use p5.js.
Library: https://github.com/tengbao/vanta (MIT), gallery with live option editors: https://www.vantajs.com.
npm `vanta` 0.5.24; repository last pushed 2024-03. Treat it as finished, not maintained.

**Source markers.** Each claim carries one of these markers:
- **[docs]**: what the README says.
- **[code]**: read in the 0.5.24 source (`src/_base.js`, `src/vanta.<effect>.js`).
- **[untested]**: inferred and not yet run.

When you run something marked [untested], report what actually happened so this file can be corrected and the
marker promoted.

## Runtime prerequisites
- **three.js for 12 effects** [docs]. Either expose it as `window.THREE` with a script tag (the README uses r134), or
  pass it in as `THREE: THREE` from npm [docs]. Compatibility with current three.js releases is [untested]. The
  legacy `THREE.Geometry` lines in `net` and `globe` are commented out in 0.5.24 [code]. Pin the version you tested,
  and test any newer three.js before shipping.
- **p5.js for `topology` and `trunk`** [code]: expose `window.p5`, or pass `p5: p5` [docs].
- **Size**: about 120 kB minified and gzipped, mostly three.js [docs]. A site that already ships three.js pays only for the effect file.

## Setup
Script tags [docs]:
```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r134/three.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/vanta@0.5.24/dist/vanta.waves.min.js"></script>
<script>
  const fx = VANTA.WAVES({ el: '#hero', color: 0x0d1b2a, waveHeight: 20, shininess: 50, waveSpeed: 1.5, zoom: 0.75 })
</script>
```
In production, bundle or self-host both files. If you keep a CDN, pin exact versions and add `integrity="sha384-…"`
with `crossorigin="anonymous"` to each tag. Under a strict CSP, only self-hosting works.

npm [docs]: `npm i vanta three`, then `import WAVES from 'vanta/dist/vanta.waves.min'` and call it with `THREE`.

API [docs + code]:
- `VANTA.<EFFECT>(options | el)` returns the instance. Colours are numbers (`0xRRGGBB`), not CSS strings.
- `fx.setOptions({...})` changes options in place.
- `fx.resize()` redraws after the container changes size.
- `fx.destroy()` removes the canvas and the listeners. Always call it on unmount and on route change.
- Common options [code]:
  - `mouseControls` (true), `touchControls` (true), `gyroControls` (false)
  - `minHeight` / `minWidth` (200)
  - `scale` / `scaleMobile` (1)
  - `backgroundAlpha` (with `backgroundColor`)
  - `forceAnimate` (renders even off-screen; leave it off)
- The canvas takes the size of `el` [docs]. For a full-screen background, make the container full-screen.

## Effects and their options [code]
| Effect | Engine | Options beyond the common ones |
|---|---|---|
| birds | three | backgroundColor, color1, color2, colorMode, birdSize, wingSpan, speedLimit, separation, alignment, cohesion, quantity |
| cells | three | color1, color2, backgroundColor, amplitudeFactor, ringFactor, rotationFactor, size, speed |
| clouds | three | backgroundColor, skyColor, cloudColor, cloudShadowColor, sunColor, sunGlareColor, sunlightColor, speed, mouseEase |
| clouds2 | three | backgroundColor, skyColor, cloudColor, lightColor, speed, texturePath (loads an image) |
| dots | three | color, color2, backgroundColor, size, spacing, showLines |
| fog | three | highlightColor, midtoneColor, lowlightColor, baseColor, blurFactor, speed, zoom |
| globe | three | color, color2, size, backgroundColor, points, maxDistance, spacing, showDots |
| halo | three | baseColor, color2, backgroundColor, amplitudeFactor, ringFactor, rotationFactor, xOffset, yOffset, size, speed, mouseEase |
| net | three | color, backgroundColor, points, maxDistance, spacing, showDots |
| rings | three | backgroundColor, color |
| ripple | three | color1, color2, backgroundColor, amplitudeFactor, ringFactor, rotationFactor, speed |
| topology | p5 | color, backgroundColor |
| trunk | p5 | color, backgroundColor, spacing, chaos |
| waves | three | color, shininess, waveHeight, waveSpeed, zoom |

The value ranges are not documented in text. Tune them in the vantajs.com editor and copy its output.

## React (fixed lifecycle)
The README's hook example keeps the instance in state and cleans up from a stale closure. Keep it in a ref and
destroy it in the same effect, so React StrictMode's double mount does not leave two canvases [untested in StrictMode]:

```tsx
'use client'
import { useEffect, useRef } from 'react'
import * as THREE from 'three'
import WAVES from 'vanta/dist/vanta.waves.min'

export function VantaHero({ children }: { children: React.ReactNode }) {
  const el = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (!el.current || matchMedia('(prefers-reduced-motion: reduce)').matches) return
    const fx = WAVES({ el: el.current, THREE, color: 0x0d1b2a, mouseControls: true, touchControls: false, scaleMobile: 1 })
    return () => fx.destroy()
  }, [])
  return <div ref={el} className="vanta-hero">{children}</div>
}
```
Vue: create the effect in `onMounted`, call `destroy()` in `onBeforeUnmount` [docs, Vue 2 shown]. Type
declarations for `vanta/dist/*` do not ship [untested]: add a local `declare module`.

## Rules
- **Reduced motion**: Vanta has no reduced-motion handling [code]. Do not create the effect when
  `prefers-reduced-motion: reduce` matches. Show a static poster instead: a screenshot of the effect as the
  container's `background-image`.
- **The loop runs off-screen**: off-screen, Vanta skips the render but keeps `requestAnimationFrame` running [code: `isOnScreen()` in `animationLoop`].
  - Below the fold, create the effect when an IntersectionObserver first sees the container, and destroy it when the
    container is far away.
  - Destroy it on `visibilitychange` to hidden.
- **Mobile**: `touchControls: false` keeps page scrolling clean. Lower the density with `scaleMobile`, `points` or
  `quantity`. Consider the static poster on low-end devices (`navigator.hardwareConcurrency <= 4`, or
  `connection.saveData`) [untested heuristics].
- **One per page**, in a hero or one feature section. Two WebGL contexts double the GPU cost, and the foreground text
  still needs contrast on every frame: put a scrim under the text and check the lightest frame.
- **Brand fit**:
  - Pick the effect for meaning: `net` and `globe` mean "network or reach", `waves` and `fog` read as calm and premium, `topology` and `trunk` as generative or organic.
  - A generic glowing background with no meaning is an AI-made tell (design-terms #335).
  - In design-terms terms this is the page's one living hero moment.
- **Not for apps**: no Vanta inside dashboards, ERP or admin screens. It is a public-site and landing-page tool.
- **Lenis or GSAP on the page**: Vanta has its own `requestAnimationFrame` and does not read scroll.
  - Scroll-linked changes go through `setOptions` from a ScrollTrigger `onUpdate`, throttled to visible changes [untested].
  - For a custom shader background, use the three.js skills instead.

## Before you finish
1. three.js (or p5) loads before the effect, and the tested version is pinned.
2. `destroy()` runs on unmount, route change and tab hide; only one canvas exists in the DOM after navigating back and forth.
3. Reduced motion shows the static poster; nothing animates.
4. The text over the effect passes contrast on its lightest frame.
5. Mobile: touch scrolling over the hero works, and the frame rate holds on a mid-range phone.
