# Effects catalogue LXXVI (#1741–#1747): seven ways to open a site

Ready code: `references/design-terms/demos/heroes-seven-openings.html` (one file, pictures in `physical/`, no library, no network). The companies are invented.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1741 | One line is the whole loader | `heroes-seven-openings.html#line` | perfume, fashion, studios | The line fills with what has really arrived (picture and fonts), then shrinks to the right while the hero fades in. Web Animations, nothing hidden by CSS. |
| 1742 | A cut-out that changes shape | `heroes-seven-openings.html#notch` | hotels, restaurants, property | The outline of the picture is one `path()` with the cut-out in it; width and depth follow a spring. Its content is measured for each of three states. |
| 1743 | Pictures in orbit, a word that moves | `heroes-seven-openings.html#orbit` | carriers, galleries, agencies | A rounded path keeps the pictures off the words. The word slides inside its brackets and leans with its speed. Pause button. |
| 1744 | A film between the letters | `heroes-seven-openings.html#grow` | makers, food, travel, film | The frame is one variable and the letters hang on its edges, so they are pushed out as it grows. The film here is a photo in three moving cuts. |
| 1745 | Cards that travel | `heroes-seven-openings.html#deck` | picture agencies, portfolios, shops | Springs of different strength. Cards lean away from the cursor, gather on scroll and slide under the next section. |
| 1746 | The headline loads first | `heroes-seven-openings.html#first` | museums, events, culture | The heading is already in its final place; an animation shows it in the middle, word by word, and lets it travel home. |
| 1747 | Paint the colour back | `heroes-seven-openings.html#paint` | photographers, painters, restorers | A brush of 34 hairs paints a mask on a canvas; the coloured photo shows through it. Scroll brings the next work. A button paints for keyboards. |

## Rules

1. An opening never costs more than about two and a half seconds, plays once per visit and leaves the page complete when script or motion is missing. Animate from the hidden state; do not hide with CSS.
2. A loader shows real loading. If everything is there, it is short.
3. One of these per site, and only as the first screen. The rest of the page stays calm.
4. Add the main action of the business to the hero. These pages show only the motion.
5. Text and moving pictures never cross: give the pictures a path around the words and test it while it moves.
6. What runs longer than five seconds has a Pause button. What needs a cursor has a button that does the same.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; no cut text, no picture over words while the orbit runs, letters beside the film at the start and gone at the end, cards fully under the next section, replay, pause, painting by pointer and by button.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
