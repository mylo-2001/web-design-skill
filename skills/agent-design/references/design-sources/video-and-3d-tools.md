# Video and 3D tools looked at between 2026-12-24 and 31

What each one is, and why it is a skill here, only a source, or neither. Licences and dates were read on GitHub in those
days. "Not run" means read about, not tested. Check again before using one in client work.

## 3D models and scans

| Tool | What it gives | Before you use it |
|---|---|---|
| Poly Haven | HDR skies, textures and models | CC0: free for everything, no credit needed. The first place to look |
| `ahujasid/mcp-for-blender` | an agent drives an open Blender | GPL-3.0; runs any code inside Blender. The `blender-*` skills work without it |
| `facebookresearch/map-anything` | photos of a place become a 3D scene with real sizes | Apache-2.0 code, each model has its own licence. A research model, wants a strong graphics card. Not run |
| `VAST-AI-Research/UniRig` | a skeleton for a finished 3D model | MIT; needs an NVIDIA card with 8 GB. Not run. Without one: `blender-character-rigging` |
| `Moh4696/open-3d-skills` (abb53d2) | nine skills for 3D scenes, scroll films and product shots | MIT. Read and used on one machine; not in this repo |
| `pasqualevitiello/plotter` (83c627f), `lurkar/just-add-z` (d1e12a9), `RobLe3/cc-blender-skill` (a2634b5), `mintdotgg/mint-threejs-skills` (8154839), `xikhar/papercraft` (d47993e) | plotter drawings; depth for flat things; Blender by script; three.js skills; paper models | MIT. Not read in full, not installed |
| `EL4CTEO/blender-skills` (b41afe2) | 28 Blender skills for Blender 5.2+ | MIT; compared on 2026-12-31, the installed `blender-*` skills are the same |
| `Tencent-Hunyuan/Hunyuan3D-2.1` | a picture becomes a textured model | **Its licence does not apply in the EU, the UK and South Korea: do not use it or its results there.** Needs 10 to 29 GB of graphics memory |

## Making and cutting video

| Tool | What it adds | Before you use it |
|---|---|---|
| `ManimCommunity/manim` | films that explain maths, scales, diagrams and code; every movement is Python | MIT. Version 0.22.1 run here, example below. Not for product films |
| `remotion-dev/skills` | Remotion's own rules for writing Remotion code | **no licence file: install it from there, do not copy it.** `npx skills add remotion-dev/skills` |
| `Remocn/remocn` | ready Remotion scenes, titles and transitions through the shadcn registry | MIT; skill `remocn` |
| `kajisho5/ffmpeg-skill` | cuts, captions, vertical versions and sound level in one command that checks its own result | MIT. Version 5.1.0 is a program written in Rust, not signed: Windows Smart App Control blocked it when tried here. For plain cuts `ffmpeg` is enough |
| `ychoi-kr/claude-ffmpeg-skill` | common ffmpeg commands | MIT. Its installer deletes and rewrites its own folder |
| `AgriciDaniel/claude-shorts` | long recording to captioned vertical clips | MIT. Installs Remotion and a speech model |
| `Vincentwei1021/video-shotcraft` | 124 shot recipes for product films in Remotion | Apache-2.0 for code and text, not for all its music and sounds: some have no known origin. 54 MB without history. Close its editor page when you are done, do not leave it running. Asks the agent to promote its author after each film |
| `nexu-io/html-video` | 21 single-file page templates that render to MP4 | Apache-2.0 |
| `openfilm/openfilm` | a whole film workspace with editors | MIT, 155 MB. A program of its own |
| `Tejashmakwana/motionmaxxing` | rules and gates against flat motion graphics | Apache-2.0. Its scripts open a browser, use the network and keys |
| `artemnovitckii/claude-animation-skills` | 16 looks for reels, such as map route, low-poly, stick figure | MIT. First use downloads three.js, a browser and HyperFrames |
| `iart-ai/motion-skills` | ten skills; `lower-thirds` is taken from here | MIT. Its b-roll skill needs whisper.cpp or an ElevenLabs key |
| `Barty-Bart/motion-graphics` | explainers, b-roll, cutting out objects, sound effects | MIT, fonts OFL |
| `lemomo-ai/lemo-opuscar` | 99 film styles made in code | code MIT, guides CC BY-NC with an extra permission: **films you make with it are yours, paid and client work included, no credit needed**; samples by others that you use keep their own terms. The guides themselves may be shared only without profit and with credit, so they are not copied here. Its setup fetches the newest version at every use |
| `JuneYaooo/rea-video` | takes a finished video apart shot by shot: how each was made, text, sound, rhythm, and a plan to remake it | Apache-2.0, Python and ffmpeg, no key needed. Instructions in Chinese. `--vlm` sends clips to an outside company. Open the report of an unknown video offline |
| `zhuyansen/awesome-claude-video-skills` | a list of 180 video projects with grades | the list is CC0; every project has its own licence |
| `Hype-yolo/claude-motion-skill` (607fe98), `krisyangdev/motionboard` (c9bbe62), `kiselas/every-frame-is-code` (d4f0a5d), `sharbelxyz/motion-director` (a21ffbf), `Nyxera0x/cutaway` (5d8f1c6), `Phantom-Con-Artist/unparalleled-motion-design` (180c1ff), `kelano86/what-if-animation` (8092fb5), `ItsssssJack/claude-video-2` (18891e4), `rossark0/rossark-motion-skill` (dc7bd50) | skills for motion films, boards, cutaways and explainers | MIT. Not read in full, not installed: read the scripts before you run them |
| `aldegad/sprite-gen` (354ca26), `charolettebradford1361985svo-bit/stable-sprite-animation` (92056f5) | sprite sheets with a figure that stays the same | Apache-2.0 and MIT. Not read in full. They call paid picture models |
| `illodev/drawn-by-code` (713156c), `remi-kailli/blender-procedural-animation-skill` (66dc2e9) | cartoons in code; procedural movement in Blender | MIT for the code only: the ElevenLabs sounds of the first, the characters and brand of the second are not free |
| `feitangyuan/motion-web` | motion pages | **CC BY-NC: not for paid work**, not copied |
| `imMamdouhaboammar/motion-graphics-skills` | motion graphics skills | **proprietary: read it, take nothing** |
| `WyattBlue/auto-editor` | cuts silence out of a recording | Unlicense, runs on your machine. Listen to every cut |
| `browser-use/video-use` | an agent edits raw footage by its transcript | MIT. Its speech service needs a key and gets your sound. Not run |
| `mifi/lossless-cut` | cuts and joins without a new encode | GPL-2.0, a program with windows. Cuts land on key frames |
| `jamiepine/voicebox` | speech with a voice copied from a sample, on your machine | MIT. Only with the consent of the person whose voice it is. Not run |
| `OpenCut-app/OpenCut` | a video editor in the browser | MIT; the project moved to `OpenCut-app/editor`. Not run |
| `heygen-com/hyperframes` | films written in HTML | Apache-2.0; the `hyperframes` skills |
| `openai/whisper` | speech to text | MIT. `faster-whisper` below does the same faster |
| `mattypark/Motion-graphics-skill` | motion video director | **no licence: read it, take nothing** |
| `LPengYang/MotionClone` (also `Bujiazi/MotionClone`) | copies the motion of one clip into another | **no licence**; research code from 2025 |

