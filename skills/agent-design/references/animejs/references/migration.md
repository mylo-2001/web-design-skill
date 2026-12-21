# anime.js: names that changed (v3 → v4 → v5.1)

Full table. SKILL.md keeps the rows agents get wrong most often.
Sources [docs]: https://github.com/juliangarnier/anime/wiki/Migrating-from-v3-to-v4 and the v5.0.0 / v5.1.0 notes at
https://github.com/juliangarnier/anime/releases. Rows marked [code] were checked in the 5.1.0 package.

| Old (v3, or v4 where marked) | Now (5.1) |
|---|---|
| `anime({ targets: '.a', ... })` | `animate('.a', { ... })` |
| `anime.timeline({ easing, duration })` | `createTimeline({ defaults: { ease, duration } })` |
| `tl.add({ targets, ... }, offset)` | `tl.add(targets, { ... }, position)` |
| `easing: 'easeOutQuad'` | `ease: 'outQuad'` |
| `easing: 'spring(1, 80, 10, 0)'`; v4 `createSpring()` | `ease: spring({ mass: 1, stiffness: 80, damping: 10 })` |
| `direction: 'alternate'` / `'reverse'` | `alternate: true` / `reversed: true` |
| `endDelay` | `loopDelay` (not identical: no delay after the last loop) |
| `loop: 3` = 3 plays | `loop: 3` = 3 repeats, 4 plays |
| `{ value: 1, duration }` | `{ to: 1, duration }` |
| `begin`, `update`, `complete`, `change` | `onBegin`, `onUpdate`, `onComplete`, `onRender` |
| `loopBegin`, `loopComplete` | `onLoop` |
| `anim.finished.then()` | `anim.then()` or `await anim` |
| `anime.stagger`, `anime.set/get/remove/random` | `stagger`, `utils.set/get/remove/random` |
| `round: 100` | `modifier: utils.round(2)` |
| `anime.path(el)` → `x, y, angle` | `createMotionPath(el)` → `translateX, translateY, rotate` |
| `anime.setDashoffset` | `createDrawable(el)` + `draw: '0 1'` |
| `anime.suspendWhenDocumentHidden` | `engine.pauseOnDocumentHidden` |
| older `text.split()` | `splitText()` (text.split logs a deprecation warning) [code] |
| v4: set `anim.duration` | read-only in 5.x; use `anim.stretch(ms)` |
| `utils.get()` colour values | always `rgba()` strings since 5.0 |

Sources: the v3 to v4 migration wiki and the v5.0.0 / v5.1.0 release notes [docs].
## Behaviour changes in 5.0 and 5.1 worth knowing [docs]
- `duration` and `iterationDuration` are read-only on timers, animations, timelines, `waapi.animate()` results and
  springs. Use `stretch(ms)`.
- `engine.pause()` also pauses draggables and scroll-synced animations.
- Individual transform properties (`x`, `rotate`) override `transform` in the same animation, whatever the order.
- A numeric `onScroll({ sync })` smooths differently than in 4.5: near 1 it follows tighter, near 0 slower.
- `muted: true` keeps timing but skips value writes and callbacks; a target property named `muted` can no longer
  be animated.
- 5.1: booleans stay booleans on JS objects, three.js targets and DOM properties, and flip at the tween midpoint.
  CSS properties and variables still get 1 or 0.
- `.then()` resolves with the callback's return value and waits for returned promises.

Also in the 5.1 package [code]: `scrambleText()`, `fromTo` tween values, `createAnimatable()`, `utils.parseColor()`,
and a three.js adapter at `animejs/adapters/three`.


