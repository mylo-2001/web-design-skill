# Magic UI

Magic UI is a set of animated React components built with Tailwind CSS and Motion (`motion` package). There is no
runtime package: the shadcn CLI copies each component's TypeScript source into your project. Site and docs:
https://magicui.design. Agent index: https://magicui.design/llms.txt. Source: https://github.com/magicuidesign/magicui
(pushed 2026-12-20). Registry index: https://magicui.design/r/registry.json (79 `registry:ui` items on 2026-12-21).
Typed props per export: https://magicui.design/component-props.json.

**Source markers.** **[docs]** what the site says. **[registry]** read in the registry JSON.
**[tested]** run in the 2026-12-21 lab (Vite 8 + React 19 + Tailwind 4.3 + TypeScript 7, see `references/magic-ui/references/verified.md`).
**[untested]** inferred, not run.

## Licence: what may be copied into a client project
- The free components are **MIT**, "Copyright (c) Magic UI":
  https://github.com/magicuidesign/magicui/blob/main/LICENSE.md (GitHub reports `MIT` for the repo).
- MIT allows use, copying, modification and redistribution, also commercial, if the copyright and permission
  notice stays with "all copies or substantial portions". In a client project: keep a credit line in a
  `THIRD_PARTY_NOTICES` file or a header comment in the copied files. Redistributing the components in your own kit is
  allowed under MIT with the notice.
