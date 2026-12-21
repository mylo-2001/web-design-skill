"""Runs every code block of ../SKILL.md in headless Chromium and checks real rendering effects.

Usage: python -X utf8 run.py [path-to-node_modules]
The code blocks tagged <!-- file: name.js --> are extracted to build/src/, bundled with esbuild together with
harness.js, served over http (textures need same-origin) and driven with Playwright.
"""
import io
import json
import os
import re
import subprocess
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = next(p for p in (os.path.join(HERE, '..', 'SKILL.md'), os.path.join(HERE, '..', 'guide.md')) if os.path.exists(p))
BUILD = os.path.join(HERE, 'build')
NODE_MODULES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'lab16', 'node_modules')
NODE_MODULES = os.path.abspath(NODE_MODULES)

results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f' -- {detail}' if detail and not ok else ''))


def extract():
    text = open(SKILL, encoding='utf-8').read()
    blocks = re.findall(r'<!-- file: ([\w.-]+) -->\s*```js\n(.*?)```', text, re.S)
    os.makedirs(os.path.join(BUILD, 'src'), exist_ok=True)
    for name, code in blocks:
        with open(os.path.join(BUILD, 'src', name), 'w', encoding='utf-8') as f:
            f.write(code)
    all_js = len(re.findall(r'```js\n', text))
    check(f'every js block in SKILL.md is tagged and extracted ({len(blocks)}/{all_js})', len(blocks) == all_js)
    return [n for n, _ in blocks]


def bundle():
    with open(os.path.join(HERE, 'harness.js'), encoding='utf-8') as f:
        src = f.read()
    with open(os.path.join(BUILD, 'harness.js'), 'w', encoding='utf-8') as f:
        f.write(src)
    script = (
        "require('esbuild').buildSync({entryPoints:[%s],bundle:true,format:'iife',outfile:%s,"
        "nodePaths:[%s],logLevel:'error'})"
        % (json.dumps(os.path.join(BUILD, 'harness.js')), json.dumps(os.path.join(BUILD, 'bundle.js')),
           json.dumps(NODE_MODULES))
    )
    r = subprocess.run(['node', '-e', script], cwd=os.path.dirname(NODE_MODULES), capture_output=True, text=True)
    check('esbuild bundles the extracted examples', r.returncode == 0, r.stderr[-800:])
    with open(os.path.join(BUILD, 'index.html'), 'w', encoding='utf-8') as f:
        f.write("""<!doctype html><html><head><meta charset="utf-8"><link rel="icon" href="data:,"><style>
body{margin:0} .box{width:600px;height:300px;position:relative} #spacer{height:3000px}
</style></head><body>
<div id="a" class="box"></div><div id="b" class="box"></div><div id="c" class="box"></div>
<div id="spacer"></div><script src="bundle.js"></script></body></html>""")
    # test image: left half red, right half blue, green stripe across the middle
    img = Image.new('RGB', (512, 256))
    px = img.load()
    for x in range(512):
        for y in range(256):
            px[x, y] = (230, 30, 40) if x < 256 else (30, 40, 230)
            if 118 < y < 138:
                px[x, y] = (20, 220, 60)
    img.save(os.path.join(BUILD, 'photo.png'))


def serve():
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = partial(Quiet, directory=BUILD)
    srv = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/index.html'


def varied(s):
    """True when the sampled pixels are not all the same colour."""
    return len({tuple(s[i:i + 4]) for i in range(0, len(s), 4)}) > 3


def pixels(im):
    b = im.resize((24, 12)).tobytes()
    return [tuple(b[i:i + 3]) for i in range(0, len(b), 3)]


def shot_varied(page, sel):
    im = Image.open(io.BytesIO(page.locator(sel).screenshot())).convert('RGB')
    return len(set(pixels(im))) > 6, im


def open_page(browser, url, tag, **ctx):
    context = browser.new_context(viewport={'width': 900, 'height': 700}, **ctx)
    page = context.new_page()
    errors = []
    # 'GL Driver Message ... GPU stall due to ReadPixels' comes from the test's own readPixels sampling, not the skill
    page.on('console', lambda m: errors.append(f'{m.type}: {m.text}')
            if m.type in ('error', 'warning') and 'GPU stall due to ReadPixels' not in m.text else None)
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.goto(url)
    page.wait_for_function('window.T')
    return context, page, errors


