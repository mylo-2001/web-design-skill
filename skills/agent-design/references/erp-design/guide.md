# Web design for ERP

A design system for business software (ERP, back office, admin panels, internal tools), written from a production ERP
used daily by a mid-size company's office and field staff: accounting, HR, payroll, projects, tenders, marketing.
Use it when building or reviewing **app UI** — pages people work in for hours — not public marketing pages.

**Related modules:** `ux-laws` (target sizes, Hick, cognitive load), `ui-animation-principles` (timing), `design-terms`
(palettes, loading states, data tables), `bulletproof-react` (folder structure). An approved design system in the
project always wins over the values here: use these only where the project has none, or to check what it is missing.

---

## 1. What app UI is for

- The user comes back every day for the same tasks. **Speed of reading and of doing beats novelty.** One look, used
  everywhere, so a new page is learned in seconds.
- Every page answers three questions in its first screen: *what is this*, *what needs my attention*, *what can I do*.
  Title + one-line subtitle, then the numbers that matter, then the work list.
- Motion exists to show cause and effect (a row appeared, a number changed, a panel opened), never as decoration that
  delays work. Everything respects `prefers-reduced-motion`.
- No emojis in the interface. One SVG icon set, wrapped in one file of the project, so icons can be swapped in one place.

## 2. Tokens (a proven light/dark set)

| Role | Token | Light | Dark |
|---|---|---|---|
| Page background | `--bg` | #f5f7f8 | #0a0a0b |
| Cards, panels | `--surface` / `--surface-2` | #ffffff | #141416 / #1b1b1e |
| Text | `--ink` | #182823 | #ededf0 |
| Secondary text | `--muted` | #718079 | #9c9ca5 |
| Lines | `--border` | #e5eae8 | #2a2a2f |
| Brand | `--brand` / `--brand-strong` / `--brand-soft` | #13865e / #076b49 / #edf8f3 | #13865e / #4fd49b / #13261d |
| Radius | `--radius` | 10px (cards 12–14px, chips 999px) | |
| Charts | `--chart-1…7`, `--chart-neg` | green, blue, amber, violet, teal, orange, magenta | same hues, lighter |

- Type: one variable sans with the scripts the users read (Inter covers Greek and Cyrillic). Base 14px / 1.55 — dense
  but readable for long sessions. `h1` 30px/720/-1px, `h2` 18px/680, `h3` 14px/650, small 12px. Numbers in columns
  and KPIs: `font-variant-numeric: tabular-nums`.
- State colours: ok `#067647` on `color-mix(in srgb, #12b76a 14%, transparent)`, warning `#b54708` on
  `#f79009 16%`, danger `#c0392b`. **Tints always with `color-mix(… N%, transparent)`** so one rule works on both themes.
- Motion: `--dur-enter: 220ms`, `--dur-exit: 150ms`, `--ease-enter: cubic-bezier(.2,.8,.2,1)`,
  `--ease-exit: cubic-bezier(.4,0,1,1)`, `--ease-spring: linear(0, .32 9%, .74 20%, 1.04 33%, 1.07 42%, 1.01 58%, .995 72%, 1)`.
  Exit faster than enter. Lists stagger by `calc(var(--i) * 28ms)`, capped.
- Themes: light, dark, auto (system) and a warm night mode; plus density and font scale. Store the choice per user,
  apply it as `data-theme` on `<html>` before first paint. **Generate the dark overrides with a script** from the light
  stylesheet instead of hand-editing a dark file, so a new hard-coded colour cannot be forgotten.

## 3. The component set (build these once, then only reuse)

