# Design sources

A source written down without being opened is a liability: an unreachable or dead source returns *something* —
an empty page, a login wall, a parked domain — and an empty result reads as "nothing matched", which is a
finding rather than a failure. So every entry here was fetched and identified before it was written down, and
every entry carries the one thing that matters six months from now: **how to re-check it**.

**At last check (2026-12-17), all ten entries returned HTTP 200 with the identity described below.** That is a statement about
a moment, not a property of the web. Before any of these goes into client work, re-check it —
`references/design-sources/verification.md` has the one-line command and the protocol for adding or retiring an entry.

## What to take, and what never to take

These are *sources*, not a design system. The rule for all of them:

1. **Take structure and behaviour. Leave the visual style.** Layout, interaction logic, easing, state handling,
   accessibility wiring — those are the transferable parts. Colours, fonts, radii and spacing come from the
   project's own tokens, every time. A page assembled from five libraries' default styling looks assembled from
   five libraries.
2. **Read the licence before the code.** Copy-paste libraries vary from MIT to source-available to paid. The
   licence is per source and it changes; it is part of the re-check, not a one-time question.
3. **You own what you paste.** Copy-paste (shadcn-style) means the code is now yours to maintain, with no upgrade
   path. That is usually the right trade for UI — but budget for it, and read what you paste rather than treating
   it as a dependency you can ignore.
4. **A prompt is not a deliverable.** Sources that hand you an AI prompt give you a *starting point* that will be
   generic and unverified. Treat its output as a first draft to be rewritten against the project's tokens,
   content and accessibility floor.

## The registry

| Need | Source | What it actually gives you |
|---|---|---|
| Scroll-driven, cinematic React sections | **snapblocks.site** | a library of scroll-driven React components; copy the code, download the project, or take a prompt that rebuilds it |
| A moving background that is not a gradient image | **scrollshaders.com** | seamless-loop WebGL shaders and shader components — mesh, grain, dither, liquid metal, glass — as React or HTML, or as an MP4 |
| Animated general-purpose React components | **animata.design** | copy-paste React animations built with Tailwind, MIT-licensed and theme-aware |
| Audio UI — players, meters, knobs, waveforms | **audiocn.dev** | audio components for React and shadcn/ui, built as accessible UI you own |
| A whole scroll-driven site, fast | **scrolltide.co** | scroll-driven website templates plus the AI prompts that produce them |
| A shadcn/ui theme that is not the default | **tweakcn.com** | an interactive theme editor and generator for shadcn/ui and Tailwind v4 — export the token set, do not ship the preset |
| A design-system reference to hand a coding agent | **getdesign.md** | `DESIGN.md` analyses of real sites' design systems, to drop into a project as the agent's design reference |
| Design-engineering craft, read rather than copied | **interfaces.dev** | a design-engineering magazine on animation, typography, layout and colour — the "why", which the component libraries do not carry |
| Visual feedback on what an agent built | **agentation.com** | a visual feedback tool for agents |
| An open workspace for prototypes, pages, slides | **open-design.ai** | an open-source design workspace for building prototypes, landing pages, dashboards and slides with your own coding agent |

## How to pick between them

- **Need a section (hero, pricing, feature) →** start with the project's existing components, then
  `21st.dev` through the `21st` tools (searchable, with thumbnails and usage counts, so you can compare before
  fetching), then **snapblocks** for anything scroll-driven, then **animata** for general animated components.
- **Need a background →** decide first whether it must move at all (`signature-web-experiences` →
  `references/signature-web-experiences/surface-and-generative.md` §Liquid gradient; a static export usually wins). If it must,
  **scrollshaders** is the shortest path to a real shader, and you swap its colour ramp for the brand palette.
- **Need a theme →** **tweakcn** to generate the token set, then put the tokens in the project's own token file.
  Never let a generator's preset become the design system.
- **Need the reasoning, not the artefact →** **interfaces.dev**, plus the installed craft skills
  (`emil-design-eng`, `ui-animation-principles`, `high-end-visual-design`, `refero-design`).
- **Need to give an agent design context →** **getdesign.md** for a `DESIGN.md` to adapt — adapt it, because a
  design system lifted from another brand is that brand's, not the project's.

## Galleries: for looking, not for copying

Looked through on 2026-12-17; designspells.com, refero.design, sceneai.art, land-book.com, recent.design, landdding.com and horizonx.so checked 2026-12-21. They show what is possible; they do not give anything to paste.

