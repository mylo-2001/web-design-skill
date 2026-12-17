# UX principles 36-39 — hierarchy, recognition, disclosure, feedback

Same format and number space as laws 1-35. None of the four is an entry on lawsofux.com (index checked 2026-12-17):
they are design principles, so the statements are paraphrased. Books and papers are bibliographic and were not re-fetched.

| # | Entry | Open it when |
| --- | --- | --- |
| 36 | Visual hierarchy | everything shouts, or nobody sees the main action |
| 37 | Recognition over recall | people must know a code, a name or a command |
| 38 | Progressive disclosure | a form or settings page shows everything at once |
| 39 | Feedback loop | "did it work?", double presses, repeated calls to support |

## 36. Visual hierarchy
**Statement:** size, weight, contrast, space and position tell people what matters first, second and third.
**Source:** a working principle of graphic design that rests on the grouping laws (9-12, 25) and on Von Restorff (13). No single paper stands behind it.
**In practice:** people look before they read. If two things are equally strong, neither is first.
**Rules:**
- Write the order of importance before drawing: one first, two or three second, the rest quiet.
- One primary button per view. Others are outlined or plain text.
- Make the rest quieter before making the first louder.
- Use two signals together (size and weight, or space and position). Colour alone fails for some people and in print.
- The heading levels in code follow the same order as the look.
**Bad → good:** four filled buttons in one card → one filled, one outlined, two in the "More" menu.
**Audit:** blur a screenshot until the text cannot be read. What stands out must be the first item of your list. Repeat at phone width, where columns become one line and the order can change.
**Pitfalls:** hierarchy made only with grey text that fails contrast; a huge picture that beats the action. Build rules: `design-terms` #538. Related: #3, #13.

## 37. Recognition over recall
**Statement:** choosing from what is visible is easier than bringing it back from memory.
**Source:** Jakob Nielsen, usability heuristic 6 (1994, Nielsen Norman Group).
**In practice:** every code, command or name people must remember is a chance to stop.
**Rules:**
- Offer lists, search with suggestions and recent items where a code would be typed.
- Icons have a word beside them; only a few are known by everyone.
- Repeat the facts needed for a decision in the place of the decision (name, amount, date in the confirmation).
- Show the format and an example next to the field, not in a help page.
- Expert commands stay, with a visible way to learn them (shortcut beside the menu item).
**Bad → good:** "Enter project code" → a field that searches by name, with the last five projects first.
**Audit:** go through the task and write each thing you had to know that was not on the screen.
**Pitfalls:** showing everything in the name of recognition (conflict with #3 and #27). Build rules: `design-terms` #440. Related: #4 (Miller), #28 (working memory).

## 38. Progressive disclosure
**Statement:** show what most people need now; keep the rest one clear step away.
**Source:** Jakob Nielsen, "Progressive Disclosure" (Nielsen Norman Group, 2006).
**In practice:** beginners meet fewer choices and experts still find everything.
**Rules:**
- Decide by use, not by taste: frequent in view, rare behind a label that says what is inside ("Delivery options", not "More").
- Two levels at most. A third level means the structure is wrong.
- Never hide price, extra charges, conditions, required fields or an error. An error inside a closed part opens it.
- Show that something is set inside ("Filters (3)"), and remember what the person opened.
- Keep the opened part next to what opened it; the rest of the page does not jump.
**Bad → good:** a form with 24 fields → 6 fields and "Add company details", opened by itself when the customer is a company.
**Audit:** for each hidden item: how many need it, how often, and can a new person find it in a few seconds? For each visible one: who would miss it?
**Pitfalls:** hiding to look clean; accordions on text everybody must read. Build rules: `design-terms` #15. Related: #3 (Hick), #8 (frequency of use), #22 (Tesler).

## 39. Feedback loop
**Statement:** every action gets an answer that says what happened and what can be done now; the answer guides the next action.
**Source:** Donald Norman, *The Design of Everyday Things* (feedback; the gulf of evaluation). Jakob Nielsen, usability heuristic 1, visibility of system status (1994).
**In practice:** the loop has four parts: action, sign that it was received, result, next step. Where one is missing people press again, wait or leave.
**Rules:**
- Received: within about 100 ms, on the thing that was pressed. Result or progress: within about 400 ms (#5).
- The answer stands where the action was. A message in a far corner is missed (#14).
- Size follows weight: a like changes its icon; a payment gets a page with a number and an e-mail.
- Say the result and not the mechanism: "Sent to Maria, 14:32", not "Request completed".
- Close the long loops too: order on its way, request answered, report fixed.
- If the result is not known, say that and check. Never show success by guess.
**Bad → good:** "Save" and nothing moves → the button says "Saving…", then "Saved 14:32" beside it, and an error stays until it is solved.
**Audit:** press every control once with a slow network and write down what changed and after how long. Every "nothing" is a finding.
**Pitfalls:** a toast for everything, until nobody reads them; sound or vibration as the only sign; loops built to bring people back by pressure (streaks, red counters) instead of to inform. The states to draw: `design-terms`, `references/design-terms/interface-tips.md`.

## Conflicts

| Tension | Resolve by |
| --- | --- |
| **Recognition vs progressive disclosure** | What is needed for this step is visible; what is needed for another step has a visible, named door. |
| **Hierarchy vs business wishes** ("make everything stand out") | One first per view. The others get their own view or their own moment. |
| **Feedback vs calm** | Answer on the control itself; keep toasts for results that happen elsewhere or can be undone. |

## Audit checklist (36-39)

- [ ] On a blurred screenshot the first thing seen is the first thing that matters, also on a phone (36).
- [ ] Nothing must be known by heart: no bare codes, no unexplained icons (37).
- [ ] Rare options are one named step away; price, conditions, required fields and errors are never hidden (38).
- [ ] Every control answers at once, in place, and says the result (39).
