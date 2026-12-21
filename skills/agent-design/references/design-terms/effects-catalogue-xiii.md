# Effects catalogue XIII (#633–#664): scroll ideas, form and photo tools, live status, AI chat and agents

Ideas from eight sources: anime.js, Apache ECharts, KokonutUI, Watermelon UI, React Bits,
details.so, Annnimate and MaxiBestOf (what each offers, licence and price: `references/design-sources/libraries.md`). Only what these
catalogues did not hold is numbered. **Every recipe and every line of code here is ours**, written from public names,
one-line descriptions and public previews; nothing was copied, and for paid sources no code was opened.

#633–#648 and #653 were built on a test page and run in Chrome at 1280 and 390 px and with reduced motion. The rest are
written from the description and are UNTESTED. **ERP** = also right for business software.

## Contents
- A. Scroll and surface (#633–#637)
- B. Controls and fields (#638–#643)
- C. Live status (#644–#652)
- D. AI chat and agents (#653–#664)
- Already covered elsewhere

## A. Scroll and surface (#633–#637)

**633. Text that parts around an image**:
- Looks like: one round photo stays in the middle of the screen while a statement scrolls past; every line opens around it and closes again.
- Build: photo `position: sticky` inside an absolute rail as tall as the text, so it never leaves its section. Break the text into lines with canvas `measureText`, each line a grid `1fr var(--gap) 1fr`, first half right-aligned. On scroll, for a line whose nearest edge is `dy` from the circle's centre: `gap = dy < r ? 2 * Math.sqrt(r*r - dy*dy) : one space`, with `r` = radius + 18 px.
- Rule: equal `1fr` halves keep the gap on the circle; centring the line as a whole pushes words into the photo. Line width = container − photo − margin. Keep a space at the end of each line so the text copies and reads correctly. Below ~820 px: photo on top, normal paragraph.
- For: a manifesto of 40–80 words, once. Related: `shape-outside` for a still float.

**634. Match cut**:
- Looks like: the slide pulls back, faster and faster, and at its smallest it is suddenly the next one, which springs forward.
- Build: `scale(1) → scale(.72)` 300 ms `cubic-bezier(.7,0,1,.6)`, change the content at that frame, then `scale(.72) → 1` 560 ms `cubic-bezier(.16,1,.3,1)`. Wait for `animation.finished`, not a timer, and ignore clicks meanwhile.
- Rule: the cut works only if speed, size and framing are equal on both sides; no fade. Next image decoded before the start (`img.decode()`). Reduced motion: plain swap.
- For: product slider, tabs with pictures, page change.

**635. Headline that changes colour where a photo passes under it**:
- Looks like: a big dark word stands still; where a photo slides under it, exactly that part of each letter is white.
- Build: two copies of the word in the same place, the light one `aria-hidden` with `clip-path: inset(top right bottom left)` worked out from the two `getBoundingClientRect()`s on every scroll frame, each value at least 0. Several photos: one light copy for each.
- Rule: better than `mix-blend-mode: difference`, which gives accidental colours; here both colours are chosen and both contrasts can be measured. The word must also be readable when half covered.

**636. Dappled light**:
- Looks like: sun through leaves on a wall, hardly moving.
- Build: one inline SVG, two groups of pointed leaves along bent twigs (`<path d="M0 0C14-13 40-13 60 0C40 13 14 13 0 0Z">`, scale .4–1.3, random angles), near group blurred 4, far group blurred 11 and half as strong; whole SVG `mix-blend-mode: multiply; opacity: .34`, 20 % larger than its box, `rotate` ±1.7° over 9 s `ease-in-out alternate`, origin at the top where the branch would hang.
- Rule: ellipses in straight rows look like a lattice: vary size, angle and spacing. Needs a warm plain surface. Text over it needs its contrast measured at the darkest leaf. Animate the wrapper, never the blur. Reduced motion: still.
- For: homes, hotels, paper goods, food. A loop over 5 s needs a pause (WCAG 2.2.2).

**637. Elastic divider**:
- Looks like: the thin line between two sections catches on the pointer, stretches and springs back.
- Build: `<path d="M0 H Q x (H + off*2) W H">`. Start only when the pointer **crosses** the line; follow it up to 30 px, then let go: `v += -off*.18; v *= .88; off += v`. Stop the frame loop when both are under .2.
- Rule: decoration, `aria-hidden`, pointer devices only. One or two per page. Redraw on resize with `ResizeObserver`.

## B. Controls and fields (#638–#643)

**638. Slider whose ruler bends over the knob**:
- Looks like: the knob hangs under a ruler; take hold and it rises, pushing the line and its marks into a small hill.
- Build: a real `<input type="range">` at `opacity: 0` on top of an SVG. Height of every point: `-26 * lift * Math.exp(-(((px - x) / 52) ** 2))`; `lift` eases to 1 on `pointerdown` and to 0 on `pointerup`, `x` follows the value at 35 % a frame, so a fast drag trails a little.
- Rule: the native input gives arrows, Home/End, touch and screen reader names for free. Draw its focus ring on the SVG knob. 44 px hit height. Value always visible. Not for exact amounts: add a number field.

**639. Marking menu (hold to see, flick to pick)** (**ERP**):
- Looks like: hold a button and four choices appear around it; once you know them, a quick flick in the right direction picks without waiting.
- Build: `pointerdown` remembers the point and starts a 200 ms timer that shows the ring; `pointerup` decides by direction if the pointer moved ≥ 28 px, whether or not the ring was shown. `setPointerCapture`, `touch-action: none` on the button.
- Rule: at most 4 directions (8 for experts), and they **never change place**: the hand learns them. The same commands exist in a normal menu for keyboard and screen readers (click or Enter opens that). Never put delete on a flick without undo.

**640. Range filter over a histogram** (**ERP**: prices, dates, sizes):
- Looks like: small bars show how many results there are at each price; two handles choose the part you want and the bars inside it take the colour.
- Build: two `<input type="range">` on top of each other, `pointer-events: none` on the inputs and `auto` on the thumbs, each with its own `aria-label`. If they meet, the moving one stops one step before the other. Live text "200–650 €: 126 results".
- Rule: raise the `z-index` of the low handle when it passes the middle, or both can get stuck at one end. Bars come from the results **before** this filter, otherwise they vanish as you drag. Also two number fields.

**641. Signature field** (**ERP**: delivery notes, offers):
- Looks like: ink that gets thinner when the hand is fast.
- Build: `<svg>` with `touch-action: none`; on `pointermove` go through `event.getCoalescedEvents()`, skip moves under 1.5 px, width `3.4 - speed * 1.6` (speed in px/ms, at least 1), smoothed 30 % each step, lines with round caps. Save the SVG, so it prints sharp.
- Rule: Clear, and "type your name" for those who cannot draw (WCAG 2.5.7). A drawing proves little by itself: store who, when and which version of the document, and ask what the law needs before calling it an e-signature.

**642. Focal point picker** (**ERP**: site photos, product photos):
- Looks like: click on the subject once and every crop of the photo (banner, card, square) keeps it in view.
- Build: save `fx, fy` from 0 to 1. For each box: `s = Math.max(w/W, h/H)`, then on each axis `pos = (f * img*s - box/2) / (img*s - box) * 100`, clamped 0–100, as `object-position`. If the image has no spare length on that axis, the value does nothing: use 50.
- Rule: `object-position: fx fy` directly is **wrong**: it lines up the same percentage of both and does not centre the subject. Show the crops live next to the photo.

**643. Straighten a photo**:
- Looks like: turn a small ruler and the horizon levels, without empty corners.
- Build: `rotate(θ) scale(s)` with `s = cos|θ| + Math.max(w/h, h/w) * sin|θ|` inside `overflow: hidden`; a 3×3 grid shows only while dragging. −15° to 15°, snaps at 0, double click resets.
- Rule: at 7° a 3:2 photo already grows by 18 %, so warn when the result falls under the needed pixels. Save the angle, keep the original.

## C. Live status (#644–#652)

**644. Toast that follows the task** (**ERP**):
- Looks like: one message: its ring spins while the work runs, then closes into a circle and a tick draws itself, or a warning mark.
- Build: one element, `data-s="run|ok|bad"`; circle by `stroke-dashoffset` 300 ms, tick with `pathLength="1"` 240 ms after 120 ms. The text changes with it: "Saving offer", "Offer saved", "Not saved. Try again".
- Rule: never "done" before the server said so. Success leaves after ~4 s; failure **stays** with a button. `role="status"` for both, `role="alert"` only if the person must act. Give the toast a fixed minimum width so the text change does not shake it.

**645. Save status in the editor** (**ERP**):
- States: Editing → Saving… → Saved 14:32 → Offline, 3 changes waiting → Could not save, retry.
- Build: one small line in a fixed place by the title. Save 800 ms after the last key and on `blur`/`visibilitychange`; hold "Saving…" at least 400 ms so it can be read (the one exception to the no-minimum rule in `loading-states.md`). Count what waits while offline.
- Rule: no tick every second: show "Saved" once and let it go quiet. Announce only failure and recovery to screen readers. Tested here: the toast states of #644, not the saving itself.

**646. Undo with a burning fuse** (**ERP**):
- Looks like: "Row deleted · Undo" with a thin line that shortens until it is final.
- Build: one `element.animate({ transform: ['scaleX(1)','scaleX(0)'] }, 5000)` is both the line and the clock: `onfinish` commits. Pause on `pointerenter` and `focusin`, go on when both have left.
- Rule: check `playState === 'running'` before pausing, or a late hover revives a finished fuse; and pause at once if the pointer is already there when it starts. 5–10 s. Send the delete to the server with a delay it also knows, or make it reversible there: closing the tab must not decide. Related: #31.

**647. Only what changed rolls** (**ERP**: status, price, plate, time):
- Looks like: "Gate B12 18:40" becomes "Gate B07 18:55" and only four characters move.
- Build: one clipped slot for each character (`overflow: hidden; height: 1.2em; white-space: pre`, so spaces survive). Compare old and new; for each different slot put the new character below and move both up 100 % in 320 ms, 18 ms apart, then remove the old.
- Rule: fixed-width or tabular font. The whole value in `aria-label`, slots hidden. Do not roll more than about once every 2 s. Related: #390 for numbers, #29 split-flap.

**648. Receipt that prints**:
- Looks like: the receipt comes out of a slot line by line and has a torn edge.
- Build: container `overflow: hidden`, paper `translateY(-100%) → 0` with `steps(number of lines, end)` 900 ms; torn edge `mask: conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) 50% / 12px 100%`.
- Rule: after payment only, with the real lines; the total is also in the page as text. Download is a button, not "tear it off".

**649. Day rail for a meeting** (**ERP**) (UNTESTED): the day is a vertical rail with the booked hours filled. Drag a block into a free gap: it snaps to 15 minutes, jumps over bookings instead of covering them, and its lower edge changes the length. Show start, end and duration on the block. Two time fields do the same without dragging. Times in the visitor's zone, with the zone written when it differs.

**650. Empty list that turns into its first item** (**ERP**) (UNTESTED): the drawing on the empty screen is the outline of a real row or card. Press "New project" and that outline becomes the first item, ready to name (shared element, #20). No illustration to look at and then lose. Related: UX rule "empty states teach".

**651. Alert that fixes the problem** (**ERP**) (UNTESTED): the alert lists what failed, one line each, with the button that repairs or checks it again. Each line turns to a tick as it passes, and when all have passed the alert turns from warning to done and then leaves. Never hide a line that still fails. Related: errors explain the fix.

**652. Calendar that knows the price, seat plan that knows the gaps** (UNTESTED): each night shows its price in the cell, sold-out nights are hatched **and** disabled (not only coloured), the chosen stay is one continuous band with the total under it. For seats: say so when a choice leaves a single empty seat, and offer the move that avoids it; warn, do not block. Arrow keys move by day, Page Up/Down by month.

## D. AI chat and agents (#653–#664)
The base is already here: composer #120, transparency #172 (steps, plan against budget, citations, log), voice note #237.
These are the missing parts. **Common rules:** the model's text is data: show it as text or through a strict Markdown
filter, never as raw HTML. Every action that leaves the chat (send, pay, delete, publish) is approved by a person on a
card that shows exactly what will happen. Stop is always on screen. Nothing moves the reader's place. No sparkle icons (#331).

**653. The thread keeps your place**:
- Looks like: your question goes to the top and the answer grows in the space under it; nothing jumps. If you are not at the end, a "Newest" button appears.
- Build: after sending, scroll the question to 12 px from the top and put an empty spacer after the answer: `spacer = view height − 12 − (content height − top of question)`, at least 0, worked out again at each chunk. `overflow-anchor: none`. The button shows when the distance to the end is over 40 px.
- Measured: while 96 words streamed in, the question stayed exactly 12 px from the top. Do not follow the end automatically: the reader starts at the first line. `role="log"`; announce the finished answer, not every word.

| # | Part | What it does | Rule |
|---|---|---|---|
| 654 | Thinking that folds | The live step is lit, finished ones dim; at the end it folds to "Thought for 12 s" | real steps and real time; closed by default afterwards, opens on press |
| 655 | Plan and list of tasks | Steps written before the work starts; a rail fills to the current one, finished ones go to Done, added ones are marked | show what changed in the plan; the person can remove a step before it runs |
| 656 | Tool call row | One row per call: name, short argument, live timer, then tick or error; several fold into "5 steps, 8 s" | an error stays open with its message; timer in tabular numbers |
| 657 | Approval card | What will run, on what, with which rights; Allow once / Always for this / Deny | a destructive call needs hold (#235) or typing; "Always" names its limits; denial is not an error. After a decision the card shrinks to one line that records it |
| 658 | Review of edits | Word-level or line-level differences, accept or reject each, then undo | added and removed differ by sign and not only by colour; "Accept all" only after everything was shown |
| 659 | Sources beside the claim | Small numbered chips; one preview glides from chip to chip and the sentence it supports lights up | the link opens the exact passage; a claim without a source has no chip, and that is visible |
| 660 | Room left in the conversation | A ring by the composer; opens to what takes the space (files, history, instructions) | quiet until 70 %, amber at 80 %, red at 95 % (#823); says what "compact" will lose before doing it |
| 661 | Queue while it works | Messages typed meanwhile wait above the composer; reorder, edit, delete or send now | clearly "waiting", never shown as sent |
| 662 | Going back | A point you can restore, or a new branch when an old message is edited; the later turns stay as a stack you can redo | say what is not undone: sent emails, changed files |
| 663 | Draft that waits | An email, booking or order the assistant prepared, editable in place; Send starts a short fuse (#646) | recipient, amount and date shown large; the confirmation comes from the server, not from the model |
| 664 | To a person | Handing over says who, how long and **what they will see**, so nothing is repeated; personal data can be masked before a prompt is sent | never pretend that the assistant is a person; real waiting time or none |

Small extras: grey completion after the caret (Tab takes all, → one word, Esc closes; never inside a password or amount
field), suggestions that write themselves into the composer before they are sent, effort or model choice with its cost in words.

## Already covered elsewhere
| Seen in the sources as | Entry |
|---|---|
| Gooey menu, gooey toast, gooey chips, morphing select, linked panels | #286, #398, #415 |
| Fog and condensation on glass, rain on glass, caustics | #225, #139, rain and water pages in `web-backgrounds` |
| Split-flap, rolling digits, scramble, text fill, rotating words | #29, #390, #389, #386, #107 |
| Helix, ring, drum, arc, dome and fan galleries | #288–#306, #411, `hero-and-scroll-scenes` |
| Torn page, curtains, columns, circle, rows, shared photo | page transitions in catalogues V and IX |
| Corner brackets on the active word | #526 viewfinder and React Bits `TrueFocus` |
| Floating pill menu, island, dock, drawer, mega menu | catalogue VI and the nav patterns |
| Hold to confirm, slide to confirm, swipe rows, code input, warm tooltips | #235, #115 and #236, #565, #226, #531 |
| Image trail, pixel reveal, holographic card, dither veil | #224, #217, #200, #424 and #427 |
