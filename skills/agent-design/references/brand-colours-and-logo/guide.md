# Three site colours and a logo, from the brand

Two separate jobs. Do only the one that was asked for.

- **A. Three colours (60/30/10)** for a site or app: chosen so that they really belong together and suit the business.
- **B. A logo**, when there is none or the old one has to go.

Commands run from the folder of this skill. They send nothing anywhere.

```
python -X utf8 scripts/brand/brand.py match --words "fish taverna, warm"        known trios for a trade or character (English or Greek)
python -X utf8 scripts/brand/brand.py match --colour "#f26b1d"                   trios with the brand colour kept as it is
python -X utf8 scripts/brand/brand.py match --logo logo.png --out out/           colours read from an existing logo
python -X utf8 scripts/brand/brand.py new --words "calm hotel" --seed 7          new trios that are in no list
python -X utf8 scripts/brand/brand.py judge "#ffffff,#12355b,#f26b1d"            do these three fit? If not, what to use instead
python -X utf8 scripts/brand/brand.py measure shot.png --colours "#a,#b,#c"      real shares on the finished page
python -X utf8 scripts/brand/brand.py outline font.ttf "Name" --out name.svg     a wordmark as shapes, without the font
python -X utf8 scripts/brand/brand.py sheet mark.svg --colours "#a,#b,#c"        test sheet for a logo
```

Live: `references/design-terms/demos/three-colours-that-fit.html`, `references/design-terms/demos/logos-from-the-brand.html`.

## A. Three colours

1. **What is fixed?** Approved brand colours stay exact. They need not be the 60: an orange brand is usually strongest as 10.
2. **Say the business in words**: trade, character, hour, material. Run `match`; for something nobody else has run `new` with
   two or three seeds. Both can keep the brand colour.
3. **Choose with a reason from the business**, not "modern" or "trustworthy". Write it in one line: "petrol like the harbour at
   six, sand like the nets, orange like the buoys".
4. **Look.** Open `preview.html` or the first screen of the page. The judge finds clashes; it has no taste. A score of 100 can
   still be dull or wrong for the trade.
5. **Give each colour its job**: 60 page and large surfaces; 30 one big block, band or footer, in one place and not in crumbs;
   10 the one action and one sign. Text uses the matching `--on-...` colour.
6. **Measure** the finished page on two or three screens with `measure`. Photos and text are not counted.

What makes three colours belong together, and what the judge checks:

| Holds | Breaks |
|---|---|
| one colour and two neutrals | all three are strong |
| opposites with different lightness: navy and orange | opposites with equal lightness: they vibrate (red on blue) |
| one family, clearly light, middle and dark | two nearly equal colours: looks like a printing mistake |
| white, blue, orange: white carries, blue answers, orange calls | the accent is paler than everything around it |
| one light and one dark among the three | a grey accent |

**More rules**

- A light accent on a light ground (yellow on turquoise) is seen by colour only: dark label, dark outline, never small text.
- Large mustard or brown-yellow surfaces look dirty on many screens; neon turquoise on a warm ground looks borrowed.
  `new` avoids both.
- Shades of the three are allowed (hover, border, quiet text). A fourth colour is not, except for error and success.
- Dark mode: the 60 becomes the darkest member or a deep shade of its hue; the accent usually stays. Judge the dark trio again.
- Compare with the last projects: `creative-engine` must not see the same trio twice.

## B. A logo

Look first for an existing logo and ask whether it stays. Then:

1. **Collect five facts** nobody else in the street can say: what they make, how, where, when, for whom, what the name means.
2. **Write eight one-line ideas**, each from one or two facts ("bakery that starts at half past four" + "round loaf" = the cuts in
   the loaf are clock hands). Strike out the first three that any firm in the trade could have: tooth for a dentist, roof for a
   builder, leaf for anything green, swoosh, hexagon, a letter in a gradient.
3. **Choose the kind**: only the name (short or unusual name), a letter, a picture, or picture and name. No fact worth drawing?
   Then a well-set name with one changed letter is better than an invented symbol.
4. **Draw two or three directions** as SVG on a 100 by 100 grid, in one colour, from few filled shapes. Cut shapes out with a mask
   or `evenodd`, not with a white shape on top. Nothing thinner than 7 units, no gap under 5. Correct by eye: round shapes go a
   little over the line, the middle sits slightly high.
5. **Name**: choose a font whose licence allows logos (SIL OFL does), check every letter of every language, turn it into shapes with
   `outline`, then correct the gaps between letters by hand; the command does not kern.
6. **Test sheet**: `sheet`, and look at each field: 16 px, one colour, white on black, blurred, upside down, mirrored. If it clogs at
   16 px draw a small version with fewer parts.
7. **Three colours** for it with part A. The logo works in one of them alone.
8. **Show** the directions with the fact behind each, on a real place of this business (sign, van, cup, app icon), and say which one
   you would take. The owner decides.

**Files to hand over:** `logo.svg` (mark and name), `mark.svg`, `logo-white.svg`, `logo-black.svg`, `favicon.svg` and a 180 px PNG for
phones, a 1200 by 630 picture for link previews, the colour CSS, and ten lines of rules: free space around it (half the height of
the mark), smallest size, allowed grounds, what not to do.

**Say it honestly**

- No trademark search was made. Before registering or printing, the owner needs one (EUIPO, the national office, a lawyer).
- Do not redraw or approach a known company's logo, also when asked for "like X". Take the quality, not the shape.
- Picture generators give pixels, wrong letters and unclear rights: use them for mood at most, and only after naming the cost.
- A mark made in a minute is a sketch. Say so.

## Before delivery

- [ ] The three colours have a reason from this business, and `judge` finds no clash.
- [ ] Text contrast is at least 4.5 on all three; the accent marks only what can be pressed plus one sign.
- [ ] `measure` ran on the real page, not on the plan.
- [ ] Logo: seen at 16 px and in one colour; SVG contains shapes only, no font and no picture.
- [ ] What was not checked is written down (trademark, print, colour on fabric).