def normal_run(browser, url):
    ctx, page, errors = open_page(browser, url, 'normal', device_scale_factor=3)
    check('hasWebGL() is true in headless Chromium', page.evaluate('T.hasWebGL()'))
    page.evaluate("""() => {
      window.g = T.mountGradient(document.getElementById('a'));
      window.im = T.mountImage(document.getElementById('b'), 'photo.png');
      window.cu = T.mountCube(document.getElementById('c'));
    }""")
    check('all three views mount', page.evaluate('!!(g && im && cu)'))
    size = page.evaluate("[g.gl.canvas.width, g.gl.canvas.height, g.gl.canvas.parentNode.id]")
    check('DPR 3 is capped at 2 (canvas 1200x600 for a 600x300 box)', size == [1200, 600, 'a'], size)

    s1 = page.evaluate('T.sample(g)')
    check('gradient frame is not blank', varied(s1) and all(s1[i] == 255 for i in range(3, len(s1), 4)), s1[:12])
    t1 = page.evaluate('g.state.program.uniforms.uTime.value')
    page.wait_for_timeout(500)
    t2 = page.evaluate('g.state.program.uniforms.uTime.value')
    s2 = page.evaluate('T.sample(g)')
    check('gradient loop is running and uTime advances', page.evaluate('g.running') and t2 > t1 + 0.2, (t1, t2))
    check('gradient pixels change between frames', s1 != s2)
    ok, _ = shot_varied(page, '#a')
    check('gradient canvas screenshot is not blank', ok)

    page.evaluate("document.getElementById('a').style.width = '300px'")
    page.wait_for_timeout(200)
    size = page.evaluate("[g.gl.canvas.width, g.gl.canvas.height]")
    uniform = page.evaluate('Array.from(g.state.program.uniforms.uResolution.value)')
    check('resize updates canvas size (300px box -> 600 px buffer)', size == [600, 600], size)
    check('resize updates uResolution', uniform == [600, 600], uniform)

    page.evaluate('window.scrollTo(0, 2000)')
    page.wait_for_timeout(300)
    off = page.evaluate('[g.running, cu.running]')
    t3 = page.evaluate('g.state.program.uniforms.uTime.value')
    page.wait_for_timeout(300)
    t4 = page.evaluate('g.state.program.uniforms.uTime.value')
    check('loop stops when scrolled off-screen', off == [False, False] and t3 == t4, (off, t3, t4))
    page.evaluate('window.scrollTo(0, 0)')
    page.wait_for_timeout(300)
    check('loop restarts when back on screen', page.evaluate('g.running && cu.running'))

    page.evaluate("""() => {
      Object.defineProperty(document, 'hidden', {configurable: true, get: () => true});
      Object.defineProperty(document, 'visibilityState', {configurable: true, get: () => 'hidden'});
      document.dispatchEvent(new Event('visibilitychange'));
    }""")
    check('loop stops on a hidden tab', not page.evaluate('g.running || im.running || cu.running'))
    page.evaluate("""() => {
      Object.defineProperty(document, 'hidden', {configurable: true, get: () => false});
      Object.defineProperty(document, 'visibilityState', {configurable: true, get: () => 'visible'});
      document.dispatchEvent(new Event('visibilitychange'));
    }""")
    check('loop resumes when the tab is visible again', page.evaluate('g.running && im.running && cu.running'))

    page.wait_for_function('im.state.program.uniforms.uImage.value.image', timeout=5000)
    page.wait_for_timeout(100)
    si = page.evaluate('T.sample(im)')
    reds = sum(1 for i in range(0, len(si), 4) if si[i] > 180 and si[i + 2] < 90)
    blues = sum(1 for i in range(0, len(si), 4) if si[i + 2] > 180 and si[i] < 90)
    check('image texture is drawn (red and blue halves visible)', reds >= 5 and blues >= 5, (reds, blues))
    box = page.locator('#b').bounding_box()
    page.mouse.move(box['x'] + box['width'] * 0.45, box['y'] + box['height'] * 0.5)
    page.mouse.move(box['x'] + box['width'] * 0.5, box['y'] + box['height'] * 0.5, steps=4)
    page.wait_for_timeout(600)
    strength = page.evaluate('im.state.program.uniforms.uStrength.value')
    mouse = page.evaluate('Array.from(im.state.program.uniforms.uMouse.value)')
    si2 = page.evaluate('T.sample(im)')
    check('pointer hover raises uStrength and moves uMouse', strength > 0.9 and abs(mouse[0] - 0.5) < 0.05,
          (strength, mouse))
    check('pointer distortion changes image pixels', si2 != si)
    page.mouse.move(5, 690)
    page.wait_for_timeout(1500)  # easing is per frame; SwiftShader renders three canvases slowly
    check('pointer leave eases uStrength back to 0',
          page.evaluate('im.state.program.uniforms.uStrength.value') < 0.05)

    sc = page.evaluate('T.sample(cu)')
    center = sc[12 * 4:12 * 4 + 4]
    corner = sc[0:4]
    check('cube: centre pixel is the orange cube, corner is transparent',
          center[0] > center[1] > center[2] and center[3] == 255 and corner[3] == 0, (center, corner))
    page.wait_for_timeout(300)
    check('cube pixels change between frames (rotation)', page.evaluate('T.sample(cu)') != sc)

    page.evaluate('g.destroy(); im.destroy(); cu.destroy()')
    state = page.evaluate("""() => [
      document.querySelectorAll('canvas').length,
      g.gl.isContextLost(), im.gl.isContextLost(), cu.gl.isContextLost(),
      g.running || im.running || cu.running]""")
    check('destroy removes canvases, loses contexts, stops loops', state == [0, True, True, True, False], state)
    t5 = page.evaluate('g.state.program.uniforms.uTime.value')
    page.evaluate("""() => {
      document.getElementById('a').style.width = '500px';
      document.getElementById('b').dispatchEvent(new PointerEvent('pointermove', {clientX: 10, clientY: 10}));
      document.dispatchEvent(new Event('visibilitychange'));
    }""")
    page.wait_for_timeout(300)
    check('after destroy: no restart on resize, pointer or visibility events',
          page.evaluate('g.running || im.running') is False
          and page.evaluate('g.state.program.uniforms.uTime.value') == t5
          and page.evaluate('im.state.program.uniforms.uStrength.value') < 0.05)
    check('no console errors/warnings or page errors (normal run)', not errors, errors[:5])
    ctx.close()


