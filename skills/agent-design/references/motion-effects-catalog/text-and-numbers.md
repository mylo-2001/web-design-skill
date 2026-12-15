# Text and numbers

Kinetic typography, typewriter, count-up, rolling numbers, glitch. Shared setup and the `mm` (gsap.matchMedia) wrapper: SKILL.md.

---

## Kinetic typography

**Looks like:** a headline whose lines, words or letters rise, rotate or slide into place in sequence; text as the
motion, not decoration.

**Use for:** one hero headline or a section title that carries the message ("Χτίζουμε από το 1998"). Once per page.
**Avoid:** body copy, buttons, anything read more than once, long Greek words split into chars (unreadable mid-animation).

**Recipe (GSAP SplitText, line mask reveal — the least cheap variant):**

```js
gsap.registerPlugin(SplitText);
mm.add("(prefers-reduced-motion: no-preference)", () => {
  SplitText.create(".hero-title", {
    type: "lines,words",
    mask: "lines",              // wraps each line in a clipping element
    autoSplit: true,            // re-splits on font load / resize
    onSplit(self) {             // returning the tween lets SplitText sync it on re-split
      return gsap.from(self.lines, { yPercent: 110, duration: 0.9, ease: "power4.out", stagger: 0.12 });
    }
  });
});
```

Variants: words `stagger: 0.04`, `rotation: 4` + `yPercent: 100`; chars only for 1–3 short words (`stagger: 0.02`).
Scroll-scrubbed: put the tween on a ScrollTrigger with `scrub: true` (see `gsap-scrolltrigger`).

**Key values:** lines 0.7–1.0 s, `power3.out`/`power4.out`, stagger 0.08–0.15; words stagger 0.03–0.06; chars 0.015–0.03.
**Performance:** each char is a DOM node; keep under ~150 split nodes per screen. Animate `yPercent`/`opacity` only.
Wait for fonts (`autoSplit: true` or `document.fonts.ready`) or lines split wrong.
**Accessibility:** SplitText adds aria by default (`aria: "auto"`), keeps the real text readable. Reduced motion: no
split at all; plain `opacity` 0→1 over 0.3 s (or nothing). Call `split.revert()` if you split manually.
**React:** same code inside `useGSAP(() => {...}, { scope })`.
**Video:** Remotion → per-line `interpolate(frame, [start, start+20], [110, 0])` on `translateY%` with `overflow:hidden`
wrappers; HyperFrames → the same SplitText tween placed on the single paused timeline.

---

## Typewriter

**Looks like:** characters appear one by one with a blinking caret.

**Use for:** one short tagline, a terminal/code mock, a search placeholder cycling examples.
**Avoid:** headlines users must read immediately (delays LCP-text comprehension), long text, a construction hero
(reads as a template trick). Prefer kinetic lines.

**Recipe A — CSS only (single line, monospace or known width):**

```css
.type { width: 22ch; white-space: nowrap; overflow: hidden; border-right: .08em solid currentColor;
  animation: type 1.6s steps(22, end) both, caret .8s step-end infinite; }
@keyframes type { from { width: 0 } }
@keyframes caret { 50% { border-color: transparent } }
```

**Recipe B — GSAP TextPlugin (any font, any length):**

```js
gsap.registerPlugin(TextPlugin);
const el = document.querySelector(".tagline");
const finalText = el.textContent;
el.textContent = "";
gsap.to(el, { duration: finalText.length * 0.045, text: { value: finalText }, ease: "none", delay: 0.3 });
```

For cycling words: a timeline with `text: { value: "…", delimiter: "" }` per word, `repeat: -1`, `repeatDelay: 1.5`.

**Key values:** 30–60 ms per char, `ease: "none"`/`steps()`, caret blink 0.8–1.0 s.
**Performance:** trivial. Avoid reflow: reserve width/height so text growing does not push layout (CLS).
**Accessibility:** put the full text in the DOM for screen readers (`aria-label` on the element, or a visually-hidden
copy, and `aria-hidden="true"` on the animated span) — otherwise SR reads fragments. Reduced motion: show the full text,
no caret blink. A cycling loop > 5 s needs a pause control (WCAG 2.2.2) or stop after one cycle.
**Video:** Remotion → `text.slice(0, Math.floor(interpolate(frame, [0, 60], [0, text.length], {extrapolateRight: "clamp"})))`.

---

## Count-up

