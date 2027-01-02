---
name: agent-design
description: "One coordinator and library for web design work: websites, landing pages, redesigns, dashboards, sections, components, motion and design reviews. Reads the business, audience and brand first, finds an original idea, checks it against earlier designs, scores several directions, builds the strongest in the project's own stack, then inspects the rendered page for AI-looking design and quality. Includes 100 page layouts, 320+ colour palettes, 44 fonts with Greek check, heroes, navigation and footers by sector, scroll scenes, backgrounds, motion effects, e-shop scenes, 300 ideas by trade, film techniques, UI styles and UX laws, each with rules and values, plus 186 bundled companion skills (GSAP, Three.js, shadcn, Google Stitch, brand, motion graphics). Use when building, redesigning, restyling or reviewing any web page or UI, when choosing a style, palette, font, hero, layout or animation, or when a site looks generic or AI-made. Greek: σχεδιασμός ιστοσελίδας, ανασχεδιασμός, παλέτα, animation, έλεγχος design."
license: "MIT; skills in companions/ keep their own licences, see THIRD-PARTY-NOTICES.md"
metadata:
  author: mylo-2001
  version: "1.58.1"
---

# Agent Design

One skill for the whole web design job. This file decides what the job needs, in what order, and whether the result is
ready. The modules under `references/` hold the rules, values and recipes. Work in the user's language. Do not ask the
user to choose tokens, plugins or effects that the project itself can settle.

## How to read this skill

- **Paths** are relative to the folder of this file.
- **Open only what the step needs**, two or three files at a time. Never load a whole module folder.
- **A name in backticks that is in the module table below** (for example `design-terms`) means that module: open its
  `guide.md`. **Any other skill name** (for example `gsap-scrolltrigger`, `impeccable`) is a companion: open
  `companions/<name>/SKILL.md`. If that folder does not exist, use the skill if it is installed, otherwise continue.
- `references/design-tree.md` lists every module and companion by step of the work. Read `references/companions.md`
  before opening the first companion.
- `references/design-terms/guide.md` is about 100 KB. Search it by number or word (`**68.`, `focus ring`) and read
  that part.
- **app UI** in a rule means dashboards, admin panels and business software, as opposed to public pages.
- Several libraries are written in Greek. Use them normally and answer in the user's language.

## Modules

| Module | Open its `references/<module>/guide.md` when |
|---|---|
| `brand-colours-and-logo` | a site needs its three colours (60/30/10), a set of colours must be judged or repaired, colours must come from a logo, or a business has no logo. Tool: `scripts/brand/brand.py` |
| `client-site` | a real business gives a wish and its photos, or an existing site is redone: sorts real from generated photos, lists what the present site has so nothing is lost, checks the finished pages. Tools: `scripts/client-site/` |
| `cookie-consent` | the site loads statistics, maps, videos, chat or adverts, or the user asks for a cookie banner. Copy `references/cookie-consent/consent.js` and `consent.css` |
| `creative-engine` | a new page or site needs its own idea, several directions must really differ, a motion should be invented, or a design may repeat an earlier one; before delivery. Script with memory: `scripts/creative-engine/engine.py` |
| `site-style-director` | choosing the visual direction, style and motion level; briefs for 20 sectors |
| `design-terms` | any craft rule, palette, font, navigation, footer, loading state, animated charts, creative effects, AI and UI motion, animated hero, testimonials, portfolio, "how it works" section, button, transition, UI style recipe, or a scene idea by trade |
| `hero-and-scroll-scenes` | building a hero, page intro or pinned scroll scene |
| `product-stages` | a shop, product or campaign page needs a first screen that sells: looks, flavours, colours, sets, build your own; or a whole small boutique shop (`editorial-boutique-shop.md`) |
| `scroll-effects` | adding one scroll effect, CSS first |
| `web-backgrounds` | the page needs a background texture, pattern or shader |
| `vanta` | a ready animated WebGL background fits a public page |
| `react-three-fiber` | a 3D object or scene inside a React page |
| `motion-effects-catalog` | picking a named motion effect and its values |
| `ui-animation-principles` | deciding timing, easing and weight of UI motion |
| `animation-styles` | a drawn look is wanted: clay, anime, pixel, comic, low-poly; or a short film: exploding product, drone, self-building house, light painting |
| `signature-web-experiences` | an immersive or award-level showpiece is on the table |
| `ux-laws` | justifying or auditing sizes, choices, response times and grouping |
| `erp-design` | building or reviewing business software: ERP, back office, admin panels, internal tools (tokens, component set, page anatomy, tables as cards on phones) |
| `film-techniques` | a page or video needs a camera move, cut, focus or film look, or a shot must be described in words |
| `code-motion` | making a looping or short motion graphic with code, without a video framework |
| `animated-icons` | choosing or wiring animated icons, with licence checks |
| `react-bits` | choosing a ready animated React component |
| `animejs` | an existing anime.js project, or a light JS animation engine fits better than GSAP |
| `theatre-js` | a long hand-tuned sequence should be edited visually and saved as JSON |
| `rive-web` | a Rive .riv file goes on a web page |
| `babylonjs` | a full 3D engine is needed: configurator, game, physics, heavy 3D app |
| `ogl` | one WebGL shader effect or a small 3D scene where three.js is too heavy |
| `aceternity-ui` | a ready animated React section from Aceternity UI (check its licence) |
| `magic-ui` | a ready animated React component from Magic UI |
| `tailwind-design` | building with Tailwind CSS |
| `bulletproof-react` | structuring a React app |
| `design-sources` | looking for components, shaders, templates or theme tools to use |

