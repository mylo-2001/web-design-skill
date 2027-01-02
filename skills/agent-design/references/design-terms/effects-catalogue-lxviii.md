# Effects catalogue LXVIII (#1643–#1652): ten scenes for a night radio station

Ready code: `references/design-terms/demos/night-radio-ten.html` (one file, no library, no network). The station, its people and the numbers are invented; nothing is paid.

| # | Name | Address | Good for | How it is made |
|---|---|---|---|---|
| 1643 | A headline on strings | `#strings` | music, radio, festival, instrument maker | Each row of the letters is one string: thin outside a letter, thick inside. The pointer plucks it; the swing is a triangle from the plucked point that dies out. Sound only after a press. |
| 1644 | A dial that finds the words | `#dial` | radio, podcast, quotes, several offers | The distance to the nearest station decides how many letters are right. The status line gives the clear sentence once, not the noise. |
| 1645 | Lamp board for your message | `#board` | events, shop window, greetings | The text is drawn 15 pixels high and read back; each pixel is a lamp. The message stays readable in the field. |
| 1646 | A shelf of cassettes | `#shelf` | albums, episodes, archive | Spines are buttons. The chosen one slides up as a cassette and the tape wanders from one reel to the other with the slider. |
| 1647 | Transcript that follows | `#words` | podcast, interview, lesson, accessibility | Every word has a start and an end time. Press a word to jump; a range input does the same for the keyboard. |
| 1648 | Four rings that meet at the top | `#rings` | programme, calendar, configurator | Letters are set on circles. All rings get the same target but softer springs towards the middle, so they arrive one after the other. |
| 1649 | Contact sheet with a loupe | `#sheet` | photographer, wedding, press pictures | The loupe draws the same pictures 2.4 times larger around the pointer. A press draws a red circle as a growing line. |
| 1650 | A photo that stands straight | `#level` | photo tool, editor, before and after | The picture is enlarged just enough that no corner becomes empty. A grid shows only while it turns. |
| 1651 | One point, three formats | `#point` | image upload, CMS, social media | Store the point as two percentages with the picture. Each format is cut around it and stays inside the picture. |
| 1652 | Coins in a jar | `#jar` | collection, savings, loyalty points | Circles with simple physics that fall asleep when they lie still. The number is in the text, the jar is only the picture of it. |

## Rules

1. No sound without a press, and a button that says whether it is on.
2. Noise and scrambled letters are for the eye only (`aria-hidden`); the real sentence stands next to it.
3. Running text needs a pause, and the whole message must be readable somewhere without waiting.
4. Physics must come to rest. Stop the loop when nothing moves, otherwise the battery pays.
5. Everything that is dragged also has a range input or buttons.
6. Use one or two of these on a page, not all ten.

Related: cables #1341, split-flap #29, marking menu #639, hour planner #938.

## Checked and not checked

Checked on 2027-01-02 in Edge on Windows: widths 320, 768, 1280 and 1920, touch simulation at 390 and reduced motion; mouse drags, keys and every button. It ran at about 60 frames a second on the computer it was made on.
**Not checked:** how the sound is heard, Safari, Firefox, a real phone, a screen reader, a slow computer.
