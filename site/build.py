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
 ('A photo lab that listens', [
    ('photo-lab-ten#melt', 'm-1460', 'Two photos that melt together'),
    ('photo-lab-ten#voice', 'm-1461', 'A glow that follows your voice'),
    ('photo-lab-ten#acc', 'm-1462', 'Picture accordion'),
    ('photo-lab-ten#beam', 'm-1463', 'Light around the prompt while it works'),
    ('photo-lab-ten#make', 'm-1464', 'Create button that becomes the menu'),
    ('photo-lab-ten#metal', 'm-1465', 'Liquid metal button'),
    ('photo-lab-ten#ring', 'm-1466', 'A ring that speaks'),
    ('photo-lab-ten#bend', 'm-1467', 'Divider whose ends come later'),
    ('photo-lab-ten#orbs', 'm-1468', 'Dots that show what is happening'),
    ('photo-lab-ten#wave', 'm-1469', 'A wave of colour to the next view'),
 ]),
 ('Seven ways from page to page', [
    ('ice-cream-transitions-seven#rainbow', 'm-1470', 'Rainbow wipe'),
    ('ice-cream-transitions-seven#layers', 'm-1471', 'Layered slide'),
    ('ice-cream-transitions-seven#swap', 'm-1472', 'Content swap'),
    ('ice-cream-transitions-seven#down', 'm-1473', 'Vertical wipe'),
    ('ice-cream-transitions-seven#letters', 'm-1474', 'Letters between two pages'),
    ('ice-cream-transitions-seven#shrink', 'm-1475', 'Shrinking page'),
    ('ice-cream-transitions-seven#up', 'm-1476', 'Upward wipe'),
 ]),
 ('Fourteen colour worlds', [
    ('colour-worlds-fourteen#warm', 'm-1477', 'One page, repainted'),
 ]),
 ('Ten lessons at a sailing school', [
    ('sailing-school-ten#wind', 'm-1450', 'A wind you can turn'),
    ('sailing-school-ten#seats', 'm-1451', 'Seat plan with "sit us together"'),
    ('sailing-school-ten#chart', 'm-1452', 'Chart above, cut below'),
    ('sailing-school-ten#knot', 'm-1453', 'A knot that ties itself'),
    ('sailing-school-ten#flags', 'm-1454', 'Your name in signal flags'),
    ('sailing-school-ten#year', 'm-1455', 'A year as a spiral that unrolls'),
    ('sailing-school-ten#vote', 'm-1456', 'Votes that change their shape'),
    ('sailing-school-ten#hold', 'm-1457', 'Circles inside circles'),
    ('sailing-school-ten#warm', 'm-1458', 'A planet with lines of equal warmth'),
    ('sailing-school-ten#bars', 'm-1459', 'A picture made of bars'),
 ]),
 ('Five hotels that share nothing', [
    ('five-hotels#film', 'm-1445', 'The Last Ferry: fullscreen film, camera from the ferry into one lit window'),
    ('five-hotels#cover', 'm-1446', 'Kolumne: magazine cover, vertical index, rooms as articles that run sideways'),
    ('five-hotels#quiet', 'm-1447', 'Four Rooms: one sentence, then a paper screen that slides open'),
    ('five-hotels#stack', 'm-1448', 'Stack: a house of blocks that comes apart, round menu, windows to switch off'),
    ('five-hotels#island', 'm-1449', 'Casa Levante: a walking-time map instead of a picture, a dock, layered hills'),
 ]),
 ('Ten things in a small hotel', [
    ('small-hotel-ten#pool', 'm-1435', 'Headline on the pool floor'),
    ('small-hotel-ten#fog', 'm-1436', 'Fogged window'),
    ('small-hotel-ten#lamp', 'm-1437', 'Lamp with a pull cord'),
    ('small-hotel-ten#key', 'm-1438', 'Swinging room key'),
    ('small-hotel-ten#vinyl', 'm-1439', 'Record player'),
    ('small-hotel-ten#shelf', 'm-1440', 'Spines that turn'),
    ('small-hotel-ten#sun', 'm-1441', 'Letters as a sundial'),
    ('small-hotel-ten#foil', 'm-1442', 'Number from foil balloons'),
    ('small-hotel-ten#trunk', 'm-1443', 'Peeling stickers'),
    ('small-hotel-ten#post', 'm-1444', 'Postcard that becomes a plane'),
 ]),
 ('A landing page in ten sections', [
    ('slow-post-ten#carriers', 'm-1419', 'Headline brought by carriers'),
    ('slow-post-ten#train', 'm-1420', 'Steps as a train'),
    ('slow-post-ten#drum', 'm-1421', 'Facts on a drum'),
    ('slow-post-ten#cards', 'm-1422', 'Prices as a hand of cards'),
    ('slow-post-ten#quotes', 'm-1423', 'Quotation mark from dots'),
    ('slow-post-ten#clocks', 'm-1424', 'Desk clocks'),
    ('slow-post-ten#chat', 'm-1425', 'Questions as a chat'),
    ('slow-post-ten#box', 'm-1426', 'Mailbox that watches the form'),
    ('slow-post-ten#bands', 'm-1427', 'Menu of bands'),
    ('slow-post-ten#basket', 'm-1428', 'Waste basket footer'),
 ]),
 ('Six interactive website sections', [
    ('studio-sections-six#reels', 'm-1429', 'Portfolio reels that align'),
    ('studio-sections-six#directory', 'm-1430', 'A picture between menu words'),
    ('studio-sections-six#format', 'm-1431', 'One campaign in three formats'),
    ('studio-sections-six#report', 'm-1432', 'A number that splits the chart'),
    ('studio-sections-six#notes', 'm-1433', 'How a scent changes'),
    ('studio-sections-six#identity', 'm-1434', 'A logo that sheds words'),
 ]),
 ('One soap, five minimal looks', [
    ('minimal-looks-five#bauhaus', 'm-1414', 'Bauhaus'),
    ('minimal-looks-five#japandi', 'm-1415', 'Japandi'),
    ('minimal-looks-five#bento', 'm-1416', 'Minimal bento'),
    ('minimal-looks-five#label', 'm-1417', 'Utilitarian label'),
    ('minimal-looks-five#bio', 'm-1418', 'Biomorphic'),
 ]),
 ('Ten scenes for one small shop', [
    ('kite-shop-ten#tiles', 'm-1404', 'Tiles that make pictures'),
    ('kite-shop-ten#fan', 'm-1405', 'A year as a colour fan'),
    ('kite-shop-ten#number', 'm-1406', 'Photos form a number'),
    ('kite-shop-ten#rules', 'm-1407', 'Lines that make room'),
    ('kite-shop-ten#road', 'm-1408', 'A winding road of steps'),
    ('kite-shop-ten#figure', 'm-1409', 'A figure of round dots'),
    ('kite-shop-ten#wave', 'm-1410', 'A headline on the wind'),
    ('kite-shop-ten#post', 'm-1411', 'A signpost'),
    ('kite-shop-ten#ring', 'm-1412', 'A ring of products'),
    ('kite-shop-ten#cables', 'm-1413', 'Cables you connect'),
 ]),
 ('Seven footers that go on', [
    ('footers-endings-seven#inside', 'm-1397', 'Scroll into the product'),
    ('footers-endings-seven#world', 'm-1398', 'A small drawn world'),
    ('footers-endings-seven#dots', 'm-1399', 'A logo made of dots'),
    ('footers-endings-seven#lift', 'm-1400', 'The page lifts off its logo'),
    ('footers-endings-seven#back', 'm-1401', 'The photo steps back'),
    ('footers-endings-seven#beans', 'm-1402', 'Your cursor is a lamp'),
    ('footers-endings-seven#menu', 'm-1403', 'The menu opens by itself'),
 ]),
 ('Twelve controls from real objects', [
    ('controls-from-objects-twelve#blinds', 'm-1339', 'Blinds for brightness'),
    ('controls-from-objects-twelve#sling', 'm-1340', 'Sling to send'),
    ('controls-from-objects-twelve#cables', 'm-1341', 'Patch cables'),
    ('controls-from-objects-twelve#claw', 'm-1342', 'Claw picker'),
    ('controls-from-objects-twelve#putt', 'm-1343', 'Putt to upload'),
    ('controls-from-objects-twelve#darts', 'm-1344', 'Darts for a rating'),
    ('controls-from-objects-twelve#eraser', 'm-1345', 'Rub it out'),
    ('controls-from-objects-twelve#dog', 'm-1346', 'The longer the better'),
    ('controls-from-objects-twelve#key', 'm-1347', 'The code cuts the key'),
    ('controls-from-objects-twelve#glass', 'm-1348', 'Break the glass first'),
    ('controls-from-objects-twelve#pump', 'm-1349', 'Pump the number up'),
    ('controls-from-objects-twelve#plunger', 'm-1350', 'Pull to refresh, with a ball'),
 ]),
 ('Ten charts that answer back', [
    ('charts-that-answer-ten#race', 'm-1329', 'Race through the years'),
    ('charts-that-answer-ten#shapes', 'm-1330', 'Boxes, ring, bars'),
    ('charts-that-answer-ten#river', 'm-1331', 'River of time'),
    ('charts-that-answer-ten#trade', 'm-1332', 'Who sends to whom'),
    ('charts-that-answer-ten#lens', 'm-1333', 'A lens over the year'),
    ('charts-that-answer-ten#drag', 'm-1334', 'Drag the forecast'),
    ('charts-that-answer-ten#torn', 'm-1335', 'The honest tear'),
    ('charts-that-answer-ten#dots', 'm-1336', 'One dot, one guest'),
    ('charts-that-answer-ten#lines', 'm-1337', 'Choose by brushing'),
    ('charts-that-answer-ten#clock', 'm-1338', 'The week as a clock'),
 ]),
 ('Ten headlines you can play with', [
    ('words-that-play-ten#strings', 'm-1351', 'Pluck it'),
    ('words-that-play-ten#specks', 'm-1352', 'Dust over a secret'),
    ('words-that-play-ten#typist', 'm-1353', 'She changes her mind'),
    ('words-that-play-ten#filings', 'm-1354', 'Iron filings'),
    ('words-that-play-ten#wheel', 'm-1355', 'A wheel in the sentence'),
    ('words-that-play-ten#depth', 'm-1356', 'A word with depth'),
    ('words-that-play-ten#frame', 'm-1357', 'Reads along'),
    ('words-that-play-ten#ribbon', 'm-1358', 'Ribbon'),
    ('words-that-play-ten#cross', 'm-1359', 'About us, as a crossword'),
    ('words-that-play-ten#cut', 'm-1360', 'Cut-out letters'),
 ]),
 ('Ten ways through pictures', [
    ('galleries-and-scroll-ten#streaks', 'm-1361', 'Streaks at the edge'),
    ('galleries-and-scroll-ten#torn', 'm-1362', 'Torn off'),
    ('galleries-and-scroll-ten#year', 'm-1363', 'A year on a dial'),
    ('galleries-and-scroll-ten#fog', 'm-1364', 'Into the fog'),
    ('galleries-and-scroll-ten#horizon', 'm-1365', 'Horizon'),
    ('galleries-and-scroll-ten#pill', 'm-1366', 'Numbers in a pill'),
    ('galleries-and-scroll-ten#titles', 'm-1367', 'A wheel of titles'),
    ('galleries-and-scroll-ten#rail', 'm-1368', 'The clothes rail'),
    ('galleries-and-scroll-ten#stick', 'm-1369', 'Cards that hold hands'),
    ('galleries-and-scroll-ten#sheet', 'm-1370', 'The contact sheet'),
 ]),
 ('Ten parts for AI products', [
    ('ai-parts-ten#unsure', 'm-1371', 'Words it was not sure of'),
    ('ai-parts-ten#tree', 'm-1372', 'A tree of answers'),
    ('ai-parts-ten#lanes', 'm-1373', 'Three workers, one purse'),
    ('ai-parts-ten#hide', 'm-1374', 'Names stay here'),
    ('ai-parts-ten#scan', 'm-1375', 'From paper to form'),
    ('ai-parts-ten#gate', 'm-1376', 'When should it ask you?'),
    ('ai-parts-ten#effort', 'm-1377', 'How hard should it think?'),
    ('ai-parts-ten#memory', 'm-1378', 'What it remembers'),
    ('ai-parts-ten#cost', 'm-1379', 'The bill before the work'),
    ('ai-parts-ten#gaps', 'm-1380', 'A prompt with gaps'),
 ]),
 ('Ten little tools', [
    ('little-tools-ten#train', 'm-1381', 'Which seat stays in the shade?'),
    ('little-tools-ten#sleep', 'm-1382', 'Moon to sun'),
    ('little-tools-ten#pass', 'm-1383', 'The gate has changed'),
    ('little-tools-ten#walk', 'm-1384', 'How far is ten minutes?'),
    ('little-tools-ten#hours', 'm-1385', 'What does it cost in hours?'),
    ('little-tools-ten#desk', 'm-1386', 'Mix your trip'),
    ('little-tools-ten#pour', 'm-1387', 'Pour for how many?'),
    ('little-tools-ten#trail', 'm-1388', 'Feel the hill first'),
    ('little-tools-ten#book', 'm-1389', 'A room in a book'),
    ('little-tools-ten#lens', 'm-1390', 'What the small number does'),
 ]),
 ('Six lost pages worth finding', [
    ('lost-pages-six#globe', 'm-1391', 'Snow globe'),
    ('lost-pages-six#cat', 'm-1392', 'It was the cat'),
    ('lost-pages-six#belt', 'm-1393', 'Baggage belt'),
    ('lost-pages-six#tv', 'm-1394', 'No signal on 404'),
    ('lost-pages-six#vend', 'm-1395', '404 is stuck'),
    ('lost-pages-six#fish', 'm-1396', 'Nothing here but water'),
 ]),
 ('Ten 3D scenes to touch', [
    ('interactive-3d-ten#quarry', 'm-1309', 'The quarry comes alive'),
    ('interactive-3d-ten#rainbow', 'm-1310', 'Race through a rainbow'),
    ('interactive-3d-ten#shoe', 'm-1311', 'Build a shoe in midair'),
    ('interactive-3d-ten#orbit', 'm-1312', 'Find a bot by its orbit'),
    ('interactive-3d-ten#herd', 'm-1313', 'Herd a moving crowd'),
    ('interactive-3d-ten#towers', 'm-1314', 'Drop between towers'),
    ('interactive-3d-ten#capsule', 'm-1315', 'Crack the capsule'),
    ('interactive-3d-ten#storm', 'm-1316', 'Turn a forest into a storm'),
    ('interactive-3d-ten#inbox', 'm-1317', 'Swipe your inbox clean'),
    ('interactive-3d-ten#lanterns', 'm-1318', 'Light the whole sky'),
 ]),
 ('Ten worlds for a team of agents', [
    ('agent-worlds-ten#galaxy', 'm-1319', 'Your AI team is a galaxy'),
    ('agent-worlds-ten#watch', 'm-1320', 'Dive through a watch'),
    ('agent-worlds-ten#wave', 'm-1321', 'Ride inside a wave'),
    ('agent-worlds-ten#botcity', 'm-1322', 'Turn your bots into a city'),
    ('agent-worlds-ten#robot', 'm-1323', 'A robot with a soft spot'),
    ('agent-worlds-ten#codecity', 'm-1324', 'Race through a city of code'),
    ('agent-worlds-ten#desks', 'm-1325', 'Give your agents desks'),
    ('agent-worlds-ten#plan', 'm-1326', 'Walk into a floor plan'),
    ('agent-worlds-ten#pencil', 'm-1327', 'Race a pencil drawing'),
    ('agent-worlds-ten#bike', 'm-1328', 'Bike through Manhattan'),
 ]),
 ('Twelve words that make 3D look real', [
    ('render-words-twelve#1', 'm-1297', 'HDRI sky'),
    ('render-words-twelve#2', 'm-1298', 'Water shader'),
    ('render-words-twelve#3', 'm-1299', 'Planar reflection'),
    ('render-words-twelve#4', 'm-1300', 'Textures'),
    ('render-words-twelve#5', 'm-1301', 'Normal maps'),
    ('render-words-twelve#6', 'm-1302', 'Soft shadows'),
    ('render-words-twelve#7', 'm-1303', 'Ambient occlusion'),
    ('render-words-twelve#8', 'm-1304', 'Particles'),
    ('render-words-twelve#9', 'm-1305', 'Environment map'),
    ('render-words-twelve#10', 'm-1306', 'Volumetric light'),
    ('render-words-twelve#11', 'm-1307', 'Path tracing'),
    ('render-words-twelve#12', 'm-1308', 'Colour grade'),
 ]),
 ('One poster, twenty styles', [
    ('poster-styles-twenty#minimalism', 'm-1277', 'Minimalism'),
    ('poster-styles-twenty#maximalism', 'm-1278', 'Maximalism'),
    ('poster-styles-twenty#futuristic', 'm-1279', 'Futuristic'),
    ('poster-styles-twenty#vector', 'm-1280', 'Vector art'),
    ('poster-styles-twenty#collage', 'm-1281', 'Collage art'),
    ('poster-styles-twenty#retro', 'm-1282', 'Retro'),
    ('poster-styles-twenty#cyberpunk', 'm-1283', 'Cyberpunk'),
    ('poster-styles-twenty#popart', 'm-1284', 'Pop art'),
    ('poster-styles-twenty#glass', 'm-1285', 'Glassmorphism'),
    ('poster-styles-twenty#clay', 'm-1286', 'Clay style'),
    ('poster-styles-twenty#pixel', 'm-1287', 'Pixel art'),
    ('poster-styles-twenty#editorial', 'm-1288', 'Editorial'),
    ('poster-styles-twenty#y2k', 'm-1289', 'Y2K'),
    ('poster-styles-twenty#swiss', 'm-1290', 'Swiss design'),
    ('poster-styles-twenty#surreal', 'm-1291', 'Surreal design'),
    ('poster-styles-twenty#bohemian', 'm-1292', 'Bohemian'),
    ('poster-styles-twenty#victorian', 'm-1293', 'Victorian style'),
    ('poster-styles-twenty#graffiti', 'm-1294', 'Graffiti'),
    ('poster-styles-twenty#aurora', 'm-1295', 'Aurora'),
    ('poster-styles-twenty#handwritten', 'm-1296', 'Handwritten'),
 ]),
 ('Sixteen ways to wait', [
    ('waiting-sixteen#comet', 'm-1220', 'Comet ring'),
    ('waiting-sixteen#elastic', 'm-1221', 'Elastic dots'),
    ('waiting-sixteen#liquid', 'm-1222', 'Liquid fill'),
    ('waiting-sixteen#odometer', 'm-1223', 'Odometer'),
    ('waiting-sixteen#skeleton', 'm-1224', 'Skeleton sweep'),
    ('waiting-sixteen#halftone', 'm-1225', 'Halftone blob'),
    ('waiting-sixteen#orbit', 'm-1226', 'Tilted orbit'),
    ('waiting-sixteen#bars', 'm-1227', 'Pulse bars'),
    ('waiting-sixteen#check', 'm-1228', 'Check morph'),
    ('waiting-sixteen#button', 'm-1229', 'Button morph'),
    ('waiting-sixteen#hourglass', 'm-1230', 'Hourglass flip'),
    ('waiting-sixteen#infinity', 'm-1231', 'Infinity trace'),
    ('waiting-sixteen#shuffle', 'm-1232', 'Card shuffle'),
    ('waiting-sixteen#grid', 'm-1233', 'Grid ripple'),
    ('waiting-sixteen#thinking', 'm-1234', 'Thinking text'),
    ('waiting-sixteen#newton', 'm-1235', 'Newton’s cradle'),
 ]),
 ('Ten details of touch', [
    ('touch-details-ten#pill', 'm-1236', 'Pill split'),
    ('touch-details-ten#dock', 'm-1237', 'Dock wave'),
    ('touch-details-ten#shake', 'm-1238', 'Header shake'),
    ('touch-details-ten#step', 'm-1239', 'Step back'),
    ('touch-details-ten#tuck', 'm-1240', 'Card tuck'),
    ('touch-details-ten#lens', 'm-1241', 'Glass lens'),
    ('touch-details-ten#jiggle', 'm-1242', 'Jiggle'),
    ('touch-details-ten#wheel', 'm-1243', 'Wheel picker'),
    ('touch-details-ten#ripple', 'm-1244', 'Ripple'),
    ('touch-details-ten#dust', 'm-1245', 'Dust'),
 ]),
 ('Eight crafted footers and a menu in nine steps', [
    ('footers-scenes-eight#sky', 'm-1246', 'Sky swap'),
    ('footers-scenes-eight#high', 'm-1247', 'High key'),
    ('footers-scenes-eight#speed', 'm-1248', 'Speed lines'),
    ('footers-scenes-eight#gold', 'm-1249', 'Golden hour'),
    ('footers-scenes-eight#duo', 'm-1250', 'Duotone'),
    ('footers-scenes-eight#oil', 'm-1251', 'Oil painting'),
    ('footers-scenes-eight#star', 'm-1252', 'Starfield'),
    ('footers-scenes-eight#hatch', 'm-1253', 'Hatching'),
    ('menu-nine-steps#0', 'm-1254', 'A menu made better in nine steps'),
 ]),
 ('Twenty-two small rules', [
    ('small-rules#breathe', 'm-1255', 'Let success breathe'),
    ('small-rules#grow', 'm-1256', 'Grow, do not swap'),
    ('small-rules#blur', 'm-1257', 'Blur between icons'),
    ('small-rules#stretch', 'm-1258', 'Stretch at the end'),
    ('small-rules#wipe', 'm-1259', 'Wipe it in'),
    ('small-rules#star', 'm-1260', 'One star per screen'),
    ('small-rules#boring', 'm-1261', 'Boring is good'),
    ('small-rules#close', 'm-1262', 'Big and close'),
    ('small-rules#fewer', 'm-1263', 'Fewer options'),
    ('small-rules#fast', 'm-1264', 'Under 400 ms'),
    ('small-rules#pulse', 'm-1265', 'Pulse to confirm'),
    ('small-rules#focus', 'm-1266', 'Stage the focus'),
    ('small-rules#quotes', 'm-1267', 'Curly quotes'),
    ('small-rules#orphans', 'm-1268', 'No orphans'),
    ('small-rules#weights', 'm-1269', 'Two weights'),
    ('small-rules#dashes', 'm-1270', 'En dashes'),
    ('small-rules#size', 'm-1271', '16 px body'),
    ('small-rules#grey', 'm-1272', 'Darker grey'),
    ('small-rules#family', 'm-1273', 'One type family'),
    ('small-rules#left', 'm-1274', 'Left-aligned text'),
    ('small-rules#units', 'm-1275', 'Units together'),
    ('small-rules#links', 'm-1276', 'Underlined links'),
 ]),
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
