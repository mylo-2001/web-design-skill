# Effects catalogue XXXVI (#1027–#1057): app screens, twelve app parts and one long zoom

Eighteen rules for the screen of an app, twelve parts that nearly every app needs, and one journey from a forest to an
atom. **Where the ideas come from:** a list the user gave on 2026-12-25, two or three words per item. The zoom follows a
demo that was shown when Claude Opus 5.6 came out ("a forest, down to its atoms"); only descriptions of it were read, no
code. Everything here is our own code and wording, and the companies in the demos do not exist. The two photographs in the
first demo are real and CC0; their authors are named in its source.

**Ready code, open and copy** (one file each, no library, no network):

| Set | Demo |
|---|---|
| App screens #1027–#1044 | `references/design-terms/demos/app-screen-eighteen.html` (each rule can be switched off) |
| App parts #1045–#1056 | `references/design-terms/demos/app-parts-twelve.html` |
| The zoom #1057 | `references/design-terms/demos/forest-to-atoms.html` |

## Which one to choose

| The app must… | Take |
|---|---|
| look finished, without a new idea | the eighteen rules, top to bottom |
| ask for a time, a size, a weight | 1045 picker wheel for short lists; a plain time field when typing is quicker |
| set a value by feel | 1054 slider; an exact number also needs a field |
| turn one thing on or off, at once | 1052 switch; with a Save button take a checkbox |
| choose one of 2 to 5 actions for a thing | 1050 action sheet on a phone, 1056 context menu with a mouse |
| stop somebody before something that cannot be undone | 1055 modal; if it can be undone, do it and offer Undo |
| explain a word | 1046 tooltip, one sentence; more than that goes on the page or in 1048 accordion |
| show who takes part | 1051 avatar stack |
| show where we are in a deep tree | 1053 breadcrumbs; never in a flat app |
| show how big or how small something is | 1057 the long zoom |

# A. The eighteen rules for an app screen

Order matters: structure first, colour last. Related: catalogue XXVI (twenty features of a finished app) and
`interface-tips.md`.

### 1027. Real app icon
What: a drawn sign of the app's own, in the header, on the home screen, in the notification.
How: one shape, two colours, no words. Draw at 1024 px, look at it at 29 px. The system rounds the corners, the file is a full square.
Rules: not the first letter on a purple-pink gradient. No photo, no screenshot.

### 1028. Status bar
What: time and battery have their own space, and the screen's colour runs behind them.
How: `viewport-fit=cover` and `padding-top: env(safe-area-inset-top)`; in a mockup draw them, with a believable time.
Rules: dark signs on light ground and the reverse. Nothing that can be tapped lies under them.

### 1029. One-line titles
What: the title of a screen has two or three words.
How: name the place, not the benefit: "Lake walks". Test with the longest language, at 200 % text.
Rule: one line is the goal at normal text size. With large text it wraps; it is never cut off.

### 1030. Left-aligned text
What: titles, rows and cards start at the same edge.
How: `text-align: start`, so Arabic and Hebrew turn by themselves.
Rule: centre only what stands alone: an empty state, the text of a dialog with one line.

### 1031. No text on gradients
What: words stand below the picture on a plain surface, not on a picture with a dark veil.
How: photo, then a text block with its own background in the same card.
Rule: if it has to be on the photo, measure the contrast at the brightest place behind the letters: 4.5 at least.

### 1032. One icon set
What: one family, one line weight, one size.
How: `stroke-width` and `viewBox` the same for all; the active tab changes colour or fills, not the family.
Rules: no emoji in between: they look different on every system. Licences and names: `animated-icons`.

### 1033. Short labels
What: one word under a tab icon, one or two on a button.
How: write the Greek and the German first; what fits there fits everywhere.
Rules: no icon without a word in the tab bar. 11 to 13 px is the lower limit there, and only there.

### 1034. Real photos
What: a photo of the real thing, not a coloured area or a generated stand-in.
How: ask for the photos before you design. No photo yet: leave the picture out and let the text carry the card.
Rule: people, places and products are never invented. Free sources and their licences: `design-sources`.

### 1035. Same crop
What: pictures of the same kind have the same proportions.
How: `aspect-ratio: 4/3; object-fit: cover`, and `object-position` per picture where the subject sits at the edge.
Rule: look at every crop. A face cut at the forehead is not solved by a rule.

