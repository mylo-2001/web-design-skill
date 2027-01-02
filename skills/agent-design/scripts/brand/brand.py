"""Three site colours that belong together (60/30/10), and a test sheet for a logo.

  brand.py match [--colour "#hex[,#hex]"] [--words "fish taverna, warm"] [--logo file] [--out FOLDER]
  brand.py new [--words "..."] [--colour "#hex"] [--seed 7] [--out FOLDER]     trios that are in no list
  brand.py judge "#60,#30,#10"
  brand.py measure screenshot.png --colours "#60,#30,#10"
  brand.py sheet mark.svg --colours "#60,#30,#10" --name "Name" [--out sheet.html]
  brand.py outline font.ttf "Name" [--tracking 0] [--out name.svg]

Nothing is sent anywhere. Pictures need Pillow, outline needs fonttools.
The judgement follows rules for hue, lightness and strength. It finds clashes; taste is still yours: look at the result.
"""
import argparse, base64, functools, html, math, random, re, unicodedata
from pathlib import Path

NAMED = dict(black='#000000', white='#ffffff', red='#ff0000', green='#008000', blue='#0000ff', yellow='#ffff00',
             orange='#ffa500', purple='#800080', navy='#000080', teal='#008080', gold='#ffd700', maroon='#800000',
             gray='#808080', grey='#808080', silver='#c0c0c0', pink='#ffc0cb', brown='#a52a2a', crimson='#dc143c')


def norm(h):
    h = h.strip().lower()
    h = NAMED.get(h, h)
    if re.fullmatch(r'#?[0-9a-f]{3}', h):
        h = '#' + ''.join(c * 2 for c in h.lstrip('#'))
    if not re.fullmatch(r'#?[0-9a-f]{6}', h):
        raise SystemExit(f'"{h}" is not a colour. Use six digits, for example #c2410c.')
    return '#' + h.lstrip('#')


def rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def lin(c): return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def unlin(c): return c * 12.92 if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055


@functools.lru_cache(20000)
def lab(h):
    r, g, b = map(lin, rgb(h))
    l = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3)
    m = (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3)
    s = (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3)
    return (.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s,
            .0259040371 * l + .7827717662 * m - .808675766 * s)


@functools.lru_cache(20000)
def lch(h):
    L, a, b = lab(h)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def hexa(L, C, H):
    """OKLCH to hex; gives up chroma until the colour exists on a screen."""
    for i in range(60):
        c = C * (1 - i / 60)
        a, b = c * math.cos(math.radians(H)), c * math.sin(math.radians(H))
        l, m, s = (L + .3963377774 * a + .2158037573 * b) ** 3, (L - .1055613458 * a - .0638541728 * b) ** 3, (L - .0894841775 * a - 1.291485548 * b) ** 3
        q = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
             -.0041960863 * l - .7034186147 * m + 1.707614701 * s)
        if all(-.0005 <= x <= 1.0005 for x in q):
            break
    return '#' + ''.join(f'{math.floor(255 * unlin(min(1, max(0, x))) + .5):02x}' for x in q)


@functools.lru_cache(20000)
def lum(h):
    r, g, b = map(lin, rgb(h))
    return .2126 * r + .7152 * g + .0722 * b


def cr(a, b):
    x, y = sorted((lum(a), lum(b)))
    return (y + .05) / (x + .05)


def far(a, b): return math.dist(lab(a), lab(b))


def picture(path):
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit('Pictures need Pillow: python -m pip install pillow. Or give the colours: "#hex,#hex".')
    try:
        return Image.open(path)
    except (OSError, ValueError):
        raise SystemExit(f'"{path}" is not a picture I can read.')


