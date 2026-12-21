"""Runs every code block of ../SKILL.md in headless Chromium and checks that Theatre.js values really reach the page.

Usage: python -X utf8 run.py [path-to-node_modules]
Blocks tagged <!-- file: name.js --> are extracted to build/src/, bundled with esbuild and driven with Playwright.
@theatre/studio is NOT installed: the Studio UI is not tested. The saved state JSON below is written by hand to the
0.7.2 type definitions (OnDiskState in @theatre/core/dist/index.d.ts), not exported from Studio.
"""
import json
import os
import re
import subprocess
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = next(p for p in (os.path.join(HERE, '..', 'SKILL.md'), os.path.join(HERE, '..', 'guide.md')) if os.path.exists(p))
BUILD = os.path.join(HERE, 'build')
NODE_MODULES = os.path.abspath(
    sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'lab16', 'node_modules'))

results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f' -- {detail}' if detail != '' and not ok else ''))


def kf(kid, pos, value):
    return {'id': kid, 'position': pos, 'value': value, 'handles': [0.5, 1, 0.5, 0],
            'connectedRight': True, 'type': 'bezier'}


def track(name, kfs):
    return {'type': 'BasicKeyframedTrack', '__debugName': name, 'keyframes': kfs}


def make_state(sheet_name='Intro'):
    return {
        'sheetsById': {sheet_name: {
            'staticOverrides': {'byObject': {'Card': {'tint': {'r': 1, 'g': 0, 'b': 0, 'a': 1}, 'label': 'Hot'}}},
            'sequence': {
                'type': 'PositionalSequence', 'length': 2, 'subUnitsPerUnit': 30,
                'tracksByObject': {
                    'Card': {
                        'trackIdByPropPath': {'["y"]': 'tY', '["opacity"]': 'tO'},
                        'trackData': {'tY': track('Card:y', [kf('a1', 0, 40), kf('a2', 2, 0)]),
                                      'tO': track('Card:opacity', [kf('b1', 0, 0), kf('b2', 2, 1)])}},
                    'Box': {
                        'trackIdByPropPath': {'["position","x"]': 'tX'},
                        'trackData': {'tX': track('Box:x', [kf('c1', 0, 0), kf('c2', 2, 5)])}},
                }}}},
        'definitionVersion': '0.4.0',
        'revisionHistory': [],
    }


def extract():
    text = open(SKILL, encoding='utf-8').read()
    blocks = re.findall(r'<!-- file: ([\w.-]+) -->\s*```js\n(.*?)```', text, re.S)
    os.makedirs(os.path.join(BUILD, 'src'), exist_ok=True)
    for name, code in blocks:
        with open(os.path.join(BUILD, 'src', name), 'w', encoding='utf-8') as f:
            f.write(code)
    all_js = len(re.findall(r'```js\n', text))
    check(f'every js block in SKILL.md is tagged and extracted ({len(blocks)}/{all_js})', len(blocks) == all_js)
    with open(os.path.join(BUILD, 'src', 'hero-state.json'), 'w', encoding='utf-8') as f:
        json.dump(make_state(), f)
    with open(os.path.join(HERE, 'harness.js'), encoding='utf-8') as f:
        src = f.read()
    with open(os.path.join(BUILD, 'harness.js'), 'w', encoding='utf-8') as f:
        f.write(src)


def esbuild(entry, out, define):
    opts = {'entryPoints': [entry], 'bundle': True, 'format': 'iife', 'outfile': out,
            'nodePaths': [NODE_MODULES], 'logLevel': 'error', 'define': define}
    r = subprocess.run(['node', '-e', f"require('esbuild').buildSync({json.dumps(opts)})"],
                       cwd=os.path.dirname(NODE_MODULES), capture_output=True, text=True)
    return r.returncode == 0, r.stderr


