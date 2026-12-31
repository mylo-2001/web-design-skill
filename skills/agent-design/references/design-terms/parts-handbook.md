# Parts handbook: the working parts a site or app needs

The effects catalogues cover what is seen. This file covers the parts that must **work**: shop, booking, forms, accounts,
app screens, navigation, charts, AI screens and whole page types, plus historic styles, type and modern CSS that the
other files do not explain. One rule per part. Open only the section you need.

Sections: [Shop](#shop) · [Booking](#booking) · [Forms and accounts](#forms-and-accounts) · [App screens](#app-screens) ·
[Navigation and search](#navigation-and-search) · [Footers](#footers) · [Heroes that answer the visitor](#heroes-that-answer-the-visitor) ·
[Page types](#page-types) · [Charts](#charts) · [Maps](#maps) · [AI screens](#ai-screens) · [Media](#media) ·
[Historic and net styles](#historic-and-net-styles) · [Type](#type) · [Layout and CSS](#layout-and-css) · [Checks](#checks)

## Shop

| Part | Rule |
|---|---|
| Quantity stepper | Number field with minus and plus, 44 px each. Typing stays possible. At the limit say why ("6 left"). Minus at 1 does not silently delete |
| Mini cart, cart drawer | Opens after adding only if it does not block the next pick; otherwise a short message with a link. Dialog: focus goes in, Escape closes, focus returns |
| Sticky add to cart | Appears when the real button leaves the screen, shows variant and price, never covers the cookie notice or the last line |
| Variant availability | Sold-out sizes stay visible and selectable, marked with text or a line and not only paler, and lead to "tell me when it is back" |
| Stock status | Real numbers or nothing. "Only 2 left" that is not true is a deceptive pattern |
| Delivery estimate | A date range, not "3 to 5 working days". Show it before checkout |
| Shipping cost | On the product page or in the cart from a postcode. A surprise at the last step loses the order |
| Pickup point | List and map show the same places; the list alone is enough. Opening hours beside each |
| Guest checkout | First and equal choice. Offer an account after the order, with one password field |
| Express checkout | Wallet buttons above the form, a clear "or", and only those the device supports |
| Payment failure | Keep every field and the cart, say what to do next, never charge twice (idempotency key on the server) |
| Payment redirect | Say where the visitor goes and that they come back. Handle a return without a result |
| Cross-sell | Two or three things that fit what is in the cart. After the main choice, never as a gate before payment |
| Bundle builder | Slots that fill, running total, saving in money. An unfinished set says what is missing |
| Rating breakdown | Bars per star that filter the reviews. Show the count. Do not hide low ones |
| Size conversion | Table by country plus the body measure in cm and how to measure. "Runs small" from real returns only |
| Engraving, personalization | Live preview in the real font and limit, accepted characters listed (Greek too), and "cannot be returned" before adding |
| Compare tray | Up to four items; show only rows that differ, with a switch for all |
| Quick shop | Works only for products with one choice. Otherwise link to the page |
| Save for later | Under the cart, survives a new visit, says when the price changed |
| Order timeline | Steps with dates that happened and one expected date. State also in text |
| Subscription | Price per delivery, next charge date, pause and cancel as easy as start |

## Booking

| Part | Rule |
|---|---|
| Availability calendar | Closed days are not only grey: add "full" for screen readers. Arrow keys move by day, Page Up and Down by month |
| Fare calendar, flexible dates | Lowest price per day in the cell, the cheapest also marked with a word |
| Party size | Stepper with adults and children apart; ask the ages only when they change the price |
| Seat map | Zoom, legend, row and number in text, plus "best seats together" as a button. A plain list is the other way in |
| Time slots | Show the time zone when the visitor can be elsewhere. Hold a slot with an honest timer, and allow more time |
| Waitlist | Say the position or the odds and how the visitor will be told |
| Cancel and move | The last free date in words ("free until Friday 14:00") beside the price, not in the terms |
| Summary | Stays visible, every line can be changed, total with tax |

## Forms and accounts

| Part | Rule |
|---|---|
| Password | A show button, paste allowed, `autocomplete="new-password"` or `current-password`. Length first (12 or more), no odd rules |
| Strength meter | Words, not only colour, and one hint that helps. Never the only check; the server decides |
| Magic link | Say which address it went to, how long it lasts, resend after a wait. Works when opened on another device |
| One-time code | One field, `inputmode="numeric"`, `autocomplete="one-time-code"`, paste works |
| Account recovery | The same answer whether the address exists or not |
| Manage sessions | Device, place, last use, "this one" marked, sign out of all others |
| Address lookup | Suggestions plus "type it myself". Every part stays editable |
| Phone | Accept spaces and +30. Country picker preset from the language, not required |
| Date of birth | Three fields or typed text. No calendar that opens at today |
| Validate on blur | After the visitor leaves the field; clear the error while they fix it. Never on the first letter |
| Conditional fields | Appear directly below the question that opened them. Hidden answers are not sent |
| Branching form | Progress by what is left, back keeps answers, a summary where each answer can be changed |
| Save and resume | Say "saved at 14:32" and how to return. Never keep card data |
| Unsaved changes | Warn only when something changed. Offer save, discard and stay |
| Double sending | Disable after the first press with a visible state, and make the server ignore the repeat |
| File picker | Allowed types and size before choosing, progress per file, remove, retry. Dropping is an extra way |
| Rich text editor | Few tools, keyboard shortcuts, paste is cleaned, output is sanitized on the server |
| Signature pad | Also allow a typed name. Clear button. Works with a finger without scrolling the page |
| Consent box | Never pre-ticked. One box per purpose |

## App screens

| Part | Rule |
|---|---|
| Split panes | Divider is a focusable `separator`, moves with arrow keys, double click resets, size is remembered |
| Contextual toolbar | Shows near the selection, never over it, and the same actions exist in a menu |
| Bulk edit | "Select all 240", count always visible, preview before change, undo after |
| Lasso selection | Shift adds, Alt removes, and rows have checkboxes for everyone else |
| Treegrid | Use `role="treegrid"` only with the full arrow-key behaviour. Otherwise a table with expand buttons |
| Frozen columns | At most one or two; a shadow only while there is something beneath |
| Column picker | Order, show, hide, reset. Saved per person |
| Long tables | Virtualize from about 500 rows, keep `aria-rowcount`, and give a print or export without it |
| Table on a phone | Cards with the two fields that decide, the rest on opening |
| Notification center | Unread by a dot and a word, grouped, mark all as read, settings per kind |
| Activity log | Who, what, from what to what, when. Filter by person and thing. Cannot be edited |
| Permission matrix | Roles across, actions down, words in the cells ("can edit"), changes saved together after a summary |
| Permission request | Say who decides, let the visitor write a reason, show that it was sent |
| Presence, live cursors | Names and colours with contrast, fade when idle, can be switched off |
| Conflict | Show both versions with the differences; never let the last save win in silence |
| Shortcut help | Opens with `?`, searchable, shows ⌘ or Ctrl by system. Single-letter keys can be switched off |
| Compact mode | Changes spacing, not type size below 13 px, and keeps 24 px targets at least |
| Workspace switcher | Shows the current one always; switching keeps the same kind of page when it exists |

## Navigation and search

| Part | Rule |
|---|---|
| Priority plus | Items that do not fit move into "More" by measured width, most important last to go |
| Breadcrumb overflow | Keep first and last two; the middle opens from "…" |
| Language switcher | Name each language in itself (Ελληνικά, English), no flags, keep the same page, `hreflang` and `lang` set |
| Region switcher | Country, currency and language are three choices |
| Account switcher | Picture and name and address, since names repeat |
| Multi-level phone menu | One level per screen, back with the parent's name, current page marked |
| Swipeable tabs | The tab row scrolls the active one into view; swiping is extra and does not fight the browser's back gesture |
| Thumb zone | Main action in the lower third, destructive ones out of it |
| Diagonal corridor | A submenu stays open while the pointer travels toward it (triangle or about 200 ms) |
| Table of contents | Marks the section being read, `aria-current`, does not write a history entry for each |
| Alphabetical index | Letters without entries stay but are not links. Greek and Latin apart |
| Version selector | Old versions carry a line with a link to the current page |
| Predictive search | Suggestions as a `combobox`: arrows move, Enter takes, Escape closes. Mark the part that was not typed |
| Greek search | Match without accents and final sigma, and Greeklish if the visitors write it |
| No results | Say what was searched, offer the nearest spelling, categories and a person. Never an empty page |
| Filters | Count per option, chips that remove, state in the address, on phones a sheet with "Show 24 results" |

## Footers

| Part | Rule |
|---|---|
| Find a branch | Postcode first, position only after a press. Next opening hour in words |
| Appointment, donation | One step in the footer (day, or amount), the rest on its page |
| Service status | From the real source with a time. If the source is silent, say so, not "all good" |
| Newsletter choice | Topic and how often, not only an address |
| Privacy choices | A constant link that reopens the consent window |
| Carbon badge | Only with the method and date linked |
| Last viewed | Kept on the device, with a clear button |
| Next case | Picture and name of the next one; the press carries the picture over (view transition) |
| Imprint and hours | Selectable text, `tel:` and `mailto:` links, address as `<address>` |

## Heroes that answer the visitor

| Part | Rule |
|---|---|
| By role | Two or three doors ("I rent", "I let"). The choice changes the page and stays changeable |
| By place | Guess from the language or ask. Never block the page with a position request |
| By time | Open or closed now, breakfast or dinner. Uses the business's time zone, not the visitor's |
| Returning visitor | "Continue with your order" as a small line, no full greeting and no profile guess |
| Search first | One field, three examples that can be pressed, results without a new page |
| Live quote | Two or three inputs, price at once, what it includes, no address needed to see it |
| Real size | Something known beside the product (hand, sheet of paper), with the measure in text |
| Floor plan | Rooms are buttons with names and areas; the same list stands below |
| Poster to film | Still picture first (that is the LCP), film loads after, silent, with pause |
| Panorama | Drag, arrow keys and two buttons; never turned by the phone's movement alone |

## Page types

| Page | What must be there |
|---|---|
| Restaurant menu | HTML text, not a PDF. Allergens, prices, vegetarian sign with a word, last changed on |
| Careers | Pay range, place, how the choice is made and how long, a form without an account |
| Order history | Search, reorder, invoice, return, state in words |
| Course player | Chapters, where you stopped, speed, captions, transcript, notes with a time |
| Forum | Answered or not, the best answer first, date, report button, code and quotes readable |
| Developer portal | A first request that works in five minutes, keys, errors with causes, version, copy buttons |
| Maintenance | HTTP 503 with `Retry-After`, what still works, when it returns, another way to reach you |
| Accessibility statement | Level aimed at, known gaps, date, a contact that answers |
| Municipality | Search and the ten most wanted tasks first; documents second; plain words |
| Live blog | Newest first with times, key points pinned, new posts wait behind a button |
| Obituary, crisis | No effects, no advertising, no counters; calm pace and large text |
| Tag or empty archive | A sentence about the topic, neighbours, no dead end |
| Investor relations | Next date, last report, file size and type beside each link |

## Charts

| Chart | Use it for, and the trap |
|---|---|
| Dumbbell | Two values per row, before and after. Sort by the gap |
| Slopegraph | Rank or value at two times for up to about ten lines. Label at the ends, no legend |
| Indexed lines | Different sizes from the same start (100). Say the base date |
| Beeswarm, strip | Every case visible, up to a few hundred |
| Ridgeline | Shape of many groups. Overlap must not hide a peak |
| Histogram, density | Say the bin width; a smooth curve invents values beyond the data |
| Error bar, band | Always say what it is: standard error, 95% confidence or prediction are different things |
| Fan chart | Forecast that widens. Mark clearly where measured ends |
| Hexbin | Thousands of points on two axes. Legend for the count |
| Chord, arc | Flows among up to about eight groups. Otherwise a matrix |
| Alluvial, Sankey | Where people go between steps. Widths must add up |
| Waffle, isotype | One share for a wide audience, 100 cells |
| Marimekko | Two shares at once; needs numbers in the cells |
| Funnel | Bars with counts and loss per step; a drawn funnel shape lies about area |
| Parallel coordinates | For exploring with brushing, not for a public page |
| Horizon, streamgraph | Dense or pretty, hard to read values from. Give the plain version |
| Legend that filters | Buttons with `aria-pressed`; hiding a series keeps the axis or says that it changed |

For everyone: a sentence with the finding above the chart, the data as a table one press away, shape or label besides colour.

## Maps

Clusters with a count that open on zoom. Areas coloured by a **rate**, circles sized for totals (by area, not radius).
Travel-time areas (isochrones) say by which means and at what hour. A floor selector shows the building's order, top
floor on top. One finger scrolls the page and two move the map. Every place is also in a list.

## AI screens

| Part | Rule |
|---|---|
| Plan before action | Steps that can be edited and removed, then one button to start |
| Approval | What, where, how much. Dangerous steps one by one, never "approve all" for them |
| Diff viewer | Added and removed with signs besides colour, accept per part, wrap on phones |
| Artifact preview | Result beside the talk, versions, copy, download, runs isolated (`sandbox`) |
| Retry | Keeps the earlier answer and lets the person switch between them |
| Branch | Editing an old message makes a new path; the old one is reachable |
| Citations | Number opens the exact passage. A source that does not support the sentence is worse than none |
| Uncertainty | In words at the sentence concerned, not a percent nobody can check |
| Hand over to a person | Always findable, passes the talk along, says the waiting time or the hours |
| Suggested replies | Two or three, short, and they fill the field instead of sending, when the step cannot be undone |
| Attachments | Name, size, what was read of it, remove |
| Cost | Estimate before a long run, real use after |

## Media

Cinemagraph: one small area moves in a still picture, seamless loop, no sound, pause. Audio picture: starts after a
press, has a still state. Subtitles: selectable, on by default when sound carries meaning. Transcript: the line being
spoken is marked, a press jumps there, search finds words. Scroll-linked film: short image sequence or a video with
dense keyframes; the text does not depend on it. AR: a button only where it is supported, with a normal 3D view or
photo beside it. Phone tilt: needs permission on iOS, tiny range, off with reduced motion.

## Historic and net styles

Take the **principle**, not a costume. One style leads.

| Style | What makes it | Fits, and the risk |
|---|---|---|
| Arts and Crafts | Dense plant patterns, framed pages, heavy old-style letters | Print, wine, craft. Too busy for tools |
| Art nouveau | Whiplash curves, drawn letters, frame and picture grow together | Perfume, café, theatre. Unreadable letters in text |
| Viennese Secession | Square grids, gold, narrow block letters, much emptiness | Gallery, jewellery |
| De Stijl | Black bars, unequal fields, red blue yellow | Architecture, toys. Turns into a cliché bento |
| Suprematism, Constructivism | Diagonal, few colours, photo cut-outs, large type as a sign | Culture, events. Keep politics in mind |
| Dada, photomontage | Cut letters, mixed scales, chance | Festival, music. Links must still look like links |
| New Typography | Asymmetry, small sans, bars that lead the eye | Publishers, studios |
| Mid-century modern | Flat organic shapes, warm muted colours, witty drawings | Furniture, children, coffee |
| Op art | Fine repeated lines that seem to move | Music, fashion. Can cause discomfort: never large and moving |
| Psychedelia | Letters that fill a shape, vibrating complementary colours | Records, festivals. Never for reading |
| New Wave, Swiss punk | Swiss grid broken: stepped lines, wide tracking, layers | Culture, schools of design |
| Postmodernism | Quotes from other times, columns and squiggles, irony | Lifestyle goods. Ages fast |
| Baroque, rococo | Drama of light, ornaments, gold; rococo paler and lighter | Hotels, sweets, opera |
| Vaporwave, retrowave | Pink and cyan, busts and grids; retrowave with sun and car | Music, games |
| Frutiger Aero | Gloss, water, sky, green, optimism of 2006 | Eco, nostalgia for that time |
| Cassette futurism | Beige plastic, thick buttons, amber screens | Hardware, audio, tools |
| Solarpunk | Plants and technology together, daylight, handmade | Energy, city, food |
| Steampunk, dieselpunk | Brass and gears; steel and rivets | Games, escape rooms |
| Demoscene | Effects by code, raster bars, scrolling text | Developers, events |
| Analog film | Halation, grain, edge marks, warm shadows | Photography, weddings |
| Xerox, tabloid | Hard black, copier noise, shouting headlines | Music, campaigns |
| Clinical clarity | White, one calm colour, large plain answers | Health. Cold without real people |

## Type

Names by shape: **Garalde** (Garamond, calm text), **transitional** (Baskerville), **Didone** (Bodoni, needs size),
**Egyptian** (even slabs), **Clarendon** (bracketed slabs), **Scotch** (news), **fat face** (posters only), **glyphic**
(cut in stone), **Tuscan** (split ends, signs), **Fraktur and uncial** (one word).

- Greek: check ά έ ή ί ό ύ ώ ϊ ΐ, the final ς, capitals **without** accents (`text-transform: uppercase` needs `lang="el"`),
  polytonic when old texts appear. The Latin and Greek of one family can differ in weight: look at both side by side.
- `hyphens: auto` works only with the right `lang` and where the browser has a dictionary; look at the result.
- Numbers, dates and money through `Intl` with the page's locale: 1.250,00 € in Greek, €1,250.00 in English.
- Right-to-left: logical properties (`margin-inline-start`), mirror arrows but not clocks, players or logos.
- Justified text only at 60 characters or more and with hyphenation. Paragraphs either indented or spaced, not both.
- Variable axes: `wght wdth opsz slnt ital`. Animate weight only on few, large letters: it changes the width and lays the line out again.

## Layout and CSS

| Technique | Use |
|---|---|
| Subgrid | Titles, texts and prices of neighbouring cards share the same rows |
| Holy grail | Header, footer, main and two sides with `grid-template-areas`; order in the HTML stays main first |
| Pancake stack | `grid-template-rows: auto 1fr auto; min-height: 100dvh` keeps the footer down |
| Intrinsic grid | `repeat(auto-fit, minmax(min(100%, 18rem), 1fr))`: no breakpoints, no overflow at 320 px |
| Container queries | A component answers to its place, not the window. Units `cqi` with `clamp()` |
| Style and scroll-state queries | Newer and not in every browser: only as an extra |
| `@property` | Makes a custom property animatable (gradient angle, number) |
| `interpolate-size`, `@starting-style` | Height to auto, first appearance. As an extra; without them it just appears |
| `oklch`, relative colour | Steps of equal lightness; clamp for screens without P3 and check the contrast of the result |
| `color-mix()` | Hover and border tones from one colour |
| Cascade layers | `@layer reset, base, components, utilities` ends fights over specificity |
| `prefers-contrast`, `forced-colors` | Borders instead of shadows; test with Windows contrast themes |
| `prefers-reduced-data` | Hardly supported. Do not rely on it: make the light version the default |
| Foldable, ultrawide | Nothing on the fold; on very wide screens grow margins and columns, not the line length |

## Checks

Try each part with: a 40-letter name, Greek and English, zero and one and 10,000 items, a slow network, no network, zoom
400%, keyboard only, a second press on the button, the back button, and two open tabs. A part that was not tried this
way is reported as not tried.
