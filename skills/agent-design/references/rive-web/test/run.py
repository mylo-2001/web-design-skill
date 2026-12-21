"""Runs every vanilla `// ex:` code block of ../SKILL.md in headless Chromium and checks real effects.

Usage: python -X utf8 run.py [path-to-lab]
The lab folder must hold node_modules/@rive-app/canvas (2.61.0) and assets/*.riv (see README in the report).
Nothing is fetched from the network: every request that leaves 127.0.0.1 is aborted and counted.
"""
import http.server, threading, os, re, sys, json, struct, zlib
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = next(p for p in (os.path.join(HERE, "..", "SKILL.md"), os.path.join(HERE, "..", "guide.md")) if os.path.exists(p))
LAB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "lab16")
PKG = os.path.join(LAB, "node_modules", "@rive-app", "canvas")
ASSETS = os.path.join(LAB, "assets")
RATING = os.path.join(ASSETS, "rating_animation.riv")
CARD = os.path.join(ASSETS, "data_bind_runtime_test.riv")
for f in (os.path.join(PKG, "rive.js"), RATING, CARD):
    if not os.path.exists(f):
        sys.exit(f"missing {f}")

# ---------- extract the examples from SKILL.md ----------
md = open(SKILL, encoding="utf-8").read()
EX = {}
for lang, body in re.findall(r"```(\w+)\n(.*?)```", md, re.S):
    m = re.match(r"// ex:([\w-]+)\n", body)
    if lang == "js" and m:
        EX[m.group(1)] = body
HTML_BLOCKS = [b for lang, b in re.findall(r"```(\w+)\n(.*?)```", md, re.S) if lang == "html"]
CSP_OK = re.search(r"`(default-src 'self'; script-src[^`]*)`", md).group(1)

# The data-binding sample names its properties differently; map the skill's readable names onto it.
BINDING_NAMES = {'"title"': '"outer"', '"badge/label"': '"vm2/vm3/inner"', '"Card"': '"vm1"'}

def to_script(ex_id, subst=None):
    code = EX[ex_id]
    # ES imports -> the UMD global; `var` so several blocks can share one page
    code = re.sub(r'import \{([^}]*)\} from "@rive-app/canvas";', r"var {\1} = rive;", code)
    for a, b in (subst or {}).items():
        code = code.replace(a, b)
    return code

def png_1x1():
    raw = b"\x00\xff\xff\xff\xff"
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

# ---------- local server ----------
SCRIPTS = {}   # url path -> js
PAGES = {}     # url path -> (html, csp or None)
HITS = {}

class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def send(self, code, body, ctype, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        p = self.path.split("?")[0]
        HITS[p] = HITS.get(p, 0) + 1
        files = {
            "/vendor/rive.js": (os.path.join(PKG, "rive.js"), "text/javascript"),
            "/rive/rive.wasm": (os.path.join(PKG, "rive.wasm"), "application/wasm"),
            "/rive/rive_fallback.wasm": (os.path.join(PKG, "rive_fallback.wasm"), "application/wasm"),
            "/rive/rating.riv": (RATING, "application/octet-stream"),
            "/rive/card.riv": (CARD, "application/octet-stream"),
        }
        if p in files:
            fp, ct = files[p]
            return self.send(200, open(fp, "rb").read(), ct)
        if p == "/img/rating-still.png":
            return self.send(200, png_1x1(), "image/png")
        if p == "/favicon.ico":
            return self.send(204, b"", "image/x-icon")
        if p in SCRIPTS:
            return self.send(200, SCRIPTS[p].encode(), "text/css" if p.endswith(".css") else "text/javascript")
        if p in PAGES:
            html, csp = PAGES[p]
            return self.send(200, html.encode(), "text/html; charset=utf-8",
                             {"Content-Security-Policy": csp} if csp else None)
        self.send(404, b"not found", "text/plain")

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_address[1]}"

