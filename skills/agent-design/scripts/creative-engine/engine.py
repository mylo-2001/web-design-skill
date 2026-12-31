#!/usr/bin/env python3
"""Creative engine: proposes directions, remembers finished designs, finds repeats.

  engine.py options [axis]                       the choices per axis
  engine.py propose --tone quiet,craft [-n 5] [--cost 8] [--fix nav=bar-plain] [--seed 7]
  engine.py check  design.json [--shot a.png]    compare a plan or a page with the memory
  engine.py add    design.json [--shot a.png]    remember a finished design
  engine.py look   a.png b.png                   compare two pictures without their colours
  engine.py learn "text" [--good hero=collage] [--bad nav=radial]   keep a lesson, move the odds
  engine.py invent hero=weighing-scale --tone craft,trust [--cost 2]  add a choice of your own
  engine.py list                                 designs, habits, lessons, own choices

Memory: ~/.design-memory/designs.jsonl (change with --store or DESIGN_MEMORY). It stays on this computer.
Only propose/check/add/list need Python; pictures also need Pillow.
"""
import argparse, difflib, json, os, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'axes.json').read_text('utf-8'))
AXES = DATA['axes']
GRID = (16, 12)
SAME_SHOT = 0.80   # 30 of our sites: recoloured copies 0.90-1.00, different sites at most 0.76
CLOSE_SHOT = 0.65


def store_path(a):
    return Path(a.store or os.environ.get('DESIGN_MEMORY') or Path.home() / '.design-memory' / 'designs.jsonl')


def library():
    """Finished sites shown with this library, and the usual generated pages."""
    p = HERE / 'library.jsonl'
    return DATA['generic'] + ([json.loads(x) for x in p.read_text('utf-8').splitlines() if x.strip()] if p.exists() else [])


def load(a, damaged=None):
    p, out = store_path(a), []
    if p.exists():
        for n, line in enumerate(p.read_text('utf-8').splitlines(), 1):
            if line.strip():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    if damaged is not None:
                        damaged.append(line)
                    print(f'note: line {n} of {p} is damaged and was left out', file=sys.stderr)
    return out


def notes_path(a):
    return store_path(a).with_name('lessons.json')


def load_notes(a):
    p = notes_path(a)
    if not p.exists():
        return {'lessons': [], 'votes': {}, 'own': {}}
    try:
        n = json.loads(p.read_text('utf-8'))
        return {'lessons': list(n.get('lessons', [])), 'votes': dict(n.get('votes', {})), 'own': dict(n.get('own', {}))}
    except (ValueError, AttributeError, TypeError):
        sys.exit(f'{p} is damaged. Repair or move it; it was not changed.')


def save_notes(a, n):
    p = notes_path(a)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix('.tmp')
    tmp.write_text(json.dumps(n, ensure_ascii=False, indent=1), 'utf-8')
    os.replace(tmp, p)


def pair(text):
    ax, _, v = text.partition('=')
    if ax not in AXES or v not in AXES[ax]['options']:
        sys.exit(f'{text}: use axis=option, see "options"')
    return ax, v


def cmd_learn(a):
    n = load_notes(a)
    good, bad = [pair(x) for x in a.good], [pair(x) for x in a.bad]
    for L, by in ((good, 1), (bad, -1)):
        for ax, v in L:
            k = f'{ax}={v}'
            n['votes'][k] = max(-3, min(3, n['votes'].get(k, 0) + by))
    if a.text not in n['lessons']:
        n['lessons'].append(a.text)
    save_notes(a, n)
    print(f'kept ({len(n["lessons"])} lessons)')


def cmd_invent(a):
    ax, _, v = a.option.partition('=')
    tones = [t for t in a.tone.split(',') if t]
    if ax not in AXES or not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,40}', v):
        sys.exit('Use axis=short-name-with-dashes, for example hero=weighing-scale')
    if v in AXES[ax]['options']:
        sys.exit(f'{v} exists already')
    if not tones or set(tones) - set(DATA['tones']) or not 0 <= a.cost <= 3:
        sys.exit('Give --tone from: ' + ', '.join(DATA['tones']) + ' and --cost 0 to 3')
    n = load_notes(a)
    n['own'][f'{ax}={v}'] = {'t': tones, 'c': a.cost}
    save_notes(a, n)
    print(f'{ax} now has {len(AXES[ax]["options"]) + 1} choices, {v} is yours')


