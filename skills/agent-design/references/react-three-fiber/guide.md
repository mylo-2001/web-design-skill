# React Three Fiber

React Three Fiber (R3F, pmndrs/react-three-fiber) is a React renderer for three.js: `<mesh>` in JSX is a `THREE.Mesh`.
It adds no 3D features of its own. For geometry, materials, lights, loaders and shaders use the `threejs-*` skills;
this guide covers what is different because React is in charge.

**Markers.** [tested]: run in Chrome on 2026-12-16 with the versions below. [docs]: from the official documentation.
[untested]: not run here; say so if you rely on it, and correct this file afterwards.

## Is it the right tool?

| Situation | Use |
|---|---|
| A moving background only | `vanta`, `web-backgrounds` or a video. Not R3F |
| A product that turns, with no real interaction | an image sequence or a short video: lighter, and the same on every phone |
| A 3D object that reacts to page state in a React app | **R3F** |
| 3D on a page without React | plain three.js |
| A dashboard, ERP or form screen | no 3D |

Cost: a page with React, three, R3F and five drei helpers was **335 KB gzip**, of which React is about 60 KB [tested].
That must load after the main content, never before it. One 3D scene per page is normally the limit.

## Versions

| Package | Checked 2026-12-16 | Needs |
|---|---|---|
| `@react-three/fiber` | 9.8.2 | React 19 (`<19.4`), three `>=0.156` |
| `@react-three/drei` | 10.7.9 | React 19, fiber 9 |
| `three` | 0.187.0 | |

- React 18 projects stay on fiber 8 with drei 9 [docs].
- three.js breaks things in minor versions. Pin the exact version and keep **one** copy (`npm ls three`): two copies give
  strange `instanceof` faults.
- three 0.183 and later print a `THREE.Clock` deprecation warning through these libraries. It is harmless [tested].
- All are MIT.

## Start from this

It mounts only when the visitor comes near, draws only when something changes, stops off-screen, respects reduced motion,
and the control is a normal button [tested at 1000 and 390 px].

```jsx
import { Suspense, useEffect, useRef, useState, useSyncExternalStore } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Environment, Lightformer } from '@react-three/drei'

const query = '(prefers-reduced-motion: reduce)'
const subscribe = (fn) => {
  const q = matchMedia(query)
  q.addEventListener('change', fn)
  return () => q.removeEventListener('change', fn)
}
const useReducedMotion = () => useSyncExternalStore(subscribe, () => matchMedia(query).matches, () => true)

function useOnScreen(ref) {
  const [on, setOn] = useState(false)
  useEffect(() => {
    const io = new IntersectionObserver(([e]) => setOn(e.isIntersecting), { rootMargin: '100px' })
    io.observe(ref.current)
    return () => io.disconnect()
  }, [ref])
  return on
}

// Made once, outside: written inside Product it would be drawn again at every state change.
const studio = (
  <Environment resolution={64} frames={1}>
    <Lightformer intensity={3} position={[0, 4, 2]} scale={[6, 2, 1]} />
  </Environment>
)

function Box({ open, still }) {
  const lid = useRef()
  const invalidate = useThree((s) => s.invalidate)
  useEffect(() => { invalidate() }, [open, invalidate])      // state changed: ask for one frame
  useFrame((state, delta) => {
    const y = lid.current.position
    const to = open ? 1.1 : 0
    const left = to - y.y
    if (still || Math.abs(left) < 0.001) { y.y = to; return } // arrived: stop asking for frames
    y.y += left * (1 - Math.exp(-6 * Math.min(delta, 0.05)))  // same speed at 60 and 120 Hz
    state.invalidate()
  })
  return (
    <group>
      <mesh><boxGeometry args={[1.6, 0.8, 1.6]} /><meshStandardMaterial color="#2c6e49" roughness={0.35} /></mesh>
      <mesh ref={lid}><cylinderGeometry args={[0.6, 0.6, 0.5, 48]} /><meshStandardMaterial color="#d98c3f" metalness={0.6} roughness={0.25} /></mesh>
    </group>
  )
}

export function Product() {
  const wrap = useRef(null)
  const on = useOnScreen(wrap)
  const still = useReducedMotion()
  const [seen, setSeen] = useState(false)
  const [open, setOpen] = useState(false)
  useEffect(() => { if (on) setSeen(true) }, [on])
  return (
    <section>
      <div ref={wrap} style={{ height: 420 }}>              {/* fixed height: no layout shift */}
        {seen && (
          <Canvas aria-hidden="true" frameloop={on ? 'demand' : 'never'} dpr={[1, 1.5]}
            camera={{ position: [3, 2.4, 4], fov: 35 }} fallback={<p>A green box with a copper lid.</p>}>
            <ambientLight intensity={0.4} />
            <directionalLight position={[4, 6, 3]} intensity={2} />
            <Suspense fallback={null}>
              <Box open={open} still={still} />
              {studio}
            </Suspense>
          </Canvas>
        )}
      </div>
      <button type="button" aria-expanded={open} onClick={() => setOpen(!open)}>Show inside</button>
    </section>
  )
}
```

