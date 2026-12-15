# More UX laws — perception, memory, motivation, complexity

Same format as SKILL.md: Statement / Source / In practice / Rules / Bad → good / Audit / Pitfalls. Statements in
quotes are taken from lawsofux.com (Jon Yablonski), fetched 2026-12-09. Entries that are not on lawsofux.com say
"paraphrased" and give the primary source instead. Paper citations are bibliographic and were not re-fetched.

## Contents

Perception and grouping (Gestalt)
- 9. Law of Prägnanz
- 10. Law of Similarity
- 11. Law of Common Region
- 12. Law of Uniform Connectedness
- 13. Von Restorff effect (isolation effect)
- 14. Change blindness (not a lawsofux entry)

Memory and judgement
- 15. Serial position effect
- 16. Aesthetic-usability effect
- 17. Peak-end rule (cross-reference only)

Motivation and time
- 18. Zeigarnik effect
- 19. Goal-gradient effect
- 20. Parkinson's law
- 21. Labor illusion / operational transparency (not a lawsofux entry)

Complexity and learning
- 22. Tesler's law (conservation of complexity)
- 23. Occam's razor
- 24. Paradox of the active user

- Conflicts between these laws
- Audit checklist (laws 9-24)
- Sources verified (2026-12-09)

Numbering continues from SKILL.md (1-8) so findings can cite one number space ("ux-laws #13").

---

## 9. Law of Prägnanz
**Statement:** "People will perceive and interpret ambiguous or complex images as the simplest form possible, because it is the interpretation that requires the least cognitive effort of us." — lawsofux.com/law-of-prägnanz
**Source:** Gestalt psychology; lawsofux attributes it to Max Wertheimer (1910). The grouping laws are set out in M. Wertheimer (1923), "Untersuchungen zur Lehre von der Gestalt II", *Psychologische Forschung* 4.
**In practice:** users read a screen as the simplest set of shapes that explains it. Icons, logos and layouts that resolve into one simple figure are recognised and remembered faster than busy ones.
**Rules:**
- Icons: one silhouette, few strokes, no inner detail that disappears at 16-24px.
- Layout: a few large aligned blocks beat many small floating ones; align edges so blocks resolve into one grid.
- Charts and diagrams: remove decoration that does not encode data (3D bars, gradients, double borders).
**Bad → good:** a dashboard card with icon, badge, sparkline, two borders and a shadow → one border or one shadow, value, label, sparkline.
**Audit:** squint or blur the screenshot (DevTools → Rendering → blur, or a 6-8px Gaussian blur): can you still name each block and its role? If the blurred page is a mosaic, simplify.
**Pitfalls:** simplifying into ambiguity (an icon so abstract it needs a label anyway — then add the label); removing grouping cues that carried meaning.

## 10. Law of Similarity
**Statement:** "The human eye tends to perceive similar elements as a complete picture, shape, or group, even if those elements are separated." — lawsofux.com/law-of-similarity
**Source:** Gestalt grouping principles (Wertheimer 1923, as above).
**In practice:** anything that looks alike (colour, shape, size, weight, orientation, motion) is assumed to do alike. Consistency is a promise; breaking it is a lie the user will act on.
**Rules:**
- One visual style per role: every link looks like a link, every primary button like a primary button, every destructive action in the danger style — nothing else uses those styles.
- Do not style non-interactive text like links or buttons (coloured bold labels, pill-shaped tags that are not clickable).
- Status colours mean the same thing everywhere (green = done, never also "selected").
**Bad → good:** clickable and non-clickable tags with the same pill style → clickable chips get a border + hover state + cursor; plain tags are flat text with no affordance.
**Audit:** list every distinct style for interactive elements and every element sharing it; flag any style shared by an interactive and a static element, and any role with two styles.
**Pitfalls:** relying on colour alone (fails for colour-vision deficiency — add shape, icon or weight); accidental similarity from a shared utility class.

