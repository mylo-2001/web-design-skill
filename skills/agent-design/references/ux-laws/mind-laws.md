# UX laws 25-35 — grouping, attention, memory, choice, priorities

Same format and number space as laws 1-24. Statements in quotes are from lawsofux.com (Jon Yablonski), fetched
2026-12-16; entries 34 and 35 are not on that site and are paraphrased. Paper and book citations are bibliographic and were not re-fetched. Some of these are laws, others are
concepts (cognitive load, mental model, flow): use the concepts to explain a problem, and the rules to fix it.

| # | Entry | Open it when |
| --- | --- | --- |
| 25 | Law of Proximity | spacing, label and field, groups that do not read as groups |
| 26 | Choice overload | plans, filters, product lists, "they compare and leave" |
| 27 | Cognitive load | a screen feels heavy or tiring |
| 28 | Working memory | the user must carry something from one screen to another |
| 29 | Mental model | users expect a different behaviour from what was built |
| 30 | Selective attention | users do not see something that is on the screen |
| 31 | Cognitive bias | defaults, prices, social proof, and judging our own work |
| 32 | Flow | editors, dashboards, tools used for hours |
| 33 | Pareto principle | deciding what to build, fix or show first |
| 34 | Default effect | anything preselected: plans, settings, quantities, consent |
| 35 | Decoy effect | pricing tables and sets of three options |

Already covered elsewhere: chunking is in law 4 (Miller), banner and change blindness meet in 14 and 30.

## 25. Law of Proximity
**Statement:** "Objects that are near, or proximate to each other, tend to be grouped together." — lawsofux.com/law-of-proximity
**Source:** Gestalt grouping principles (Wertheimer 1923).
**In practice:** spacing is the first grouping tool, before lines, boxes and colour. Equal spacing everywhere says nothing belongs to anything.
**Rules:**
- The gap inside a group is clearly smaller than the gap between groups; a ratio of about 1:2 is a good start (8 px inside, 16-24 px outside).
- A label sits closer to its own field than to the field above. A heading sits closer to the text below it than to the section above.
- Take the gaps from the spacing scale, so the same relation has the same distance everywhere.
- On phones check again: stacked columns often turn two different gaps into one.
**Bad → good:** form with 16 px between label and field and 16 px between fields → 6 px label to field, 24 px between fields.
**Audit:** measure the inner and outer gap of each group. Outer must be larger; equal gaps are a finding.
**Pitfalls:** adding a border where more space would do; pushing a related action so far away that it looks like part of something else.

