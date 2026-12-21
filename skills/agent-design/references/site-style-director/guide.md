# Site Style Director

Choose, then build. Most weak sites come from picking a style first and a reason never: this skill makes the
choice explicit (brief -> shortlist -> spec -> build -> check) so the result fits the audience, stays fast and
respects reduced motion. Answer in the user's language.

## Process (every time)

1. **Read the brief before any style talk.** Collect, from the request and the codebase: audience and what they
   must do (call, buy, trust, explore), brand/tone, content type (data-heavy, portfolio, product, institutional),
   device mix, existing stack (`package.json`: React? Tailwind? GSAP or Framer Motion already present?) and any
   project rules (e.g. "no emojis", language, brand colours). Ask only what changes the answer. Load
   `references/site-style-director/brief-and-delivery.md` (one-line brief, intent table) and the matching sector in `references/site-style-director/sectors.md`.
2. **Shortlist exactly 3 directions** (when `agent-design` coordinates and the user did not ask to compare,
   score them without presenting them and continue with the winner). Each = one design style + at most one signature effect + one motion level.
   Score them with the fit matrix in `references/site-style-director/styles.md` (load it now, every time - the matrix is the method).
   Present a compact comparison: for each, 2 lines of look-and-feel, why it fits, its risk, and its cost
   (build effort + runtime weight). Recommend one and say why. If the user named a reference site/video to imitate,
   offer the `reanimate` skill for frame-by-frame motion matching (motion only - never copy logos, photos or text).
2b. **Choose the page route** for a whole page or site: two routes, A for speed and B for exploration, scored as in
   `references/site-style-director/brief-and-delivery.md` section 2. The matrix picks the look, this score picks the order and the promise.
3. **Write the direction spec** (after the user picks, or proceed with the recommendation if they asked you to
   decide): tokens (palette with contrast pairs, type scale, radius, shadow/texture), layout grid, the effect and
   where it lives, and a **motion map** - one row per section: trigger, technique, tool, duration/easing,
   reduced-motion fallback, mobile behaviour. Load `references/site-style-director/effects.md` when the spec includes any background
   effect or shader, and `references/site-style-director/scroll.md` when it includes any scroll or motion beyond simple hovers.
3b. **Fill the spec from the whole library, unprompted.** The user should not have to list effects. For every
   part of the spec, pick from the installed catalogues and name the entry you took:
   - **Sector set:** the suggested header, hero, footer and waiting state (N, H, F, P codes) from `references/site-style-director/sectors.md`.
   - **Palette:** `references/design-terms/palettes.md` (220 palettes with measured contrast, one per sector in Set C,
     and the construction-fit ones); never a pair marked ✗ for body text.
   - **Fonts:** `references/design-terms/typography-library.md` (picks by site type, pairings, Greek support
     checked: a Greek site never gets a font without Greek).
   - **Hero and intro:** `hero-and-scroll-scenes` selection table (brand-fit column) and the intro entries in
     `design-terms` catalogues V, VII and IX (#380–#385, #446–#455, #500–#513), once per visit and ≤ 1 s.
   - **Per section:** the matching `design-terms` catalogue — services sections (VIII), galleries (IV), page
     transitions (V, IX), text reveals (V, IX), buttons and micro-interactions (IX), footers (#356–#362, `footers-by-job.md`), 404 page (VIII),
     everyday patterns such as cookie banner, FAQ, search and back to top (VIII). Industry conventions: catalogue V.
   - **Rules that always apply:** the UX rules and polish rules in `design-terms`, the AI-made tells to avoid
     (#326–#343), one living hero moment, one main signature effect per page and at most two supporting.
   Present the result as one plan (what goes where and why), not as a list of questions. Ask only when two picks
   are genuinely equal for the brand, or when an asset is missing (a 3D model, brand colours, photos).
4. **Build with the lightest tool that does the job** (decision table in `references/site-style-director/scroll.md`). Reuse what the
   project already has before adding a library. Hand deep work to the specialised skills when installed
   (gsap-scrolltrigger, gsap-react, threejs-shaders, react-bits, design-taste-frontend, impeccable).
5. **Pre-flight check before calling it done** - re-read this list and verify each item in the running page
   (screenshot or browser check), not from memory:
   - [ ] `prefers-reduced-motion: reduce` -> no scroll-jacking, no parallax, no autoplay loops; content fully readable.
   - [ ] Only `transform`/`opacity` animated on scroll; no layout shift (CLS) when effects load.
   - [ ] Text over any effect meets WCAG AA contrast (4.5:1 body, 3:1 large) in light AND dark mode.
   - [ ] One hero-grade effect per viewport at most; WebGL is lazy-started, paused off-screen, capped at device pixel ratio 2 (1.5 for heavy 3D/shader scenes), and has a static fallback (image/gradient) if WebGL fails.
   - [ ] Mobile/touch: pins and horizontal scroll either work with native scroll or degrade to vertical stacks; no hijacked scrolling on small screens.
   - [ ] Pinned/scrubbed sections are still reachable by keyboard and screen reader in DOM order.
   - [ ] Motion has purpose (guides attention, explains, gives feedback) - remove any animation that does none.
   - [ ] Fonts and assets for the style are loaded and licensed; no copied third-party branding.

## Rules that change the outcome

- **Content and audience outrank trend.** A dashboard, app UI or public-service page gets clarity styles (swiss,
  minimal, material, bento) with subtle motion; expressive styles (maximalism, y2k, brutalism, cyberpunk, pop art)
  need a brand that wants attention more than efficiency.
- **One signature, everything else quiet.** One main signature effect per page, at most two supporting; one strong
  idea (a shader hero, a pinned story, a horizontal gallery) beats five medium ones.
- **Motion budget:** UI durations and stagger come from `emil-design-eng`; section reveals 400-800 ms; scrub only for
  storytelling sections. Ease-out for entrances, ease-in-out for state changes.
- **Never block content behind animation.** Everything visible and usable without JS and with reduced motion.

## Reference files - load on the trigger stated

- `references/site-style-director/styles.md` - **load at step 2, always**: fit matrix and the catalogue of ~40 styles (signature traits, best/worst fits, pairings, build notes).
- `references/site-style-director/effects.md` - **load when an effect/shader/background is in the spec**: glass, smoke, silk, bands, rings, grid shader, pixel beam, linear gradients, aurora - technique, cost, fallback, a minimal WebGL pattern.
- `references/site-style-director/scroll.md` - **load when the spec has scroll or motion**: tool decision table and verified recipes (reveal, headline reveal, pin + scrub, parallax, horizontal scroll, scroll progress, scroll-linked, Lenis smooth scroll, CSS scroll-driven, Framer Motion), plus reduced-motion and mobile handling.

- `references/site-style-director/sectors.md` - **load at step 1 for any page or site**: 20 sector briefs (route, evidence, what to avoid, KPI, palette, suggested set and every P/N/H/F code for that sector), with five full page examples. Read only the sector(s) concerned.
- `references/site-style-director/brief-and-delivery.md` - **load at steps 1, 2b and 5**: one-line brief, intent table, A/B route score, content first, breakpoints to test, component checks, diagnosis table, event names, delivery check, ready-made request.

If you notice you handled a step without loading its reference file, stop and load it before continuing.