def from_picture(path):
    im = picture(path).convert('RGBA')
    im.thumbnail((200, 200))
    w, h = im.size
    px = im.load()
    edge = [px[x, y] for x in range(w) for y in (0, h - 1)] + [px[x, y] for y in range(h) for x in (0, w - 1)]
    solid = [p[:3] for p in edge if p[3] > 200]
    ground = None
    if len(solid) > .9 * len(edge):
        top = max(set(solid), key=solid.count)
        if sum(math.dist(p, top) < 24 for p in solid) > .7 * len(solid):
            ground = top
    groups, n = [], 0
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if p[3] < 200 or (ground and math.dist(p[:3], ground) < 40):
                continue
            n += 1
            c = '#%02x%02x%02x' % p[:3]
            groups.append(c)
    count = {}
    for c in groups:
        k = tuple(int(c[i:i + 2], 16) >> 3 for i in (1, 3, 5))
        count.setdefault(k, {}).setdefault(c, 0)
        count[k][c] += 1
    boxes = sorted(((sum(v.values()), max(v, key=v.get)) for v in count.values()), reverse=True)
    out = []
    for m, c in boxes:
        for o in out:
            if far(o[1], c) < .09:
                o[0] += m
                break
        else:
            out.append([m, c])
    out = [(m / n, c) for m, c in sorted(out, reverse=True) if m / n > .04] if n else []
    return out, '#%02x%02x%02x' % ground if ground else None


def from_svg(path):
    t = Path(path).read_text('utf-8', 'replace')
    found = []
    for v in re.findall(r'(?:fill|stroke|stop-color|(?<![-\w])color)\s*[:=]\s*["\']?\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|[a-zA-Z]+)', t):
        v = v.lower()
        if v.startswith('rgb'):
            n = re.findall(r'[\d.]+%?', v)[:3]
            if len(n) < 3:
                continue
            v = '#' + ''.join(f'{min(255, round(float(x[:-1]) * 2.55 if x[-1] == "%" else float(x))):02x}' for x in n)
        elif v.startswith('#'):
            v = '#' + ''.join(c * 2 for c in v[1:4]) if len(v) in (4, 5) else v[:7]
        elif v in NAMED:
            v = NAMED[v]
        else:
            continue
        if len(v) == 7:
            found.append(v)
    if not found and re.search(r'<(path|circle|rect|polygon|ellipse|text)\b', t):
        found = ['#000000']
    return [(found.count(c) / len(found), c) for c in sorted(set(found), key=lambda c: -found.count(c))], None


def pick(found):
    """Main colour: large and colourful. Second: clearly another colour."""
    live = [(s * lch(c)[1] ** .5, c) for s, c in found if lch(c)[1] >= .04]
    if not live:
        return None, None
    main = max(live)[1]
    rest = [(s, c) for s, c in live if c != main and far(c, main) > .14]
    return main, max(rest)[1] if rest else None


def ink(ground, hue, chroma):
    dark, light = hexa(.2, min(.04, chroma * .3), hue), hexa(.975, min(.012, chroma * .1), hue)
    best = max((dark, light), key=lambda c: cr(c, ground))
    return best if cr(best, ground) >= 4.5 else max(('#000000', '#ffffff'), key=lambda c: cr(c, ground))


def gap(a, b):
    d = abs(lch(a)[2] - lch(b)[2]) % 360
    return min(d, 360 - d)


HUES = ((15, 'pink red'), (40, 'red'), (62, 'orange'), (85, 'amber'), (115, 'yellow'), (135, 'lime'), (172, 'green'), (225, 'teal'),
        (235, 'sky blue'), (275, 'blue'), (310, 'violet'), (345, 'purple'), (361, 'pink'))


def word(h):
    L, C, H = lch(h)
    if C < .025:
        return 'white' if L > .96 else 'light grey' if L > .75 else 'grey' if L > .4 else 'black'
    n = next(w for top, w in HUES if H < top)
    if n in ('orange', 'amber', 'red') and L < .55 and C < .14:
        n = 'brown'
    return ('pale ' if L > .85 and C < .1 else 'dark ' if L < .4 else '') + n


