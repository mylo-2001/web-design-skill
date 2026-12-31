# Design styles - fit matrix and catalogue

## Contents
1. Fit matrix (how to score the shortlist)
2. Catalogue - clarity styles
3. Catalogue - soft / tactile styles
4. Catalogue - expressive styles
5. Catalogue - era and art styles
6. Pairing cheatsheet

## 1. Fit matrix

Score each candidate 1-5 on five axes, multiply by the weight, sum. Show the table to the user when they
are comparing options; otherwise score without presenting it (SKILL.md step 2).

| Axis | Weight | 5 means |
|---|---|---|
| Audience/goal fit | x3 | the style helps the user's main task (trust, buy, read, explore) |
| Brand fit | x2 | matches the tone the brand wants (serious, playful, premium, technical) |
| Content fit | x2 | survives the real content (long text, tables, photos, data) without fighting it |
| Accessibility & performance | x2 | easy to keep AA contrast, light runtime, works on mid-range phones |
| Build cost (inverse) | x1 | buildable with the existing stack in the time available |

Rule of thumb: a candidate scoring under 3 on accessibility/performance needs a named mitigation or is dropped.
Always include one "safe" option (clarity family) in the shortlist so the user can compare against a baseline.

## 2. Clarity styles (dashboards, B2B, institutions, documentation, e-commerce)

