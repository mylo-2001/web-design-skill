"""Runs every code example of the babylonjs skill in headless Chromium and checks real effects.

Usage: python -X utf8 run.py [path-to-node_modules]
The node_modules folder must hold @babylonjs/core 9.40, @babylonjs/loaders 9.40 and esbuild.
WebGL2 runs on SwiftShader. WebGPU has no adapter there, so only the WebGL fallback branch is exercised.
"""
import base64
import gzip
import http.server
import json
import mimetypes
import os
import re
import struct
import subprocess
import sys
import threading
import time
from functools import partial
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
NODE_MODULES = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "lab16" / "node_modules"
EXAMPLES = HERE / "examples"
FIXTURES = HERE / "fixtures"

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))


# 1. Extract the code blocks from the skill text ---------------------------------------------------------------
def extract_blocks():
    EXAMPLES.mkdir(exist_ok=True)
    pattern = re.compile(r"```(js|html)\n(?://|<!--) file: ([\w.-]+)(?: -->)?\n(.*?)```", re.S)
    found = {}
    for md in [next(p for p in (SKILL / "SKILL.md", SKILL / "guide.md") if p.exists()), *sorted((SKILL / "references").glob("*.md"))]:
        text = md.read_text(encoding="utf-8")
        fences = text.count("```") // 2
        blocks = pattern.findall(text)
        check(f"every code block in {md.name} carries a file marker", len(blocks) == fences, f"{len(blocks)}/{fences}")
        for lang, name, body in blocks:
            found[name] = body
            (EXAMPLES / name).write_text(body, encoding="utf-8")
    return found


