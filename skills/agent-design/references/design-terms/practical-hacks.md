# Practical hacks and layout tips (#207–#215)

Same format as the entries in `guide.md`, plus **Why** and **Check**: each term → meaning → rule → why → how → check. Numbering
continues those entries so a review can cite "design-terms #209". Motion timings are not restated here; where a
number of milliseconds would be needed, the entry points to the term or skill that owns it.

## Design hacks (forms, theming)

**207. Disable on submit** — after the user submits, the submit control stops accepting further submits until the request settles.
Rule: prevent double submit on every mutating form/button; keep the button's label and width (do not replace it with a bare spinner), add an in-button progress indicator, and re-enable on error with the error shown.
Why: a second click while waiting creates duplicate orders, payments or records; a button that turns into a spinner changes width and loses its meaning ("Saving…" says what is happening, a spinner does not).
How: `const [pending, setPending] = useState(false)` or `useFormStatus()` (React 19) → `<button disabled={pending} aria-busy={pending}>`; label "Αποθήκευση…" while pending, spinner inside the button (#102, inline 16–20 px, `currentColor`); keep the label/spinner swap in one grid cell so the width holds (`emil-design-eng` → its component motion rules, "Swap elements in place"); show the spinner only after the progress delay in #44. Server side: an idempotency key per submit, because the client guard is not enough. If disabling would hide why it is disabled, see #48.
Check: double-click and press Enter twice fast on every submit — exactly one request leaves (DevTools Network); the button keeps its width; a failed request re-enables it with the error visible.

**208. No theme flash** — the page renders in the user's theme (dark/light) from the first paint, with no flash of the other theme while JS loads.
Rule: decide the theme before first paint; never let React/hydration be the first thing that sets it.
Why: a white flash on a dark-theme load is jarring (worse at night), looks broken, and is a layout/paint cost on every navigation of an MPA.
How: in `<head>`, before any stylesheet-dependent paint, a tiny inline script that reads the saved choice and sets it: `<script>try{const t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.dataset.theme=t;document.documentElement.style.colorScheme=t}catch(e){}</script>`; plus `<meta name="color-scheme" content="light dark">` and `:root{color-scheme:light dark}` so native controls and the canvas background match; theme tokens keyed on `[data-theme]`. With a strict CSP, give the inline script a nonce/hash. For SSR, write the theme from a cookie into the HTML instead of a script.
Check: hard-reload with dark theme saved and CPU throttled ×6 — no light frame (DevTools Performance → screenshots); toggle the theme, reload, it persists.

**209. Enter to submit** — pressing Enter in a single-line field submits the form; in a multi-line field Enter makes a new line and Ctrl/Cmd+Enter submits.
Rule: every form is a real `<form>` with a `type="submit"` button so Enter works natively; textareas submit on Ctrl+Enter (Windows/Linux) and Cmd+Enter (macOS); chat-style composers may submit on Enter with Shift+Enter for a new line — pick one per product and show the hint.
Why: keyboard users and fast users expect Enter to finish; a form that ignores Enter forces a reach for the mouse (Fitts, `ux-laws` #1), and a textarea that submits on plain Enter loses half-written text.
How: `<form onSubmit>` (not a `<div>` with an `onClick` button); other buttons in the form are `type="button"` so Enter does not trigger them. Textarea: `onKeyDown={(e)=>{ if(e.key==='Enter' && (e.metaKey||e.ctrlKey)){ e.preventDefault(); e.currentTarget.form?.requestSubmit(); } }}`; ignore Enter while an IME composition is active (`e.nativeEvent.isComposing`). Hint under the field: "Ctrl+Enter για αποστολή". Combine with #207 so repeated Enter does not double-submit.
Check: fill each form with the keyboard only and press Enter — it submits once; in a textarea, Enter adds a line and Ctrl/Cmd+Enter submits; a Greek/IME composition is not cut off by Enter.

## Practical design tips (layout, type, colour)

**210. Button text fills about half the width** — in a standalone button, the label takes roughly half of the button's width; the rest is horizontal padding.
Rule: size buttons by padding around the label, not by a fixed width; horizontal padding about equal to half the label width on short labels gives the "half" proportion, and horizontal padding is always larger than vertical (#213). Full-width buttons (mobile sheets, forms) are the exception — there the label is centred and the proportion does not apply.
Why: a label crammed edge to edge looks like a tag, not a button; a short label in a wide box looks empty and unbalanced. The proportion keeps buttons of different labels looking like one family.
How: `.btn{padding-block:.5em;padding-inline:1.25em;min-inline-size:6rem}` (`min-inline-size` stops "OK" from becoming a square); in a button group, equal widths only when the labels are of similar length.
Check: screenshot the button bar; the label spans about half of each button; no label touches its edges; short labels are not narrower than the minimum.

**211. Keep body text regular weight** — body copy, table cells and form text use the regular (400) weight; emphasis comes from weight steps used sparingly.
Rule: body 400; labels and table headers 500–600; headings 600–700; never body in light (300 or below) and never whole paragraphs in bold.
Why: light weights lose contrast and break up on low-DPI screens and in Greek diacritics; all-bold text has no hierarchy left, so nothing stands out (Von Restorff, `ux-laws` #13).
How: `body{font-weight:400}`; tokens `--fw-regular:400; --fw-medium:500; --fw-semibold:600; --fw-bold:700`; with a variable font, avoid fractional weights below 400 for UI text.
Check: grep the CSS for `font-weight: 300`/`lighter`/`100–300` on text below 20 px; check the longest paragraph is 400.

**212. Tint text on coloured backgrounds** — text and secondary text on a coloured surface use a tint or shade of that surface's hue, not neutral grey.
Rule: on a coloured background, muted text is the background hue at a different lightness (OKLCH, #9), not `#666` or a grey with opacity; keep contrast ≥ 4.5:1 (#38).
Why: neutral grey on a coloured surface looks dirty and washed out, because grey sits between the surface and the text colour in a different hue; a same-hue tint looks deliberate and keeps the surface's character.
How: on `--surface: oklch(0.55 0.15 250)` use `--on-surface: oklch(0.98 0.02 250)` and `--on-surface-muted: oklch(0.88 0.05 250)`; or `color-mix(in oklch, var(--surface) 25%, white)`. White text with `opacity` is acceptable only if the result is checked for contrast.
Check: pick each muted-text colour on coloured panels in DevTools — same hue as the panel, contrast ≥ 4.5:1 (≥ 3:1 for large text).

**213. More padding on the sides than top and bottom** — controls, chips, badges and cards have more horizontal than vertical padding.
Rule: horizontal padding roughly 1.5–2× the vertical padding for buttons, inputs, chips and badges; for cards, at least equal sides and slightly more where text runs.
Why: text is wide and short; equal padding on all sides makes a control look cramped left-right and tall-and-empty top-bottom, because line-height already adds vertical space.
How: `.btn{padding:.5em 1em}` · `.chip{padding:.25em .75em}` · `.input{padding:.5em .75em}`; express padding in `em` so it scales with the font.
Check: inspect padding on buttons, chips, inputs, badges — the inline padding is the larger value everywhere.

**214. More space above headings than below** — a heading sits closer to the content it introduces than to the content before it.
Rule: space above a heading about 1.5–2× the space below it; the heading groups with what follows (proximity).
Why: equal spacing makes a heading float between two sections, and the reader cannot tell which block it titles (Law of Proximity and common region, `ux-laws` #11).
How: `h2{margin-block:2em .5em}` · `h3{margin-block:1.5em .4em}`; in a flex/grid stack with `gap`, add `margin-top` to headings or use a `.stack > h2 + *` rule; the first heading in a container gets `margin-top:0`.
Check: in each long page, measure gap above vs below every heading — above is clearly larger; no heading is equidistant.

**215. Bigger CTAs on landing pages than in app UI** — a marketing call to action is larger and more prominent than a button inside the application.
Rule: landing-page primary CTA one size step up (larger font, more padding, a minimum height closer to the 48 px comfortable target) and one per section; in app UI the primary button keeps the standard control size, so it aligns with inputs and does not dominate dense screens.
Why: on a landing page the CTA is the goal of the page and competes with imagery; in an app, buttons are tools used many times a day, and oversized buttons waste space and break alignment with fields (Fitts vs density, `ux-laws` conflicts table).
How: tokens `--btn-size-app` and `--btn-size-hero` (e.g. app `padding:.5em 1em; font-size:.9375rem`, landing `padding:.875em 1.75em; font-size:1.125rem`); a `.btn--hero` modifier used only in marketing layouts; never reuse the hero size inside the app UI.
Check: compare the landing CTA and the app's primary button side by side — the landing one is visibly a step larger; app buttons match input height in forms.
