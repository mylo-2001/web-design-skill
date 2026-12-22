# Effects catalogue XXVIII (#938–#947): ten app controls you can feel

Ten inputs for apps, staff tools and shops. Each one lets the hand do the work (drag, paint, tear, peel, pull) and each
does the same job from the keyboard and from plain buttons. The ideas were seen as public preview clips in the 21st.dev
search on 2026-12-22; no component page or component code was opened. **The code, layout, look, names and content are
ours.** The site's terms forbid copying its previews, titles and texts, so take the behaviour and write your own.

**Ready code, open and copy:** `references/design-terms/demos/app-controls-ten.html` (one file, no library, no network). Add
`?now=2026-12-22T10:00` to freeze its clock and `?codefail=1` to see #944 refused by the server.

Shared rules in the demo:
- While a finger or mouse holds something, it follows at once, with no easing. Easing starts on release: 120–320 ms,
  `cubic-bezier(.23,1,.32,1)`. Buttons press with `scale(.97)` over 160 ms (`emil-design-eng`). Key presses do not animate.
- Sideways drags use `touch-action: pan-y`, so a vertical swipe still scrolls the page. Only the tick column of #940
  takes the vertical swipe too.
- A drag starts after 3–8 px. Under that it stays a click.
- Every drag has a second way: a range input or slider keys, a number field, or a button.
- With reduced motion, results appear at once: no flight, no fall, no reel. The ring of #942 moves in 5 s steps.
- What changed is said once in a polite live region, after the change, not on every pixel or key.

## Which one to choose

| The person must… | Take |
|---|---|
| find an hour that suits people in several time zones | 938 shared-hour planner |
| split a fixed amount between parts | 939 shares that always make 100 |
| tick many rows quickly | 940 paint-to-tick list |
| set a reminder or booking date without opening a calendar | 941 date you can type |
| approve a sign-in on a phone | 942 match-the-number sign-in |
| leaf through months and leave notes | 943 tear-off month |
| uncover a gift code when they are ready | 944 peel strip over a code |
| see how a text was put together | 945 who wrote this |
| notice that a login failed, on a playful product | 946 wrong password falls out |
| give a length for something made to measure | 947 tape-measure field |

Work tools: 938–942 and 945 (**ERP**). Use 943, 944, 946 and 947 where a little theatre fits the brand.

### 938. Shared-hour planner
What: one strip per person shows night, free hours and work. One frame crosses all strips. A sentence says who is at
work, who is only awake and who would be asleep. A button finds the best start.
Use: booking calls across countries, shift handovers. Not: everyone in one zone (use a normal picker), or more than about 7 people.
How:
- The strips cover one day of the organiser. Start = the first instant of that date in the organiser's zone, end = the
  first instant of the next date. That span is 23, 24 or 25 hours, so take the range's `max` from it, never from 1440.
- Local time only through `Intl.DateTimeFormat(…, { timeZone, hourCycle: 'h23' }).formatToParts(instant)`. Offset of a
  zone at an instant = those parts read as UTC, minus the instant. Never store "+2": it changes twice a year.
- Work in steps of 15 minutes. That fits the half-hour and 45-minute zones (Kolkata +5:30, Kathmandu +5:45).
- One `<input type="range">` over all strips, `max = dayLength − length`. Give the visible frame `left = value / day`
  and `width = length / day`. The input stays invisible on top; the frame shows its focus ring.
- Best time: each quarter hour costs 0 at work, 1 awake, 2 on a day off, 5 asleep, summed over people. Lowest sum wins,
  then the lowest worst person, then the earliest. If nobody fits fully, the sentence says "2 of 4", not "perfect".
- Show the weekday when a person's date differs, and end the copied text with the UTC time.
Accessibility: `aria-valuetext` reads "13:00 to 14:00 in Volos. Working hours for 2 of 4…". Night, free and work differ
in brightness, a weekend is also hatched, and the sentence carries the meaning.
Phone: names sit above the strips and hours are printed every 6 h. The whole strip is the target, because a 30-minute frame is only about 7 px wide.
Traps: `new Date('2027-03-28T00:00')` uses the visitor's zone, not the organiser's; some zones skip midnight itself; the
weekend and working hours here are fixed (Saturday and Sunday, 9 to 18), so take them per person in a product.
Idea seen on 21st.dev: https://21st.dev/@emiralbayrak038/components/timezone-planner, 2026-12-22; our own code and design.
Tested: offsets of Kolkata, Kathmandu, Adelaide, St John's, Athens and Lord Howe in both seasons; days of 23, 24.5 and 25 h;
Cairo's skipped midnight; best start compared with all 93 starts; mouse, touch and arrow keys.
Nearest: #666 Offices with their own clock (shows, does not plan), #652 Calendar that knows the price.

