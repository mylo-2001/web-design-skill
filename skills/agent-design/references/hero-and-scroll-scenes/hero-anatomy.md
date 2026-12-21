# Hero anatomy — the ten parts of a static hero

`heroes.md` covers how a hero *moves*. This file covers what a hero is *made of*, part by part, so a hero is
right before any animation is added. What a hero should *say and show* for each kind of business is in `heroes-by-job.md`. Each part: what it is → rule → check. Where another skill owns the detail,
it says so instead of repeating it.

**1. Header** — the bar above the hero (logo, menu, cart, search, language).
Rule: the header and the hero read as one composition: either the header sits *on* the hero (transparent, text
colour chosen for the image behind it, turning solid on scroll) or *above* it (solid), never a solid bar plus a
second bar (announcement strip) plus a tall hero that together push the headline below the fold. Count what is
stacked above the headline: announcement strip + header + hero padding ≤ about a quarter of the viewport height.
Check: on a 1280×720 laptop and a 390×844 phone the headline and the CTA are visible without scrolling.
Related: section-aware header (`design-terms` #182), hide-on-scroll (#93).

**2. Eyebrow** — the small label above the headline (category, collection, season).
Rule: use one only when it adds information the headline lacks (e.g. "Νέα συλλογή · Χειμώνας"); never a
generic restatement of the page name, and not above every section of the page. Short (≤ 4 words), tracked
caps or small caps, quieter than the headline.
Owner of the warning: `design-terms` #328 (overused eyebrows) and #339 (pills above the headline).

**3. Declutter** — remove everything that does not help the first decision.
Rule: a hero carries ONE message: headline, one supporting line, one primary action (a secondary text link is
fine). Move badges, trust icons, second CTAs, watermarks, carousels-of-messages and scroll hints out of the
hero. A rotating slideshow of several messages counts as clutter: people read the first slide only.
Check: cover the image — can you say in one sentence what the page offers and what to click?

**4. Typeface** — the face used for the hero headline.
Rule: the display face must contain every script the headline is written in (Greek sites: Greek glyphs,
including accented capitals and final sigma). A face without them silently falls back to a system font, and
only the Latin words get the brand face. Verify, don't assume: load the font with the script's subset
(`unicode-range` covering U+0370–03FF and U+1F00–1FFF for polytonic) and measure that Greek text actually uses
it. Pair at most two families (display + text); weights and italics come from the same families.
Related: x-height matching for fallbacks (`design-terms` #4).

**5. Font size** — the headline's size and how it scales.
Rule: fluid with `clamp(min, preferred vw/cqi, max)` so it never wraps into one-word lines on phones or turns
into a billboard on wide screens; headline 2–3 lines at most, `text-wrap: balance` (#71), tighter tracking for
large sizes (#2), leading 1.05–1.2 (#3). All-caps headlines need extra tracking and a smaller size than
lowercase to read the same. Greek all-caps drop their accents (CSS `text-transform: uppercase` does this
correctly only when `lang="el"` is set).
Check: longest headline at 320 px wide — no single word on a line, nothing overflowing.

**6. Imagery** — the photo or video behind or beside the headline.
Rule: one image that shows the actual product or work, composed with empty space where the text sits (or the
text moves to a side panel). Text over an image gets a scrim or a darker/lighter area so it passes 4.5:1 on the
*worst* part of the image (#38). Serve sized variants (`srcset`), `fetchpriority="high"` on this one image
only, explicit dimensions/aspect-ratio (no layout shift, #10). Art-direct with `<picture>` for portrait phones
instead of cropping the landscape image blindly.

**7. Layout** — where text and image sit relative to each other.
Rule: choose by the image: full-bleed with text in its calm area; split (text column + image column, stacks on
mobile); or text-first (large type, small image). Same pattern across page types of a site; secondary pages
(cart, FAQ, account, legal) get a compact title band, not the full hero — a cart page's job is the cart.
Check: on inner pages, the first actionable element (cart lines, form, filters, product grid) is above the fold.

**8. Preloader** — a screen shown before the page.
Rule: no preloader gates content (rule 1 of this skill). The only acceptable intro is a brand moment
≤ ~1 s that plays over content that is already rendered, once per session, skippable by any input, skipped
under reduced motion, and never stacked with other overlays (cookie banner, newsletter or offer popup) —
on first visit decide one order: content → consent → nothing else in the first seconds.
Related: brand loader (`design-terms` #108).

**9. Text reveal** — the headline animating in.
Rule: reveal decorates text that is already in the DOM and readable: masked lines sliding up (#54), words
staggered (#17), short, once. The final state is the static state; reduced motion → no reveal. Never letter-by-
letter on long sentences, never per-word fades on body copy, and never on every section (#342).
Recipe: `heroes.md` → bold typography reveal.

**10. Media switch** — the hero image/video changes (slideshow, per-collection imagery, hover-to-change).
Rule: a switch must be user-driven or clearly controllable: visible pause/play for any autoplay (WCAG 2.2.2,
`design-terms` #146), prev/next and position that are real buttons, crossfade not slide-and-bounce, preload the
next image only. The headline stays the same while the media changes — swapping the message per slide is
the slideshow problem from part 3. Hover-driven switches (link list → image) follow the hover-reveal list (#175).

---

**Review order:** typeface (4) → header + layout (1, 7) → declutter (3) → imagery (6) → font size (5) →
eyebrow (2) → then motion: preloader (8), text reveal (9), media switch (10).
