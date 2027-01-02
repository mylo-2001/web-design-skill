# Effects catalogue LXXIII (#1697–#1724): cookie banners

Ready code: `references/design-terms/demos/cookie-banners-professional.html` (Greek and English, on the real mechanism) and `references/design-terms/demos/cookie-banners-by-trade.html` (looks only). The businesses are invented. Mechanism to copy, rules and checks: `references/cookie-consent/guide.md`. Start with #1697–#1702 and #1713–#1724; use #1703–#1712 only for a relaxed brand.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1697 | Welcome panel | `cookie-banners-professional.html#welcome` | jewellery, hotels, boutique brands | The house speaks: logo, serif title, two sentences, three columns of equal width. |
| 1698 | Bar with switches | `cookie-banners-professional.html#inline` | technology, energy, construction | Dark bar with a line cookie; switches are visible at once and start off, three actions stand in a column. |
| 1699 | Panel with picture | `cookie-banners-professional.html#split` | perfume, fashion, design | `--cc-picture` fills the left side; on a phone the picture goes away and the words stay. |
| 1700 | Corner card | `cookie-banners-professional.html#card` | online shops, software | 420 px in the corner, the product stays visible. |
| 1701 | Centred panel | `cookie-banners-professional.html#centre` | when the answer is needed first | The page is dimmed by one large shadow. It is still a region, so nothing is locked. |
| 1702 | Quiet bar | `cookie-banners-professional.html#bar` | companies, banks, public services | Full width, white, three equal columns at the end of the line. |
| 1703 | Line cookie with switches | `cookie-banners-by-trade.html#bite` | food, café | Each category that is switched on adds one chip to the drawing. |
| 1704 | Door hanger | `cookie-banners-by-trade.html#door` | hotel, rooms | A rounded panel with a hole, made of one radial gradient. |
| 1705 | Two halves of a ticket | `cookie-banners-by-trade.html#film` | cinema, theatre, events | No and yes are the two halves of one strip with a perforation between them. |
| 1706 | Receipt | `cookie-banners-by-trade.html#till` | shops | A paper strip with a zigzag edge that counts what is switched on. |
| 1707 | Faders | `cookie-banners-by-trade.html#desk` | music, radio | Checkboxes turned into faders; zero is the starting level. |
| 1708 | Letter | `cookie-banners-by-trade.html#letter` | fashion, tailoring | White sheet, serif greeting, one round seal. |
| 1709 | Measuring edge | `cookie-banners-by-trade.html#tape` | construction, joinery | The upper edge is a scale made of two repeating gradients. |
| 1710 | Order pad | `cookie-banners-by-trade.html#pad` | restaurants | Ruled paper: only what is ordered is written down. |
| 1711 | Plain card | `cookie-banners-by-trade.html#calm` | clinics, law, public offices | Says what is not connected with what, switches visible. |
| 1712 | Small bar | `cookie-banners-by-trade.html#pill` | portfolios, studios | One line that grows into the settings. |
| 1713 | Slim capsule | `cookie-banners-professional.html#capsule` | museums, portfolios, short messages | One rounded line in the middle; on a phone it becomes a normal card. |
| 1714 | Dark glass | `cookie-banners-professional.html#glass` | pages where the picture is the product | `backdrop-filter` over a ground that is dark enough for white text even on a white picture; solid where blur is missing or unwanted. |
| 1715 | Card with a brand band | `cookie-banners-professional.html#band` | finance, insurance, advisers | Head in `--cc-band` with logo and `brand` name, plain words below. |
| 1716 | Tiles with switches | `cookie-banners-professional.html#grid` | products, apps, three or more purposes | Each category is a tile; all optional ones start off. |
| 1717 | Side column | `cookie-banners-professional.html#side` | magazines, shops with large pictures | 400 px at the edge, the page stays readable next to it. |
| 1718 | Card that grows | `cookie-banners-professional.html#steps` | travel, booking, services | Choose opens the switches in the same card. With the small mark that opens the settings again. |
| 1719 | Strict black and white | `cookie-banners-professional.html#block` | fashion, galleries | No radius, one thin line, three equal columns. Its settings are tabs with the number of cookies per purpose. |
| 1720 | Loud title, full-width answers | `cookie-banners-professional.html#bold` | sport, events, young brands | Heavy capitals, both answers over the full width with an arrow and an offset line. |
| 1721 | Sheet with fixed answers | `cookie-banners-professional.html#sheet` | large shops, apps, longer explanations | The explanation scrolls inside, the answers stay visible below. |
| 1722 | Small card | `cookie-banners-professional.html#mini` | apps, portfolios, restaurants | Two short lines, two answers, one icon with a name for the settings. |
| 1723 | Two answers, two consequences | `cookie-banners-professional.html#choice` | newspapers, associations, public services | Each answer is a card that says what follows; the sentence is written from the real categories. |
| 1724 | No banner: ask at the map | `cookie-banners-professional.html#place` | sites with one map or video and nothing else | `ask: "place"`: the question stands where the map will be, over an own pale drawing. |

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; equal size and colour of no and yes, contrast, 44 px targets, title not covered, keyboard, Esc, focus return, and for the mechanism that nothing optional runs before the answer.
**Not checked:** Safari, Firefox, a real phone, a screen reader, and the texts by a lawyer.
