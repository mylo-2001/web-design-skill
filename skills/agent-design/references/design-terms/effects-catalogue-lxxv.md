# Effects catalogue LXXV (#1733–#1740): sections that answer the client

Ready code: `references/design-terms/demos/trade-sections-eight.html` (one file, no library, no network, everything drawn by code). The companies, rates and prices are invented.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1733 | What stays from one invoice | `trade-sections-eight.html#invoice` | accountants, tax advisers, payroll | One sheet is shown four times, each time another slice of it; the slices move apart and each names its amount. Labels are pushed apart when a slice is thin. |
| 1734 | Where the sun reaches | `trade-sections-eight.html#sun` | estate agents, architects, builders | Real sun angles for the latitude. Every window throws its own patch, cut off at the walls of its room by a clip path. |
| 1735 | The same letter, months apart | `trade-sections-eight.html#level` | language schools, courses, coaching | Words are matched between two versions. Those that stay glide to their new place, new ones fade in and are underlined. |
| 1736 | Tell us what you avoid | `trade-sections-eight.html#plate` | restaurants, hotels, catering | Three groups: fits, fits with a change the kitchen names, does not fit. The list sorts itself and the rows glide. |
| 1737 | Come when there is room | `trade-sections-eight.html#quiet` | gyms, pools, museums, offices | One locker for every person who fits. The chosen hour fills them, and a sentence names the quietest hour. |
| 1738 | What it needs at this mileage | `trade-sections-eight.html#service` | garages, machine service, boilers | Parts of an SVG side view turn red when their interval is reached; the list says what is due and when the rest comes. |
| 1739 | Who is on duty now | `trade-sections-eight.html#duty` | pharmacies, vets, emergency trades | The turn is computed from the date in the town and changes at 08:00. The way is an SVG path that draws itself. |
| 1740 | What we pay when it happens | `trade-sections-eight.html#cover` | insurers, warranties, service plans | A house in section shows the damage; one bar divides it into what is paid and what is not. Gaps are named. |

## Rules

1. Start from the question clients ask on the phone. The heading or the first sentence is the answer, the drawing is the proof.
2. Say it in words as well: every drawing has a sentence that changes with it, so it works for a screen reader and for somebody in a hurry.
3. Show the gap as openly as the offer: the dish that does not fit, the damage that is not covered, the full hour.
4. Real rates, dates, intervals and duty rotas come from the client and need an owner who keeps them current. Without one, leave the section out.
5. Tax, health, allergy and insurance content carries its limit next to it, and a professional checks it before it goes live.
6. Sums must add up on the screen: compute the parts from the shown total and test it.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; contrast, 44 px targets, keyboard, sums, noon sun depth against values worked out by hand in three seasons, and the change of duty at 08:00 in winter and summer time.
**Not checked:** Safari, Firefox, a real phone, a screen reader.
