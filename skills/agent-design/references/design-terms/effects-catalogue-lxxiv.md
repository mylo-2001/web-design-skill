# Effects catalogue LXXIV (#1725–#1732): sections for serious companies

Ready code: `references/design-terms/demos/company-sections-eight.html` (one file, pictures in `physical/`, no library, no network). The companies are invented. This page is the model for the rule "professional by default".

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1725 | One photo at four hours | `company-sections-eight.html#hours` | hotels, restaurants, venues | Two blend layers colour one photograph for morning, noon and evening. At night the untouched photograph shines through a mask at the arches and the pool, so the lamps look real. |
| 1726 | Open the product | `company-sections-eight.html#inside` | watches, tools, devices | The photo is shown twice, each time half clipped; the halves slide apart and the facts stand between them. On a phone they open up and down. |
| 1727 | One photo, every colour | `company-sections-eight.html#colour` | fashion, furniture, paint | An SVG colour matrix finds the wool (red minus green) and colours it from the light in the red channel. Folds and shadows stay. A clip keeps lips and skin out. |
| 1728 | The building at week 30 | `company-sections-eight.html#floors` | builders, developers, project pages | Every part of an SVG elevation has a first and a last week; one slider draws them all and moves the crane. |
| 1729 | The contract in plain words | `company-sections-eight.html#words` | law, insurance, banks | Passages are buttons inside the sentence; the note glides to the height of its line. |
| 1730 | The text makes room | `company-sections-eight.html#wrap` | magazines, stories, about pages | Two floats carry half a circle each as `shape-outside`; picture and both halves share one variable. |
| 1731 | Project list with one window | `company-sections-eight.html#index` | architects, studios, agencies | The new picture opens from the side the visitor comes from, with a slow counter-movement inside. |
| 1732 | Open now, and who is there | `company-sections-eight.html#open` | clinics, offices, shops | Computed for the time zone of the business, with the next opening in words and the week as bars. |

## Rules

1. Each section answers one question a visitor really has: what is it like in the evening, what is inside, which colours, how far is it, what does this sentence mean, are you open.
2. One movement per section, started by the visitor. Nothing loops.
3. A changed photograph must stay honest: the colours shown must exist, and the page says that they are computed.
4. An SVG filter also works where a canvas may not read the picture. Test the edge of the mask at full size on the lightest and the darkest colour.
5. Text that flows around a moving picture: never derive the travel from the height of that text, or both chase each other.
6. Opening hours use the time zone of the business, never that of the visitor.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; contrast, 44 px targets, keyboard, no text under the moving picture, and the clinic at four fixed dates including summer time.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