def read_design(path):
    d = json.loads(Path(path).read_text('utf-8-sig'))
    if not isinstance(d, dict) or not str(d.get('name', '')).strip():
        sys.exit('The file needs one object with at least a "name".')
    gone = [ax for ax in AXES if d.get(ax) is None]
    if gone:
        print('note: not given, left out of the comparison:', ', '.join(gone), file=sys.stderr)
    for ax in AXES:
        v = d.get(ax)
        if v is None:
            continue
        if not isinstance(v, str):
            sys.exit(f'"{ax}" must be one word or short phrase, not {type(v).__name__}.')
        elif v not in AXES[ax]['options']:
            print(f'note: "{v}" is not in the list for {ax}. Fine if it is really new.', file=sys.stderr)
    s = d.get('sections', [])
    if not isinstance(s, list) or not all(isinstance(x, str) for x in s):
        sys.exit('"sections" must be a list of names, in page order.')
    m = d.get('motion', [])
    if not isinstance(m, list) or not all(isinstance(x, str) for x in m):
        sys.exit('"motion" must be a list of names.')
    return d


def compare(a, b):
    """Shares from 0 to 1: structure, skin. Axes missing on either side do not count."""
    tot, hit = {'s': 0, 'k': 0}, {'s': 0, 'k': 0}
    same = []
    for ax, m in AXES.items():
        if a.get(ax) and b.get(ax):
            tot[m['kind']] += m['w']
            if a[ax] == b[ax]:
                hit[m['kind']] += m['w']
                same.append(ax)
    if a.get('sections') and b.get('sections'):
        r = difflib.SequenceMatcher(None, a['sections'], b['sections'], autojunk=False).ratio()
        tot['s'] += 3
        hit['s'] += 3 * r
        if r >= .7:
            same.append('section order')
    f = lambda k: hit[k] / tot[k] if tot[k] else None
    words = lambda d: {w for w in re.findall(r'\w{4,}', str(d.get('signature', '')).lower())}
    ma, mb = set(a.get('motion') or []), set(b.get('motion') or [])
    if ma and mb and len(ma & mb) / len(ma | mb) >= .6:
        same.append('motions')
    wa, wb = words(a), words(b)
    if wa and wb and len(wa & wb) / min(len(wa), len(wb)) >= .6:
        same.append('signature idea')
    return f('s'), f('k'), same


def fingerprint(path):
    """Where the page is busy and where it is empty. Colours and exposure do not matter."""
    try:
        from PIL import Image
    except ImportError:
        sys.exit('Pictures need Pillow: python -m pip install pillow')
    w, h = GRID
    im = Image.open(path).convert('L').resize((w * 12, h * 12), Image.BILINEAR)
    px = im.load()
    cells = []
    for y in range(h):
        for x in range(w):
            s = 0
            for j in range(y * 12, y * 12 + 11):
                for i in range(x * 12, x * 12 + 11):
                    s += abs(px[i, j] - px[i + 1, j]) + abs(px[i, j] - px[i, j + 1])
            cells.append(s)
    order = sorted(cells)
    n = len(cells)
    lo = {}
    for i, v in enumerate(order):
        lo.setdefault(v, [i, i])[1] = i
    return [round((lo[v][0] + lo[v][1]) / 2 / (n - 1), 3) for v in cells]


def shot_likeness(a, b):
    """Best of the picture and its mirror: swapping left and right is not a new composition."""
    w = GRID[0]
    if len(a) != len(b) or len(b) % w:
        return None
    flip = [v for i in range(0, len(b), w) for v in reversed(b[i:i + w])]
    both = [v for v in (likeness(a, b), likeness(a, flip)) if v is not None]
    return max(both) if both else None


def likeness(a, b):
    n = len(a)
    if n != len(b):
        return None
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((x - mb) ** 2 for x in b)
    if va < 1e-9 or vb < 1e-9:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (va * vb) ** .5


def verdict(s, k, like):
    if like is not None and like >= SAME_SHOT:
        return 'REPEAT: the first screens have the same composition'
    if s is None:
        return 'close picture' if like is not None and like >= CLOSE_SHOT else 'not enough data'
    if s >= .6 and (k is None or k < .5):
        return 'REPEAT: same skeleton in new clothes'
    if s >= .6:
        return 'REPEAT: nearly the same design'
    if s >= .4 or (like is not None and like >= CLOSE_SHOT):
        return 'close: change the hero, the section order or the navigation'
    return 'different'


