# Animated icon sources: per-source facts

Fetched 2026-12-07 from each site's own pages. Quoted names, commands and attributes are as documented there.
**Unverified** = the site did not say it, or could not be fetched. Re-check license pages before shipping; terms change.

---

## 1. lucide-animated.com

**What:** "free, open-source collection of 469 animated React icons", built with Motion (motion.dev) on Lucide's designs. Author @pqoqubbw, repo `github.com/pqoqubbw/icons`.
**Formats:** React + TypeScript components (one `.tsx` per icon). No Lottie, GIF or plain-SVG download documented.
**Install (shadcn registry, one icon per command):**
```bash
npx shadcn@latest add "https://lucide-animated.com/r/activity.json"
```
Writes `components/icons/<icon-name>.tsx`, adds `motion` to dependencies. Names in the URL are kebab-case. Needs React 18+; imports `cn` from `@/lib/utils` (shadcn setup assumed); Tailwind recommended, not required.
**Use (from the installed registry source):**
```tsx
import { ActivityIcon, type ActivityIconHandle } from "@/components/icons/activity";
<ActivityIcon size={24} className="text-emerald-500" />
```
- The homepage example says `import { Activity }`, but the registry file and per-icon page export `ActivityIcon`. Trust the installed file.
- Props: `size?: number` (default 28) plus `HTMLAttributes<HTMLDivElement>`. They go to a wrapping `<div>`, not the `<svg>` (the homepage says "SVG props", but the source spreads them on the div). The SVG uses `stroke="currentColor"` and `strokeWidth="2"`, the Lucide defaults.
- **Trigger:** hover only (`onMouseEnter`/`onMouseLeave` on the wrapper). The site says hover needs a hover-capable device; on touch, use the ref.
- **Ref handle:** `startAnimation()` / `stopAnimation()`. Passing a ref sets the icon to controlled mode, and from then on hover no longer animates it, so you drive it yourself.
- **Reduced motion:** the component source has no `prefers-reduced-motion` handling. You must gate it (see SKILL.md).
**License:** MIT, "free for personal and commercial use". Attribution not required by MIT beyond keeping the notice in copies of the code.
**Weight:** each icon is a small file, but it pulls in `motion` (bundle size not stated by the site).
**Extras:** MCP server at `https://lucide-animated.com/mcp` (`search_icons`, `list_icons`, `get_icon`). Index at `/llms.txt`, per-icon docs at `/icons/<name>.md`. Community ports: Svelte (movingicons.dev), Vue (imfenghuang.github.io/icons), Angular (ajitzero/animated-icons), Flutter (flutter_lucide_animated). These are third-party, so check their own licenses.
**No-build static site:** not usable directly, because every icon is a React component. Copy the SVG path data (Lucide geometry, ISC/MIT) and recreate the motion with CSS `stroke-dasharray` or GSAP if you want the look.

---

## 2. flaticon.com/animated-icons: UNVERIFIED (site returns HTTP 403 to fetch)

Every page fetched (`/animated-icons`, `/legal`, Freepik FAQ) returned 403. The only information came from search-result snippets of flaticon.com pages, and **none of it was confirmed by fetching**:
- The snippets say formats are "JSON for Lottie, GIF, SVG and After Effects". The listing page also mentions "GIF and MP4 FREE" as ready-to-use formats and After Effects + JSON as editable. Individual icon pages mention JSON/GIF/static SVG and do not list MP4, so the formats per icon seem to vary.
- Free icons: "free for personal and commercial purpose with attribution". Each icon page has a "How to attribute?" section.
- Premium: removes the attribution requirement. A cached price was seen, so treat any price as unverified.
- A Freepik (parent company) FAQ snippet says free = GIF/MP4/PNG and Premium = AEP/JSON. It is unverified whether this applies to Flaticon.
**Install/embed:** no developer package, CDN or web component is documented that I could confirm. In practice you download files (GIF/MP4/Lottie JSON) and play them yourself (`<img>`, `<video>`, or a Lottie player).
**Before use:** open the specific icon page in a browser, read its license box and "How to attribute?", and record the attribution text with the asset. Count, styles and redistribution limits are unverified.

---

## 3. allsvgicons.com

