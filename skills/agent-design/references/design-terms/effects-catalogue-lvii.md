# Effects catalogue LVII (#1371–#1380): ten parts for AI products

Ready code: `references/design-terms/demos/ai-parts-ten.html` (one file each, no library, no network). The ideas come from reading galleries and component libraries (list in `design-sources`, `libraries.md`); names, pictures, texts and code are ours and nothing was copied. Data, people and places are invented.

## Ten parts for AI products

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1371 | Words it was not sure of | `#unsure` | text where a wrong word costs | Line thickness is 1 minus the probability of the word. A choice rewrites only what follows. Needs log-probabilities from the model; if it gives none, do not show any. |
| 1372 | A tree of answers | `#tree` | writing, design, code tries | Keep the parent of every answer. The path to the current one is marked. |
| 1373 | Three workers, one purse | `#lanes` | several agents on one task | A lane per worker, dotted lines for waiting, one bar for money with a hard stop. Say what is unfinished when it stops. |
| 1374 | Names stay here | `#hide` | letters, health, law | Replace before sending and put back after. Finding names must run on the device or your server; people can correct every one. |
| 1375 | From paper to form | `#scan` | receipts, invoices, passports | Move each value from where it was read to its field. Mark doubtful fields and let people type. |
| 1376 | When should it ask you? | `#gate` | automatic replies, sorting | One dot per case, sorted by how sure it is. The text counts how many go out alone and how many of those were wrong in the past. |
| 1377 | How hard should it think? | `#effort` | slow or costly answers | Show time, price and sources for each step before it is chosen. |
| 1378 | What it remembers | `#memory` | assistants with memory | Every memory is a card with a button to forget it and one step back. |
| 1379 | The bill before the work | `#cost` | long tasks | Steps with time, each can be left out; during the run the same bar fills. |
| 1380 | A prompt with gaps | `#gaps` | people who do not know what to type | Selects inside a sentence, and an example that changes at once. |

## Rules

1. **Show doubt only when you have it as a number.** An invented percentage is worse than none.
2. Price, time and what will be sent come **before** the button.
3. Everything it did can be undone, everything it knows can be deleted.
4. When it stops early, it says what is not finished.
5. The answers in this page are written by hand. Say the same about your own demo.

## Checked and not checked

Checked on 2026-12-31 in Edge on Windows: widths 320, 390, 768, 1280 and 1920, every button and slider with mouse, touch simulation and reduced motion, the main answers of the page, and the canvases that take arrow keys. No script errors and no network requests.
**Not checked:** Safari, Firefox, a real phone, a screen reader, a slow computer.