### 939. Shares that always make 100
What: a plank sawn into parts. Moving a saw line gives to one side what it takes from the other. A lock freezes a part.
Use: budgets, commission, stock split between shops. Not: parts that need not add up (use separate fields).
How:
- Keep an array of whole numbers with a fixed sum. A line trades between the nearest open part on its left and on its
  right, so a locked part in between slides along with its share unchanged.
- **Largest remainder** for every split: round all down, then give the missing points to the largest remainders.
  1:1:1 gives 34, 33, 33; ordinary rounding gives 99. Do the same with the money in cents, so the amounts add up too.
- A typed share is exact, limited to what the locks leave free, and the other open parts share the rest in proportion.
  The +/− buttons trade one point with the largest open part, so many small steps do not blur the other shares.
- During a drag, compute from the values at the start of the drag, not from the last frame, or rounding drifts.
- Two lines on the same spot (a part at 0): wait for the first 3 px and pick the line that can go that way.
Accessibility: each line is `role="slider"` with arrows ±1, Page keys ±10, Home and End; its text names both parts.
Parts have a pattern as well as a colour, and the list below has the same order with names, numbers and amounts.
Phone: take the nearest line within 24 px of the finger. Small parts lose their label in the plank, never in the list.
Traps: percentages stored as decimals; a lock that only disables the field but not the line; checking the sum only in the browser (check it on the server too).
Idea seen on 21st.dev: https://21st.dev/@dhxwhy/components/allocation-slider, 2026-12-22; our own code and design.
Tested: 20 000 random splits exact and within one unit of the true share; 3 000 random edits stay whole and at 100;
amounts equal the total to the cent; locks, typed 99, words, a part at 0; control: a drag away from a line does nothing.
Nearest: #640 Range filter over a histogram, #638 Slider whose ruler bends over the knob.

### 940. Paint-to-tick list
What: press a box and draw down the column; every row you pass gets the same tick. Going back gives rows their old state.
Use: inboxes, order and stock tables, permissions. Not: lists under about 5 rows, or ticks that act at once (payments, deletes).
How:
- The first box decides: if it was empty the stroke ticks, if it was ticked the stroke clears. Never toggle each row.
- Keep a snapshot from the start of the stroke. On each move: rows between start and pointer get the value, all others the snapshot.
- Real checkboxes. The browser still sends a click after the press, which would undo the first box: cancel that one
  click, and only when `event.detail > 0`, so Space and screen-reader clicks always work.
- Near the top or bottom 56 px of the window the page scrolls 7 px a frame while you hold.
- One Undo for the last stroke, and an action button that counts ("Send 4 cuts").
- A pencil line follows the stroke and fades in 200 ms.
Keyboard: Space ticks one; Shift+Space or Shift+click fills from the last row; Shift+Up/Down paints; arrows move.
Phone: `touch-action: none` on the 56 px box column only. The rest of the row scrolls the page.
Traps: `touch-action: none` on the whole list traps the page; the "all" box needs its mixed state; long virtual lists need row numbers, not elements.
Idea seen on 21st.dev: https://21st.dev/@dhxwhy/components/drag-select-checkbox-group, 2026-12-22; our own code and design.
Tested: tick, clear, undo, shift+click, all keys, a tap ticks once, touch paint of 4 rows with the page still; controls:
a drag or swipe on the text changes nothing. UNTESTED: scrolling at the window edge while painting.
Nearest: #159 Accessible reorder, #31 Undo, don't confirm.

### 941. Date you can type
What: type "next fri 3pm" or «αύριο στις 5 το απόγευμα». The understood date appears in full and the calendar marks it.
Use: reminders, tasks, bookings by staff. Not: birth dates (three fields), or as the only way in: keep the calendar beside it.
How: a small parser of our own, about 120 lines, no library. It takes known phrases out of the text one after another; **whatever is left over stops it**.
- One reading: the full date, with everything it assumed written under it (year added, whole day, "morning is taken as 09:00", time zone).
- Two or more readings: Save stays off and buttons ask. "3/4" is 3 April or 4 March. "At 5" is 05:00 or 17:00. "Next
  Friday" on a Tuesday is this week's or the one after. «Στις 14» is 14:00 or the 14th. Midnight on Friday is its start or its end.