**What:** free aggregator, "over 590,000 icons from 289+ open-source libraries" (Lucide, Tabler, Phosphor, Material Design Icons, Material Symbols, Fluent, ...). Copy raw SVG, or download SVG / PNG / JSX / Base64, no sign-up. Tools include SVG to component (React/Vue/Svelte/Solid/React Native), optimizer, sprite maker, colour editor, plus an MCP integration.
**Animated:** `/collections/animated/` has **1,711 icons in 3 packs**, all MIT:
- SVG Spinners: 46 icons
- Material Line Icons (Line MD): 1,218 icons
- Meteocons: 447 icons

How they animate (site's words): "Most icons here (Line MD, SVG Spinners) use SMIL tags such as `<animate>` and `<animateTransform>`". Others use CSS keyframes in a `<style>` block. **No JavaScript needed.** SMIL can be paused on an inline SVG with `svgEl.pauseAnimations()`. CSS-animated ones respond to `animation-play-state`.
**Triggers:** mostly autoplay or loop on load (built into the file). Hover or click requires your own CSS/JS. No trigger API.
**License:** per pack, shown on each pack page. The FAQ says "Most use MIT, Apache 2.0 or ISC, which need no credit on your site". Some packs are CC BY 4.0 (credit the author), a few are GPL/OFL, and **two are non-commercial CC BY-NC**: Custom Brand Icons (`/pack/cbi/`) and PrestaShop Icons (`/pack/ps/`). Always read the pack license, not the site's.
**Weight:** a single inline SVG, usually tiny, with no player. This is the lightest option.

---

## 4. useanimations.com

**What:** "300 micro animations", free, for React, shadcn/ui and any Lottie player. Categories cover alerts, navigation, actions, media, weather and social.
**Formats:** Lottie JSON per icon (`https://useanimations.com/icons/<id>.json`), static SVG for each state, and a ZIP (`/icons/<id>.zip`). GIF and After Effects are not mentioned (unverified).
**React:**
```bash
npm install react-useanimations
```
```jsx
import UseAnimations from 'react-useanimations';
import github from 'react-useanimations/lib/github';
<UseAnimations animation={github} size={32} />
```
Marked `'use client'` (works with Next.js / Remix / Astro SSR).
Props: `animation`, `size` (default 24; number = px, or a CSS length string), `strokeColor` (default `'currentColor'`), `fillColor` (defaults to strokeColor), `interaction` (`loop | click-toggle | click-replay | hover | hover-loop | hover-replay`, each icon has a default), `active` (controlled end state for click-toggle), `autoplay`, `loop`, `speed` (default 1), `render` (custom wrapper; spreads `eventProps` on your `<button>` and `animationProps` on an inner span, so hover also plays on keyboard focus). Other props such as `onClick` go to the wrapper `<span>`, and `event.preventDefault()` skips the animation. Removed or deprecated in v3: `reverse` (use `active`), `wrapperStyle` (use `style`), `pathCss`, `options`.
**shadcn:**
```bash
npx shadcn@latest add https://useanimations.com/r/checkmark.json
```
This writes `components/animations/<id>.tsx` and exports `Animated<PascalId>` (e.g. `<AnimatedCheckmark size={24} />`), with the same props. Optional `"@useanimations"` registry entry in `components.json`: `https://useanimations.com/r/{name}.json`.
**Vanilla (documented pattern):** load lottie-web and create the animation with `renderer: 'svg'`, `loop: false`, `autoplay: false`, and `path` set to the icon JSON. For hover, call `setDirection(1)` + `play()` on mouseenter and `setDirection(-1)` + `play()` on mouseleave. Icons using expressions (`loopOut()`, `wiggle()`) need the **full** lottie-web build, not `lottie_light`.
**Reduced motion:** the React player handles it. Loops show the first frame, hover and replay don't play, and toggles jump to the new state. Touch taps don't fire hover animations. **In vanilla lottie-web you must do this yourself.**
**A11y:** `aria-hidden` unless you pass `aria-label`. For icon-only controls, use a real `<button aria-label>`, and show toggle state with `aria-pressed`/`aria-expanded`.
**Weight:** player 8 kB gzipped with no dependencies. Icons are 1–15 kB (median 2 kB), one module each, so builds tree-shake. Dev servers load all icons via `react-useanimations/icons`, so prefer `lib/<name>`.
**License:** MIT for the icons and the package. "Not required, but appreciated" attribution. Commercial use, modification and redistribution are allowed, "including inside icon packs, templates, themes, UI kits and component registries". Keep the license notice when redistributing the files.

---

## 5. lordicon.com

**What:** "49,000+" animated icons, "9,800+ free icons, no login required". Families: **Wired** (40,163, decorative: Outline/Flat/Lineal/Gradient), **System** (2,304, minimalist: Outline/Black/Color/Motif), and **Doodle** (hand-drawn, count not shown). States include Intro, Hover, Morph, Loop and more.
**Exports:** "Lottie, GIF, MP4, SVG, PNG, WebP, APNG, AEP, MOGRT, and more". The Free plan lists "Lottie, GIF, MP4, WebP, PNG, SVG". The default JSON download includes only the chosen animation. Choose the **"Raw"** format to get multiple states or to change `stroke` on the page.
**Web component:**
```html
<script type="module" src="https://cdn.jsdelivr.net/npm/@lordicon/element@3"></script>
<lord-icon src="/icons/lock.json" trigger="hover"></lord-icon>
```
or `npm install @lordicon/element`, then `import { defineElement } from "@lordicon/element"; defineElement();`. Size it with CSS (`lord-icon { width: 48px; height: 48px; }`).
Attributes: `src`, `trigger`, `state` (e.g. `loop-spin`, `morph-unlocked`), `target` (selector whose events drive it, e.g. `.card`), `intro` (`hover-jump` / `delay=800` / `in-reveal, after=.card`), `colors="primary:#e5484d,secondary:#3e63dd"` (or CSS vars `--lord-icon-primary`/`--lord-icon-secondary`), `current-color`, `stroke` (`light|regular|bold`), `speed`, `loading` (`lazy|interaction|delay:1000`), `motion="always"`.
Triggers: `hover` (also keyboard focus), `click`, `loop` / `loop(1000)`, `loop-on-hover`, `in` (into view), `morph`, `boomerang`, `follow` (default `aria-pressed`; `follow(aria-selected)`, `follow(data-count)`), `sequence(play in-reveal, wait 500, ...)`. With no trigger the icon stays still until JS plays it.
JS: `icon.play()` (returns a promise; `{ state }`), `pause()`, `stop()`. Events: `ready` (exposes `icon.states`), `complete`, `error`. `icon.player` gives the underlying player. Standalone player: `npm install @lordicon/web`, `new Player(container, data)`. With many icons, create a player in view and call `player.destroy()` on leave.
Perf/CLS: content inside `<lord-icon>` (e.g. a static SVG `<img>`) shows until ready. Reserve size via `lord-icon:not(:defined) > *` and fade in with `lord-icon:state(ready)`.
**Reduced motion: built in.** Icons show their final frame and loops stand still. `motion="always"` overrides this, so do not use it on decorative icons.
**React:**
```bash
npm install @lordicon/react
```
```tsx
import { LordIcon } from "@lordicon/react";
<LordIcon src="/icons/lock.json" trigger="hover" style={{ width: 48, height: 48 }} />
```
Props mirror the element: `src` or `icon` (imported data), `trigger`, `state`, `target` (selector or ref), `intro`, `colors={{ primary, secondary }}`, `stroke`, `speed`, `currentColor`, `loading`, `motion`, `onReady`/`onComplete`/`onError`, `ref` (`LordIconElement`: `play/pause/stop/seek/states`), `children` (placeholder). Default size is 32×32. Docs: give meaningful icons an `aria-label`.
**License (from /licenses and /pricing):**
- **Free:** commercial use allowed. **"Author attribution (credit needed) required."** The page describes the license as based on CC Attribution-NoDerivatives 4.0, with additions. The exact attribution wording or link format is **not stated** (unverified). Downloading new icons is limited to the account's lifetime.
- **PRO** ($8/mo annual, $16 monthly) and **Team PRO** ($39/mo annual, $59 monthly, up to 50 members): no attribution. Time-limited license. Whether already-shipped icons stay licensed after a subscription lapses is **not answered** on the pages fetched (FAQ answers not rendered), so treat it as unverified.
- **Academic:** free PRO for 2 years, non-commercial only, requires Lordicon name + logo attribution.
- **All tiers prohibit:** redistributing icons as standalone files (free or paid), icon libraries/packs as the core product, and including them in HTML templates/themes unless API terms are met. Trademark logos are not allowed (logos/app icons otherwise allowed).
- **CDN:** "Embed HTML" usage is capped at 1M CDN requests (per month for PRO). Above that, buy an extension or **self-host the Lottie JSON**. Self-hosting is the default recommendation anyway.