## 11. Law of Common Region
**Statement:** "Elements tend to be perceived into groups if they are sharing an area with a clearly defined boundary." — lawsofux.com/law-of-common-region
**Source:** S. E. Palmer (1992), "Common region: A new principle of perceptual grouping", *Cognitive Psychology* 24(3). lawsofux attributes the family of principles to the Gestalt psychologists without a single citation.
**In practice:** a border or background behind items is the strongest cheap grouping cue — stronger than proximity. Use it to say "these belong together" (a card, a form section, a toolbar).
**Rules:**
- Group with a background or border when proximity alone is ambiguous (dense forms, settings, dashboards).
- Do not nest regions more than two deep (card inside card inside panel reads as noise).
- Actions that act on a region live inside it; actions on the whole page live outside every region.
**Bad → good:** "Delete" for one invoice line placed in the page footer → inside that line's row/card.
**Audit:** for each action, check it sits inside the region of the object it acts on; count nesting depth of bordered/backgrounded containers.
**Pitfalls:** card-everything layouts where every item has a box, so the boxes stop grouping anything; low-contrast region backgrounds that disappear in dark mode.

## 12. Law of Uniform Connectedness
**Statement:** "Elements that are visually connected are perceived as more related than elements with no connection." — lawsofux.com/law-of-uniform-connectedness
**Source:** S. E. Palmer & I. Rock (1994), "Rethinking perceptual organization: The role of uniform connectedness", *Psychonomic Bulletin & Review* 1(1).
**In practice:** a line, connector or shared colour band beats proximity and similarity. Steppers, timelines, tree views, dependency arrows and "this label belongs to this field" all rely on it.
**Rules:**
- Connect steps in a sequence (stepper line, timeline rail) and dependent items (Gantt arrows, tree lines).
- Keep a label and its control visually connected (label directly above the input, not floating mid-way between two fields).
- Highlight the connection on hover/focus when the relation is the point (hover a row → its pin on a plan lights).
**Bad → good:** a 4-step process shown as four separate cards → numbered steps joined by a rail that fills as steps complete.
**Audit:** for every "A relates to B" the user must understand, check there is a visible connector or shared region, not only proximity.
**Pitfalls:** decorative lines that connect unrelated things (users will infer a relation); connectors that cross and tangle at density.