`references/core/` belongs to this file and is listed under Libraries.

## The standing brief

- Judge the business model, audience, brand position, conversion goal, visual identity, technical limits and user
  journey before any design decision.
- Put originality, usability, visual hierarchy, commercial effect, accessibility and performance first.
- Never fall back on repetitive AI-looking layouts: the defaults named in `design-terms` #326–#343 (cream
  background, one italic headline word, numbered 01/02/03 section labels, pills above the headline, three icon cards
  in a row, sparkle icons, made-up stats, everything fading on scroll). When a first result shows another default,
  name it and replace it.
- **Professional by default, for everything:** pages, sections, banners, motion, words and demos. Serious means real photography or
  precise drawing, a clear grid, few colours with a job, calm motion that explains something, plain button words. Cartoon objects,
  wobble, bounce, jokes in headlines, tilted cards and toy metaphors only when the brand itself is playful (children, games, sweets)
  or the user asks. Professional is not pale or generic: the character comes from the business, its material and its proof.
  Model: `references/design-terms/demos/company-sections-eight.html`.
- **Professional is not still.** A complete site that only has hover effects reads as a template. Give it one scene that
  belongs to this business and carries the scroll (drawn by code or filmed, never a stock pattern), then three to five
  ready pieces of the library that answer real questions, a transition between pages and an ending. Look the pieces up
  before writing new sections, and say in the report which ones were used. Model: `media/source/showcase/31-pell-arden.html`
  in the repository (a building year drawn by code from week and hour).
- **The substitute is a default too.** Measured on ten requests (January 2027): told to avoid cream, this skill gave nine
  of ten businesses a washed-out grey-green ground (every channel between 220 and 246) and half of them Bahnschrift.
  So before writing CSS, choose the three colours with `brand-colours-and-logo` and name the ground colour and the headline face with a reason found in this business: its material,
  room, hour, package or sign. At least one large surface of the first screen carries a real colour (not near-white, not
  near-black) unless the brand asks for white. Near-white grey, mint or blue as the page ground needs the same
  justification as cream. Without web fonts choose among the faces really installed on Windows, Mac and phones by character
  (wide, slab, old style, typewriter, rounded), or draw the headline as SVG; a condensed DIN face is not the answer to all.
- Keep approved design systems and the existing technical architecture.
- Weigh several creative directions, select the strongest suitable one, and build it.
- Run the Anti-AI Design Inspector (R11) and the Quality Assurance Director (R12) before delivery; find weaknesses,
  correct them, retest.
- Never claim that something works or was tested without having verified it.

## Without being asked

Inside the scope of the request, decide and do all of this:

- Palette, fonts that cover the site's languages, spacing, hero, sections, footer, small motion and real copy, picked
  from the modules and the brand.
- Phone, tablet and desktop; hover, focus, pressed, disabled, loading, empty, error and success; keyboard; reduced motion.
- Image weight, layout stability and contrast. On public pages also titles, descriptions, link preview and structured data.
- Look at the rendered page, improve the weakest part, look again. Do this before showing it, not after a complaint.

Ask only when the answer changes the result and cannot be found or safely assumed: missing real facts, a brand choice
between equals, or an action that needs permission. A small request is completed fully but stays small; ideas outside
it are offered in one line, not built.

## What wins when rules differ

1. The user's explicit request and the project's own instructions and locked decisions.
2. Approved content, the visitor's task, accessibility, the real stack.
3. Brand tokens and the design system already in place.
4. The owner of a subject: motion timing and easing `emil-design-eng`;
   contrast, palettes and fonts `design-terms`; style choice `site-style-director`.
5. The catalogues. They are starting points, never a reason to replace what is approved.

If companions disagree, pick one taste skill for the project and keep it. One library per
job: one scroll engine, one animation library, one icon set, one component library.

## Process

1. **Classify:** concept, audit, one component, full build or release check. A narrow request stays narrow: changing one
   hover does not open a redesign. Look at the pages, repo, brand assets, languages and devices that exist. A real business with
   its own photos or a present site: open `references/client-site/guide.md` first and follow its order.
