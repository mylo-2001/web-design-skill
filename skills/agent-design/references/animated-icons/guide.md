# Animated icons

An animated icon is a small piece of motion that has to justify its weight, its license and its motion.
Pick the lightest format that does the job, confirm the license for **that pack and tier**, and make it quiet for people who asked for less motion.
Per-source facts (commands, props, triggers, license quotes) are in `references/animated-icons/sources.md`. Read it before writing integration code. Sites were checked on 2026-12-07; re-check license pages before shipping.

## The five sources at a glance
| Source | Format | Runtime | Triggers | License | Credit? |
|---|---|---|---|---|---|
| lucide-animated | React `.tsx` (Motion), 469 icons, Lucide stroke style | React 18 + `motion` | hover; ref `startAnimation/stopAnimation` | MIT | no |
| useanimations | Lottie JSON + static SVG, 300 micro-animations | `react-useanimations` (8 kB gz) or lottie-web | loop, click-toggle/replay, hover, hover-loop/replay | MIT | appreciated, not required |
| lordicon | Lottie JSON (+ GIF/MP4/SVG/PNG/WebP...), 49k+ (9.8k free) | `<lord-icon>` (`@lordicon/element`) / `@lordicon/react` | hover, click, loop, loop-on-hover, in, morph, boomerang, follow, sequence | Free: commercial OK, **credit required**; PRO: no credit | free: **yes** |
| allsvgicons | Plain SVG with SMIL/CSS animation; animated set = 1,711 (SVG Spinners, Line MD, Meteocons) | none | autoplay (built in); your CSS/JS for more | per pack (animated packs MIT; two site packs CC BY-NC) | per pack |
| flaticon | GIF / MP4 / Lottie JSON / AE (per snippets) | `<img>`/`<video>`/Lottie player | baked in (GIF/MP4) | free with attribution; Premium without (**unverified**, 403) | free: **yes** |

## Decision guide
- **Tiny UI icon in a button/nav (menu, arrow, check, copy):** use inline SVG with a CSS transition, or an allsvgicons Line MD SVG. Don't load a Lottie player for a 16–24 px glyph.
- **React app with Lucide/shadcn already:** lucide-animated (same geometry and stroke as Lucide, MIT, hover by default). For two-state toggles (play/pause, menu/close, checkbox), use useanimations (`click-toggle` with `active`).
- **Static site, vanilla JS, no build:** lordicon `<lord-icon>` (one script tag, declarative triggers, built-in reduced motion and lazy loading), or allsvgicons SMIL/CSS SVG (zero JS). useanimations works through lottie-web, but you then handle reduced motion and triggers yourself.
- **Hover micro-interactions:** lucide-animated (React), lordicon `trigger="hover"`/`morph`/`boomerang`, useanimations `hover`/`hover-replay`.
- **Looping illustration or empty state:** a lordicon Wired icon with `trigger="loop"` or `in`, a useanimations `loop`, or a Meteocons SVG. Use it once per view, not in lists.
- **Loaders/spinners:** SVG Spinners (allsvgicons, MIT, SMIL, no JS).
- **Strict licensing (client work, no credit line, templates you resell):** MIT sources only: lucide-animated, useanimations, allsvgicons MIT packs. Avoid Lordicon free (credit required; all tiers forbid inclusion in HTML templates/themes without API terms) and Flaticon free (credit required). Never use CC BY-NC packs commercially.
- **Need video/social output (GIF/MP4):** Lordicon export or Flaticon. These are for slides and email, not UI.

## Integration rules
1. **Reduced motion = static frame.** Lordicon and react-useanimations handle it by default (never add `motion="always"` to decorative icons). lucide-animated, plain lottie-web and SMIL/CSS SVG **do not**. Gate them with `matchMedia('(prefers-reduced-motion: reduce)')` / `useReducedMotion()` and show the first or final frame.
2. **Decorative icon = `aria-hidden="true"`, and the label goes on the control** (`<button aria-label="...">`). Toggles expose state via `aria-pressed`/`aria-expanded` (lordicon `trigger="follow"` reads `aria-pressed` for you). Hover animations must also fire on `:focus-visible` (lordicon `hover` and useanimations `render` do this).
3. **Lazy-load players.** Lordicon: `loading="lazy"` or `"interaction"`, with a static SVG child as placeholder. lottie-web: inject on first view or interaction with IntersectionObserver. Never block first paint on a player. With many Lordicon players, `destroy()` the ones that leave the viewport.
4. **Reserve size** (width/height in CSS) so swapping placeholder for player causes no layout shift.
5. **Match the site's icon set:** same stroke width, cap/join, corner style and size grid. Colour via `currentColor` (useanimations `strokeColor` default, Lordicon `current-color`, Lucide SVG stroke), not hard-coded hex.
6. **Max two icon families on a site** (the static set + one animated family that matches it). Three or more reads as a collage.
7. **Weight budget:** a CSS/SMIL SVG is a few hundred bytes. useanimations is 8 kB player + ~2 kB per icon. lottie-web and Motion are much larger (sizes not stated by these sites, so measure with the network panel). Don't pay for a player to animate one icon.
8. **Self-host assets.** Download the Lottie JSON or SVG into the repo. Lordicon CDN embeds are capped at 1M requests. Pin exact versions of any CDN script and add SRI, or vendor the file.
9. **Motion restraint:** play on intent (hover, click, entering view once), loops only for status/empty states, UI feedback timing from `emil-design-eng` (under 300 ms; set it with the `speed` prop), and nothing animating in the reading path.
10. **Record the license with the asset:** source URL, pack/tier, license, and attribution text (e.g. a comment in the HTML or a `CREDITS` file). For Lordicon free and Flaticon free, put the visible credit where their terms require it (exact format unverified, so check the icon page).

