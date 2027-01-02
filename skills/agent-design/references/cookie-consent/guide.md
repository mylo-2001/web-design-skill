# Cookie consent: a banner that fits the site and really waits

Two parts: **the mechanism** (nothing optional runs before a yes) and **the look** (it belongs to this business). A beautiful banner
over trackers that already run is a decoration; an ugly correct one is thrown away by the owner. Do both.

- Mechanism, ready to copy: [consent.js](consent.js), [consent.css](consent.css), [example.html](example.html). No library, Greek and English.
- Six professional looks on this mechanism, live: `references/design-terms/demos/cookie-banners-professional.html`. Ten by trade: `references/design-terms/demos/cookie-banners-by-trade.html`.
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

## Before delivery

- [ ] Empty browser: before the answer and after "no" there is no optional cookie, storage entry or request. Look at the network list, not at the code.
- [ ] After "yes" each tool really runs; after a later "no" its cookies are gone and it is silent after the reload.
- [ ] No and yes measured: same size, colour and number of presses. Switches start off.
- [ ] Keyboard alone, 320 px wide, 200 % text, reduced motion, the page's dark version, every language.
- [ ] The cookie policy names each cookie that was found, who sets it and for how long. It matches the banner.
- [ ] Say what was not checked. This is design and code, not legal advice: rules differ by country and change, so the owner has the texts checked.