def bundles():
    h = os.path.join(BUILD, 'harness.js')
    ok, err = esbuild(h, os.path.join(BUILD, 'dev.js'),
                      {'process.env.NODE_ENV': '"development"', 'import.meta.env.DEV': 'false'})
    check('bundle (NODE_ENV=development, Studio flag off) builds', ok, err[-600:])
    ok, err = esbuild(h, os.path.join(BUILD, 'prod.js'),
                      {'process.env.NODE_ENV': '"production"', 'import.meta.env.DEV': 'false'})
    check('production bundle builds without @theatre/studio installed', ok, err[-600:])
    prod = open(os.path.join(BUILD, 'prod.js'), encoding='utf-8').read() if ok else ''
    studio_import = re.search(r'(import\(|require\()\s*["\']@theatre/studio', prod)
    check('production bundle contains no @theatre/studio import (only core\'s message strings)',
          ok and not studio_import)
    ok, err = esbuild(h, os.path.join(BUILD, 'devstudio.js'),
                      {'process.env.NODE_ENV': '"development"', 'import.meta.env.DEV': 'true'})
    check('with the dev flag on, the bundler does try to load @theatre/studio (guarded import is real)',
          not ok and '@theatre/studio' in err, err[-300:])
    ok, err = esbuild(h, os.path.join(BUILD, 'noenv.js'), {'import.meta.env.DEV': 'false'})
    check('bundle without a process.env.NODE_ENV define still builds (behaviour checked in browser)', ok, err[-300:])
    for name in ('dev', 'prod', 'noenv'):
        with open(os.path.join(BUILD, f'{name}.html'), 'w', encoding='utf-8') as f:
            f.write(f"""<!doctype html><html><head><meta charset="utf-8"><link rel="icon" href="data:,"><style>
body{{margin:0}} #card{{width:200px;height:120px}} #story{{height:3000px}} #after{{height:1000px}}
</style></head><body><div id="card">card</div><section id="story"></section><div id="after"></div>
<script src="{name}.js"></script></body></html>""")


def serve():
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=BUILD))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


