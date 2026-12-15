# From brief to delivered page

How to read the brief, choose between two page routes, write the content, and check the result. The **style** is still
chosen with the fit matrix in `styles.md`; this file decides the **route**: what the page promises, in what order, and
what it is measured by. Source: the Web Design Atlas (2026-12-15). Scores, sizes and budgets are design
heuristics to test, not measurements of users.

## Contents
- 1. The brief
- 2. Two routes and the score
- 3. Pick the parts
- 4. Content before layout
- 5. Grid and breakpoints
- 6. Component checks
- 7. Speed and discovery
- 8. Diagnosis table
- 9. Measurement
- 10. Delivery check
- 11. Ready-made request

## 1. The brief

**One line first:** «Ο [επισκέπτης] θέλει [εργασία] αλλά διστάζει επειδή [εμπόδιο]. Δείξε [τεκμήριο] ώστε να κάνει
[ενέργεια]». Mark what is an assumption. Never invent reviews, customers, discounts, free slots, measurements,
addresses or prices.

**Fields:** sector / audience / country and language / task / main objection / evidence / available images / visual
identity / technical environment / what is asked for / KPI. Fill low-risk gaps with sensible temporary values and mark them.

**Start from the last click and work back to the headline.** If the goal is a good quote request, list what sales needs
for a first assessment. If it is a purchase, secure price, available variant and delivery first. If it is research,
give a comparison, a sample or a technical file without a needless sign-up.

| Intent | Uncertainty or product | Route |
|---|---|---|
| high | low | straight to the action, few fields |
| high | high | compatibility, terms or proof of fit first, commitment after |
| low | visual product | curated collection, easy saving |
| low | complex product | small working example, then documentation |
| two audiences | | one shared promise only if they have the same problem; otherwise a clear fork in their own words |
| returning | | restore choices, scroll, sorting and the open step where suitable; protect personal data |

**Page inventory:** for each page write its entrance, question, unique content, evidence, destination, and what happens
if something fails. **In an audit** sort findings into blocks the task / serious friction / aesthetic, each with steps to
reproduce, effect, fix and re-check.

**An existing product:** adopt its tokens, components, content and stack first. Do not replace the product when one
section was asked for.

## 2. Two routes and the score

Make two distinct routes: **A** for speed and decision, **B** for exploration and experience. Drop, before scoring, any
that shuts out the keyboard, hides essential terms, or needs material that does not exist and has no alternative.

Score 0–5 and multiply: match to intent ×6 · clarity ×5 · trust ×3 · mobile ×3 · performance ×2 · identity ×1 (maximum
100). On a tie take the one that is simpler to maintain. Give the user a short reason.

## 3. Pick the parts

Sector first (`sectors.md`), then: **H** for the promise, **N** for finding, **F** for the last open need, **P** only for a
real wait in that region (default P000, no page cover). If the footer family is an addition, the contact and policy base
is still there. Codes are an index, not a ranking. For a small change open only the file concerned.

Three frames before detail: first contact, proof, decision. **Look at them in greyscale:** if the headline does not stand
out, fix scale or space before adding colour. Use **one motif in three places** (for an EPC company: drawing numbers in
the project captions, the sections and the footer).

## 4. Content before layout

