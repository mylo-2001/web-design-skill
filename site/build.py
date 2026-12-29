"""Writes ../index.html, the live page of this repository.  python -X utf8 site/build.py
New demo: add a line to DEMOS (file#part opens at that part; clip = name in media/, or a picture in site/posters/)."""
import re, html, pathlib
H = pathlib.Path(__file__).parent; R = H.parent
D = 'skills/agent-design/references/design-terms/demos/'; P = 'skills/agent-design/references/product-stages/demos/'
REPO = 'https://github.com/mylo-2001/web-design-skill'; URL = 'https://mylo-2001.github.io/web-design-skill/'
# file, name, trade, ground, ink, button, button text
SITES = [l.split('|') for l in '''01-eshop|Oriel|Candle shop|#ece7df|#17140f|#17140f|#ece7df
02-saas|Forkbay|Developer tool|#0a0c0a|#e6ebe4|#c8f53c|#0a0c0a
03-barbershop|Strop & Steel|Barbershop|#4e0f14|#efe6d4|#efe6d4|#4e0f14
04-ai|Marginalia|AI assistant|#07080a|#e9edf2|#e9edf2|#07080a
05-restaurant|Το Αλάτι|Taverna, in Greek|#f7f8f5|#123563|#123563|#ffffff
06-architecture|Okkerlund Raum|Architects|#ffffff|#0d0d0d|#0d0d0d|#ffffff
07-gym|Hardcount|Boxing gym|#0a0a0a|#f2f2ee|#d4ff1a|#000000
08-realestate|Parcel & Pane|Flats on a map|#f4f6f8|#1f2b37|#1f2b37|#ffffff
09-lawfirm|Halberd & Wren|Solicitors|#111c33|#f3eee2|#f3eee2|#111c33
10-dental|Μέντα|Dentist, in Greek|#d9f4e9|#0d4a3d|#0d4a3d|#ffffff
11-fashion|Nullform|Streetwear|#0f0f0e|#ecebe4|#ecebe4|#0f0f0e
12-coffee|Fennick|Coffee roaster|#24150e|#fbf3e6|#e8c79c|#24150e
13-festival|Oscilla|Music festival|#050505|#f2f2f2|#c8ff1a|#050505
14-fintech|Tallow|Finance app|#ffffff|#0a4a46|#0a4a46|#ffffff
15-travel|Αλμύρα|Island travel, in Greek|#f5fbfd|#0d2b45|#0d2b45|#ffffff
16-photographer|Ilse Varga|Photographer|#1c0d0a|#efe5d8|#efe5d8|#1c0d0a
17-hotel|Anavra|Cliff hotel|#ece2cf|#2a2a1f|#4f5a2c|#fbf9f4
18-ev|Varn|Electric car|#111316|#e7ebef|#36b6ff|#06121b
19-bakery|Pistache & Rose|Patisserie|#f7d9df|#3d2218|#3d2218|#fff6ee
20-nonprofit|Hundred Hills|Tree planting|#f6f3ea|#1d4a2f|#1d4a2f|#f6f3ea
21-aegean-salt|Aegean Salt|Greek salt pans|#f6f5eb|#103f76|#103f76|#f6f5eb
22-maison-numero|Maison Numéro|Fine fragrance|#350811|#ffe1c4|#ffe1c4|#350811
23-atelier-thread|Atelier Thread|Knitwear studio|#ede6d7|#371211|#371211|#ede6d7
24-observatory|Observatory 1894|Astronomy museum|#091d38|#ffebc5|#ffebc5|#091d38
25-ink-reserve|Ink Reserve|Collectors’ editions|#062721|#f1dfab|#f1dfab|#062721
26-paper-stories|Paper Stories|Picture theatre|#ffe7bb|#452118|#452118|#ffe7bb
27-midnight-diner|Midnight Diner|Late-night kitchen|#ffcf51|#441516|#441516|#ffcf51
28-motion-archive|Motion Archive|Animation studio|#201c24|#ffecd0|#ffecd0|#201c24
29-dune-retreat|Dune Retreat|Desert hotel|#f6ebd9|#4b281b|#4b281b|#f6ebd9
30-second-sight|Second Sight|Creative direction|#1228a1|#fffada|#fffada|#1228a1'''.split('\n')]
START = 2
DEMOS = [
 ('Ten small worlds that feel huge', [
    ('worlds-ten#hedge', 'm-1210', 'Hedge camera'),
    ('worlds-ten#dome', 'm-1211', 'Glass palace'),
    ('worlds-ten#lake', 'm-1212', 'Lake wake'),
    ('worlds-ten#river', 'm-1213', 'River to the sea'),
    ('worlds-ten#canopy', 'm-1214', 'Canopy city'),
    ('worlds-ten#seasons', 'm-1215', 'Season shift'),
    ('worlds-ten#shoal', 'm-1216', 'Shoal depth'),
    ('worlds-ten#farm', 'm-1217', 'Farm roads'),
    ('worlds-ten#paper', 'm-1218', 'Paper forest'),
    ('worlds-ten#shaft', 'm-1219', 'Bottomless shaft'),
 ]),
 ('Twenty-one design words, with and without', [
    ('design-words#kinetic', 'm-1189', 'Kinetic typography: words that act'),
    ('design-words#aberration', 'm-1190', 'Chromatic aberration: colours that slip'),
    ('design-words#glass', 'm-1191', 'Glassmorphism: frosted glass'),
    ('design-words#optical', 'm-1192', 'Optical alignment: where it looks right'),
    ('design-words#squircle', 'm-1193', 'Squircle: a softer corner'),
    ('design-words#masked', 'm-1194', 'Masked reveal: lines from behind an edge'),
    ('design-words#mesh-reveal', 'm-1195', 'Mesh reveal: a picture on a net'),
    ('design-words#mesh-gradient', 'm-1196', 'Mesh gradient: colours that melt'),
    ('design-words#parallax', 'm-1197', 'Parallax: near and far'),
    ('design-words#dithering', 'm-1198', 'Dithering: two colours, many shades'),
    ('design-words#bento', 'm-1199', 'Bento grid: size says what matters'),
    ('design-words#stagger', 'm-1200', 'Stagger: one after the other'),
    ('design-words#overshoot', 'm-1201', 'Overshoot: a little too far'),
    ('design-words#duotone', 'm-1202', 'Duotone: two inks'),
    ('design-words#tabular', 'm-1203', 'Tabular figures: numbers that stay still'),
    ('design-words#rubber', 'm-1204', 'Rubber banding: the end that gives way'),
    ('design-words#halftone', 'm-1205', 'Halftone: dots like a newspaper'),
    ('design-words#variable', 'm-1206', 'Variable font: weight that moves'),
    ('design-words#skeuomorphism', 'm-1207', 'Skeuomorphism: a knob you can turn'),
    ('design-words#scrim', 'm-1208', 'Scrim: a shade for the words'),
    ('design-words#negative', 'm-1209', 'Negative space: room to breathe'),
 ]),
 ('Five navigations that open well', [
    ('navigations-five#n1163', 'm-1163', 'A drop-down whose picture follows you'),
    ('navigations-five#n1164', 'm-1164', 'A header that grows into a panel'),
    ('navigations-five#n1165', 'm-1165', 'Links that lay under the page'),
    ('navigations-five#n1166', 'm-1166', 'A bubble that becomes the second menu'),
    ('navigations-five#n1167', 'm-1167', 'A bar that opens upwards'),
 ]),
 ('Fifteen scroll effects', [
    ('scroll-fifteen#top', 'm-1168', 'A headline that grows'),
    ('scroll-fifteen#fan', 'm-1169', 'Cards that fan out'),
    ('scroll-fifteen#list', 'm-1170', 'Tiles that lean with your speed'),
    ('scroll-fifteen#inside', 'm-1171', 'Cards that turn over'),
    ('scroll-fifteen#made', 'm-1172', 'A timeline that fills'),
    ('scroll-fifteen#fruit', 'm-1173', 'Rows from left and right'),
    ('scroll-fifteen#cold', 'm-1174', 'A tunnel of lollies'),
    ('scroll-fifteen#app', 'm-1175', 'A phone that stays'),
    ('scroll-fifteen#map', 'm-1176', 'A map that comes up flat'),
    ('scroll-fifteen#wide', 'm-1177', 'Letters that make room'),
    ('scroll-fifteen#snaps', 'm-1178', 'Pictures that tidy themselves'),
    ('scroll-fifteen#shut', 'm-1179', 'Strips that fold away'),
    ('scroll-fifteen#wall', 'm-1180', 'One tile, then fifteen'),
    ('scroll-fifteen#fan', 'm-1181', 'Dots that show the way'),
    ('scroll-fifteen#fan', 'm-1182', 'A button that comes along'),
 ]),
 ('Seven page transitions', [
    ('page-transitions-seven#tea', 'tr-bend', 'Bending images'),
    ('page-transitions-seven#kites', 'tr-scribble', 'Blue scribble'),
    ('page-transitions-seven#keys', 'tr-clip', 'Clip reveal'),
    ('page-transitions-seven#bells', 'tr-sweep', 'Fade and sweep'),
    ('page-transitions-seven#shells', 'tr-stack', 'Colour stack'),
    ('page-transitions-seven#hats', 'tr-diagonal', 'Diagonal clip reveal'),
    ('page-transitions-seven#lamps', 'tr-logo', 'Logo cover'),
 ]),
 ('Five accordions', [
    ('accordions-five#pan', 'ac-panels', 'Image panels'),
    ('accordions-five#cab', 'ac-features', 'Features that show themselves'),
    ('accordions-five#stops', 'ac-full', 'A full-screen accordion'),
    ('accordions-five#say', 'ac-voices', 'Voices side by side'),
    ('accordions-five#ask', 'ac-small', 'The classic, with care'),
 ]),
 ('Seven footers, live', [
    ('footers-live-seven#f356', 'ft-frost', 'Frosted glass'),
    ('footers-live-seven#f357', 'ft-reveal', 'Under the page'),
    ('footers-live-seven#f358', 'ft-letters', 'Letters that stretch'),
    ('footers-live-seven#f359', 'ft-parallax', 'Hills at different speeds'),
    ('footers-live-seven#f360', 'ft-logo', 'A blurred logo'),
    ('footers-live-seven#f361', 'ft-stairs', 'A staircase'),
    ('footers-live-seven#f362', 'ft-hover', 'A picture at the pointer'),
 ]),
 ('Optical prints and engraving', [
    ('physical-phenomena#lenticular', '+print-lenticular', 'Lenticular'),
    ('physical-phenomena#heat', '+print-heat', 'Thermochromic print'),
    ('physical-phenomena#scan', '+print-scan', 'Scanimation'),
    ('physical-phenomena#engrave', '+print-engrave', 'Guilloché'),
    ('physical-phenomena#loom', '+print-loom', 'Jacquard'),
 ]),
 ('Paper, thread and moving pictures', [
    ('physical-phenomena#drum', '+print-drum', 'Zoetrope'),
    ('physical-phenomena#wheel', '+print-wheel', 'Volvelle'),
    ('physical-phenomena#sand', '+print-sand', 'Kinetic sand'),
    ('physical-phenomena#stars', '+print-stars', 'Planisphere'),
    ('physical-phenomena#iris', '+print-iris', 'Pinhole camera'),
 ]),
 ('Instruments and the elements', [
    ('physical-phenomena#receipt', '+print-receipt', 'Thermal receipt'),
    ('physical-phenomena#trace', '+print-trace', 'Seismograph'),
    ('physical-phenomena#story', '+print-story', 'Kamishibai'),
    ('physical-phenomena#cut', '+print-cut', 'Guillotine'),
    ('physical-phenomena#tide', '+print-tide', 'Tidal interface'),
 ]),
 ('Ten high-craft transitions', [('transitions-ten#toys','m-1139','An arc into the basket'),('transitions-ten#post','m-1143','A postcard sucked into its button'),('transitions-ten#up','m-1140','A ball that squashes and stretches'),('transitions-ten#ask','m-1138','A screen edge that glows while it thinks'),('transitions-ten#basket','m-1145','A total that rolls like an odometer'),('transitions-ten#basket','m-1141','A word that turns into another'),('transitions-ten#basket','m-1147','A ring that becomes a tick'),('transitions-ten#train','m-1144','Icons that blur into each other'),('transitions-ten#up','m-1142','Buttons that fan out in turn'),('transitions-ten#up','m-1146','An icon that opens into search')]),
 ('Five details that feel expensive', [('premium-details-five#top','m-1134','An edge that glows like the photo'),('premium-details-five#bar','m-1133','A menu that changes shape'),('premium-details-five#why','m-1135','A quiet bento grid'),('premium-details-five#nights','m-1136','Panels that stack from both sides'),('premium-details-five#book','m-1137','A footer under the page')]),
 ('First screens', [('scenes-nine','m-1113','Particles, light beams and coffee'),('heroes-seven','h-987','Seven first screens that do something'),('own-heroes-text-buttons','m-1096','Billboard, loom, tide and wax seal'),('heroes-twenty','h-globe','Twenty animated heroes'),('styles-fifteen','styles-fifteen','Fifteen design styles')]),
 ('Things with a body', [('plus-ten','p-burn','Paper that burns, fur, frost and sushi'),('object-sections-ten','o-lemons','Sections with an object in them'),('demo-sections-ten','l-crates','Sections built on one gesture'),('webgl-seven','s-grass','Grass, a galaxy and a night city'),('named-six','n-critters','Fuzzy critters and glass folders'),('forest-to-atoms','m-1057','From a forest to one atom')]),
 ('Scroll and text', [('scroll-seven','m-1000','Seven scroll transitions'),('section-transitions-seven','m-1020','From one section into the next'),('text-scroll-seven','m-992','Text that moves with the scroll'),('text-eighteen','txt-fall','Eighteen text animations'),('image-sections-seven','i-orbit','Pictures that move with the scroll'),('carousels-ten','c-rolodex','Carousels and product films'),('effects-xix','x-storm','Seventeen page effects')]),
 ('Menus and footers', [('own-navs-footers','m-1087','Buoys, a folded map, a receipt'),('navigations-seven','m-1058','Seven navigations'),('footers-seven','m-1013','Seven footers'),('menus-and-states-thirteen','m-drill','Menus and button states')]),
 ('Sections', [('cards-seven','m-1069','Seven card effects'),('services-seven','svc-cards','Seven services sections'),('team-seven','m-1007','Seven ways to show a team'),('testimonials-seven','t-tilt','Seven testimonial sections'),('portfolio-five','+portfolio-five','Five things a portfolio needs')]),
 ('Apps and small motions', [('small-motions-fifteen','small-water','Fifteen small motions on one page'),('app-parts-twelve','m-1049','Twelve app parts'),('app-features-twenty','q-app','Twenty features a finished app has'),('app-controls-ten','+app-controls-ten','Ten controls you can feel'),('app-screen-eighteen','m-1027','Eighteen rules for an app screen'),('everyday-seven','e-bill','Seven everyday tools'),('charts-fifteen','c-sankey','Fifteen animated charts'),('creative-fifteen','k-dandelion','Fifteen creative effects'),('ui-motion-fifteen','u-load','Fifteen interface motions'),('ai-motion-fifteen','a-paint','Fifteen motions for AI tools'),('details-fifteen','d-plane','Fifteen small details'),('button-hovers','buttons','Eleven button hovers')]),
 ('Ready code and small tools', [('effects-xv','+effects-xv','A header that opens in steps'),('effects-xvi','+effects-xvi','Pictures rebuilt from tiles'),('interface-tips','+interface-tips','States, sheets and placeholders'),('type-scale','+type-scale','Type sizes, before and after'),('skills/agent-design/references/code-motion/demos/loop','+loop','A film loop drawn by code')]),
 ('Shops', [(P+'colour-flood','shop-flood','One product, one colour, one word'),(P+'outfit-ring','shop-ring','Shop the whole look'),(P+'rail-and-builder','shop-rail','Clothes rail and build-your-own bowl')]),
]
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def cr(a, b): a, b = sorted((lum(a), lum(b))); return (b + .05) / (a + .05)
for s in SITES: assert cr(s[3], s[4]) >= 7 and cr(s[5], s[6]) >= 4.5, s
e = html.escape
font = (R / D / 'small-motions-fifteen.html').read_text('utf8')
faces = ''.join(re.search(r'@font-face\{[^}]*' + n + r'["\';,][^}]*\}', font).group(0) for n in ('DsSwiss', 'DsSwissText'))
tabs = ''.join(f'<li><button type="button" data-i="{i}" aria-pressed="{"true" if i == START else "false"}"><img src="site/thumbs/{s[0]}.webp" width="320" height="200" alt=""{"" if i < 9 else " loading=lazy"}><b>{e(s[1])}</b><span>{e(s[2])}</span></button></li>' for i, s in enumerate(SITES))
def card(f, clip, name, big):
    f, _, at = f.partition('#'); f = (f if '/' in f else D + f) + '.html'; at = at and '#' + at; assert (R / f).exists(), f
    if clip[0] == '+': img, mv = f'site/posters/{clip[1:]}.webp', ''
    else: img, mv = f'media/{clip}-poster.png', f' data-clip="media/{clip}.webp"'
    assert (R / img).exists(), img
    return f'<li{" class=big" if big else ""}><a href="{f}{at}"><img src="{img}"{mv} width="560" height="350" loading="lazy" alt=""><span>{e(name)}</span></a></li>'
fx = ''.join(f'<section class="grp"><h3>{e(g)}</h3><ul>{"".join(card(*x, i == 0) for i, x in enumerate(l))}</ul></section>' for g, l in DEMOS)
n = len({x[0].split('#')[0] for _, l in DEMOS for x in l})
t = (H / 'page.html').read_text('utf8').replace('{{BA}}', (H / 'before-after.html').read_text('utf8'))
for k, v in dict(FACES=faces, TABS=tabs, FX=fx, N=str(n), REPO=REPO, URL=URL, JS_SITES=__import__('json').dumps([[s[0], s[1], s[2], *s[3:]] for s in SITES], ensure_ascii=False), G=SITES[START][3], I=SITES[START][4], B=SITES[START][5], BI=SITES[START][6], S0=SITES[START][0], N0=e(SITES[START][1]), T0=e(SITES[START][2])).items(): t = t.replace('{{' + k + '}}', v)
assert '{{' not in t
(R / 'index.html').write_text(t, 'utf8', newline='\n'); print('index.html', len(t.encode()) // 1024, 'KB', n, 'demos')
