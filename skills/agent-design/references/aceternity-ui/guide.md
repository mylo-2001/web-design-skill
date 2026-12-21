# Aceternity UI

Aceternity UI is a set of animated React components built with Tailwind CSS and Motion (the package `motion`,
formerly Framer Motion). There is no npm package: the shadcn CLI copies the TypeScript source into your project,
and from then on you own that code. Site: https://ui.aceternity.com. Agent index: https://ui.aceternity.com/llms.txt.
Machine-readable catalogue with the real registry names and dependencies: https://ui.aceternity.com/api/components.
There is no public source repository (`github.com/aceternity/ui` returns 404 on 2026-12-21).

**Source markers.** **[docs]** what the site says. **[registry]** read in the registry JSON.
**[tested]** run in the 2026-12-21 lab (Vite 8 + React 19 + Tailwind 4.3 + TypeScript 7, see `references/aceternity-ui/references/verified.md`).
**[untested]** inferred, not run.

## Licence: what may be copied into a client project
- Terms: https://ui.aceternity.com/licence (the "Aceternity License", not MIT, not open source in the OSI sense).
- Allowed [docs]: unlimited end products for yourself or clients (websites, web apps, mobile apps); selling or
  licensing those end products; modifying and combining the code.
- Not allowed [docs]: redistributing the source files as such; selling or sharing the items or derivatives on any
  marketplace; building themes, templates or component kits for sale.