def reduced_run(browser, url):
    ctx, page, errors = open_page(browser, url, 'reduced', reduced_motion='reduce')
    page.evaluate("""() => {
      window.g = T.mountGradient(document.getElementById('a'));
      window.im = T.mountImage(document.getElementById('b'), 'photo.png');
      window.cu = T.mountCube(document.getElementById('c'));
    }""")
    page.wait_for_timeout(500)
    check('reduced motion: no loop runs', page.evaluate('!g.running && !im.running && !cu.running'))
    check('reduced motion: uTime stays 0', page.evaluate('g.state.program.uniforms.uTime.value') == 0)
    ok, _ = shot_varied(page, '#a')
    check('reduced motion: still gradient frame is drawn (screenshot not blank)', ok)
    page.wait_for_function('im.state.program.uniforms.uImage.value.image', timeout=5000)
    page.wait_for_timeout(200)
    _, im = shot_varied(page, '#b')
    colors = pixels(im)
    check('reduced motion: image still frame shows the photo after load',
          any(c[0] > 180 and c[2] < 90 for c in colors) and any(c[2] > 180 and c[0] < 90 for c in colors))
    box = page.locator('#b').bounding_box()
    page.mouse.move(box['x'] + 300, box['y'] + 150, steps=5)
    page.wait_for_timeout(300)
    check('reduced motion: pointer does not start the distortion',
          page.evaluate('im.state.program.uniforms.uStrength.value') == 0 and not page.evaluate('im.running'))
    page.evaluate('g.destroy(); im.destroy(); cu.destroy()')
    check('no console errors/warnings or page errors (reduced motion)', not errors, errors[:5])
    ctx.close()


def fallback_run(browser, url):
    ctx = browser.new_context()
    ctx.add_init_script("""
      const orig = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function (type, ...rest) {
        if (String(type).startsWith('webgl') || type === 'experimental-webgl') return null;
        return orig.call(this, type, ...rest);
      };""")
    page = ctx.new_page()
    errors = []
    page.on('console', lambda m: errors.append(m.text) if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    page.wait_for_function('window.T')
    r = page.evaluate("""() => {
      const el = document.getElementById('a');
      const v = T.mountGradient(el);
      return [v === null, el.classList.contains('no-webgl'), el.querySelectorAll('canvas').length];
    }""")
    check('no WebGL: mount returns null, adds .no-webgl, adds no canvas', r == [True, True, 0], r)
    check('no WebGL: no console errors or page errors', not errors, errors[:5])
    ctx.close()


def main():
    extract()
    bundle()
    srv, url = serve()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chromium', headless=True,
                                    args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        normal_run(browser, url)
        reduced_run(browser, url)
        fallback_run(browser, url)
        browser.close()
    srv.shutdown()
    failed = sum(1 for _, ok in results if not ok)
    print(f'\nogl: {len(results)} checks, {failed} failed')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