def judge(t):
    """Returns (score, what holds them together, faults). A fault is (points, text)."""
    a, b, c = t
    (La, Ca, _), (Lb, Cb, _), (Lc, Cc, _) = map(lch, t)
    faults, why = [], []
    col = [x for x in t if lch(x)[1] >= .04]
    for x, y, n in ((a, b, '60 and 30'), (a, c, '60 and 10'), (b, c, '30 and 10')):
        (L1, C1, _), (L2, C2, _), g, d = lch(x), lch(y), gap(x, y), far(x, y)
        both = C1 >= .04 and C2 >= .04
        if d < .12:
            faults.append((40, f'{n} are almost the same colour'))
        elif both and min(C1, C2) > .12 and g > 50 and abs(L1 - L2) < .12:
            faults.append((35, f'{n} vibrate: two strong colours of the same lightness. Make one much darker or paler'))
        elif both and 12 < g < 32 and abs(L1 - L2) < .1 and abs(C1 - C2) < .05:
            faults.append((20, f'{n} look like a printing mistake: nearly the same colour, but not quite'))
        elif both and min(C1, C2) > .15 and 75 < g < 135 and abs(L1 - L2) < .25:
            faults.append((20, f'{n} pull in different directions. Calm one of them'))
    if min(Ca, Cb, Cc) > .17:
        faults.append((30, 'all three shout. Let one be white, black, very dark or very pale'))
    if far(a, c) < .16 and cr(a, c) < 1.6:
        faults.append((30, 'the accent disappears on the ground'))
    elif cr(a, c) < 3:
        faults.append((6, 'the accent is seen by its colour, not by its lightness: dark text on the button and a dark outline, or put it on the second colour'))
    if abs(La - Lb) < .12 and far(a, b) < .2:
        faults.append((15, 'ground and second colour do not separate'))
    if Cc < .04 and not (Lc > .93 or Lc < .25):
        faults.append((25, 'a grey accent does not call anybody'))
    elif Cc + .03 < max(Ca, Cb) and cr(a, c) < 3 and cr(b, c) < 3 and far(a, c) < .25:
        faults.append((15, 'the accent is quieter than the large colours'))
    if len(col) == 1:
        why.append(f'one colour ({word(col[0])}) among neutrals: always holds')
    elif not col:
        why.append('no colour at all: only form and type speak')
    else:
        g = sorted((gap(x, y), x, y) for i, x in enumerate(col) for y in col[i + 1:])
        far_, x, y = g[-1]
        if far_ < 40:
            why.append('one colour family in different lightness')
        elif far_ >= 140:
            why.append(f'opposites: {word(x)} and {word(y)}, each makes the other stronger')
        elif far_ < 80:
            why.append(f'neighbours: {word(x)} and {word(y)}')
        else:
            why.append(f'a wide step from {word(x)} to {word(y)}, held by the difference in lightness')
    if max(La, Lb, Lc) - min(La, Lb, Lc) > .5:
        why.append('a clear light and a clear dark')
    return max(0, 100 - sum(p for p, _ in faults)), why, faults


def trios():
    here = Path(__file__).parent
    for r in [x for f in ('trios.txt', 'trios-notes.txt') for x in (here / f).read_text('utf-8').splitlines()]:
        if r.strip() and r[0] != '#':
            n, a, b, c, char, fits = (x.strip() for x in r.split('|'))
            yield dict(name=n, t=[a, b, c], character=char, fits=fits)


GREEK = dict(ψαρ='fish', ταβερν='taverna food', εστιατορ='restaurant food', πιτσ='pizza', καφε='coffee', φουρν='bakery', ζαχαροπλαστ='pastry', ξενοδοχ='hotels',
             οδοντ='dentists', ιατρ='clinics', κλινικ='clinics', φαρμακ='pharmacies', γυμναστ='gym', κουρε='barber', κομμωτ='beauty', δικηγορ='law', λογιστ='finance',
             σχολ='schools', παιδ='children', κατασκευ='builders construction', οικοδομ='builders construction', αρχιτεκτ='architecture', συνεργε='garages', κηπ='gardens', λουλουδ='flowers',
             ανθοπωλ='flowers', κρασ='wine', λαδ='oil', ταξιδ='travel', σκαφ='boats', θαλασσ='water boats', μουσικ='music', κοσμημ='jewellery', ρουχ='clothes fashion', ποδηλατ='bikes',
             ζεστ='warm', ηρεμ='calm', φρεσκ='fresh', πολυτελ='luxury rich', δυνατ='loud strong', χαρουμεν='happy', μοντερν='modern', φυσικ='natural', καθαρ='clean', νεαν='young')


def english(words):
    w = ''.join(c for c in unicodedata.normalize('NFD', words.lower()) if not unicodedata.combining(c))
    return w + ' ' + ' '.join(v for k, v in GREEK.items() if re.search(r'\b' + k, w))


