# UX Laws

Empirical regularities, not physics. Use them to **predict where users will struggle and to justify a fix**, never as a substitute for testing with real users. Statements below are quoted from lawsofux.com (Jon Yablonski) and checked against the primary source where one exists (verified 2026-12-07).

**Related skills:** `apple-design` §16 (familiarity, simplicity, wayfinding), `ui-animation-principles` (timing table, feedback motion), `emil-design-eng` (perceived performance), `frontend-a11y` / `web-quality-skills:accessibility` (full WCAG audits).

**More laws — load `references/ux-laws/more-laws.md` when** the question is about visual grouping or emphasis (Prägnanz, similarity, common region, uniform connectedness, Von Restorff), users missing an update (change blindness), list or nav order (serial position), polish vs usability in tests (aesthetic-usability), progress, onboarding, drafts or long waits (Zeigarnik, goal-gradient, Parkinson, labor illusion), who carries complexity or what to remove (Tesler, Occam), in-context help (paradox of the active user), or when running a full audit (its checklist covers laws 9-24).

**Laws 25-35 — load `references/ux-laws/mind-laws.md` when** the question is about spacing and what belongs together (proximity), too many options (choice overload), a heavy or tiring screen (cognitive load), things the user must remember (working memory), expectations that do not match (mental model), something on screen nobody sees (selective attention), defaults, prices and persuasion or our own judgement (cognitive bias), preselected values (default effect), pricing tables (decoy effect), tools used for hours (flow), or what to do first (Pareto). A full audit uses its checklist too.

**Principles 36-39 — load `references/ux-laws/basic-principles.md` when** everything on a screen has the same strength (visual hierarchy), people must know a code, icon or command by heart (recognition over recall), a page shows every option at once (progressive disclosure), or an action gives no clear answer (feedback loop). A full audit uses its checklist too.

---

## 1. Fitts's law
**Statement:** "The time to acquire a target is a function of the distance to and size of the target." — lawsofux.com/fittss-law
**Source:** Paul M. Fitts (1954), "The information capacity of the human motor system in controlling the amplitude of movement", *Journal of Experimental Psychology* 47(6). Shannon form (MacKenzie 1992): `MT = a + b · log2(D/W + 1)`.
**In practice:** time grows with distance (D) and shrinks with target width (W) *along the axis of motion*. Doubling width ≈ halving distance. Screen edges and corners are effectively infinite targets for a mouse (not for touch). The pointer's current position is the closest point — context menus and popovers open there.
**Rules:**
- Primary action largest and nearest to where attention/the pointer already is (end of the form, bottom of a sheet, thumb zone on mobile).
- Make the whole row/card clickable, not just the text or icon.
- Keep destructive actions *away* from frequent ones (distance as a safety margin).
- On desktop, exploit edges (menu bars, docked toolbars); on touch, the bottom third is easiest to reach one-handed.
**Bad → good:** 16px "×" icon with only the glyph clickable in a table row → whole row is the link, row actions in a 40px-tall hit area at the row's end.
**Audit:** measure each primary target's rendered box (DevTools → Computed); trace the pointer path for the core task — count long traversals (> half the viewport) between consecutive steps.
**Pitfalls:** treating it as "make everything huge" (see conflicts); applying edge rules to touch; forgetting that hit area ≠ visual size (padding can enlarge the target without enlarging the look).

## 2. Bigger hit areas (target size)
**Statement:** a direct application of Fitts: targets must be large enough and far enough apart to be acquired accurately (lawsofux Fitts takeaways: "large enough", "ample spacing").
**Verified minimums:**

| Standard | Requirement | Source |
| --- | --- | --- |
| WCAG 2.2 SC 2.5.8 Target Size (Minimum), **AA** | ≥ 24×24 CSS px, or undersized targets spaced so a 24px-diameter circle centred on each does not intersect another target or circle. Exceptions: equivalent control, inline (in a sentence), user-agent default, essential. | w3.org/WAI/WCAG22/Understanding/target-size-minimum |
| WCAG 2.2 SC 2.5.5 Target Size (Enhanced), **AAA** | ≥ 44×44 CSS px. Exceptions: equivalent ≥ 44px control, inline, user-agent, essential (no spacing exception). | w3.org/WAI/WCAG22/Understanding/target-size-enhanced |
| Apple HIG (Accessibility → Mobility) | iOS/iPadOS/watchOS **default 44×44 pt, minimum 28×28 pt**; macOS 28/20; visionOS 60/28; tvOS 66/56. Padding ≈ 12pt around bezelled controls, ≈ 24pt around borderless ones. | developer.apple.com/design/human-interface-guidelines/accessibility |
| Android / Material | touch target **≥ 48×48 dp** ("Larger is even better"); can be smaller for precise mouse/trackpad input. | developer.android.com/guide/topics/ui/accessibility/apps (Material 3 states the same 48dp target) |