## AI video models

They run on your own machine with a strong NVIDIA card, or in ComfyUI. None was run here. "Older" means that newer models do the
same job better; take them only for the special thing they do.

| Tool | What it does | Before you use it |
|---|---|---|
| `Wan-Video/Wan2.1`, `Wan2.2` | text or picture to video | Apache-2.0. The small 2.1 model needs about 8 GB of graphics memory and makes 480p. 2.2 is the newer one |
| `Lightricks/LTX-Video` | fast video from text or picture | replaced by LTX-2.5 in `Lightricks/LTX-2`. Code Apache-2.0; the weights carry their own licence, read it first |
| `Tencent-Hunyuan/HunyuanVideo` | text to video | **its licence does not apply in the EU, the UK and South Korea: do not use it or its results there** |
| `Doubiiu/ToonCrafter` | the drawings between two cartoon frames | Apache-2.0. 512 × 320, at most 16 frames, about 10 to 27 GB. Research, 2025 |
| `guoyww/AnimateDiff` | motion for Stable Diffusion pictures | Apache-2.0. Older (2024); the picture model has its own licence |
| `Kosinkadink/ComfyUI-AnimateDiff-Evolved` | the same inside ComfyUI, with longer clips | Apache-2.0, still looked after |
| `magic-research/magic-animate` | a still person follows a recorded movement | BSD-3-Clause. Older. Only with the consent of the person in the picture |
| `facebookresearch/AnimatedDrawings` | a child's drawing gets a skeleton and walks | MIT, **archived in 2025**: works as it is, no fixes |
| `Comfy-Org/ComfyUI` | the workbench where such models are joined as nodes | GPL-3.0. Add-on nodes are programs by strangers: read them first |
| `xinntao/Real-ESRGAN` | makes pictures and frames larger and cleaner | BSD-3-Clause. It invents detail: not for documents or proof |
| `hzwer/ECCV2022-RIFE` | adds frames between frames, for slow motion | MIT. Tears at fast cuts and thin lines |
| `TachibanaYoshino/AnimeGANv2`, `v3` | photo or video to anime look | **non-commercial only**; paid work needs the author's written permission |

## Drawing, sound and film in code

