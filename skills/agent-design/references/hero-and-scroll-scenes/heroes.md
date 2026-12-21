# Hero reveals

Expanding hero reveal, shrinking hero, minimal hero reveal, bold typography reveal, abstract video hero, animated
logo reveal, circular hero reveal. They share setup with `motion-effects-catalog` (`gsap.matchMedia`, reduced
motion, ScrollTrigger). The rule that governs this file: **the hero's content (headline, value line, CTA) is
readable and clickable at first paint.** The animation decorates arrival and never gates it. A hero that is
blank until JavaScript runs costs LCP and loses impatient visitors.

---

## Expanding hero reveal

**Looks like:** the hero media starts as an inset card inside the page margins and grows to full-bleed as you
scroll, with the headline staying put.
**Use for:** a single strong photo or video of the work. A good opener for a project page.
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.fromTo(".hero__media", { clipPath: "inset(12% 8% 12% 8% round 24px)" },
    { clipPath: "inset(0% 0% 0% 0% round 0px)", ease: "none",
      scrollTrigger: { trigger: ".hero", start: "top top", end: "+=80%", scrub: true, pin: true } });
});
```
**Key values:** start inset 8-15% and radius 16-28px. Scrub over 60-100% of the viewport height.
**Why `clip-path` rather than `width`/`height`:** clip-path does not trigger layout, and the image keeps its
cover crop. **Reduced motion:** show the full-bleed state.

## Shrinking hero

**Looks like:** the reverse. A full-bleed hero shrinks into a rounded card while the next section slides up
over it.
```js
gsap.to(".hero__media", { scale: 0.86, borderRadius: 28, ease: "none",
  scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
```
**Key values:** end scale 0.82-0.9. Pair it with the next section's background rising (z-index above).
**Avoid:** shrinking past 0.8, which reads as a bug rather than a transition. Related:
`signature-web-experiences` "Pull-back reveal" covers the scene-level version.

## Minimal hero reveal

**Looks like:** on load, the headline lines rise out of masks one after another, the subline fades, then the
image unmasks. Quiet and expensive-looking.
Second version: `design-terms` #600 (small logo, short swipe, hero fades in).
```js
const split = SplitText.create(".hero h1", { type: "lines", mask: "lines" });
gsap.timeline({ defaults: { ease: "power3.out" } })
  .from(split.lines, { yPercent: 100, duration: 0.8, stagger: 0.08 })
  .from(".hero__sub, .hero__cta", { autoAlpha: 0, y: 12, duration: 0.5 }, "-=0.4")
  .from(".hero__media", { clipPath: "inset(0 0 100% 0)", duration: 1.0, ease: "power2.inOut" }, "-=0.5");
```
**Key values:** 1.2-1.6 s total. Never above 2 s, because the visitor is waiting.
**No-JS and SEO safety:** the text is in the HTML and visible. Only hide it from JS (add a `js-anim` class on
`<html>` before first paint), so a script failure never leaves a blank hero.

## Bold typography reveal

**Looks like:** oversized display type (viewport-wide) revealed by a mask per line or letter, or scaling and
tightening as you scroll. The type is the hero.
**Recipe A (load):** as in Minimal hero reveal, with `type: "chars"` and `stagger: 0.02-0.03`, from
`yPercent: 110`.
**Recipe B (scroll):** `fontSize` is layout; animate `scale` on a wrapper instead, with `letterSpacing` only on a
small amount of text.
Second version: `design-terms` #601 (the logo fills the loader, then massive type).
```js
gsap.fromTo(".mega", { scale: 1.25, letterSpacing: "0.04em" }, { scale: 1, letterSpacing: "-0.02em", ease: "none",
  scrollTrigger: { trigger: ".mega", start: "top 80%", end: "top 20%", scrub: true } });
```
**Greek text:** words are longer, so test the line breaks at every breakpoint. Use `clamp()` for size and
`text-wrap: balance`. **Accessibility:** a char split needs `aria-label` on the parent (SplitText sets it).

## Abstract video hero

**Looks like:** a muted, slow, abstract loop (material, light, water, a slow-motion build detail) behind the
headline.
Second version: `design-terms` #602 (video on the right, text on plain colour).
```html
<video class="hero__video" autoplay muted loop playsinline preload="metadata"
       poster="hero-poster.avif" aria-hidden="true">
  <source src="hero.av1.mp4" type='video/mp4; codecs="av01.0.05M.08"'>
  <source src="hero.h264.mp4" type="video/mp4">
</video>
<button class="hero__pause" aria-pressed="false">Pause background video</button>
```
**Key values:** 6-12 s seamless loop, 1-2.5 MB, no audio track, 24-30 fps, darkened 30-50% for text.
**Required:** a visible pause control for loops longer than 5 s (WCAG 2.2.2). Reduced motion shows the poster
only (`if (reduce) video.removeAttribute("autoplay"), video.pause()`). On save-data or a slow connection, show
the poster only. **Alternative:** a shader loop (see `web-backgrounds`), which weighs less but costs more CPU.

## Animated logo reveal

**Looks like:** the logo draws itself (strokes), then fills, then the page settles. Used as an intro.
Second version: `design-terms` #599 (letters slide in, then the logo lifts off).
```js
gsap.timeline()
  .from(".logo path", { drawSVG: 0, duration: 1.0, stagger: 0.06, ease: "power2.inOut" })
  .to(".logo path", { fillOpacity: 1, duration: 0.4 }, "-=0.2")
  .to(".intro", { autoAlpha: 0, duration: 0.4, onComplete: () => sessionStorage.setItem("introSeen", "1") });
```
**Rules:** play once per session (`sessionStorage`), keep it within ~1 s (`hero-anatomy.md` part 8), let a click or key skip it, and never
block the page's own loading behind it. Without DrawSVGPlugin, use `stroke-dasharray` equal to
`getTotalLength()`. **Reduced motion:** no intro at all. **Brand fit:** fine for a construction brand if the mark
is drawn like a blueprint line, not bounced.

## Circular hero reveal

**Looks like:** the hero is revealed through a growing circle, from the centre, from the CTA, or from where the
user clicked.
```js
gsap.fromTo(".hero__media", { clipPath: "circle(0% at 50% 55%)" },
  { clipPath: "circle(75% at 50% 55%)", duration: 1.1, ease: "power3.inOut" });
```
**Key values:** an end radius of about 75% covers the corners of any aspect ratio (`hypot(50%, 50%)` ≈ 71%).
For a reveal from a button, read its centre once and set the `at x y` in pixels. Related:
`motion-effects-catalog` "Mask transition" and "Cursor reveal" use the same clip-path mechanics.