Note: the common "Apple 44pt minimum" is, in the current HIG table, the *default* size; 28pt is the stated minimum. Design to 44pt.
**Rules:**
- Web default: interactive targets ≥ 44×44 CSS px on touch, never below 24×24 anywhere; icon buttons get padding, not just a glyph.
- Enlarge the hit area invisibly when the visual must stay small:
```css
.icon-btn { position: relative; inline-size: 20px; block-size: 20px; }
.icon-btn::after { content: ""; position: absolute; inset: -12px; } /* 44px hit area */
```
- Space adjacent targets ≥ 8px (Material) so enlarged areas do not overlap.
- `@media (pointer: coarse)` can raise sizes for touch while keeping dense desktop layouts.
**Bad → good:** pagination of 18px numbers 4px apart → 44px-tall buttons with 8px gaps; checkbox 14px with unclickable label → `<label>` wraps both, whole line ≥ 44px tall.
**Audit:** in DevTools run `[...document.querySelectorAll('a,button,input,select,textarea,[role=button],[tabindex]')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.width<24||r.height<24)})` then check each against the spacing/inline exceptions. Lighthouse flags "Touch targets do not have sufficient size or spacing".
**Pitfalls:** claiming the inline exception for icon toolbars; overlapping pseudo-element hit areas stealing each other's taps; meeting 24px AA and calling it "mobile friendly" (44/48 is the comfortable size).

## 3. Hick's law (Hick–Hyman law)
**Statement:** "The time it takes to make a decision increases with the number and complexity of choices." — lawsofux.com/hicks-law
**Source:** W. E. Hick (1952), "On the rate of gain of information", *Quarterly Journal of Experimental Psychology* 4(1); R. Hyman (1953), "Stimulus information as a determinant of reaction time", *Journal of Experimental Psychology* 45(3). `RT = a + b · log2(n + 1)` for equally likely choices.
**In practice:** the log applies to *unfamiliar, equally likely, unsorted* options. Users scanning a sorted list they know (alphabetical countries) or searching with a known target behave differently — then visual search and Fitts dominate.
**Rules:**
- Reduce visible choices at decision points: one primary CTA per view, highlight a recommended option.
- Split complex tasks into steps (wizard, progressive disclosure).
- Group and sort long lists (alphabetical, frequency, categories); offer search/type-ahead past ~15 items.
- Don't simplify into ambiguity — "Be careful not to simplify to the point of abstraction" (lawsofux).
**Bad → good:** pricing page with 6 equal plans and 4 CTAs each → 3 plans, recommended one emphasised, one CTA per plan, "compare all" link for the rest.
**Audit:** count choices with equal visual weight per decision point; flag > 1 primary CTA per view; time first-click on key tasks in testing.
**Pitfalls:** hiding necessary options behind extra clicks (adds steps and Fitts cost); applying the log curve to long *known* lists; treating a navigation menu as a single decision.

## 4. Miller's law
**Statement:** "The average person can only keep 7 (plus or minus 2) items in their working memory." — lawsofux.com/millers-law
**Source:** G. A. Miller (1956), "The magical number seven, plus or minus two: Some limits on our capacity for processing information", *Psychological Review* 63(2). Later work (N. Cowan 2001, *Behavioral and Brain Sciences* 24(1)) puts capacity nearer **4 ± 1 chunks**.
**The misuse:** 7±2 is about *holding items in memory without them in view*, not about how many items may be *shown*. It is **not** a rule that menus, tabs or nav bars must have ≤ 7 items — visible items are recognised, not recalled. lawsofux: "Don't use the 'magical number seven' to justify unnecessary design limitations."
**What it actually supports — chunking** ("individual pieces of an information set are broken down and then grouped together in a meaningful whole", lawsofux.com/chunking):
- Format long strings: phone `694 123 4567`, IBAN in groups of 4, OTP `482 913`.
- Group form fields under headings; group settings into sections.
- Don't make users carry information across screens (order number, codes, previous choices) — show it where it is needed.
**Bad → good:** a 16-digit card number in one unformatted field and a confirmation screen that asks the user to remember a code from the previous step → auto-spaced `4242 4242 4242 4242`, code shown with a copy button on the step that needs it.
**Audit:** find every place the user must remember something from another screen (recall vs recognition); check long numbers/codes are chunked; check grouping in long forms.
**Pitfalls:** cutting a 12-item nav to 7 by burying important items; citing "7±2" in design reviews as authority; ignoring that capacity varies with expertise.