**Looks like:** a number rolls from 0 to its value when it enters the viewport.

**Use for:** real stats: years of experience, m² built, projects delivered, employees. Strong fit for construction.
**Avoid:** invented numbers (claims must be grounded), prices, numbers users compare in a table.

**Recipe (GSAP + ScrollTrigger, locale-aware, no layout shift):**

```html
<span class="stat" data-to="1250" data-suffix=" m²">1.250 m²</span>   <!-- final value is the server/HTML default -->
```

```css
.stat { font-variant-numeric: tabular-nums; }   /* digits keep width: no jitter */
```

```js
const fmt = new Intl.NumberFormat(document.documentElement.lang || "el-GR");
mm.add({ reduce: "(prefers-reduced-motion: reduce)" }, (ctx) => {
  if (ctx.conditions.reduce) return;               // HTML already shows the final value
  gsap.utils.toArray(".stat").forEach((el) => {
    const to = +el.dataset.to, suffix = el.dataset.suffix || "", o = { v: 0 };
    el.textContent = fmt.format(0) + suffix;
    gsap.to(o, { v: to, duration: 1.6, ease: "power2.out",
      scrollTrigger: { trigger: el, start: "top 85%", once: true },
      onUpdate: () => (el.textContent = fmt.format(Math.round(o.v)) + suffix) });
  });
});
```

**Key values:** 1.2–2.0 s, `power2.out`/`expo.out` (fast start, settle), `once: true`; stagger 0.15 across a stat row.
**Performance:** `textContent` writes are cheap; tabular-nums + fixed min-width prevents reflow.
**Accessibility:** final value in HTML (no-JS and SR get the truth). Add `aria-live="off"` (default) — never announce
every tick. Reduced motion: static final value.
**Video:** Remotion → `Math.round(interpolate(frame, [0, 45], [0, 1250], { easing: Easing.out(Easing.cubic), extrapolateRight: "clamp" }))`.

---

## Rolling numbers (roll digits, don't swap)

**Looks like:** when a live value changes (a total, a counter, a price, a KPI), each digit that changed rolls
vertically to its new digit like an odometer or a mechanical counter; unchanged digits stay still. The old value
leaves and the new one arrives in the same slot, so the eye sees *that* it changed and *which way*.

**Use for:** values that update while the user watches: cart or invoice totals after an edit, unread counts,
dashboard KPIs on refresh, a timer, a vote/like count. It is the antidote to change blindness (`ux-laws` #14): a
number that silently swaps during a re-render is easy to miss.
**Avoid:** numbers on first load (that is Count-up, above, or simply the final value); table cells the user scans
and compares (a column of rolling digits is noise); values that change many times a second (show the final value,
throttle the updates); anything updated hundreds of times a day by the user's own keystrokes (`emil-design-eng`
§Animation Decision Framework: frequent actions get no animation).
**Count-up vs rolling:** count-up interpolates through every intermediate *value* once on reveal; rolling moves
each *digit* from old to new on change. Use count-up for a stat that appears, rolling for a value that updates.

**Recipe (vanilla, CSS transitions, one column per digit):**

```html
<span class="roll" aria-hidden="true"></span>
<span class="sr-only" aria-live="polite"></span>   <!-- the real value for assistive tech -->
```

```css
.roll { display: inline-flex; font-variant-numeric: tabular-nums; line-height: 1; }
.roll__col { display: inline-block; height: 1em; overflow: hidden; }          /* one digit tall window */
.roll__strip { display: flex; flex-direction: column;
  transition: transform var(--roll-dur) var(--ease-out); }                    /* both tokens from emil-design-eng */
.roll__strip > span { height: 1em; }
@media (prefers-reduced-motion: reduce) { .roll__strip { transition: none; } }
```

```js
const fmt = new Intl.NumberFormat(document.documentElement.lang || "el-GR");
function renderRoll(el, value) {
  const text = fmt.format(value);                       // "1.250" — separators kept as static characters
  // rebuild only when the character layout changes (length, separators); otherwise reuse columns
  if (el.dataset.layout !== text.replace(/\d/g, "0")) {
    el.dataset.layout = text.replace(/\d/g, "0");
    el.replaceChildren(...[...text].map((ch) => {
      if (!/\d/.test(ch)) return Object.assign(document.createElement("span"), { textContent: ch });
      const col = document.createElement("span"); col.className = "roll__col";
      const strip = document.createElement("span"); strip.className = "roll__strip";
      for (let d = 0; d <= 9; d++) strip.append(Object.assign(document.createElement("span"), { textContent: d }));
      col.append(strip); return col;
    }));
  }
  [...text].filter((c) => /\d/.test(c)).forEach((d, i) => {
    el.querySelectorAll(".roll__strip")[i].style.transform = `translateY(${-d}em)`;
  });
  el.nextElementSibling.textContent = text;              // announce the final value once, politely
}
```

