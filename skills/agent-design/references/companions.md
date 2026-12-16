# Companion skills

Complete skills by other authors live in `companions/<name>/`. Each folder keeps the author's licence.
`references/design-tree.md` shows which one fits which step.

## How to use one

- Open `companions/<name>/SKILL.md`, then only the files it points to. Paths inside it are relative to its own folder;
  read a path such as `.claude/skills/<name>/...` as `companions/<name>/...`.
- It advises, this skill decides. The order in "What wins when rules differ" applies to every companion, also when a
  companion calls itself mandatory or the default.
- One taste skill per project: never mix two of `frontend-design`, `design-taste-frontend`, `gpt-taste`,
  `high-end-visual-design`, `impeccable`, `minimalist-ui`, `industrial-brutalist-ui`, `oil-ui`.
- Ask the user before running a companion's script that installs software, uses an API key or sends project files out.
- The `stitch-*` skills, `design-md`, `enhance-prompt`, `site-md` and `taste-design` need the Google Stitch MCP server
  and the user's own Stitch API key. Never write the key into a project file.
- Two bundled scripts trust the project they run on. Run them only on files the user trusts, and
  check the output before sharing it:
  - `companions/oil-ui/scripts/build_explorer.py` embeds any local file its HTML points to.
  - `companions/impeccable/scripts/live-browser.js` renders component HTML from the project as it is.
- The Stitch extraction scripts open web pages in Chrome. They block private addresses when downloading assets and keep
  the Chrome sandbox on. Use `--allow-no-sandbox` only for a site the user trusts.

## Not bundled

| Skill | Source | Why |
|---|---|---|
| `brand-identity` | `fatihaydost/brand-identity-skill` | 4.5 MB of samples |
| `canvas-design` | `anthropics/skills` | 5 MB of fonts |
| `diagram-design` | `cathrynlavery/diagram-design` | 6 MB of templates |
| `nano-banana` | `kingbootoshi/nano-banana-2-skill` | installs software with a piped script and needs a paid API key |
| `pixelfx` | `patch-gg/pixelfx` | installs software with a piped script and needs an account |
| `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | 3.7 MB of data |

Install one only after the user agrees: `npx skills add <source> --skill <name>`.
