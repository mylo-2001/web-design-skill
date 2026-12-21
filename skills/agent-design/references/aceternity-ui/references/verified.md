# Aceternity UI: what was verified (2026-12-21)

Lab: Windows 11, Node 24.14.0, npm 11.11.0. Packages installed by the steps below: create-vite 9.4.1, vite 8.4.4,
react 19.3.1, typescript 7.0.2, tailwindcss 4.3.5, shadcn 4.24.1 (style `base-nova`), motion 15.0.3.
Browser check: Python Playwright 1.65.2, `p.chromium.launch(channel='chromium')`, headless, 1280×900.
The same lab also tested Magic UI (see the `magic-ui` skill).

## Sources read
- https://ui.aceternity.com/llms.txt and https://ui.aceternity.com/llms-full.txt (generated 2026-12-21)
- https://ui.aceternity.com/api/components: 115 components, with name, dependencies, registryDependencies, files
- https://ui.aceternity.com/licence (licence text), https://ui.aceternity.com/components/cli (install forms)
- https://ui.shadcn.com/r/registries.json: `@aceternity` → `https://ui.aceternity.com/registry/{name}.json`,
  health status "degraded" ("Sampled registry items are failing validation"), 324 items
- Docs pages of `aurora-background` and `infinite-moving-cards` (CSS snippets)

## Licence findings
- https://ui.aceternity.com/licence: non-exclusive worldwide licence; unlimited end products for you or clients,
  which may be sold; modification allowed. Prohibited: redistributing the item or its source files, selling or
  distributing it or derivatives on any marketplace, making themes or templates for sale.
- llms-full.txt line 5: "free to use in unlimited personal and commercial projects. Reselling or redistributing the
  components as a competing library is not permitted."
- llms-full.txt also calls the free catalogue "open source"; no public repo exists (`api.github.com/repos/aceternity/ui`
  → 404) and the licence is not an OSI licence. Treat it as source-available under the Aceternity License.
- Pro item `premium-auth-split.json` → HTTP 401 `{"error":"Unauthorized - Please provide a valid API token or sign in"}`.

## Registry facts (curl of `https://ui.aceternity.com/registry/<name>.json`)
No item declares `cssVars`, `css` or `tailwind` fields; no item has a `$schema`. All are `registry:ui`.
"use client" = first line of the file. "RM" = contains `useReducedMotion`, `prefers-reduced-motion` or `motion-reduce:`.

| Name | dependencies | registryDependencies | Imports seen | use client | RM | Notes |
|---|---|---|---|---|---|---|
| 3d-card | – | – | react | yes | no | |
| aurora-background | – | – | react | yes | no | uses `animate-aurora`, not defined by the item |
| background-beams | motion | – | motion/react | yes | no | |
| bento-grid | @tabler/icons-react | – | – | no | no | |
| card-spotlight | motion | canvas-reveal-effect (URL) | three, @react-three/fiber, motion/react | yes | no | pulls three.js |
| flip-words | motion | – | motion/react | yes | no | |
| globe | three, three-globe, @react-three/fiber@alpha, @react-three/drei; dev: @types/three | – | same | yes | no | alpha pin |
| glowing-effect | lucide-react | – | motion/react | yes | no | `motion` not declared |
| hero-highlight | mini-svg-data-uri, motion | – | motion/react | yes | no | |
| infinite-moving-cards | – | – | react | yes | no | uses `animate-scroll`, not defined by the item |
| lamp | motion | – | motion/react | yes | no | |
| moving-border | motion | – | motion/react | yes | no | |
| sparkles | @tsparticles/react, @tsparticles/engine, @tsparticles/slim, motion | – | same | yes | no | |
| spotlight-new | – | – | motion/react | yes | no | `motion` not declared |
| text-generate-effect | motion | – | motion/react | yes | no | |
| wavy-background | simplex-noise | – | react, simplex-noise | yes | no | |

Dependency counts over all 115 items (from /api/components): motion 66, @tabler/icons-react 13, three 4,
react-three-fiber 2, tsParticles 1. One item lists `motion/react` itself as a dependency (a registry error).