| Source | What it shows | Limits found on the site |
|---|---|---|
| **motionsites.ai** | hundreds of animated web page designs with previews | many prompts are paid; its terms forbid republishing prompts or source and bulk automated access |
| **prompt-motion.com** | motion graphics made with prompts | its robots file allows search and reference, not AI training; each prompt belongs to its author |
| **eyecannndy.com** | film and music video techniques by name | the clips belong to their makers: never use the footage |
| **reactbits.dev** | animated React components | MIT + Commons Clause, see `react-bits` |
| **designspells.com** | about 360 short clips of small UI details (micro-interactions, easter eggs, seasonal touches) from real apps, tagged; free, no login; `llms.txt` and a sitemap list every clip | no terms page, only privacy; the clips are the apps' own footage: take the idea, never the clip; credit and link a spell when citing it; plain `curl` gets a bot check (HTTP 429) while a browser loads; checked 2026-12-21 |
| **refero.design** | 145,000+ real web and iOS product screens and 12,000+ flows, tagged by page type, pattern and element; Styles pages with DESIGN.md downloads; an MCP for agents (skill: `refero-design`) | free tier shows a small share; Pro is paid and includes the MCP; terms forbid scraping, datasets and model training, allow normal design and client work; checked 2026-12-21 |
| **sceneai.art** | 220+ landing pages and hero sections and 80+ animated backgrounds as looping preview videos, mostly scroll-scrubbed AI product films (exploded products, camera fly-ins); each item sells an AI prompt | $49/month or $199 lifetime, no free tier on the pricing page; licence forbids reselling prompts, competing libraries and AI training, terms forbid scraping; robots `ai-train=no, use=reference`: look at previews only, never copy a prompt; checked 2026-12-21 |
| **land-book.com** | curated real websites by page type (landing, pricing, career, product…), plus Sections, Mobile, Motion (screen recordings), OG images and headlines; updated daily, 100,000+ entries | free Basic is limited, Pro from $6/month (downloads, full Motion); Cloudflare blocks scripts on terms and pro pages: open it in a normal browser, do not automate; terms (search excerpt) forbid AI training and commercial reuse without consent; checked 2026-12-21 |
| **recent.design** | daily feed of design work from X, Instagram and the web, with Motion, Launch Videos, website recordings, app icons and screenshots; successor to Godly | free, sponsors only; no terms page, each item links to its author: credit and link the author, never reuse the clip; robots `ai-train=no, use=reference`, ClaudeBot disallowed; checked 2026-12-21 |
| **landdding.com** | 2.8k community-upvoted website designs (mostly SaaS and AI landing pages, studios) from Webflow, Framer, WordPress, Wix and Squarespace; static screenshots, no motion | free is limited, PRO $4/month; terms (2023, unfinished) allow personal, non-commercial use only; open the live site to see motion; checked 2026-12-21 |
| **60fps.design** | about 2,200 short recordings of real iOS app interactions from some 500 apps, by element and gesture; the first place to look for how an app part moves (#1045–#1056) | free part and PRO; a separate paid MCP; its terms forbid training models with it; the clips are the apps' own work |
| **stageshow, Drawesome, Liveline, Agentation** (benji.org) | tools by one author: drawn product UI, hand-drawn lines, live line charts, notes on a page for an agent | the first is here as a companion; check each licence |
| **horizonx.so** | 354 tunable animated components (carousels, switches, loaders, 3D, pointer and scroll effects) with live editor and HTML/React/Svelte/Figma/MCP export; origin of Glass Exit, Reel Flux, Fold, Axle Bloom, Spiral Flux and Glyph Rocker | paid membership for commercial use ($24.99/month up); free use is personal only; terms forbid redistributing component code, scraping and any AI training: take the idea, write our own code; checked 2026-12-21 |

Our own versions, in our own words and code: `product-stages`, `film-techniques`, `code-motion`,
`references/design-terms/effects-catalogue-xvi.md`, `references/design-terms/scene-library.md`.

## References — read when ...

- `references/design-sources/video-and-3d-tools.md` — **read when** choosing a tool for video, AI video models, drawing, 3D models, scans or game physics: 61 rows, with licence and limits (two may not be used in the EU). `references/design-sources/verification.md` — **read when** adding a source, re-checking one before it enters a project, or when a source behaves oddly (empty results, a login wall, a redirect). Holds the check command, what was checked for each entry, and the rule for retiring a dead source.
- `references/design-sources/libraries.md` — **read when** you need a code library rather than a site — 3D Gaussian-splat scans that dissolve (Spark), shader effects over live HTML (Canvas UI), text that wraps around anything (Pretext), holographic CSS cards (pokemon-cards-css), grainy moving gradients (ShaderGradient), liquid metal logos and liquid glass (tested code and limits of all three: `references/design-sources/glass-metal-gradient.md`), an animation engine (anime.js), big charts (Apache ECharts), chat and agent parts (KokonutUI), app widgets (Watermelon UI), maps (mapcn), node editors (React Flow), data grids, boards and Gantt (ReUI, Kibo UI), dashboard charts (EvilCharts, Tremor), motion parts (Motion-Primitives, SmoothUI), landing sections (Tailark), form parts (coss ui, formerly Origin UI), small app details (designspells.com, in the galleries above), recordings of real sites (details.so, MaxiBestOf), or when a **paid** library such as Annnimate has the effect the user wants — and before adopting any of them: licences differ (MIT, MIT + Commons Clause, GPL-3.0).
- `references/design-sources/creative-libraries.md` — **read when** you want a creative effect from a library: live-HTML canvas effects with tested code (Canvas UI), a hand-drawn shadcn look (Looseleaf), generative CSS patterns (css-doodle), handwriting that writes itself (Tegaki), animated ASCII (ascii.rest), paint-like colour mixing (Spectral.js), procedural shader studies (GLSL Studies), volumetric clouds (Cloud Lab), city map posters (maptoposter), isometric line figures (Hairline) or 16/20 px icons (Hairline Icons). Holds measured cost, licence in plain words, reduced motion and traps, and which npm names belong to someone else.
- `references/design-sources/harvesting.md` — **read when** collecting effects or patterns from a gallery or studio site whose listing is JS-rendered, partly paid, or whose motion a summarising fetch cannot see: `llms.txt` → sitemaps → embedded JSON → raw HTML/CSS/JS → preview-video frames, and how to mark SEEN vs INFERRED.

## Related skills

`21st:21st-ui` and the `21st` search tools (the searchable catalogue, with previews) · `react-bits` ·
`shadcn` · `refero-design` + `awwwards` + `high-end-visual-design` (visual reference and judgement) ·
`motion-effects-catalog` (the effects themselves, with recipes) · `signature-web-experiences` (scene-level
concepts) · `theme-factory` + `ui-styling` (tokens) · `frontend-a11y` (the floor anything copied must clear).