def cmd_check(a):
    d = read_design(a.design)
    fp = fingerprint(a.shot) if a.shot else None
    rows = []
    for o in load(a) + library():
        if o['name'] == d['name']:
            continue
        s, k, same = compare(d, o)
        like = shot_likeness(fp, o['shot']) if fp and o.get('shot') else None
        rows.append((max(s or 0, like if like and like >= SAME_SHOT else 0), o['name'], s, k, like, same))
    rows.sort(key=lambda r: -r[0])
    pc = lambda v: ' - ' if v is None else f'{v * 100:3.0f}%'
    print(f'{d["name"]} against {len(rows)} designs ({len(load(a))} remembered, {len(library())} from the library)')
    print('structure  skin  picture  design')
    worst = 'different'
    for _, name, s, k, like, same in rows[:a.top]:
        v = verdict(s, k, like)
        if v.startswith('REPEAT'):
            worst = 'REPEAT'
        elif v.startswith('close') and worst != 'REPEAT':
            worst = 'close'
        print(f'  {pc(s)}   {pc(k)}   {pc(like)}   {name}: {v}' + (f' (same: {", ".join(same)})' if same else ''))
    print('RESULT:', worst)
    sys.exit(2 if worst == 'REPEAT' else 0)


def cmd_add(a):
    d = read_design(a.design)
    if a.shot:
        d['shot'] = fingerprint(a.shot)
    p = store_path(a)
    damaged = []
    old = load(a, damaged)
    replaced = any(o['name'] == d['name'] for o in old)
    rows = [o for o in old if o['name'] != d['name']] + [d]
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix('.tmp')
    tmp.write_text(''.join(x + '\n' for x in [json.dumps(o, ensure_ascii=False) for o in rows] + damaged), 'utf-8')
    os.replace(tmp, p)
    print(f'{"updated" if replaced else "remembered"}: {d["name"]} ({len(rows)} designs in {p})')


def cmd_list(a):
    L = load(a)
    print(f'{len(L)} designs in {store_path(a)}')
    for d in L:
        print(f'- {d["name"]}: ' + ', '.join(f'{x} {d[x]}' for x in ('hero', 'nav', 'scroll', 'footer') if d.get(x)))
    for ax in ('hero', 'nav', 'scroll', 'footer', 'type', 'palette'):
        c = {}
        for d in L:
            if d.get(ax):
                c[d[ax]] = c.get(d[ax], 0) + 1
        top = sorted(c.items(), key=lambda t: -t[1])[:3]
        if top and top[0][1] > 1:
            print(f'  most used {ax}: ' + ', '.join(f'{n} x{q}' for n, q in top))
    show_notes(a)


def show_notes(a):
    n = load_notes(a)
    for k, v in sorted(n['votes'].items()):
        if v:
            print(f'  {"wanted" if v > 0 else "avoided"} ({v:+d}): {k}')
    for k in n['own']:
        print('  own choice:', k)
    for t in n['lessons']:
        print('  lesson:', t)


def cmd_look(a):
    v = shot_likeness(fingerprint(a.a), fingerprint(a.b))
    print('cannot compare: one picture is empty' if v is None else
          f'{v * 100:.0f}% ' + ('same composition' if v >= SAME_SHOT else 'different composition'))


def cmd_options(a):
    if a.axis and a.axis not in AXES:
        sys.exit('No such axis. Choose: ' + ', '.join(AXES))
    for ax, m in AXES.items():
        if a.axis in (None, ax):
            print(f'{ax}: ' + ', '.join(m['options']))


def clash(d):
    return any(f'{o}' in AXES[ax]['options'].get(v, {}).get('no', []) for ax, v in d.items()
               for o in (f'{x}:{y}' for x, y in d.items()))


