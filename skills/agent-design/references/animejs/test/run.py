"""Run every code example of the animejs skill in headless Chromium and check that each one changed something.

Usage: python -X utf8 run.py [path/to/anime.esm.js]
The bundle path can also come from the ANIMEJS_BUNDLE environment variable. Default: the lab install next to
this skill folder (lab16/node_modules/animejs/dist/bundles/anime.esm.js).
"""
import functools
import http.server
import json
import os
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
DEFAULT_BUNDLE = HERE.parents[2] / 'lab16' / 'node_modules' / 'animejs' / 'dist' / 'bundles' / 'anime.esm.js'
BUNDLE = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('ANIMEJS_BUNDLE', DEFAULT_BUNDLE)).resolve()
VERBOSE = os.environ.get('VERBOSE') == '1'


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves test/ and maps /anime.esm.js to the installed bundle."""

    def translate_path(self, path):
        if path.split('?')[0] == '/anime.esm.js':
            return str(BUNDLE)
        return super().translate_path(path)

    def guess_type(self, path):
        return 'text/javascript' if str(path).endswith('.js') else super().guess_type(path)

    def log_message(self, *args):
        pass


def serve():
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=str(HERE)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def num(v):
    return float(v)


def is_identity(t):
    return t in ('none', '', 'matrix(1, 0, 0, 1, 0, 0)')


class Checks:
    def __init__(self, label):
        self.label, self.total, self.failed = label, 0, []

    def ok(self, name, cond, detail=''):
        self.total += 1
        if not cond:
            self.failed.append(f'{name}: {detail}')
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f' -> {detail}' if (not cond or VERBOSE) else ''))


def run(browser, base, reduced):
    label = 'reduced-motion' if reduced else 'default'
    print(f'\n== {label} ==')
    c = Checks(label)
    ctx = browser.new_context(viewport={'width': 1024, 'height': 700}, reduced_motion='reduce' if reduced else 'no-preference')
    page = ctx.new_page()
    errors = []
    page.on('console', lambda m: errors.append(f'console.{m.type}: {m.text}') if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.goto(base + '/demo.html')
    page.wait_for_function('window.ready === true', timeout=10000)
    ev = lambda name: page.evaluate(f'window.ex.{name}()')

    r = ev('animate')
    c.ok('animate: transform changed', r['before'] != r['after'] and not is_identity(r['after']), r)
    c.ok('animate: x reached 240px', r['x'] == '240px', r)
    c.ok('animate: opacity ended at 1', num(r['opacity']) == 1, r)
    c.ok('animate: duration 800', r['duration'] == 800, r)

    r = ev('timeline')
    c.ok('timeline: duration > 0 (600 + 300 + 600 = 1500)', r['duration'] == 1500, r)
    c.ok('timeline: label cta at 900', r['labels'].get('cta') == 900, r)
    c.ok('timeline: last child finished', num(r['ctaOpacity']) == 1 and num(r['titleOpacity']) == 1, r)

    r = ev('stagger')
    c.ok('stagger: cells at different scales mid-way', r['midDistinct'] > 3, r)
    c.ok('stagger: rotate range -20deg..20deg', r['firstRotate'] == '-20deg' and r['lastRotate'] == '20deg', r)
    c.ok('stagger: cells end at scale 1', num(r['endScale']) == 1, r)

    r = ev('easings')
    c.ok('spring: duration comes from the spring', r['springDuration'] > 0, r)
    c.ok('spring: settles at scale 1', abs(num(r['chipScale']) - 1) < 0.001, r)
    c.ok('easings: string, cubicBezier, steps all reach 20', all(abs(num(x) - 20) < 0.001 for x in r['xs']), r)

    r = ev('scroll')
    c.ok('scroll: bar at 0 before scrolling', num(r['barBefore']) < 0.05, r)
    c.ok('scroll: reveal hidden before scrolling', num(r['revealBefore']) == 0, r)
    # enter 'top top' .. leave 'bottom bottom': 3000px article, 700px viewport -> half way at top + 1150
    page.mouse.wheel(0, 1200)
    page.wait_for_timeout(300)
    page.evaluate('window.scrollTo(0, window.__articleTop + 1150)')
    r2 = ev('scrollAfter')
    c.ok('scroll: sync bar at about 0.5 half way through the article', abs(num(r2['barAfter']) - 0.5) < 0.03, {**r, **r2})
    c.ok('scroll: reveal still hidden above its threshold', num(r2['revealAfter']) == 0, r2)
    page.evaluate("document.querySelector('.reveal').scrollIntoView({ block: 'center' })")
    r3 = ev('scrollAfter')
    c.ok('scroll: reveal played after entering', num(r3['revealAfter']) == 1, r3)
    page.evaluate('window.scrollTo(0, 0)')
    page.wait_for_timeout(300)
    back = page.evaluate("window.ex.scrollAfter()")
    c.ok('scroll: sync bar follows scroll back up', num(back['barAfter']) < 0.05, back)
    c.ok('scroll: repeat:false keeps the reveal shown', num(back['revealAfter']) == 1, back)

    r = ev('split')
    c.ok('split: chars produced', r['chars'] == len('Splitthisheadline'), r)
    c.ok('split: words produced', r['words'] == 3, r)
    c.ok('split: revert restores original HTML', r['restored'], r)

    r = ev('svg')
    c.ok('svg draw: draw attribute ended at 0 1', r['drawAttr'] == '0 1', r)
    c.ok('svg morph: d attribute changed', r['dAfter'] != r['dBefore'], r)
    c.ok('svg motion path: dot moved', bool(r['dotTransform']) and not is_identity(r['dotTransform']), r)

    r = ev('drag')
    c.ok('drag: starts at x 0', r['x'] == 0, r)
    page.mouse.move(r['cx'], r['cy'])
    page.mouse.down()
    for i in range(1, 11):
        page.mouse.move(r['cx'] + i * 11, r['cy'] + i * 3)
        page.wait_for_timeout(16)
    page.mouse.up()
    r2 = ev('dragAfter')
    c.ok('drag: knob moved on x', r2['x'] > 40, r2)
    c.ok('drag: y locked by y:false', r2['y'] == 0, r2)
    c.ok('drag: snapped to 20px steps', r2['snapped'], r2)
    c.ok('drag: onDrag ran', r2['label'].isdigit() and int(r2['label']) > 0, r2)

    r = ev('layout')
    c.ok('layout: update returned a timeline with duration', r['tlDuration'] > 0, r)
    c.ok('layout: element moved with the CSS translate property mid-way', r['midTranslate'] not in ('none', '0px'), r)
    c.ok('layout: DOM change applied and element moved', r['isList'] and r['moved'] > 5, r)

    r = ev('waapi')
    c.ok('waapi: native Web Animations used', r['isNative'], r)
    c.ok('waapi: opacity ended at 1', num(r['opacity']) == 1, r)

    r = ev('scope')
    if reduced:
        c.ok('scope (reduced): reduce matched', r['during']['matches'].get('reduce') is True, r)
        c.ok('scope (reduced): no movement, fade only', num(r['during']['x']) == 0 and num(r['during']['opacity']) == 1, r)
    else:
        c.ok('scope: reduce not matched', r['during']['matches'].get('reduce') is False, r)
        c.ok('scope: box moved 200px (wide viewport)', num(r['during']['x']) == 200, r)
    if not reduced:
        # flip the OS setting while the page is open: the scope refreshes and re-runs add() with reduce = true
        page.emulate_media(reduced_motion='reduce')
        live = ev('scopeNow')
        c.ok('scope: live switch to reduced motion re-ran add() (x back to 0, still visible)',
             live['matches'].get('reduce') is True and num(live['x']) == 0 and num(live['opacity']) == 1, live)
        page.emulate_media(reduced_motion='no-preference')
    r = ev('scopeRevert')
    c.ok('scope: revert removed inline styles', r['afterRevertInline'] == '', r)

    r = ev('revert')
    c.ok('revert: styles changed mid-animation', r['mid'] != r['inlineBefore'], r)
    c.ok('revert: original inline style restored', r['afterRevert'] == r['inlineBefore'], r)
    c.ok('revert: original inline style restored (opacity .5, no transform)', r['inlineBefore'] == 'opacity: 0.5;', r)
    c.ok('cancel: animation stopped mid-way', r['cancelled']['isCancelled'] and 0 < num(r['cancelled']['x']) < 100, r)
    c.ok('utils.set: opacity applied', num(r['setOpacity']) == 0.5, r)

    c.ok('no console errors, warnings or page errors', not errors, errors)
    ctx.close()
    return c


def main():
    if not BUNDLE.is_file():
        sys.exit(f'bundle not found: {BUNDLE}')
    httpd = serve()
    base = f'http://127.0.0.1:{httpd.server_address[1]}'
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chromium', headless=True)
        results = [run(browser, base, False), run(browser, base, True)]
        browser.close()
    httpd.shutdown()
    total = sum(r.total for r in results)
    failed = [f'{r.label}: {f}' for r in results for f in r.failed]
    print(f'\n{total} checks, {len(failed)} failed')
    for f in failed:
        print('  ' + f)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