- A choice writes back a text with one reading only ("1 January 2027 15:00"; 10 and 11 need "am"), so the field never asks twice.
- Not understood: it quotes the word ("tomorow") and saves nothing. "By Friday" is refused too: a deadline is not a date.
- Refused with the reason: 31 February, "Monday 25 December" when it is a Friday, a time that has passed, and an hour
  the clocks skip (03:30 on 28 March 2027 in Athens). An hour that comes twice in autumn is accepted and said.
- Greek: compare without accents and with final ς as σ. JavaScript's `\b` does not know Greek letters: use
  `(?<![\p{L}\p{N}])…(?![\p{L}\p{N}])` with the `u` flag.
- Count days on `Date.UTC` values, so a clock change cannot move a date. Build the final instant only at the end.
- Send the server the date, the time and the zone name, and check them again there.
Accessibility: the result is announced 0.7 s after the last key, not on every key. The calendar is one tab stop with arrow keys.
Phone: the field uses the normal keyboard; the calendar cells are at least 44 px, at 320 px wide too.
Traps: a library that quietly picks a month order; the visitor's zone and the shop's zone may differ (say which one is used).
Idea seen on 21st.dev: https://21st.dev/@dhxwhy/components/natural-language-date-picker, 2026-12-22; our own code and design.
Tested: 59 phrases with the expected dates, 15 refusals with their reason, 8 unknown texts, 838 written-back dates
(two languages) read again; Enter cannot force an unclear date; visitors in New York, Kolkata and Auckland.
It does not know "every Monday", "next month", "end of month", holidays or spoken numbers above ten: it says so instead of guessing.
Nearest: #240 Live search, #14 Combobox, #652 Calendar that knows the price.

### 942. Match-the-number sign-in
What: the computer shows a two-digit number inside a ring that runs out. The phone asks for that number.
Use: staff and admin sign-in where the phone app already approves requests. Not: as the only protection of valuable accounts (use passkeys).
Why: with a plain "Approve?" button, an attacker who has the password sends request after request until a tired person
taps yes (push fatigue, MITRE ATT&CK **T1621**). The number is only on the screen of whoever is signing in, so a person
who is not signing in has nothing to match.
**Honest limits, say them to the client:**
- **The server makes the number, keeps it, and checks the answer.** If the page or the app makes or compares it, it is
  decoration. The demo has a pretend server in the page and says so.
- Three choices are the weak form: a blind tap is right one time in three. **Typing the number** is one in ninety. The demo has both; prefer typing.
- It does not stop a fake login page that passes the number on in real time (adversary in the middle, **T1557**).
  Passkeys and security keys do, because they are bound to the real address.
How:
- Server: number from a secure random source, tied to one sign-in attempt, one answer only (right or wrong, then closed),
  short life (45 s in the demo, 60 s or more is kinder), a limit on requests per account, a log. The phone gets the
  three choices without a mark on the right one, and in typing mode no number at all.
- Phone: what is being opened, browser, rough place, time. **"No, it is not me"** is always there, closes the request
  and tells the person to change the password.
- Ring: an SVG circle with `pathLength="100"`, `stroke-dashoffset` 0 to 100, linear, over the lifetime. The seconds are also in text.
Accessibility: only the number, "10 seconds left" and the result are announced. A new number is one button away, so the time limit can be renewed.
Phone: when the sign-in itself starts on the same phone, this gives nothing. Offer a passkey there.
Traps: putting the number in the push notification; letting a wrong answer try again; a countdown only in the browser.
Idea seen on 21st.dev: https://21st.dev/@ham7a311/components/number-match-sign-in, 2026-12-22; our own code and design.
Tested: right, wrong, not me, typed, one digit, expiry with the 10 s warning, 300 numbers in range and spread. UNTESTED: any real server, push service or authenticator app.
Nearest: #226 OTP fusion, #115 Slide to confirm, #868 Pattern unlock.

### 943. Tear-off month
What: a wall calendar. Pull the sheet sideways: it hangs from the far corner, then rips and falls, and the next month is already there.
Use: events, small booking pages, a studio's or school's calendar. Not: a date field in a form, or jumping many months (add a month list).
How:
- The next month is drawn under the top sheet from the start, `inert`.
- Pull right: `transform-origin: 0 0`; pull left: `100% 0`. Angle = 0.075° per px, at most 17°. Past 110 px, or a quick
  flick past 50 px, it tears; otherwise it springs back in 260 ms.
- The state changes at once. What falls is a copy: 560 ms, moving 460 px down and turning, with a jagged `clip-path` at
  its top. Put the shadow on a wrapper with `drop-shadow`, because `clip-path` cuts a `box-shadow` away.
