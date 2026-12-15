# Navigable space

Walk-in showroom, drivable world. Real-time 3D in the browser: `threejs-fundamentals` first, then
`threejs-loaders` (GLB/Draco/KTX2), `threejs-materials`, `threejs-lighting`, `threejs-postprocessing`.
Performance budgets: `web-quality-skills:core-web-vitals`.

**These two are different in kind from everything else in this skill.** The other eight are presentations the
visitor watches or nudges; these two hand over *navigation*. That means you now own a control scheme, a camera
that can end up somewhere useless, a loading state measured in megabytes, and a user who can get lost on your
website. Treat them as software projects with a 3D asset pipeline, not as pages.

**The question that decides both:** *does the visitor need to choose where to look?* If the answer is no — if a
fixed, art-directed path shows what matters — use the isometric flyover or the pull-back reveal instead
(`scroll-narrative.md`) and spend the saved weeks on photography. Free navigation is worth its cost only when the
visitor's *own* question ("what does the bedroom see?", "how far is the parking from the lift?") cannot be
anticipated.

---

## Walk-in showroom

**What it is:** the visitor moves through a real interior — a finished flat, an office, a shop, a plant.

**Two completely different products share this name. Pick deliberately:**

| | 360° panorama tour | Real-time 3D (GLB) |
|---|---|---|
| Source | a panoramic camera on a tripod, one shot per room | a model, textured and lit |
| Build | 1–4 days | 15–40 days |
| Looks | photoreal, instantly credible | as good as your budget for art |
| Movement | jump between fixed points, look around freely | walk anywhere |
| Needs the space to exist? | **yes** | no — sells off-plan |
| Mobile | fine | the hard part |
| Weight | ~1–3 MB per point, lazy | 10–80 MB if careless |

**For anything already built, the panorama tour is the right answer and it is not a compromise** — it is more
convincing than a model, because it is a photograph. Reach for real-time 3D when the space does not exist yet, or
when the visitor must change something (layout, finishes, furniture).

**Build the panorama route:**

- Shoot each room from roughly eye height (~1.6 m), same exposure, nothing moving. One point per room plus one
  per decision (the hallway junction, the balcony door).
- Equirectangular JPEG/WebP per point, 6000×3000 is plenty; serve a 2048-wide preview first and swap in the full
  one after the viewer settles.
- Render with a sphere-mapped texture (three.js `SphereGeometry` with the texture on the inside, or any panorama
  viewer). Hotspots are positioned in spherical coordinates and move the visitor to the next point with a short
  fade — not a swoop, which makes people queasy.
- Floor plan beside the viewer with the current point marked. This is what stops visitors getting lost, and it is
  the part that always gets cut; do not cut it.

**Build the real-time 3D route only with these in writing:** a triangle budget (~300–700 k for a browser scene),
texture budget (KTX2/Basis, atlased), a download budget, a target device, and who authors the model when the
layout changes. Draco for geometry, KTX2 for textures, baked lightmaps rather than real-time lights wherever the
scene is static, instancing for repeated furniture, and `IntersectionObserver` so nothing loads until the section
is reached. Dispose geometries, materials and textures when the visitor leaves — `threejs-fundamentals` covers
the disposal contract, and a leak here is a crashed phone tab.

**Movement rules that decide whether it feels good:** constant walking speed, no acceleration curve on the
camera, head height fixed, collision against walls (an invisible box per room is enough), and never any camera
roll. Field of view 60–75°; anything wider reads as a fisheye and induces nausea.

**The trap:** a loading screen with no end. A 40 MB scene behind a spinner is the most common way this ships, and
the bounce happens before anyone sees the work. Load a photograph of the space *first*, as the poster; let the 3D
replace it when ready; if it is not ready in a few seconds, the photograph is still a good page.
**Accessibility:** a tour cannot be the only description of the space. Ship the floor plan, the room list with
dimensions, and photographs as ordinary content — that is also the no-JS, no-WebGL and reduced-motion version.
Keyboard: arrows or WASD to move, Tab to cycle hotspots, Enter to travel. Motion sensitivity is a real
constraint: offer a "jump between rooms" mode with no continuous camera movement at all.
**Budget:** panorama — one image per point, lazy, cheap. 3D — assume the model is your LCP risk and keep it off
the critical path entirely.

---

## Drivable world

**What it is:** the site is a small world and the visitor steers a vehicle (or walks a character) around it;
arriving somewhere is how you navigate to a page.

**The honest verdict: for a business site, almost never.** Effort is 20–60 days, the risk is the highest on this
list, and the cost is not the build — it is that *navigation* now requires skill, patience and hardware. A
visitor who wants your phone number must drive to it. The concepts it is usually reached for (a sense of place, a
tour, playfulness) are served by the isometric flyover at a tenth of the cost.

**It is the right call in exactly these cases:** a campaign or launch where the experience *is* the product; a
game or studio whose audience expects it; a physical site whose geography is genuinely the message (a port, a
campus, a mine) *and* which also has a normal site; an installation or a portfolio piece.

**If it goes ahead, these are non-negotiable, and each one has sunk a project by its absence:**

1. **A conventional site exists at the same domain**, fully navigable, linked from the world's first frame — not
   buried in a menu inside the experience. Most visitors will use it. That is fine.
2. **Controls on screen, immediately.** Keyboard and on-screen buttons, visible without being asked for. Touch
   gets a thumb stick or tap-to-move, decided before the desktop build, not after.
3. **You cannot get stuck or lost.** Hard world bounds (rubber-band, never an invisible wall you grind against),
   a "return to centre" control always visible, a minimap, and a camera that cannot end up inside geometry.
4. **A weight budget and a poster.** The world loads after a fast first paint, behind an image of the world, with
   a real progress indicator and a working "skip to the site" link throughout the load.
5. **Physics only where it pays.** A kinematic controller (position driven directly, with a simple collider) is
   enough to drive around a world; a full rigid-body solver (Rapier, cannon) adds a dependency, a fixed timestep,
   tuning weeks and a new class of bug. Start kinematic; add a solver only when things must tumble.
6. **A fixed timestep for anything physical,** decoupled from render rate, or the handling changes between a
   60 Hz and a 144 Hz screen and QA on one machine proves nothing.
7. **Motion sickness is a design constraint:** no camera roll, no FOV punch, no screen shake, a follow camera
   with damping rather than a rigid mount, and a reduced-motion mode that replaces driving with clicking a map.

**Accessibility:** this concept cannot be made accessible as the primary interface — that is a property of
driving, not of the implementation. The accessible route is rule 1: the conventional site, complete and equal.
Say that to the client before the quote, because it is often the sentence that changes the brief.
**Budget:** the heaviest thing in this skill. Low-poly, instanced, baked lighting, KTX2 textures, aggressive LOD,
and a hard cap on draw calls. Profile on a mid-range Android, not on the machine that built it.
