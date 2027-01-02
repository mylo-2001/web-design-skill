# Creative engine

The catalogues say what exists. This skill decides what **this** business needs, makes something that is not in the
catalogue, and refuses to deliver a repeat. It is a part of the coordinator's work (`SKILL.md` of `agent-design`), not a second coordinator: it gives back a direction, a plan and a verdict.
An approved design, the brand and the project's own rules always win over originality.

## From an empty file to a verdict

1. **Understand the business.** Write five facts that are true only here: a place, a tool, a material, a habit of its
   customers, a number, a word they use. No facts, no concept: ask, or read their material. Never invent them.
2. **Find the idea.** For each fact finish the sentence: "The visitor does ___ and thereby understands ___." Write
   eight, strike out those a competitor could use unchanged, keep three. An idea is a behaviour, not a mood.
3. **Get skeletons that differ.**
   `python -X utf8 scripts/creative-engine/engine.py propose --tone craft,warm -n 5`
   The script avoids what is in the memory, spreads the results, and gives each one a form to borrow from outside the web
   (a tide table, a sewing pattern) and an unusual driver. That is where designs come from that no catalogue has. Join each kept idea to the skeleton that serves
   it, and change any choice that has no reason. The script knows no business: a skeleton without an idea is thrown away.
4. **Score three directions** with the table in `references/creative-engine/judge.md`. Build the winner. Show several only if asked.
5. **Write the direction card** (below) and run `engine.py check card.json`. On REPEAT change the structure, not
   the palette, and check again.
6. **Direct the page:** intensity per section, one signature moment, at least one quiet section.
   → `references/creative-engine/choreography.md`
7. **Invent the signature motion** from the idea: what is it made of, what drives it, how does it end.
   → `references/creative-engine/motion-invention.md`
8. **Decide the pictures** before the code: what is drawn, photographed, generated or computed.
   → `references/creative-engine/assets.md`
9. **Build** with the skills of the coordinator (map in `references/creative-engine/skills-map.md`).
10. **Judge the rendered page**, not the plan. → `references/creative-engine/judge.md`. Fix, look again, at most three rounds; then say
    plainly what is still weak.
11. **Remember it:** `engine.py add card.json --shot first-screen.png`. Do this at delivery, for every finished site. Then the learning step below.

One section or one effect: use steps 1, 2, 7 and 10 only. A colour or label change: do not use this skill.

Paths start at the folder of `SKILL.md`. In the text below `engine.py` is short for `python -X utf8 scripts/creative-engine/engine.py`.

## Direction card

```json
{
 "name": "Quarry shop, 2027",
 "idea": "The visitor splits a block and sees what is inside, and thereby understands why no two pieces match",
 "hero": "object-centre", "grid": "ruled-table", "nav": "side-index", "scroll": "one-thing-transforms",
 "footer": "drawn-map", "media": "3d-object", "type": "slab", "palette": "earth-and-one-accent",
 "entrance": "none", "touch": "drag-an-object", "button": "underlined-text",
 "depth": "perspective", "transition": "same-object-travels", "motion": ["split", "dust-settles"],
 "sections": ["block", "finishes", "price-by-weight", "visit", "map"],
 "signature": "stone block splits where the visitor pulls"
}
```

`engine.py options` lists the words. A word that is not in the list is allowed when the choice is really new. Name
sections by what they **do** ("price-by-weight"), not "section 2": the order is compared by these names.

## The memory

- It is one text file on this computer: `~/.design-memory/designs.jsonl`. Nothing is sent anywhere. For confidential
  work use a code name; the picture is stored only as 192 numbers.
- `engine.py list` shows it and what is used too often.
- The script also knows 30 finished sites of this library and three pages every generator makes. Being close to those
  counts as a repeat too.
- Without Python: keep the cards as files and compare hero, grid, navigation, scroll, footer and section order by eye.
- **What it cannot see:** the words are chosen by whoever fills the card. Two cards can differ in words and look alike,
  so the picture check and your own eyes stay necessary.

Picture check: `engine.py look a.png b.png` compares where a page is busy and where it is empty, without colours, also
mirrored. On our 30 sites recoloured copies scored 90 to 100% and different sites at most 67%; the limit is 80%, and
from 65% it says "close". Use first screens of the same width and height. Tried on those 30 at 1280 × 800 only.

## Learning

The engine gets better only from what is written down. After each project, and as soon as the user corrects something:

- **The user liked or rejected a choice:** `engine.py learn "Client wants the price on the first screen" --bad hero=scene-to-explore`.
  Votes move the odds of later proposals, at most three steps either way, so no taste becomes a law.
- **You made something the lists do not have:** `engine.py invent hero=weighing-scale --tone craft,trust --cost 2`. From
  then on it is a choice like the others. Do this only after it was built and judged good.
- **`judge.md` found a weakness you had to repair:** write the lesson as a rule for next time, not as a story.
- Lessons are printed with every proposal. When two contradict each other, the later one from the user wins; delete the other
  in `~/.design-memory/lessons.json`.

Only the user's own words and results that were really seen count. A page that was never opened teaches nothing. The
skill's own files are not rewritten by this; lessons stay in the memory folder. If one lesson returns in three projects,
propose to the user to put it into the skill.

## References

| File | Load it when |
|---|---|
| `references/creative-engine/motion-invention.md` | a motion should be made for this idea instead of picked from a list |
| `references/creative-engine/choreography.md` | a page has more than three sections, or everything moves, or nothing does |
| `references/creative-engine/reading-references.md` | the user sends a site, picture or recording they like |
| `references/creative-engine/assets.md` | the page needs pictures and there are only stock photos, or none |
| `references/creative-engine/judge.md` | choosing between directions, and before every delivery |
| `references/creative-engine/skills-map.md` | looking for the skill that does one of 50 creative jobs |

## Before delivery

- [ ] The five facts are real, and the idea fails for a competitor.
- [ ] `check` ran on the final card **with** a screenshot, and did not end in REPEAT.
- [ ] The verdict in `judge.md` was filled in from screenshots taken in this session, phone width included.
- [ ] The signature motion works by keyboard and has a still version.
- [ ] The design was added to the memory, and the report names what stayed weak.