- Falling speeds up, so this one movement may start slow (`cubic-bezier(.45,.05,.8,.6)`).
- Notes are stored by ISO date. A day with a note has a dot, and the note is also in the button's label and in a line below.
- `Previous month` puts the sheet back: 240 ms from above. Nothing is lost by tearing.
Keyboard: arrows move by day, Page Up and Page Down change the month, focus stays in the grid.
Phone: sideways only; a vertical swipe scrolls. The two buttons do the same.
Traps: a click fires after the pull (ignore it for 60 ms); changing the month only when the fall ends makes fast use lag; months with 6 weeks change the height.
Idea seen on 21st.dev: https://21st.dev/@emiralbayrak038/components/tear-off-calendar, 2026-12-22; our own code and design.
Tested: short pull returns, long pull tears, over the year end both ways, notes by keyboard, touch tear, vertical swipe scrolls instead.
Nearest: #290 Page peel and #845 Page curl (a corner turns, nothing falls), #652 Calendar that knows the price.

### 944. Peel strip over a code
What: a foil strip rolls back and uncovers a gift code. Pull it back and the code is covered again.
Use: gift cards, one-time vouchers, codes read in a public place. Not: a discount everybody gets (just print it), or a sign-in code in a hurry.
How:
- `p` from 0 to 1 is the pull divided by the width. The foil gets `clip-path: inset(0 0 0 X)`; a rolled edge moves to X
  with `translateX` and grows from 12 to 64 px, then shrinks to a 30 px roll at the end that you can grab to cover the code.
- Release past 45 % opens it, less closes it. When covering, below 70 % closes it.
- **The code is not in the page until it is needed.** Ask the server when the pull passes 15 % or the button is pressed,
  and remove it from the page (field and announcement) when it is covered. A code hidden under a picture is readable in the page source.
- If the server refuses, the strip closes and says the voucher is still valid.
- Covering is for people looking over a shoulder. It does not protect the code: the server must tie it to an owner and to one use.
Accessibility: the button "Uncover the code" (`aria-expanded`) does everything the pull does. The code is a read-only
field, so it can be focused, selected, read letter by letter and copied; focus goes there after the button. The foil is `aria-hidden`.
Phone: pull anywhere on the strip, 76 px high.
Traps: the old code still in the live region after covering (this happened in our first version and a test found it); a Copy button that says "Copied" when the browser refused.
Idea seen on 21st.dev: https://21st.dev/@emiralbayrak038/components/peel-to-reveal-gift-code, 2026-12-22; our own code and design.
Tested: covered page has no code in it, before and after; short pull, long pull, pull back, button, keyboard, copy, server refusal, touch.
Nearest: #287 Sticker, #278 Scrapbook and peeling tape, #115 Slide to confirm.

### 945. Who wrote this
What: a text field that tints what the assistant wrote and what was pasted. A bar gives the shares, a list names each passage.
Use: editors with an assistant, reports that several hands touch, as help for the writer. Not: grading, hiring or accusing anyone.
**What it cannot know, and must say on the page:** text read from an AI tool and typed by hand counts as typed. A paste
may be the writer's own words. Dictation, extensions and scripts may arrive without a trace ("not recorded"). It
records the route into the box, never the author.
How:
- A plain `<textarea>` with a tinted copy of the text behind it, same font, padding and wrapping, transparent letters.
  Undo, spelling and screen readers keep working, unlike in a `contenteditable`.
- One letter per character of the text: typed, assistant, pasted, not recorded. At `beforeinput` note the selection; at
  `input` replace exactly that part. Comparing old and new text alone guesses wrong inside "aaa"; use it only for deletes and odd cases.
- `inputType` gives the route: `insertText` typed, `insertFromPaste` and `insertFromDrop` pasted, anything unknown
  **not recorded**, never "typed" by default. The assistant inserts through your own function.
- Undo: keep the tags of the last 300 texts and look the restored text up.
- Shares count visible characters, with #939's largest remainder, so they make 100.
- Save the tags with the text, or the next visit starts as "not recorded".
Accessibility: assistant text has an underline and pasted text a hatch, so it does not depend on colour. "List the passages" gives the same in words.
Phone: the shares move under the letter. The field grows with the text, so there is no scroll inside a scroll.
Traps: a tint layer that wraps differently by one pixel; the share as a verdict. Tell people it is recorded, and before you send it to anybody.
Idea seen on 21st.dev: https://21st.dev/@aashirzayd/components/authorship-ledger, 2026-12-22; our own code and design.
Tested: typing inside an assistant line splits it, a real Ctrl+V with an emoji over a selection, delete, undo, a change
by script is "not recorded", always 100 %. UNTESTED: IME and Greek dead keys, autocorrect on phones, dictation, drag and drop.
Nearest: #658 Review of edits. The record of how text arrived is new.