## 13. Von Restorff effect (isolation effect)
**Statement:** "The Von Restorff effect, also known as The Isolation Effect, predicts that when multiple similar objects are present, the one that differs from the rest is most likely to be remembered." — lawsofux.com/von-restorff-effect
**Source:** H. von Restorff (1933), "Über die Wirkung von Bereichsbildungen im Spurenfeld", *Psychologische Forschung* 18.
**In practice:** distinctiveness is a budget. One element that differs gets noticed and remembered; five that differ compete and the user notices none (and may take them for ads — lawsofux).
**Rules:**
- One emphasised item per decision point: the primary CTA, the recommended plan, the one alert that needs action.
- Differ on more than colour (size, weight, icon, position) — lawsofux: "Don't exclude those with a color vision deficiency or low vision".
- Use motion for distinctiveness sparingly and respect reduced motion (lawsofux warns about motion-sensitive users).
**Bad → good:** a pricing table where every plan has a badge ("Popular", "Best value", "New") → one "Recommended" badge, the others plain.
**Audit:** count elements per view with emphasis styling (accent fill, badge, glow, animation); more than one per decision point is a finding.
**Pitfalls:** emphasising what the business wants rather than what the user needs; banner blindness (an isolated element styled like an ad is skipped — see change blindness, #14).

## 14. Change blindness
**Statement (paraphrased, not a lawsofux entry):** people fail to notice large changes in a scene when the change happens during a visual interruption (a blink, a page reload, a flicker, a cut) or outside the point of attention.
**Source:** D. J. Simons & D. T. Levin (1997), "Change blindness", *Trends in Cognitive Sciences* 1(7); D. J. Simons & D. T. Levin (1998), "Failure to detect changes to people during a real-world interaction", *Psychonomic Bulletin & Review* 5(4); R. A. Rensink, J. K. O'Regan & J. J. Clark (1997), "To see or not to see", *Psychological Science* 8(5) (flicker paradigm).
**In practice:** a value that changes during a full re-render, a toast at the far corner while the user looks at the form, a total that updates after a filter: users often miss all of these. A transition that connects old and new state is what makes the change visible.
**Rules:**
- Show changes where the user is looking: inline confirmation next to the control, not only a corner toast.
- Animate the changed thing, not the whole view: roll or pulse the number that changed (`motion-effects-catalog` → "Rolling numbers"; `design-terms` #50 pulse to confirm), highlight the updated row briefly.
- Avoid full-page reloads/flicker for in-place updates; keep layout stable so the eye can compare (`design-terms` #10 layout shift).
- Announce important changes to assistive tech with a polite live region.
**Bad → good:** applying a filter re-renders the page and the "Total" figure silently changes → the list updates in place, the total rolls to its new value and the count says "12 of 48".
**Audit:** for each async update, ask "where is the user looking when this changes, and what tells them it changed?"; record a screen capture and check whether a first-time viewer spots the change.
**Pitfalls:** fixing change blindness with attention-grabbing noise (flashing, shaking) — subtle and local beats loud and global; animation under reduced motion should fall back to a static highlight, not to nothing.

## 15. Serial position effect
**Statement:** "Users have a propensity to best remember the first and last items in a series." — lawsofux.com/serial-position-effect
**Source:** H. Ebbinghaus (1885), *Über das Gedächtnis* (lawsofux credits him with the term); B. B. Murdock (1962), "The serial position effect of free recall", *Journal of Experimental Psychology* 64(5).
**In practice:** primacy and recency. In a list, a nav bar or a sequence of steps, the first and last positions are remembered best; the middle is weakest.
**Rules:**
- Put the most important items first and last in navigation and lists; least important in the middle (lawsofux takeaways).
- In a multi-step flow, the first step sets expectations and the last is remembered — make both clear and calm.
- Do not bury a key instruction in the middle of a long paragraph or list.
**Bad → good:** a tab bar with "Settings" first and "Home" in the middle → "Home" first, the most-used destination last-but-visible, "Settings" in the middle or overflow.
**Audit:** list the first and last item of every nav, menu and onboarding list; check they are the most important ones.
**Pitfalls:** fighting convention for it (Jakob's law, #7, wins: "Log out" stays where users expect it); applying it to lists the user searches rather than recalls (a sorted country list).

## 16. Aesthetic-usability effect
**Statement:** "Users often perceive aesthetically pleasing design as design that's more usable." — lawsofux.com/aesthetic-usability-effect
**Source:** M. Kurosu & K. Kashimura (1995), "Apparent usability vs. inherent usability", *CHI '95 Conference Companion* (Hitachi Design Center); replicated by N. Tractinsky, A. S. Katz & D. Ikar (2000), "What is beautiful is usable", *Interacting with Computers* 13(2).
**In practice:** polish buys tolerance — users forgive minor problems in a product that looks good. The same effect hides problems in usability tests: "Visually pleasing design can mask usability problems and prevent issues from being discovered during usability testing." (lawsofux).
**Rules:**
- Invest in visual quality, but measure usability by behaviour (task success, time, errors), not by stated satisfaction.
- In tests, watch what users do; discount "it looks great, easy" when they failed the task.
- Never use polish to cover a broken flow; fix the flow first.
**Bad → good:** a beautiful onboarding where 40% fail step 3 but rate it 4.5/5 → keep the visuals, fix step 3, and track completion rather than rating.
**Audit:** compare self-reported ease with observed task success for each tested task; a gap flags masked problems.
**Pitfalls:** treating aesthetics as decoration added at the end; ugly-but-usable internal tools losing trust because they look unmaintained.

## 17. Peak-end rule — cross-reference
Not repeated here. The rule (an experience is judged largely by its peak and its end) is covered in
`usability` (its usability principles, "Peak-end rule", and its UI patterns, empty
states) and in `marketing-psychology` ("Peak-End Rule"). In this skill it matters for #18-#21: the last screen of
a flow and its worst moment (the longest wait, the error) carry the memory of the whole task.

## 18. Zeigarnik effect
**Statement:** "People remember uncompleted or interrupted tasks better than completed tasks." — lawsofux.com/zeigarnik-effect
**Source:** B. Zeigarnik (1927), "Das Behalten erledigter und unerledigter Handlungen", *Psychologische Forschung* 9 (lawsofux dates the study to the 1920s).
**In practice:** an unfinished task stays on the user's mind and pulls them back. Visible incompleteness (a checklist with open items, "3 of 5 done", a draft badge) is a reason to return.
**Rules:**
- Show incomplete state honestly: setup checklists, draft indicators, "continue where you left off".
- Save progress automatically so interrupted tasks can be resumed, not restarted.
- Give clear signifiers of more content (lawsofux) — a cut-off row hints the list continues.
**Bad → good:** a 5-part profile setup that loses everything when the user leaves → autosaved draft, "Profile 60% complete — 2 steps left" on return.
**Audit:** interrupt each long flow mid-way (close the tab), come back: is the progress kept and is the next step obvious?
**Pitfalls:** manufactured incompleteness (fake "1 unread" badges, nagging red dots) — that is a dark pattern; endless checklists that never let the user finish.

## 19. Goal-gradient effect
**Statement:** "The tendency to approach a goal increases with proximity to the goal." — lawsofux.com/goal-gradient-effect
**Source:** C. L. Hull (1932), "The goal-gradient hypothesis and maze learning", *Psychological Review* 39; in consumer behaviour, R. Kivetz, O. Urminsky & Y. Zheng (2006), "The goal-gradient hypothesis resurrected", *Journal of Marketing Research* 43(1).
**In practice:** people speed up as the end comes into view. Progress that is visible and already under way motivates; lawsofux notes that artificial progress towards a goal also helps.
**Rules:**
- Show progress in multi-step flows ("Step 2 of 4", a filling stepper) — `design-terms` #44.
- Count completed setup work as progress (account created = step 1 done) so users never start at zero.
- Keep the last steps short; a long final form after "almost done" breaks the gradient.
**Bad → good:** a 6-step wizard with no indicator → stepper "2 of 6" with step 1 already ticked, the longest step moved earlier.
**Audit:** in each multi-step flow, is progress visible on every step, and is the final step the shortest?
**Pitfalls:** fake progress bars that stall at 90%; inflating step counts to look "almost done" (users notice and lose trust).

## 20. Parkinson's law
**Statement:** "Any task will inflate until all of the available time is spent." — lawsofux.com/parkinsons-law
**Source:** C. Northcote Parkinson (1955), essay in *The Economist*; reprinted in *Parkinson's Law: The Pursuit of Progress* (John Murray, 1958).
**In practice:** in interfaces, a task takes as long as the interface lets it. Remove the reasons a task can drag: fields to retype, decisions with no default, waiting for slow steps.
**Rules:**
- Make the task shorter than the user expects (lawsofux): autofill, sensible defaults, remembered last choices, `autocomplete` attributes.
- Prefill what the system already knows; never ask twice for the same data.
- Give open-ended tasks a natural end (a "done" state, a summary) so they do not sprawl.
**Bad → good:** a checkout asking for an address the account already holds → prefilled, editable, one click to confirm.
**Audit:** time the core task with a stopwatch against what users say they expect; list every field the system could have prefilled.
**Pitfalls:** countdown timers that pressure users ("offer ends in 05:00") — that is urgency manipulation, not this law; autofill that fills the wrong thing silently (Postel, #6: forgiveness must be lossless).

## 21. Labor illusion / operational transparency
**Statement (paraphrased, not a lawsofux entry):** people value a service more, and tolerate waiting longer, when they can see the work being done for them — even when the result and the wait are the same.
**Source:** R. W. Buell & M. I. Norton (2011), "The Labor Illusion: How Operational Transparency Increases Perceived Value", *Management Science* 57(9).
**In practice:** a long operation that shows its real steps ("Searching 12 sources… Comparing prices… 3 matches") feels shorter and more trustworthy than a bare spinner. It is the honest version of "deliberate delay raises perceived value" noted under the Doherty threshold (#5).
**Rules:**
- For waits beyond a moment, show the real steps the system is doing, in order, with the current one marked (`design-terms` #107 text loaders, #172 agent transparency).
- Steps shown must be real and in real time; never invent steps or slow a fast operation down to look busy.
- Show results progressively where possible (first matches while the search continues).
**Bad → good:** a 20-second AI report behind a spinner → a step list (reading documents, extracting figures, checking totals) with each step ticking as it completes, partial results streaming in.
**Audit:** for every operation over ~2 s, what does the user see? A spinner alone is a finding; fake or looping steps are a worse one.
**Pitfalls:** theatre — artificial delays or decorative "processing" text for instant operations (violates Doherty, #5, and erodes trust when noticed); exposing internal noise users cannot interpret.

## 22. Tesler's law (law of conservation of complexity)
**Statement:** "Tesler's Law, also known as The Law of Conservation of Complexity, states that for any system there is a certain amount of complexity which cannot be reduced." — lawsofux.com/teslers-law
**Source:** Larry Tesler, Xerox PARC, mid-1980s; his own account is in an interview in Dan Saffer, *Designing for Interaction* (New Riders, 2006).
**In practice:** every task has irreducible complexity; the only question is whether the system or the user carries it. Each absorbed bit of complexity is paid once by the team instead of every day by every user.
**Rules:**
- Absorb complexity in the product: parse free input, infer defaults, compute what can be computed (tax, totals, dates).
- Do not design for an idealised rational user (lawsofux); handle the messy real inputs.
- Put contextual help where the complexity is left (inline hints, tooltips), not in a manual.
**Bad → good:** a form asking users to compute VAT and enter net and gross amounts → user enters one amount and the rate, system computes and shows both.
**Audit:** list every value the user types that the system could derive or look up; each one is complexity pushed onto the user.
**Pitfalls:** hiding necessary decisions behind "smart" automation that guesses wrong without showing its guess; removing complexity users actually need control over (experts).

## 23. Occam's razor
**Statement:** "Among competing hypotheses that predict equally well, the one with the fewest assumptions should be selected." — lawsofux.com/occams-razor
**Source:** attributed to William of Ockham (c. 1287-1347), the *lex parsimoniae*.
**In practice:** between two designs that work equally well, choose the one with fewer elements, states and concepts. Lawsofux: "Consider completion only when no additional items can be removed."
**Rules:**
- For each element ask what breaks if it is removed; if nothing, remove it.
- Prefer one flexible pattern over two similar ones (one table component, one modal style).
- Fewer concepts in the UI vocabulary: one name per thing, no synonyms.
**Bad → good:** a settings page with "Preferences", "Options" and "Configuration" tabs → one "Settings" page with sections.
**Audit:** remove-one test on a screenshot: cover each element in turn; if the screen still works for the core task, question the element.
**Pitfalls:** removing labels, confirmations or affordances that carried meaning (minimal ≠ unclear); applying it to compare designs that do not "predict equally well" — the simpler design must still do the job.

## 24. Paradox of the active user
**Statement:** "Users never read manuals but start using the software immediately." — lawsofux.com/paradox-of-the-active-user
**Source:** J. M. Carroll & M. B. Rosson (1987), "Paradox of the active user", in J. M. Carroll (ed.), *Interfacing Thought: Cognitive Aspects of Human-Computer Interaction*, MIT Press.
**In practice:** users want to finish today's task, not learn the tool — even though learning would save them time later. Help has to meet them inside the task.
**Rules:**
- Put guidance in context: inline hints, empty states that teach (`design-terms` #47), tooltips on first use, examples in fields.
- Make the first useful action possible without any setup or tutorial.
- Offer accelerators (shortcuts, bulk actions) where users already are, with the shortcut shown next to the action, not in a help page.
**Bad → good:** a 7-screen product tour on first login → land on the real screen with an empty state that offers the first action and one dismissible hint.
**Audit:** watch a first-time user: do they skip the tour/help? Can they complete the core task without it? Every help article for a core task is a candidate for an inline fix.
**Pitfalls:** forced tutorials that block the work; hiding power features so well that active users never find them (pair with frequency of use, #8).

---

## Conflicts between these laws

| Tension | Resolve by |
| --- | --- |
| **Von Restorff vs Similarity** — make it stand out vs keep roles consistent | Stand out within the role's style (the recommended plan is still a plan card, with one added cue); never borrow another role's style. |
| **Prägnanz/Occam vs Tesler** — simplify vs complexity has to live somewhere | Remove what is *unneeded*; move what is needed into the system (defaults, parsing), not out of the product. |
| **Aesthetic-usability vs honest testing** | Judge by observed behaviour; aesthetics raise tolerance, they do not fix tasks. |
| **Labor illusion vs Doherty (#5)** | Fast operations stay fast; transparency is for waits that are really long, showing real steps. |
| **Zeigarnik/goal-gradient vs respect** | Show real progress and real unfinished work only; no fake badges, fake bars or nagging. |
| **Common region vs density** | Group with regions where proximity fails; do not box every item. |
| **Change blindness fixes vs calm UI** | Local, brief, subtle highlight at the changed spot; never page-wide motion. |

## Audit checklist (laws 9-24)

- [ ] Each screen resolves into a few simple blocks when blurred; icons are single silhouettes (Prägnanz).
- [ ] Each interactive role has one style, shared by nothing static; status colours mean one thing (Similarity).
- [ ] Actions sit inside the region of the object they act on; regions nest at most two deep (Common region).
- [ ] Sequences and dependencies are visibly connected (Uniform connectedness).
- [ ] One emphasised element per decision point, distinct by more than colour (Von Restorff).
- [ ] Every async change is visible where the user is looking, and announced politely (Change blindness).
- [ ] Most important items first and last in navs and lists (Serial position).
- [ ] Usability judged by observed task success, not ratings (Aesthetic-usability).
- [ ] Unfinished work is autosaved and visibly resumable; no fake unread badges (Zeigarnik).
- [ ] Multi-step flows show progress from a non-zero start; last step shortest (Goal-gradient).
- [ ] Known data prefilled; defaults set; `autocomplete` on (Parkinson).
- [ ] Long waits show real steps and partial results; nothing slowed down for show (Labor illusion).
- [ ] Derivable values computed by the system, not typed by the user (Tesler).
- [ ] Remove-one test passed: no element without a job (Occam).
- [ ] Core task works without the tour; help lives in context (Active user).

## Sources verified (2026-12-09)
lawsofux.com index and pages: aesthetic-usability-effect, von-restorff-effect, zeigarnik-effect, teslers-law,
law-of-prägnanz, serial-position-effect, law-of-common-region, goal-gradient-effect, law-of-similarity,
occams-razor, parkinsons-law, law-of-uniform-connectedness, paradox-of-the-active-user. Labor illusion and change
blindness are not on lawsofux.com (checked against the index) and are paraphrased. Paper and book citations
(Wertheimer, Palmer, Palmer & Rock, von Restorff, Simons & Levin, Rensink et al., Ebbinghaus, Murdock, Kurosu &
Kashimura, Tractinsky et al., Zeigarnik, Hull, Kivetz et al., Parkinson, Buell & Norton, Saffer, Carroll & Rosson)
are bibliographic and were not re-fetched.