def ugly(t):
    """Habits of the eye that the numbers of judge() do not see; used for invented trios only."""
    L, C, H = lch(t[0])
    if 52 < H < 128 and .3 < L < .74 and C > .05:
        return 'mustard or mud as the large surface'
    L, C, H = lch(t[2])
    if 165 < H < 225 and L > .68 and C > .1 and lch(t[0])[1] > .04 and gap(t[0], t[2]) > 60:
        return 'neon turquoise on a colour it does not know'
    if 70 < H < 120 and .35 < L < .7:
        return 'a dirty yellow accent'
    return ''


def invent(colours, words, seed, count=4):
    """New trios: a light plan, a hue relation, a start near trios that suit the trade. Kept only if the judge is content and no known trio is close."""
    R = random.Random(seed)
    known = [[lab(x) for x in r['t']] for r in trios()]
    near = [r for r in match([], words) if r['hit']] if words.strip() else []
    W = english(words)
    strong = 1.15 if re.search('loud|bold|strong|young|happy', W) else .8 if re.search('calm|soft|luxury|quiet|formal', W) else 1
    out = []
    for _ in range(6000):
        plan = R.choice(['tint', 'tint', 'colour', 'colour', 'bright', 'deep'])
        if re.search('night|dark|evening|luxury', W):
            plan = R.choice(['deep', 'deep', 'colour'])
        if near:
            base = R.choice([x for x in R.choice(near)['t'] if lch(x)[1] >= .04] or ['#1746c7'])
            H = (lch(base)[2] + R.uniform(-28, 28)) % 360
        else:
            H = R.uniform(0, 360)
        if colours:
            H = lch(colours[0])[2]
        H2 = (H + R.choice([0, 0, 25, -25, 50, -50])) % 360
        H3 = (H + R.choice([180, 165, 195, 150, 210, 45, -45])) % 360
        u = R.uniform
        if plan == 'tint':
            t = [hexa(u(.85, .92), u(.05, .09) * strong, H), hexa(u(.25, .36), u(.07, .12), H2), hexa(u(.58, .7), u(.17, .22) * strong, H3)]
        elif plan == 'colour':
            t = [hexa(u(.42, .58), u(.12, .2) * strong, H), hexa(u(.9, .97), u(.01, .06), H2), hexa(*R.choice([(u(.18, .26), u(.03, .09)), (u(.8, .88), u(.13, .18))]), H3)]
        elif plan == 'bright':
            t = [hexa(u(.78, .88), u(.11, .17) * strong, H), hexa(u(.22, .34), u(.05, .12), H2), hexa(*R.choice([(.99, 0), (u(.5, .6), u(.18, .23))]), H3)]
        else:
            t = [hexa(u(.2, .31), u(.05, .1), H), hexa(u(.76, .9), u(.05, .11), H2), hexa(u(.7, .86), u(.15, .2) * strong, H3)]
        if colours:
            own = list(colours[:2])
            for c in own:
                k = min(range(3), key=lambda i: far(t[i], c))
                t[k] = c
            if any(c not in t for c in own):
                continue
        if ugly(t) or judge(t)[0] < 94 or cr(t[2], t[0]) < 2.2 or min(cr(i, x) for i, x in zip(inks(t), t)) < 4.5:
            continue
        if min(sum(math.dist(lab(x), y) for x, y in zip(t, k)) for k in known) < .2:
            continue
        if any(far(t[0], o['t'][0]) < .16 or sum(far(x, y) for x, y in zip(t, o['t'])) < .5 for o in out):
            continue
        s, why, f = judge(t)
        out.append(dict(name=', '.join(word(x) for x in t).capitalize(), t=t, character='new', fits=words or 'any', why=why, faults=f, score=s, hit=[]))
        if len(out) == count:
            break
    return out