- The llms-full summary says the same: free for unlimited personal and commercial projects, no reselling or
  redistributing as a competing library (https://ui.aceternity.com/llms-full.txt).
- So: copy components into a client site, yes. Publish them in a public UI kit, template, starter or
  npm package, no. Do not paste their source into skills, docs or gists either: link to the docs page.
- **Pro** (All-Access, paid): blocks, templates, pages and interactions. Their registry items answer
  `401 Unauthorized` without a token [tested]. Never copy Pro code from screenshots or other people's repos.
  Use Pro only if the client holds the licence (team size per seat; see https://ui.aceternity.com/pricing).

## Prerequisites
- React 18+ with Tailwind CSS v4 (v3 also documented) [docs]. Next.js is the reference setup; Vite works [tested].
- shadcn initialised (`components.json`, `@/*` alias, `cn` helper). In a Vite project:
  `npx shadcn@latest init -d -y` after adding Tailwind and the alias [tested, shadcn 4.24.1].
- TypeScript 7 removed `baseUrl`: use `"paths": { "@/*": ["./src/*"] }` without it, even though the shadcn Vite
  page still shows `baseUrl` [tested: `TS5102: Option 'baseUrl' has been removed`].

## Install (verified)
```bash
npx shadcn@latest add @aceternity/infinite-moving-cards @aceternity/moving-border -y
npx shadcn@latest add https://ui.aceternity.com/registry/aurora-background.json -y   # same item, URL form
```
Both forms worked [tested]. `@aceternity` resolves through the public shadcn registry index; nothing needs adding
to `components.json`. Files land in `src/components/ui/<name>.tsx`. Dependencies are installed with them.

**Use the registry name, not the docs URL.** Some docs pages have other slugs, and their names return 401 [tested]:
`3d-card-effect` → `3d-card`, `lamp-effect` → `lamp`, `container-cover` → `cover`,
`github-globe` → `globe`; `grid-and-dot-backgrounds` has no item of that name. Take names from `/api/components`.

**After adding, check three things** [tested]:
1. **CSS the registry does not add.** `aurora-background` (`animate-aurora`) and `infinite-moving-cards`
   (`animate-scroll`) render but stay still until you paste the `@theme inline { … @keyframes … }` block from their
   docs page into your global CSS. Grep new files for `animate-` names that your CSS does not define.
2. **Undeclared dependencies** [registry]: `glowing-effect` and `spotlight-new` import `motion/react` without
   declaring `motion`; `globe` pins `@react-three/fiber@alpha`. Run `npm ls motion` and the build.
3. **Strict TypeScript.** Under Vite's default `tsconfig.app.json`, three files failed `tsc -b`:
   `aurora-background` (type import, TS1484), `infinite-moving-cards` (unused `idx`, TS6133),
   `moving-border` (`useRef<any>()` needs an argument, TS2554). One-line fixes; you own the code.

## Usage sketch (ours)
```tsx
import { InfiniteMovingCards } from "@/components/ui/infinite-moving-cards"

const quotes = [{ quote: "Set-up took one afternoon.", name: "A. Client", title: "Site lead" }]
export function Proof() {
  return <InfiniteMovingCards items={quotes} direction="left" speed="slow" pauseOnHover />
}
```
Props and demos: each docs page (for example https://ui.aceternity.com/components/infinite-moving-cards).

## Catalogue by use (registry names, checked against /api/components on 2026-12-21)
| Use | Components |
|---|---|
| Hero backgrounds | `aurora-background`, `background-beams`, `background-beams-with-collision`, `background-lines`, `background-gradient-animation`, `background-boxes`, `background-ripple-effect`, `background-cubes-grid`, `wavy-background`, `vortex`, `sparkles`, `shooting-stars` + `stars-background`, `meteors`, `dotted-glow-background`, `noise-background`, `cloud-shader`, `raindrop-shader`, `scales`, `grid` (helper, no description) |
| Spotlights and light | `spotlight`, `spotlight-new`, `lamp`, `hero-highlight` |
| Scroll scenes | `hero-parallax`, `container-scroll-animation`, `macbook-scroll`, `3d-marquee`, `parallax-scroll`, `sticky-scroll-reveal`, `tracing-beam`, `timeline`, `google-gemini-effect` |
| Text effects | `text-generate-effect`, `typewriter-effect`, `flip-words`, `container-text-flip`, `layout-text-flip`, `colourful-text`, `encrypted-text`, `text-hover-effect`, `pointer-highlight`, `cover`, `canvas-text`, `squiggly-text`, `text-flipping-board`, `text-reveal-card` |
| Cards | `3d-card`, `card-spotlight`, `wobble-card`, `glare-card`, `evervault-card`, `comet-card`, `focus-cards`, `card-stack`, `card-hover-effect`, `direction-aware-hover`, `draggable-card`, `tooltip-card`, `background-gradient`, `glowing-stars`, `canvas-reveal-effect` |
| Marquees, carousels, testimonials | `infinite-moving-cards`, `animated-testimonials`, `apple-cards-carousel`, `carousel`, `images-slider`, `parallax-hero-images` |
| Buttons and borders | `moving-border`, `hover-border-gradient`, `glowing-effect`, `stateful-button`, `magnetic-button`, `tailwindcss-buttons` |
| Navigation | `floating-navbar`, `navbar-menu`, `resizable-navbar`, `floating-dock`, `sidebar`, `tabs`, `notch`, `sticky-banner` |
| Layout | `bento-grid`, `layout-grid` |
| Forms | `placeholders-and-vanish-input`, `file-upload`, `gooey-input`, `input`, `label` |
| Globes and maps | `globe` (three + react-three-fiber), `3d-globe`, `world-map`, `3d-pin` |
| Image and media effects | `lens`, `compare`, `svg-mask-effect`, `pixelated-canvas`, `dither-shader`, `ascii-art`, `chromatic-image`, `webcam-pixel-grid`, `liquid-glass`, `images-badge` |
| Overlays, loaders, misc | `animated-modal`, `animated-tooltip`, `link-preview`, `multi-step-loader`, `loader`, `image-generation-loader`, `following-pointer`, `code-block`, `terminal`, `keyboard` |

Heavy ones [registry]: `globe` and `canvas-reveal-effect` (three.js, react-three-fiber), `sparkles` (tsParticles),
`wavy-background` and `vortex` (canvas loops). `card-spotlight` pulls in `canvas-reveal-effect` and three.js too.

## Rules for good use
- **One or two effects per page.** One living hero moment, plus at most one quieter accent (a border or a text
  reveal). Three animated backgrounds on one page read as a template, not a brand.
- **Keep the project's tokens.** Components ship hard-coded colours (`aurora-background` sets `--blue-500` and
  friends inline; cards use `zinc`). Swap them for the project's CSS variables before shipping.
- **Reduced motion is your job.** None of the 16 registry files read contain `useReducedMotion`,
  `prefers-reduced-motion` or `motion-reduce:` [registry]. In the browser, all four tested components kept
  animating under `reduced_motion='reduce'` [tested]. `<MotionConfig reducedMotion="user">` did not stop them
  [tested]. Check `matchMedia('(prefers-reduced-motion: reduce)')` and render a static version, or add
  `motion-reduce:animate-none` to CSS-animated elements.
- **Contrast on moving backgrounds.** Measure text contrast on the lightest and the darkest frame. Add a scrim or
  a solid panel under body text. Keep long text off animated backgrounds.
- **Mobile cost.** WebGL, canvas and particle components run every frame. Test on a mid-range phone. Lower particle
  counts or show a still image below `md`. Hover-only effects (lens, 3D cards, direction-aware hover) need a tap or
  static fallback on touch.
- **`'use client'`.** 15 of the 16 files read start with `"use client"` (not `bento-grid`) [registry]. Keep it in
  Next.js App Router; wrap the component, not the whole page. The CLI kept the directive in the Vite project too.
- **Content must exist without the animation.** `text-generate-effect` starts at opacity 0 [tested]: keep headings
  in plain HTML for SEO and no-JS, and do not hide the page's main message behind an entrance effect.
- **Pause loops.** Marquees and carousels need a pause on hover and focus, and must never carry the only copy of
  key information (WCAG 2.2.2 for motion longer than 5 seconds).

## When not to use it
- Dashboards, ERP and admin screens: use plain shadcn/ui. Motion there slows people down.
- When the brand calls for calm or editorial design. When the site already uses another motion system (GSAP
  timelines, Magic UI accents) for the same job: pick one look.
- Projects that are themselves templates or UI kits for sale (licence).
- When the build has no React (plain HTML, Astro without islands, WordPress themes).

## Before you finish
1. Each component installed by its registry name; `npm run build` passes.
2. Every `animate-*` class used by new files is defined in the global CSS.
3. Reduced motion shows static content; text contrast passes on all frames.
4. The licence fits: client end product, no redistribution of source, Pro only with a licence.

## Linked design skills

This skill is part of the design set (step 4 Hero, scroll and backgrounds). Coordinator: `web-design-supermind`,
which sets the order and settles any conflict between design skills. Closest companions: `magic-ui`, `react-bits`,
`shadcn`, `design-terms`. For any other step of the work, open `skill-router/references/design-map.md` and load only
the skill that step needs.
