# Liquid glass, liquid metal logo, shader gradient: tested code

Four projects people ask for by name, read and run in Chrome on 2026-12-16. All are for public pages, one per page. Sizes are
gzip, bundled and measured here.

| Asked for | What to use | Licence | Size |
|---|---|---|---|
| liquid-glass-js (dashersw) | CSS glass first (`design-terms` #344, or the installed `liquid-glass` skill); this library for one button over a still background | MIT | two scripts plus html2canvas |
| liquid-logo (Paper) | `LiquidMetal` from `@paper-design/shaders` | the **app** is PolyForm Shield, the **library** Apache-2.0 | 11 KB plain, about 13 KB on top of React |
| liquid-logo (collidingScopes) | its browser tool, to export a PNG or MP4 | MIT | 0 on your page if you ship the export |
| ShaderGradient (ruucm) | `@shadergradient/react` with three **0.186 or lower** | MIT | 360 KB with React and three |

## Liquid metal logo

`github.com/paper-design/liquid-logo` is the web tool. Its licence forbids use in a product that competes with theirs, so do not copy
its code. The same effect is published as a library under Apache-2.0: keep its licence, and its NOTICE line
"Powered by Paper Shaders: https://shaders.paper.design", with your third-party notices. Use only a logo you have the right to use.

React, `@paper-design/shaders-react` 0.0.84 (below 1.0: pin the exact version):

```jsx
import { LiquidMetal } from '@paper-design/shaders-react'

const still = matchMedia('(prefers-reduced-motion: reduce)').matches   // read it in an effect if the page is server-rendered

<a href="/" aria-label="Company name, home" style={{ display: 'block', width: 360 }}>
  <LiquidMetal image="/logo.svg" colorBack="#00000000" colorTint="#ffffff" speed={still ? 0 : 0.6} frame={still ? 4000 : 0}
    scale={0.9} fit="contain" maxPixelCount={360 * 220 * 4} style={{ width: 360, height: 220 }} />
</a>
```

Without React, `@paper-design/shaders`:

```js
import { LiquidMetalShapes, ShaderFitOptions, ShaderMount, defaultObjectSizing as s, getShaderColorFromString as color,
  liquidMetalFragmentShader, toProcessedLiquidMetal } from '@paper-design/shaders'

const still = matchMedia('(prefers-reduced-motion: reduce)').matches
const { pngBlob } = await toProcessedLiquidMetal('/logo.svg')
const image = new Image(); image.src = URL.createObjectURL(pngBlob); await image.decode()
const metal = new ShaderMount(document.querySelector('#logo'), liquidMetalFragmentShader, {
  u_image: image, u_isImage: true, u_shape: LiquidMetalShapes.none, u_colorBack: color('#00000000'), u_colorTint: color('#ffffff'),
  u_repetition: 2, u_softness: 0.1, u_shiftRed: 0.3, u_shiftBlue: 0.3, u_distortion: 0.07, u_contour: 0.4, u_angle: 70,
  u_fit: ShaderFitOptions.contain, u_scale: 0.9, u_rotation: s.rotation, u_offsetX: s.offsetX, u_offsetY: s.offsetY,
  u_originX: s.originX, u_originY: s.originY, u_worldWidth: s.worldWidth, u_worldHeight: s.worldHeight,
}, undefined, still ? 0 : 0.6, still ? 4000 : 0, 2, 360 * 220 * 4, ['u_image'])
// metal.dispose() when the element goes away
```

- The logo must be a solid shape on a transparent ground. Thin lines disappear: test at the size you will show.
- Put the plain SVG behind it until the shader is ready, and keep it as the fallback without WebGL.
- It pauses by itself in a hidden tab and off-screen; `speed` 0 draws one still frame [tested: no change with reduced motion].
- Bright parts vanish on white. Use a dark ground or a darker `colorTint`.
- One large logo only. In a header or at 24 px use the plain logo.

## Liquid glass

**First choice: CSS.** `design-terms` #344 (and the `liquid-glass` skill for the full recipe) works over moving content, costs nothing and stays a real button.

`github.com/dashersw/liquid-glass-js` bends what is behind it with WebGL. Know the limits before choosing it:

- **Do not run `npm i liquid-glass-js`.** That package is by another author. This project is not on npm: copy `container.js`,
  `button.js`, `glass.css` and `styles.css` at a fixed commit, with the MIT notice, and host html2canvas 1.4.1 yourself.
- It takes **one picture of the page** at the start and bends that. If the page changes, a video plays or the window changes size,
  the glass keeps showing the old picture [tested: new background, old reflection].
- Every glass element has its own WebGL canvas, and browsers drop old contexts after roughly 16. Use one or two.
- The button is a `<div>`: no keyboard, no role [tested]. Add them, as below.
- The label is white on a dark tint. Check contrast over the lightest part of the page.

```js
const b = new Button({ text: 'Book', size: 32, type: 'pill', tintOpacity: 0.35, onClick: openBooking })
Object.assign(b.element, { tabIndex: 0, role: 'button', ariaLabel: 'Book' })
b.element.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); b.element.click() }
})
document.querySelector('#cta').append(b.element)
```

Also give it a visible `:focus-visible` outline. Where `prefers-reduced-transparency` is set, show an ordinary solid button.

## ShaderGradient

`@shadergradient/react` 2.4.20 gives an **empty background with three 0.187** (`Can not resolve #include
<cube_uv_reflection_fragment>`). It rendered correctly with 0.169, 0.180, 0.183, 0.184, 0.185 and 0.186 [tested]. It does not declare
three as a peer dependency, so npm does not warn: `npm i three@0.186.0 --save-exact`, and look at the page after every update.

```jsx
import { ShaderGradient, ShaderGradientCanvas } from '@shadergradient/react'

<div style={{ position: 'relative', minHeight: 420, background: '#1f4d3a' }}>   {/* colour shown if WebGL fails */}
  <ShaderGradientCanvas style={{ position: 'absolute', inset: 0 }} pixelDensity={1} fov={45} pointerEvents="none">
    <ShaderGradient control="props" type="waterPlane" animate={still ? 'off' : 'on'} uSpeed={0.15} uStrength={2} uDensity={1.2}
      color1="#1f4d3a" color2="#8fb98f" color3="#f1efe2" lightType="3d" grain="on" cDistance={3.2} cPolarAngle={95} />
  </ShaderGradientCanvas>
  <h1 style={{ position: 'relative' }}>Headline</h1>
</div>
```

- `animate="off"` holds it still for reduced motion [tested].
- The result goes from near white to near black, far beyond the three colours given. Put text on a solid panel, or
  measure its contrast on both ends.
- If it does not need to move, export a still from the editor at shadergradient.co: 0 KB of script instead of 360.