### 946. Wrong password falls out
What: after a rejected sign-in the dots drop out of the field, bounce and settle at the bottom of the card. The field is empty.
Use: playful products, a kiosk, a games or club login. Not: banks, health, or a page people meet many times a day.
How:
- Order: the server says no, the field is emptied, the error is written and focus returns. **Then** the dots fall. Nobody waits for them.
- **Always nine dots**, whatever was typed, so the drop does not give the length away. The function that draws them
  takes no argument: it never sees the password. No letters, even when "Show" was on; the field also goes back to hidden.
- Gravity 2300 px/s², bounce 0.38, floor friction 0.86, a 22 ms delay from dot to dot, simple pushes between circles,
  fixed steps of 1/120 s. The loop stops when they rest, or after 3 s.
- The first key of the next try clears them in 200 ms.
- The error names no field ("name and password do not match"), so it does not reveal which names exist. Limits on tries belong to the server.
Accessibility: `role="alert"` text; the dots are `aria-hidden`. Reduced motion: no dots, same text. `autocomplete` stays on for password managers.
Phone: about 90 px of floor under the button is enough.
Traps: emptying the field before the answer (a lost connection would cost the typing); a shake and a fall together: choose one.
Idea seen on 21st.dev: https://21st.dev/@renderloop/components/falling-password, 2026-12-22; our own code and design.
Tested: 2 and 28 characters both give nine dots, the typed text is nowhere in the page, dots end on the floor, typing clears them, the right password drops nothing.
Nearest: #464 Shake on error, #894 Empty results fall into a pile, #900 Mascot covers its eyes, #33 Show password rules.

### 947. Tape-measure field
What: pull a tape out of its case. The number at the mouth is the width, and a small shelf below grows with it.
Use: furniture, curtains, frames, glass, anything cut to size. Not: precision to the millimetre, or several lengths in one table (plain fields).
How:
- 8 px per centimetre. The tape is one strip, moved with `translateX`; the hook is 0, so the numbers grow towards the
  case, as on a real tape. Marks are two repeating gradients, numbers every 10 cm, the hundreds in red.
- The drag is relative: the tape moves exactly with the finger, wherever you hold it. Values land on 0.5 cm.
- A flick above 0.5 px/ms runs on by speed × 110 ms, then locks (320 ms). A normal release locks in 120 ms.
- "Reel in" returns to the smallest size in 300 ms and turns into "Pull back to 102", so a tap by mistake costs nothing.
- **The number field stays the boss**: it takes 124.5, 124,5, 1.2 m, 1180 mm and 40 in, says when it rounded, and refuses a size you do not make with the limits in the message.
Accessibility: a hidden range input follows the tape (arrows 0.5 cm) and the tape shows its focus ring; plus and minus buttons; the shelf drawing is `aria-hidden`.
Phone: the case is 96 px, the rest is tape; vertical swipes scroll.
Traps: `<input type="number">` refuses the Greek comma in some browsers, so use `inputmode="decimal"` and read it yourself; never send only the drawn value, always the number the person can read.
Idea seen on 21st.dev: https://21st.dev/@xevrion/components/xevrion-tape-measure, 2026-12-22; our own code and design.
Tested: 80 px of pull is 10 cm by mouse and by touch; comma, metres, inches, out of range; arrows; reel in and back; the tape at the mouth equals the field; control: a click does not move it. UNTESTED: the flick, and a price tied to the width.
Nearest: #638 Slider whose ruler bends over the knob, #667 Year ruler, #895 Picture follows the value.

## What was run, in one place

One file, the demo, with Python Playwright and Chromium, headless (`--use-angle=d3d11 --enable-gpu`), Athens time zone,
clock frozen at 22 December 2026, 10:00. **276 checks, 276 pass, 0 fail:**
- 106 on the functions alone: time zones, largest remainder, date phrases.
- 110 at 1280 × 800: every control by mouse and keyboard, nine of the ten with a control test where no input gives no
  effect; Tab passes all ten in page order (81 stops) with a visible focus style; nothing hidden takes focus; CLS 0 on load.
- 23 at 390 and 23 at 320 px with touch: taps, then drags; no sideways overflow before or after use; every target at least 44 px.
- 14 with reduced motion, other visitor time zones and the expiry of #942.
- Zero console errors, no network request. Text contrast was calculated for 15 colour pairs, the lowest for normal text is above 4.5.

**UNTESTED:** Safari and Firefox; real phones; screen readers (labels and live regions were only read from the DOM);
frame rate; browser zoom and large text settings; right-to-left pages; everything marked UNTESTED in an entry.