def match(colours, words):
    """Known trios, closest to the brand colours and words; the brand colour takes the place of the nearest member."""
    W = [w for w in re.findall(r'\w{3,}', english(words))]
    out = []
    for r in trios():
        t, cost, used = list(r['t']), 0, set()
        for i, c in enumerate(colours):
            L, C, _ = lch(c)
            best = min((abs(lch(x)[0] - L) * .8 + abs(lch(x)[1] - C) + (gap(x, c) / 180 * 1.6 if min(C, lch(x)[1]) > .04 else (.5 if max(C, lch(x)[1]) > .04 else 0)), k)
                       for k, x in enumerate(t) if k not in used)
            cost += best[0] * (1 if i == 0 else .6)
            used.add(best[1])
            t[best[1]] = c
        find = lambda w, t: any(x.startswith(w.rstrip('s')) or (len(x) > 2 and w.startswith(x.rstrip('s'))) for x in re.findall(r'\w+', t.lower()))
        trade = [w for w in W if find(w, r['fits'])]
        hit = trade + [w for w in W if w not in trade and find(w, r['character'] + ' ' + r['name'])]
        score, why, faults = judge(t)
        out.append((cost - .3 * len(trade) - .12 * (len(hit) - len(trade)) + (100 - score) / 60, dict(r, t=t, why=why, faults=faults, score=score, hit=hit, kept=sorted(used))))
    out.sort(key=lambda x: x[0])
    picked = []
    for cost, r in out:
        if r['score'] >= 75 and all(far(r['t'][0], p['t'][0]) > .1 or far(r['t'][1], p['t'][1]) > .15 for p in picked):
            picked.append(r)
        if len(picked) == 4:
            break
    return picked


def inks(t):
    L, C, H = max(map(lch, t), key=lambda x: x[1])
    return [ink(x, H, C) for x in t]


def css(t):
    i = inks(t)
    return (f':root {{\n  --ground: {t[0]};      /* 60: page, large surfaces */\n  --second: {t[1]};      /* 30: one big block, footer, band */\n'
            f'  --accent: {t[2]};      /* 10: the one action, one sign */\n  --on-ground: {i[0]};\n  --on-second: {i[1]};\n  --on-accent: {i[2]};\n}}\n')


def show(t):
    i, (score, why, faults) = inks(t), judge(t)
    f = lambda a, b: f'{cr(a, b):.1f}'
    print(f'  60 {t[0]} {word(t[0])}   30 {t[1]} {word(t[1])}   10 {t[2]} {word(t[2])}')
    print(f'  {score}/100: ' + '; '.join(why))
    print(f'  contrast: text on 60 {f(i[0], t[0])} | on 30 {f(i[1], t[1])} | on 10 {f(i[2], t[2])} | 10 against 60 {f(t[2], t[0])}, against 30 {f(t[2], t[1])}')
    if 3 <= cr(t[2], t[0]) < 4.5:
        print('  note: accent for buttons and large signs, not for small text on the ground')
    for _, x in faults:
        print('  ! ' + x)


def preview(P, name):
    sec = ''
    for r in P:
        t, i = r['t'], inks(r['t'])
        sec += (f'<section style="background:{t[0]};color:{i[0]}"><div><h2>{html.escape(name)}</h2><p>{html.escape(r["name"])}: {html.escape(r["character"])}</p>'
                f'<b style="background:{t[2]};color:{i[2]}">The one action</b></div><aside style="background:{t[1]};color:{i[1]}"><p>{html.escape("; ".join(r["why"]))}</p></aside></section>')
    return ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Three colours</title><style>*{box-sizing:border-box;margin:0}body{font:18px/1.5 system-ui}'
            'section{display:grid;grid-template-columns:66% 34%;min-height:60vh}div,aside{padding:5vw}h2{font-size:clamp(3rem,9vw,8rem);line-height:1}b{display:inline-block;margin-top:30px;padding:16px 30px}</style>' + sec)


def three(t):
    c = [norm(x) for x in t.split(',') if x.strip()]
    if len(c) != 3:
        raise SystemExit('Give exactly three colours: "#60,#30,#10".')
    return c


