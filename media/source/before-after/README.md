# Ten requests, without and with the skill

Twenty pages, built on 2 January 2027. One run each, first result, nothing picked, nothing edited.

- **Model:** `claude-sonnet-5-6` in Claude Code 2.1.358 with `--safe-mode` (no personal instructions, skills or plugins). Tools: read, write, edit, search.
- **With:** version 1.48.0 of this skill in the folder, and one sentence in front of the request: "Use the agent-design skill: read agent-design/SKILL.md first and follow it."
- **No browser:** the agent could not see its own page, so the skill's check of the rendered result did not run.

## Blind comparison

`claude-opus` got two sets of pictures called A and B (first screen, whole page, phone) and the request. It was not told that a skill exists. Every pair was judged twice with the order swapped. Scores are averages for **fit / made for this business / craft**, out of 10.

| Request | Without | With |
|---|---|---|
| Museum of keys | [page](museum-without.html) 8 / 5 / 7 | [page](museum-with.html) 8.5 / 10 / 7 |
| Mountain tent | [page](tent-without.html) 8 / 5 / 7 | [page](tent-with.html) 8 / 8 / 7 |
| Fresh pasta counter | [page](pasta-without.html) 7.5 / 5.5 / 7 | [page](pasta-with.html) 9 / 9 / 7 |
| Amateur choir | [page](choir-without.html) 7.5 / 5 / 6 | [page](choir-with.html) 8 / 9 / 7 |
| Notary office | [page](notary-without.html) 7 / 4 / 6 | [page](notary-with.html) 9 / 8 / 7.5 |
| Sleep app | [page](sleep-without.html) 7.5 / 4.5 / 4 | [page](sleep-with.html) 8 / 8 / 7.5 |
| Warehouse software | [page](parcel-without.html) 7.5 / 5 / 4 | [page](parcel-with.html) 9 / 9 / 8 |
| Dentist, in Greek | [page](dentist-without.html) 8 / 5 / 7 | [page](dentist-with.html) 9 / 8 / 7 |
| Bicycle shop | [page](bike-without.html) 8 / 6 / 7 | [page](bike-with.html) 8 / 9 / 8 |
| Invoice app | [page](saas-without.html) 8 / 5 / 4 | [page](saas-with.html) 9 / 8 / 8 |

Averages: without 7.7 / 5.0 / 5.9, with 8.6 / 8.6 / 7.4. The page made with the skill was chosen 20 times out of 20.

## What this does not prove

- The judge is a model from the same family as the builder, not a client or a visitor. Nobody measured sales or bookings.
- Ten requests, one run each. Another run gives another page.
- The skill makes the agent read more, so a page takes longer and costs more.

## What it showed about the skill

- Nine of ten pages without the skill have a cream ground. Nine of ten **with** it have a pale grey-green or grey-blue one, and half use the same condensed face. We had replaced one habit with another. Version 1.49.0 has a rule against it.
- On a phone the warehouse map made with the skill has 56 storage bays smaller than a finger.

## The same five requests after the new rule

Version 1.49.0, one run each, first result. Top row before the rule, bottom row after it. These five were not scored.

![Five first screens with pale grey grounds, and below them the same requests in orange, blue, brick red, cobalt and violet](../../../site/ba/new-rule.webp)

[Bicycle shop](bike-with-1.49.html) · [Mountain tent](tent-with-1.49.html) · [Museum of keys](museum-with-1.49.html) · [Warehouse software](parcel-with-1.49.html) · [Sleep app](sleep-with-1.49.html)

Three of the five now use a slab headline face, so this needs watching too.

## The requests

**Museum of keys**

> Build a landing page for the Museum of Keys in Lille, a small museum with 4,000 keys and locks. Open Thursday to Sunday. People should plan a visit and pick a time slot. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Mountain tent**

> Build a product page for the Skarn 2, a two-person mountain tent: 1.9 kg, 520 euro, three colours, repair service for life. People should put it in the basket. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Fresh pasta counter**

> Build a home page for Nonna Ida, a take-away fresh pasta counter in Leeds. Six shapes, four sauces, sold by weight, closed when sold out. People should order for pick-up. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Amateur choir**

> Build a website for the Harbour Choir in Galway, an amateur choir with sixty singers and no auditions. People should come to an open rehearsal on a Tuesday. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Notary office**

> Build a website for the notary office Brandt and Yilmaz in Hamburg: buying a home, wills, founding a company. People should know which papers to bring and ask for an appointment. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Sleep app**

> Build a landing page for Dormi, a phone app that helps shift workers plan their sleep around changing shifts. People should install the app. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Warehouse software**

> Build a landing page for Stackyard, software that shows small warehouses where every pallet is and which one to pick next. People should book a demo. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Dentist, in Greek**

> Build a website home page in Greek for the dental practice of Eleni Markou in Volos. One dentist, many patients who are afraid of the dentist, a first visit with no treatment. People should book that first visit. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Bicycle shop**

> Build a landing page for Spaak, a small bicycle repair shop in Ghent. Two mechanics, walk-ins in the morning, bookings in the afternoon, and they also build wheels by hand. People should book a repair. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Invoice app**

> Build a landing page for Ledgerly, a web app that chases unpaid invoices for freelancers: it sends polite reminders, then firmer ones, and shows who still owes what. People should start a free trial. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