Direction: the strip above rolls up for a larger digit and down for a smaller one, which matches the value's
direction most of the time. For an exact odometer (9 → 0 carries upward), duplicate the 0-9 strip and roll
forward into the second copy, then snap back without transition.
Stagger: offset each changed column by the list/row stagger in `emil-design-eng` §Stagger Animations, rightmost
digit first or leftmost first — pick one per product. Do not invent a separate per-digit interval.

**Key values:** durations and easing are owned by `emil-design-eng` (§How fast should it be — a value change is UI
feedback, so it sits in the button-press-to-dropdown band, under its UI-animation ceiling; §Easing: `--ease-out`). Set
`--roll-dur` from that table, do not pick a new number here.
**Performance:** only `transform` on the strips; `tabular-nums` and a fixed per-digit column keep the width
stable, so nothing around the number reflows. Reuse columns between updates; rebuild only when the digit count or
separators change (a width change there is real and expected).
**Accessibility:** the visual roll is `aria-hidden`; the real value lives in a polite live region (or in the
element's accessible name) and is updated once per change, never per frame. Reduced motion: **instant swap** to
the new value (the transition is removed, the digits jump) — optionally keep a brief static highlight of the
changed number so the change is still noticed.
**React:** keep the columns as keyed elements per digit position; set `transform` from props; the same CSS works.
Libraries (e.g. NumberFlow-style components) do the same thing — check their reduced-motion handling and licence
before adopting (`design-sources`).
**Video:** Remotion → per digit `translateY` from `interpolate(frame, [start, start + n], [-old, -new])` em on a
0-9 strip inside an `overflow: hidden` box; tabular-nums font.

---

## Glitch

**Looks like:** text/image tears into horizontal slices with RGB-split offsets and jitter, like a corrupted signal.

**Use for:** tech, gaming, music, cyber-security brands; a 404 page.
**Avoid:** construction, finance, healthcare, legal — it signals "broken", not "solid". For the construction site,
use a light sweep or line draw instead. Never on body text.

**Recipe (CSS, hover-only, short burst — not a loop):**

```css
.glitch { position: relative; }
.glitch::before, .glitch::after { content: attr(data-text); position: absolute; inset: 0; opacity: 0; }
.glitch::before { color: #ff2d55; }
.glitch::after  { color: #25C065; }
@media (hover: hover) and (prefers-reduced-motion: no-preference) {
  .glitch:hover::before { animation: g1 .3s steps(2) 1; }
  .glitch:hover::after  { animation: g2 .3s steps(2) 1; }
}
@keyframes g1 { 0%,100% { opacity:.8; clip-path: inset(10% 0 60% 0); transform: translate(-3px) }
                50%     { clip-path: inset(55% 0 20% 0); transform: translate(3px) } }
@keyframes g2 { 0%,100% { opacity:.8; clip-path: inset(65% 0 5% 0);  transform: translate(3px) }
                50%     { clip-path: inset(15% 0 70% 0); transform: translate(-3px) } }
```

GSAP alternative for a "decode" feel (calmer than RGB split): ScrambleTextPlugin
`gsap.to(el, { duration: 1, scrambleText: { text: "{original}", chars: "upperCase", revealDelay: 0.3, speed: 0.4 } })`.

**Key values:** 200–400 ms bursts, `steps(2–4)`, offsets 2–4 px, max 1–2 bursts.
**Performance:** clip-path on text layers is cheap at this size; avoid SVG `feTurbulence` glitch on large areas.
**Accessibility:** WCAG 2.3.1 — no more than 3 flashes per second; a looping glitch with high-contrast colour changes
can exceed it. Never auto-loop; hover/one-shot only. `data-text` duplicates must be `aria-hidden` (pseudo-elements are
not read by most SRs, but avoid real duplicate nodes). Reduced motion: no glitch, static text.
**Video:** Remotion → per-frame `random(seed + frame)` for slice offsets (deterministic); HyperFrames → seeded values,
never `Math.random`.
