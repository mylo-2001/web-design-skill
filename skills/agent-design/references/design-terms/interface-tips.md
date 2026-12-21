# Interface tips (#745–#753) and the six UI states

Small behaviours that make a product feel fast and careful. Nine were missing or held in one line; the rest of the
list of twenty is mapped in the last table. Browser support: MDN compatibility data read on 2026-12-17; check it again
before relying on it.

**Ready code:** `references/design-terms/demos/interface-tips.html` (tiny placeholder, show old data then refresh, shortcut hint,
sheet that closes by swipe and by Back, continuous corners, the six states). The server and phone parts (#747, #750,
#752) are instructions only.

## Contents
- Faster than it is: #745 image placeholder, #746 stale while revalidate, #747 pre-rendering
- Phone: #748 predictive back, #749 swipe to dismiss a sheet, #750 code from SMS
- Detail: #751 shortcut hints, #752 idempotency keys, #753 continuous corners
- The six UI states
- The twenty tips and where each one lives

## Faster than it is

**745. Blurred image placeholder (BlurHash, ThumbHash, tiny image)**: a blurred version of the photo stands in its place until the real one arrives.
- Rule: the box has its final size first (`width`/`height` or `aspect-ratio`, #10). The blur is a preview, not a loader: no shimmer over it. The photo fades in 200–300 ms, and at once when it came from the cache.
- How: the simplest needs no script: a 16–24 px wide WebP as a `data:` background on the image box, 200–600 bytes. BlurHash is a string of about 20–30 characters kept in the database next to the image URL; it needs JavaScript to draw it on a small canvas. Use it where the list comes from an API.
- Never: on the main picture of the first screen (load it early instead, #30), on logos, icons or screenshots with text, where a blur looks like a fault.
- Check: slow network, then a blocked image: the alternative text must be readable and the blur must not stay for ever as if something is coming.

**746. Stale while revalidate**: show the last known data at once, ask for the new in the background, swap when it arrives.
- Rule: right for lists, profiles, dashboards, articles. Wrong where an old value costs something: price and stock at checkout, balance, permissions. There, wait for the answer.
- How: HTTP `Cache-Control: max-age=60, stale-while-revalidate=600` (fresh for one minute, then old but usable for ten while the browser refreshes). In the app: React Query `staleTime` or the `swr` library.
- The swap must not move what is being read or pressed: keep order and height, or show "3 new" and let the person pull them in. Say how old the data is when it matters ("Updated 14:32").
- If the refresh fails, keep the old data and say so. An empty screen in place of good old data is worse than no refresh.
- Personal data: `private`, and clear it at logout.

**747. Pre-rendering the next page**: the browser prepares the page the person is about to open, so the press feels instant.
- How: `<script type="speculationrules">{"prerender":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/logout*"}},{"not":{"selector_matches":".no-prerender"}}]},"eagerness":"moderate"}]}</script>`. `moderate` starts when the pointer rests on a link or the press begins.
- Support: Chromium browsers. Safari and Firefox do not pre-render from these rules; the page works as before, so it is an addition and never a dependency. With a strict CSP add `'inline-speculation-rules'` to `script-src`.
- Rule: only for pages that change nothing when opened. Leave out logout, add to basket by link, one-time links, anything counted or billed.
- The scripts of the prepared page run before anybody sees it. Start analytics, video and sound after `document.prerendering` is false (`prerenderingchange` event).
- In a React or Next.js app use the router's own prefetch for inside links and these rules for real page loads.

## Phone

**748. Predictive back**: on Android the back gesture shows where it leads while the finger is still moving; letting go early cancels.
- Rule: Back closes the top layer first (menu, sheet, dialog, lightbox, search), then goes to the previous view. Never ask Back to do something else and never trap the person.
- Web: `<dialog>` and `popover` already close with Back on Android in Chromium. For an own overlay: `const w = new CloseWatcher(); w.onclose = closeSheet;` and `w.destroy()` when it is closed another way. Where `CloseWatcher` is missing, listen for Escape and keep a visible close button.
- Each real view (tab with its own content, step, filter set) has a URL, so Back returns to it with scroll and filters as they were.
- Native Android: move the old back handling to `OnBackPressedCallback` or the Compose handlers, otherwise the preview does not appear. iOS: do not cover the left edge swipe with a carousel.
- "Unsaved changes?" only when there really are some; better, keep a draft and let the person go.

**749. Swipe to dismiss a sheet**: a bottom sheet (#564) follows the finger and closes when pulled far enough or flicked.
- Rule: it follows 1:1 downwards and resists upwards (#53, rubber band). Close at more than about 35 % of its height **or** a flick faster than about 0.5 px/ms; otherwise it returns. The backdrop fades with the distance.
- Scrolling inside: only the handle and header drag, or the sheet starts to move only when its content is at the top. `touch-action: none` on the handle alone, `overscroll-behavior: contain` on the content.
- Interruptible (#19): catching it on the way back continues from where it is.
- Always a close button, Escape, Back (#748) and a press on the backdrop: a gesture is never the only way. With typed text inside, do not throw it away: keep it for the next opening.

**750. Code from SMS fills itself**: the code from the message appears over the keyboard and one press fills it.
- How: **one** real field, `<input inputmode="numeric" autocomplete="one-time-code">`, even when six cells are drawn (#226). No `maxlength` that cuts a pasted "123 456": remove the spaces in code.
- The message ends with a line of its own, `@example.com #123456`. Phones then offer the code only on that site, which also protects from a copy of the page. Chrome on Android can also read it after a question to the person, with the WebOTP API.
- Rule: never block paste. Show which number it was sent to with a way to change it, resend with a countdown, and do not delete the old code the moment a new one is asked.
- Where possible offer a passkey instead: no code to copy or to steal.

## Detail

**751. Shortcut hints**: the keys are written where the action is, so people learn them without a manual.
- Where: at the right of a menu row, in the tooltip of an icon button, in the command palette (#85), and on `?` a list of all of them.
- How: `<kbd>` in the interface font, quieter than the label but with full text contrast. ⌘ on Mac, Ctrl elsewhere, from the real platform. Hidden on touch (`@media (hover: hover) and (pointer: fine)`). `aria-keyshortcuts="Control+K"` on the control.
- Rule: do not take keys the browser or screen reader needs (Ctrl+W, Ctrl+L, Tab). A shortcut of one letter must not fire while typing in a field, and there must be a way to turn it off or change it (WCAG 2.1.4).
- The hint follows the rule of frequency: five useful shortcuts shown well, not forty.

**752. Idempotency keys**: the same request sent twice does the work once.
- Why here: a button that is disabled on submit (#207) does not cover a lost connection, a reload or an automatic retry. The person sees "error", presses again and pays twice.
- How: the client makes one key per **intent** (`crypto.randomUUID()` when the form opens, not on each press) and sends it as `Idempotency-Key`. Every retry uses the same key; a changed order gets a new one.
- Server: unique index on user + key, written in the same transaction as the work, with the answer saved. Same key again → the saved answer. Same key with different content → refuse. Still running → 409 and let the client ask again.
- In the interface: after a lost connection say "We are checking if it went through" and ask for the state, not "Failed, try again" (`loading-states.md`).

**753. Continuous corners (squircle)**: the curve starts gently instead of jumping from straight line to circle, as on phone icons.
- How: `.card { border-radius: 24px; } @supports (corner-shape: squircle) { .card { border-radius: 46px; corner-shape: squircle; } }`. The radius is about double, because a squircle with the same radius looks almost square. Where it is not supported the plain radius stays, and that is fine.
- Worth it from about 20 px and up: app icons, large cards, photos. On a 6 px field nobody sees it.
- Rule: one kind of corner for the whole product. Nested corners still follow inner = outer − gap (#68). Focus ring, border and shadow must follow the same shape: prefer `corner-shape` to a mask, which cuts them off.

## The six UI states

Every screen, list, form and button that depends on data or on an action is drawn in all six before it is called done.

| State | Shows | Must not |
|---|---|---|
| **Empty** | what will be here, why it is empty and the one next step. Three kinds: first time, no results (keep the search, offer to clear filters), all done | a bare "No data"; a drawing without an action |
| **Loading** | under 300 ms nothing, and no minimum display time once done (except a save-status line, `loading-states.md`); then a **skeleton** in the final layout when the layout is known, real progress when the total is known (#44, #106) | a spinner over the whole page; a skeleton that differs from what arrives |
| **Error** | what happened, what is safe, what to do: "Your order was not sent. Nothing was charged. Try again". Beside what failed, with everything typed kept | "Something went wrong"; a code without words; only a toast that leaves |
| **Success** | what was done, with the result itself (the new row, the order number) and the next step. Small for small actions | a celebration for a routine save; a success before the server agreed, unless it can be undone (#16) |
| **Disabled** | why, and what unlocks it (#48). Prefer a button that can be pressed and points at what is missing | pale text nobody can read; disabled with no reason |
| **Offline** | a quiet line, the last data with its time, what still works, "2 changes waiting" | an error for each request; losing what was written; a page that looks live but is not |

**Order of checks in code:** has data → show it (with a small note if refreshing, offline or the refresh failed); no data and waiting → loading; no data and failed → error or offline; no data and answered → empty. The common fault is testing `loading` first: good content disappears on every refresh.

**Also draw:** a little (one item), a lot (a thousand, very long names), part of it failed, and no permission.

**Announce:** `role="status"` for loading, success and offline; `role="alert"` for an error that stops the person. Move focus only when the error is in a form: to the first wrong field.

**Audit:** block the network, slow it down, answer with an empty list and with a 500, on every data area. Screenshot each. A state that has no picture has not been designed.

## The twenty tips and where each one lives

| Tip | Entry |
|---|---|
| Skeleton loaders | #106, #614, `loading-states.md` |
| Optimistic updates | #16 |
| Command menu | #85 |
| Shortcut hints | **#751** |
| Undo toasts | #31, #164 |
| Stale while revalidate | **#746** |
| Pre-rendering | **#747** |
| Blurhash placeholders | **#745** |
| View transitions | #20, #126 |
| Swipe-to-dismiss sheets | **#749**, #564 |
| Interruptible animations | #19 |
| Predictive back | **#748** |
| Hit slop | #12, `ux-laws` 2 |
| Safe area insets | #11 |
| One-time code autofill | **#750**, #226 |
| Tabular numbers | #8 |
| Balanced headlines | #71 |
| Continuous corners | **#753** |
| Idempotency keys | **#752**, #207 |
| Amazon triangle | #88 (safe triangle) |