### 1036. Names wrap
What: a name takes two lines when it needs them.
How: no `white-space: nowrap`; cards in a row line up at the top, the picture above has a fixed height.
Rule: cut only free text such as a message preview, never a name, a price or an address.

### 1037. Same gaps
What: one distance between blocks, one inside a block, one to the edge.
How: 12 between, 14 inside, 20 to the edge, as three variables. `gap`, not margins.
Rule: when something needs more room, take the next step of the scale, not one pixel more.

### 1038. One card style
What: same corners, same surface, same edge.
How: a card is white on light grey, or has a hairline, or a shadow. One of the three.
Rule: a card inside a card is a sign that one of them is not needed.

### 1039. Fewer lines
What: space separates; a line stays where space is not enough.
How: take all lines out, look, put back only what is missed. In lists the line starts at the text, not at the icon.

### 1040. Human dates
What: "Tomorrow, 6:10", "Sunday", "3 May", not `2027-04-18T06:10:00+09:00`.
How: `Intl.RelativeTimeFormat` up to a week, then `Intl.DateTimeFormat` with the user's language. A `<time datetime>` keeps the exact value.
Rules: the time zone of the place where it happens; name it when it is not the user's. "Tomorrow" is worked out again after midnight.

### 1041. Keyboard-safe
What: the field being typed in and its button stay above the keyboard.
How: `interactive-widget=resizes-content` in the viewport tag (Chrome, Firefox), for Safari `visualViewport` and `scrollIntoView({block:'center'})`.
Rules: right `inputmode` and `enterkeyhint`; the field has 16 px text or iOS zooms in. Try it on a real phone, the browser's phone view has no keyboard.

### 1042. Tap states
What: the thing under the finger answers at once.
How: `:active` with a darker surface or `scale(.97)`, in under 100 ms, `touch-action: manipulation`.
Rule: `:hover` only inside `@media (hover: hover)`, or it stays stuck after a tap.

### 1043. Grouped settings
What: things that belong together stand together, with a name above.
How: 2 to 5 rows per group; the current value on the right. Sign out alone at the end, delete account behind it (catalogue XXVI).
Rule: the name of a group is a word from the user's life, not from the code.

### 1044. Colour last
What: the screen works in grey first. Then one colour is added.
How: that colour means: can be tapped, or is on. Nothing else gets it.
Rule: red, orange and green stay free for error, warning and success, and never stand alone without a word or sign.

# B. The twelve app parts

Each works by touch, mouse and keyboard in the demo. Where the browser has the part, it is used: `<dialog>`, `<details>`,
`popover`, `input[type=range]`, radio buttons.

### 1045. Picker wheel
What: day, hour and minutes on turning drums; the row in the middle is chosen.
How: a list with `scroll-snap-type: y mandatory`, so finger, wheel and momentum are the browser's own. `rotateX` from the distance to the middle. The chosen row is `round(scrollTop / 44)`.
Rules: `role="spinbutton"` with `aria-valuetext`; arrows, Home, End and typing "17" work. Quick key presses cut each other's glide short: jump instead of gliding when they come close together. Under about 60 rows. The sentence below says the whole choice in words.

### 1046. Tooltip
What: one sentence about a word, on hover, focus or tap.
How: `role="tooltip"` and `aria-describedby`, 350 ms delay with the mouse, none with the keyboard. It turns below when there is no room above, and the arrow stays on the word.
Rules: Escape closes it, the pointer may move onto it. Nothing in it can be clicked, and nothing important lives only there. Animated versions: #125, #171, #531.

### 1047. Rating stars
What: five stars, chosen with one tap.
How: five radio buttons with a drawn star each: arrow keys and screen reader come for free. The word next to it says what was chosen: "Good, 4 of 5".
Rules: 48 px each. Hover shows a preview, leaving brings the choice back. An average is shown as a number too. Liquid version: #229.

### 1048. Accordion
What: questions that open and close.
How: `<details name="faq">`: only one is open, without a script. The height glides with `interpolate-size` and `::details-content`, where the browser has them.
Rules: the first one is open. The browser's own search finds closed text. Never hide what everybody needs. More: #294, #594, #678.