## Vanilla HTML (no build)
```html
<!-- Lordicon: pin an exact version + SRI, or vendor the file -->
<script type="module" src="https://cdn.jsdelivr.net/npm/@lordicon/element@3"></script>
<style>
  .icon-btn lord-icon, .icon-btn lord-icon:not(:defined) > * { width: 28px; height: 28px; display: block; }
  .spin { animation: spin 1s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .spin { animation: none; } }
</style>

<button class="icon-btn" type="button" aria-label="Call us">
  <!-- self-hosted Lordicon JSON; built-in reduced motion; hover also fires on focus -->
  <lord-icon src="/assets/icons/phone.json" trigger="hover" target=".icon-btn"
             current-color stroke="regular" loading="interaction" aria-hidden="true">
    <img src="/assets/icons/phone.svg" alt="" width="28" height="28">
  </lord-icon>
</button>

<!-- Zero-JS loader: a CSS-animated SVG (or an allsvgicons SVG Spinners file) -->
<svg class="spin" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
  <path d="M12 3a9 9 0 1 0 9 9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
</svg>

<script>
  // SMIL icons ignore CSS media queries: pause inline SMIL SVGs for reduced motion
  if (matchMedia('(prefers-reduced-motion: reduce)').matches)
    document.querySelectorAll('svg[data-smil]').forEach(s => s.pauseAnimations());
</script>
```

## React
```tsx
import { useRef } from "react";
import { useReducedMotion } from "motion/react";
import UseAnimations from "react-useanimations";
import menu from "react-useanimations/lib/menu";          // check the id exists in useanimations icons.json
import { LordIcon } from "@lordicon/react";
import { ArrowRightIcon, type ArrowRightIconHandle } from "@/components/icons/arrow-right"; // shadcn add from lucide-animated

export function NavToggle({ open, onToggle }: { open: boolean; onToggle: () => void }) {
  return (
    <UseAnimations animation={menu} size={28} active={open} strokeColor="currentColor"
      render={(eventProps, animationProps) => (
        <button type="button" aria-label="Menu" aria-expanded={open} {...eventProps} onClick={onToggle}>
          <span {...animationProps} />
        </button>
      )} />
  );
}

export function CtaLink() {
  const reduce = useReducedMotion();                      // lucide-animated has no built-in reduced-motion check
  const icon = useRef<ArrowRightIconHandle>(null);        // passing a ref = controlled mode
  return (
    <a href="/contact" onMouseEnter={() => !reduce && icon.current?.startAnimation()}
       onMouseLeave={() => icon.current?.stopAnimation()}
       onFocus={() => !reduce && icon.current?.startAnimation()} onBlur={() => icon.current?.stopAnimation()}>
      Contact <ArrowRightIcon ref={icon} size={20} aria-hidden="true" />
    </a>
  );
}

export const EmptyState = () => (
  <LordIcon src="/icons/search.json" trigger="in" loading="lazy" currentColor
    style={{ width: 96, height: 96 }} aria-hidden="true" />
);
```
Check the exact `render` signature and the `menu` id against `useanimations.com/documentation.md` before shipping. The docs describe `eventProps`/`animationProps` but the call signature was not quoted.

## Fitting a no-build static site (HTML/CSS/vanilla JS + GSAP, Font Awesome, dark theme, accent green)
- **Default: no new family.** Animate the existing Font Awesome glyphs with CSS transitions or GSAP (e.g. a small `x`/`rotate` on hover), already gated by the site's reduced-motion handling. This adds 0 kB and keeps one icon family.
- **If you add one animated family, choose Lordicon *System* (Outline) or self-hosted Line MD SVGs.** Their stroke style sits closest to Font Awesome's solid/regular weight. Avoid Wired/Gradient next to FA, because the styles clash.
- **Lordicon on this stack:** one module script (pinned + SRI, or vendored), self-hosted JSON under `assets/icons/`, `current-color` so the icon inherits the green accent (or `colors="primary:#25C065"` for a fixed accent), and `loading="interaction"` with a static SVG fallback child. Free tier means a visible Lordicon credit in the footer or credits page. If the client won't accept that, use MIT sources.
- **Don't let GSAP and the icon fight:** let the icon own its own motion. Don't tween the `<lord-icon>`'s transform during its play. Animate a wrapper instead.
- **Bilingual pages (Greek/English):** put the `aria-label` on the control in each language version. Icons stay `aria-hidden`.
- **CSP:** if the site sets one, allow the CDN host in `script-src` (or vendor the file). Self-hosted JSON needs no extra `connect-src`.
- Test: desktop and mobile (no hover on touch, so the icon must still make sense static), keyboard focus, `prefers-reduced-motion: reduce` in DevTools, Lighthouse CLS/TBT before and after.

## Unverified (do not state as fact)
- Flaticon: everything (403 to fetch). Formats, free vs Premium split, price, attribution format and redistribution terms all come from search snippets only.
- Lordicon: exact attribution wording/placement for free users, the status of already-shipped icons after a PRO lapse, and the element/player bundle size.
- lucide-animated: `motion` bundle cost. The homepage shows `import { Activity }`, but the installed registry file exports `ActivityIcon`, so trust the file.
- allsvgicons: animation mechanism of packs outside the animated collection.

## Related skills
`animate` / `emil-design-eng` (motion taste and timing) · `gsap-core` / `gsap-performance` · `frontend-a11y` (labels, focus, reduced motion) · `web-quality-skills:performance` (measuring player weight) · `appsec-mastery` (SRI, CSP for CDN scripts).