def cmd_match(a):
    cols = [norm(x) for x in (a.colour or '').split(',') if x.strip()][:3]
    if a.logo:
        if not Path(a.logo).is_file():
            raise SystemExit(f'No file "{a.logo}".')
        found, ground = (from_svg if a.logo.lower().endswith('.svg') else from_picture)(a.logo)
        print('in the logo:', ', '.join(f'{c} {word(c)}' for _, c in found) or 'nothing readable', f'on {ground}' if ground else '')
        m, s = pick(found)
        if not m and ground and lch(ground)[1] >= .04:
            m = ground
        cols = [x for x in (m, s) if x] + cols
        if not m:
            print('the logo has no colour of its own, so the words decide')
    if not cols and not a.words.strip():
        raise SystemExit('Say something about the brand: --words "fish taverna, warm", or --colour "#hex", or --logo file.')
    P = match(cols[:3], a.words)
    if not P:
        raise SystemExit('These colours do not fit into any good trio. Keep only the most important one.')
    if a.words and not any(r['hit'] for r in P):
        print('no word was recognised (say the trade and the character); order is by colour only' if cols else 'no word was recognised: say the trade and the character, for example "coffee warm"')
        if not cols:
            return
    for r in P:
        print(f'\n{r["name"]}: {r["character"]} (also for: {r["fits"]})' + (' with your colour in place' if cols else ''))
        show(r['t'])
    save(a, P)


def cmd_new(a):
    seed = a.seed if a.seed is not None else random.randrange(100000)
    cols = [norm(x) for x in (a.colour or '').split(',') if x.strip()][:2]
    P = invent(cols, a.words, seed)
    if not P:
        raise SystemExit('Nothing good came out with these colours. Give one colour only, or none.')
    print(f'{len(P)} new trios, seed {seed} (the same seed gives the same ones, another seed gives others)')
    for r in P:
        print('\n' + r['name'])
        show(r['t'])
    save(a, P)


def save(a, P):
    if a.out:
        o = Path(a.out)
        o.mkdir(parents=True, exist_ok=True)
        for k, r in enumerate(P, 1):
            (o / f'colours-{k}.css').write_text(f'/* {r["name"]} */\n' + css(r['t']), 'utf-8')
        (o / 'preview.html').write_text(preview(P, a.name), 'utf-8')
        print(f'\nwritten to {o}: preview.html and colours-1.css to colours-{len(P)}.css')


def cmd_judge(a):
    t = three(a.colours)
    show(t)
    s = judge(t)[0]
    print('verdict: ' + ('they belong together' if s >= 85 else 'works with care' if s >= 70 else 'they do not fit like this'))
    if s < 85:
        k = max(range(3), key=lambda i: lch(t[i])[1])
        P = [r for r in match([t[k]], '')][:2]
        for r in P:
            print(f'\ninstead, keeping {t[k]}: {r["name"]}')
            show(r['t'])


def cmd_measure(a):
    cols = three(a.colours)
    im = picture(a.shot).convert('RGB')
    im.thumbnail((240, 240))
    L = [lab(c) for c in cols]
    hit, other, cache = [0, 0, 0], 0, {}
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if p not in cache:
                q = lab('#%02x%02x%02x' % p)
                d = [math.dist(q, m) for m in L]
                i = d.index(min(d))
                cache[p] = i if d[i] < .07 else -1
            i = cache[p]
            if i < 0:
                other += 1
            else:
                hit[i] += 1
    n = sum(hit)
    if not n:
        raise SystemExit('None of the three colours is in this picture.')
    s = [x / n for x in hit]
    print(f'60 {s[0]:.0%}   30 {s[1]:.0%}   10 {s[2]:.0%}   (text, photos and other colours: {other / (w * h):.0%} of the picture, not counted)')
    say = []
    if not .5 <= s[0] <= .75: say.append('the ground is ' + ('too small, another colour competes with it' if s[0] < .5 else 'almost everything: give the second colour one big surface'))
    if not .18 <= s[1] <= .42: say.append('the second colour is ' + ('too small to be noticed' if s[1] < .18 else 'as strong as the ground: choose which one leads'))
    if s[2] > .16: say.append('too much accent: keep it for the one action')
    if s[2] < .01: say.append('the accent is missing on this screen')
    print('balance: ' + ('good' if not say else '; '.join(say)))