CSP_CSS = ".rive-box{position:relative;width:min(100%,480px);aspect-ratio:1}#rating{width:100%;height:100%;display:block}"

def page(name, body, scripts, csp=None):
    """scripts: list of (ex_id, subst) or raw JS strings; all served as external files (CSP-safe)."""
    tags = ['<script src="/vendor/rive.js"></script>']
    for i, s in enumerate(scripts):
        url = f"/js/{name}-{i}.js"
        SCRIPTS[url] = to_script(*s) if isinstance(s, tuple) else s
        tags.append(f'<script src="{url}"></script>')
    if csp:  # the policy forbids inline styles: same rules from an external sheet
        body = re.sub(r' style="[^"]*"', "", body)
        SCRIPTS["/css/csp.css"] = CSP_CSS
        head = '<link rel="stylesheet" href="/css/csp.css">'
    else:
        head = "<style>body{margin:0}</style>"
    PAGES[f"/{name}.html"] = (
        "<!doctype html><html><head><meta charset=utf-8><title>t</title>" + head + "</head><body>"
        + body + "\n" + "\n".join(tags) + "</body></html>", csp)
    return f"{BASE}/{name}.html"

# ---------- check bookkeeping ----------
RESULTS = []
def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

SIG = """(sel) => { const c = document.querySelector(sel); if (!c || !c.width || !c.height) return [0, 0];
  const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let h = 0, n = 0;
  for (let i = 0; i < d.length; i += 4) { h = (h * 31 + d[i] + d[i+1]*3 + d[i+2]*7 + d[i+3]*11) >>> 0; if (d[i+3]) n++; }
  return [h, n]; }"""
COUNTER = """(name) => { window.__adv = 0; (0, eval)(name).on(rive.EventType.Advance, () => window.__adv++); }"""

def watch(pg, allow=()):
    errs, warns, external = [], [], []
    errs_allowed = []
    def on_console(m):
        if m.type == "error" and any(a in m.text for a in allow):
            errs_allowed.append(m.text[:200])
        elif m.type == "error":
            errs.append(m.text[:200])
        elif m.type == "warning":
            warns.append(m.text[:120])
    pg.on("console", on_console)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def route(r):
        if r.request.url.startswith(BASE):
            return r.continue_()
        external.append(r.request.url)
        r.abort()
    pg.route("**/*", route)
    watch.allowed = errs_allowed
    return errs, warns, external