## 5. Doherty threshold
**Statement:** "Productivity soars when a computer and its users interact at a pace (<400ms) that ensures that neither has to wait on the other." — lawsofux.com/doherty-threshold
**Source:** W. J. Doherty & A. J. Thadani (1982), "The Economic Value of Rapid Response Time", published by IBM (lawsofux cites it as *IBM Systems Journal*, 1982) — productivity research on mainframe interactive response, arguing for sub-400ms instead of the then-standard 2 seconds. It is a productivity finding for system response, not a perceptual constant.
**In practice:** respond to every input within 400ms with *something* — the result, or visible acknowledgement. Rule-of-thumb limits (Nielsen/Card): ~100ms feels instant, ~1s keeps flow, ~10s loses attention.
**Rules:**
- Acknowledge input ≤ 100ms (pressed state, optimistic UI); show result or progress ≤ 400ms.
- Optimistic updates for likely-successful actions (like, toggle, reorder) with rollback on error.
- Skeletons for layout-known loads > ~300ms; spinner only after ~300–500ms delay (avoid flash); determinate progress for > ~2–4s.
- Animations covering a wait must not extend it — motion ≤ the wait, never padding on top.
**Bad → good:** "Save" disables for 1.2s with no feedback → button shows pressed state instantly, "Saved" tick optimistic, error toast + revert if the request fails.
**Audit:** DevTools Performance → INP (Core Web Vitals "good" ≤ 200ms); throttle to Fast 4G/4× CPU and time click→visible change for core actions; flag any > 400ms without feedback.
**Pitfalls:** fake progress that lies; long decorative transitions on every route; quoting 400ms as a hard perceptual limit (it is a productivity target); lawsofux also notes deliberate delay can raise perceived value — use that only where trust truly benefits, never to slow routine work.

## 6. Postel's law (robustness principle)
**Statement:** "Be liberal in what you accept, and conservative in what you send." — lawsofux.com/postels-law
**Source:** Jon Postel, RFC 761 (TCP), Jan 1980, §2.10 "Robustness Principle": "be conservative in what you do, be liberal in what you accept from others." Critique for protocols: RFC 9413 (2023) "Maintaining Robust Protocols".
**In practice (forms):** accept the many ways people type a value, normalise it, store and display one canonical format, and tell users plainly when something genuinely can't be understood.
**Rules:**
- Phone: accept spaces, dashes, dots, brackets, `+30`/`0030`; strip and store E.164 (`+302101234567`). Use `type="tel" autocomplete="tel"`.
- Dates: prefer a date picker *plus* typed input; accept `7/12/2026`, `07-12-2026`, `7 Dec 2026` per locale; display one unambiguous format (`7 Δεκ 2026` / `7 Dec 2026`). Never guess between DD/MM and MM/DD silently — use locale or show the parsed result.
- Trim whitespace, ignore case in emails/codes, accept pasted values with separators (card numbers, IBAN, OTP).
- Names: no "invalid character" errors for apostrophes, hyphens, accents, Greek/Unicode, single-word names.
- Output strict: consistent formats, consistent error message shape, predictable API responses.
**Bad → good:** "Phone must be 10 digits, no spaces" error on `210 123 4567` → field accepts it, shows `+30 210 123 4567` on blur.
**Audit:** for each input, paste 5 real-world variants (spaces, dashes, leading/trailing space, uppercase, local vs international); count rejections that a normaliser could have handled; check `inputmode`/`autocomplete` attributes.
**Pitfalls:** being "liberal" by silently accepting wrong data (ambiguous dates, truncated numbers) — forgiveness must be lossless or confirmed; liberal acceptance on security inputs (passwords are not normalised beyond what the policy states; never strip characters); server must validate strictly regardless of the client.

## 7. Jakob's law
**Statement:** "Users spend most of their time on other sites. This means that users prefer your site to work the same way as all the other sites they already know." — lawsofux.com/jakobs-law
**Source:** Jakob Nielsen (Nielsen Norman Group), "Jakob's Law of Internet User Experience" (popularised from his Alertbox column, 2000).
**In practice:** conventions are free learning. Logo top-left links home, cart top-right, search with a magnifier, underlined/colour links, primary button at the end of the form, ✕ top-right of a modal (web), swipe-back on mobile.
**Rules:**
- Use platform and genre conventions for navigation, forms, checkout, icons and gestures unless testing proves a gain.
- Novel patterns go where the product differentiates, not in plumbing (login, settings, payment).
- When redesigning, let users keep the familiar version for a limited time (lawsofux takeaway) and migrate gradually.
**Bad → good:** custom hamburger that opens from the right with unlabeled icons on desktop → visible top nav with text labels, standard order.
**Audit:** compare key patterns against 3–5 leading sites/apps in the same category; list every deviation and the evidence that justifies it.
**Pitfalls:** "everyone does it" copying of bad conventions (dark patterns are conventional too); freezing innovation where convention is weak; conventions differ across platforms and locales.