def cmd_propose(a):
    tones = [t.strip() for t in a.tone.split(',') if t.strip()]
    bad = [t for t in tones if t not in DATA['tones']]
    if bad or not tones:
        sys.exit(f'Unknown tone: {", ".join(bad) or "none given"}. Choose from: ' + ', '.join(DATA['tones']))
    if not 1 <= a.n <= 12:
        sys.exit('-n must be from 1 to 12')
    fixed = {}
    for f in a.fix:
        ax, _, v = f.partition('=')
        if ax not in AXES or v not in AXES[ax]['options']:
            sys.exit(f'--fix {f}: use axis=option, see "options"')
        fixed[ax] = v
    rnd = random.Random(a.seed)
    done, notes = load(a), load_notes(a)
    past = done + library()
    used = {(ax, d.get(ax)) for d in done for ax in AXES}
    odds = lambda ax, v: 1.7 ** notes['votes'].get(f'{ax}={v}', 0) * (1 if (ax, v) not in used else .5)
    pool, seen = [], set()
    for _ in range(6000):
        d = {}
        for ax, m in AXES.items():
            if ax in fixed:
                d[ax] = fixed[ax]
                continue
            names = list(m['options'])
            d[ax] = rnd.choices(names, [(1 + 5 * len(set(tones) & set(m['options'][n]['t']))) * odds(ax, n) for n in names])[0]
        key = tuple(d.values())
        cost = sum(AXES[x]['options'][v]['c'] for x, v in d.items())
        if key in seen or cost > a.cost or clash(d):
            continue
        seen.add(key)
        fit = sum(m['w'] * bool(set(tones) & set(m['options'][d[ax]]['t'])) for ax, m in AXES.items()) / sum(m['w'] for m in AXES.values())
        near = max(((compare(d, o)[0] or 0), o['name']) for o in past)
        if near[0] >= .6:
            continue
        pool.append((fit, near, cost, d))
    if not pool:
        sys.exit('Nothing fits. Raise --cost or fix fewer axes.')
    picked = []
    while pool and len(picked) < a.n:
        def value(p):
            apart = min([1 - .65 * s - .35 * k for s, k, _ in (compare(p[3], q[3]) for q in picked)] or [1])
            return p[0] + .8 * (1 - p[1][0]) + 1.6 * apart
        best = max(pool, key=value)
        pool.remove(best)
        picked.append(best)
    if a.json:
        print(json.dumps([p[3] for p in picked], indent=1))
        return
    print(f'{len(picked)} directions for {", ".join(tones)} (seed {a.seed}, cost limit {a.cost})')
    for ax in AXES:
        print(f'| {ax} | ' + ' | '.join(p[3][ax] for p in picked) + ' |')
    print('| cost | ' + ' | '.join(str(p[2]) for p in picked) + ' |')
    print('| fits the tone | ' + ' | '.join(f'{p[0] * 100:.0f}%' for p in picked) + ' |')
    print('| nearest earlier | ' + ' | '.join(f'{p[1][0] * 100:.0f}% {p[1][1]}' for p in picked) + ' |')
    print('| borrow the form of | ' + ' | '.join(rnd.sample(DATA['borrow'], len(picked))) + ' |')
    print('| let it be driven by | ' + ' | '.join(rnd.sample(DATA['drivers'], len(picked))) + ' |')
    for t in notes['lessons'][-12:]:
        print('lesson:', t)
    print('These are skeletons, not ideas. Give each one a reason from the business, or drop it.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--store')
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('options'); q.add_argument('axis', nargs='?'); q.set_defaults(f=cmd_options)
    q = s.add_parser('propose'); q.add_argument('--tone', required=True); q.add_argument('-n', type=int, default=5)
    q.add_argument('--cost', type=int, default=9); q.add_argument('--fix', action='append', default=[])
    q.add_argument('--seed', type=int, default=1); q.add_argument('--json', action='store_true'); q.set_defaults(f=cmd_propose)
    for name, f in (('check', cmd_check), ('add', cmd_add)):
        q = s.add_parser(name); q.add_argument('design'); q.add_argument('--shot'); q.set_defaults(f=f)
        if name == 'check':
            q.add_argument('--top', type=int, default=5)
    q = s.add_parser('look'); q.add_argument('a'); q.add_argument('b'); q.set_defaults(f=cmd_look)
    q = s.add_parser('list'); q.set_defaults(f=cmd_list)
    q = s.add_parser('learn'); q.add_argument('text'); q.add_argument('--good', action='append', default=[])
    q.add_argument('--bad', action='append', default=[]); q.set_defaults(f=cmd_learn)
    q = s.add_parser('invent'); q.add_argument('option'); q.add_argument('--tone', required=True)
    q.add_argument('--cost', type=int, default=1); q.set_defaults(f=cmd_invent)
    a = p.parse_args()
    for k, v in load_notes(a)['own'].items():
        ax, _, name = k.partition('=')
        if ax in AXES and isinstance(v, dict):
            AXES[ax]['options'][name] = {'t': v.get('t', []), 'c': v.get('c', 1)}
    a.f(a)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
