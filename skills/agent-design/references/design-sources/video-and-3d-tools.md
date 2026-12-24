# Video and 3D tools looked at on 2026-12-24

What each one is, and why it is a skill here, only a source, or neither. Licences and dates were read on GitHub on that
day. "Not run" means read about, not tested. Check again before using one in client work.

## 3D models and scans

| Tool | What it gives | Before you use it |
|---|---|---|
| Poly Haven | HDR skies, textures and models | CC0: free for everything, no credit needed. The first place to look |
| `ahujasid/mcp-for-blender` | an agent drives an open Blender | GPL-3.0; runs any code inside Blender. The `blender-*` skills work without it |
| `facebookresearch/map-anything` | photos of a place become a 3D scene with real sizes | Apache-2.0 code, each model has its own licence. A research model, wants a strong graphics card. Not run |
| `VAST-AI-Research/UniRig` | a skeleton for a finished 3D model | MIT; needs an NVIDIA card with 8 GB. Not run. Without one: `blender-character-rigging` |
| `Tencent-Hunyuan/Hunyuan3D-2.1` | a picture becomes a textured model | **Its licence does not apply in the EU, the UK and South Korea: do not use it or its results there.** Needs 10 to 29 GB of graphics memory |

## Making and cutting video

| Tool | What it adds | Before you use it |
|---|---|---|
| `kajisho5/ffmpeg-skill` | 41 cutting tools that check their own result, and an MCP server | MIT. 138 scripts, not read in full. For plain cuts `ffmpeg` is enough |
| `ychoi-kr/claude-ffmpeg-skill` | common ffmpeg commands | MIT. Its installer deletes and rewrites its own folder |
| `AgriciDaniel/claude-shorts` | long recording to captioned vertical clips | MIT. Installs Remotion and a speech model |
| `Vincentwei1021/video-shotcraft` | 124 shot recipes for product films in Remotion | Apache-2.0, 206 MB |
| `nexu-io/html-video` | 21 single-file page templates that render to MP4 | Apache-2.0 |
| `openfilm/openfilm` | a whole film workspace with editors | MIT, 155 MB. A program of its own |
| `Tejashmakwana/motionmaxxing` | rules and gates against flat motion graphics | Apache-2.0. Its scripts open a browser, use the network and keys |
| `artemnovitckii/claude-animation-skills` | 16 looks for reels, such as map route, low-poly, stick figure | MIT. First use downloads three.js, a browser and HyperFrames |
| `iart-ai/motion-skills` | ten skills; `lower-thirds` is taken from here | MIT. Its b-roll skill needs whisper.cpp or an ElevenLabs key |
| `Barty-Bart/motion-graphics` | explainers, b-roll, cutting out objects, sound effects | MIT, fonts OFL |
| `lemomo-ai/lemo-opuscar` | 99 film styles made in code | code MIT, **the guides are CC BY-NC: not for paid work** |
| `zhuyansen/awesome-claude-video-skills` | a list of 180 video projects with grades | the list is CC0; every project has its own licence |
| `mattypark/Motion-graphics-skill` | motion video director | **no licence: read it, take nothing** |
| `LPengYang/MotionClone` (also `Bujiazi/MotionClone`) | copies the motion of one clip into another | **no licence**; research code from 2025 |

## Code for the page

| Tool | What it gives | Before you use it |
|---|---|---|
| `gokayfem/shader-skills` | a tested GLSL library, checker and offline preview | MIT. The skill is `shader-art-coding`, about 7 MB |
| `scrolltide/components-skill`, `scrolltide/shaders-skill` | components and looping backgrounds with a check script | MIT; skills `scrolltide-components` and `scrolltide-shaders` |
| `CloudAI-X/threejs-skills` | 18 three.js skills | MIT; the `threejs-*` family |
| `FreekHeijting/Three.js-Claude-Skill-Package` | 24 three.js skills | MIT. Same ground as the family above, so not added |
| `schteppe/p2.js` | 2D physics | MIT, **no longer developed (last change 2022)**. Take matter-js or Rapier (`threejs-physics`) |
| motion.dev/examples | 559 examples for React, JS and Vue | many are part of paid Motion+ |
| magicui.design | copy-paste animated components | see `magic-ui` |
| gsap.com/showcase, threejs.org | finished sites and demos | for looking; skills `gsap-*` and `threejs-*` |