| Tool | What it does | Before you use it |
|---|---|---|
| Krita | painting and frame-by-frame animation | GPL-3.0; what you draw is yours |
| LibreSprite | pixel art and sprite sheets | GPL-2.0. Goes with style 3 of `animation-styles` |
| `airbnb/lottie-web` | plays After Effects animations on a page | MIT. Every file has its own licence. For something that answers to input take `rive` |
| `DanielSWolf/rhubarb-lip-sync` | mouth shapes from a voice recording | MIT; the result is yours. Best with English; for other languages use its phonetic mode |
| `SYSTRAN/faster-whisper` | speech to text with times, for captions | MIT. Runs on your machine after one download |
| `librosa/librosa` | finds beats and loudness, to cut on the music | ISC, Python |
| `motion-canvas/motion-canvas` | explaining films written in TypeScript | MIT. `remotion` is the way with skills here |
| `remotion-dev/remotion` | films written in React | free for one person and for companies of up to 3 people; **larger companies need a paid licence** |
| `alchaincyf/huashu-motion` | a workshop for product films: preview, checks, sound, export | MIT, GSAP under its own licence, the Huashu character is not free. Node 22 and Chrome. Its instructions were read in part, **not reviewed in full and not installed** |
| `Vincentwei1021/anything2explainer` | a topic becomes an explaining film | **PolyForm Noncommercial**: the films are yours, using the kit in paid work needs permission. Not copied. Instructions in Chinese |

## Games and physics

| Tool | What it does | Before you use it |
|---|---|---|
| `jrouwe/JoltPhysics` | 3D physics for large games | MIT, C++. For a web page Rapier is simpler (`threejs-physics`) |
| `pmndrs/react-three-rapier` | Rapier physics as React components | MIT. With `react-three-fiber` |
| `recastnavigation/recastnavigation` | figures find their way round obstacles | Zlib, C++ |
| `TokisanGames/Terrain3D` | large landscapes | MIT, only for Godot 4 |
| `Zylann/godot_voxel` | worlds of blocks and caves | MIT, only for Godot |
| `effekseer/Effekseer` | an editor for explosions, fire and magic | MIT. Has a player for the web |

## Code for the page

| Tool | What it gives | Before you use it |
|---|---|---|
| `mrdoob/three.js` | the 3D library itself, with its examples | MIT. For writing scenes use the `threejs-*` family; the examples folder is the best place to see one feature alone |
| `INSANE0777/Awwwards-mcp` | an MCP server that looks through Awwwards: sites, scores, colours, fonts | MIT, 45 tools, Node 22.13 or newer, no key, one request a second. `claude mcp add awwwards -- npx -y awwwards-mcp`. Not run. The sites belong to their makers |
| `gokayfem/shader-skills` | a tested GLSL library, checker and offline preview | MIT. The skill is `shader-art-coding`, about 7 MB |
| `scrolltide/components-skill`, `scrolltide/shaders-skill` | components and looping backgrounds with a check script | MIT; skills `scrolltide-components` and `scrolltide-shaders` |
| `scrolltide/sections-skill`, `scrolltide/ui-skill` | page sections and dashboards, each with a check script | MIT, one footer may not be passed on; skills `scrolltide-sections` and `scrolltide-ui` |
| `MengTo/Skills` (e822e1e) | 310 skills for 3D and web pages: cursor robot, rain on glass, motorbike ride, rooms | MIT. Three are here: `project-scan-ui`, `hover-particle-dissolve`, `animate-ink-landscapes`. The others were not read |
| `CloudAI-X/threejs-skills` | 18 three.js skills | MIT; the `threejs-*` family |
| `FreekHeijting/Three.js-Claude-Skill-Package` | 24 three.js skills | MIT. Same ground as the family above, so not added |
| `schteppe/p2.js` | 2D physics | MIT, **no longer developed (last change 2022)**. Take matter-js or Rapier (`threejs-physics`) |
| motion.dev/examples | 559 examples for React, JS and Vue | many are part of paid Motion+ |
| magicui.design | copy-paste animated components | see `magic-ui` |
| gsap.com/showcase, threejs.org | finished sites and demos | for looking; skills `gsap-*` and `threejs-*` |

## Manim, the shortest useful start

`python -m venv v`, then `v/Scripts/python -m pip install manim` (macOS, Linux: `v/bin/python`). Run on 2026-12-25 on Windows with
Python 3.14: the scene below made a 3.3-second film. The first run took about 50 seconds.

```python
from manim import *


class ScaleSteps(Scene):
    """Each step is ten times closer: the bar keeps its length, only the number changes."""

    def construct(self):
        self.camera.background_color = "#0c1613"
        bar = Line(LEFT * 2, RIGHT * 2, color="#c4e08f", stroke_width=8)
        power = ValueTracker(2)
        label = always_redraw(
            lambda: Text(f"10^{power.get_value():.1f} m", font="Consolas", font_size=40).next_to(bar, UP)
        )
        self.play(Create(bar), FadeIn(label))
        self.play(power.animate.set_value(-10), run_time=2, rate_func=linear)
        self.wait(0.3)
```

`python -m manim render -ql scene.py ScaleSteps` for a quick look, `-qh` for 1080p, `-t --format webm` for a transparent background.

- `MathTex` needs LaTeX, a separate and big install. `Text` does not, and it writes Greek.
- `always_redraw` for a label that follows a value, as here; without it the text stays the same.
- For a page: export without sound, `muted loop playsinline`, a poster, and a still picture for reduced motion.