## 8. Frequency of use
**Statement:** not a lawsofux entry — a design principle: **the more often an action is used, the closer, larger and more visible it should be; rare actions move behind progressive disclosure.** It combines Fitts (cost per use × uses) with Hick (fewer visible choices) and the 80/20 Pareto principle (lawsofux.com/pareto-principle).
**Source:** progressive disclosure — Jakob Nielsen, "Progressive Disclosure" (Nielsen Norman Group, 2006; not re-fetched); Apple's "show the common path first, advanced options one level deeper" (`apple-design` §16).
**Rules:**
- Rank actions by usage (analytics, task frequency in research). Top 1–3 → visible, primary placement, large target; next tier → overflow menu/toolbar; rare → settings or "Advanced".
- Provide accelerators for experts: keyboard shortcuts, recent items, defaults that remember the last choice.
- Frequent actions get no decorative animation (see `emil-design-eng` frequency table).
- Rare but critical/destructive actions: findable, never adjacent to frequent ones.
**Bad → good:** email client with Archive and "Report phishing" given identical toolbar weight → Archive/Reply large and first; Report in the overflow menu; "Delete account" under Settings → Account.
**Audit:** pull click/usage data per action; plot frequency vs prominence (size × position); flag frequent-but-hidden and rare-but-prominent items.
**Pitfalls:** hiding things so deep they're undiscoverable (progressive disclosure needs a visible entry point, usually one level); ranking by business wish instead of user frequency; ignoring that new users and experts have different frequencies.

---

## Conflicts between laws

| Tension | Resolve by |
| --- | --- |
| **Hick vs frequency of use** — fewer choices vs exposing frequent actions | Expose the top 1–3 frequent actions; collapse the long tail. The goal is fewer *unneeded* choices, not fewer frequent ones. |
| **Fitts vs density** — big targets vs information-dense tables/dashboards | Keep visual density, enlarge *hit areas* (padding, row-level click, pseudo-element). Use `pointer: coarse` to scale up on touch; never below 24px AA. |
| **Fitts vs safety** — near and big vs accidental destructive taps | Distance and smaller weight for destructive actions plus undo/confirmation; frequent ≠ dangerous. |
| **Jakob vs differentiation** — convention vs a better new pattern | Innovate only where it is the product's value; A/B or usability-test it; keep an escape to the familiar. |
| **Hick vs Miller-chunking** — fewer steps vs smaller chunks per step | Chunk within a page (sections) before adding pages; each extra step costs time and drop-off. |
| **Doherty vs animation** — instant response vs smooth transitions | Feedback first (≤ 100ms), motion runs alongside, never delays the result; frequent actions get no transition. |
| **Postel vs data integrity** — forgiving input vs correctness | Normalise losslessly, confirm ambiguity visibly, validate strictly on the server. |
| **Progressive disclosure vs discoverability** | One level deep, labelled entry point ("More options", "Advanced"), searchable settings. |

## Audit checklist

- [ ] Primary action per view is the largest, nearest target on the main path (Fitts).
- [ ] All targets ≥ 24×24 CSS px or meet the spacing exception (WCAG 2.5.8 AA); touch targets aim for 44×44 px / 44pt / 48dp.
- [ ] Icon buttons have padded hit areas; whole rows/cards clickable where they act as one link.
- [ ] Destructive actions are separated from frequent ones.
- [ ] One primary CTA per decision point; recommended option highlighted; long lists sorted/searchable (Hick).
- [ ] No design decision justified by "7±2"; long codes/numbers chunked; nothing must be remembered across screens (Miller).
- [ ] Every input acknowledged ≤ 100ms, result or progress ≤ 400ms; INP ≤ 200ms (Doherty).
- [ ] Inputs accept common variants (spaces, dashes, case, pasted separators) and normalise; ambiguous dates confirmed; server validates (Postel).
- [ ] Navigation, forms, checkout and icons follow platform/category conventions; deviations have evidence (Jakob).
- [ ] Actions ranked by real usage; frequent ones prominent, rare ones one level deep with a visible entry point (frequency of use).
- [ ] Findings cite the law *and* observed or measured evidence (screenshot, measurement, analytics, test clip) — not the law alone.

## Sources verified (2026-12-07)
lawsofux.com pages: fittss-law, hicks-law, millers-law, chunking, doherty-threshold, postels-law, jakobs-law, index (no frequency-of-use entry). W3C Understanding SC 2.5.8 and SC 2.5.5. Apple HIG Accessibility (control size table). Android Developers "Make apps more accessible" (48dp). RFC 761 §2.10. Paper citations for Fitts, Hick, Hyman, Miller, Cowan, Doherty & Thadani, Nielsen are bibliographic and were not re-fetched.
