# Effects catalogue XXVI (#912–#931): twenty features a finished app has

The small things that make an app feel complete: what the person gets, the interface pattern with values and states,
how to build it on the web, the native route, the store or legal rule, and what the web cannot do.
The list of twenty came from the user. Every platform fact below was read on **2026-12-22** in the official page linked
next to it. Browser support comes from MDN's compatibility data, version 8.1.14 (2026-12-17), marked **[BCD]**.
Support changes: read the linked page again before you promise a feature to a client.

**Ready code, open and copy:** `references/design-terms/demos/app-features-twenty.html` (one file, no network, Greek and English,
invented brand). Filled dot: works in the browser. Dashed dot: labelled preview of something that needs native code.

Values without a link are our own recommendation, not a platform rule. Button timing follows `emil-design-eng`: press
`scale(.97)` over 160 ms, `cubic-bezier(.23,1,.32,1)`.

## What works where

| # | Feature | Web page | Installed web app | Native only |
|---|---|---|---|---|
| 912 | Haptics | Chrome on Android; not Safari | same | system patterns, iPhone |
| 913 | Sign in with Apple | yes, Apple's JS | yes | system sheet with Face ID |
| 914 | Swipe to delete | yes | yes | |
| 915 | Share button | yes, with a copy fallback | yes; can also receive shares on Chromium | |
| 916 | Offline banner | yes | yes | |
| 917 | Retry button | yes | yes | |
| 918 | Recent searches | yes | yes | |
| 919 | Deep links | yes, URLs | yes | https link that opens the store app |
| 920 | Home-screen widget | no | only the Windows 11 Widgets Board | iPhone, Android |
| 921 | Icon shortcuts | no | Chromium, Safari on Mac; not iPhone | iPhone |
| 922 | Text size | yes, rem | yes | Dynamic Type |
| 923 | Delete account | yes | yes | store rule applies |
| 924 | Export data | yes | yes | |
| 925 | Help chat | yes | yes | |
| 926 | Version number | yes | yes | |
| 927 | Languages | yes | yes | per-app choice in system settings |
| 928 | Alerts by type | settings yes; push needs permission | iPhone push only here | channels, interruption levels |
| 929 | "Next" key | yes | yes | |
| 930 | iPhone search | no route found | no route found | Core Spotlight |
| 931 | Share to Stories | picture through the share sheet | same | opens the Stories composer |

**Order of work for a first release:** 923 and 913 when a store rule applies, then 916, 917, 919, 922, 929, 926. After
that 914, 915, 918, 924, 927, 928, 925. Leave 912, 920, 921, 930 and 931 for last: they reward people who already stay.