def cmd_sheet(a):
    c = three(a.colours)
    svg = Path(a.mark).read_bytes()
    if b'<svg' not in svg[:4000].lower():
        raise SystemExit('The mark must be an SVG file.')
    u = 'data:image/svg+xml;base64,' + base64.b64encode(svg).decode()
    im = lambda s, f='': f'<img src="{u}" width="{s}" height="{s}" alt="" style="{f}">'
    row = lambda bg, fg, t, f='': f'<div style="background:{bg};color:{fg}">{im(150, f)}<p>{t}</p></div>'
    ik = lambda g: ink(g, *lch(c[1])[2:0:-1])
    body = ('<h1>' + html.escape(a.name) + '</h1><section>' + ''.join(row(x, ik(x), t) for x, t in zip(c, ('on 60', 'on 30', 'on 10'))) + '</section><section>'
            + row('#fff', '#000', 'one colour, black', 'filter:brightness(0)') + row('#000', '#fff', 'one colour, white', 'filter:brightness(0) invert(1)') + row('#fff', '#000', 'as grey', 'filter:grayscale(1)')
            + '</section><section class="s"><div>' + ''.join(im(s) for s in (96, 48, 32, 24, 16)) + '<p>96, 48, 32, 24 and 16 pixels</p></div><div>' + im(150, 'filter:blur(5px)') + '<p>seen from across the street</p></div><div>'
            + im(150, 'transform:rotate(180deg)') + im(150, 'transform:scaleX(-1)') + '<p>upside down and mirrored: does it show something else?</p></div></section>')
    o = Path(a.out or 'logo-sheet.html')
    o.write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Logo test sheet</title><style>*{box-sizing:border-box;margin:0}body{font:16px/1.5 system-ui;padding:24px;background:#8a8f98}'
                 'h1{font-size:28px;margin-bottom:16px}section{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:12px}section div{padding:30px;text-align:center;min-height:240px}.s div{background:#fff}img{margin:6px;vertical-align:middle;object-fit:contain}</style>' + body, 'utf-8')
    print(f'{o} written. Open it, or photograph it, and look at every field.')


def cmd_outline(a):
    try:
        from fontTools.ttLib import TTFont
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
    except ImportError:
        raise SystemExit('outline needs fonttools: python -m pip install fonttools')
    f = TTFont(a.font, fontNumber=0)
    g, m, k, x, d, lost = f.getGlyphSet(), f.getBestCmap(), 1000 / f['head'].unitsPerEm, 0, '', []
    for ch in a.text:
        n = m.get(ord(ch))
        if not n:
            lost.append(ch)
            continue
        p = SVGPathPen(g, lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        g[n].draw(TransformPen(p, (k, 0, 0, -k, x, 800)))
        d += p.getCommands()
        x += g[n].width * k + a.tracking
    if lost:
        raise SystemExit('The font has no letter for: ' + ' '.join(lost) + '. Choose another font.')
    o = Path(a.out or 'wordmark.svg')
    o.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x:.0f} 1100"><title>{html.escape(a.text)}</title><path d="{d}"/></svg>\n', 'utf-8')
    lic = next((str(r) for r in f['name'].names if r.nameID == 13), '') if 'name' in f else ''
    print(f'{o} written, {len(a.text)} letters. No kerning is applied: correct the gaps by eye.\nlicence in the font: {lic[:160] or "none stated, check it before using the font in a logo"}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('match'); q.add_argument('--colour', '--color'); q.add_argument('--words', default=''); q.add_argument('--logo'); q.add_argument('--out'); q.add_argument('--name', default='Name'); q.set_defaults(f=cmd_match)
    q = s.add_parser('new'); q.add_argument('--colour', '--color'); q.add_argument('--words', default=''); q.add_argument('--seed', type=int); q.add_argument('--out'); q.add_argument('--name', default='Name'); q.set_defaults(f=cmd_new)
    q = s.add_parser('judge'); q.add_argument('colours'); q.set_defaults(f=cmd_judge)
    q = s.add_parser('measure'); q.add_argument('shot'); q.add_argument('--colours', '--colors', required=True); q.set_defaults(f=cmd_measure)
    q = s.add_parser('sheet'); q.add_argument('mark'); q.add_argument('--colours', '--colors', required=True); q.add_argument('--name', default='Logo'); q.add_argument('--out'); q.set_defaults(f=cmd_sheet)
    q = s.add_parser('outline'); q.add_argument('font'); q.add_argument('text'); q.add_argument('--tracking', type=float, default=0); q.add_argument('--out'); q.set_defaults(f=cmd_outline)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
