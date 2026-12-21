# Magic UI: what was verified (2026-12-21)

Lab: Windows 11, Node 24.14.0, npm 11.11.0. Packages installed by the steps below: create-vite 9.4.1, vite 8.4.4,
react 19.3.1, typescript 7.0.2, tailwindcss 4.3.5, shadcn 4.24.1 (style `base-nova`), motion 15.0.3.
Browser check: Python Playwright 1.65.2, `p.chromium.launch(channel='chromium')`, headless, 1280×900.
The same lab also tested Aceternity UI (see the `aceternity-ui` skill).

## Sources read
- https://magicui.design/llms.txt, https://magicui.design/docs/installation.md, https://magicui.design/docs/mcp.md,
  https://magicui.design/mcp.json
- https://magicui.design/r/registry.json: 267 items (79 `registry:ui`, 186 examples, 1 style, 1 lib)
- https://ui.shadcn.com/r/registries.json: `@magicui` → `https://magicui.design/r/{name}`, status "healthy", 267 items
  (`/r/marquee` without `.json` answers 308 to the `.json` URL)
- https://github.com/magicuidesign/magicui (LICENSE.md; GitHub API `license.spdx_id` = MIT; pushed 2026-12-20)
- https://github.com/magicuidesign/mcp (README; MIT; pushed 2026-12-19); `npm view @magicuidesign/mcp` → 2.1.2, MIT
- https://pro.magicui.design/license (Magic UI Pro licence, effective October 14, 2024)

## Licence findings
- Free components: MIT, "Copyright (c) Magic UI" —
  https://raw.githubusercontent.com/magicuidesign/magicui/main/LICENSE.md. Commercial use, modification and
  redistribution allowed; keep the notice with copies or substantial portions.
- Magic UI Pro: personal and commercial landing pages allowed, modification allowed; no redistribution, reselling,
  sharing or transfer (original or modified), no claiming authorship, no competing templates; USD 10,000 liquidated
  damages per unauthorised redistribution; California law.
- MCP server: MIT.

## Registry facts (curl of `https://magicui.design/r/<name>.json`)
All items have `$schema: https://ui.shadcn.com/schema/registry-item.json` and type `registry:ui`; none has
`devDependencies` or a `tailwind` (v3 config) field. Tailwind v4 theme variables come as `cssVars.theme` plus `css`
keyframes. "use client" = first line of the registry file. "RM" = how it handles reduced motion in the source.

| Name | dependencies | registryDependencies | cssVars.theme / css | use client | RM in source |
|---|---|---|---|---|---|
| animated-beam | motion | – | – | yes | `useReducedMotion` |
| animated-grid-pattern | motion | – | – | yes | none |
| aurora-text | – | – | `--animate-aurora`, `@keyframes aurora` | yes | `motion-reduce:animate-none` |
| bento-grid | @radix-ui/react-icons | button | – | no | `motion-reduce:` classes |
| blur-fade | motion | – | – | yes | none |
| border-beam | motion | – | – | yes | `motion-reduce:hidden` |
| dock | motion | – | – | yes | none (imports undeclared `class-variance-authority`) |
| globe | cobe@^0.6.4, motion | – | – | yes | none |
| magic-card | motion | – | – | yes | `useReducedMotion`, `motion-reduce:transition-none` |
| marquee | – | – | `--animate-marquee`, `--animate-marquee-vertical` + keyframes | no | `motion-reduce:animate-none` |
| number-ticker | motion | – | – | yes | none |
| particles | – | – | – | yes | none |
| retro-grid | – | – | – | yes | `@media (prefers-reduced-motion: reduce)` |
| shimmer-button | – | – | `--animate-shimmer-slide`, `--animate-spin-around` + keyframes | no | `motion-reduce:hidden` |
| shine-border | – | – | `--animate-shine` + keyframes | yes | `motion-safe:animate-shine` |
| text-animate | motion | – | – | yes | none |

`motion` is declared without a version; the CLI installed `motion@^15.0.3`. No item uses `framer-motion`.

## Commands that worked (in `lab16-react/`)
```bash
npm create vite@latest lab16-react -- --template react-ts --no-interactive
npm install --ignore-scripts
npm install --ignore-scripts tailwindcss @tailwindcss/vite
# src/index.css -> @import "tailwindcss";  vite.config.ts -> tailwindcss() + "@" alias (shadcn Vite docs)
# tsconfig.json + tsconfig.app.json -> "paths": { "@/*": ["./src/*"] }   (no baseUrl: TS5102 on TypeScript 7)
npx shadcn@latest init -d -y
npx shadcn@latest add @magicui/marquee @magicui/number-ticker @magicui/border-beam @magicui/text-animate -y
npx shadcn@latest add "https://magicui.design/r/shine-border.json" -y
npm run build
npx serve -s dist -l 4716
```
`shadcn init` and `add` install packages themselves; `--ignore-scripts` could not be passed to them.
The `@magicui/*` add created 4 files in `src/components/ui/`, added `motion` to `package.json` and appended the
marquee theme variables and keyframes to `src/index.css`. The URL add appended `--animate-shine` and its keyframes.
With `rsc: false` in `components.json`, the installed Magic UI files no longer start with `"use client"`.

## Build result
`tsc -b && vite build` passed with no edits to any Magic UI file (after the `baseUrl` fix, which is a shadcn docs
vs TypeScript 7 issue). Whole 8-component lab page: 484 modules, main JS 386.6 kB (129.8 kB gzip).

## Browser results (served `dist`, Playwright)
No console errors or page errors. All four sections rendered (832 px wide).
"Changes" = number of visible nodes whose transform, opacity, filter, background-position, offset-distance, text or
inline style changed in each window after scrolling the section into view (50–300, 300–550, 550–1050, 1050–2050,
2050–3050 ms).

| Component | no-preference | reduce | Respects reduced motion? |
|---|---|---|---|
| marquee | 0,4,4,4,4; 4 CSS animations `marquee` running | 0,0,0,0,0; no animation | yes |
| number-ticker | 1,1,1,1,1 (counts up; 0 → 1,240 settles at about 4 s) | still counts: 13 → 1,018 → … → 1,240 | no |
| border-beam | 1,1,1,1,1 | 0 (beam hidden) | yes |
| text-animate | 13,12,2,0,0 (word blur-in, about 1 s) | 13,13,3,0,0 | no |

With `<MotionConfig reducedMotion="user">` around the app: `number-ticker` and `text-animate` still animated under
`reduce` (text-animate 13,9,0,0,0).

Other observation: `text-animate` has `once = false`; in the final full-page screenshot, taken scrolled to the
bottom, its text was invisible (it animates out when out of view).

## Not verified
- Next.js App Router and SSR output; Tailwind v3 projects.
- Components other than the five installed; the "RM in source" column for the others is from source text only.
- Running the MCP server (documented only; no config was changed).
- Mobile frame rate; measured contrast.