- **Magic UI Pro** (https://pro.magicui.design, paid templates and blocks) is a different licence:
  https://pro.magicui.design/license. It allows personal and commercial landing pages and modification. It forbids
  redistributing, reselling or sharing the products, claiming authorship, and selling similar templates; it names
  USD 10,000 liquidated damages per unauthorised redistribution. Never mix Pro code into a public repo or kit.
- Skills and docs we write link to components; they do not paste component source.

## Prerequisites
- React with Tailwind CSS v4. The registry writes Tailwind v4 theme variables (`cssVars.theme`) and `@keyframes`
  straight into your global CSS [registry, tested]. Tailwind v3 projects would need the keyframes moved into
  `tailwind.config` by hand [untested].
- shadcn initialised: `npx shadcn@latest init` [docs]. In a Vite project: add Tailwind, the `@/*` alias, then
  `npx shadcn@latest init -d -y` [tested, shadcn 4.24.1]. With TypeScript 7, leave `baseUrl` out of `tsconfig`
  (`TS5102`) even though the shadcn Vite page shows it [tested].

## Install (verified)
```bash
npx shadcn@latest add @magicui/marquee @magicui/number-ticker @magicui/border-beam @magicui/text-animate -y
npx shadcn@latest add "https://magicui.design/r/shine-border.json" -y   # URL form, also works
```
The namespaced form worked with no `registries` entry in `components.json` [tested]; `@magicui` resolves through
the shadcn registry index (status "healthy" on 2026-12-21). It added `motion` 15.0.3 and appended the marquee
`--animate-*` variables and keyframes to `src/index.css` [tested]. `npm run build` passed with no edits to Magic UI
files [tested]. Note: `dock` imports `class-variance-authority` without declaring it; shadcn init normally installs
it [registry].

## Usage sketch (ours)
```tsx
import { NumberTicker } from "@/components/ui/number-ticker"

export function Stat() {
  return <p className="text-5xl font-semibold tabular-nums"><NumberTicker value={1240} /></p>
}
```
`NumberTicker` formats with a hard-coded `Intl.NumberFormat("en-US")` [registry]: for Greek or German pages, edit
the locale in your copy. It shows `0` until it scrolls into view and settles after about 4 s [tested].

## Catalogue by use (names checked against /r/registry.json on 2026-12-21)
| Use | Components |
|---|---|
| Backgrounds and patterns | `retro-grid`, `flickering-grid`, `animated-grid-pattern`, `interactive-grid-pattern`, `grid-pattern`, `dot-pattern`, `hexagon-pattern`, `striped-pattern`, `warp-background`, `ripple`, `light-rays`, `noise-texture`, `dither`, `glyph-matrix` |
| Particles and 3D | `particles`, `meteors`, `floating-3d-particles`, `globe` (cobe, WebGL), `icon-cloud`, `dotted-map`, `orbiting-circles` |
| Text effects | `text-animate`, `blur-fade`, `typing-animation`, `word-rotate`, `morphing-text`, `hyper-text`, `aurora-text`, `animated-gradient-text`, `animated-shiny-text`, `line-shadow-text`, `sparkles-text`, `spinning-text`, `comic-text`, `text-reveal`, `dia-text-reveal`, `highlighter`, `kinetic-text`, `text-3d-flip`, `video-text` |
| Numbers and progress | `number-ticker`, `animated-circular-progress-bar`, `scroll-progress`, `scroll-based-velocity` |
| Cards and borders | `magic-card`, `neon-gradient-card`, `border-beam`, `shine-border`, `glare-hover`, `backlight`, `lens` |
| Marquees and social proof | `marquee`, `animated-list`, `tweet-card`, `client-tweet-card`, `avatar-circles` |
| Buttons | `shimmer-button`, `shiny-button`, `rainbow-button`, `pulsating-button`, `ripple-button`, `interactive-hover-button`, `cool-mode`, `confetti`, `animated-theme-toggler` |
| Layout and features | `bento-grid`, `animated-beam`, `dock`, `file-tree`, `terminal`, `code-comparison` |
| Device mockups and media | `safari`, `iphone`, `android`, `hero-video-dialog`, `pixel-image`, `progressive-blur` |
| Cursors | `pointer`, `smooth-cursor` |

## Reduced motion (warning list)
Browser check with Playwright `reduced_motion='reduce'` [tested]:
- **Respect it:** `marquee` (stops), `border-beam` (hidden).
- **Keep animating:** `number-ticker` (still counts up), `text-animate` (still fades and blurs in).
- Wrapping the app in `<MotionConfig reducedMotion="user">` did not stop either of those two [tested].

From the registry source, not run in a browser [registry]:
- **Have handling:** `animated-beam` and `magic-card` (`useReducedMotion`), `aurora-text`, `shimmer-button` and
  `bento-grid` (`motion-reduce:` classes), `shine-border` (`motion-safe:`), `retro-grid` (media query).
- **No handling found:** `animated-grid-pattern`, `blur-fade`, `dock`, `globe`, `particles`, `text-animate`,
  `number-ticker`.
For anything not on the "respect" lists, check `prefers-reduced-motion` yourself and render the final state.

## Rules for good use
- **One or two effects per page.** Magic UI is strongest as an accent: a marquee of logos, one border beam on the
  pricing card you want picked, one number ticker row. Not all of them at once.
- **Keep the project's tokens.** Pass brand colours through props (`colorFrom`, `colorTo` on `border-beam`) or edit
  the copied classes. Do not let default purples and gradients override the palette.
- **Contrast on animated backgrounds.** Check text over `retro-grid`, `particles`, `warp-background` on every frame;
  add a scrim where needed. Animated gradient text must still pass contrast at its lightest colour stop.
- **Entrance effects must not hide content.** `text-animate` defaults to `once = false` [registry]: the text fades
  out again when scrolled away and was blank in a full-page screenshot [tested]. Pass `once` for headings, and keep
  key copy readable without JavaScript.
- **Mobile cost.** `globe`, `particles`, `floating-3d-particles`, `icon-cloud` and `flickering-grid` draw every frame
  on canvas or WebGL. Lower counts on small screens or show a still image. Hover effects need a touch fallback.
- **`'use client'`.** Most registry files start with it; `marquee`, `bento-grid` and `shimmer-button` do not
  [registry]. In this Vite project (`rsc: false`) the CLI removed the directive from the Magic UI files [tested];
  in Next.js App Router keep it, and add it to any file that uses hooks.
- **Marquees and auto-play:** pause on hover and focus (`pauseOnHover`), and never put the only copy of key
  information in a moving row (WCAG 2.2.2).

## MCP server (document only; do not add it without the user asking)
- Package `@magicuidesign/mcp` (MIT, repo https://github.com/magicuidesign/mcp, npm 2.1.2 on 2026-12-21).
- Tools: `listRegistryItems` (names and descriptions, optional `kind`, `limit`, `offset`) and `getRegistryItem`
  (install instructions, optional source, related items and examples). It reads the live registry [docs].
- Claude Code, per https://magicui.design/docs/mcp: `claude mcp add magicuidesign-mcp -- npx -y @magicuidesign/mcp@latest`.
  Other clients: `npx @magicuidesign/cli@latest install <cursor|windsurf|claude|cline|vscode|codex|…>`, or the JSON
  at https://magicui.design/mcp.json. It runs code from npm on each start: pin a version in a team setup.
- Magic UI also publishes its own agent skill: https://github.com/magicuidesign/magicui/tree/main/skills/magic-ui.

## When not to use it
- Dashboards, ERP and admin screens: use plain shadcn/ui.
- Calm, editorial or luxury brands where shimmer and beams feel cheap. Sites already committed to another effect
  library for the same role (Aceternity hero, React Bits text): pick one voice.
- Non-React stacks.

## Before you finish
1. Each component added with `@magicui/<name>`; `npm run build` passes; the new keyframes are in the global CSS.
2. Reduced motion checked in a browser for every component used; static fallbacks where it keeps moving.
3. Contrast passes over animated backgrounds; mobile frame rate holds.
4. MIT notice kept for copied files; no Pro code outside a licensed client project.

## Linked design skills

This skill is part of the design set (step 4 Hero, scroll and backgrounds). Coordinator: `web-design-supermind`,
which sets the order and settles any conflict between design skills. Closest companions: `aceternity-ui`,
`react-bits`, `shadcn`, `design-terms`. For any other step of the work, open `skill-router/references/design-map.md`
and load only the skill that step needs.