What was measured on this scene: no canvas before the scroll; 0 frames while idle; 70 frames for one opening; 1 frame with
reduced motion; 0 frames off-screen, and the right final state on return; the WebGL context released after unmount.

Load it lazily so the 3D code stays out of the first bundle: `const Product = lazy(() => import('./Product'))`, with a poster
image of the same size as the fallback. In Next.js the file needs `'use client'` and `dynamic(..., { ssr: false })` [untested].

## Rules that matter

**Motion**
- Never call `setState` in `useFrame`, or in `onPointerMove` for a position. Change the object through its `ref`.
- Multiply by `delta`, or use the damping line above. A fixed step runs twice as fast on a 120 Hz screen. Cap `delta`: after a
  hidden tab it can be huge.
- Create no `new Vector3()` inside `useFrame`. Make it once outside and reuse it.
- With `frameloop="demand"`, changing a prop draws a frame by itself; changing a ref does not, so call `invalidate()`.
- A positive `useFrame` priority switches automatic rendering off; you must then call `gl.render` yourself [docs].

**React**
- `useThree`, `useFrame` and `useLoader` work only in components **inside** `<Canvas>`.
- `args` are the constructor arguments. Changing them rebuilds the object, so never animate them.
- Show and hide with `visible`, not by mounting and unmounting: a new mount compiles materials again.
- Share geometries and materials between copies. From a few dozen equal objects use `<instancedMesh>` or drei `Instances`.

**Models**
- glTF/GLB with Draco or Meshopt and KTX2 textures. Aim below 1 to 2 MB for a page.
- `npx gltfjsx model.glb --transform` writes the component and a smaller file [docs].
- `useGLTF` and `useLoader` cache by URL and need a `<Suspense>` above them. `useGLTF.preload(url)` starts early.
- Host decoders, models and HDR files yourself. drei `Environment preset` downloads from an outside CDN; the `Lightformer`
  version above downloads nothing.

**Clean up**
- R3F disposes what it created in JSX on unmount. What you made with `new`, or passed through `<primitive object>`, is yours.
- Cached loader results stay in memory until `useLoader.clear(...)` [docs].

**Pointer**
- Events pass through to objects behind. Use `e.stopPropagation()` on the one that must catch it.
- Put `touch-action: pan-y` on a canvas that can be dragged sideways, or phones cannot scroll past it [untested].

## Access and fallback

- A canvas says nothing to a screen reader and has no keyboard. Put every action in a real HTML control next to it, as above.
  If the canvas shows information, describe it in visible text.
- Reduced motion: no camera travel, no idle turning, jump to the end state.
- `fallback` shows when the browser has no canvas. If WebGL itself fails, R3F throws: put an error boundary with the poster
  around `<Canvas>`.

## WebGPU

Pass an async factory, with `import * as THREE from 'three/webgpu'`, `extend(THREE)` and
`gl={async (props) => { const r = new THREE.WebGPURenderer(props); await r.init(); return r }}` [docs]. GLSL `ShaderMaterial` does not
work there; materials are written in TSL. Use it for a concrete need, not by default [untested].

## Useful drei parts

`Environment` + `Lightformer` (studio light) · `ContactShadows` (cheap ground shadow) · `useGLTF` · `OrbitControls` (switch zoom
off on a page that scrolls) · `PerformanceMonitor` and `AdaptiveDpr` (lower the sharpness on slow devices) · `Html` (DOM labels)
· `ScrollControls` (its own scroll box: do not combine with Lenis or ScrollTrigger; write the scroll progress to a ref and
read it in `useFrame` instead).

## Before you finish

1. The page is complete and readable before the canvas arrives, and without it.
2. No frames are drawn while nothing moves and while the canvas is off-screen.
3. Every action works with the keyboard; reduced motion jumps.
4. `gl.info.memory` does not grow after opening and closing the route three times.
5. Sharp and smooth on a real mid-range phone, and scrolling past the canvas works by touch.

Sources: https://r3f.docs.pmnd.rs · https://drei.docs.pmnd.rs · https://github.com/pmndrs/react-three-fiber
