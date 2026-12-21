# Effects catalogue XXIII (#859–#878): menus, states, image sections, and where the tools are

From the user's long list: ten transitions, twenty micro-interactions, twenty menu animations, seven button
states, seven image sections, one page entry, twenty tools, about thirty websites and thirteen GitHub projects.
**Code, drawings and wording here are ours**, no library. Only public pages were looked at; nothing was copied.

Most of the list was here already, so it is not built again: bottom sheet spring, floating label (#802), accordion,
badge pop, scroll reveal stagger, OTP auto-advance, underline sweep, bell ring, liquid tabs, dynamic island, velocity
slider, voice record, reaction picker, toast stack, pull to refresh, drag to reorder, undo countdown, slide to confirm
(#115), typing bubble, tilt card, long-press menu, streak flame, command palette, swipe to delete, hamburger to X,
bubble tab bar, collapsible sidebar rail (#84), radial menu, breadcrumb expand, bottom sheet menu, 3D flip menu,
hide-on-scroll bar, dock magnify, worm pagination, animated tab icons (#417), side rail marker and swipe between tabs
(catalogue VI). Search this skill for the name.

**Ready code, open and copy:**
- `references/design-terms/demos/menus-and-states-thirteen.html`: #859–#871, light page.
- `references/design-terms/demos/image-sections-seven.html`: #872–#878, dark page, one long scroll.

Run in Chromium at 1440 and 375 px and with reduced motion, and checked for overflow at 320 px: no errors. Each menu,
key, drag and button was tried by a script (83 checks), and each image section was checked at three scroll points on
desktop and phone (45 checks). Other browsers, real phones and screen readers are UNTESTED.

## Which one to choose

| The visitor must… | Take |
|---|---|
| see which items a filter kept without losing track | 859 filter reflow |
| notice cards near the pointer on a dark page | 860 spotlight border |
| keep the menu at hand while reading more of the page | 861 sticky header shrink |
| open a short account or settings menu | 862 cascade dropdown |
| act on one object where it is | 863 context menu |
| go through a deep menu on a small screen | 864 drill-down menu |
| find the rare actions of a row or card | 865 kebab pop |
| switch sections in a short bottom bar | 866 label tab expand |
| browse a few big cards one at a time | 867 chop scroller |
| unlock with a gesture (a toy or a game, not real security) | 868 pattern unlock |
| watch a level fill up | 869 battery charge |
| know at every moment what a button will do | 870 seven button states |
| feel they have entered somewhere | 871 slide in, lean in, colour wave |

| The section should… | Take |
|---|---|
| frame a call to action with photos | 872 floating gallery |
| hand over to a film | 873 zoom reveal |
| open one photo out of a set | 874 exploding grid |
| give one photo full width without a jump | 875 edge to edge |
| show projects in a less usual rhythm | 876 diagonal carousel |
| put photos round a title, then clear it | 877 photo orbit |
| add quiet depth to three photos | 878 image trio |

## Menus, motions and states

**859. Filter reflow**: filter chips; items that leave shrink away, the rest glide to their new places, new ones grow in.
Build: FLIP: measure the visible items, play the exits (scale .6, 160 ms), hide them, measure again, play each kept item
from its old place (380 ms) and grow new ones in (280 ms, 120 ms late); a polite live region says how many are left.
Rule: never animate more than about 30 items; above that, fade the list instead.

**860. Spotlight border**: on dark cards, a soft light follows the pointer along the edges of every card near it, also
across the gaps. Build: one `pointermove` on the group writes `--x`/`--y` into each card in its own coordinates; a
`::before` with a radial gradient is cut to a 1.5 px ring with `mask-composite: exclude`; a fainter glow fills the card.
Rule: on keyboard focus the whole edge lights; on touch nothing is lost.

**861. Sticky header shrink**: after the first few pixels of scroll the header gets shorter, the name smaller and a
shadow shows. Build: a class when `scrollTop > 8`; height 64 → 44 px and font size by transition, 250 ms. Rule: animate
only the header's own size, never the page under it, so nothing jumps.

**862. Cascade dropdown**: menu items drop in one after another and leave faster from the bottom up. Build: each item
`opacity` and `translateY(-8px)` with `transition-delay: n × 35ms`; on close the delay runs backwards at 20 ms.
Arrows, Home, End, Escape and Tab work; focus goes to the first item and back to the button. Rule: six items at most,
so the last one arrives within 200 ms.

**863. Context menu**: right-click, long-press (500 ms) or Shift + F10 opens a menu at the pointer that grows from that
point and flips near the edges. Build: place it, measure it, flip left or up if it would leave the box, set
`transform-origin` to the corner at the pointer, scale .94 → 1 in 160 ms. Rule: Delete apart, in red; every action is
also somewhere visible for people who never right-click.

**864. Drill-down menu**: an item with more inside slides the next level in from the right; Back slides it out. Build:
one panel per level; the new one from `translateX(100%)`, the old one to `-30%` and hidden, 320 ms; the hidden one is
`inert`; focus moves to the first button of the new level. Rule: the Back row names the level it returns to.

**865. Kebab pop**: the three dots turn on their side and the menu pops out of the button's corner with a spring.
Build: dots `rotate(90deg)`; menu `transform-origin: top right`, scale .4 → 1 with an overshooting curve, 320 ms.
Rule: only for rare actions; the common ones stay visible on the card.

**866. Label tab expand**: only the chosen tab shows its name; the others keep their icon. Build: each tab an icon and
a label with `max-width: 0`; the selected one gets `max-width: 90px` and a pill, 350 ms; tabs pattern with arrows and
roving `tabindex`. Rule: every icon still has its name for screen readers and in a tooltip.

**867. Chop scroller**: cards move one whole card at a time and always stop centred; the edges fade. (The name in the
list was not explained; this is our reading of it.) Build: `scroll-snap-type: x mandatory` with `scroll-snap-align:
center`; buttons scroll to the next card; an IntersectionObserver marks the centred one (others scale .9 and fade);
"n / total" in a live region. Rule: arrows work when the row has focus.

**868. Pattern unlock**: drag across a 3 × 3 grid of dots; right turns green, wrong shakes and clears. Build: dots are
buttons (Tab and Enter build the pattern too); a polyline follows the pointer; a dot joins when the pointer comes within
24 px; `touch-action: none`. Rule: as a game or a playful gate only, never as a real lock.

**869. Battery charge**: the level rises steadily while charging and turns red under 20 %, amber under 50 %; the bolt
breathes. Build: fill width `--l %`, one step every 70 ms; a label with the level and "charging". Rule: show the number
in words as well as the colour.

**870. Seven button states**: default, hover, pressed, focus, loading, disabled, success, shown still side by side,
then one live button that goes through them. Build: one class per state for the still row; the live button uses
`aria-disabled` (so it can be focused and its reason read), the reason under it, `aria-busy` while loading, and a tick
for 1.6 s. Rule: a disabled button always says why; pressed is `scale(.96)`; focus is a visible ring, never removed.

**871. Slide in, lean in, colour wave**: slide the handle to the end and the whole page leans in a little while a wave
of colour grows from the handle and takes you inside. Build: the handle is `role="slider"` (arrows, End, Enter); at the
end `html` gets a class that gives `body` `perspective(1400px) rotateX(2.4deg) scale(.975)` for 260 ms, then a fixed
layer grows with `clip-path: circle(0 at x y)` → `circle(150% at x y)` in 700 ms; focus moves to its button; Escape or
the button goes back. Rule: with reduced motion no lean and no travel. The React version is in the `liquid-glass`
companion.

## Image sections that move with scroll

All seven use one passive scroll listener and one `requestAnimationFrame` that updates every section. A pinned section
is a tall wrapper (240 to 300 svh) holding a `position: sticky` box of 100 svh; its progress is 0 when it reaches the
top and 1 when its end does. With reduced motion the wrappers lose their height and each section shows its resting
state.

**872. Floating gallery**: photos fly in along circular paths and settle in a ring round the call to action. Build: each
photo's angle runs from its end angle plus about 160° back to the end angle, its radius from 2.2× to 1×; the ring is an
ellipse kept inside the screen width; scale .6 → 1, slight tilt. Rule: on phones the middle text is narrower so no
photo covers it.

**873. Zoom reveal**: a small video grows until it fills the screen. Build: the video box has `clip-path: inset(y% x%
round r)` going to `inset(0 round 0)`; animating the clip, not the size, keeps the video sharp and cheap. Rule: a real
`<video muted loop playsinline>` with a poster; it plays only while on screen.

**874. Exploding grid**: the centre photo grows while the other eight fly outwards, until it takes the screen. Build:
the centre `scale` from 1 to the factor that covers the screen; each other photo `translate` along its direction from
the centre by up to 60 % of the screen and fades. Rule: the centre photo must still read when cropped to the screen.

**875. Edge to edge**: a framed card opens to the full width of the screen as it comes up. Build: not pinned; progress
from the moment its top enters to when it reaches 25 % of the screen; `clip-path: inset(m% round r)` to 0. Rule: the
image is full width from the start, only clipped, so the layout never moves.

**876. Diagonal carousel**: projects travel on a 24° slant instead of side to side. Build: cards on one line,
`translate(cos a × t, −sin a × t)` with `t` from the scroll; a small fixed tilt; cards far from the middle fade. Rule:
on a real site each card is a link with its project name; the order still reads left to right.

**877. Photo orbit**: photos circle the words and leave one by one along the same path. Build: the ring turns with the
scroll (about 290° over the section); each photo shrinks and fades in turn once the ring passes its point. Rule: the
words never move, so they can be read the whole time.

**878. Image trio**: each frame and the photo inside it change scale at slightly different speeds, which gives depth.
Build: not pinned; the frame from `scale(.86)` and a small drop to rest, the photo inside from `scale(1.3)` to 1, each
column at its own rate (×1, ×.82, ×1.12). Rule: small numbers; it should feel like depth, not motion.

## The tools, and when to use each

| Tool | Use it for | In this set |
|---|---|---|
| three.js | 3D on the web, models, shaders | `threejs-*` skills |
| React Three Fiber | three.js in React | `react-three-fiber` |
| GSAP | timelines, scroll scenes, text splits | `gsap-*` skills (official) |
| Motion (motion.dev) | React and JS animation, layout and exit motion | `motion-foundations`, `motion-advanced` |
| Lenis | smooth scroll, one loop with GSAP | `lenis` (official) |
| Lottie | After Effects animations as JSON | `animated-icons`, `reanimate` |
| Rive | interactive vector animation with states | `rive-web` (a .riv file in a web page), `rive` (official) |
| Spline | 3D and 2D scenes made in an editor | `spline` (official; needs the Spline MCP server and sign-in) |
| PixiJS | fast 2D canvas: games, particles, filters | `pixijs`, `pixijs-3d`, `pixijs-sound` (official) |
| WebGL, shaders | backgrounds, distortion, effects | `threejs-shaders`, `web-backgrounds`, `vanta` |
| OGL | small WebGL library for one effect | `ogl`; for one shader where three.js is too big |
| Theatre.js | timeline editor for 3D and DOM | `theatre-js`; for long hand-made sequences |
| Babylon.js | full 3D engine, games, physics | `babylonjs`; for heavy 3D apps |
| p5.js | sketches, generative art | `algorithmic-art`, `vanta` |
| anime.js | light JS animation | `animejs`; where Motion or GSAP is already in the project, keep that one |
| Vanta.js | animated 3D backgrounds | `vanta` |
| React Bits | animated React components | `react-bits` |
| shadcn/ui | accessible React components to own | `shadcn`, `shadcn-ui` |
| Aceternity UI, Magic UI | animated landing components | `aceternity-ui` (own licence, not MIT), `magic-ui` (MIT; has an MCP server) |

Pick one animation library and one scroll engine per project (the `web-design-supermind` rule).

## Component sites with open code

Copy from these only under their licence, and keep the notice: cult-ui (MIT), motion-primitives (MIT), uiverse (MIT),
beui public part (MIT), uiarc free part (MIT), affectui free part (MIT), paper shaders (Apache 2.0), 21st.dev (has its
own MCP server here), React Bits. Paid or unclear, do not copy: horizonx, bencho.dev, the Pro parts of uiarc, affectui
and beui. unicorn.studio and pryzm are effect makers; commercial use needs their paid plans.

## Galleries, for ideas only

styles.refero.design (design systems as DESIGN.md), mobbin and screensdesign (real app screens, most behind a login),
awwwards, cosmos, 60fps.design (iOS motion frame by frame), supahero (heroes), cta.gallery (calls to action),
dark.design, recent.design (godly.website now redirects there), minimal.gallery, transitions.dev, hover.dev and
originkit.dev. Not found on 2026-12-21: indisplay.website, kobra, and an official site for ascii magic.

## GitHub projects

| Project | Licence | Use |
|---|---|---|
| motiondivision/motion | MIT | the Motion library |
| airbnb/lottie-web | MIT | play Lottie files |
| ManimCommunity/manim | MIT | maths explainer videos in Python |
| motion-canvas/motion-canvas | MIT | explainer videos in TypeScript |
| remotion-dev/skills | no licence file | point to it, do not copy; the `remotion` skills here cover Remotion |
| flohoeller/affectui | MIT | React components for AI agents |
| lume/lume | MIT | 3D HTML elements |
| jonobr1/two.js | MIT | 2D drawing for SVG, canvas or WebGL |
| konvajs/konva | MIT | canvas editors and drag-and-drop shapes |
| tweenjs/tween.js and CreateJS/TweenJS | MIT | small tween engines |
| jeremyckahn/shifty | MIT | small tween engine |
| franciscop/ola | MIT | smooth number interpolation |
| mattdesl/gifenc | MIT | fast GIF encoding in the browser |