### 912. Haptics
What the person gets: a short tick that confirms an action without looking.
Use: a step in a picker, a swipe passing its delete point, saved, failed. Not: every tap, scrolling, or as the only signal.
Pattern: three meanings and no more. Tick 10 ms; success 12, pause 60, 24 ms; error 36, pause 50, 36 ms. One switch in
settings, on by default. It fires together with the visible change. States: on, off, not supported (same screen, no error).
Web: `navigator.vibrate(10)` after a real tap, behind `'vibrate' in navigator`. Chrome on Android 32 and later; no Safari
at all; desktop Firefox removed it in 129; Firefox on Android returns `true` and does nothing [BCD]. So a `true` result
proves nothing. Since iOS 18 Safari gives a system tick on `<input type="checkbox" switch>`
([WebKit](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/)), only for a real switch.
Native: SwiftUI [`sensoryFeedback`](https://developer.apple.com/documentation/swiftui/view/sensoryfeedback(_:trigger:))
(iOS 17), UIKit [`UIFeedbackGenerator`](https://developer.apple.com/documentation/uikit/uifeedbackgenerator).
Android [`performHapticFeedback`](https://developer.android.com/develop/ui/views/haptics/haptic-feedback) with
`HapticFeedbackConstants.CONFIRM` or `REJECT`: it follows the system setting and needs no permission.
Expo [`expo-haptics`](https://docs.expo.dev/versions/latest/sdk/haptics/).
Rule: Apple asks for system patterns in their documented meaning, and for a way to turn haptics off
([HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)).
Traps: success and error that feel the same; vibrating while the camera or microphone records.
The web cannot: vibrate an iPhone on demand, or choose strength.
Nearest: #128 haptic ring, #228 reaction dock (a tick while sliding).

### 913. Sign in with Apple
What the person gets: an account without a form or password, and the option to hide the email address.
Pattern: at least as large as the other sign-in buttons and visible without scrolling. Minimum 140 × 30 pt, margin at
least 1/10 of the height; 44 pt is Apple's default iOS height. Titles: "Sign in with Apple", "Sign up with Apple",
"Continue with Apple". Logo and title both black or both white
([HIG](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)). Ask for sign-in as late as
you can. States: ready, sheet open, closed by the person (no error message), failed with another way in, linked.
Web: Apple's script draws the button into `<div id="appleid-signin">`; the locale is part of the script address
([Apple](https://developer.apple.com/documentation/signinwithapple/displaying-sign-in-with-apple-buttons-on-the-web)).
Check the returned token on the server.
Native: SwiftUI [`SignInWithAppleButton`](https://developer.apple.com/documentation/authenticationservices/signinwithapplebutton)
(iOS 14). Expo [`expo-apple-authentication`](https://docs.expo.dev/versions/latest/sdk/apple-authentication/) covers iOS
only; Android goes through the web flow.
Store rule: with a third-party or social login for the main account, the app must also offer an equivalent login that
takes only name and email, lets people keep the email private and does not track for ads without consent. Sign in with
Apple is one way to do it; the rule does not name it. Apps with only their own accounts are exempt
([4.8](https://developer.apple.com/app-store/review/guidelines/#login-services)).
Traps:
- Name and email arrive only the first time. Store them at once
  ([Apple](https://developer.apple.com/documentation/signinwithapple/authenticating-users-with-sign-in-with-apple)).
- Mail to a relay address needs your domain registered with SPF
  ([Apple](https://developer.apple.com/documentation/signinwithapple/communicating-using-the-private-email-relay-service)).
- Do not ask for the real address afterwards. Do not draw the Apple logo; use Apple's files.
- Account deletion must revoke the token (#923).
The web cannot: check store compliance for you. The demo is a preview with a "LOGO" box and sends nothing.
Nearest: none in the catalogues; pair with the `signup` skill.

### 914. Swipe to delete
What the person gets: a row cleared in one movement, and a way back.
Pattern, more exact than #164 and #565:
- The gesture starts after 8 px sideways. 10 px down first gives it to scrolling (`touch-action: pan-y`).
- Released past 47 px, the row rests open at 104 px with a Delete button. Past 60 % of the width, or faster than
  0.9 px/ms and past 104 px, it deletes. A tick marks the 60 % point. To the right it resists (15 % of the movement).
- Row slides out, then height and opacity go to 0 in 180 ms. Reduced motion: it is simply gone.
- Undo for 8 s. The time stops while the pointer or focus is on the message. Undo returns the row to its old place.
Without swiping: a three-dot button (44 px or more) opens the same Delete; the Delete key works on a focused row, Esc
closes, Ctrl+Z undoes. This is required: dragging needs a single-pointer alternative, and another swipe does not count
([WCAG 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
After deletion focus goes to the next row. The hidden button is `visibility:hidden`, so Tab skips it.
Native: SwiftUI [`swipeActions`](https://developer.apple.com/documentation/swiftui/view/swipeactions(edge:allowsfullswipe:content:))
(iOS 15; set `allowsFullSwipe: false` when there is no undo). React Native
[`ReanimatedSwipeable`](https://docs.swmansion.com/react-native-gesture-handler/docs/components/reanimated_swipeable).
Traps: the click that follows a drag opens the row (cancel one click); full swipe with no undo; two rows open at once.
Nearest: #164, #565, #31 undo.

### 915. Share button
What the person gets: the share sheet they know, with their own contacts and apps.
Pattern: one button with icon and word, on the thing itself. Send title, one line of text and the exact link (#919).
States: sheet open; closed (stay silent); copied ("Link copied"); nothing worked (show the link as text to select).
Web: `navigator.share({title, text, url})` straight from the tap, over https. Check `navigator.canShare(data)` first.
Safari 12.1, iOS 12.2, Chrome on Android 61, Edge 93, Chrome desktop 128, Firefox on Android 79;
desktop Firefox only behind a preference [BCD]. Test the function, not the browser name. `AbortError` means the person closed the sheet: not an error
([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/share)). Otherwise copy with
`navigator.clipboard.writeText`. To receive shares, an installed app declares `share_target`: Chromium only [BCD].
Native: SwiftUI [`ShareLink`](https://developer.apple.com/documentation/swiftui/sharelink) (iOS 16), UIKit
`UIActivityViewController`, Android [`ACTION_SEND` with the Sharesheet](https://developer.android.com/training/sharing/send),
React Native [`Share`](https://reactnative.dev/docs/share), Expo [`expo-sharing`](https://docs.expo.dev/versions/latest/sdk/sharing/).
Traps: waiting for a server before calling `share()` loses the tap permission; a row of brand buttons in place of the
sheet; a link to the home page; private data in the link.
The web cannot: know which app was chosen, or put your own actions into the sheet.
Nearest: #239 share bloom.

### 916. Offline banner
What the person gets: they know the connection is gone, what still works and that their work is safe.
Pattern: one line at the top of the app, in the layout so it covers nothing, with no close button. "You are offline. 2 changes
wait on this phone." On return a green line for 3 s: "Back online. 2 changes sent." `role="status"`. Never a modal.
Web: the `offline` and `online` events, plus failed requests. `navigator.onLine === true` can mean only a local network
without internet ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/onLine)): treat `false` as sure and
`true` as a guess. A service worker serves the shell and last data; changes wait in IndexedDB and go when the app is
open again. Background Sync exists only in Chromium [BCD].
Native: [`NWPathMonitor`](https://developer.apple.com/documentation/network/nwpathmonitor) (iOS 12); React Native
[NetInfo](https://github.com/react-native-netinfo/react-native-netinfo) (`isConnected` and `isInternetReachable` differ).
Traps: "saved" when it is saved only on the phone; sending twice (give each change an id); no waiting count; flicker on
a weak signal (wait about 1 s before showing).
The web cannot: promise to send after the page is closed, outside Chromium.
Nearest: #896 reconnecting with a countdown (one live connection; this one is about waiting work), #645 save status.

### 917. Retry button
What the person gets: one press repeats only what failed. Nothing typed or loaded is lost.
Pattern: the error sits where the content would be. It says what failed, what is still valid ("You see the temperature
from 13:23") and has one button, "Try again". States: failed; "Trying…" with `aria-busy`, a second press ignored; worked
(the card goes, focus moves to a nearby control); failed twice (adds how often, and when to try later).
Web: retry reads by yourself first, two or three times with growing random waits (about 1, 2, 4 s), then show the button.
Obey `Retry-After`. For orders and payments send the same idempotency key again. When the connection returns, repeat the
failed read automatically.
Native: SwiftUI [`ContentUnavailableView`](https://developer.apple.com/documentation/swiftui/contentunavailableview)
(iOS 17) with a button for an empty screen.
Traps: reloading the whole page; blanking old data; a retry button on an error that retry cannot fix (no permission,
wrong input); error codes as the text; automatic retry of a payment.
Nearest: #896, the error states in `references/design-terms/loading-states.md`.

### 918. Recent searches
What the person gets: the last searches one tap away, before typing.
Pattern: shown when the field is empty. Five at most, newest first. A search is saved when it is submitted or a result is
opened, never per letter. The same words in another case or without accents are one entry. Each row has its own remove
button (44 px), and there is "Clear all". States: none yet (say where they are kept), list, results, no results.
Web: `<form role="search">`, `enterkeyhint="search"`, an array in `localStorage` in `try/catch`. Fold Greek with
`normalize('NFD')`, remove diacritics, ς → σ. After removing, focus goes to the next remove button.
Native: SwiftUI `searchSuggestions(_:)`, named in Apple's [searching page](https://developer.apple.com/design/human-interface-guidelines/searching).
Rule: the same page asks you to think about privacy and to give a way to clear the history.
Traps: health, legal or adult searches on a shared screen (offer "do not save"); kept after sign-out; missing from
#923 and #924; printing the query without escaping it.
Nearest: #240 live search.

### 919. Deep links
What the person gets: a link, alert or widget opens the exact thing, not the start screen.
Pattern: every screen worth sending has a permanent address. States: opens; not signed in (sign in, then continue to
the target); gone or not yours ("This swim is not here any more" and one way on); app missing (the same web page opens).
Back goes to the logical parent.
Web: real paths, or `#/swim/s3` for a single file. On change: set the title, move focus to the `h1`, scroll to the top.
Native: iOS universal links use `apple-app-site-association` and the Associated Domains entitlement
([Apple](https://developer.apple.com/documentation/xcode/supporting-associated-domains)); SwiftUI
[`onOpenURL`](https://developer.apple.com/documentation/swiftui/view/onopenurl(perform:)). Android
[App Links](https://developer.android.com/training/app-links) are verified https links, Android 6 and later with Google
services. Expo: [linking overview](https://docs.expo.dev/linking/overview/).
Traps:
- Apple's CDN fetches the association file within 24 hours and devices look again about once a week, so a corrected
  file is not live at once (same Apple page).
- Links are untrusted input: check every parameter, and never let one delete or pay
  ([Apple](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app)). `#/you/delete`
  may open the page; it must not delete.
- Own schemes (`myapp://`) fail when the app is missing. Use https.
The web cannot: force the installed store app to open from any page.
Nearest: none.

### 920. Home-screen widget
What the person gets: the one number they open the app for, without opening it.
Pattern: small = one fact, one place, "as of 09:40". Medium = one small chart and one line. Text 11 pt or more, margin
16 pt for most widgets ([HIG](https://developer.apple.com/design/human-interface-guidelines/widgets)). A tap opens that thing
(#919). States: gallery preview, placeholder, data, old data with its time, signed out, empty.
Native: [WidgetKit](https://developer.apple.com/documentation/widgetkit) (iOS 14) with a
[`TimelineProvider`](https://developer.apple.com/documentation/widgetkit/timelineprovider) and
[`widgetURL`](https://developer.apple.com/documentation/swiftui/view/widgeturl(_:)). Buttons and toggles inside run an app
intent, `Button(intent:)`, iOS 17
([Apple](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities)).
Android [Jetpack Glance](https://developer.android.com/develop/ui/compose/glance).
Expo [`expo-widgets`](https://docs.expo.dev/versions/latest/sdk/widgets/): iOS and opt-in Android; not in Expo Go.
Traps: a widget that is often seen typically gets 40 to 70 refreshes a day, with entries at least about 5 minutes apart
([Apple](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date)), so nothing live: use a Live
Activity for that. A copy of the app icon; private data on the Lock Screen.
The web cannot: put a widget on an iPhone or Android home screen; we found no such API. Installed web apps can have one
in the Windows 11 Widgets Board
([Microsoft](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/widgets)).
Nearest: none. The demo shows a labelled preview.

### 921. App icon shortcuts
What the person gets: hold the icon and go straight to a task.
Pattern: up to four, most useful first, each a verb and an object ("Log a swim"), one single-colour icon each, no emoji and
no app name ([HIG](https://developer.apple.com/design/human-interface-guidelines/home-screen-quick-actions)). They change only
in ways people expect. Each one is a deep link.
Web: installed web apps list them in the manifest:
`"shortcuts": [{"name": "Log a swim", "url": "/add", "icons": [{"src": "add.png", "sizes": "192x192"}]}]`
([MDN](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/shortcuts)). Chrome on Android 84, Chrome and
Edge desktop 96, Safari on Mac 17.4; **not** Safari on iPhone, not Firefox [BCD].
Native: iOS static ones in `Info.plist` under `UIApplicationShortcutItems`, dynamic ones as
[`UIApplicationShortcutItem`](https://developer.apple.com/documentation/uikit/add-home-screen-quick-actions). Android
[static, dynamic and pinned shortcuts](https://developer.android.com/develop/ui/views/launch/shortcuts); most launchers show
up to four. For Siri and the Shortcuts app:
[`AppShortcutsProvider`](https://developer.apple.com/documentation/appintents/appshortcutsprovider) (iOS 16), a different thing.
Expo has no official module page (404 today); `expo-quick-actions` on npm is a separate package.
Traps: a feature that exists only here (nobody sees the menu); a shortcut to something deleted.
The web cannot: add them on an iPhone. The demo previews them: 500 ms hold, right-click, or a visible button.
Nearest: none.

### 922. Text size
What the person gets: text they can read, chosen once.
Pattern: follow the system first. An own control is an extra: six steps, 87.5, 100, 115, 130, 160 and 200 %, live sample,
"Back to 100%". Rows grow, values move under labels, nothing is cut. Titles may grow less than body text (the demo limits
them by the width of the phone). Tab labels stop at 13 px in the demo; browser zoom still enlarges them.
Web: every font size in `rem`, one number on the root: `html{font-size:calc(100% * var(--ts))}`. Never `px` on the root.
Browser zoom stays enabled. Inputs at least 16 px. Text must reach 200 % without loss
([WCAG 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)). `<meta name="text-scale" content="scale">`
makes the root follow the system size: Chrome and Edge 146, not Safari or Firefox [BCD], experimental
([MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/text-scale)). It multiplies with your own
control, so test both at their maximum. On iPhone `font: -apple-system-body` follows Dynamic Type
([WebKit](https://webkit.org/blog/3709/using-the-system-font-in-web-content/)).
Native: SwiftUI text styles, [`DynamicTypeSize`](https://developer.apple.com/documentation/swiftui/dynamictypesize),
[`ScaledMetric`](https://developer.apple.com/documentation/swiftui/scaledmetric); UIKit
[`UIFontMetrics`](https://developer.apple.com/documentation/uikit/uifontmetrics). iOS default 17 pt, minimum 11 pt
([HIG](https://developer.apple.com/design/human-interface-guidelines/typography)). Android: `sp` units; since Android 14 up to
200 %, with large text growing less ([Android](https://developer.android.com/about/versions/14/features#non-linear-font-scaling)).
React Native: leave `allowFontScaling` on.
Rule: Apple advises against repeating system settings inside the app
([HIG](https://developer.apple.com/design/human-interface-guidelines/settings)): in a native app support Dynamic Type and add no slider.
Traps: fixed row heights; `overflow:hidden` on text; testing only in English (Greek words are longer).
Nearest: #8 tabular numbers for values beside labels; `references/design-terms/typography-library.md`.

### 923. Delete account
What the person gets: they can leave, know what is removed and what stays, and have time to change their mind.
Pattern, one page and no maze: You → Delete account.
1. What is deleted, with real numbers. What is kept, and why.
2. "Download my data first" (#924).
3. When: in 14 days (default) or right now. Always both.
4. Type DELETE / ΔΙΑΓΡΑΦΗ. Accept any case and missing accents. The button reacts when pressed too early and says what is
   missing.
5. The date, and "Keep my account" on the main screens until then. A message when it is done.
Store rules:
- Apple: an app with account creation must let people start deletion **inside the app**. Deactivation alone is not enough.
  Confirmation steps are fine, needless difficulty is not. Outside highly regulated fields no phone call, email or support chat
  may be required. A later date is allowed only with immediate deletion beside it. Tell people how store billing continues.
  Revoke Sign in with Apple tokens
  ([5.1.1(v)](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion),
  [HIG](https://developer.apple.com/design/human-interface-guidelines/managing-accounts),
  [token revocation](https://developer.apple.com/documentation/signinwithapplerestapi/revoke-tokens)).
- Google Play: a path in the app **and** a web link that works without reinstalling the app, declared in the Data safety form
  ([Play](https://support.google.com/googleplay/android-developer/answer/13327111)).
- EU: right to erasure ([GDPR 17](https://gdpr-info.eu/art-17-gdpr/)); answer within one month, two more when complex
  ([GDPR 12](https://gdpr-info.eu/art-12-gdpr/)). This is a summary, not legal advice.
Web: sign in again shortly before, mark on the server with a date, end other sessions, delete by a job, clear local
storage, caches and push subscriptions.
Traps: guilt texts and hidden links; deleting the row but not files, search index and backups; a link that deletes (#919).
The web cannot: cancel a store subscription. Send people to the store's page.
Nearest: #46 separate destructive actions (typed confirmation), #31 undo, #235 hold to delete.

### 924. Export data
What the person gets: a file with everything, which another program can read.
Pattern: "Download my data", the format in one line. Small: at once. Large: "We are preparing it", a message when ready, a
link that expires. States: ready, preparing, ready to download, expired, failed (#917).
Web: `new Blob([JSON.stringify(data, null, 2)], {type:'application/json'})`, an object URL, `<a download>`, then revoke
the URL. Name: `voutia-export-2026-12-22.json`. Put in `format`, `version`, `exported_at`, units in the field names, ISO
dates. Add CSV when people will open it in a spreadsheet.
Rule: personal data the person provided, in a structured, commonly used, machine-readable format, when the processing rests on
consent or contract and is automated ([GDPR 20](https://gdpr-info.eu/art-20-gdpr/)). A PDF alone does not meet that.
Native: write the file, then open the share sheet (#915).
Traps: forgetting photos, searches and settings; other people's data in the file; passwords or tokens; a permanent
public link; CSV cells that start with `=`, `+`, `-` or `@` (spreadsheets may run them).
Nearest: #231 live download.

### 925. Help chat
What the person gets: an answer without leaving the app, and a person when needed.
Pattern: the first line says who answers: ready answers, AI or a person, and when people are there. Three or four topics
as buttons, then a text field. Each answer links to the exact screen. "Talk to a person" is always visible. States:
empty, looking, answer, no answer, outside hours, not sent (keep the text). Never over the main action on a phone.
Web: `role="log"` with `aria-live="polite"`, a labelled field, `enterkeyhint="send"`. Escape messages. Ask before adding
version and device (#926).
Rules: in the EU, a provider's AI chat must tell people that it is AI, at the latest at the first interaction and unless it is
obvious ([AI Act 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)); law firms report it in force since
2 August 2026 ([Goodwin](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force); seen in search results only, the page blocked our fetch).
Chat must not be the only way to delete an account (#923).
Native: the same screen; no system component is needed.
Traps: a human name and photo on a bot; an outside chat script on every page (weight, cookies, consent); fake typing delays;
no way out of the bot.
Nearest: none in the catalogues.

### 926. Version number
What the person gets: support can help at once, because the version is easy to send.
Pattern: last row of settings: "Version 3.2.0 (418)". One press copies app, version, build, language, text size, screen and
browser, and the row says "Copied" (also announced). If copying fails, show the text to select. States: current, update
ready ("Restart to update"), too old to work (say so clearly).
Web: write version and build in at build time. A web app may keep an old service worker: show the version that is
**running**, not the newest on the server.
Native: iOS [`CFBundleShortVersionString`](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleshortversionstring)
(three numbers with dots) with `CFBundleVersion` for the build. Expo
[`nativeApplicationVersion` and `nativeBuildVersion`](https://docs.expo.dev/versions/latest/sdk/application/).
Traps: a number typed by hand; an unlabelled hidden gesture; user id or token in the copied text without saying so.
Nearest: #234 liquid copy, #52 icon change after a copy.

### 927. Languages
What the person gets: the app in their language, at once, on the same screen.
Pattern: each language in its own name ("Ελληνικά", "English"), no flags. Start with the device language. Changing keeps
the screen, the text typed and the scroll position.
Web: first of `navigator.languages`, then the saved choice. Set `<html lang>` and `lang` on each option. Dates and
numbers with `Intl` ("1,2 χλμ." and "1.2 km"). Read "1,4" and "1.4" alike. Public pages need one URL per language with
`hreflang`; an app behind sign-in does not.
Native: Android per-app languages: `LocaleConfig` and `AppCompatDelegate.setApplicationLocales`, in system settings from Android 13
([Android](https://developer.android.com/guide/topics/resources/app-languages)). On iOS send people to the app's page with
[`openSettingsURLString`](https://developer.apple.com/documentation/uikit/uiapplication/opensettingsurlstring); the
language row there was not confirmed in an Apple page today. Expo
[`expo-localization`](https://docs.expo.dev/versions/latest/sdk/localization/) with `supportedLocales`.
Traps: sentences built from pieces; "1 αλλαγές" (use plural rules); capitals with accents in Greek; push, email and
error texts left in English; room for the longer language.
Nearest: Greek type in `references/design-terms/typography-library.md`.

### 928. Alerts by type
What the person gets: the warnings they want, without the ones they do not.
Pattern: one row per type: name, when it comes, switch. "Pause all" on top keeps the choices below. Marketing is
separate and off. "Test" shows a real example, or says why nothing came. When the system blocks alerts, say so on top
with a button to system settings. Ask for permission after the person turns on a type, never at the first start.
Web: keep the types on the server and filter **before** sending. Push on iPhone works only for a web app on the Home Screen,
from iOS 16.4, and permission must follow a tap ([WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)).
An icon badge (`setAppBadge`) works there and on desktop Chromium, not in Chrome on Android [BCD].
Native: Android needs one [channel](https://developer.android.com/develop/ui/views/notifications/channels) per type (8.0 and
later); its behaviour cannot be changed in code once created. iOS: choose an interruption level, passive,
active, time sensitive or critical, and
[`providesAppNotificationSettings`](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/providesappnotificationsettings)
adds a button to your own page. Open system settings with
[`openNotificationSettingsURLString`](https://developer.apple.com/documentation/uikit/uiapplication/opennotificationsettingsurlstring) (iOS 16).
Store rule: marketing push needs explicit consent in the app and a way out in the app; the app must work without push
([4.5.4](https://developer.apple.com/app-store/review/guidelines/#apple-sites-and-services)). Never mark marketing as time sensitive
([HIG](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)).
Traps: one switch for everything; private text on the Lock Screen; a type nobody can explain.
Nearest: none.

### 929. "Next" key
What the person gets: a form filled without leaving the keyboard.
Pattern: "Next" on each field but the last, "Done" or "Send" on the last. Enter checks the field: right, go on; wrong,
stay and say what to write. The last one saves. A visible button does the same.
Web: `enterkeyhint="next"`, `done`, `search`, `send`, `go`, `previous` or `enter`
([MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint)); Chrome 77, Safari 13.1, iOS 13.4,
Firefox 94 [BCD]. **It changes only the label.** Moving is your code: on Enter, `preventDefault()` and `focus()` the next field,
but not while `event.isComposing`. Add `inputmode` and `autocomplete`. Keep the save button in a real `<form>`.
Native: SwiftUI [`submitLabel(.next)`](https://developer.apple.com/documentation/swiftui/view/submitlabel(_:)) with
[`FocusState`](https://developer.apple.com/documentation/swiftui/focusstate) (iOS 15). UIKit `returnKeyType` with
`textFieldShouldReturn`. Compose [`ImeAction.Next`](https://developer.android.com/develop/ui/compose/text/user-input).
React Native [`enterKeyHint` and `submitBehavior`](https://reactnative.dev/docs/textinput).
Traps: iPhone number pads may show no return key (not checked today; test it), so keep the visible button; Enter in a
multi-line field must make a new line; jumping by itself after the last digit.
The web cannot: choose the word on the key; the system translates it.
Nearest: #226 code input.

### 930. iPhone search (Spotlight)
What the person gets: they type "pier" on the home screen and open that swim directly.
Pattern: index things people name and look for: titles, places, contacts, orders. Result: name, one line, picture. It opens the
item (#919). One switch, "Show in iPhone search", for private content.
Native: [Core Spotlight](https://developer.apple.com/documentation/corespotlight/adding-your-app-s-content-to-spotlight-indexes):
`CSSearchableItem` with a `CSSearchableItemAttributeSet` (title, description, thumbnail) in a **named** `CSSearchableIndex`.
From iOS 18 an app entity that adopts [`IndexedEntity`](https://developer.apple.com/documentation/appintents/indexedentity)
is indexed directly and also serves Siri; it needs an `OpenIntent` so that a tap opens the item
([Apple](https://developer.apple.com/documentation/appintents/making-app-entities-available-in-spotlight)). Android's
[AppSearch](https://developer.android.com/develop/ui/views/search/appsearch) is an on-device index for search inside apps; we did
not confirm that a launcher shows it.
Traps: items expire by themselves, so set `expirationDate` for long-lived ones; remove an item from the index when it is
deleted, on sign-out and in #923; sensitive items need a protected index (`protectionClass`).
The web cannot: we found no API that puts a web app's content into Spotlight. The demo is a labelled preview.
Nearest: #240 live search (inside the app).

### 931. Share to Stories
What the person gets: a finished picture of their result, ready to post.
Pattern: preview first, then "Share the picture" and "Save the picture". Card 1080 × 1920 (9:16), one number, one place,
small brand mark. Our margins: nothing important in the top 250 px and bottom 340 px, where Instagram puts its own
controls; Meta's page gives no number. Hide exact locations and other people's names by default.
Web: draw on a `<canvas>`, `toBlob()`, `new File(…)`, `canShare({files:[file]})`, `share({files:[file]})`. In the sheet the person
picks Instagram, if it is offered. Otherwise download the PNG. Make the file before the tap when it is slow (#915).
Native, all from [Meta](https://developers.facebook.com/documentation/instagram-platform/sharing-to-stories):
- iOS: put the picture on the pasteboard under `com.instagram.sharedSticker.backgroundImage` (or `.stickerImage`), expiry
  5 minutes, then open `instagram-stories://share?source_application=APP_ID`. Add `instagram-stories` to
  `LSApplicationQueriesSchemes`.
- Android: intent `com.instagram.share.ADD_TO_STORY` with a content URI, read permission and `source_application`.
- A Facebook App ID has been required since January 2023. Background JPG or PNG, at least 720 × 1280; video up to 1080p and 20 s.
Traps: Instagram not installed (check, then use the share sheet); a link printed in the picture cannot be tapped; fonts
not loaded when the canvas is drawn.
The web cannot: open the Stories composer with the picture already in it, through any route Meta documents.
Nearest: #239, #911 badge unlock (what to share).

## Shared rules in the demo

- One state object; `localStorage` in `try/catch`; every user text escaped before it goes into HTML.
- Screens change through the address. Focus goes to the new `h1`; small updates keep focus where it was.
- Reduced motion: no slide, collapse or spin; the result is there at once. Nothing loops except the refresh icon while waiting.
- Phone: 44 px targets, `touch-action: pan-y` on rows, safe-area padding, one column.
- "Test controls" beside the phone cut the connection, fail one request and move time by 14 days. Leave them out of a product.

## What was run (2026-12-22)

Chromium through Python Playwright with `--use-angle=d3d11 --enable-gpu`.

**`t.py`, 85 checks: 85 pass, 0 fail.** 1280 × 900 with mouse and keyboard; 390 × 844 and 320 × 640 with touch;
reduced motion.
- Controls without the action: a press without a drag deletes nothing; no banner while online; refresh without a failure
  shows no error; an alert type that is off does not arrive; haptics off makes no call; no menu before the hold.
- Real finger-style touch events: a long swipe deletes, a vertical drag scrolls and deletes nothing.
- 15 screens in Greek at 100 % and 200 % text, at 390 and 320 px: no sideways overflow, no cut text, every target 44 px or
  larger.
- The exported JSON was opened and compared; the story PNG is 1080 × 1920. No console errors and no network requests.

**`c.py`:** computed text contrast at least 4.5:1 on 14 screens in English (gradients were estimated by one colour, disabled controls left out). No
overflow at 1280 and 1000 px.

**UNTESTED:** Safari, Firefox and real phones; felt vibration (only the call was checked, with a stand-in); the real
share sheet and real clipboard (stand-ins); the enter-key label on a real keyboard; screen readers; the file share of #931;
all native code named above, which was read in the documentation and not built.
