# Web Design Skill

`agent-design` is one skill that takes a coding agent through a whole web design job: understand the business, choose a
direction, build it, then inspect the rendered page before calling it done. It connects 17 original parts and 120
open-source design skills in one tree.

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
[See the code](media/source/film.html).*

## Install

You need [Node.js](https://nodejs.org). Run this in a terminal:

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

## Small things it knows how to build

Each recipe comes with values, the mistakes to avoid and what to do for reduced motion. The numbers are
entries in the [effects catalogue](skills/agent-design/references/design-terms/effects-catalogue-xi.md).

<table>
<tr>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/toggle-poster.png"><img src="media/toggle.webp" width="100%" alt="A switch whose knob stretches as it moves and turns on a lamp"></picture><br><b>Toggle squash</b> 613</td>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/progress-poster.png"><img src="media/progress.webp" width="100%" alt="An upload button that shrinks into a progress ring and ends in a tick"></picture><br><b>Button to progress</b> 615</td>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/heart-poster.png"><img src="media/heart.webp" width="100%" alt="A heart that fills like liquid when pressed"></picture><br><b>Liquid heart</b> 617</td>
</tr>
<tr>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/skeleton-poster.png"><img src="media/skeleton.webp" width="100%" alt="A loading card whose grey bars turn into the real content in place"></picture><br><b>Skeleton handoff</b> 614</td>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/tilted-poster.png"><img src="media/tilted.webp" width="100%" alt="A title that jumps in letter by letter, then three cards that land at an angle and straighten"></picture><br><b>Tilted cards</b> 612</td>
<td width="33%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="media/tilt-poster.png"><img src="media/tilt.webp" width="100%" alt="A dragged card that leans into the movement and straightens when it stops"></picture><br><b>Velocity tilt</b> 616</td>
</tr>
</table>

[Code for all six](media/source/tiles.html)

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
| `ux-laws` | 33 UX laws and concepts with sources, rules and an audit checklist |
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

## Made by

![mylo-2001 workspace banner](photo/web-design-skill-photo.png)

## License

[MIT](LICENSE) for the original parts. Bundled skills keep their own licences. Quoted material and product logos are not covered.