### 1049. Search bar
What: results while you type, also with a typing mistake.
How: `role="combobox"` with a `listbox`; the focus stays in the field and `aria-activedescendant` moves. When nothing contains the text, compare by letters missing, extra, wrong or **swapped** (without the last one "chian" does not find "chain").
Rules: results from the first letter, before that the usual things. Nothing found: say so and offer a way on. For a server: wait 200 ms, cancel the old request, never let an old answer overwrite a new one.

### 1050. Action sheet
What: two to five actions rise from the lower edge.
How: `<dialog>` with `showModal()`, at the bottom, `padding-bottom` with the safe area. It comes in 320 ms and leaves in 200.
Rules: Cancel stands apart. The dangerous one is red and last. Outside, Escape and Cancel all close it, and the focus returns to the button.

### 1051. Avatar stack
What: overlapping circles for the people in something, with "+2".
How: negative margin, a ring in the colour of the ground. A tap spreads them and shows the names.
Rules: at most four or five. Initials must stay readable where circles overlap: overlap by 9 of 48 px, not more. Colours with 4.5 to the letters. With hover: #520.

### 1052. Switch
What: on or off, effective at once.
How: `<input type="checkbox" role="switch">`, only styled. The knob gets a little wider while pressed.
Rules: the whole row is the target. The label names the thing and does not change ("Rain warning", not "Turn rain warning on"). If saving fails it goes back and says why. Looks: #245, #465, #561.

### 1053. Breadcrumbs
What: the way back up, and the middle folds away when there is no room.
How: `nav` with `ol`; try the whole trail, then hide the second, the third… until it fits. "…" is a button that opens it again.
Rules: first, last-but-one and last always stay. The last is not a link and has `aria-current="page"`. Flex items shrink and hide the overflow you are measuring: `flex: none`. Looks: #90, #151.

### 1054. Slider
What: a value between two ends, with the number above the thumb.
How: `input[type=range]`; the filled part is a gradient up to `calc(14px + (100% - 28px) * p)`, because the thumb's middle never reaches the edge.
Rules: 44 px high to touch, although the line is 8. `aria-valuetext` with the unit. Both ends are named. More: #116, #638, #801.

### 1055. Modal
What: one question that has to be answered now.
How: `<dialog>` with `showModal()`: focus trap, Escape and the inert page behind are the browser's. Focus starts on the harmless answer.
Rules: the title is the question, the buttons repeat the verb ("Keep it", "Cancel the repair"), never "OK" and "Cancel" for a cancellation. No modal on top of a modal. Depth and morph: #485, #126.

### 1056. Context menu
What: actions for one row, by right-click, long press or three dots.
How: `popover="manual"`, placed at the pointer and pushed back into the window; it grows from the corner next to the pointer. Long press after 480 ms, unless the finger moves 9 px.
Rules: **not** `popover="auto"` with a long press: it closes when the finger lifts. The three dots are always there, because nobody sees a long press. Arrows, Home, End, Escape and Shift+F10 work. Remove offers Undo. See #863.

# C. One long zoom

### 1057. From the forest to one atom
What: one picture gets closer without a cut: redwood forest 100 m wide, trunk, bark, shoot, needle, stoma, chloroplast, stack of sacs, membrane, protein, chlorophyll, and at 0.1 nm the magnesium atom. Twelve powers of ten in 42 seconds, or 14 at 3×, and back.
How: one number, `Z = log10(width in metres)`, moves evenly; so each power of ten takes the same time. Ten small scenes, each drawn in its own unit (m, µm, nm, Å: one unit for all runs out of digits at about 10⁻⁷). Two neighbours are drawn over each other for a third of a power of ten, and the thing we are going to is at the same place and the same size in both. Details smaller than two pixels fade out, or they flicker.
What it needs: **one small shader per scene.** All in one program took over 30 seconds to compile and froze the page; ten programs with `KHR_parallel_shader_compile` were ready in 3 to 5 seconds (measured on one laptop with an AMD 780M). The journey waits at a scene that is not ready.
Rules: sizes are looked up, not guessed (membrane 4 nm, sacs every 16 nm, magnesium to nitrogen 0.206 nm), and the page says what is not true to nature: colours below about 400 nm are invented, an atom has no surface, and its nucleus would still be 14,000 times smaller than the last picture. A scale bar in 1-2-5 steps, a slider with Page Up/Down for the stops, Pause. Reduced motion: it stands still and is moved with the slider. Without WebGL: the stops as text.
For other subjects: a watch down to a tooth of a gear, a loaf down to a grain of yeast, a map from the country to the door.
