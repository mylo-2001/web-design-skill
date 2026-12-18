# Effects catalogue XIX (#754–#778): page effects, seven testimonial sections, five portfolio parts

Added 2026-12-18 from four lists of the user: seven ideas with a site for each, seven testimonial sections, five things a
portfolio must have, ten website effects. Twenty-five were not held here and are numbered. Four were held as
instructions and now have code (last table). **All code, drawings, names and wording are ours.** No library.

**Ready code, open and copy:**
- `references/design-terms/demos/effects-xix.html`: the seventeen page effects
- `references/design-terms/demos/testimonials-seven.html`: the seven testimonial sections, from one list of quotes
- `references/design-terms/demos/portfolio-five.html`: the five portfolio parts, with a game and a guestbook that work

Run in Chromium at 1280 and 390 px and with reduced motion: no errors, no sideways overflow; buttons, arrow keys, drag,
game and guestbook were used. Other browsers, real phones, real video files and screen readers are UNTESTED.

**SEEN** means looked at on the named site on 2026-12-18. The sites are references for the idea, not for their code or pictures.

## Contents
- A. Scroll: #754 full-screen showreel, #755 footer takeover, #756 scroll turns the globe, #757 background shift, #758 character turns, #759 pixel storm
- B. Pointer: #760 hover distortion, #761 sliced trail, #762 3D object trail, #763 clip in every letter, #764 elastic letters, #765 card wheel
- C. Intro: #766 stack flies out
- D. Testimonials: #767–#773
- E. Portfolio: #774–#778
- Code for four that were already here

## Which one to choose

| Wanted | Use | Keep away from |
|---|---|---|
| The work speaks first | #754, #766, hover index #175 | more than 8 projects in #754 |
| An ending people remember | #755 | shops and apps, where the footer is a tool |
| A journey or places | #756 | a single address: a plain map is better |
| Calm change of mood | #757 | pages with one brand colour rule |
| A mascot or one product | #758 | a page without a character of its own |
| Play | #759, #762, #764, #763 | forms, prices, checkout |
| Proof | #768–#773, #776 | invented or anonymous quotes |

One scroll scene and one pointer effect per page at most. All of it is for public sites; in an ERP only #771 (stat cards).

## A. Scroll

**754. Full-screen showreel**:
- Looks like: every project fills the screen in turn. It opens from a smaller rounded frame in the middle, and the giant names of all projects stand on top of the picture; the current one is solid, the others faded, and the list moves with the scroll. SEEN: artemartemartem.com.
- Build: section of (n + 1) screens with a sticky stage. Pictures lie on each other; the next opens with `clip-path: inset(50% 45% round …)` → 0 over 60 % of its step, with the picture scaling 1.14 → 1. The list moves by `position × line height`.
- Rule: names are links, and focus on a name scrolls to its project. A dark layer keeps white names readable on any photo. Load the first picture early and the rest as they come near. Reduced motion: a grid with the names as a list.

**755. Footer takeover**:
- Looks like: the footer rises over the last part of the page until it is the whole screen, with the name in giant letters that slides in. SEEN: nueve.gr.
- Build: last section `position: sticky; top: 0`, footer after it with a higher `z-index` and `min-height: 100svh`. One number (how far it has come) shrinks and dims the section behind it and moves the name.
- Not the same as #357, where the page lifts and the footer waits underneath. This one has no height limit, so it also suits phones.
- Rule: the useful links stand at the top of the footer, seen before the end. The moving name never loops by itself; on nueve.gr it does, so a loop like that needs a pause.

**756. Scroll turns the globe**:
- Looks like: the page stands still and the scroll turns a globe from place to place; each stop has a name and a line. The idea was given with lagataperduda.com/en, where only the opening globe was SEEN.
- Build: canvas, 5,200 points spread evenly on a ball (golden angle 2.39996), kept where there is land, turned by longitude and latitude, hidden behind when `z < 0`. Between two stops the ball goes back a little (14 %), so the move reads as travel. The first and last fifth of every step hold still for reading.
- Rule: real places need real land: take the dots from a public-domain map file such as Natural Earth. The demo planet is invented. The stops are also text in order in the page. The scroll is never locked.

**757. Background shift**:
- Looks like: the whole page changes colour when the next part arrives, text included. SEEN: designmuseum.dk.
- Build: one wrapper with `--b` and `--f`, set to the pair of the section whose top has passed 55 % of the screen; `transition: .7s`.
- Rule: choose **pairs**, background with text, and check every pair (4.5:1). Pictures and buttons must work on all of them. Do not change the colour for every screen of a long text. Reduced motion: change at once.