| Component | What it must do |
|---|---|
| `PageHeading` | title, one-line subtitle, actions on the right; icon chosen from the title automatically |
| `Panel` | titled card; optional collapse that remembers its state; a one-line summary while closed |
| `Modal` | native `<dialog>`: focus trap, Esc and backdrop close for free; `wide` and `side` (drawer from the right) variants |
| `Field` | label above, hint below, error in place; never a placeholder as the only label |
| `Button` | primary / secondary / ghost / danger, `busy` state with spinner and no double submit, small size |
| `ErrorMessage` | `role="alert"`, renders nothing when empty, so it can sit permanently in the layout |
| `Empty`, `Loading` | empty state with the next action; skeleton loading in the shape of the content, not a spinner page |
| `ConfirmDialog` | every destructive action; names the thing and says whether it can be undone |
| `KpiTiles` | label, number that counts up, hint line, tone ok/warn; optional masked value for sensitive figures |
| `Reveal`, `CountUp` | enter-on-scroll and animated numbers, both off under reduced motion |
| Charts | line, donut, bars, stacked bars in SVG, coloured from the chart tokens, with a text reading for screen readers |
| Segments / chips | a filter of 2–5 options as `role="radiogroup"`; chips with a count per value |
| `RowMenu`, `RowArrow` | row actions behind one button; whole row clickable to its detail page |
| `Masked` | sensitive numbers and codes hidden until an explicit reveal (with re-authentication for passwords) |

A second copy of a component in another page is a bug: move it to the shared folder and import it in both.

## 4. Page anatomy

```
PageHeading            title · subtitle · [primary action]
ErrorMessage           (empty unless something failed)
KPI row                3–6 tiles, counted on the server
Panel: work list       table inside a scroll wrapper; filters as segments/chips above it
Panel: details         collapsible, closed by default when secondary
```

- **Data**: a hook that keeps the last good data on screen when a refresh fails, and retries by itself on polling
  pages. Never tell the user to reload the page.
- **Counters come from the server's `count`**, never from the length of a list the server already limited. (A page once
  showed "8 deadlines" when there were 151.)
- **Edit forms keep the record's version from when the form opened** and send it with the save; the server refuses a
  stale save and the form says someone else changed it. No silent overwrite.
- **Estimates are marked**: "~" before the number and "(estimate)" after it, until a human confirms the figure.
- **Tables become cards on phones** for every table, without per-page work: one script copies each column header into a
  `data-label` on its cells and CSS below ~640px shows label + value per row. Spreadsheet-like grids opt out with a class.
- Files open inside the page: PDFs with pdf.js under a strict CSP (`object-src 'none'` blocks the browser viewer, and a
  new tab from a blob inherits the same CSP).
- Every page in the menu has a short "what do I do here" help text, open the first time, then one small button.
- Role-based UI hides what a role cannot use, and the server checks again on every request.

## 5. CSS rules that have broken pages

- **Every class carries a page prefix** (`.vat-page .vat-note`, `.gbp-chip`). Generic names like `.due`, `.empty`,
  `.open`, `.ok` leak across the whole app; if one must stay generic, pair it with an element (`span.due`).
- **One stylesheet per page, imported by the page**, so it loads only with that route; keep a weight budget for the
  first load and change it only on purpose, with a written reason.
- Colours only through tokens or `color-mix` over them; give a fallback (`var(--x, #hex)`) where a token may be absent.
- Touch targets at least 32px high in dense desktop UI, 44px on touch-first screens; `:focus-visible` outline 2px in the
  brand colour with 2px offset.
- Each animation has its `@media (prefers-reduced-motion: reduce)` override; decorative loops also stop on a
  user-facing "pause motion" switch (WCAG 2.2.2).

## 6. Before calling it done

1. Type check and unit tests pass.
2. Page weight within budget; dark overrides regenerated if new colours were written.
3. Look at the rendered page with test data, not production: light and dark, 390px wide (cards, nothing overflowing),
   keyboard only (Tab order, Esc closes dialogs), reduced motion on.
4. Anything not checked on the rendered page is reported as not checked.

## 7. Anti-patterns seen in real use

- A new UI or icon library added to an app that already has its own component set.
- Emoji as status icons.
- A copied dialog or form in a second page instead of a shared component.
- Help text that still promises old behaviour after the feature changed.
- `window.open(blob)`, `<object>` or `<embed>` for PDFs under a strict CSP.
- A count shown from `list.length` of a limited query.
