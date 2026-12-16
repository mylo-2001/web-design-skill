# Web Design Skill

![mylo-2001 workspace banner](photo/web-design-skill-photo.png)

`agent-design` is one skill that takes a coding agent through a whole web design job: understand the business, choose a
direction, build it, then inspect the rendered page before calling it done. It connects 17 original parts and 120
open-source design skills in one tree.

## Install

```
npx skills add https://github.com/mylo-2001/web-design-skill --skill agent-design
```

Then ask for what you need:

> Use agent-design to redesign the homepage of my dental clinic.

> Use agent-design to review this landing page and fix what looks AI-made.

## What is inside

| Module | Covers |
|---|---|
| Core | The process, 12 working roles, 100 page layouts, section and motion combinations, 120 palettes |
| `site-style-director` | Choosing a visual direction, with briefs for 20 sectors |
| `design-terms` | Craft rules, 220 palettes with measured contrast, 29 fonts, navigation, footers, loading states, "how it works" sections, micro-transitions, UI styles |
| `hero-and-scroll-scenes` | Heroes, page intros and pinned scroll scenes |
| `scroll-effects` | Ten scroll effects, CSS first |
| `web-backgrounds` | 21 backgrounds and the cheapest way to build each |
| `vanta` | 14 ready animated WebGL backgrounds |
| `motion-effects-catalog` | 29 named motion effects with values |
| `ui-animation-principles` | Animation principles applied to UI |
| `animation-styles` | Ten drawn looks, from claymation to pixel art |
| `signature-web-experiences` | Ten showpiece concepts with effort, risk and a cheaper substitute |
| `ux-laws` | UX laws with sources and target sizes |
| `animated-icons` | Choosing animated icons, with licence checks |
| `react-bits` | Catalogue of ready animated React components |
| `tailwind-design` | Tailwind CSS patterns |
| `bulletproof-react` | Structure of a React app |
| `design-sources` | Where to find components, shaders and templates |

### Bundled companion skills

120 skills by other authors are included with their licences: GSAP, Lenis, Three.js, shadcn, React motion, taste and
review skills, Google Stitch, brand and slides, motion graphics and video. See the [full tree](skills/agent-design/references/design-tree.md) and
the [authors and licences](skills/agent-design/THIRD-PARTY-NOTICES.md).

The agent reads `SKILL.md` first and opens a module or companion only when a step needs it.

## Good to know

- **Language:** the instructions are in English. Several libraries (layouts, sections, sector briefs, navigation and
  footers by sector) are in Greek. The agent answers in your language.
- **Python 3** is needed only for the optional lookup script, which reads single entries by code.
- **Google Stitch:** the Stitch skills need the Stitch MCP server and your own API key. See the
  [setup guide](https://github.com/google-labs-code/stitch-skills).
- **Size:** about 12 MB on disk. Only the files a step needs are read.
- **Review before use:** some companions contain scripts. The skill tells the agent to ask before running one that installs
  software, uses an API key or sends files out.

## Credits

The authors of the bundled skills are listed in
[THIRD-PARTY-NOTICES.md](skills/agent-design/THIRD-PARTY-NOTICES.md).

`bulletproof-react` summarises the architecture of [alan2207/bulletproof-react](https://github.com/alan2207/bulletproof-react).

Short definitions in `ux-laws` are quoted from [Laws of UX](https://lawsofux.com) by Jon Yablonski, with attribution next
to each. Product names and logos belong to their owners; this project is not affiliated with them.

## License

[MIT](LICENSE) for the original parts. Bundled skills keep their own licences. Quoted material and the logos in the banner are not covered.