**758. The character turns with the scroll**:
- Looks like: a 3D figure in the hero turns a full circle while you scroll, so its back is seen too.
- Build: without a library: round parts with a place in 3D, turned, sorted from back to front, drawn with a radial gradient (nineteen parts in the demo). With a real model: `react-three-fiber` or a sequence of 60–90 pictures (#184), rotation = progress × 360°.
- Rule: start and end face the visitor. Give the back something worth seeing. An own character, not a known one. Reduced motion: standing still, facing front.

**759. Pixel storm**:
- Looks like: a ball of small squares bursts as you scroll, fills the screen and comes together again.
- Build: every square has two places, on the ball and in the storm, and a small delay. Amount = `smooth(up to 42 %) × smooth(from 58 %)`. 3,400 squares on a computer, 1,500 on a phone, painted only when the scroll moves.
- Rule: the headline fades while the storm passes over it and comes back with the ball. Relatives: particle scatter in `hero-and-scroll-scenes`, #257.

## B. Pointer

**760. Hover distortion with a label**:
- Looks like: the picture breaks into strips that slide apart under the pointer, dark blocks jump in, and a "See more" label follows. SEEN: evasanchez.info, where the letters of the title break up too.
- Build: a canvas over the real `<img>`. Eighteen strips, shifted by a step that changes every 90 ms, strongest near the pointer; full for 420 ms, then a third of that. Nothing is painted at rest.
- Rule: the same on keyboard focus. The link has its own name; the label is extra. Pictures from another domain work too, as the canvas is only painted and never read.

**761. Sliced image trail**:
- Looks like: photos open in vertical slices behind the pointer, from the middle outwards, and fold away. SEEN: the "Sliced Image Trail" page of thedesignstack.co.in.
- Build: ten tiles used in turn, six slices each with `scaleX(0 → 1)`, 45 ms apart from the middle. A new tile every 120 px of movement, not by time. Gone after about 1.1 s.
- Rule: a variation of #224. Off on touch, where a finger means scroll. The headline stays above the photos, and no text that must be read is under the path.

**762. 3D object trail**:
- Looks like: cubes, pyramids and octahedra pop up behind the pointer, turn, and shrink away within about a second.
- Build: canvas. Each solid is a short list of corners and faces; turn the corners, drop the faces that look away, sort the rest, light each by its direction. One every 64 px, at most 26.
- Rule: 4 colours at most. No library for this: the code is under 2 KB.

**763. A clip in every letter**:
- Looks like: the headline is plain. Point at a letter and a different film plays inside it.
- Build: one canvas per letter: paint the frame, then `globalCompositeOperation = 'destination-in'` and draw the letter. For real video `drawImage(video, …)`, `play()` on enter and `pause()` on leave. On touch a tap plays it for three seconds.
- Rule: 4 to 6 letters, short muted clips of 3–5 s, loaded only when the headline is near. The word is one `role="img"` with a label, or a real heading beside it. With one film for the whole word use CSS `background-clip: text` with a picture (#620).

**764. Elastic letters**:
- Looks like: the letters near the pointer stretch far down towards it and snap back with a small swing.
- Build: `scaleY` from a point near the top of the letter. Strength falls with distance, `exp(-(d / 11 % of the width)²)`, and grows with how low the pointer is. A spring per letter (stiffness .0011, damping .0078 per ms); measure the letters once, not in every frame.
- Rule: leave empty space under the word, and cap the stretch to the room that is left, or letters are cut at the edge of the section. One short word.

**765. Card wheel**:
- Looks like: the projects stand in a ring in 3D. The pointer turns and tilts the ring, and the front card is straight.
- Build: `rotateY(i × 45deg) translateZ(R)` per card, the ring moved back by `R` so the front card has its real size. The pointer adds ±55° and 9° of tilt, and it returns when the pointer leaves. Drag turns it and it stops on a card.
- Rule: Previous and Next do the same job. Links inside only if the cards at the back cannot be focused. Not #302, which flips over the top.

## C. Intro

**766. Stack flies out**:
- Looks like: photos pile up in the middle, then fly to the edges and the name appears between them.
- Build: every photo stands at its final place in CSS; two animations start from the pile (`backwards`), 65 ms apart for piling and 28 ms for flying. About 1.9 s in all.
- Rule: once per visit, and the page can be scrolled meanwhile. The name shows as the photos leave, at about 1 s. Photos have their size and are small; wait for them before starting or the pile is empty. Relative: #509, where they settle into a grid.

## D. Testimonials

**Rules for all seven.** Only real quotes with name, firm and permission; never written by us or by an AI and shown as real. The quote is text, not a picture. Two or three lines, about one concrete thing. `<figure>`, `<blockquote>`, `<figcaption>`. Nothing moves by itself.

| # | Section | Choose it when | Avoid it when |
|---|---|---|---|
| 767 | Clip reveal | 2 to 4 long quotes with good photos | many short ones |
| 768 | Masked panels | 3 to 5 strong full-size photos | no real photos |
| 769 | Logo switcher | known clients, one photo each | logos nobody knows |
| 770 | Diagonal slider | 4 to 8 equal quotes, the page needs a break | quotes to be compared |
| 771 | Stat cards | there is a measured result | the number has no source |
| 772 | Two in one | every service has its own voice | fewer quotes than services |
| 773 | Tilted stack | 3 to 5 short quotes and one fine background | a serious, dense page |

**767. Clip reveal**: each photo grows out of a small window while it arrives (`clip-path: inset(34% 26%)` → 0 over 62 % of the screen) and moves slower than its frame: the picture is 124 % high and travels 19 % of that. Text does not move.

**768. Masked panels**: full screen, the quote in the middle. All photos have the size of the stage and **stay in place**; only their windows change. The next window opens from the right as the last one closes: `inset(0 right 0 left)` on both, 60 % of each step moving and 40 % still. A dark layer of about 70 % keeps the text readable. Only the quote on show is visible to assistive technology.

**769. Logo switcher**: the logos are the buttons, as real tabs (`role="tablist"`, arrow keys). The new photo rises over the old one, which stays underneath, so there is no empty moment. The first name comes up letter by letter, 22 ms apart. Keep the height of the text fixed.

**770. Diagonal slider**: one number `--d`, the distance from the middle, gives every card its place: 104 % across and 38 % down, 4° of turn, a little smaller, blurred and pale. Only the one in the middle is sharp and reachable. Drag, or Previous and Next. `touch-action: pan-y`. No more than 3 px of blur.

**771. Stat cards**: one huge number, what it measures and in which period, then the quote of the person it happened to. Cards in different tints, equal height, tabular figures. The number does not count up from zero. No source, no number.

**772. Two in one**: services as a list that opens one at a time; beside it, and staying in view, the words of a client of that service. `aria-expanded` on the buttons, `aria-live="polite"` on the quote. On phones the quote stands under the list.

**773. Tilted stack**: cards fly in from below and land at their own angle (−5° to 5°) over one large still picture. Landing eases out over 75 % of its step. The last one stays until the section leaves. Angle up to 5°, or the text is tiring to read.

## E. The five parts of a portfolio

**774. One-sentence intro**: name, what you do, where you work now, in one sentence, as the largest text of the page. "Mara Lind designs screens for people in a hurry. Now at North Pier Ferries." The client is a link to the work. No "passionate", no list of skills, no greeting first. Must be true today: put the date it was checked in your calendar.

**775. Something to play with**: one real piece of what you build, working inside the page, in place of a screenshot. The demo is a crate game with one button (press, Space or tap). Starts only when asked, no sound, can be restarted, works with keys and touch, stops when out of view. If it is a real product, show one task of it and not the whole.

**776. Real stats**: beside each project one result: a time, a share, downloads, sales. With what was measured, when, and where it can be checked. Small true numbers beat round ones. Without permission from the client, no number. Never invent one to fill the place.

**777. Guestbook**: visitors draw something and pin it on a wall. Strokes are kept as **numbers** (0–100) and colour numbers, and drawn with `createElementNS`; names go in with `textContent`. The demo keeps them in the visitor's own browser. For a public wall you need a server: limit size, count and rate, check every number again, look at each drawing before it is shown, offer removal, and say in one line what is kept.

**778. Only you**: something nobody else could have: your face drawn your way, your handwriting, your voice, the view from your desk. The demo draws a portrait as dots, lines or letters, with eyes that follow the pointer. The method: paint the photo on a 200 × 200 canvas, read the brightness, draw 58 × 58 marks by darkness. Your own photo or with permission.

## Code for four that were already here

| Name | Entry | What the code adds |
|---|---|---|
| Spotlight cursor | #27 | light with a soft edge that follows with a small delay, grows on enter and fades on leave; a button lights everything, and on touch it starts lit. SEEN: killianherzer.com |
| Particle dispersion | #24 | the logo builds itself from a cloud when it comes into view; the pointer pushes a hole of 90 px; the loop sleeps when all is still |
| Hover index | #175 | the row fills in black from the side the pointer came from; the photo follows and stays inside the window; also with Tab |
| X-ray hover | #219 | two drawings in the same place, the inner one cut to a circle with a scope ring; a button shows all of the inside |
