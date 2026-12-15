# Harvesting a gallery

How to collect effects, patterns or section designs from an inspiration gallery or a studio site, when the visible
page is thin (a JS listing that renders a handful of cards, a "load more" that a plain fetch cannot trigger) or the
code is behind a paid plan. Nothing here logs in or gets past a paywall: everything read is public.

## Order: the site's own machine-readable layer first

1. **`llms.txt`.** Many sites publish one, and it often points to Markdown copies of every page
   (`/vault.md`, `/vault/<slug>.md`). Those copies carry titles, descriptions and tags in plain text.
2. **Sitemaps.** `robots.txt` → `sitemap-index.xml` → the per-type sitemaps. A `video-sitemap.xml` can list every
   clip with its title and description (one gallery listed 3,451 this way, while its listing page showed 8).
3. **Embedded JSON.** Category and listing pages often embed their data as a JSON payload (framework hydration
   data, `<script type="application/json">`, `__NEXT_DATA__`). Tags and categories are usually there.
4. **Raw source, for motion.** A summarising fetch (any tool that converts HTML to Markdown) drops classes, CSS and
   scripts, and reports "no interaction visible" for sites that are full of it. Fetch the raw HTML with `curl`,
   then the linked stylesheet and the custom-code script files (Webflow and Astro sites often load a separate
   bundle holding the GSAP timeline). Save them to a scratch folder and `grep` for `position: sticky`, `clip-path`,
   `rotate(`, `stroke-dashoffset`, `ScrollTrigger`, delays and durations. That keeps the context small and gives
   exact, verifiable values.
5. **Frames, for what code does not show.** Make an 8-frame contact sheet from the public preview video:
   `ffmpeg -i clip.mp4 -vf "fps=8/DURATION,scale=320:-1,tile=4x2" -frames:v 1 sheet.png`, with DURATION
   replaced by the clip length in seconds (`ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4`).

## Record what was seen, not what was guessed

- Mark each entry **SEEN** (read in code or visible in frames) or **INFERRED** (from a title, tag or category name).
  A build note written without reading code is inference and says so.
- Take timings and easing from `emil-design-eng`, never from the clips: a preview video's speed is not the site's.
- A name that cannot be resolved (the domain redirects elsewhere, the page has no such section) is reported as
  unverified, never described from imagination.
- Then hand the result to the skill that stores it (`design-terms` catalogues, `motion-effects-catalog`), which
  checks for duplicates before anything is added.