# 2. Fixtures: a glTF cube built in code -------------------------------------------------------------------------
def write_gltf():
    FIXTURES.mkdir(exist_ok=True)
    faces = [((1, 0, 0), (0, 1, 0)), ((-1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 1)),
             ((0, -1, 0), (0, 0, 1)), ((0, 0, 1), (0, 1, 0)), ((0, 0, -1), (0, 1, 0))]
    pos, nor, idx = [], [], []
    for n, up in faces:
        n_, u = list(n), list(up)
        r = [u[1] * n_[2] - u[2] * n_[1], u[2] * n_[0] - u[0] * n_[2], u[0] * n_[1] - u[1] * n_[0]]
        base = len(pos) // 3
        for su, sr in [(-1, -1), (-1, 1), (1, 1), (1, -1)]:
            pos += [0.5 * (n_[i] + su * u[i] + sr * r[i]) for i in range(3)]
            nor += n_
        a, b, c, d = base, base + 1, base + 2, base + 3
        idx += [a, b, c, a, c, d]
    pb = struct.pack(f"<{len(pos)}f", *pos)
    nb = struct.pack(f"<{len(nor)}f", *nor)
    ib = struct.pack(f"<{len(idx)}H", *idx)
    buf = pb + nb + ib
    gltf = {
        "asset": {"version": "2.0", "generator": "babylonjs-skill test"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"name": "Cube", "mesh": 0, "translation": [2.5, 0.5, 0]}],
        "meshes": [{"name": "CubeMesh", "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2, "material": 0}]}],
        "materials": [{"name": "Teal", "pbrMetallicRoughness": {"baseColorFactor": [0.1, 0.6, 0.6, 1], "metallicFactor": 0, "roughnessFactor": 0.6}}],
        "buffers": [{"byteLength": len(buf), "uri": "data:application/octet-stream;base64," + base64.b64encode(buf).decode()}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": 0, "byteLength": len(pb), "target": 34962},
            {"buffer": 0, "byteOffset": len(pb), "byteLength": len(nb), "target": 34962},
            {"buffer": 0, "byteOffset": len(pb) + len(nb), "byteLength": len(ib), "target": 34963},
        ],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": len(pos) // 3, "type": "VEC3", "min": [-0.5] * 3, "max": [0.5] * 3},
            {"bufferView": 1, "componentType": 5126, "count": len(nor) // 3, "type": "VEC3"},
            {"bufferView": 2, "componentType": 5123, "count": len(idx), "type": "SCALAR"},
        ],
    }
    (FIXTURES / "box.gltf").write_text(json.dumps(gltf), encoding="utf-8")


# 3. Pages ----------------------------------------------------------------------------------------------------------
PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><title>{title}</title>
<style>body{{margin:0;font:16px system-ui}} header{{height:80px}} .viewer{{width:800px;margin:0}}
#viewer-canvas{{display:block;width:100%;aspect-ratio:16/10}} .spacer{{height:3000px}}</style></head>
<body><header><a href="#after" id="before">Skip the 3D viewer</a></header>
{viewer}
<div class="spacer" id="after">Page content below the viewer.</div>
<script type="module" src="dist/{entry}"></script></body></html>"""


def write_pages(viewer_html):
    for name, entry in [("index.html", "harness.js"), ("pure.html", "pure-harness.js"), ("env.html", "make-env.js")]:
        (HERE / name).write_text(PAGE.format(title=name, viewer=viewer_html, entry=entry), encoding="utf-8")


# 4. Build ---------------------------------------------------------------------------------------------------------
def build():
    env = dict(os.environ, ESBUILD=str(NODE_MODULES / "esbuild"), NODE_PATHS=str(NODE_MODULES))
    p = subprocess.run(["node", str(HERE / "build.cjs")], env=env, capture_output=True, text=True, cwd=str(HERE))
    check("esbuild bundles all test entries", p.returncode == 0, (p.stdout + p.stderr).strip()[-400:])
    if p.returncode != 0:
        return None
    return json.loads((HERE / "dist" / "meta.json").read_text())


def sizes(meta):
    out = {}
    for entry_name in ["viewer-entry.js", "harness.js", "pure-harness.js", "barrel-entry.js"]:
        key = next(k for k, v in meta["outputs"].items() if v.get("entryPoint", "").endswith(entry_name))
        seen, stack = set(), [key]
        lazy = set()
        while stack:
            k = stack.pop()
            if k in seen:
                continue
            seen.add(k)
            for imp in meta["outputs"][k].get("imports", []):
                if imp.get("external"):
                    continue
                (stack.append(imp["path"]) if imp["kind"] == "import-statement" else lazy.add(imp["path"]))
        raw = sum(meta["outputs"][k]["bytes"] for k in seen)
        gz = sum(len(gzip.compress((HERE / k).read_bytes(), 9)) for k in seen)
        out[entry_name] = (raw, gz, len(seen), len(lazy - seen))
    return out


# 5. Static server --------------------------------------------------------------------------------------------------
def serve():
    mimetypes.add_type("text/javascript", ".js")
    mimetypes.add_type("model/gltf+json", ".gltf")
    mimetypes.add_type("application/octet-stream", ".env")

    class Quiet(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript"}

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(HERE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"


# 6. Browser checks -----------------------------------------------------------------------------------------------
def watch(page, bucket):
    page.on("console", lambda m: bucket.append(f"console.{m.type}: {m.text} @ {m.location.get('url', '')}") if m.type in ("error", "warning") else None)
    page.on("response", lambda r: bucket.append(f"console.error: HTTP {r.status} {r.url}") if r.status >= 400 else None)
    page.on("pageerror", lambda e: bucket.append(f"pageerror: {e}"))


def bake_env(browser, base):
    page = browser.new_page()
    logs = []
    watch(page, logs)
    page.goto(f"{base}/env.html")
    page.wait_for_function("window.bakeEnv !== undefined")
    b64 = page.evaluate("window.bakeEnv()")
    (FIXTURES / "studio.env").write_bytes(base64.b64decode(b64))
    check("fixture .env baked with CreateEnvTextureAsync", len(b64) > 1000, f"{len(b64) * 3 // 4} bytes")
    page.set_viewport_size({"width": 400, "height": 250})
    page.screenshot(path=str(HERE / "knot-poster.jpg"), type="jpeg")  # stands in for the poster image
    page.close()


def run_main(browser, base, reduced):
    tag = "[reduced] " if reduced else ""
    ctx = browser.new_context(viewport={"width": 1000, "height": 800}, reduced_motion="reduce" if reduced else "no-preference",
                              device_scale_factor=3 if reduced else 1)
    page = ctx.new_page()
    logs, requests = [], []
    watch(page, logs)
    page.on("request", lambda r: requests.append(r.url))
    page.goto(f"{base}/index.html")
    page.wait_for_function("window.T !== undefined")
    info = page.evaluate("T.mount({ envUrl: 'fixtures/studio.env' })")
    check(f"{tag}viewer mounts on WebGL (fallback branch of createEngine)", info["mounted"] and not info["isWebGPU"], json.dumps(info)[:300])
    check(f"{tag}scene has product + floor meshes", sorted(info["meshes"]) == ["floor", "product"], info["meshes"])
    check(f"{tag}scene has hemispheric + directional lights", sorted(info["lights"]) == ["sky:HemisphericLight", "sun:DirectionalLight"], info["lights"])
    check(f"{tag}every mesh uses PBRMaterial", info["allPbr"] and info["productMaterial"] == "PBRMaterial")
    check(f"{tag}.env environment loads without a side-effect import", page.evaluate("T.waitEnv()"))
    check(f"{tag}the .env loader arrived as a lazy chunk", any("envTextureLoader" in u for u in requests),
          [u.rsplit('/', 1)[-1] for u in requests if "envTextureLoader" in u])
    expected_level = 1 / min(3, 2) if reduced else 1
    check(f"{tag}DPR capped at 2 via hardware scaling", abs(info["hwLevel"] - expected_level) < 1e-6, info["hwLevel"])
    check(f"{tag}wheel input removed, keyboard input kept", not info["wheelInput"] and info["keyboardInput"])
    s = page.evaluate("T.sample(T.v.scene, T.v.engine.getRenderingCanvas())")
    check(f"{tag}canvas is not blank and shows the gold product", s["distinct"] > 20 and s["warm"] > 30, s)

    # motion
    a = page.evaluate("T.state()")
    page.wait_for_timeout(700)
    b = page.evaluate("T.state()")
    if reduced:
        check(f"{tag}turntable and float stay still under reduced motion", a["rotY"] == b["rotY"] and a["posY"] == b["posY"], (a["rotY"], b["rotY"]))
        check(f"{tag}camera inertia 0 under reduced motion", info["inertia"] == 0, info["inertia"])
    else:
        check("Animation turntable changes rotation.y over time", b["rotY"] != a["rotY"], (a["rotY"], b["rotY"]))
        check("onBeforeRenderObservable float changes position.y", b["posY"] != a["posY"], (a["posY"], b["posY"]))
        check("render loop is producing frames", b["frameId"] > a["frameId"] + 5, (a["frameId"], b["frameId"]))

    # camera limits
    st = page.evaluate("T.forceCamera({ radius: 100, beta: 3.0 })")
    check(f"{tag}camera clamps radius and beta to the limits", st["radius"] <= 10 + 1e-6 and st["beta"] <= 3.1416 / 2 - 0.05 + 1e-6, st)
    st = page.evaluate("T.forceCamera({ radius: 0.5, beta: 0.01 })")
    check(f"{tag}camera clamps the lower limits", st["radius"] >= 3.5 - 1e-6 and st["beta"] >= 0.25 - 1e-6, st)
    page.evaluate("T.forceCamera({ radius: 6, beta: 1.1, alpha: -Math.PI / 2 })")

    # pointer drag cannot break the limits, and does not count as a tap
    box = page.locator("#viewer-canvas").bounding_box()
    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    pt = page.evaluate("T.findProductPoint()")
    check(f"{tag}scene.pick finds the product (Ray side effect present)", pt is not None, pt)
    page.mouse.move(pt["x"], pt["y"])
    page.mouse.down()
    for i in range(1, 16):
        page.mouse.move(pt["x"], pt["y"] - i * 25)
    page.mouse.up()
    page.wait_for_timeout(300)
    st = page.evaluate("T.state()")
    sel = page.evaluate("T.selected.length")
    check(f"{tag}drag rotates the camera but stays within beta limits", 0.25 - 1e-6 <= st["beta"] <= 3.1416 / 2 - 0.05 + 1e-6, st["beta"])
    check(f"{tag}a drag that starts on the product is not a tap", sel == 0, sel)
    check(f"{tag}canvas tabIndex stays 0 after pointer moves (canvasTabIndex)", st["tabIndex"] == 0, st["tabIndex"])
    page.evaluate("T.forceCamera({ radius: 6, beta: 1.1, alpha: -Math.PI / 2 })")
    page.wait_for_timeout(400)
    pt = page.evaluate("T.findProductPoint()")
    page.mouse.click(pt["x"], pt["y"])
    page.wait_for_timeout(200)
    check(f"{tag}a click on the product calls onSelect via POINTERTAP", page.evaluate("T.selected") == ["product"], page.evaluate("T.selected"))

    # keyboard
    page.focus("#before")
    page.keyboard.press("Tab")
    st = page.evaluate("T.state()")
    check(f"{tag}Tab from the link before it focuses the canvas (tab order kept)", st["active"] == "viewer-canvas", st["active"])
    a = st
    page.keyboard.down("ArrowLeft")
    page.wait_for_timeout(400)
    page.keyboard.up("ArrowLeft")
    page.keyboard.down("Equal")  # held: the camera reads held keys once per frame
    page.wait_for_timeout(300)
    page.keyboard.up("Equal")
    page.wait_for_timeout(400)
    b = page.evaluate("T.state()")
    check(f"{tag}arrow keys rotate the camera", abs(b["alpha"] - a["alpha"]) > 0.01, (a["alpha"], b["alpha"]))
    check(f"{tag}+ key zooms in", b["radius"] < a["radius"], (a["radius"], b["radius"]))

    # wheel scrolls the page instead of zooming (wait for keyboard zoom inertia to settle first)
    page.wait_for_timeout(1500)
    page.mouse.move(cx, cy)
    r0 = page.evaluate("T.state()")
    page.mouse.wheel(0, 300)
    page.wait_for_timeout(400)
    r1 = page.evaluate("T.state()")
    check(f"{tag}mouse wheel over the canvas scrolls the page, radius unchanged", r1["scrollY"] > r0["scrollY"] and abs(r1["radius"] - r0["radius"]) < 1e-6,
          (r0["scrollY"], r1["scrollY"], r0["radius"], r1["radius"]))
    page.evaluate("window.scrollTo(0, 0)")

    # resize
    page.evaluate("document.querySelector('.viewer').style.width = '600px'")
    page.wait_for_timeout(400)
    st = page.evaluate("T.state()")
    expected_w = round(600 / (0.5 if reduced else 1))
    check(f"{tag}ResizeObserver + engine.resize() updates the drawing buffer", st["canvasW"] == expected_w and st["renderW"] == expected_w, (st["canvasW"], expected_w))

    # off-screen and hidden-tab pause
    page.evaluate("window.scrollTo(0, 2500)")
    page.wait_for_timeout(400)
    a = page.evaluate("T.state()")
    page.wait_for_timeout(500)
    b = page.evaluate("T.state()")
    check(f"{tag}render loop stops when the canvas scrolls off-screen", not a["running"] and a["frameId"] == b["frameId"], (a["running"], a["frameId"], b["frameId"]))
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)
    a = page.evaluate("T.state()")
    page.wait_for_timeout(300)
    b = page.evaluate("T.state()")
    check(f"{tag}render loop resumes when the canvas is back", a["running"] and b["frameId"] > a["frameId"], (a["frameId"], b["frameId"]))
    page.evaluate("T.hideTab(true)")
    a = page.evaluate("T.state()")
    page.wait_for_timeout(400)
    b = page.evaluate("T.state()")
    page.evaluate("T.hideTab(false)")
    c = page.evaluate("T.state()")
    check(f"{tag}render loop stops in a hidden tab and restarts when visible", not a["running"] and a["frameId"] == b["frameId"] and c["running"], (a, b["frameId"]))

    if not reduced:
        q = page.evaluate("T.quality()")
        check("stepQuality lowers resolution on low FPS, capped at 1.5", q["down"][0] > q["start"] and q["down"][-1] == 1.5, q["down"])
        check("stepQuality restores full density on high FPS", q["up"][-1] == q["start"], q["up"][-3:])
        m = page.evaluate("T.loadModel('fixtures/box.gltf')")
        check("ImportMeshAsync loads the glTF via registerBuiltInLoaders", m["meshes"] == ["__root__", "Cube"], m["meshes"])
        check("glTF material arrives as PBRMaterial", m["boxMaterial"] == "PBRMaterial", m["boxMaterial"])
        check("loadModel frames the model and resets radius limits", m["lower"] < m["radius"] < m["upper"] and m["target"] != [0, 0, 0], m)
        check("the glTF loader came from a lazy chunk", any("glTFLoader" in u for u in requests),
                  [u.rsplit('/', 1)[-1] for u in requests if "glTFLoader" in u])
        w = page.evaluate("T.webgpuProbe()")
        check("createEngine(preferWebGPU) falls back to WebGL when no adapter exists", w["isWebGPU"] is False, w)

    d = page.evaluate("T.dispose()")
    page.wait_for_timeout(300)
    check(f"{tag}dispose() releases the engine and scene and stops the loop", d["engineDisposed"] and d["sceneDisposed"] and d["loops"] == 0, d)
    errors = [l for l in logs if l.startswith(("console.error", "pageerror"))]
    check(f"{tag}no console errors or page errors", not errors, errors[:5])
    warnings = [l for l in logs if l.startswith("console.warning")]
    if warnings:
        print("   warnings:", warnings[:5])
    ctx.close()


def run_pure(browser, base):
    page = browser.new_page(viewport={"width": 1000, "height": 800})
    logs = []
    watch(page, logs)
    page.goto(f"{base}/pure.html")
    page.wait_for_function("window.P !== undefined")
    r = page.evaluate("P.run()")
    check("pure barrel scene renders the red sphere", r["red"] > 50 and r["meshes"] == ["ball"], r["red"])
    page.mouse.click(r["center"]["x"], r["center"]["y"])
    page.wait_for_timeout(300)
    check("pure barrel picking works after RegisterRay()", page.evaluate("P.picked") == ["ball"], page.evaluate("P.picked"))
    errors = [l for l in logs if l.startswith(("console.error", "pageerror"))]
    check("pure barrel page has no console or page errors", not errors, errors[:5])
    page.close()


def run_fallback(browser, base):
    ctx = browser.new_context()
    ctx.add_init_script("""
      const orig = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function (type, ...rest) {
        return /webgl/.test(type) ? null : orig.call(this, type, ...rest);
      };""")
    page = ctx.new_page()
    logs = []
    watch(page, logs)
    page.goto(f"{base}/index.html")
    page.wait_for_function("window.T !== undefined")
    info = page.evaluate("T.mount({})")
    hidden = page.evaluate("document.getElementById('viewer-canvas').hidden")
    check("without WebGL the poster fallback shows and the canvas hides", not info["mounted"] and info["fallbackVisible"] and hidden, info)
    errors = [l for l in logs if l.startswith("pageerror")]
    check("without WebGL there is no uncaught page error", not errors, errors[:3])
    ctx.close()


def main():
    blocks = extract_blocks()
    for needed in ["engine.js", "scene.js", "picking.js", "motion.js", "lifecycle.js", "main.js", "viewer.html", "model.js", "quality.js", "pure-scene.js"]:
        check(f"example {needed} extracted from the skill", needed in blocks)
    write_gltf()
    write_pages(blocks.get("viewer.html", ""))
    meta = build()
    if meta is None:
        return finish()
    sz = sizes(meta)
    srv, base = serve()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chromium", headless=True,
                                        args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
            bake_env(browser, base)
            run_main(browser, base, reduced=False)
            run_main(browser, base, reduced=True)
            run_pure(browser, base)
            run_fallback(browser, base)
            browser.close()
    finally:
        srv.shutdown()
    print("\nBundle sizes (initial load = entry + static chunks; lazy chunks excluded):")
    print("| Entry | Minified | Gzip | Files | Lazy chunks |")
    print("|---|---|---|---|---|")
    for k, (raw, gz, n, lazy) in sz.items():
        print(f"| {k} | {raw / 1024:.0f} kB | {gz / 1024:.0f} kB | {n} | {lazy} |")
    finish()


def finish():
    failed = [r for r in results if not r[1]]
    print(f"\n{len(results)} checks, {len(failed)} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
