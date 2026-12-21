# Worked e-shop: editorial boutique (handmade candles and home fragrance)

A complete, shipped e-shop design written down as a recipe. Use it when the job is a small premium shop whose
products are bought as gifts or for the home: candles, diffusers, soap, ceramics, tea, jewellery, stationery,
flowers. Take the structure and the rules; change the palette and the words to the brand you are building.

Everything below was built, rendered and checked on a real shop (Greek and English, phone and desktop, light and
dark). Names of the shop and its owner are left out on purpose.

## 1. The case

| | |
|---|---|
| Visitor | mostly on a phone, often buying a gift; second group buys for their own home again and again |
| Task | find a scent or a gift fast, trust the shop, pay by card or instant bank transfer |
| Obstacle | "is this small shop real and will it arrive?", "which scent?", "is it a good gift?" |
| Main action | add to cart → checkout; second: build a gift box, buy a gift card |
| Success | orders and repeat orders; gift-builder and gift-card use; newsletter sign-ups |

## 2. Direction: "the journal"

Chosen over two other compositions (bright product grid; dark cinematic hero): the shop reads like a printed
journal or a perfumer's catalogue. Warm paper, black ink, one brass accent, serif headings, thin rules, a lot of air.
Products are photographed on calm backgrounds and sit in thin frames. Nothing glows, nothing bounces.

Why it won: it fits handmade goods and gifting, it looks unlike template shops, and the calm frame makes
product photos the only colour on the page.

## 3. Tokens

Two themes from the same names. Write components against the semantic names only.

| Token | Light (paper) | Dark (night) | Use |
|---|---|---|---|
| `--surface-canvas` | `#f3f0e8` | `#050504` | page |
| `--surface-paper` | `#fbf8ef` | `#060605` | raised blocks, drawer |
| `--surface-muted` | `#e7dfd1` | `#0a0908` | wells, placeholders |
| `--ink` | `#15110e` | `#efe4cf` | text |
| `--ink-muted` | `#473d33` | `#b3a186` | secondary text |
| `--accent` | `#7f5c2c` | `#c5a060` | brass: links, small marks, prices on hover |
| `--rule-hairline` | `rgba(52,42,32,.12)` | `rgba(159,111,54,.28)` | dividers |
| `--frame-border` | `rgba(52,42,32,.28)` | `rgba(196,147,78,.46)` | product frames |
| `--header-surface` | `#f9f2e7` | `#040403` | header and footer |
| `--btn-solid-bg` / `-fg` | `#efe7d7` / `#211912` | — | primary button: pale, not loud |

- Hero photos carry a three-stop dark scrim (`.42 → .42 → .56`) so white serif text always passes contrast.
- Layout width `--site-max: 1320px`; one shared transition `0.22s ease` for colour and border changes.
- No red anywhere except real errors. Sales use black and brass, never a red badge.

## 4. Type

| Role | Font | Fallback |
|---|---|---|
| Display headings | Playfair Display | Georgia, serif |
| Body and long text | Cormorant Garamond | Georgia, serif |
| Hero lines | Lora | Georgia, serif |
| Navigation, labels, buttons | Montserrat (small, tracked caps) | system-ui |

Greek: these webfonts ship Latin only, so Greek text falls back to **Georgia**. That was kept on purpose: Georgia's
Greek reads like a journal and the owner liked it. Before swapping a font on a Greek site, check its Greek glyphs
(`design-terms` typography library) and do not change a fallback the client has approved.

## 5. Structure and navigation

- **Header**: logo centred, few top links, cart and account icons; a side drawer holds the full menu.
- **Side drawer**: two columns on desktop, links on the left and a feature photo on the right that changes with the
  hovered link. Prime the first photo when the page loads; if it is only set on the first hover, the drawer opens on
  a broken image after a refresh.
- **Home intro**: a short brand intro is a fixed overlay above the page, isolated from it. Do not wrap the page in a
  transform-based "inertial" scroll container: it broke sticky elements, anchors and fixed overlays. One scroll engine
  only (Lenis), driven by a single raf.
- **Footer**: four columns (shop, help, legal, contact), with a separate "Legal" column holding terms, privacy,
  cookies, returns, withdrawal form and legal notice.

## 6. Page set

Home · collection · category pages (candles, home fragrance) · product · new arrivals · gift guide · gift builder ·
gift cards · business gifts · loyalty club · seasonal and Black Friday campaign · journal · inspiration · care guides
(candles, diffusers) · how it works · FAQ · about · contact · cart · checkout · account (orders, returns, saved
addresses) · payments · shipping and returns · terms · privacy · cookies · legal notice · review policy · 404.

Titles, headings and descriptions use the phrases people actually search ("scented candles for a gift", "reed
diffusers", "corporate gifts"), not brand poetry.

## 7. Product and commerce patterns

- **Product card**: thin frame, photo with fixed aspect ratio, name in serif, price in tabular figures, one quiet
  "add to cart". Hover only on pointer devices (`@media (hover: hover) and (pointer: fine)`).
- **Product page**: gallery left, buying block right (sticky on desktop); scent notes, burn time, size, care, then
  reviews with customer photos. Never invent materials or allergens: only what the maker confirmed.
- **Cart and checkout**: one column on the phone, summary beside the form on desktop; free-shipping threshold shown
  as the amount still missing; card and instant bank transfer only (no cash on delivery). Age and legal checks are
  stated plainly near the button.
- **Gift builder**: choose box, products and card message; each choice fills its place in the drawing and the total
  follows (see the Builder stage in `guide.md`).
- **Campaigns**: seasonal emails and a Black Friday page in black and brass with a calm countdown; when the campaign
  ends the page shows only the countdown to the next one. Discounts and coupons never stack silently.
- **Loyalty club**: rewards for repeat buyers, explained in three short steps.

## 8. Images

- Serve photos as WebP in three widths (`-480w`, `-960w`, `-1440w`) with `srcset`; never link the heavy source PNGs.
- Lazy-loaded images inside a hidden menu or drawer may never load: give them `loading="eager"` or set them on open.
- Every image has width/height or `aspect-ratio` (no layout shift); placeholders use `--surface-muted`.

## 9. Motion

Few and slow: fades and small rises on first reveal, 30–80 ms stagger on product rows, image cross-fade in the
drawer. Timings and easing from `emil-design-eng`. Reduced motion shows the final state. No loader, no confetti,
no parallax on product photos.

## 10. Forms and states

- Labels above fields, hints and errors under them, errors that say how to fix.
- A help script that injects a feedback element after every field breaks `input:checked + .box` sibling selectors.
  Use `:has()` or a wrapper, or inject the feedback elsewhere.
- No browser-native dialogs (`alert`, `confirm`): inline confirmations and toasts in the theme.
- Empty, loading, error and success states for cart, account, orders and search.

## 11. Trust

Real address and company details in the legal notice, clear shipping cost and times, return and withdrawal
instructions with a form, review policy, secure-payment marks only for providers actually used, and a contact page
that answers in one working day.

## 12. Before delivery

- [ ] Phone (390 px) and desktop (1280+ px), light and dark, Greek and English.
- [ ] Drawer opens with its photo after a hard refresh; intro does not block scrolling.
- [ ] Contrast of text on hero scrims and of brass on paper in every state.
- [ ] Checkout by keyboard; errors read by a screen reader.
- [ ] No source PNGs requested; no layout shift on product grids.
- [ ] Run the inspector and QA roles of this skill on the rendered pages.