## 26. Choice overload
**Statement:** "The tendency for people to get overwhelmed when they are presented with a large number of options, often used interchangeably with the term paradox of choice." — lawsofux.com/choice-overload
**Source:** A. Toffler (1970), *Future Shock*; S. Iyengar & M. Lepper (2000), the jam study. The effect is not universal: a meta-analysis by Scheibehenne, Greifeneder & Todd (2010) found an average close to zero. It shows up when options are hard to compare, the person has no preference yet, or time is short.
**In practice:** Hick (#3) is about the time of a decision; this is about giving up or regretting it. The fix is rarely "delete options", it is "make them easy to narrow and compare".
**Rules:**
- Ask what the person needs first (filter, two-question finder), then show a short list.
- Compare side by side, on the same rows, and show only what differs.
- Mark one recommended option and say who it is for. The reason must be true.
- Keep a visible way to all options for people who know what they want.
**Bad → good:** 48 lamps in one grid → "For the desk / bedside / reading", filters with counts, compare up to 3.
**Audit:** where do people open many options and choose none? Look at product views per order, filter use and returns to the list.
**Pitfalls:** hiding options and calling it help; a "most popular" label with no data behind it.

## 27. Cognitive load
**Statement:** "The amount of mental resources needed to understand and interact with an interface." — lawsofux.com/cognitive-load
**Source:** J. Sweller (1988), "Cognitive load during problem solving", *Cognitive Science* 12(2).
**In practice:** some effort belongs to the task (choosing a mortgage is hard). The rest is added by the interface. Remove the second kind; support the first.
**Rules:**
- Cut what does not help the current step: decoration, repeated text, competing accents, unneeded fields.
- One name for one thing across the whole product. Plain words over internal terms.
- Show the next step and its result; keep help next to the question it answers.
- Break a hard task into steps only where each step makes sense by itself.
**Bad → good:** a settings page with 40 switches → groups with clear names, sensible defaults, "Advanced" closed.
**Audit:** for each element ask "which decision does this help?". Watch for pauses, re-reading and going back in a test.
**Pitfalls:** calling any dense screen heavy: experts want density when it is ordered. Removing information the decision needs.

## 28. Working memory
**Statement:** "A cognitive system that temporarily holds and manipulates information needed to complete tasks." — lawsofux.com/working-memory
**Source:** term by Miller, Galanter & Pribram (1960); A. Baddeley & G. Hitch (1974). N. Cowan (2001) puts the limit near 4 chunks.
**In practice:** whatever the interface makes people remember, some will lose. Let the system carry it: recognition over recall.
**Rules:**
- Carry the facts forward: order summary in checkout, selected filters above the results, the customer's name on every step.
- Show visited, selected and completed states.
- Codes can be copied and pasted; a one-time code field accepts paste and `autocomplete="one-time-code"`.
- Keep the text entered after an error, a refresh or a return.
**Bad → good:** "Enter the reference from the previous page" → the reference is already filled in.
**Audit:** go through the flow and write down everything you had to remember between screens. The target is nothing.
**Pitfalls:** using it as a limit on menu items: a visible menu does not have to be remembered (see #4).

## 29. Mental model
**Statement:** "A compressed model based on what we think we know about a system and how it works." — lawsofux.com/mental-model
**Source:** K. Craik (1943), *The Nature of Explanation*; D. Norman, *The Design of Everyday Things*.
**In practice:** people act on how they believe it works. Where the belief and the system differ, errors repeat and look like "user mistakes". Jakob's law (#7) says where the belief comes from: other sites.
**Rules:**
- Use the person's words and groups, not the company's departments or the database tables.
- When the system works in an unusual way, show it before it costs something ("Saving here changes it for everyone").
- A familiar object must behave in the familiar way: a basket keeps items, a draft is private, a switch acts at once.
- Test names and groups with card sorting or by asking "what do you think will happen if you press this?".
**Bad → good:** "Archive" that deletes after 30 days → call it "Bin", with the date of deletion.
**Audit:** before each main action ask 5 people what will happen. Different answers are a finding.
**Pitfalls:** assuming our own model is the user's; copying a metaphor after it has stopped helping.

## 30. Selective attention
**Statement:** "The process of focusing our attention only to a subset of stimuli in an environment — usually those related to our goals." — lawsofux.com/selective-attention
**Source:** C. Cherry (1953); D. Broadbent (1958). Banner blindness: J. Benway & D. Lane (1998).
**In practice:** on the screen is not the same as seen. People skip what looks like an advert or sits outside their task.
**Rules:**
- Put a message where the person is already looking: next to the field, the button or the row it concerns.
- Important content must not look like an advert (bright box at the side, stock photo with a slogan).
- One thing calls for attention at a time; everything else stays still while it does.
- Critical information goes into the flow of the task, not only into a banner at the top.
**Bad → good:** "Delivery is late this week" in a top banner → the new date on the delivery line of the checkout.
**Audit:** give a task, then ask what they saw. If nobody mentions the notice, it was not seen.
**Pitfalls:** answering "they do not see it" with more colour and motion, which then everybody filters out. Related: #13, #14.

## 31. Cognitive bias
**Statement:** "A systematic error of thinking or rationality in judgment that influence our perception of the world and our decision-making ability." — lawsofux.com/cognitive-bias
**Source:** A. Tversky & D. Kahneman (1974), "Judgment under Uncertainty: Heuristics and Biases", *Science* 185.
**In practice:** it works in two places: in the people who use the design, and in the team that judges it.
**Rules for the interface:**
- Default effect (#34): most people keep the default, so choose the one that serves them. Consent is never pre-ticked.
- Anchoring: the first number sets the scale. An old price must be a real one.
- Framing and loss: say the same fact without alarm. No false countdowns, invented stock levels or guilt in the "no" button.
- Social proof: real reviews with their source, or none.
**Rules for the team:**
- Confirmation bias: write what would prove the idea wrong before the test.
- Ask neutral questions ("What would you do here?"), not "Is this clear?".
- The last loud complaint is one case; look at how often it happens.
**Bad → good:** "No thanks, I prefer to pay more" → "No thanks".
**Audit:** for each persuasive element ask: is it true, and would the person agree to it if it were explained?
**Pitfalls:** using bias as a toolbox for pressure. It costs trust, and several of these practices are restricted by consumer law in the EU.

## 32. Flow
**Statement:** "The mental state in which a person performing some activity is fully immersed in a feeling of energized focus, full involvement, and enjoyment in the process of the activity." — lawsofux.com/flow
**Source:** M. Csíkszentmihályi (1975), *Beyond Boredom and Anxiety*.
**In practice:** it needs a clear goal, immediate feedback and a challenge that matches the skill. It matters in tools people stay in (editors, dashboards, games), not on a page visited for one answer.
**Rules:**
- Do not interrupt work in progress: no pop-ups, surveys or tips in the middle of a task. Hold them until a natural pause.
- Autosave, undo and keyboard shortcuts keep the hands moving; feedback comes at once (#5).
- Grow with the person: simple at first, shortcuts and bulk actions once they are used.
- Return them to exactly where they were: scroll, selection, open panel.
**Bad → good:** "Rate us!" while writing → a small line after the document is exported.
**Audit:** count the interruptions and forced mouse trips in ten minutes of real work.
**Pitfalls:** confusing flow with time on site. Endless scroll and autoplay hold people; they do not help them finish.

## 33. Pareto principle
**Statement:** "The Pareto principle states that, for many events, roughly 80% of the effects come from 20% of the causes." — lawsofux.com/pareto-principle
**Source:** named after Vilfredo Pareto; applied to quality work by J. Juran. An observation about uneven distributions, not a constant: 80 and 20 are not measured values for your product.
**In practice:** a few tasks, pages and faults carry most of the use and most of the trouble. Find them and do them very well.
**Rules:**
- Rank tasks by real use and by damage when they fail. Polish the top ones first.
- The main screen serves the frequent tasks; the rest is one labelled step away (#8).
- Fix the few causes behind most errors before starting new work.
**Bad → good:** equal effort on 30 pages → search, product page and checkout first, with every state finished.
**Audit:** sort analytics or support requests by count. Does the design effort follow the same order?
**Pitfalls:** quoting 80/20 without data; dropping rare but critical tasks. Accessibility, data export, account deletion and safety stay, however few use them.

## 34. Default effect
**Statement:** people tend to stay with the option that is already chosen for them. (Paraphrased; not a lawsofux entry.)
**Source:** E. Johnson & D. Goldstein (2003), "Do Defaults Save Lives?", *Science* 302.
**In practice:** many never change a setting. The default is therefore the design for most people, not a detail.
**Rules:**
- Choose the default most people would pick if they thought about it: the usual size, the nearest shop, the private setting.
- Show it as a choice: the selected state is visible and changing it takes one press.
- Fill in only what is known or very likely. A wrong guess that goes unnoticed (country, date, quantity) is worse than an empty field.
- Consent, marketing e-mails and paid extras are never selected in advance. EU law does not accept a pre-ticked box as consent or as agreement to an extra payment.
**Bad → good:** travel insurance already ticked at checkout → not ticked, with its price and one line on what it covers.
**Audit:** list every preselected value. For each: whom does it serve, and does the person see it before paying or sending?
**Pitfalls:** no default where there is a clear usual answer (more work for everybody); a default that serves only the business. Related: #20, #22, #31.

## 35. Decoy effect (asymmetric dominance)
**Statement:** adding a third option that is clearly worse than one of the other two, but not than both, moves choices towards the one that beats it. (Paraphrased; not a lawsofux entry.)
**Source:** J. Huber, J. Payne & C. Puto (1982), *Journal of Consumer Research* 9. S. Frederick, L. Lee & E. Baskin (2014), "The Limits of Attraction", found it mostly with options shown as numbers and weak or absent with real descriptions and pictures. Do not promise a result from it.
**In practice:** know it mainly to read a pricing table: each plan changes how the others look. Popcorn is the usual example: small 3, medium 6.50, large 7 makes the large look cheap.
**Rules:**
- Every option must be a real one that somebody has a good reason to choose. If nobody should buy it, remove it.
- Help the comparison honestly: same rows, same units, price per unit, what the next plan adds.
- Recommend by need ("for teams of 5 or more"), not by making a neighbour look bad.
**Bad → good:** a middle plan with fewer features at almost the top price → two plans, or a middle plan with its own use.
**Audit:** for each plan ask who it is for. An option nobody picks and nobody can explain is a decoy or clutter.
**Pitfalls:** using it as pressure: people who notice lose trust in the other prices too. Related: #26, #31.

## Conflicts between these laws

| Tension | Resolve by |
| --- | --- |
| **Choice overload vs full range** | Narrow with filters and a recommendation; keep "see all". |
| **Cognitive load vs Tesler (#22)** | Remove the effort the interface adds; the system takes over the rest. |
| **Mental model vs a better new way** | Keep the familiar behaviour on common actions; show the difference before it costs something. |
| **Selective attention vs flow** | Interrupt only for what cannot wait; everything else waits for a pause. |
| **Pareto vs access for everyone** | Order the work by use, never the right to complete a task. |

## Audit checklist (laws 25-35)

- [ ] Gaps between groups are larger than gaps inside them, also on phones (Proximity).
- [ ] Long lists can be narrowed and compared; a recommendation has a true reason (Choice overload).
- [ ] Every element helps a decision on this screen; one name per thing (Cognitive load).
- [ ] Nothing has to be remembered between screens; entered text survives errors (Working memory).
- [ ] People can say what a main action will do before pressing it (Mental model).
- [ ] Important messages sit next to what they concern and do not look like adverts (Selective attention).
- [ ] Defaults serve the user; no false urgency, stock, prices or reviews (Cognitive bias).
- [ ] No interruption in the middle of a task; return keeps the place (Flow).
- [ ] Effort follows measured use and damage; rare critical tasks still work (Pareto).
- [ ] Every preselected value serves the user and is visible; consent and paid extras start empty (Default effect).
- [ ] Every plan has a real buyer; none exists only to make another look good (Decoy effect).
