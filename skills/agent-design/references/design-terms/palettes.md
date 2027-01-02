# Colour palettes: 248 three-colour sets plus named trios

From the author's own notes. Every palette has exactly three colours:
**background**, **text or secondary surface**, **accent**. Hex values are as the user wrote them; the contrast
ratios are computed here (WCAG 2 relative luminance), so a palette can be judged before it is used.

## How to use three colours

- **60 · 30 · 10**: about 60 % background, 30 % secondary surfaces and text, 10 % accent. A guide, not a law: the
  common mistake is to use all three at the same intensity.
- **The accent marks what is clicked**: primary buttons, active links, the selected state. Not decoration, not body
  text, not big areas. One accent per view (`ux-laws`, Von Restorff).
- **No pure black or pure white next to saturated colours**, unless the style is brutalism (#346). Prefer a broken
  white (`#F8FAFC`, `#FAF6F0`) and a deep charcoal (`#111827`, `#18181B`). A cream or warm off-white background only
  when the chosen style or brand asks for it, never as the default (catalogue IV lists it as an AI-made default).
- **Check contrast before use** (#38): body text ≥ 4.5:1, large text (≥ 24 px, or ≥ 18.7 px bold) and UI parts ≥ 3:1.
  An accent under 4.5 on its background can still fill a button if the button's label has ≥ 4.5 against the accent.
- **Build the rest of the scale from the three**, in OKLCH (#9): hover = accent lightness −6 %, borders = text colour
  at 10–16 % alpha (#69), muted text = text at the background's hue, not grey (practical hacks).
- Name tokens by role, not by colour: `--bg`, `--fg`, `--accent`. The palette can then change without touching components.

## Named trios (from the author's notes)

| Trio | Background | Text / secondary | Accent | Text ratio | Accent ratio |
|---|---|---|---|---|---|
| Emerald · White · Tangerine | `#0F5C45` | `#FFFFFF` | `#F28C28` | 8.0 | 3.2 |
| Ink Navy · Pearl White · Electric Coral | `#141B2D` | `#F4F1EA` | `#FF5A4E` | 15.2 | 5.6 |
| Jet Black · Smoke Grey · Cherry Red | `#0B0B0C` | `#8A8D93` | `#C8102E` | 5.9 | 3.3 |
| Forest Green · Warm Sand · Clay | `#1F3B2C` | `#ECE2CF` | `#C2643F` | 9.5 | 3.0 |
| Deep Navy · White · Clay | `#13213F` | `#FFFFFF` | `#C2643F` | 15.9 | 3.9 |
| Slate Charcoal · Off-White · Safety Orange | `#2A2E35` | `#F4F1EA` | `#FF6B1A` | 12.1 | 4.8 |
| Polar Night · Frost White · Aurora Green | `#0B1426` | `#EEF2F6` | `#3DF5A6` | 16.3 | 13.0 |
| Oat milk · Forest green · Tomato red | names only | | | | |
| Midnight navy · Powder blue · Sunflower yellow | names only | | | | |
| Blush pink · Charcoal ink · Fresh mint | names only | | | | |

The last three came without hex values: pick them in OKLCH and check the ratios before use.
For a construction or industrial brand: *Slate Charcoal · Off-White · Safety Orange*, *Concrete & Rust* (P-A71) and
*Modern Charcoal* (P-A80) read as on-site materials; *Raw Concrete & Coral* (P-B20) is the brutalist variant.

## Set A: 100 palettes, Background · Text/Secondary · Accent (P-A01–P-A100)

Ratios are WCAG 2 contrast, computed from the hex values: **T** = text on background, **A** = accent on background. ≥ 4.5 body text, ≥ 3 large text and UI parts only (#38), ✗ = do not use that pair for text.


### A01. Dark Luxury & Premium
Για luxury brands, architecture, premium services, watches, real estate και high-end e-commerce.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A01 | Midnight Luxury | `#08090D` | `#E8E8EC` | `#C9A96E` | 16.3 | 8.9 |
| P-A02 | Obsidian Red | `#0B0B0D` | `#E6E3E1` | `#C8102E` | 15.4 | 3.3 (large text only) |
| P-A03 | Royal Emerald | `#071C18` | `#E5F0E9` | `#00A878` | 15.1 | 5.8 |
| P-A04 | Deep Burgundy | `#260D18` | `#F3E9EC` | `#C45A78` | 15.3 | 4.4 (large text only) |
| P-A05 | Champagne Noir | `#151311` | `#F0E6D8` | `#D6B77A` | 15.0 | 9.6 |
| P-A06 | Midnight Sapphire | `#091629` | `#E7EDF5` | `#3976C5` | 15.4 | 3.9 (large text only) |
| P-A07 | Dark Copper | `#171310` | `#E9DDD1` | `#B87345` | 13.8 | 4.9 |
| P-A08 | Plum Velvet | `#201226` | `#F0E7F2` | `#A66AC4` | 14.8 | 4.7 |
| P-A09 | Graphite Silver | `#17191C` | `#E2E5E9` | `#A8B0BB` | 13.9 | 8.0 |
| P-A10 | Jet Black | `#080808` | `#8A8D93` | `#C8102E` | 6.0 | 3.4 (large text only) |

### A02. Technology, AI & Cybersecurity
Για SaaS, AI platforms, developer tools, cybersecurity dashboards, IT companies και futuristic websites.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A11 | Cyber Purple | `#100B20` | `#EAE4F5` | `#9B5DE5` | 15.5 | 4.7 |
| P-A12 | Neon Terminal | `#07130F` | `#D9FBE8` | `#39FF88` | 17.1 | 14.3 |
| P-A13 | Electric Blue | `#080F25` | `#E5EEFF` | `#2563EB` | 16.3 | 3.7 (large text only) |
| P-A14 | Digital Cyan | `#071A22` | `#DDF8FC` | `#00D9FF` | 16.0 | 10.5 |
| P-A15 | Hacker Magenta | `#170A19` | `#F4E3F4` | `#F72585` | 15.7 | 5.1 |
| P-A16 | Quantum Orange | `#19100B` | `#F5E9DE` | `#FF7A30` | 15.7 | 7.2 |
| P-A17 | Cyber Lime | `#10170A` | `#ECF4D9` | `#B6F23A` | 16.1 | 13.7 |
| P-A18 | AI Lavender | `#17142B` | `#EAE7FF` | `#8B7CFF` | 14.8 | 5.5 |
| P-A19 | Dark Matrix | `#050D0A` | `#B7D7C2` | `#00A86B` | 12.6 | 6.4 |
| P-A20 | Plasma Red | `#190B10` | `#F8E6EA` | `#FF334F` | 16.0 | 5.3 |

### A03. Nature, Earth & Organic
Για agriculture, sustainability, construction, organic products, wellness και environmental brands.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A21 | Forest Essence | `#10251A` | `#EDF3E9` | `#6B9B50` | 14.3 | 4.9 |
| P-A22 | Olive Garden | `#F4F0E5` | `#343B27` | `#858D45` | 10.2 | 3.1 (large text only) |
| P-A23 | Desert Sand | `#E8D5B7` | `#443629` | `#C17A46` | 8.1 | 2.4 ✗ |
| P-A24 | Ocean Depth | `#092B35` | `#E1F0EE` | `#38A6A6` | 12.7 | 5.1 |
| P-A25 | Sage & Clay | `#E6E8DC` | `#343D35` | `#B97860` | 9.1 | 2.9 ✗ |
| P-A26 | Tropical Jungle | `#0D382B` | `#E7F2D8` | `#C5E85B` | 11.2 | 9.3 |
| P-A27 | Terracotta Earth | `#F1E5D8` | `#49332C` | `#C76B4A` | 9.4 | 3.0 (large text only) |
| P-A28 | Arctic Nature | `#EAF4F5` | `#263D49` | `#70B9C4` | 10.2 | 2.0 ✗ |
| P-A29 | Moss & Stone | `#D9D8C8` | `#343B32` | `#71845A` | 8.0 | 2.8 ✗ |
| P-A30 | Wildflower | `#F4EDE2` | `#423B45` | `#C66B91` | 9.3 | 3.1 (large text only) |

### A04. Warm Colors & Earthy Luxury
Για restaurants, hotels, candle brands, coffee shops, lifestyle και handmade products.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A31 | Burnt Cinnamon | `#F3E7D8` | `#493027` | `#B95E36` | 9.9 | 3.7 (large text only) |
| P-A32 | Golden Hour | `#F8EBD2` | `#49391F` | `#E2A52E` | 9.4 | 1.8 ✗ |
| P-A33 | Espresso Cream | `#241913` | `#F1E2CE` | `#B88A60` | 13.5 | 5.6 |
| P-A34 | Rosewood | `#351B25` | `#F2E5E8` | `#C47A8B` | 12.8 | 4.9 |
| P-A35 | Honey Amber | `#FFF2D8` | `#49351F` | `#D99A28` | 10.5 | 2.2 ✗ |
| P-A36 | Clay & Coral | `#F4DED4` | `#46312D` | `#E47765` | 9.3 | 2.3 ✗ |
| P-A37 | Vintage Mustard | `#E9DDB8` | `#383222` | `#B58B25` | 9.4 | 2.3 ✗ |
| P-A38 | Cocoa & Peach | `#F4E3D8` | `#48352F` | `#E9A58B` | 9.2 | 1.6 ✗ |
| P-A39 | Wine & Blush | `#F4E8EB` | `#44202C` | `#9C3F59` | 11.8 | 5.4 |
| P-A40 | Mocha Gold | `#2C211B` | `#E9D8C5` | `#C49A65` | 11.3 | 6.1 |

### A05. Bold, Neon & Creative
Για creative studios, portfolios, music, gaming, streetwear και digital agencies.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A41 | Acid Pop | `#111111` | `#F5F5F5` | `#D4FF00` | 17.3 | 16.3 |
| P-A42 | Cyberpunk Pink | `#160D22` | `#F5E8F7` | `#FF3CAC` | 15.9 | 5.8 |
| P-A43 | Electric Sunset | `#21102B` | `#FCE9E1` | `#FF7043` | 15.2 | 6.5 |
| P-A44 | Blue Flame | `#081B36` | `#E5F2FF` | `#00A6FF` | 15.1 | 6.5 |
| P-A45 | Toxic Green | `#101910` | `#E5F5E5` | `#A4FF00` | 15.9 | 14.4 |
| P-A46 | Purple Explosion | `#24103B` | `#F4E8FF` | `#C77DFF` | 14.7 | 6.4 |
| P-A47 | Hyper Orange | `#20120B` | `#FFF0E3` | `#FF5E00` | 16.3 | 5.9 |
| P-A48 | Pop Art | `#FFF4E8` | `#171717` | `#E63946` | 16.5 | 3.8 (large text only) |
| P-A49 | Digital Candy | `#24132E` | `#F9EAF8` | `#FF69B4` | 15.0 | 6.6 |
| P-A50 | Electric Turquoise | `#092629` | `#E2FCF7` | `#00E5C0` | 14.8 | 9.8 |

### A06. Pastel, Soft & Modern
Για beauty, fashion, skincare, personal brands, wedding websites και modern lifestyle.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A51 | Lavender Mist | `#F0EBF8` | `#353044` | `#B7A1E5` | 10.8 | 1.9 ✗ |
| P-A52 | Peach Blossom | `#FFF0E8` | `#49342E` | `#F2A58A` | 10.4 | 1.8 ✗ |
| P-A53 | Baby Blue | `#E8F2FA` | `#26394A` | `#80B8DE` | 10.5 | 1.9 ✗ |
| P-A54 | Mint Breeze | `#E5F3EC` | `#2B4539` | `#79C9A5` | 9.1 | 1.7 ✗ |
| P-A55 | Butter Yellow | `#FFF5D9` | `#443D2B` | `#E8C66A` | 9.9 | 1.5 ✗ |
| P-A56 | Powder Rose | `#F8E8ED` | `#49313B` | `#D994AA` | 9.9 | 2.0 ✗ |
| P-A57 | Lilac & Sage | `#ECEBE1` | `#343C38` | `#A49ACF` | 9.5 | 2.2 ✗ |
| P-A58 | Sky & Coral | `#E8F4F7` | `#34434A` | `#ED8B7B` | 9.1 | 2.2 ✗ |
| P-A59 | Vanilla & Plum | `#F7F0E5` | `#443044` | `#A56A91` | 10.6 | 3.7 (large text only) |
| P-A60 | Pistachio Cream | `#F1F4DF` | `#3B4430` | `#9EBB67` | 9.1 | 1.9 ✗ |

### A07. Corporate, Finance & Professional
Για consulting, app UI, finance, intelligence platforms, law firms, B2B και enterprise software.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A61 | Executive Navy | `#101E33` | `#EDF1F7` | `#B49A67` | 14.8 | 6.2 |
| P-A62 | Corporate Teal | `#EAF3F2` | `#193D3D` | `#218C82` | 10.5 | 3.6 (large text only) |
| P-A63 | Steel Blue | `#E8EDF2` | `#293C50` | `#6088AA` | 9.6 | 3.2 (large text only) |
| P-A64 | Burgundy Executive | `#321923` | `#F2E9EC` | `#B87A8B` | 13.6 | 4.8 |
| P-A65 | Platinum Business | `#F1F2F3` | `#343A40` | `#8C9AA6` | 10.3 | 2.6 ✗ |
| P-A66 | Deep Indigo | `#171B43` | `#ECEEFF` | `#777DE0` | 14.3 | 4.5 |
| P-A67 | Emerald Finance | `#0C2C25` | `#E5F1EB` | `#36A77A` | 12.9 | 5.0 |
| P-A68 | Graphite Gold | `#202124` | `#F0EDE7` | `#C3A46B` | 13.8 | 6.8 |
| P-A69 | Arctic Corporate | `#E8F0F6` | `#263C50` | `#3D8CC9` | 9.9 | 3.1 (large text only) |
| P-A70 | Slate & Copper | `#30383D` | `#F1EAE2` | `#C77E55` | 10.0 | 3.7 (large text only) |

### A08. Editorial, Minimal & Architecture
Για architects, construction companies, interior design, portfolios, editorial και sophisticated landing pages.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A71 | Concrete & Rust | `#E4E1DC` | `#303030` | `#B65F43` | 10.1 | 3.4 (large text only) |
| P-A72 | Monochrome Blue | `#F1F2F4` | `#242B38` | `#6B7E9B` | 12.7 | 3.7 (large text only) |
| P-A73 | Sandstone | `#E8DFD1` | `#38332D` | `#9A8268` | 9.5 | 2.8 ✗ |
| P-A74 | Ink & Ivory | `#151515` | `#F5F1E8` | `#A8A093` | 16.2 | 7.1 |
| P-A75 | Brutalist Lime | `#E6E6E0` | `#242424` | `#C7DF35` | 12.4 | 1.2 ✗ |
| P-A76 | Architectural Olive | `#E9E7DB` | `#353B30` | `#89916A` | 9.3 | 2.7 ✗ |
| P-A77 | Stone & Burgundy | `#E5DFDD` | `#34272A` | `#9B5361` | 10.8 | 4.2 (large text only) |
| P-A78 | Nordic Grey | `#E9ECEE` | `#30383E` | `#A9C0C9` | 10.1 | 1.6 ✗ |
| P-A79 | Gallery Beige | `#F2EDE4` | `#39342F` | `#B8A18A` | 10.6 | 2.1 ✗ |
| P-A80 | Modern Charcoal | `#25282A` | `#F1F0EB` | `#D16A4D` | 13.0 | 4.2 (large text only) |

### A09. Fashion, Beauty & Lifestyle
Για fashion labels, cosmetics, perfume, jewellery, premium stores και lifestyle brands.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A81 | Cherry Fashion | `#171113` | `#F5E9E9` | `#C8102E` | 15.7 | 3.2 (large text only) |
| P-A82 | Rose Gold | `#F4E9E3` | `#48342F` | `#BD8975` | 9.7 | 2.5 ✗ |
| P-A83 | Midnight Lavender | `#211A35` | `#F0EAF8` | `#9D83C8` | 14.1 | 5.2 |
| P-A84 | Fashion Olive | `#25271C` | `#F1EEE1` | `#A6A16B` | 13.0 | 5.7 |
| P-A85 | Scarlet & Cream | `#FFF0E9` | `#351A1A` | `#D92736` | 14.4 | 4.4 (large text only) |
| P-A86 | Ocean Pearl | `#E7F0F0` | `#263C40` | `#80AEB1` | 10.1 | 2.1 ✗ |
| P-A87 | Dusty Mauve | `#E9DDE3` | `#45343E` | `#A87991` | 8.8 | 2.7 ✗ |
| P-A88 | Black & Butter | `#191919` | `#F5E9BF` | `#D8B85A` | 14.5 | 9.1 |
| P-A89 | Plum Champagne | `#2A182A` | `#F2E6DC` | `#C69C80` | 13.6 | 6.7 |
| P-A90 | Sapphire Blush | `#17213B` | `#F4E8EA` | `#D98BA0` | 13.3 | 6.2 |

### A10. Unusual, Experimental & Futuristic
Για websites που θέλουν να ξεχωρίζουν, experimental UI, innovative startups, digital products και unconventional brands.

| # | Name | Background | Text | Accent | T | A |
|---|---|---|---|---|---|---|
| P-A91 | Ultraviolet & Acid | `#160D2B` | `#F0EBFF` | `#D0FF14` | 16.0 | 16.0 |
| P-A92 | Blood Moon | `#1A0B13` | `#F5E5E8` | `#E53950` | 15.7 | 4.6 |
| P-A93 | Deep Petrol | `#092A2B` | `#E3F0E9` | `#B4C65A` | 13.0 | 8.1 |
| P-A94 | Neon Peach | `#211522` | `#F9E8DF` | `#FF9478` | 14.8 | 8.2 |
| P-A95 | Cobalt & Tangerine | `#111E45` | `#F2EBDD` | `#F18B35` | 13.7 | 6.5 |
| P-A96 | Aubergine & Lime | `#271629` | `#F0E9D9` | `#B6D34B` | 14.1 | 10.1 |
| P-A97 | Glacier & Crimson | `#E8F1F5` | `#283846` | `#D93C51` | 10.5 | 3.9 (large text only) |
| P-A98 | Dark Teal & Lavender | `#10252B` | `#EDE6F4` | `#B19AD8` | 13.0 | 6.4 |
| P-A99 | Cosmic Bronze | `#171521` | `#E8E1D9` | `#B98755` | 13.9 | 5.7 |
| P-A100 | Infrared | `#120D14` | `#EEE9EF` | `#FF315A` | 16.0 | 5.3 |

## Set B: 100 palettes in a 60 · 30 · 10 split (P-B01–P-B100)

60 % = background, 30 % = secondary surface or text colour, 10 % = accent. **S** = the 30 % colour on the background (when it is used as text it needs ≥ 4.5), **A** = accent on the background.


### B01. Dark Mode & Cyber-Tech (Φουτουριστικά & AI)
Ιδανικά για SaaS, εφαρμογές, gaming και tech startups που θέλουν έντονο contrast.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B01 | Cyber Lime | `#0B0C10` | `#1F2833` | `#66FCF1` | 1.3 ✗ | 15.6 |
| P-B02 | Matrix Acid | `#090A0F` | `#1A1D24` | `#CCFF00` | 1.2 ✗ | 16.8 |
| P-B03 | Synthwave Night | `#120428` | `#2B0954` | `#FF007F` | 1.2 ✗ | 5.2 |
| P-B04 | Deep Space Orange | `#0D1117` | `#161B22` | `#FF5722` | 1.1 ✗ | 6.0 |
| P-B05 | Electric Indigo | `#0A0E17` | `#1E293B` | `#6366F1` | 1.3 ✗ | 4.3 (large text only) |
| P-B06 | Neon Mint Dark | `#111827` | `#1F2937` | `#10B981` | 1.2 ✗ | 7.0 |
| P-B07 | Ultraviolet Glow | `#0F0A19` | `#231738` | `#A855F7` | 1.2 ✗ | 4.9 |
| P-B08 | Crimson Terminal | `#0D0D0D` | `#1C1C1E` | `#FF2A5F` | 1.1 ✗ | 5.3 |
| P-B09 | Solar Flare Dark | `#141413` | `#262624` | `#F59E0B` | 1.2 ✗ | 8.6 |
| P-B10 | Hologram Blue | `#050816` | `#151030` | `#00D8FF` | 1.1 ✗ | 11.7 |

### B02. Neo-Brutalism & High-Energy (Τολμηρά & Avant-Garde)
Απροσδόκητοι, «θορυβώδεις» συνδυασμοί για creative agencies, portfolios και νεανικά brands.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B11 | Brutalist Pop | `#FFFBEB` | `#18181B` | `#FF5D8F` | 17.1 | 2.8 ✗ |
| P-B12 | Acid Print | `#F4F4F0` | `#111111` | `#D9F99D` | 17.1 | 1.1 ✗ |
| P-B13 | Electric Cobalt & Peach | `#FDE8E9` | `#1D4ED8` | `#F97316` | 5.7 | 2.4 ✗ |
| P-B14 | Bauhaus Bold | `#FAF8F5` | `#1E293B` | `#E11D48` | 13.8 | 4.4 (large text only) |
| P-B15 | Tangerine Zest | `#FEF3C7` | `#0F172A` | `#EA580C` | 16.0 | 3.2 (large text only) |
| P-B16 | Magenta Shock | `#F3E8FF` | `#1E1B4B` | `#E879F9` | 13.5 | 2.1 ✗ |
| P-B17 | Hyper Yellow | `#FEF08A` | `#09090B` | `#3B82F6` | 17.1 | 3.2 (large text only) |
| P-B18 | Retro Arcade | `#F8FAFC` | `#0F172A` | `#22C55E` | 17.1 | 2.2 ✗ |
| P-B19 | Punk Lavender | `#EDE9FE` | `#18181B` | `#FACC15` | 14.9 | 1.3 ✗ |
| P-B20 | Raw Concrete & Coral | `#E5E7EB` | `#111827` | `#FF4D4D` | 14.3 | 2.6 ✗ |

### B03. Παστέλ & Soft Minimal (Απαλά & Φιλικά)
Ξεκούραστα χρώματα για lifestyle blogs, wellness apps, παιδικά είδη και δημιουργικά studios.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B21 | Matcha Cream | `#F8FAF5` | `#DCE8D0` | `#4D7C0F` | 1.2 ✗ | 4.8 |
| P-B22 | Peach Sorbet | `#FFF7ED` | `#FFEDD5` | `#EA580C` | 1.1 ✗ | 3.4 (large text only) |
| P-B23 | Lilac Mist | `#FAF5FF` | `#E9D5FF` | `#7E22CE` | 1.3 ✗ | 6.5 |
| P-B24 | Baby Blue & Terracotta | `#F0F9FF` | `#BAE6FD` | `#C2410C` | 1.2 ✗ | 4.9 |
| P-B25 | Butter & Sage | `#FEFCE8` | `#D1FAE5` | `#047857` | 1.1 ✗ | 5.3 |
| P-B26 | Blush & Charcoal | `#FFF1F2` | `#334155` | `#E11D48` | 9.4 | 4.3 (large text only) |
| P-B27 | Pistachio Milk | `#F4F7F4` | `#CFE1B9` | `#588157` | 1.3 ✗ | 4.1 (large text only) |
| P-B28 | Sky & Marigold | `#F8FAFC` | `#E0F2FE` | `#D97706` | 1.1 ✗ | 3.0 (large text only) |
| P-B29 | Cotton Candy Tech | `#FDF4FF` | `#FAE8FF` | `#0284C7` | 1.1 ✗ | 3.8 (large text only) |
| P-B30 | Apricot & Slate | `#FFFBF5` | `#FDE68A` | `#334155` | 1.2 ✗ | 10.0 |

### B04. Γήινα & Οργανικά (Earth Tones)
Ιδανικά για αρχιτεκτονικά γραφεία, οικολογικά brands, καφέ, κεραμικά και χειροποίητα προϊόντα.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B31 | Terracotta & Olive | `#FAF6F0` | `#E6CCB2` | `#9C6644` | 1.4 ✗ | 4.4 (large text only) |
| P-B32 | Desert Sand | `#F5EBE0` | `#D5BDAF` | `#6B705C` | 1.5 ✗ | 4.4 (large text only) |
| P-B33 | Espresso & Oat | `#F8F4E1` | `#AF8F6F` | `#543310` | 2.7 ✗ | 10.2 |
| P-B34 | Moss & Clay | `#F2F4F0` | `#A3B18A` | `#BC6C25` | 2.1 ✗ | 3.6 (large text only) |
| P-B35 | Sienna & Sage | `#FDF8F5` | `#CCD5AE` | `#D4A373` | 1.5 ✗ | 2.1 ✗ |
| P-B36 | Canyon Rust | `#F9F5F0` | `#3D405B` | `#E07A5F` | 9.3 | 2.7 ✗ |
| P-B37 | Raw Linen & Forest | `#F4F1EA` | `#283618` | `#DDA15E` | 11.4 | 2.0 ✗ |
| P-B38 | Warm Limestone | `#EFECE6` | `#8D877E` | `#B5651D` | 3.0 (large text only) | 3.7 (large text only) |
| P-B39 | Ochre & Charcoal | `#F7F5F0` | `#2B2D42` | `#D9822B` | 12.4 | 2.7 ✗ |
| P-B40 | Eucalyptus & Sand | `#F6F7F4` | `#CAD2C5` | `#52796F` | 1.4 ✗ | 4.5 |

### B05. Υψηλή Πολυτέλεια & Editorial (Luxury & High-Fashion)
Βαθιά, αριστοκρατικά χρώματα για κοσμήματα, real estate, ξενοδοχεία και fashion brands.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B41 | Midnight Emerald & Gold | `#06281E` | `#0D4232` | `#D4AF37` | 1.4 ✗ | 7.5 |
| P-B42 | Burgundy & Champagne | `#FBF9F5` | `#4A0E1C` | `#C5A059` | 14.6 | 2.3 ✗ |
| P-B43 | Obsidian & Brass | `#121212` | `#242424` | `#B8860B` | 1.2 ✗ | 5.8 |
| P-B44 | Velvet Plum & Cream | `#FAF7F2` | `#2E1065` | `#D97706` | 14.3 | 3.0 ✗ |
| P-B45 | Ivory & Espresso | `#FFFFF0` | `#2C1E16` | `#9A7B4F` | 16.0 | 3.9 (large text only) |
| P-B46 | Royal Navy & Copper | `#0A192F` | `#172A45` | `#CD7F32` | 1.2 ✗ | 5.6 |
| P-B47 | Alabaster & Onyx | `#F9F8F6` | `#1A1A1A` | `#8C7853` | 16.4 | 4.0 (large text only) |
| P-B48 | Deep Teal & Rose Gold | `#0A2E36` | `#144552` | `#E0A99B` | 1.4 ✗ | 7.1 |
| P-B49 | Noir & Crimson Silk | `#0D0D0D` | `#262626` | `#991B1B` | 1.3 ✗ | 2.3 ✗ |
| P-B50 | Cashmere & Bronze | `#F5F0E6` | `#4A4238` | `#A97142` | 8.7 | 3.6 (large text only) |

### B06. Κορεσμένα Jewel Tones (Πλούσια & Δραματικά)
Έντονες αποχρώσεις πολύτιμων λίθων που τραβούν αμέσως το βλέμμα.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B51 | Sapphire & Amber | `#0F172A` | `#1E3A8A` | `#F59E0B` | 1.7 ✗ | 8.3 |
| P-B52 | Amethyst & Mint | `#1E1B4B` | `#4C1D95` | `#34D399` | 1.5 ✗ | 8.3 |
| P-B53 | Ruby & Blush | `#FFF1F2` | `#881337` | `#FB7185` | 8.7 | 2.4 ✗ |
| P-B54 | Turquoise & Coral | `#F0FDFA` | `#0F766E` | `#F43F5E` | 5.2 | 3.5 (large text only) |
| P-B55 | Topaz & Deep Blue | `#F8FAFC` | `#172554` | `#EAB308` | 14.0 | 1.8 ✗ |
| P-B56 | Jade & Vermilion | `#ECFDF5` | `#065F46` | `#EF4444` | 7.3 | 3.6 (large text only) |
| P-B57 | Garnet & Gold | `#2A0800` | `#590D22` | `#FFB703` | 1.3 ✗ | 10.6 |
| P-B58 | Cobalt & Tangerine | `#EFF6FF` | `#1D4ED8` | `#F97316` | 6.2 | 2.6 ✗ |
| P-B59 | Malachite & Cream | `#FAF9F6` | `#047857` | `#D97706` | 5.2 | 3.0 (large text only) |
| P-B60 | Tanzanite & Lime | `#1E1B4B` | `#3730A3` | `#A3E635` | 1.6 ✗ | 10.6 |

### B07. Ρετρό & Vintage 70s/80s (Νοσταλγικά & Ζεστά)
Χρώματα με χαρακτήρα για μουσικά projects, εστιατόρια, podcasts και streetwear brands.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B61 | 70s Mustard & Burnt Orange | `#FDF6E3` | `#583101` | `#D97706` | 10.5 | 3.0 ✗ |
| P-B62 | Vinyl Avocado & Cream | `#F7F3E8` | `#4F5D2F` | `#C85A32` | 6.4 | 3.8 (large text only) |
| P-B63 | Retro Diner Teal | `#FFFDF7` | `#2A9D8F` | `#E76F51` | 3.3 (large text only) | 3.0 (large text only) |
| P-B64 | 80s Miami Vice | `#1A1A2E` | `#00B4D8` | `#FF007F` | 6.9 | 4.5 |
| P-B65 | Kodak Film | `#F4EFE6` | `#2B2D42` | `#EF233C` | 11.8 | 3.7 (large text only) |
| P-B66 | Groovy Plum & Ochre | `#F9F1F0` | `#4A154B` | `#E09F3E` | 12.6 | 2.1 ✗ |
| P-B67 | Cassette Tape | `#EAE4D7` | `#333533` | `#F77F00` | 9.8 | 2.1 ✗ |
| P-B68 | Polaroid Fade | `#F8F9FA` | `#495057` | `#0096C7` | 7.8 | 3.2 (large text only) |
| P-B69 | Disco Rust & Gold | `#2B1912` | `#7F2915` | `#F4A261` | 1.8 ✗ | 8.1 |
| P-B70 | Mid-Century Modern | `#F5F3EE` | `#264653` | `#E9C46A` | 9.1 | 1.5 ✗ |

### B08. Σύγχρονο Εταιρικό & Fintech (Modern Corporate)
Ξεφεύγουν από το βαρετό «μπλε-γκρι», διατηρώντας όμως αξιοπιστία και καθαρότητα.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B71 | Nordic Slate & Teal | `#F8FAFC` | `#1E293B` | `#0D9488` | 14.0 | 3.6 (large text only) |
| P-B72 | Fintech Periwinkle | `#F5F7FF` | `#1E1B4B` | `#4F46E5` | 14.9 | 5.9 |
| P-B73 | Clean Mint & Navy | `#F0FDF4` | `#0F172A` | `#16A34A` | 17.1 | 3.1 (large text only) |
| P-B74 | Warm Gray & Electric Blue | `#F3F4F6` | `#111827` | `#2563EB` | 16.1 | 4.7 |
| P-B75 | Graphite & Coral CTA | `#FAFAFA` | `#27272A` | `#F43F5E` | 14.3 | 3.5 (large text only) |
| P-B76 | Deep Forest & Lime | `#F8FAFC` | `#064E3B` | `#65A30D` | 9.3 | 3.0 ✗ |
| P-B77 | Steel Blue & Amber | `#F1F5F9` | `#334155` | `#D97706` | 9.5 | 2.9 ✗ |
| P-B78 | Crisp White & Violet | `#FFFFFF` | `#18181B` | `#7C3AED` | 17.7 | 5.7 |
| P-B79 | Petrol & Gold | `#F4F7F8` | `#134E4A` | `#CA8A04` | 8.8 | 2.7 ✗ |
| P-B80 | Monochrome + Hyper Red | `#F9FAFB` | `#111827` | `#DC2626` | 17.0 | 4.6 |

### B09. Φύση, Ταξίδια & Υγεία (Fresh & Coastal)
Φωτεινοί συνδυασμοί για τουρισμό, e-shops τροφίμων, γυμναστήρια και ιατρικές υπηρεσίες.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B81 | Aegean Breeze | `#F8FAFC` | `#0369A1` | `#F59E0B` | 5.7 | 2.1 ✗ |
| P-B82 | Tropical Lagoon | `#F0FDFA` | `#115E59` | `#F97316` | 7.3 | 2.7 ✗ |
| P-B83 | Citrus Grove | `#FEFCE8` | `#15803D` | `#EA580C` | 4.8 | 3.4 (large text only) |
| P-B84 | Glacier & Sun | `#F0F9FF` | `#0C4A6E` | `#EAB308` | 8.9 | 1.8 ✗ |
| P-B85 | Botanical Garden | `#F2F7F2` | `#1B4332` | `#D8F3DC` | 10.2 | 1.1 ✗ |
| P-B86 | Mediterranean Sunset | `#FFF8F1` | `#1D3557` | `#E63946` | 11.7 | 4.0 (large text only) |
| P-B87 | Coral Reef | `#FFF5F5` | `#006D77` | `#E29578` | 5.7 | 2.2 ✗ |
| P-B88 | Alpine Pine | `#F4F6F5` | `#2D3A3A` | `#248232` | 10.9 | 4.5 (large text only) |
| P-B89 | Oceanic Depth | `#ECFEFF` | `#164E63` | `#06B6D4` | 8.8 | 2.3 ✗ |
| P-B90 | Lavender Field | `#F9F8FD` | `#3B3355` | `#8B5CF6` | 11.1 | 4.0 (large text only) |

### B10. Απρόσμενα Duotones & Art-House (Για Ξεχωριστά Projects)
Αντισυμβατικοί συνδυασμοί με υψηλή αισθητική αντίθεση για εκθέσεις, περιοδικά και ανεξάρτητα brands.

| # | Name | 60 % | 30 % | 10 % | S | A |
|---|---|---|---|---|---|---|
| P-B91 | Acid Green & Royal Purple | `#F7FEE7` | `#4C1D95` | `#84CC16` | 10.6 | 1.9 ✗ |
| P-B92 | Bubblegum & Forest | `#FDF2F8` | `#064E3B` | `#EC4899` | 8.9 | 3.2 (large text only) |
| P-B93 | Sulfur Yellow & Navy | `#FEFCE8` | `#172554` | `#CA8A04` | 14.2 | 2.8 ✗ |
| P-B94 | Tomato Red & Sky Blue | `#F0F9FF` | `#0369A1` | `#EF4444` | 5.6 | 3.5 (large text only) |
| P-B95 | Pistachio & Burgundy | `#F4F7F2` | `#701A3C` | `#65A30D` | 10.2 | 2.9 ✗ |
| P-B96 | Electric Blue & Peach | `#FFF7ED` | `#1D4ED8` | `#FB923C` | 6.3 | 2.1 ✗ |
| P-B97 | Charcoal & Neon Pink | `#18181B` | `#F4F4F5` | `#F472B6` | 16.1 | 6.7 |
| P-B98 | Mustard & Periwinkle | `#EEF2FF` | `#3730A3` | `#D97706` | 8.9 | 2.8 ✗ |
| P-B99 | Teal & Vermilion | `#F0FDFA` | `#134E4A` | `#DC2626` | 9.1 | 4.6 |
| P-B100 | Lilac & Burnt Sienna | `#FAF5FF` | `#7C2D12` | `#9333EA` | 8.7 | 5.0 |

## Set C: 20 palettes by sector, 60 · 30 · 10 (P-C01–P-C20)

From the Web Design Atlas. Base 60 %, surface 30 %, accent 10 %. **Ink** is the text colour to use on each of the
three; **Ratios** are ink on base / surface / accent, recomputed here. **A** is the accent used as text on the base.
Only these solid pairs are checked: the accent is not automatically a text colour, and text over a photo is checked on
its worst part. The sector briefs are in `references/site-style-director/sectors.md`.

| # | Sector | Base 60 | Surface 30 | Accent 10 | Ink on each | Ratios | A |
|---|---|---|---|---|---|---|---|
| P-C01 | E-shop | `#FAFAF8` | `#E3E8ED` | `#1146A6` | `#101010` / `#101010` / `#FFFFFF` | 18.2 / 15.4 / 8.6 | 8.2 |
| P-C02 | Ρούχα & streetwear | `#F7F2EA` | `#DFCFBD` | `#982F1E` | `#101010` / `#101010` / `#FFFFFF` | 17.1 / 12.5 / 7.6 | 6.8 |
| P-C03 | SaaS | `#F8FAFF` | `#E0E7FF` | `#4338CA` | `#101010` / `#101010` / `#FFFFFF` | 18.2 / 15.4 / 7.9 | 7.6 |
| P-C04 | Barbershop | `#161514` | `#332F2A` | `#EAC284` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.2 / 13.3 / 11.4 | 10.9 |
| P-C05 | Κατασκευές & EPC | `#F4F6F4` | `#D4DFDA` | `#006345` | `#101010` / `#101010` / `#FFFFFF` | 17.5 / 13.9 / 7.3 | 6.7 |
| P-C06 | Βιομηχανία & B2B | `#101B29` | `#223449` | `#FFB74A` | `#FFFFFF` / `#FFFFFF` / `#101010` | 17.3 / 12.7 / 11.0 | 10.0 |
| P-C07 | Εστιατόριο | `#FFFAED` | `#EADAC2` | `#8A331E` | `#101010` / `#101010` / `#FFFFFF` | 18.3 / 13.9 / 8.2 | 7.8 |
| P-C08 | Ξενοδοχείο | `#F7F5EF` | `#DEE8E6` | `#135D66` | `#101010` / `#101010` / `#FFFFFF` | 17.5 / 15.2 / 7.5 | 6.9 |
| P-C09 | Ακίνητα | `#F7F7F2` | `#E2E4DA` | `#254B40` | `#101010` / `#101010` / `#FFFFFF` | 17.7 / 14.8 / 9.7 | 9.1 |
| P-C10 | Portfolio & agency | `#151515` | `#2B2B2B` | `#D5FF49` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.3 / 14.2 / 16.5 | 15.9 |
| P-C11 | Κοσμήματα & luxury | `#19161A` | `#342C34` | `#F0D7AE` | `#FFFFFF` / `#FFFFFF` / `#101010` | 17.9 / 13.5 / 13.6 | 12.8 |
| P-C12 | Fitness | `#101414` | `#263232` | `#B9F650` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.5 / 13.3 / 14.8 | 14.5 |
| P-C13 | Κλινική | `#FFFFFF` | `#E3F2EF` | `#00665F` | `#101010` / `#101010` / `#FFFFFF` | 19.0 / 16.5 / 6.8 | 6.8 |
| P-C14 | Εκπαίδευση | `#FFFDF8` | `#EDE6F9` | `#6134A8` | `#101010` / `#101010` / `#FFFFFF` | 18.7 / 15.7 / 8.2 | 8.1 |
| P-C15 | Fintech | `#F4F8FC` | `#DCE8F7` | `#123D80` | `#101010` / `#101010` / `#FFFFFF` | 17.8 / 15.3 / 10.5 | 9.8 |
| P-C16 | Αυτοκίνητο | `#11151A` | `#29313B` | `#FF815E` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.3 / 13.2 / 7.8 | 7.5 |
| P-C17 | Events & μουσική | `#180F25` | `#33204B` | `#FF93D3` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.5 / 14.5 / 9.4 | 9.1 |
| P-C18 | Εφαρμογές AI & εργαλεία dev | `#0B1020` | `#19253D` | `#5DE6DC` | `#FFFFFF` / `#FFFFFF` / `#101010` | 18.9 / 15.3 / 12.5 | 12.5 |
| P-C19 | Ομορφιά & skincare | `#FFF8F5` | `#F0DFDA` | `#893755` | `#101010` / `#101010` / `#FFFFFF` | 18.1 / 14.7 / 7.7 | 7.3 |
| P-C20 | Marketplace | `#FAFAFF` | `#E5E6F3` | `#4936A1` | `#101010` / `#101010` / `#FFFFFF` | 18.3 / 15.4 / 9.0 | 8.7 |

## Set D: 14 colour worlds, each light and dark (P-D01–P-D14)

Four moods and ten named colours or pairs chosen by the author; the missing roles were filled in here. Live: `demos/colour-worlds-fourteen.html`.

| Starting colours | What people often read in it | Good for |
|---|---|---|
| **P-D01 Peach, coral, rust** `#FFD3B8` `#FF6F57` `#9A3412` | Warm. All of it lies between red and orange. | food, bakery, ceramics, family |
| **P-D02 Turquoise, teal, navy** `#4CC9C0` `#0F6B70` `#0E2340` | Steady. Blues are often read as reliable. | health, insurance, public service |
| **P-D03 Oatmeal, taupe, charcoal** `#E6DDCF` `#8C7B6B` `#2B2A2B` | Quiet. Muted colours often look more expensive. | hotel, furniture, tailoring |
| **P-D04 Sky, lilac, electric blue** `#BFE3FF` `#C9B3FF` `#1F3DFF` | New. Strong colour for something that did not exist yesterday. | app launch, science, mobility |
| **P-D05 Obsidian black** `#0C0C0C` | Hard and clear. Everything else has to earn its place. | architecture, audio, watches |
| **P-D06 Crimson red** `#8B1221` | Serious heat. Use it for one thing at a time. | theatre, wine, sport |
| **P-D07 Midnight blue** `#102552` | Calm and deep, without the coldness of black. | finance, observatory, law |
| **P-D08 Sunlit yellow** `#FFC72C` | Loud from across the street. The text on it is always dark. | delivery, children, construction |
| **P-D09 Turquoise** `#99E1D9` | Fresh, with enough air for long texts. | swimming, dentist, travel |
| **P-D10 Wine ash** `#32292F` | Almost black, but the room has a colour. | perfume, restaurant, jewellery |
| **P-D11 Orchid** `#E5BDDF` | Soft without being sweet, as long as the text is dark. | flowers, beauty, music |
| **P-D12 Jet black with orchid** `#1D1D1D` `#E5BDDF` | A softer black. One pink light is enough. | club, fashion, portfolio |
| **P-D13 Black and candy pink** `#0D0D0D` `#F7A6C1` | Two colours and no third. The contrast does the work. | label, hair salon, event |
| **P-D14 Plum and steel** `#2B0D1E` `#8A8FA3` | Dark fruit next to cool metal. | studio, cinema, electronics |

The moods are habits of the eye, not laws: blue alone makes nobody trust a company, and grey-brown alone makes nothing expensive. The four moods came as names; their hex values are our reading of them.

| Code | World | Background | Surface | Text | Accent | Label on accent | Text on bg | Text on surface | Accent on bg | Label ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| P-D01 light | Peach, coral, rust | `#FFD3B8` | `#FFB59A` | `#4A1708` | `#9A3412` | `#FFFFFF` | 10.8 | 8.7 | 5.3 | 7.3 |
| P-D01 dark | Peach, coral, rust | `#35100A` | `#5A1D0F` | `#FFE6D8` | `#FF8A72` | `#35100A` | 14.3 | 10.9 | 7.4 | 7.4 |
| P-D02 light | Turquoise, teal, navy | `#DDF5F2` | `#9FE3DD` | `#0E2340` | `#0B5F64` | `#FFFFFF` | 13.8 | 10.9 | 6.5 | 7.4 |
| P-D02 dark | Turquoise, teal, navy | `#0E2340` | `#0F4A5C` | `#E3F6F4` | `#4CC9C0` | `#0E2340` | 14.1 | 8.7 | 7.8 | 7.8 |
| P-D03 light | Oatmeal, taupe, charcoal | `#E6DDCF` | `#D2C5B3` | `#2B2A2B` | `#65564A` | `#FFFFFF` | 10.6 | 8.4 | 5.2 | 7.0 |
| P-D03 dark | Oatmeal, taupe, charcoal | `#2B2A2B` | `#3D3937` | `#EDE5D9` | `#C2AE97` | `#2B2A2B` | 11.4 | 9.1 | 6.7 | 6.7 |
| P-D04 light | Sky, lilac, electric blue | `#BFE3FF` | `#D6C6FF` | `#0B1450` | `#1F3DFF` | `#FFFFFF` | 12.7 | 10.9 | 4.9 | 6.6 |
| P-D04 dark | Sky, lilac, electric blue | `#0A0F3A` | `#1B2A8F` | `#DCEEFF` | `#C9B3FF` | `#0A0F3A` | 15.5 | 10.0 | 10.0 | 10.0 |
| P-D05 light | Obsidian black | `#F0F0EC` | `#DADAD4` | `#0C0C0C` | `#0C0C0C` | `#FFFFFF` | 17.1 | 13.9 | 17.1 | 19.6 |
| P-D05 dark | Obsidian black | `#0C0C0C` | `#1E1E1E` | `#F0F0EC` | `#F0F0EC` | `#0C0C0C` | 17.1 | 14.6 | 17.1 | 17.1 |
| P-D06 light | Crimson red | `#F9E3E0` | `#EFC4C0` | `#3A0710` | `#8B1221` | `#FFFFFF` | 14.0 | 10.9 | 7.7 | 9.5 |
| P-D06 dark | Crimson red | `#250509` | `#8B1221` | `#FDECEA` | `#FF9EA0` | `#250509` | 16.6 | 8.3 | 9.6 | 9.6 |
| P-D07 light | Midnight blue | `#E6EEFB` | `#C5D6F4` | `#102552` | `#1F4FBF` | `#FFFFFF` | 12.8 | 10.2 | 6.1 | 7.2 |
| P-D07 dark | Midnight blue | `#102552` | `#1C3B7C` | `#EAF1FF` | `#8DB8FF` | `#102552` | 13.2 | 9.4 | 7.4 | 7.4 |
| P-D08 light | Sunlit yellow | `#FFC72C` | `#FFE08A` | `#1F1700` | `#1F1700` | `#FFFFFF` | 11.4 | 13.8 | 11.4 | 17.8 |
| P-D08 dark | Sunlit yellow | `#1C1606` | `#3A2D0A` | `#FFF3CF` | `#FFC72C` | `#1C1606` | 16.3 | 12.2 | 11.5 | 11.5 |
| P-D09 light | Turquoise | `#99E1D9` | `#C9F0EB` | `#06302D` | `#0A534D` | `#FFFFFF` | 9.6 | 11.7 | 6.0 | 8.9 |
| P-D09 dark | Turquoise | `#07211F` | `#0F3F3B` | `#DDF7F4` | `#99E1D9` | `#07211F` | 15.0 | 10.4 | 11.3 | 11.3 |
| P-D10 light | Wine ash | `#F3E9EE` | `#DEC9D4` | `#32292F` | `#74405A` | `#FFFFFF` | 11.8 | 9.0 | 6.7 | 8.0 |
| P-D10 dark | Wine ash | `#32292F` | `#483A43` | `#F7EDF2` | `#D9A3BA` | `#32292F` | 12.3 | 9.4 | 6.6 | 6.6 |
| P-D11 light | Orchid | `#E5BDDF` | `#F3DDF0` | `#2E1030` | `#6E2470` | `#FFFFFF` | 10.3 | 13.3 | 5.9 | 9.8 |
| P-D11 dark | Orchid | `#241226` | `#432447` | `#F9E9F7` | `#E5BDDF` | `#241226` | 15.2 | 11.4 | 10.7 | 10.7 |
| P-D12 light | Jet black with orchid | `#F4F0F4` | `#E2D6E1` | `#1D1D1D` | `#7E4079` | `#FFFFFF` | 14.9 | 12.0 | 6.4 | 7.2 |
| P-D12 dark | Jet black with orchid | `#1D1D1D` | `#2F2D2F` | `#F5F5F5` | `#E5BDDF` | `#1D1D1D` | 15.5 | 12.5 | 10.2 | 10.2 |
| P-D13 light | Black and candy pink | `#F7A6C1` | `#FBCFDD` | `#0D0D0D` | `#0D0D0D` | `#FFFFFF` | 10.3 | 13.9 | 10.3 | 19.4 |
| P-D13 dark | Black and candy pink | `#0D0D0D` | `#241A1E` | `#FFE9F0` | `#F7A6C1` | `#0D0D0D` | 16.8 | 14.6 | 10.3 | 10.3 |
| P-D14 light | Plum and steel | `#E4E6EC` | `#BFC3D0` | `#2B0D1E` | `#6A2148` | `#FFFFFF` | 14.3 | 10.1 | 8.7 | 10.9 |
| P-D14 dark | Plum and steel | `#2B0D1E` | `#48203A` | `#ECEDF2` | `#9EA3B6` | `#2B0D1E` | 15.2 | 11.6 | 7.1 | 7.1 |

All text pairs reach 4.5 : 1. In the dark versions the source colour often moves from the ground to the accent (yellow, turquoise, orchid, pink), because a large saturated area glares on a dark screen.

## Roles, states and dark mode

Adds to "How to use three colours" at the top of this file.

- **The split moves with the content:** luxury about 75 · 20 · 5, dense dashboard about 80 · 15 · 5. With a strong photo,
  take colour away from the helper elements. Never add a second loud CTA just to reach 10 %.
- **Start from one colour** of the existing identity or an approved photo. Try it first as accent, then as surface, and
  keep the version that gives the clearer priority.
- **Token roles:** canvas, surface, text, muted, border, action, on-action, focus, success, warning, danger. Primitives
  first, roles on top. Muted text still passes contrast. The brand colour is never the only sign of success.
- **States:** hover changes lightness, pressed adds an inner outline, selected adds a symbol, disabled says what is missing (#48).
- **Dark mode is redrawn, not inverted:** separate levels for depth, fewer large bright areas, contrast measured again.
  Respect the system setting and a manual choice, and test `forced-colors`.
- **Charts:** direct labels, different point shapes and patterns, never colour alone.
