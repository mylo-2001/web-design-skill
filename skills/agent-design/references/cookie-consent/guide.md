# Cookie consent: a banner that fits the site and really waits

Two parts: **the mechanism** (nothing optional runs before a yes) and **the look** (it belongs to this business). A beautiful banner
over trackers that already run is a decoration; an ugly correct one is thrown away by the owner. Do both.

- Mechanism, ready to copy: [consent.js](consent.js), [consent.css](consent.css), [example.html](example.html). No library, Greek and English.
- Eighteen professional ways to ask on this mechanism, live: `references/design-terms/demos/cookie-banners-professional.html`. Ten by trade: `references/design-terms/demos/cookie-banners-by-trade.html`.
  Thirteen more styles with colours: #570–#582 in `references/design-terms/effects-catalogue-ix.md`.

## First: does the site need one?

List what the finished site really loads from others or stores on the device: statistics, maps, videos, chat, fonts from a server,
adverts, A/B tests, payment. Open it with an empty browser and look at cookies, storage and network requests.

- Nothing optional? Then **no banner**: a short page that explains the necessary ones is enough. Say this to the owner; it is the best
  result for everybody.
- Can it go? A picture of the map with a link, a video behind its poster, fonts from the own server. Each removal makes the banner shorter.
- The rest becomes two to four categories in plain words: statistics, maps and videos, adverts. Write what **this** site does, not a template.

## The mechanism

1. Put `window.CONSENT` with version, links and categories before `consent.js` (see `example.html`).
2. Every optional script waits: `<script type="text/plain" data-consent="analytics" data-src="…"></script>`. Maps and videos wait as
   `<div data-consent-frame="maps" data-src="…" data-title="…"></div>` and show a button in their place.
3. A button with `data-consent-open` in the footer of **every** page.
4. Colours come from `--second`, `--accent` and their text colours (`brand-colours-and-logo`).

What it does, and what any own version must do as well:

| Moment | Rule |
|---|---|
| before the answer | no optional script, request, cookie or stored value; the page stays usable |
| no | as easy as yes: same row, size, colour, one press; Esc inside the banner also means no |
| choose | switches are off; necessary ones are shown as locked, not as a choice |
| closing the settings | is not an answer: the banner comes back |
| yes | only the allowed categories start, without reloading |
| changing to no | deletes the cookies of that category and reloads, because a running script cannot be stopped otherwise |
| later | the choice has a date and a version; it is asked again when it is old (180 days here) or when categories or texts change |
| storage is blocked | the choice holds for this page, nothing breaks |

`consent:change` is sent with the choice, the version, the source (`banner`, `settings`, `frame`) and what was withdrawn. If the owner must be
able to prove consent, send exactly this to the own server with a random number for the browser. No name, no account, no full IP address.

**Google tags:** keep the tag itself behind the yes (basic mode). In advanced mode the tag loads and sends signals before any answer; choose
that only when the owner's legal adviser agrees. With consent mode set `ad_storage`, `ad_user_data`, `ad_personalization` and
`analytics_storage` to `denied` first, and update them from `consent:change`.

## The look

**Professional by default.** The banner is the first thing a visitor reads; it must look like the owner's own stationery, not like a plugin
and not like a joke. Choose with `look`, then give it the brand:

| `look` | Fits | Needs |
|---|---|---|
| `welcome` | jewellery, hotels, restaurants, boutique brands | `logo`, a display face in `--cc-display` |
| `inline` | technology, energy, construction; two or three categories | short text; below 380 px the switches move into the settings |
| `split` | perfume, fashion, design | `--cc-picture`, a picture the site already loads |
| `card` | online shops, software | nothing; the product stays visible |
| `centre` | when a map or video on the first screen depends on the answer | a good reason: it stands in front of the page |
| `bar` (default) | companies, banks, clinics, public services | nothing |
| `capsule` | museums, portfolios | very short title and text, one line each |
| `glass` | pages where the picture is the product | a dark `--cc-ground` and light ink; never light glass with dark text |
| `band` | finance, insurance, advisers | `logo`, `brand`, `--cc-band`, `--cc-on-band` |
| `grid` | products and apps with three or more purposes | short category names |
| `side` | magazines, shops with large pictures | a page whose first screen still works with 400 px less |
| `steps` | travel, booking, services | nothing; `choose` opens the switches in the same card |
| `block` | fashion, galleries | black and white, `--cc-radius: 0px`; goes well with `settings: 'tabs'` |
| `bold` | sport, events, young brands | a title of at most five words |
| `sheet` | large shops, apps with a longer explanation | a `text` for every category; the answers stay visible while the text scrolls |
| `mini` | apps, portfolios, restaurants | one or two very short lines |
| `choice` | newspapers, associations, public services | clear category names: they are written into the "yes" card |