Write the H1, one value sentence, a CTA that describes the next step, the evidence, the common objection and its answer.
Design from the smallest viewport. Add one gesture that belongs to the brand. Then remove gradients, glass, stickers,
pills, repeated boxes and decoration that add no meaning (`design-terms` #326–#343).

**If only a concept is asked for,** still give real proportions, real copy, photo directions and the mobile version.
**If a build is asked for,** deliver working files in the project's stack with actions, URLs, forms and all states
connected; name demo data and missing backend parts openly.

## 5. Grid and breakpoints

- 4 / 8 / 12 columns with 16 / 24 / 48 px margins; main composition up to 1280 px, narrower reading column. Spacing
  scale: `design-terms` #544 (the atlas adds 128). Type sizes: `references/design-terms/typography-library.md`.
- Break the layout when the **content** is squeezed, not at a device name. A card in a sidebar may need a container query
  earlier than the page does.
- Test 320, 375, 430, 768, 1024, 1440 and 1920 px, landscape, 200 % zoom and reflow at 320 CSS px. Never hide an error
  with a global `overflow-x: hidden`.
- Stress content: a long email, a long Greek compound title, a six-digit price, a missing photo, a large cart.

## 6. Component checks

Held elsewhere and not repeated: labels and errors (`design-terms` #41, #42), hit area (#12, `ux-laws`), focus and
dialogs (`frontend-a11y`), empty states (#47), skip link (#482), motion values (`emil-design-eng`). The atlas adds:

- **Lists have eight states:** default, loading, empty, zero results, partial, offline, error, success. An empty account
  needs a first action, zero results a filter to change, a system error a retry.
- **Card:** one main link, a separate favourite button, no interactive element inside another.
- **Focus** is never covered by a sticky element.
- **Forms** keep safe values after a failure; a temporary error never deletes the person's work.
- **Checkout:** choices can be checked and corrected before commitment; final price, quantity, time and terms stay
  visible. No charge appears after the last click (#546).
- **Motion chain:** trigger → visible change → end → cancel → reduced motion. A button works before its animation ends.
  No text starts invisible when JS is missing.

## 7. Speed and discovery

- Main content in the HTML, a clear title per page, descriptive links, correct `lang`, canonical where needed, `hreflang`
  only for truly equivalent translations. Structured data only for visible, verified facts.
- Decide indexing of filters and variants, redirects for old URLs, a useful 404. Test the link preview, and sharing a URL
  with a variant selected.
- Images: dimensions or `aspect-ratio`, `sizes` and `srcset` that follow the columns, AVIF/WebP with a fallback. Never lazy-load the
  likely LCP image; `fetchpriority="high"` only where justified. Chat, maps, video and 3D wait until needed. Split code
  per route, and measure before adding a dependency.
- Core Web Vitals at the 75th percentile, phone and desktop apart: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Record field and
  lab results separately. Without user data, say that the field is unconfirmed.

## 8. Diagnosis table

| Problem | Look first at | Then |
|---|---|---|
| Slow LCP | when the resource is discovered and when it is painted | put the image in the HTML, remove the entrance mask, measure again |
| Slow INP | long tasks on filter or click | split the work, update the UI at once, repeat the interaction |
| High CLS | photos, fonts, banners | reserve the space, check a cold load |
| Checkout abandoned | the step and the error codes | try the final cost earlier, check cancellations too |
| Weak leads | which requests are rejected and why | explain the scope before the form, measure quality |
| 3D hardly used | opens, time to ready, errors | try static views, compare task completion |

## 9. Measurement

- Event names stay consistent. Shop: `view_item → select_variant → add_to_cart → begin_checkout → purchase`. B2B:
  `case_view → rfq_start → rfq_submit → qualified_lead`. SaaS: `demo_run → signup → first_success`.
- Send variant id, position and device type only where allowed. Never email, names, free text or private files. Remove
  duplicate successes.
- Before an experiment state the denominator, period and unit of analysis. One real change at a time, one main KPI, one
  guard metric (returns, failures). Never claim a conversion gain that was not measured.

## 10. Delivery check

- [ ] Main route walked by touch and by keyboard alone: Tab, Shift+Tab, Enter, Space, Escape, Back. Announcements heard in a screen reader.
- [ ] Slow network, offline, timeout, stale response, double click, expired choice, empty result, failed image, WebGL
      off, reduced motion. The loader always leaves.
- [ ] Titles, spelling, licences, real destinations, forms in a test environment, prices and dates. No real orders for QA.
- [ ] Log: device, viewport, steps, expected, observed, pass / fail / untested, correction. Automated tests alone never
      prove full compliance.
- [ ] Report: choices and why, files or drawings, what was tested, what stays uncertain.

Sources for the technical criteria: [WCAG 2.2](https://www.w3.org/TR/WCAG22/) ·
[Disclosure navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) ·
[Core Web Vitals](https://web.dev/articles/vitals) · [LCP](https://web.dev/articles/optimize-lcp)

## 11. Ready-made request

When the user wants a prompt to give to another tool:

«Σχεδίασε responsive website για [brand] με στόχο [ενέργεια]. Σύγκρινε δύο κατευθύνσεις. Διάλεξε N/H/F και μόνο αν
χρειάζεται P. Δώσε ακριβές copy στα ελληνικά, παλέτα 60/30/10, typography, spacing, wireframe ανά breakpoint,
interaction states, motion με reduced εναλλακτική, απόφαση 3D με fallback και κριτήρια επιτυχίας. Υλοποίησε στο υπάρχον
stack και έλεγξε τη βασική διαδρομή, και με πληκτρολόγιο. Σήμανε όσα χρειάζονται πραγματικά εταιρικά στοιχεία· μην
επινοήσεις κανένα.»

For one sector, put under it that sector's brief from `sectors.md`, its palette row, and the four lines of its **Set**
with their family's implementation, mobile and caution notes.
