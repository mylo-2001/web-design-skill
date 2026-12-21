# Effects catalogue XXI (#799–#828): fifteen small UI motions and fifteen AI motions

The user named eight libraries of animated components to study: transitions.dev, hover.dev,
orbui.dev, awesmos.com, originkit.dev, boardui.com, evilcharts.com and effectui.com. Only their public names and free
previews were looked at; no paid or signed-in code was opened, and nothing was copied. **Code, drawings and wording here
are ours**, no library. effectui.com sells iOS design files, not web animations, so nothing came from it.

Most of what those libraries show was here already: accordion, tabs, toast, tooltip, skeleton, shake on error, success
check, like button, toggle, stepper, split-flap, coverflow, the state orb (#109, #173), thinking that folds (#654), the
radar spinner (#103) and many more. This catalogue keeps **only what was missing**. Charts and creative effects from the
same list follow in catalogue XXII.

**Ready code, open and copy:**
- `references/design-terms/demos/ui-motion-fifteen.html`: #799–#813, light page.
- `references/design-terms/demos/ai-motion-fifteen.html`: #814–#828, dark page.

One tile = its CSS block + its markup + its script block, with the base styles and the helpers.

Run in Chromium at 1440 and 375 px and with reduced motion, and checked for overflow at 320 px: no errors. Each button,
key and field was tried by a script (163 checks). Other browsers, real phones and screen readers are UNTESTED.

## Which one to choose

| The visitor must… | Take |
|---|---|
| not lose their place when a form changes | 799 card resize |
| see several notices without a wall of them | 800 banner stacking |
| land on round values without aiming | 801 magnetic slider |
| keep seeing what a field is for | 802 floating label |
| know a save is running and ended | 803 loading button |
| feel a search box empty out | 804 clear with dissolve |
| follow one row while a table sorts | 805 table sort |
| see that the drop will work before letting go | 806 file drop zone |
| notice one playful button on a loud page | 807 wet paint, 808 marquee |
| see a quiet link turn into an action | 809 draw outline |
| see which field is the one to ask in | 810 beam input |
| play with a headline | 811 bubble text |
| see the result of their vote | 812 bar poll |
| open a menu without it closing on the way | 813 flyout link |
| trust that an assistant is listening | 814 agent eyes, 815 dot agent, 828 soft mascot |
| change only part of a picture | 816 paint to change |
| read an answer while it is written | 817 streaming answer |
| know a reply is coming | 818 typing indicator |
| compare several tries | 819 answer versions |
| watch an agent work and stop it | 820 agent cursor |
| reach commands without the mouse | 821 slash menu |
| pick a model by what it is good at | 822 model switcher |
| know before the chat runs out of memory | 823 context meter |
| wait without worry | 824 Newton cradle, 825 Lissajous, 826 braille spinner |
| see a picture being made | 827 picture from noise |

## Small UI motions (#799–#813)

**799. Card resize**: a box takes the height of its new content instead of jumping, for example payment fields that
change with the method. Build: measure the old height, swap the content, measure the new height, animate between the two
in 380 ms, then set `height:auto` again on `transitionend`; the new fields fade up 6 px. Rule: only height moves, the
text never stretches. With reduced motion the swap is instant.

**800. Banner stacking**: new notices land in front and older ones sit behind, smaller and fainter; hover or Tab
spreads them out. Build: each item gets `--k` (0 = newest) and `translateY(k·-12px) scale(1-k·.05)`; `:hover,
:focus-within` turns that into `k·-58px`; the fourth and later are hidden. Rule: at most five kept; every notice has
its own dismiss button with a name.

**801. Magnetic slider**: near a mark (0, 25, 50, 75, 100) the handle is pulled onto it and the mark grows. Build: a
real `input type=range` on top with opacity 0, so keyboard and screen readers work; values within 4 of a mark become
the mark; Page Up and Page Down jump to the next mark. Rule: the value is always written next to it.

**802. Floating label**: the label sits inside the empty field and moves up, smaller, when the field has focus or text.
Build: CSS only, `input:is(:focus,:not(:placeholder-shown))+label` with `placeholder=" "`; scale .78 from the top left.
Rule: a real `<label for>`; never a placeholder used as the label.

**803. Loading button**: the button shrinks to a round spinner while it works, shows a drawn tick, then comes back.
Build: `data-s` = idle, busy, done; width animates to the height; the tick is a path with `stroke-dashoffset`;
`aria-busy` and a status line say "Saving" and "Saved". Rule: a second press while busy does nothing.

**804. Clear with dissolve**: pressing × empties the field at once and the old words blow up and away as dust. Build:
the text is drawn once on a canvas over the field, its pixels become particles that drift up and fade, left part first.
Rule: the field is empty and focused immediately; the dust is decoration, `aria-hidden`.

**805. Table sort**: rows slide to their new places, so the eye can follow one. Build: FLIP: read each row's top,
sort, read again, animate each row from the difference to zero in 420 ms; the header button sets `aria-sort` and turns
the arrow. Rule: the sort happens at once in the DOM; only the picture moves.

**806. File drop zone**: the dashed edge starts to march and the zone grows a little when a file is over it; files are
listed with a bar that fills. Build: four dashed backgrounds moved by `background-position`; a counter for
`dragenter`/`dragleave` so children do not flicker it; names written with `textContent`. Rule: the zone is also a real
file input with a label, and it says the types and the size limit.

**807. Wet paint button**: drips run down from the bottom edge on hover and focus, each with its own length and delay.
Build: five small rounded strips under the button, `scaleY` from 0 with different durations, a round drop at each tip.
Rule: one such button per page, for something light.

**808. Marquee button**: on hover the label slips up and a line of the same words runs through the button. Build: the
running line is copies of the label moving `translateX(-100%)`, paused until hover; `aria-hidden` on the copies. Rule:
the label stays the real name of the button.

**809. Draw outline**: a frame is drawn round the button one side after the other, top, right, bottom, left. Build: four
1.5 px lines with `scale` from their starting corner, 160 ms each, delays 0, 160, 320 and 480 ms; they go away together.
Rule: for quiet text buttons on editorial pages.

**810. Beam input**: a light runs round the border only while the field has focus. Build: a wrapper with 1.5 px padding
and a `conic-gradient` whose angle is a registered `@property`, animated, paused unless `:focus-within`. Rule: one field
per screen, the one to start with.

**811. Bubble text**: letters near the pointer grow heavier, their neighbours a little. Build: each letter a span,
weight by distance (850, 600, 420, base 250); needs a variable font; the whole word is the `aria-label`. Rule: one word or
short headline, never body text.

**812. Bar poll**: after a vote the bars grow to their share and the percentages appear; the vote can be changed. Build:
buttons with `aria-pressed`; the bar is `::before` with `scaleX(share)`; a live line says the result. Rule: show the
count of votes; demo numbers must be marked as such.

**813. Flyout link**: a panel opens from its link with a short rise and a small arrow, and stays open on the way down.
Build: `:hover, :focus-within` on the item; an invisible 12 px bridge above the panel; `visibility` with a delay so it
does not close at once. Rule: for two to five links with one line each; bigger menus are mega menus (#87).

## AI motions (#814–#828)

**814. Agent eyes**: two eyes beside the input follow the pointer, look at the text while the visitor types, blink now
and then and grow sleepy after nine idle seconds. Build: each pupil is moved toward the target, at most 9 px; blinking
is a lid that drops for 140 ms every 2.5 to 6 s. Rule: a friendly helper on a light product, not for serious work. The
eyes are `aria-hidden`.

**815. Dot agent**: one grid of dots takes a shape for each state: a soft circle that breathes (idle), rings that run
outward (listening), an arc that turns (thinking), a tick (done). Build: canvas, 13 × 13 dots; each state is a function
of position and time, and each dot eases 14 % a frame toward its target size. Rule: every state is also said in words.

**816. Paint to change**: the visitor paints over a part of a picture, lets go, and only that part turns into
something new through noise. Build: a mask canvas collects the strokes; on release, masked pixels mix from the old to the
new picture over 22 frames with noise that fades. A button does the same for a fixed area. Rule: always an "undo" or
"start over".

**817. Streaming answer**: words arrive one by one, each from a light blur, with a caret at the end; Stop keeps what is
there. Build: one span per word, 70 to 130 ms apart; `aria-busy` while writing; the whole answer is read out once at
the end, not word by word. Rule: with reduced motion the whole answer appears at once.

**818. Typing indicator**: three dots in a bubble hop one after the other where the reply will appear. Build: three
dots, the same 1.1 s animation with 150 ms delays; the bubble has the label "The helper is typing". Rule: only while
something is really on its way.

**819. Answer versions**: each new try is kept; ‹ 2 / 3 › moves between them, the text slides in the direction chosen
and the box takes the new height. Build: old and new text animated with the Web Animations API, the box height animated
and then set back to auto. Rule: the ends disable their button.

**820. Agent cursor**: a named cursor moves to each field and types into it, while a button lets the visitor take over.
Build: the cursor is absolutely placed and moved with `transform` in 550 ms; each field is marked while it is filled; a
status line says what happens. Rule: the agent never presses Send; the visitor checks and sends.

**821. Slash menu**: typing / opens a short list above the field; more letters filter it; arrows, Enter or Tab pick;
Escape closes. Build: the textarea is an ARIA combobox (`aria-expanded`, `aria-activedescendant`), the list a listbox;
"No command" when nothing matches. Rule: five to eight commands, each with a few words on what it does.

**822. Model switcher**: a pill names the model and what it is good at; the list opens from it, and the pill resizes
smoothly to the new name. Build: a button and a listbox, arrows and Enter, Escape or Tab close; the width is animated
from the old to the new measure. Rule: describe models by use (quick, careful), not only by name.

**823. Context meter**: a ring fills as the chat grows: quiet until 70 %, amber at 80 %, red at 95 % (as #660),
with advice in words.
Build: an SVG circle with `stroke-dasharray` = share × 2πr; a status line. Rule: the advice says what to do (start a
new chat with a summary), not only that it is full.

**824. Newton cradle**: five balls on threads; the two end balls trade the swing. Build: CSS only; the first and last
turn round the top of the thread, 1.1 s, one in each half. Rule: for long steady work in the background.

**825. Lissajous loader**: one point draws a looping figure with a fading tail. Build: canvas, x = sin(3t + π/2),
y = sin(2t), 60 earlier positions drawn smaller and fainter. Rule: change 3 and 2 for another figure, keep the tail
short.

**826. Braille spinner**: a text-only spinner (⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏) beside a status line. Build: ten characters, 80 ms each,
`aria-hidden`; the words are the status. Rule: for terminals, code tools and monospace pages.

**827. Picture from noise**: a picture forms from coarse grey noise to fine detail, the way an image model refines it.
Build: 24 steps; block size falls from 24 px to 1 px and noise fades; pixels are written into one ImageData per step,
never as thousands of small rectangles (that blocks the page). Rule: starts when it comes into view, says when ready.

**828. Soft mascot**: a round helper that breathes, blinks, and squishes with a happy face when pressed. Build: one SVG;
breathing is a slow `scale(1.03,.97)` from the bottom, the squish a spring of 600 ms. Rule: one or two moods, no more;
it is a button with a name.
