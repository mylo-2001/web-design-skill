# Typography library: fonts, pairings, picks by site type, size scale, Greek check

Fonts and pairings from the author's own notes. The **Greek** column is not from the notes: it comes
from the Google Fonts subsets in `ui-ux-pro-max/data/google-fonts.csv` (`greek` / `greek-ext`). It corrects two
points of the notes: **Lato has no Greek** (the notes list it without a warning), and **Syne does have Greek** (the
notes mark it as needing a fallback). Craft rules for setting type (tracking, leading, line length, tabular numbers,
widows) are in the Typography section of SKILL.md; this file is about *which* font.

## Rule for bilingual (Greek / English) sites
- Check the Greek column first. A font without Greek makes the browser fall back to another face mid-word, with a
  different x-height and weight: the line looks broken.
- If a display font has no Greek, pair it with a Greek-capable font for Greek pages via `:lang(el)` or
  `unicode-range`, matched by x-height and weight. Never let the fallback be the system font by accident.
- Load the `greek` subset only where needed (`&subset=` or `unicode-range`), and `font-display: swap` with a
  metric-matched fallback (`size-adjust`) so the swap does not shift layout (#10).

## The 44 fonts

### A. Modern sans serif (sites, SaaS, e-shops, dashboards, corporate)
| Font | Character | Use | Greek |
|---|---|---|---|
| Inter | modern, clean | websites, SaaS | yes (+ext) |
| Manrope | premium, modern | corporate, e-shops | yes |
| Roboto | neutral, professional | applications | yes (+ext) |
| Open Sans | friendly, clean | business sites | yes (+ext) |
| Lato | elegant, neutral | corporate | **no** |
| Source Sans 3 | professional | content-heavy sites | yes (+ext) |
| Noto Sans | universal | multilingual sites | yes (+ext) |
| IBM Plex Sans | technical, corporate | app UI, dashboards | yes |
| Fira Sans | technical, modern | developer platforms | yes (+ext) |
| Ubuntu | friendly, geometric | technology, startups | yes (+ext) |

### B. Modern and geometric (startups, portfolios, creative agencies)
| Font | Character | Use | Greek |
|---|---|---|---|
| Space Grotesk | futuristic | tech, AI | **no** |
| Syne | experimental | creative agencies | yes |
| Sora | geometric | SaaS, startups | **no** |
| Outfit | modern, minimal | landing pages | **no** |
| Rubik | rounded, friendly | e-commerce | **no** |
| Comfortaa | soft, rounded | lifestyle | yes |
| Advent Pro | condensed, tech | technology | yes |
| Commissioner | modern, versatile | corporate | yes |

### C. Serif: luxury and editorial (premium, architecture, fashion, perfume, hotels)
| Font | Character | Use | Greek |
|---|---|---|---|
| GFS Didot | classic luxury | luxury, fashion | yes (+ext) |
| EB Garamond | editorial, elegant | premium brands | yes (+ext) |
| Literata | sophisticated | editorial sites | yes (+ext) |
| Alegreya | literary, classic | blogs, publications | yes (+ext) |
| Noto Serif | professional serif | corporate, content | yes (+ext) |
| Cardo | classical | editorial | yes (+ext) |
| Gentium Plus | traditional | publishing | yes (+ext) |

### D. Monospace (code, terminals, security dashboards, technical data)
| Font | Character | Use | Greek |
|---|---|---|---|
| JetBrains Mono | developer | code editors | yes |
| IBM Plex Mono | technical | dashboards | **no** |
| Roboto Mono | minimal | technical data | yes |
| Fira Mono | developer | programming UIs | yes (+ext) |

Also used in the pairings: Alegreya Sans, Didact Gothic, Source Serif 4 (all with Greek).

### E. Sixteen for websites (list of 2026-12-25)
Fifteen new ones; the sixteenth, Space Grotesk, is in table B. **Only Inter Tight has Greek.** Checked on 2026-12-25: Google Fonts metadata for
the Google ones, the font files themselves for the two from Fontshare (2 and 4 stray Greek signs, no alphabet).

**For text and interface**
| Font | Character | Use | Greek | Weights | From |
|---|---|---|---|---|---|
| Onest | calm, slightly round | apps, shops | no (Cyrillic yes) | 100–900, variable | Google |
| Instrument Sans | crisp, a little narrow | product pages, UI | no | 400–700 + italic, width 75–100 | Google |
| Mulish | light, rounded geometry | services, wellness | no (Cyrillic yes) | 200–1000 + italic | Google |
| General Sans | even, neutral | studios, products | no | 200–700 + italic | Fontshare |
| Satoshi | geometric, friendly | startups, portfolios | no | 300–900 + italic | Fontshare |
| Host Grotesk | plain with small quirks | tools, SaaS | no | 300–800 + italic | Google |
| Schibsted Grotesk | newspaper voice | news, magazines | no | 400–900 + italic | Google |
| Inter Tight | Inter with tighter spacing | headings beside Inter | **yes** | 100–900 + italic | Google |
| Geist | technical, exact | developer tools, dashboards | no (Cyrillic yes) | 100–900 + italic | Google |

**For headlines**
| Font | Character | Use | Greek | Weights | From |
|---|---|---|---|---|---|
| Funnel Display | round, flowing joints | headlines of young brands | no | 300–800 | Google |
| Bricolage Grotesque | odd, narrow when large | posters, culture | no | 200–800, optical size, width 75–100 | Google |
| Chakra Petch | square, cut corners | games, motorsport | no | 300–700 + italic, static | Google |
| Unbounded | very wide, round | a short word, never a sentence | no (Cyrillic yes) | 200–900 | Google |
| Instrument Serif | narrow, elegant | one big headline | no | 400 + italic only | Google |
| Italiana | thin, inscriptional | perfume, weddings, from 40 px up | no | 400 only | Google |

- The Google ones are open source (OFL) and can be hosted on your own server. **Satoshi and General Sans** come from Fontshare
  under its own licence, which could not be read here (the page needs a browser): the user reads it before they go on a client site.
- Instrument Serif in italic for one word, Bricolage and Space Grotesk are seen on very many AI-made pages (#326–#343). Take them when the
  brand gives a reason, not because they are on a list.
- For a Greek page: Onest, Mulish, Geist, Host Grotesk → Manrope or Commissioner; Satoshi, General Sans → Manrope; Schibsted → Inter
  Tight; Instrument Serif, Italiana → GFS Didot or EB Garamond; Unbounded → Syne; Chakra Petch → Advent Pro. The Greek face gets the
  headline and the body, not only the missing letters.

## 26 pairings (headings · body/UI)
A pairing works when the two faces share proportions (x-height, width) and differ in one clear trait (serif vs sans,
or weight). "Greek" = both faces have Greek.

| # | Headings | Body / UI | Best for | Greek |
|---|---|---|---|---|
| 01 | Manrope | Inter | modern websites | yes |
| 02 | Inter | Source Sans 3 | SaaS | yes |
| 03 | GFS Didot | Manrope | luxury brands | yes |
| 04 | EB Garamond | Inter | editorial | yes |
| 05 | Literata | Fira Sans | publishing | yes |
| 06 | Alegreya | Alegreya Sans | cultural sites | yes |
| 07 | Noto Serif | Noto Sans | multilingual | yes |
| 08 | IBM Plex Sans | IBM Plex Mono | app UI / tech | mono has none: use JetBrains Mono for Greek data |
| 09 | Space Grotesk | Inter | AI / technology | headings none |
| 10 | Sora | Inter | SaaS | headings none |
| 11 | Roboto | Roboto Mono | technical | yes |
| 12 | Lato | Source Sans 3 | corporate | headings none |
| 13 | GFS Didot | Didact Gothic | luxury / editorial | yes |
| 14 | EB Garamond | Alegreya Sans | premium | yes |
| 15 | Ubuntu | Noto Sans | business | yes |
| 16 | Comfortaa | Ubuntu | lifestyle | yes |
| 17 | Inter | Noto Serif | content platforms | yes |
| 18 | Manrope | Noto Serif | modern luxury | yes |
| 19 | Source Sans 3 | Source Serif 4 | editorial | yes |
| 20 | Fira Sans | Fira Mono | developer tools | yes |
| 21 | Inter Tight | Inter | products, dashboards | yes |
| 22 | Schibsted Grotesk | Source Serif 4 | news, magazines | headings none |
| 23 | Bricolage Grotesque | Instrument Sans | culture, events | none |
| 24 | Italiana | Mulish | perfume, weddings | none |
| 25 | Unbounded | Onest | music, sport | none |
| 26 | Geist | JetBrains Mono | developer tools | headings none |

## Picks by site type (headings · body)
| Site | Headings | Body | Note |
|---|---|---|---|
| Luxury e-shop | GFS Didot | Manrope | |
| Fashion e-shop | EB Garamond | Inter | |
| Candle / perfume store | EB Garamond | Manrope | |
| Car rental | Manrope | Inter | |
| Construction company | Manrope | Inter | |
| Architecture | GFS Didot | Manrope | |
| Agriculture | Manrope | Noto Sans | |
| AI platform | Space Grotesk | Inter | Greek headings need a fallback (e.g. Manrope) |
| Cybersecurity | IBM Plex Sans | Inter | |
| app UI system | Inter | Inter | tabular numbers on (#8) |
| SaaS platform | Manrope | Inter | |
| Fintech | Inter | IBM Plex Sans | |
| Real estate | GFS Didot | Manrope | |
| Portfolio | Manrope | Inter | |
| Blog / magazine | Literata | Fira Sans | |
| Gaming | Sora | Inter | Greek headings need a fallback |
| Corporate | Manrope | Source Sans 3 | |
| Creative agency | Syne | Inter | Syne has Greek |
| Online marketplace | Inter | Inter | |
| Dashboard | Inter | Inter | |

**A core library of five** that covers almost every project: Manrope (modern, premium), Inter (almost any UI),
GFS Didot (luxury), EB Garamond (editorial, elegant), IBM Plex Sans (technical, corporate). All five have Greek.

## Type scale: one base, the rest by a ratio (#736)
Use it when a page has no sizes yet, or when its headings look flat.

1. **Pick one base size**, the reading text: 16 px (`1rem`).
2. **Go up by multiplying by 1.5**: 16 → 24 → 36. The next step is 54, for a hero.
3. **Go down in small steps**: 16 → 13 → 11. Dividing by 1.5 would give 10.7 at once, which is too small to read.
4. **Give each size a job** and use no size outside the list. Five are enough for most pages.

| Step | Size | Job |
|---|---|---|
| xl | 36 px, `2.25rem` | page title |
| lg | 24 px, `1.5rem` | section title |
| base | 16 px, `1rem` | reading text, form fields |
| sm | 13 px, `.8125rem` | captions, dates, help text |
| xs | 11 px, `.6875rem` | short decorative labels only |

**The mistake it fixes:** sizes such as 20, 18, 16, 15 and 14 on one page. Neighbours differ by 1 or 2 px, so the eye
sees no order and the page looks unplanned. Two levels must differ clearly, in size or in weight and colour.

```css
:root { --text-xs: .6875rem; --text-sm: .8125rem; --text-base: 1rem; --text-lg: 1.5rem; --text-xl: 2.25rem; }
h1 { font-size: var(--text-xl); line-height: 1.1; }
h2 { font-size: var(--text-lg); line-height: 1.2; }
```

- **Ratio by job:** 1.2–1.25 for dashboards and dense tables, 1.5 for sites and articles, more only for a few big words
  (#319). On phones use a smaller ratio for the large steps, or `clamp()`.
- Text that people need (prices, terms, errors, labels of fields) stays at 12 px or more. Form fields stay at 16 px: iOS
  zooms the page into smaller ones.
- The table below gives starting sizes per element. When a project follows a scale, the nearest step of the scale wins.
- An approved design system keeps its own sizes.
- Before and after on one page: `references/design-terms/demos/type-scale.html`.

## Starting size scale (desktop)
| Element | Size | Weight |
|---|---|---|
| Hero heading | 64–80 px | 700 |
| H1 | 48–64 px | 700 |
| H2 | 36–44 px | 600 |
| H3 | 24–30 px | 600 |
| H4 | 20–24 px | 600 |
| Body | 16–18 px | 400 |
| Navigation | 14–16 px | 500 |
| Buttons | 14–16 px | 600 |
| Product name | 16–20 px | 500 |
| Product price | 18–24 px | 700, tabular numbers |
| Small labels | 12–13 px | 500 (never thinner at this size) |

On mobile, scale the large steps with `clamp()`, e.g. hero `clamp(2.5rem, 6vw + 1rem, 5rem)`, H2
`clamp(1.75rem, 2.5vw + 1rem, 2.75rem)`; body stays 16–18 px. Big Greek capitals need extra tracking and no tonos. CSS
`text-transform: uppercase` can drop the tonos only when `lang="el"` is set, and not every browser does it: check in
each target browser, or write capitals without tonos in the source.

### Mobile → desktop starting points (Web Design Atlas)
| Role | Mobile → desktop | Line height | Check |
|---|---|---|---|
| Display | 40 → 88 px | 1.08–1.16 | Greek accents and whole words not clipped; above 80 px only for short headlines |
| H2 | 28 → 48 px | 1.15–1.25 | smaller gap to its own text than to the previous block |
| H3 | 21 → 28 px | 1.25 | same rank inside and outside cards |
| Body | 16 → 19 px | 1.5–1.7 | about 50–75 characters where they fit |
| Price | 20 → 30 px | 1.2 | `tabular-nums`, one unit |
| Label | 14 → 16 px | 1.4 | visible when the field is filled |

Set them in `rem` (base 16 px). Load only the critical face early, WOFF2, with fallback metrics matched. Do not force
capitals on long Greek sentences. One family for Greek, Latin, euro and digits is the safe start: Noto Sans, Noto Serif.

## Greek test before choosing a font
Set these lines in the candidate font at body and heading size:
- English: *Built to outperform. Designed for the future.*
- Greek: *Σχεδιασμένο για να ξεχωρίζει. Δημιουργημένο για το μέλλον.*
- Greek with special characters: *Ξεχωριστή ποιότητα, έξυπνη ανάπτυξη και ασφάλεια.*
- Units, euro and rare accents: *Άμεση κράτηση · ΐ ΰ ς · Έργα Η/Μ · 1.234,56 € · 45 MW*

Check: Greek capitals and lower case, tonos and dialytika (ΐ ΰ ϊ ϋ), final sigma (ς), and Greek with English on the
same line (same x-height, no fallback face).

## Where to find fonts
Google Fonts (free, web licence), Fontshare (free modern display faces for branding), Fontpair (pairing ideas),
Typewolf (type on real sites). Check the licence and the Greek subset of every non-Google face before use.