| Style | Signature | Best for | Avoid when | Build notes |
|---|---|---|---|---|
| **Minimalism** | lots of space, 1-2 colours, few elements, strong type | premium products, portfolios, focused landing pages | content is dense or the brand needs energy | spacing scale on 8px, max 2 font weights per family |
| **Swiss design** | strict grid, asymmetric layouts, big sans-serif type, flush-left, red/black/white | corporate, architecture, engineering, editorial data | brand wants warmth/playfulness; numbers and codes start to swallow the explanation | 12-col grid, Inter/Helvetica-like grotesk, numbered sections; recipe #1084 |
| **Neo-Swiss** | Swiss grid with extreme scale jumps, tight tracking, one flat colour, cropped type | studios, architecture, culture | long reading; warm brands | captions ≥ 12 px; recipe: `references/design-terms/effects-catalogue-xii.md` #630 |
| **Editorial** | magazine layout, serif headlines, pull quotes, varied column widths | content brands, reports, case studies, fashion, boutique hotels | short transactional flows; finding a product takes many steps | serif + sans pairing, generous line-height (1.6+), drop caps optional |
| **Bento grid** | rounded tiles of different sizes, each one idea | product features, dashboards, "what we do" sections | linear storytelling | CSS grid with `grid-template-areas`; tiles 16-24px radius; one accent tile |
| **Material design** | elevation, clear states, components with ripple | apps, admin panels, forms | luxury/editorial brands | follow a component library; elevation via shadow tokens |
| **Swiss editorial** | Swiss grid discipline + magazine reading: strict columns, flush-left grotesk, hairline rules, captions, lots of white | reports, case studies, engineering/architecture firms, annual reports | playful consumer brands | recipe: `references/design-terms/ui-styles.md` #353 |
| **Utilitarian** | dense clean rows, filters, units | SaaS, catalogues, B2B parts | everything looks equally urgent | one clear primary per view; tabular numbers |
| **Utilitarian label** | ruled lines, typewriter capitals, barcode, one loud orange | tools, coffee, streetwear, limited runs | luxury, health, long reading | 3 px rules, true numbers only; `references/design-terms/effects-catalogue-lx.md` #1417 |
| **Japandi** | one warm beige, tiny serif text, most of the page empty, soft light | care products, ceramics, tea, small hotels | many products, urgent offers | 15 px and 4.5:1 at least; search "japandi branding"; `references/design-terms/effects-catalogue-lx.md` #1415 |
| **Playful modular** | clean shapes, few tones, visual examples | education, creative tools | the cards turn into even noise | vary size and role of the modules (`design-terms` #312, #313) |
| **Flat** | no depth, solid colours, simple icons | infographics, onboarding, illustrations | premium positioning | strong colour system carries hierarchy |

## 3. Soft / tactile styles (consumer apps, fintech, wellness, SaaS marketing)

| Style | Signature | Best for | Avoid when | Build notes |
|---|---|---|---|---|
| **Glassmorphism** | frosted translucent panels over colourful backgrounds | SaaS heroes, overlays, cards over imagery | text-heavy panels; low-end devices (blur cost) | `backdrop-filter: blur(12-20px)` + 1px light border + solid fallback when unsupported; check contrast on the busiest background |
| **Liquid glass** | glass that refracts and bends light, glossy edges, motion-responsive highlights | premium product pages, OS-like UIs | accessibility-critical text | layered: blur + specular gradient + subtle displacement (SVG `feDisplacementMap` or shader); keep text on solid-ish layer |
| **Neumorphism** | soft extruded shapes from same-colour background, double shadows | small controls, music/smart-home UIs | anything needing strong contrast (fails AA easily) | use only for decorative surfaces; real buttons need a contrast border |
| **Soft UI** | gentle gradients, big radii, light shadows, pastel | wellness, onboarding, consumer SaaS | serious/technical brands | radius 16-28px, shadows with low alpha and large blur |
| **Warm minimal** | warm base, calm photos, clean forms | wellness, clinics | the soft palette drops the contrast | check muted text first; avoid the default cream look (`design-terms` #329) |
| **Tactile** | matt textures, side light, close details | barbers, ceramics, jewellery | texture passes behind small text | texture in photos, flat colour behind text |
| **Claymorphism / clay style** | puffy 3D-looking shapes, inner + outer shadows, playful | kids, education, playful brands, illustrations | corporate/finance | inner-shadow highlight + outer soft shadow; 3D clay renders as hero art |
| **Skeuomorphism** | real-world materials and textures (leather, paper, metal) | niche tools, nostalgia, games | modern minimal brands; performance-critical pages | textures as optimised WebP/AVIF; keep it to accents |
| **Plasma glow** | dark surfaces lit by flowing luminous colour fields and glowing gradient borders | AI products, energy/tech launches | long reading; brands with muted palettes | glow never behind body text; recipe #348 |
| **Skeuomorphic hardware** | UI as physical devices: knobs, switches, LED meters, brushed metal | audio/music tools, product configurators, playful dashboards | dense data or forms | real ARIA roles under every control; recipe #349 |
| **Aurora** | soft blurred colour blobs drifting behind content | AI/tech products, modern SaaS heroes | when brand colours are strict and muted | CSS blurred radial gradients animated slowly, or shader (see effects.md); keep motion < 0.1 Hz |
| **Mesh gradient** | brand colours melting into each other as a surface | product launches, covers, single calm heroes | it is violet-blue behind a centred headline (AI look) | 4-6 radial gradients in OKLCH + fine grain, contrast at the worst point; recipe #632 in `references/design-terms/effects-catalogue-xii.md` |

## 4. Expressive styles (agencies, fashion, music, events, campaigns)

| Style | Signature | Best for | Avoid when | Build notes |
|---|---|---|---|---|
| **Maximalism** | many colours, patterns, layered type and images | fashion, culture, campaigns | conversion-critical flows | still keep one clear CTA path; contrast checks per layer; recipe #1085 |
| **Brutalism** | raw, default-looking HTML, hard borders, mono fonts, harsh colours | creative studios, dev tools with attitude | trust-sensitive sectors (finance, health) | visible grid lines, no radius, big type; must stay usable |
| **Futuristic** | dark UI, neon accents, thin lines, HUD details, 3D | tech launches, gaming, AI | long reading | pair with grid shader or rings effect; reduce glow on text |
| **Cinematic** | staged light, depth, steady typography | cars, tourism | there is no material for a vertical crop | shoot or crop portrait first; text stays in the DOM |
| **Technical dark** | dark surfaces, bright accent, mono for values | dev tools, industry | glow lowers precision | no glow on numbers; levels of dark for depth |
| **Cyberpunk** | neon pink/cyan on dark, glitch, scanlines, kanji-like decor | games, events, music | general business | glitch only on hover/once; respect reduced motion |
| **Y2K** | chrome, bubbly type, gradients, stars, early-2000s web nostalgia | youth brands, fashion, music | B2B | chrome via gradients + noise; playful cursors optional |
| **Graffiti** | spray textures, tags, street art lettering | streetwear, events, music | institutional | treat as illustration layer, keep UI text clean |
| **Neo-brutalism** | flat bright fills, thick black outlines, hard offset shadows (no blur), chunky type | startups, creative tools, campaigns that want friendly-raw | luxury; trust-sensitive flows; when decoration looks like a button | press = move into the shadow; recipe #346 |
| **CRT terminal** | phosphor green/amber mono text on black, scanlines, curvature, typing cursor | dev tools, status/system stories, events | long reading; general business | flicker < 3/s or none; recipe #354 |
| **Surreal design** | dreamlike compositions, impossible objects, collage of scales | art direction, campaigns | data or forms | hero imagery does the work; UI stays simple; recipe #1075 |
| **Dot matrix** | LED or printed-dot grid for headlines and figures, plain type for the rest | audio, hardware, transport, events | long text in dots | real text under the canvas; `design-terms` #429, #258 |
| **Mascot-led** | one drawn character carries the brand, reacts and explains | food, kids, consumer apps | serious B2B, health, legal | a character the brand owns; `design-terms` #266–#287 |
| **Acid graphics** | liquid chrome, one poisonous colour on black, stretched heavy type | clubs, music, streetwear | anything that is read for longer | recipe #1074 in `references/design-terms/effects-catalogue-xxxviii.md` |
| **Psychedelic** | letters that fill the space, echoing rings of colour | concerts, records, drinks | health, money, dense information | slow, with a stop button; recipe #1076 |
| **Luxury typography** | one name across the whole width, high contrast, much space | fashion, jewellery, one expensive product | large catalogues | recipe #1077 |
| **Cybercore** | cold silver light, wire nets, clear plates, one electric blue | hardware, repair, sound | visitors who are not at home with technology | not neon on black (that is cyberpunk); recipe #1080 |
| **Grunge** | torn paper, worn letters, tape, handwriting | bands, skate, flea markets | trust and tidiness sell | no filter on buttons or body text; recipe #1081 |
| **Ethereal** | light through thin cloth, pale ground, dark words | meditation, skin care, choral music | urgent messages | recipe #1086 |
| **Kinetic type** | the words are the picture: one family, one moving behaviour | festivals, music, agencies, launches | reading-heavy pages | one behaviour everywhere, body text still, loops pause; recipe #631 |

## 5. Era and art styles (accents, campaigns, illustration-led brands)

| Style | Signature | Notes |
|---|---|---|
| **Constructivism** | one diagonal, red, black and paper, circle and wedge, condensed capitals | schools, theatre, sport events; body text stays level; recipe #1072 in `references/design-terms/effects-catalogue-xxxviii.md` |
| **Wabi-sabi** | one worn object, mineral tones, much empty space | ceramics, tea, small hotels; no movement; recipe #1073 |
| **Memphis** | squiggles, stripes, hard shadows, flat colours that do not match | furniture, toys, ice cream; at most five shapes; recipe #1078 |
| **Synthwave** | slit sun, moving grid, chrome letters | radio, arcades, night events; not as a sign for "technology"; recipe #1083 |
| **Retro** | warm palettes, grain, rounded serif/display type, 60s-80s cues | grain via tiny noise texture overlay at 3-6 % opacity |
| **Retro-futurism** | the 50s-70s idea of the future: streamlined curves, sunbursts, orbits, enamel colours | events, drinks, travel, energy; not the neon-grid synthwave template; recipe #629 in `references/design-terms/effects-catalogue-xii.md` |
| **Pop art** | halftone dots, bold outlines, primary colours, comic captions | halftone via CSS radial-gradient pattern or SVG |
| **Vector art** | clean illustrations, geometric shapes | SVG inline for animation; consistent stroke width |
| **Collage art** | cut-out photos, paper textures, mixed media | layered absolutely-positioned images; mind LCP image size |
| **Pixel art** | 8/16-bit sprites, pixel fonts | `image-rendering: pixelated`; pair with pixel-beam effect |
| **Hand-written** | handwriting fonts, sketchy lines, notes | handwriting only for accents, never body text |
| **Biomorphic** | blobs, no corners anywhere, few flat colours | skin care, food, children; keep text off moving colours; `references/design-terms/effects-catalogue-lx.md` #1418 |
| **Bohemian** | earthy tones, organic shapes, natural textures, patterns | lifestyle, crafts, hospitality; recipe #1082 |
| **Victorian style** | ornate frames, serif display, engraving textures, deep colours | heritage brands, wine, editorial accents; recipe #1079 |
| **Heritage** | historical documents, engraving, small captions | wineries, handmade goods; fails when the history is invented |
| **Retro OS** | early desktop OS: bevelled grey windows, title bars, bitmap chrome fonts, dialogs | evoke the era, never copy a vendor's trademarked UI; recipe #350 |
| **Hand-drawn sketch** | wobbly outlines, marker fills, hatching, handwritten notes | seeded jitter so shapes do not reshuffle; recipe #351 |
| **Bauhaus** | primary colours + pure geometric shapes, asymmetric balance, bold geometric sans | radius only 0 or 50 %; yellow never as text; recipe #352 |
| **Risograph** | 2-3 spot inks overprinting, grain, misregistration, halftone | `mix-blend-mode: multiply` per ink layer; recipe #355 |

## 6. Pairing cheatsheet (style -> effect -> motion level)

| Style family | Effect that fits | Motion level |
|---|---|---|
| Swiss / minimal / editorial | linear gradients, grid shader (subtle) or none | low: reveals, headline reveal, sticky progress |
| Bento / material / flat | none or soft aurora behind hero | low-medium: tile reveals with stagger, hover lift |
| Glass / liquid glass / soft UI | aurora, silk, bands behind the glass | medium: parallax layers, smooth scroll |
| Clay / skeuomorphism | soft gradient, light grain | medium: bouncy micro-interactions (spring), 3D hero |
| Futuristic / cyberpunk | grid shader, rings, pixel beam, smoke | high: pin + scrub story, horizontal gallery |
| Maximalism / y2k / pop / graffiti | bands, pixel beam, noise | high but bursty: on-enter animations, not constant loops |

Motion level: low = reveals only; medium = + parallax/smooth scroll; high = + pinned/scrubbed storytelling. Pick
the lowest level that achieves the goal.