**First try to do without a banner.** When a map or video is the only optional thing, use `ask: 'place'`: no banner at all, the question stands
where the map will be and is asked only when somebody wants it. Put an own pale picture behind it with `--cc-frame`. It is the calmest
answer for the visitor and the most beautiful for the page. Not for statistics or adverts: nobody would ever be asked about them.

`settings: 'tabs'` shows the purposes at the side with the number of cookies in each; good from about four purposes or long lists.

Options that work with every look: `badge: true` (a small mark that opens the settings again; the footer button stays as well),
`saved: false` (no short "Your choice is saved."), `delay: 3000` (the page is seen first; nothing optional runs during the wait).

Colours and form: `--cc-ground`, `--cc-ink`, `--cc-accent`, `--cc-on-accent`, `--cc-radius`, `--cc-track`, `--cc-display`, `--cc-picture`.

1. **The brand first:** its logo or its headline face, its three colours, its corner radius. One of them missing and it looks borrowed.
2. **Same weight for no and yes.** Same size, colour and row. No shine, arrow or movement on one of them alone. "Choose" may be quieter.
3. **Words:** one title, one or two sentences that say what this site does. Buttons are plain: "Only necessary", "Accept all", "Choose".
   No wordplay on a button, no guilt, no countdown.
4. **Calm:** one entrance under half a second, none with reduced motion, nothing that loops. No tilt, bounce, confetti or cartoon.
5. **Room:** it does not cover the headline. Hide chat bubbles, sticky buy bars and "back to top" while it is open (`html.cc-open`).
6. It is a region, not a modal: the page stays usable and the focus is not taken. The settings are a real dialog and give the focus back.
7. A form from the trade (ticket, receipt, order pad) only when the brand itself is relaxed and the owner wants it; even then the button
   words stay plain. For clinics, law, money and public offices never.

## What others do, and what we do not take over

Read on 2027-01-02: the example collections of Didomi, iubenda, Axeptio, Usercentrics and Okito, and a page of Dribbble shots. Their
numbers about higher consent are advertising for their own product; do not quote them to an owner as a promise.

Also looked at on that day from Greece: the first screen of 32 large brands. A banner was visible on 13 (Airbnb, Bang & Olufsen, BBC, BMW,
Figma, IKEA, Notion, Porsche, Samsung, Shopify, Spotify, Stripe, The Guardian); about fifteen sites refuse automatic visits and were left
alone. **On 10 of the 13 no and yes had the same size and colour.** Equal answers are normal for large brands, not a sacrifice. What they
share: one typeface (their own), one or two colours, no decoration, square or fully round buttons but never both. What most do badly is
length: 60 to 150 words nobody reads. Ours stay under 30.

Taken over as ideas, drawn our own way: brand head, side column, category tiles, a card that grows, the reopening mark, a short confirmation,
a shadow in the brand's colour, the promise kept in the settings step (same tone, same type).

| Seen often | Why not |
|---|---|
| only "OK" or "Accept", no "no" on the first layer | there is no free choice |
| coloured accept next to a grey or text-only reject | the weight decides, not the visitor |
| switches already on | silence is not a yes |
| "By continuing you agree" | scrolling is not an answer |
| a wall before the content, or pay instead | disputed and different by country; only after legal advice |
| a film inside the banner | heavy, and a film from another company loads its own trackers before the answer |
| an X without a meaning | nobody knows if it means yes or no; write "Only necessary" |

How long a choice is kept is not the same everywhere; 180 days is a careful start value. Ask sooner only when purposes change.

## When a ready service is the better answer

Say it openly instead of building. A service (for example CookieYes, iubenda, Cookiebot, Complianz, Osano, Termly, Borlabs, Usercentrics,
Didomi, Axeptio; names only, not tested here) is worth its price when the site sells advertising through networks that demand the
industry's consent signal (IAB TCF) or a certified provider, when many sites or apps share one consent, when a stored proof with
reports is required, or when nobody will look after the list of cookies. On WordPress first check what the theme and plugins already load.
For a normal company site with statistics and a map, `consent.js` is enough and sends nothing to anybody. Use one of them, never both.

## Before delivery

- [ ] Empty browser: before the answer and after "no" there is no optional cookie, storage entry or request. Look at the network list, not at the code.
- [ ] After "yes" each tool really runs; after a later "no" its cookies are gone and it is silent after the reload.
- [ ] No and yes measured: same size, colour and number of presses. Switches start off.
- [ ] Keyboard alone, 320 px wide, 200 % text, reduced motion, the page's dark version, every language.
- [ ] The cookie policy names each cookie that was found, who sets it and for how long. It matches the banner.
- [ ] Say what was not checked. This is design and code, not legal advice: rules differ by country and change, so the owner has the texts checked.

## Sites that change pages without loading

After new content is placed, call `window.Consent?.refresh()`. It fills or blocks every `data-consent-frame` and waiting script that came with it. Example: `media/source/showcase/31-pell-arden.html`.