Name checks (HTTP status of `/registry/<name>.json`): `3d-card` 200, `3d-card-effect` 401, `lamp` 200,
`lamp-effect` 401, `cover` 200, `container-cover` 401, `globe` 200, `github-globe` 401,
`grid-and-dot-backgrounds` 401, `grid` 200. llms-full.txt prints `@aceternity/3d-card-effect`, which fails.

## Commands that worked (in `lab16-react/`)
```bash
npm create vite@latest lab16-react -- --template react-ts --no-interactive
npm install --ignore-scripts
npm install --ignore-scripts tailwindcss @tailwindcss/vite
# src/index.css -> @import "tailwindcss";  vite.config.ts -> tailwindcss() + "@" alias (shadcn Vite docs)
# tsconfig.json + tsconfig.app.json -> "paths": { "@/*": ["./src/*"] }   (baseUrl removed, see below)
npx shadcn@latest init -d -y
npx shadcn@latest add @aceternity/infinite-moving-cards @aceternity/moving-border @aceternity/text-generate-effect -y
npx shadcn@latest add https://ui.aceternity.com/registry/aurora-background.json -y
npm run build
npx serve -s dist -l 4716
```
`shadcn init` and `add` install packages themselves; `--ignore-scripts` could not be passed to them.
The Aceternity adds installed no new package (motion was already present from the Magic UI add).

## Build result
1. With `baseUrl` as the shadcn Vite page shows: `TS5102: Option 'baseUrl' has been removed`. Fixed by removing it.
2. Then `tsc -b` failed in three Aceternity files (Magic UI files passed):
   - `aurora-background.tsx(3,17)`: TS1484, `ReactNode` must be a type-only import (`verbatimModuleSyntax`).
   - `infinite-moving-cards.tsx(88,27)`: TS6133, `idx` declared but never read.
   - `moving-border.tsx(85,19)`: TS2554, `useRef<any>()` expected 1 argument.
   These are not in the docs. Fixed with one-line edits (`type ReactNode`, drop `idx`, `useRef<any>(null)`).
3. Build passed (vite 8.4.4, 484 modules, main JS 386.6 kB, 129.8 kB gzip for the whole 8-component page).
4. The build passing did not mean the components worked: `animate-aurora` and `animate-scroll` were missing from
   the CSS. Fixed by adding the `@theme inline` blocks from the two docs pages to `src/index.css`.

## Browser results (served `dist`, Playwright)
No console errors or page errors in any run. All sections rendered (832 px wide each).
"Changes" = number of visible nodes whose transform, opacity, filter, background-position, offset-distance, text or
inline style changed in each window after scrolling the section into view (50–300, 300–550, 550–1050, 1050–2050,
2050–3050 ms).

Before adding the docs CSS:
| Component | no-preference | reduce |
|---|---|---|
| infinite-moving-cards | 0,0,0,0,0 (still) | 0,0,0,0,0 |
| moving-border | 0,1,1,1,1 | 1,1,1,1,1 |
| text-generate-effect | 2,4,5,3,0 | 2,4,5,3,0 |
| aurora-background | 0 (no animation) | 0 |

After adding the docs CSS:
| Component | no-preference | reduce | Respects reduced motion? |
|---|---|---|---|
| infinite-moving-cards | 1,1,1,1,1, CSS animation `scroll` running | same | no |
| moving-border | 1,1,1,1,1 | 1,1,1,1,1 | no |
| text-generate-effect | 3,4,5,2,0 (entrance, about 2 s) | 3,4,5,3,0 | no |
| aurora-background | `::after` background-position 50.08% → 52.26% in 500 ms | 51.25% → 53.84% | no |

With `<MotionConfig reducedMotion="user">` around the app: no change for any Aceternity component under `reduce`.

## Not verified
- Next.js App Router, React Server Components and SSR output (only Vite was built).
- Tailwind v3 projects; the other ~111 components; Pro blocks (need a token).
- Mobile frame rate (no device test); contrast was not measured, only screenshots looked at.
- The exact Pro seat terms beyond the pricing summary in llms-full.txt.
