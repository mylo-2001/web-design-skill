# Web Design Skill

`agent-design` is one skill that takes a coding agent through a whole web design job: understand the business, choose a
direction, build it, then inspect the rendered page before calling it done. It connects 29 original parts and 209
open-source design skills in one tree.

**[Try it live: thirty-one websites and 101 pages of effects](https://mylo-2001.github.io/web-design-skill/)**, nothing to download.

## Start in one minute

You need [Node.js](https://nodejs.org). Run this in a terminal, then start a new session:

```
npx skills add https://github.com/mylo-2001/web-design-skill --skill agent-design -a claude-code -a codex -g
```

And ask:

> Use agent-design to build a website for my bakery.

Other agents, one project only, or without npx: [all ways to install](#install).

<p>
  <b>Works with</b><br>
  <img src="media/claude-code.svg" height="24" align="absmiddle" alt="">&nbsp;<a href="https://claude.com/product/claude-code"><b>Claude Code</b></a>
  and
  <img src="media/codex.svg" height="24" align="absmiddle" alt="">&nbsp;<a href="https://openai.com/codex/"><b>Codex</b></a>
</p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="media/demo-poster.png">
  <img src="media/demo.webp" width="100%" alt="Scrolling through a page for a desk lamp: the lamp lights the headline, a ring fills around four steps, coloured cards stack, and a pinned list switches pictures.">
</picture>

*A page for an invented lamp, built with recipes from this skill: spotlight headline, dial, stacking cards, sticky list.
[Open it live](https://mylo-2001.github.io/web-design-skill/media/source/film.html).*

## The same request, without and with the skill

Ten requests, each built once without and once with the skill. First result, nothing edited.

<table>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/museum-without.html"><img src="site/ba/museum-without.webp" width="100%" alt="Museum of keys, made without the skill"></a><br>Museum of keys, without</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/museum-with.html"><img src="site/ba/museum-with.webp" width="100%" alt="Museum of keys, made with the skill"></a><br>Museum of keys, with</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/tent-without.html"><img src="site/ba/tent-without.webp" width="100%" alt="Mountain tent, made without the skill"></a><br>Mountain tent, without</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/tent-with.html"><img src="site/ba/tent-with.webp" width="100%" alt="Mountain tent, made with the skill"></a><br>Mountain tent, with</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/pasta-without.html"><img src="site/ba/pasta-without.webp" width="100%" alt="Fresh pasta counter, made without the skill"></a><br>Fresh pasta counter, without</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/media/source/before-after/pasta-with.html"><img src="site/ba/pasta-with.webp" width="100%" alt="Fresh pasta counter, made with the skill"></a><br>Fresh pasta counter, with</td>
</tr>
</table>

| Blind score, out of 10 | Without | With |
|---|---|---|
| Fits the request | 7.7 | 8.6 |
| Looks made for this business | 5.0 | 8.6 |
| Craft: type, spacing, finish | 5.9 | 7.4 |

A second Claude model compared every pair without knowing which was which, twice with the order swapped, and chose the page
made with the skill 20 times out of 20. A model is not a client: [see all ten pairs](https://mylo-2001.github.io/web-design-skill/#before) and judge for yourself.
[Requests, scores, method, and what it showed us to fix](media/source/before-after/README.md).

## Ten effects to start with

Click a picture to open the page and play with it. Our own code, no library.

<table>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/small-hotel-ten.html#pool"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1435-poster.png"><img src="media/m-1435.webp" width="100%" alt="Headline on the pool floor"></picture></a><br>Headline on the pool floor</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/lost-things-ten.html#eyes"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1663-poster.png"><img src="media/m-1663.webp" width="100%" alt="Eyes in the letters"></picture></a><br>Eyes in the letters</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/film-days-transitions-ten.html#torn"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1598-poster.png"><img src="media/m-1598.webp" width="100%" alt="Torn paper between two pages"></picture></a><br>Torn paper between two pages</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/night-radio-ten.html#strings"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1643-poster.png"><img src="media/m-1643.webp" width="100%" alt="A headline on strings"></picture></a><br>A headline on strings</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/sailing-school-ten.html#knot"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1453-poster.png"><img src="media/m-1453.webp" width="100%" alt="A knot that ties itself"></picture></a><br>A knot that ties itself</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/kite-shop-ten.html#figure"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1409-poster.png"><img src="media/m-1409.webp" width="100%" alt="A figure of round dots"></picture></a><br>A figure of round dots</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/science-club-twelve.html#tunnel"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1680-poster.png"><img src="media/m-1680.webp" width="100%" alt="A tunnel of pictures"></picture></a><br>A tunnel of pictures</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/moving-day-ten.html#sign"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1653-poster.png"><img src="media/m-1653.webp" width="100%" alt="A signpost as a menu"></picture></a><br>A signpost as a menu</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/interactive-3d-ten.html#shoe"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1311-poster.png"><img src="media/m-1311.webp" width="100%" alt="Build a shoe in midair"></picture></a><br>Build a shoe in midair</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/lost-things-ten.html#saw"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1666-poster.png"><img src="media/m-1666.webp" width="100%" alt="A jigsaw you can solve"></picture></a><br>A jigsaw you can solve</td>
</tr>
</table>

[All 101 pages, live](https://mylo-2001.github.io/web-design-skill/#effects) · [Gallery with how each one is built](GALLERY.md) · [Seven film looks for video prompts](skills/agent-design/references/animation-styles/film-looks.md)

## 31 websites, one skill

[Explore fifteen interactive studies](https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/physical-phenomena.html) · [How to build them](skills/agent-design/references/design-terms/effects-catalogue-xliii.md)

- [Aegean Salt](https://mylo-2001.github.io/web-design-skill/media/source/showcase/21-aegean-salt.html) · Greek salt pans
- [Maison Numéro](https://mylo-2001.github.io/web-design-skill/media/source/showcase/22-maison-numero.html) · Fine fragrance
- [Atelier Thread](https://mylo-2001.github.io/web-design-skill/media/source/showcase/23-atelier-thread.html) · Knitwear studio
- [Observatory 1894](https://mylo-2001.github.io/web-design-skill/media/source/showcase/24-observatory.html) · Astronomy museum
- [Ink Reserve](https://mylo-2001.github.io/web-design-skill/media/source/showcase/25-ink-reserve.html) · Collectors’ editions
- [Paper Stories](https://mylo-2001.github.io/web-design-skill/media/source/showcase/26-paper-stories.html) · Picture theatre
- [Midnight Diner](https://mylo-2001.github.io/web-design-skill/media/source/showcase/27-midnight-diner.html) · Late-night kitchen
- [Motion Archive](https://mylo-2001.github.io/web-design-skill/media/source/showcase/28-motion-archive.html) · Animation studio
- [Dune Retreat](https://mylo-2001.github.io/web-design-skill/media/source/showcase/29-dune-retreat.html) · Desert hotel
- [Second Sight](https://mylo-2001.github.io/web-design-skill/media/source/showcase/30-second-sight.html) · Creative direction
- [Pell & Arden](https://mylo-2001.github.io/web-design-skill/media/source/showcase/31-pell-arden.html) · Builders: a year from bare ground to lit windows, with projects, weekly progress, contact and cookies

Each of these ten is built around an object from its own trade: a year of salt pans, a ticket printer, a plan with moving
shade. The pictures are AI-generated. The first twenty appear in the film below.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="media/showcase-20-grid.jpg">
  <img src="media/showcase-20.webp" width="100%" alt="Twenty different website first screens in turn: a candle shop, a developer tool, a barbershop, an AI assistant, a Greek taverna, an architecture studio, a boxing gym, a real estate map, a law firm, a Greek dental clinic, a streetwear label, a coffee roaster, a music festival, a finance app, Greek island travel, a film photographer, a cliffside hotel, an electric car, a patisserie and a tree-planting charity.">
</picture>

*Twenty invented brands, each with its own palette, type, layout and motion, from the same skill. Every page is one
HTML file built from code: no templates, no stock images, no web fonts. Four are in Greek.
[Watch the full 100-second video with the scroll into each second section](media/showcase-20.mp4).*

Open any of them: [E-shop](https://mylo-2001.github.io/web-design-skill/media/source/showcase/01-eshop.html) · [SaaS](https://mylo-2001.github.io/web-design-skill/media/source/showcase/02-saas.html) · [Barbershop](https://mylo-2001.github.io/web-design-skill/media/source/showcase/03-barbershop.html) · [AI assistant](https://mylo-2001.github.io/web-design-skill/media/source/showcase/04-ai.html) · [Taverna (Greek)](https://mylo-2001.github.io/web-design-skill/media/source/showcase/05-restaurant.html) · [Architecture](https://mylo-2001.github.io/web-design-skill/media/source/showcase/06-architecture.html) · [Boxing gym](https://mylo-2001.github.io/web-design-skill/media/source/showcase/07-gym.html) · [Real estate](https://mylo-2001.github.io/web-design-skill/media/source/showcase/08-realestate.html) · [Law firm](https://mylo-2001.github.io/web-design-skill/media/source/showcase/09-lawfirm.html) · [Dental (Greek)](https://mylo-2001.github.io/web-design-skill/media/source/showcase/10-dental.html) · [Streetwear](https://mylo-2001.github.io/web-design-skill/media/source/showcase/11-fashion.html) · [Coffee roaster](https://mylo-2001.github.io/web-design-skill/media/source/showcase/12-coffee.html) · [Music festival](https://mylo-2001.github.io/web-design-skill/media/source/showcase/13-festival.html) · [Finance app](https://mylo-2001.github.io/web-design-skill/media/source/showcase/14-fintech.html) · [Island travel (Greek)](https://mylo-2001.github.io/web-design-skill/media/source/showcase/15-travel.html) · [Photographer](https://mylo-2001.github.io/web-design-skill/media/source/showcase/16-photographer.html) · [Hotel](https://mylo-2001.github.io/web-design-skill/media/source/showcase/17-hotel.html) · [Electric car](https://mylo-2001.github.io/web-design-skill/media/source/showcase/18-ev.html) · [Patisserie](https://mylo-2001.github.io/web-design-skill/media/source/showcase/19-bakery.html) · [Non-profit](https://mylo-2001.github.io/web-design-skill/media/source/showcase/20-nonprofit.html).

## One trade, five sites

The part `creative-engine` looks for an idea in the business, proposes plans that differ in structure, and compares each
plan and first screen with earlier designs. A repeat in new colours is still a repeat, and it says so. It keeps your
corrections in a file on your computer and uses them next time. These five invented hotels were planned with it:

<table>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/five-hotels.html#film"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1445-poster.png"><img src="media/m-1445.webp" width="100%" alt="The Last Ferry: fullscreen film, camera from the ferry into one lit window"></picture></a><br>The Last Ferry: fullscreen film, camera from the ferry into one lit window</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/five-hotels.html#cover"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1446-poster.png"><img src="media/m-1446.webp" width="100%" alt="Kolumne: magazine cover, vertical index, rooms as articles that run sideways"></picture></a><br>Kolumne: magazine cover, vertical index, rooms as articles that run sideways</td>
</tr>
<tr>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/five-hotels.html#quiet"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1447-poster.png"><img src="media/m-1447.webp" width="100%" alt="Four Rooms: one sentence, then a paper screen that slides open"></picture></a><br>Four Rooms: one sentence, then a paper screen that slides open</td>
<td width="50%"><a href="https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/five-hotels.html#stack"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/m-1448-poster.png"><img src="media/m-1448.webp" width="100%" alt="Stack: a house of blocks that comes apart, round menu, windows to switch off"></picture></a><br>Stack: a house of blocks that comes apart, round menu, windows to switch off</td>
</tr>
</table>

[See all five, live](https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/five-hotels.html) · [How the engine works](skills/agent-design/references/creative-engine/guide.md)

## Install

The command from the top:

```
npx skills add https://github.com/mylo-2001/web-design-skill --skill agent-design -a claude-code -a codex -g
```

It installs the skill for **Claude Code** and **Codex**, in all your projects. Then start a new session.

| You want | Change |
|---|---|
| Only Claude Code | leave out `-a codex` |
| Only Codex | leave out `-a claude-code` |
| Only the current project | leave out `-g` |
| Cursor, Gemini CLI or GitHub Copilot | add `-a cursor`, `-a gemini-cli` or `-a github-copilot` |
| To choose from a list | leave out every `-a` |

**Update:** `npx skills update agent-design -g`<br>
**Remove:** `npx skills remove agent-design -g`

<details>
<summary>Install by hand, without npx</summary>

1. Press **Code → Download ZIP** at the top of this page and unpack it.
2. Copy the whole folder `skills/agent-design` to:
   - Claude Code: `~/.claude/skills/agent-design`
   - Codex: `~/.agents/skills/agent-design`

On Windows, `~` is `C:\Users\<your name>`.

</details>

This is for coding agents that work with files on your computer. The chat pages of ChatGPT and Claude do not read skills
installed this way.

## Use

Ask for what you need and name the skill:

> Use agent-design to redesign the homepage of my dental clinic.

> Use agent-design to review this landing page and fix what looks AI-made.

In Claude Code you can also type `/agent-design`, in Codex `$agent-design`.

## What is inside

| Module | Covers |
|---|---|
| Core | The process, 12 working roles, 100 page layouts, section and motion combinations, 120 palettes |
| `client-site` | For a real business: say what you want and give your photos. Sorts real photos from generated ones, lists everything the present site has so the new one loses nothing, and checks finished pages at several sizes. |
| `brand-colours-and-logo` | Three colours that fit the brand (60/30/10), known or newly made, with a check for clashes; and a logo drawn from facts about the business. [Try the colours](https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/three-colours-that-fit.html) |
| `cookie-consent` | A cookie banner in the style of the brand that really waits: nothing optional runs before a yes, and no is as easy as yes. Greek and English. [See eighteen](https://mylo-2001.github.io/web-design-skill/skills/agent-design/references/design-terms/demos/cookie-banners-professional.html) |
| `creative-engine` | An original idea, plans that really differ, invented motion, a verdict on the finished page, and a memory that notices repeats |
| `site-style-director` | Choosing a visual direction, with briefs for 20 sectors |
| `design-terms` | Craft rules, 248 palettes with measured contrast, 44 fonts, navigation, footers, loading states, "how it works" sections, text effects, portfolio ideas, micro-transitions, AI chat screens, UI styles, 300 scene ideas by trade |
| `hero-and-scroll-scenes` | Heroes, page intros and pinned scroll scenes |
| `product-stages` | E-shop first screens for any shop's products: four ready, 14 more described |
| `scroll-effects` | Ten scroll effects, CSS first |
| `web-backgrounds` | 21 backgrounds and the cheapest way to build each |
| `vanta` | 14 ready animated WebGL backgrounds |
| `react-three-fiber` | 3D in React: a tested starter that draws only when needed, models, keyboard access |
| `motion-effects-catalog` | 29 named motion effects with values |
| `ui-animation-principles` | Animation principles applied to UI |
| `animation-styles` | Ten drawn looks, from claymation to pixel art, and seven film looks |
| `signature-web-experiences` | Ten showpiece concepts with effort, risk and a cheaper substitute |
| `film-techniques` | Camera, focus, time, cuts and looks of film, and what each becomes on a page |
| `code-motion` | Short films and loops drawn by code, with 120 scene ideas |
| `ux-laws` | 39 UX laws and concepts with sources, rules and an audit checklist |
| `erp-design` | Web design for ERP: tokens, components, page anatomy and checks for business software |
| `animated-icons` | Choosing animated icons, with licence checks |
| `react-bits` | Catalogue of ready animated React components |
| `tailwind-design` | Tailwind CSS patterns |
| `bulletproof-react` | Structure of a React app |
| `design-sources` | Where to find components, maps, data grids, charts, shaders and templates, with tested code for liquid metal logos, liquid glass and shader gradients |

### Bundled companion skills

209 skills by other authors are included with their licences: GSAP, Lenis, Three.js, shadcn, React motion, taste and
review skills, Google Stitch, brand and slides, HyperFrames, motion graphics and video. See the [full tree](skills/agent-design/references/design-tree.md) and
the [authors and licences](skills/agent-design/THIRD-PARTY-NOTICES.md).

The agent reads `SKILL.md` first and opens a module or companion only when a step needs it.

## Good to know

- **Language:** the instructions are in English. Several libraries (layouts, sections, sector briefs, navigation and
  footers by sector) are in Greek. The agent answers in your language.
- **Python 3** is needed only for the optional lookup script, which reads single entries by code.
- **Google Stitch:** the Stitch skills need the Stitch MCP server and your own API key. See the
  [setup guide](https://github.com/google-labs-code/stitch-skills).
- **Size:** about 74 MB on disk. Only the files a step needs are read.
- **Review before use:** some companions contain scripts. The skill tells the agent to ask before running one that installs
  software, uses an API key or sends files out.

## Credits

The authors of the bundled skills are listed in
[THIRD-PARTY-NOTICES.md](skills/agent-design/THIRD-PARTY-NOTICES.md).

`bulletproof-react` summarises the architecture of [alan2207/bulletproof-react](https://github.com/alan2207/bulletproof-react).

Short definitions in `ux-laws` are quoted from [Laws of UX](https://lawsofux.com) by Jon Yablonski, with attribution next
to each. Product names and logos belong to their owners; this project is not affiliated with them.

## Made by

![mylo-2001 workspace banner](photo/web-design-skill-photo.png)

## License

[MIT](LICENSE) for the original parts. Bundled skills keep their own licences. Quoted material and product logos are not covered.
