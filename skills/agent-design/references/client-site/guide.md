# From a brief and photos to a finished site

Use this for a real business: a new site, or a redesign of one that exists. The user says what they want and gives a folder of photos;
everything else is found, decided, built and checked here. It was written after a trial on a real company's home page: the first version
looked good and had still lost the whole menu, the second language, the form and the company's legal numbers, and the client saw it at once.

**The order matters: material, then promise, then design.** Three tools do the parts that eyes forget. They only read.

```
python -X utf8 scripts/client-site/material.py <photo folder> --sheet sheet.jpg --out material.json [--also notes-about-pictures.md]
node scripts/client-site/site-check.mjs inventory <present page>
node scripts/client-site/site-check.mjs compare <present page> <new page> [--allow allowed.txt]
node scripts/client-site/site-check.mjs audit <new page> [more pages] --sizes 1280
```

`site-check.mjs` needs the `playwright` package and Edge, Chrome or its own Chromium; set `PLAYWRIGHT_DIR` to a folder that has it unless it is installed globally (the current folder is not searched). Do not
install it without asking. Run one size per command, side by side: a long page takes one to two minutes per size.

## 1. What to ask, once, in one message

Read what exists first: the present site, the folder, documents, profiles the user points to. Ask only what is still missing and would change
the result, at most five questions, each with the answer you will use if none comes:

1. What should a visitor do: call, ask for an offer, book, buy?
2. Which work do you want more of? (This decides what comes first, not what there are most photos of.)
3. Which of these photos show your own work, and may we show the people in them?
4. What must stay exactly as it is: logo, colours, words, addresses of pages?
5. Is anything on the present site wrong or old?

## 2. The photos, before the idea

Run `material.py` and look at the sheet yourself. Then write one line per photo you will use: what it proves, where it goes.

- **Camera or own work** is proof. It may stand next to a project name, a number, a place.
- **Perhaps made by AI** may set a mood. Never beside a finished project, a team, a place or a figure, and never as the first picture of a
  business that has real work to show. Tell the user which ones you left out and why. The signs are hints: a picture can be named in a record
  because it was the model for another one.
- **Unknown** is a question for the user, not a guess.
- Respect the size it names. A tall photo of 1200 by 1600 is a full phone screen or half a desktop screen. Below that, use it small or not at all.
- **No large real photo?** Draw the scene by code from the facts of the trade, and let real photos appear in it at their own size. A drawing that
  explains the work is stronger than a borrowed picture.
- The best photo is often unused on the present site. Look at the whole folder, not only at the pages.

## 3. What the present site promises

Run `inventory`, then make the list that the new site has to keep:

- every destination in the menu and the footer, in all levels, with the small explanations that help people choose;
- languages, telephone, address, hours, forms with all their fields, social profiles;
- legal name, tax and register numbers, terms, privacy, cookie settings;
- **its motions**: opening, buttons, menu, scroll scenes, photos, counters, footer, cookie banner. Scroll it once by hand and read its motion file.
  For each: keep, replace with something better, or drop with a reason. A redesign that is calmer by accident reads as a loss.

A large menu is not a fault to be tidied away. Visitors and search engines use those pages. Design a menu that carries all of it: groups, one
short line per page, a panel on desktop, sections that open on a phone. Change the structure only when the user agreed.

**What is first on the page follows the business, not the photo folder.** If the company leads with industry and the best photos are of solar
parks, the first project is still an industrial one.

## 4. Build

1. Three colours from the brand (`brand-colours-and-logo`), one idea and one scene that belongs to this trade (`creative-engine`), three to five
   ready pieces of the library that answer real questions.
2. Use the client's own words. New words are short and marked in the report. Figures, dates and technical values come from the client or carry
   a request to confirm.
3. Small things are part of the whole: opening, button, link, menu, form errors, cookie banner (`cookie-consent`), way back to the top, page not
   found, ending. Give them one family of motion taken from the same idea.
4. Opening: at most about one second and a half, once per visit, never in the way of reading or of a press.
5. A form without a server says so. It never pretends that a message was sent.
6. Work in a new folder. The live site and its folder stay untouched until the user says otherwise.

**Words over a moving scene.** Shade only the area of the words, about their own size plus a margin. Measure along the whole scroll, not at the nice moments.
Then look at the scene again: a shade that saves the words and puts out the light has only moved the fault. The fixed bar needs its own ground as
soon as a photo passes under it. Labels at the edge get the same treatment.

## 5. Before you show it

- [ ] `compare` says "Nothing was lost", or every missing item stands in `allowed.txt` as `name | reason` and in the report.
- [ ] Headings that changed or are gone: decided one by one.
- [ ] `audit` at 1280, 390 and 320 has no MUST FIX; each LOOK AT was looked at. It measures twice, but what moves without end can still fool it: check a finding with your eyes before changing the design.
- [ ] You looked at screenshots **between** the scenes, every quarter of a screen, on desktop and phone.
- [ ] Menu, form, cookies and the way back were used by mouse, by keyboard and by touch size.
- [ ] Each motion of the present site was kept, bettered or dropped on purpose.
- [ ] Two pictures side by side, present and new, in the same state (cookie banner closed in both).
- [ ] The report says what was left out, which words and values are new, which photos may be generated, and what was not tested.

No tool can say that the idea is right or that the client will like it. Show the home page first; build the other pages in the same language after the yes.