2. **State the case:** visitor, task, obstacle, evidence, main action, measure of success, what happens on failure.
   Separate fact, assumption and sample. Never invent clients, prices, reviews, approvals or results. For a full page or
   site keep the decision record in `references/core/sync.md`; for a small change a few lines are enough.
3. **Choose the roles** from the table below and read only those sections of `references/core/roles.md`. Each role names the
   modules and companions that do the work.
4. **Run R11 once before designing**, on the idea itself.
5. **Decide the direction (R02):** at least two compositions that differ in their first step, scored as in
   `references/site-style-director/brief-and-delivery.md` section 2. Build the winner and give one short reason. Show
   options side by side only when the user asked to compare or choose. For a new page or site open
   `references/creative-engine/guide.md` first: five facts, an idea, then `python -X utf8 scripts/creative-engine/engine.py propose`
   and `check` on the chosen plan. A plan that ends in REPEAT gets another structure, not another palette.
6. **Pick the parts:** sector first (`references/site-style-director/sectors.md` for the set, evidence and KPI, then
   `references/core/sector-dna.md` for the composition), then one layout per route, the sections that answer a real question,
   and few motions. Content before effects. No loader (P000) unless a real wait exists, no 3D without a reason.
7. **Build in the project's stack** with real states, routes, mobile, keyboard, reduced motion and media fallbacks. Load
   `references/core/operations.md` when the work touches CMS content, languages, payments, bookings, forms, uploads,
   analytics or a release.
8. **Inspect and retest:** R11 on the rendered page, then R12, and for a new site the verdict in
   `references/creative-engine/judge.md`. Fix what they find and run the affected checks again.
9. **Report:** what was delivered, the main decision, what was tested and how, assumptions, what is still open. Mark
   anything not run as UNTESTED.

Real payments, publishing, messages to outside people, DNS and destructive changes need the user's explicit permission;
being asked to build a page does not give it.

| Job | Roles |
|---|---|
| Full site | R11 → R02 → R01, R03, R04, R05, R08 → R06, R07 only if they add value → R09, R10 → R11, R12 |
| Audit | R11, R04, R10, R12 |
| E-shop | R02, R04, R08, R09, operations (commerce) → R11, R12 |
| Colour or type | R05 → R11, R12 |
| Motion or 3D | R06 or R07, R09, R10 → R12 |
| One component | R04 or R06, then R12 on that component |

## Libraries

| Need | Open |
|---|---|
| Codes N, H, F, P (Web Design Atlas 400) | `references/site-style-director/sectors.md` says which file holds each letter |
| L001–L100 page layouts | `references/core/layouts.md` when choosing the structure of a route |
| SC TX HV BT PT BG IR CU TD MI motion | `references/core/motion.md` when a part needs motion |
| AB SV PC PD PR TS CT GA PF FQ BL CK DB BK sections | `references/core/sections.md` when writing a section |
| C001–C120 palettes | `references/core/palettes.md` when the brand has no palette |
| Composition per sector | `references/core/sector-dna.md` after the sector is known |
| Worked examples, acceptance tests | `references/core/examples.md` when unsure how far to go |
| Version, official docs | `references/core/sources.md` before relying on an API |

To read single entries without opening a whole file (Python 3, run from this folder):

```
python -X utf8 scripts/lookup.py L032 SV012 C025
python -X utf8 scripts/lookup.py --sector 05
python -X utf8 scripts/lookup.py --find ραντεβού
```

Motion and section codes are combinations of a subject and a way of doing it, not 1,950 separate techniques and not
ready components. Take the idea; the recipe and values come from the module. Never show codes to visitors,
and never invent a code that the lookup does not return.

## One coordinator

Do not start this process again from inside a module or companion, and do not run a second orchestrator (`awwwards`,
`motionsites-web-builder`) next to it: for an award-tier page use them as a source of scenes. If another skill is already
running the task, return only the part that was asked for. The roles are work to do in this session, not agents to launch.

## Before delivery

- [ ] R11 ran on the rendered result, not on the plan, and its findings were fixed or named.
- [ ] R12 ran on a real build: main route by touch size and by keyboard, the listed widths, failure states.
- [ ] WebGL or canvas pages: the renderer string was read (`WEBGL_debug_renderer_info`) and the test ran on the real GPU.
      Headless Chromium uses SwiftShader unless asked; on Windows launch it with `--use-angle=d3d11 --enable-gpu`. Run
      SwiftShader apart as the low-end check. Every fps figure names its renderer.
- [ ] New site: `engine.py check` ran with a screenshot and is not REPEAT; the design was added to the memory, and what the
      user liked or rejected was kept with `learn`.
- [ ] Redesign: `site-check.mjs compare` lost nothing without a reason. Every new page: `site-check.mjs audit` has no MUST FIX.
- [ ] Every "works" or "tested" in the report has a check from this session behind it.
- [ ] Nothing approved was replaced; one palette, one navigation system, one scroll engine.
- [ ] No invented facts; demo data is labelled.