def wait_ready(pg, expr, timeout=15000):
    # Polls with page.evaluate (DevTools protocol) instead of wait_for_function, which evaluates a string in the
    # page and would itself trip a CSP without 'unsafe-eval'.
    for _ in range(timeout // 100):
        try:
            if pg.evaluate(f"() => {{ try {{ return !!({expr}); }} catch (e) {{ return false; }} }}"):
                return True
        except Exception:
            pass
        pg.wait_for_timeout(100)
    return False

# ---------- fixtures composed from the skill's HTML blocks ----------
box_html = HTML_BLOCKS[0]       # section 3: container, canvas, fallback image
a11y_html = HTML_BLOCKS[1]      # section 7: canvas attributes and the two paragraphs
a11y_canvas = re.search(r"<canvas[^>]*>", a11y_html, re.S).group(0)
a11y_attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', a11y_canvas))
a11y_rest = re.sub(r"<canvas.*?</canvas>", "", a11y_html, flags=re.S)
APPLY_A11Y = "(() => { const c = document.getElementById('rating'); const a = %s;\n" \
             "  for (const k in a) if (k !== 'id') c.setAttribute(k, a[k]); })();" % json.dumps(a11y_attrs)
RATING_BODY = box_html + a11y_rest + '<div style="height:3000px"></div>'

all_warnings = set()
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chromium", headless=True,
                                args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])

    # ===== A. main rating page: wasm, load, events, inputs, keys, resize, offscreen, cleanup =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700}, device_scale_factor=2)
    pg = ctx.new_page()
    errs, warns, external = watch(pg)
    pg.goto(page("rating", RATING_BODY, [APPLY_A11Y, ("wasm",), ("load",)]))
    ok = wait_ready(pg, "document.getElementById('rating').dataset.ready === 'true'")
    check("load: onLoad ran (dataset.ready)", ok)
    check("wasm: served from /rive/rive.wasm once", HITS.get("/rive/rive.wasm") == 1, f"hits={HITS.get('/rive/rive.wasm')}")
    check("wasm: fallback not needed", HITS.get("/rive/rive_fallback.wasm", 0) == 0)
    pg.wait_for_timeout(400)
    sig0 = pg.evaluate(SIG, "#rating")
    w = pg.evaluate("[rating.width, rating.height, rating.clientWidth, rating.clientHeight]")
    check("load: canvas is not blank", sig0[1] > 1000, f"opaque px={sig0[1]}")
    check("load: drawing surface = CSS size x DPR 2", w[0] == w[2] * 2 and w[1] == w[3] * 2, str(w))
    check("load: fallback image stays hidden", pg.evaluate("document.getElementById('rating-fallback').hidden"))
    info = pg.evaluate("({ab: r.activeArtboard, sms: r.stateMachineNames, playing: r.isPlaying, fit: r.layout.fit})")
    check("load: artboard + state machine selected and playing",
          info["ab"] == "New Artboard" and "State Machine 1" in info["sms"] and info["playing"] and info["fit"] == "contain",
          json.dumps(info))
    check("a11y: canvas has role/label/tabindex from the skill's markup",
          pg.evaluate("rating.getAttribute('role')") == "slider" and pg.evaluate("rating.tabIndex") == 0
          and pg.evaluate("!!rating.getAttribute('aria-label')"))

    pg.add_script_tag(content=to_script("legacy"))
    pg.wait_for_timeout(900)
    sig1 = pg.evaluate(SIG, "#rating")
    check("inputs: rating input found and set to 4", pg.evaluate("ratingInput && ratingInput.value") == 4)
    check("inputs: setting the input changes the drawing", sig1[0] != sig0[0] and sig1[1] > 1000)
    check("events: Rive Event updated the status text", pg.evaluate("document.getElementById('rating-status').textContent") == "Rated 4 of 5",
          pg.evaluate("document.getElementById('rating-status').textContent"))
    # pointer: click across the left part of the canvas until a different rating event arrives
    box = pg.locator("#rating").bounding_box()
    got = None
    for fx in (0.07, 0.12, 0.17, 0.22, 0.27):
        pg.mouse.click(box["x"] + box["width"] * fx, box["y"] + box["height"] / 2)
        pg.wait_for_timeout(250)
        t = pg.evaluate("document.getElementById('rating-status').textContent")
        if t != "Rated 4 of 5":
            got = t
            break
    check("events: a pointer click on a star fires a Rive Event", bool(got and got.startswith("Rated ")), str(got))

    pg.add_script_tag(content=to_script("keys"))
    pg.evaluate("stars.value = 4")
    pg.wait_for_timeout(500)
    sigk0 = pg.evaluate(SIG, "#rating")
    pg.focus("#rating")
    pg.keyboard.press("ArrowLeft")
    pg.wait_for_timeout(700)
    sigk1 = pg.evaluate(SIG, "#rating")
    st = pg.evaluate("[stars.value, rating.getAttribute('aria-valuenow'), rating.getAttribute('aria-valuetext'), "
                     "document.getElementById('rating-status').textContent, document.activeElement === rating]")
    check("keys: ArrowLeft lowers the input 4 -> 3 and updates ARIA", st[:3] == [3, "3", "3 of 5 stars"] and st[4], str(st))
    check("keys: the key press changes the drawing", sigk1[0] != sigk0[0])
    check("keys: the status live region follows (via the Rive Event)", st[3] == "Rated 3 of 5", st[3])
    pg.keyboard.press("ArrowRight"); pg.keyboard.press("ArrowRight"); pg.keyboard.press("ArrowRight")
    check("keys: value is clamped at 5", pg.evaluate("stars.value") == 5)

    pg.add_script_tag(content=to_script("resize"))
    pg.add_script_tag(content=to_script("offscreen"))
    pg.evaluate("document.querySelector('.rive-box').style.width = '240px'")
    pg.wait_for_timeout(600)
    w2 = pg.evaluate("[rating.width, rating.clientWidth]")
    s2 = pg.evaluate(SIG, "#rating")
    check("resize: ResizeObserver resized the drawing surface to 240 x 2", w2 == [480, 240], str(w2))
    check("resize: still drawn after resize", s2[1] > 1000, str(s2))
    cdp = ctx.new_cdp_session(pg)
    cdp.send("Emulation.setDeviceMetricsOverride", {"width": 800, "height": 700, "deviceScaleFactor": 1, "mobile": False})
    pg.wait_for_timeout(500)
    # Headless Chromium does not fire media-query 'change' for an emulated DPR switch, so the harness fires the
    # event the browser would send on the query the example armed, then checks the example's own handler.
    armed = pg.evaluate("dprQuery.media")
    pg.evaluate("dprQuery.dispatchEvent(new Event('change'))")
    pg.wait_for_timeout(300)
    w3 = pg.evaluate("[rating.width, devicePixelRatio, dprQuery.media]")
    check("resize: pixel-ratio change 2 -> 1 (change event simulated) re-sizes and re-arms",
          w3[:2] == [240, 1] and armed == "(resolution: 2dppx)" and w3[2] == "(resolution: 1dppx)", f"{armed} -> {w3}")
    cdp.send("Emulation.clearDeviceMetricsOverride")
    pg.wait_for_timeout(300)

    pg.evaluate(COUNTER, "r")
    pg.wait_for_timeout(400)
    on_screen = pg.evaluate("window.__adv")
    pg.evaluate("window.scrollTo(0, 2500)")
    pg.wait_for_timeout(400)
    pg.evaluate("window.__adv = 0")
    pg.wait_for_timeout(500)
    off = pg.evaluate("window.__adv")
    pg.evaluate("window.scrollTo(0, 0)")
    pg.wait_for_timeout(400)
    pg.evaluate("window.__adv = 0")
    pg.wait_for_timeout(500)
    back = pg.evaluate("window.__adv")
    check("offscreen: frames advance while visible", on_screen > 5, f"adv={on_screen}")
    check("offscreen: no frames while scrolled out of view", off == 0, f"adv={off}")
    check("offscreen: frames resume when back in view", back > 5, f"adv={back}")

    pg.add_script_tag(content=to_script("cleanup"))
    pg.evaluate("teardownRating()")
    pg.evaluate("window.__adv = 0")
    pg.wait_for_timeout(500)
    check("cleanup: render loop stopped", pg.evaluate("window.__adv") == 0)
    check("cleanup: instance released (stateMachineInputs -> null)", pg.evaluate("r.stateMachineInputs('State Machine 1') == null"))
    # SPA cycle: same canvas, 25 create/cleanup rounds; wasm heap must stop growing after warm-up
    heap = pg.evaluate("""async () => {
      const rc = await rive.RuntimeLoader.awaitInstance(); const sizes = [];
      for (let i = 0; i < 25; i++) {
        await new Promise((res, rej) => { const x = new rive.Rive({ src: '/rive/rating.riv', canvas: rating,
          stateMachine: 'State Machine 1', autoplay: true,
          onLoad: () => { x.resizeDrawingSurfaceToCanvas(); setTimeout(() => { x.cleanup(); res(); }, 30); },
          onLoadError: rej }); });
        sizes.push(rc.HEAPU8.length);
      }
      return sizes; }""")
    check("cleanup: 25 create/cleanup cycles do not grow the wasm heap after warm-up",
          heap[5] == heap[-1], f"heap after 5: {heap[5]}, after 25: {heap[-1]}")
    pg.wait_for_timeout(200)
    check("page A: no console errors or page errors", not errs, "; ".join(errs[:3]))
    check("page A: no request left 127.0.0.1 (self-hosted wasm, no CDN)", not external, ", ".join(external[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== B. load error path =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700})
    pg = ctx.new_page()
    errs, warns, external = watch(pg, allow=("404", "Failed to load resource", "missing.riv", "Problem loading file"))
    pg.goto(page("missing", RATING_BODY, [("wasm",), ("load", {'"/rive/rating.riv"': '"/rive/missing.riv"'})]))
    ok = wait_ready(pg, "document.getElementById('rating-fallback').hidden === false", 10000)
    check("load error: onLoadError hides the canvas and shows the fallback image",
          ok and pg.evaluate("rating.hidden"))
    check("load error: no unexpected errors", not errs, "; ".join(errs[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== C. data binding with autoBind =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700})
    pg = ctx.new_page()
    errs, warns, external = watch(pg)
    body = ('<canvas id="card" style="width:300px;height:300px"></canvas>'
            '<canvas id="card-ref" style="width:300px;height:300px"></canvas><p id="card-title"></p>')
    ref = ("var ref = new rive.Rive({src:'/rive/card.riv', canvas: document.getElementById('card-ref'), "
           "stateMachine:'State Machine 1', autoplay:true, autoBind:true, onLoad: () => ref.resizeDrawingSurfaceToCanvas()});")
    pg.goto(page("binding", body, [("wasm",), ref, ("binding", BINDING_NAMES)]))
    ok = wait_ready(pg, "card.viewModelInstance && ref.viewModelInstance")
    pg.wait_for_timeout(600)
    vals = pg.evaluate("[card.viewModelInstance.viewModelName, card.viewModelInstance.string('outer').value, "
                       "card.viewModelInstance.string('vm2/vm3/inner').value, ref.viewModelInstance.string('outer').value]")
    check("binding: autoBind gives the default instance; string + nested path set", ok and vals[:3] == ["vm1", "Hello from the page", "New"], str(vals))
    sc, sr = pg.evaluate(SIG, "#card"), pg.evaluate(SIG, "#card-ref")
    check("binding: bound values change the drawing (vs an unchanged reference)", sc[0] != sr[0] and sc[1] > 100, f"{sc} vs {sr}")
    pg.evaluate("card.viewModelInstance.string('outer').value = 'Changed again'")
    pg.wait_for_timeout(500)
    check("binding: .on() observer fires; mirror reads .value",
          pg.evaluate("document.getElementById('card-title').textContent") == "Changed again",
          pg.evaluate("document.getElementById('card-title').textContent"))
    check("binding: second change redraws", pg.evaluate(SIG, "#card")[0] != sc[0])
    check("binding: no console errors", not errs, "; ".join(errs[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== D. manual binding =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700})
    pg = ctx.new_page()
    errs, warns, external = watch(pg)
    body = ('<canvas id="card2" style="width:300px;height:300px"></canvas>'
            '<canvas id="card-ref" style="width:300px;height:300px"></canvas>')
    pre = ("var card2 = new rive.Rive({src:'/rive/card.riv', canvas: document.getElementById('card2'), "
           "stateMachine:'State Machine 1', autoplay:true, onLoad: () => { card2.resizeDrawingSurfaceToCanvas(); window.card2Ready = true; }});"
           "var ref = new rive.Rive({src:'/rive/card.riv', canvas: document.getElementById('card-ref'), "
           "stateMachine:'State Machine 1', autoplay:true, autoBind:true, onLoad: () => ref.resizeDrawingSurfaceToCanvas()});")
    pg.goto(page("manual", body, [("wasm",), pre]))
    wait_ready(pg, "window.card2Ready && ref.viewModelInstance")
    check("binding-manual: no instance bound before bindViewModelInstance", pg.evaluate("card2.viewModelInstance") is None)
    pg.add_script_tag(content=to_script("binding-manual", BINDING_NAMES))
    pg.wait_for_timeout(600)
    v = pg.evaluate("card2.viewModelInstance && card2.viewModelInstance.string('outer').value")
    check("binding-manual: instance bound and value set", v == "Bound by hand", str(v))
    s1, sr = pg.evaluate(SIG, "#card2"), pg.evaluate(SIG, "#card-ref")
    check("binding-manual: drawing differs from the reference", s1[0] != sr[0] and s1[1] > 100)
    check("binding-manual: no console errors", not errs, "; ".join(errs[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== E. reduced motion =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700}, reduced_motion="reduce")
    pg = ctx.new_page()
    errs, warns, external = watch(pg)
    pg.goto(page("calm", '<canvas id="calm" style="width:300px;height:300px"></canvas>', [("wasm",), ("reduced-motion",)]))
    wait_ready(pg, "(() => { try { return calm.contents.artboards.length > 0; } catch (e) { return false; } })()")
    pg.wait_for_timeout(500)
    pg.evaluate(COUNTER, "calm")
    pg.wait_for_timeout(500)
    s = pg.evaluate(SIG, "#calm")
    check("reduced-motion: no autoplay under prefers-reduced-motion", pg.evaluate("calm.isPaused") and pg.evaluate("window.__adv") == 0)
    check("reduced-motion: first frame is still drawn", s[1] > 1000, str(s))
    pg.emulate_media(reduced_motion="no-preference")
    pg.wait_for_timeout(500)
    check("reduced-motion: plays when the preference is turned off", pg.evaluate("calm.isPlaying") and pg.evaluate("window.__adv") > 3)
    pg.emulate_media(reduced_motion="reduce")
    pg.wait_for_timeout(200)
    check("reduced-motion: pauses again when turned back on", pg.evaluate("calm.isPaused"))
    check("reduced-motion: no console errors", not errs, "; ".join(errs[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== F. shared RiveFile =====
    ctx = browser.new_context(viewport={"width": 900, "height": 700})
    pg = ctx.new_page()
    errs, warns, external = watch(pg)
    before = HITS.get("/rive/rating.riv", 0)
    body = "".join(f'<canvas class="rating-card" id="c{i}" style="width:200px;height:200px"></canvas>' for i in range(3))
    pg.goto(page("shared", body, [("wasm",), ("shared",)]))
    ok = wait_ready(pg, "cards.length === 3 && cards.every(c => c.isPlaying)")
    pg.wait_for_timeout(500)
    sigs = [pg.evaluate(SIG, f"#c{i}") for i in range(3)]
    check("shared: three canvases from one RiveFile, all drawn", ok and all(s[1] > 1000 for s in sigs), str(sigs))
    check("shared: the .riv was fetched once", HITS.get("/rive/rating.riv", 0) - before == 1, str(HITS.get("/rive/rating.riv", 0) - before))
    pg.evaluate("teardownCards()")
    pg.wait_for_timeout(300)
    check("shared: teardown releases every instance", pg.evaluate("cards.every(c => c.stateMachineInputs('State Machine 1') == null)"))
    check("shared: no console errors", not errs, "; ".join(errs[:3]))
    all_warnings.update(warns)
    ctx.close()

    # ===== G. CSP from the skill (positive) and without 'wasm-unsafe-eval' (negative control) =====
    for label, csp, expect in (("csp: skill policy loads", CSP_OK, True),
                               ("csp: control without 'wasm-unsafe-eval' fails", CSP_OK.replace(" 'wasm-unsafe-eval'", ""), False)):
        ctx = browser.new_context(viewport={"width": 800, "height": 700})
        pg = ctx.new_page()
        errs, warns, external = watch(pg)
        name = "csp-ok" if expect else "csp-bad"
        pg.goto(page(name, RATING_BODY, [("wasm",), ("load",)], csp=csp))
        ok = wait_ready(pg, "document.getElementById('rating').dataset.ready === 'true'", 8000)
        fallback = pg.evaluate("!document.getElementById('rating-fallback').hidden")
        if expect:
            check(label, ok and pg.evaluate(SIG, "#rating")[1] > 1000 and not errs, "; ".join(errs[:2]))
        else:
            check(label, not ok, f"fallback shown={fallback}; first error: {(errs or ['-'])[0][:120]}")
        ctx.close()

    # ===== H. claims made in prose =====
    ctx = browser.new_context(viewport={"width": 800, "height": 700})
    pg = ctx.new_page()
    errs, warns, external = watch(pg, allow=("Could not find a View Model",))
    pg.goto(page("prose", '<canvas id="s" style="width:300px;height:300px"></canvas>', [("wasm",),
        "var st = new rive.Rive({src:'/rive/rating.riv', canvas: document.getElementById('s'), stateMachine:'State Machine 1',"
        " autoplay:true, enableSettling:true, onLoad: () => st.resizeDrawingSurfaceToCanvas()});"]))
    settled = wait_ready(pg, "st.isSettled === true", 6000)
    check("prose: enableSettling settles an idle state machine (isSettled)", settled)
    pg.evaluate("st.stateMachineInputs('State Machine 1')[0].value = 2")
    pg.wait_for_timeout(50)
    woke = pg.evaluate("st.isSettled") is False
    check("prose: setting an input wakes a settled instance", woke)
    pre_load = pg.evaluate("""() => { const x = new rive.Rive({src:'/rive/rating.riv', canvas: document.createElement('canvas'),
        stateMachine:'State Machine 1'}); const v = x.stateMachineInputs('State Machine 1'); x.cleanup(); return v === undefined; }""")
    check("prose: stateMachineInputs() is undefined before load", pre_load)
    pg.evaluate("""() => new Promise(res => { const x = new rive.Rive({src:'/rive/rating.riv', canvas: document.createElement('canvas'),
        stateMachine:'State Machine 1', autoBind: true, onLoad: () => { x.cleanup(); res(); } }); })""")
    pg.wait_for_timeout(100)
    check("prose: autoBind on a file without a view model logs a console error",
          any("Could not find a View Model" in m for m in watch.allowed))
    check("prose: page had no other errors", not errs, "; ".join(errs[:3]))
    ctx.close()
    browser.close()

srv.shutdown()
# Keep a copy of every generated page and script for inspection (they are rebuilt from SKILL.md on each run).
out = os.path.join(HERE, "generated")
os.makedirs(out, exist_ok=True)
for path, (html, csp) in PAGES.items():
    open(os.path.join(out, path.strip("/")), "w", encoding="utf-8").write(
        (f"<!-- served with Content-Security-Policy: {csp} -->\n" if csp else "") + html)
for path, js in SCRIPTS.items():
    open(os.path.join(out, path.strip("/").replace("/", "_")), "w", encoding="utf-8").write(js)
ran = {"wasm", "load", "binding", "binding-manual", "legacy", "resize", "offscreen",
       "reduced-motion", "keys", "cleanup", "shared"}
check("every // ex: block in SKILL.md was run", set(EX) == ran, f"in skill: {sorted(EX)}")
dep = sorted({w.split("]")[0] + "]" for w in all_warnings if w.startswith("[Rive:")})
print("deprecation warnings seen:", ", ".join(dep) or "none")
failed = sum(1 for _, ok, _ in RESULTS if not ok)
print(f"\n{len(RESULTS)} checks, {failed} failed")
sys.exit(1 if failed else 0)