def open_page(browser, url, **ctx):
    context = browser.new_context(viewport={'width': 900, 'height': 700}, **ctx)
    page = context.new_page()
    errors = []
    page.on('console', lambda m: errors.append(f'{m.type}: {m.text}') if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.goto(url)
    return context, page, errors


CARD = """() => { const c = document.getElementById('card'); const m = /translateY\\(([-\\d.e]+)px\\)/.exec(c.style.transform);
  return {y: m ? +m[1] : null, opacity: +c.style.opacity, bg: c.style.backgroundColor, label: c.dataset.label,
          shadow: c.style.boxShadow, hidden: c.hidden, align: c.style.textAlign}; }"""


def defaults_run(browser, base, tag='dev'):
    ctx, page, errors = open_page(browser, base + f'{tag}.html')
    page.wait_for_function('window.T')
    page.evaluate("window.hero = T.createHero(document.getElementById('card'))")
    page.wait_for_function("document.getElementById('card').style.transform !== ''")
    c = page.evaluate(CARD)
    check(f'[{tag}] onValuesChange writes defaults to the DOM (y 40, opacity 0, tint, shadow, label, align)',
          c['y'] == 40 and c['opacity'] == 0 and c['bg'] == 'rgb(25, 89, 229)' and c['label'] == 'New'
          and '0.2' in c['shadow'] and '12px 0px' in c['shadow']
          and c['align'] == 'start' and c['hidden'] is False, c)
    info = page.evaluate("""() => ({len: T.val(hero.sheet.sequence.pointer.length),
      tint: hero.obj.value.tint.toString(), types: Object.keys(T.types).sort()})""")
    check(f'[{tag}] without state the sequence length is the 10 s default', info['len'] == 10, info)
    check(f'[{tag}] rgba toString() returns hex #1959e5', info['tint'] == '#1959e5', info)
    if tag == 'dev':
        check('types exports exactly boolean, compound, file, image, number, rgba, string, stringLiteral',
              info['types'] == ['boolean', 'compound', 'file', 'image', 'number', 'rgba', 'string', 'stringLiteral'],
              info['types'])
        # object3d.js without state: defaults reach a real OGL Transform
        r = page.evaluate("""async () => { const t = new T.Transform(); t.position.set(9, 9, 9);
          const un = T.bindObject3D(hero.sheet, 'Box', t); await new Promise(r => setTimeout(r, 100));
          un(); return [Array.from(t.position), t.rotation.y]; }""")
        check('bindObject3D writes default values into an OGL Transform', r == [[0, 0, 0], 0], r)
        thrown = page.evaluate("""() => { try { T.getProject('Landing Hero', {state: T.heroState}); return 'no error'; }
          catch (e) { return String(e.message).slice(0, 80); } }""")
        check('getProject twice with the same id and another config throws in development',
              'twice' in thrown, thrown)
        bad = page.evaluate("""() => { try { T.getProject('Other one', {state: {...T.heroState, definitionVersion: '0.3.0'}});
          return 'no error'; } catch (e) { return String(e.message); } }""")
        check('state with another definitionVersion is rejected', 'unreadable' in bad, bad)
    page.evaluate('hero.destroy()')
    check(f'[{tag}] no console errors/warnings or page errors', not [e for e in errors if 'twice' not in e], errors[:5])
    ctx.close()


def state_run(browser, base, reduced=False):
    tag = 'reduced' if reduced else 'state'
    ctx, page, errors = open_page(browser, base + 'dev.html', **({'reduced_motion': 'reduce'} if reduced else {}))
    page.wait_for_function('window.T')
    page.evaluate("""() => { window.done = null; window.playing = [];
      T.startHero(document.getElementById('card')).then(h => { window.hero = h;
        T.onChange(h.sheet.sequence.pointer.playing, p => window.playing.push(p)); }); }""")
    page.wait_for_function('window.hero')
    if reduced:
        page.wait_for_timeout(300)
        c = page.evaluate(CARD)
        st = page.evaluate('[hero.sheet.sequence.position, T.val(hero.sheet.sequence.pointer.playing), playing]')
        check('reduced motion: no playback, jumps to the final pose (y 0, opacity 1)',
              c['y'] == 0 and c['opacity'] == 1 and st[0] == 2 and st[1] is False and True not in st[2], (c, st))
    else:
        page.wait_for_timeout(700)
        mid = page.evaluate(CARD)
        pos_mid = page.evaluate('hero.sheet.sequence.position')
        check('saved state loads: static override tint red and label Hot',
              mid['bg'] == 'rgb(255, 0, 0)' and mid['label'] == 'Hot', mid)
        check('sequence.play() animates: values between keyframes mid-play',
              0 < mid['y'] < 40 and 0 < mid['opacity'] < 1 and 0 < pos_mid < 2, (mid, pos_mid))
        page.wait_for_function('hero.sheet.sequence.position === 2 && !T.val(hero.sheet.sequence.pointer.playing)',
                               timeout=5000)
        page.wait_for_timeout(100)
        end = page.evaluate(CARD)
        check('playback ends on the last keyframe (y 0, opacity 1) after 2 s', end['y'] == 0 and end['opacity'] == 1,
              end)
        check('pointer.playing reported true then false', page.evaluate('playing') == [True, False],
              page.evaluate('playing'))
        page.evaluate('hero.sheet.sequence.position = 1')
        page.wait_for_timeout(100)
        seek = page.evaluate(CARD)
        check('setting sequence.position changes the output (position 1 -> mid values)',
              0 < seek['y'] < 40 and 0 < seek['opacity'] < 1, seek)
        page.evaluate('hero.sheet.sequence.position = 99')
        check('positions past the length clamp to the length', page.evaluate('hero.sheet.sequence.position') == 2)
        # object3d.js with a saved track
        r = page.evaluate("""async () => { const t = new T.Transform(); window.box = t;
          window.unBox = T.bindObject3D(hero.sheet, 'Box', t); hero.sheet.sequence.position = 1;
          await new Promise(r => setTimeout(r, 100)); const mid = t.position.x;
          hero.sheet.sequence.position = 2; await new Promise(r => setTimeout(r, 100));
          return [mid, t.position.x]; }""")
        check('bindObject3D: saved track moves an OGL Transform (x mid-way, then 5)',
              0 < r[0] < 5 and abs(r[1] - 5) < 1e-6, r)
        # scroll.js
        # wrapped in a function body: Playwright calls an expression that evaluates to a function
        page.evaluate("() => { window.stopScrub = T.scrubOnScroll(hero.sheet, document.getElementById('story')); }")
        page.wait_for_timeout(100)
        p0 = page.evaluate('hero.sheet.sequence.position')
        # real wheel input: headless Chromium may not run a frame for a programmatic scrollTo on an idle page
        expect = ("() => { const s = document.getElementById('story'); const d = s.offsetHeight - innerHeight;"
                  " return [Math.min(1, Math.max(0, (scrollY - s.offsetTop) / d)) * 2, hero.sheet.sequence.position]; }")
        page.mouse.move(400, 400)
        page.mouse.wheel(0, 1200)
        page.wait_for_timeout(600)
        e1, p1 = page.evaluate(expect)
        page.mouse.wheel(0, 3000)
        page.wait_for_timeout(600)
        e2, p2 = page.evaluate(expect)
        check('scroll scrubbing: position follows scroll progress (start 0, middle, end 2 s)',
              p0 == 0 and 0.3 < p1 < 1.7 and abs(p1 - e1) < 0.02 and abs(p2 - 2) < 0.02, (p0, p1, e1, p2))
        page.evaluate('stopScrub()')
        page.mouse.wheel(0, -3000)
        page.wait_for_timeout(600)
        back = page.evaluate('[scrollY, hero.sheet.sequence.position]')
        check('scroll cleanup removes the listener (scrolling back up no longer moves the timeline)',
              back[0] < 1000 and back[1] == p2, (back, p2))
        # unsubscribe
        before = page.evaluate(CARD)
        page.evaluate('hero.unsubscribe(); unBox(); hero.sheet.sequence.position = 0')
        page.wait_for_timeout(200)
        after = page.evaluate(CARD)
        check('after unsubscribe the DOM and the Transform no longer update',
              after == before and page.evaluate('box.position.x') == 5, (before, after))
        check('object.value still follows the sequence after unsubscribe (only the callback stopped)',
              page.evaluate('hero.obj.value.y') == 40)
    page.evaluate('hero.destroy()')
    check(f'[{tag}] no console errors/warnings or page errors', not errors, errors[:5])
    ctx.close()


def mismatch_run(browser, base):
    ctx, page, errors = open_page(browser, base + 'dev.html')
    page.wait_for_function('window.T')
    r = page.evaluate("""async () => {
      const s = JSON.parse(JSON.stringify(T.heroState));
      s.sheetsById['Intro renamed'] = s.sheetsById.Intro; delete s.sheetsById.Intro;
      const h = T.createHero(document.getElementById('card'), {state: s});
      await new Promise(r => setTimeout(r, 100));
      h.sheet.sequence.position = 1;
      await new Promise(r => setTimeout(r, 100));
      return [h.obj.value.y, h.obj.value.label, T.val(h.sheet.sequence.pointer.length)]; }""")
    check('renamed sheet: saved tracks silently ignored (defaults, 10 s), no error', r == [40, 'New', 10], r)
    check('[mismatch] no console errors/warnings or page errors', not errors, errors[:5])
    ctx.close()


def noenv_run(browser, base):
    bundle = open(os.path.join(BUILD, 'noenv.js'), encoding='utf-8').read()
    check('esbuild replaces process.env.NODE_ENV by itself for browser bundles', 'process.env' not in bundle)
    ctx, page, errors = open_page(browser, base + 'noenv.html')
    page.wait_for_function('window.T')
    page.evaluate("window.hero = T.createHero(document.getElementById('card'))")
    page.wait_for_function("document.getElementById('card').style.transform === 'translateY(40px)'")
    check('[noenv] bundle without a define runs with no errors', not errors, errors[:3])
    ctx.close()


def main():
    extract()
    bundles()
    srv, base = serve()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chromium', headless=True)
        defaults_run(browser, base, 'dev')
        defaults_run(browser, base, 'prod')
        state_run(browser, base)
        state_run(browser, base, reduced=True)
        mismatch_run(browser, base)
        noenv_run(browser, base)
        browser.close()
    srv.shutdown()
    failed = sum(1 for _, ok in results if not ok)
    print(f'\ntheatre-js: {len(results)} checks, {failed} failed')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
