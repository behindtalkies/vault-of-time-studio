# Chapter 8: The counters.  Chapter 9: The ones that rose and fell.
import math, random
INK = (8, 12, 16)
WARM = (196, 150, 92)
COOL = (130, 166, 190)
STONE = (96, 96, 90)


def big_number(S, s, at, x=960, y=600, size=200, sub=None, until=None, depth=0.6):
    c = S.new(depth, at=at, fade=2.5, until=until); P.text(c, s, x, y, size, P.TEXT, 0.9, align='c')
    if sub:
        P.note(c, sub, x, y + 70, 30, align='c')


@scene(8, None, cam='in')
def map8(S):
    P.chapter_map(S, -35, 44, 14, (-77.07, 38.91), 'Georgetown, Washington', 'Chapter Eight', 'The counters', 'Historians who tried to number the civilizations',
                  '1918 – 1996', 1918, 1996, places=[(10, 50, 'EUROPE', 22), (-100, 40, 'NORTH AMERICA', 22), (-40, 35, 'Atlantic Ocean', 22)])


@scene(8, 'The first famous attempt was made by a German writer named Oswald Spengler', cam='right')
def spengler_books(S):
    c = S.new(0.3); P.sky(c, (10, 9, 9), (34, 24, 18), yh=1350)
    c = S.new(0.6); P.ground(c, 800, (40, 28, 20), (12, 9, 7))
    P.book(c, 820, 800, 110, 460, (64, 40, 34), label='1918'); P.book(c, 950, 800, 110, 460, (58, 38, 32), label='1922')
    for i in range(5):
        P.book(c, 1200 + i * 70, 800, 60, 330 + (i % 3) * 40, [(40, 52, 50), (64, 54, 36), (50, 40, 54)][i % 3], lean=4 if i == 4 else 0)
    P.lamp(S, 480, 420, 0.6, r=480, strength=0.5)
    S.drift('dust', 0.9, 100, 1000, (210, 180, 130), 0.08, v=(3, -1))
    P.label(S, 'Oswald Spengler, The Decline of the West', 'The Decline of the West', sub='two volumes, 1918 and 1922', y=960)


EIGHT = [('The Babylonian', 'Babylonian'), ('The Egyptian', 'Egyptian'), ('The Chinese', 'Chinese'), ('The Indian', 'Indian'), ('The Mesoamerican', 'Mesoamerican'), ('The Classical', 'Classical'), ('The Arabian', 'Arabian ("Magian")'), ('And the Western', 'Western')]


@scene(8, 'Spengler said that world history was not one long story of progress', cam='in')
def eight(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.text(c, "Spengler's eight great cultures", 960, 180, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, s) in enumerate(EIGHT):
        x = 360 + (i % 4) * 400; y = 400 + (i // 4) * 260
        c = S.new(0.6, at=ph, fade=2); P.col(c, (130, 142, 136), 0.5); c.set_line_width(1.5); c.arc(x, y - 40, 70, 0, 6.2832); c.stroke(); P.text(c, str(i + 1), x, y - 22, 54, (200, 170, 124), 0.9, align='c'); P.text(c, s, x, y + 76, 28, P.TEXT, 0.9, italic=True, align='c')


@scene(8, 'Each of them, he believed, lived like a plant or like a year', cam='left')
def seasons(S):
    P.night(S, 'night', yh=700, stars=300, clouds=0.25)
    c = S.new(0.5); P.ridge(c, 700, 20, 801, (18, 26, 30), (8, 11, 13))
    c = S.new(0.75); P.ground(c, 800, (22, 28, 24), (8, 10, 9))
    for i, (kind, nm, cc) in enumerate([('birch', 'spring', (40, 80, 50)), ('oak', 'summer', (26, 70, 40)), ('oak', 'autumn', (120, 70, 30)), ('bare', 'winter', (60, 66, 70))]):
        x = 330 + i * 420; P.tree(c, x, 802, 330, kind, cc, seed=i); P.note(c, nm, x, 870, 30, align='c')
    S.drift('dust', 0.9, 200, 820, (200, 190, 160), 0.12, v=(5, 4))
    P.fore(S, 1030, 3, (6, 8, 8))
    P.label(S, 'about a thousand years each', 'Each flourished for about a thousand years', sub='most scholars rejected the scheme as too rigid', y=200)


@scene(8, 'The second attempt was far larger', cam='right')
def toynbee_shelf(S):
    c = S.new(0.3); P.sky(c, (9, 10, 12), (26, 24, 22), yh=1350)
    c = S.new(0.6); P.fillp(c, [(200, 760), (1720, 760), (1720, 800), (200, 800)], (50, 36, 26))
    for i in range(12):
        P.book(c, 420 + i * 98, 760, 88, 420 + (i % 2) * 10, (50, 44, 60) if i % 2 else (56, 48, 66), label=['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][i])
    P.lamp(S, 300, 300, 0.6, r=460, strength=0.45)
    S.drift('dust', 0.9, 100, 1000, (190, 180, 170), 0.08, v=(3, -1))
    P.label(S, 'Arnold Toynbee, A Study of History', "Toynbee's book is called A Study of History", sub='twelve volumes, 1934 to 1961', y=940)
    P.label(S, 'about 7,000 pages, 3 million words', 'It runs to about seven thousand pages', y=940)


@scene(8, 'And how many did that make?', cam='in')
def toynbee_count(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, "Toynbee's count", 960, 180, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, n, s) in enumerate([('he counted nineteen major civilizations', '19', 'major civilizations'), ('or twenty-one', '21', 'or'), ('lists twenty-three', '23', 'in one later table'),
                                    ('he named three that had been cut short', '+ 3', '"abortive"'), ('And he named five more', '+ 5', '"arrested"')]):
        c = S.new(0.6, at=ph, fade=2.5); x = 300 + i * 330; P.text(c, n, x, 520, 110, P.TEXT, 0.9, align='c'); P.note(c, s, x, 590, 26, align='c')
    c = S.new(0.6, at='the total is twenty-seven or twenty-nine', fade=3); P.text(c, '= 27 or 29', 960, 830, 90, (200, 170, 124), 0.95, align='c')


@scene(8, 'Why did the number move?', cam='up')
def borders(S):
    pj = P.geo_map(S, 75, 32, 13, places=[(48, 30, 'Arab lands', 22), (60, 34, 'Persia', 22), (108, 34, 'China', 24), (139, 37, 'Japan', 20)])
    c = S.new(0.7, at='Were the Arab and Persian halves of the Islamic world', fade=3)
    P.blob(c, [pj(*p) for p in [(34, 36), (48, 37), (56, 30), (52, 16), (40, 14), (32, 26)]], WARM, 0.2, edge=WARM); P.blob(c, [pj(*p) for p in [(50, 40), (64, 38), (64, 26), (56, 26), (50, 32)]], COOL, 0.2, edge=COOL)
    c = S.new(0.7, at='Was Japan a branch of China', fade=3)
    P.blob(c, [pj(*p) for p in [(98, 42), (122, 42), (122, 24), (104, 22), (96, 30)]], WARM, 0.2, edge=WARM); P.blob(c, [pj(*p) for p in [(129, 34), (136, 34), (143, 44), (139, 44), (132, 37)]], COOL, 0.25, edge=COOL)
    P.label(S, 'one civilization, or two?', 'one civilization, or two', sub='every such decision changes the count')


@scene(8, 'Toynbee also had a theory about why civilizations rise', cam='left')
def challenge(S):
    P.night(S, 'dawn', yh=640, stars=60, sun=(1560, 650), clouds=0.2)
    c = S.new(0.5); P.ridge(c, 640, 20, 811, (50, 50, 58), (24, 24, 28))
    c = S.new(0.7); P.ground(c, 800, (44, 40, 34), (14, 13, 11))
    P.mound(c, 360, 800, 420, 60, (56, 52, 42)); P.stone(c, [(700, 800), (880, 520), (960, 470), (1060, 560), (1220, 800)], (84, 82, 76), 3); P.cliff(c, [(1420, 800), (1440, 180), (1900, 160), (1900, 800)], (70, 68, 64), 5)
    P.figure(c, 360, 742, 44, INK); P.figure(c, 950, 472, 44, INK); P.figure(c, 1400, 802, 44, INK)
    P.ziggurat(c, 965, 470, 90, 50, (120, 104, 80), tiers=2)
    for x, s in [(360, 'too little'), (960, 'a challenge met'), (1660, 'too much')]:
        P.note(c, s, x, 880, 30, align='c')
    S.drift('mist', 0.8, 600, 860, (160, 160, 150), 0.14, v=(5, 0))
    P.fore(S, 1040, 4, (8, 8, 7))
    P.label(S, 'challenge and response', 'He thought it came from challenge and response', y=220)
    P.label(S, 'its reputation sank', 'Then its reputation sank', sub='too vague to test, said the social scientists', y=220, hold=9)


@scene(8, 'The third counter was an American', cam='in')
def quigley(S):
    c = S.new(0.3); P.sky(c, (9, 10, 12), (24, 26, 28), yh=1350)
    c = S.new(0.55); P.fillp(c, [(360, 200), (1560, 200), (1560, 640), (360, 640)], (20, 34, 30)); P.col(c, (70, 54, 40)); c.set_line_width(14); c.rectangle(360, 200, 1200, 440); c.stroke()
    P.text(c, 'a civilization =', 960, 340, 44, (190, 196, 184), 0.85, italic=True, align='c')
    c = S.new(0.55, at='A civilization, he said, is a producing society with an instrument of expansion', fade=3)
    P.text(c, 'a producing society', 960, 430, 50, (200, 204, 190), 0.9, italic=True, align='c'); P.text(c, 'with an instrument of expansion', 960, 510, 50, (200, 204, 190), 0.9, italic=True, align='c')
    c = S.new(0.7); P.fillp(c, [(P.X0, 860), (P.X1, 860), (P.X1, P.Y1), (P.X0, P.Y1)], (8, 9, 10))
    r = random.Random(3)
    for i in range(22):
        x = 200 + i * 72 + r.uniform(-10, 10); P.col(c, (8, 9, 10)); c.arc(x, 850, 22, 0, 6.2832); c.fill(); c.rectangle(x - 34, 866, 68, 80); c.fill()
    c = S.new(0.6); P.figure(c, 300, 700, 150, (10, 12, 14))
    P.lamp(S, 960, 160, 0.55, r=600, strength=0.3)
    P.label(S, 'Carroll Quigley, Georgetown University', 'Carroll Quigley was born in Boston', sub='taught his course on civilizations from 1941 to 1972', y=1000)
    P.imagined(S, y=60)


SIXTEEN = ['Mesopotamian', 'Egyptian', 'Indic', 'Cretan', 'Sinic (early Chinese)', 'Hittite', 'Canaanite', 'Classical', 'Mesoamerican', 'Andean', 'Hindu', 'Islamic', 'Chinese', 'Japanese', 'Orthodox', 'Western']


@scene(8, 'By his reckoning, human beings have formed hundreds of thousands of societies', cam='right')
def sixteen(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, "Quigley's sixteen", 960, 170, 40, P.TEXT, 0.9, italic=True, align='c')
    t0 = S.time('The Mesopotamian. The Egyptian'); t1 = S.time('And the Western.')
    for i, s in enumerate(SIXTEEN):
        c = S.new(0.6, at=t0 + (t1 - t0) * i / 15.0, fade=1.5); x = 330 + (i % 4) * 420; y = 320 + (i // 4) * 150
        P.text(c, str(i + 1), x - 120, y, 26, (200, 170, 124), 0.8, align='r'); P.text(c, s, x - 100, y, 30, P.TEXT, 0.9, italic=True)
    P.label(S, 'no more than about two dozen in 10,000 years', 'no more than about two dozen civilizations', y=1000)


@scene(8, 'He believed each one passed through seven stages', cam='up')
def seven_stages(S):
    P.panel(S, glow=(960, 600, 1000))
    names = ['mixture', 'gestation', 'expansion', 'age of conflict', 'universal empire', 'decay', 'invasion']
    pts = [(260 + 1400 * k / 120.0, 800 - 460 * math.sin(math.pi * (k / 120.0) ** 0.85) ) for k in range(121)]
    P.curve(S, 0.6, pts, WARM, 0.5, 9, w=5)
    for i, s in enumerate(names):
        k = int(8 + i * 17.5); c = S.new(0.6, at=1.0 + i * 1.2, fade=1.5); x, y = pts[k]; P.col(c, P.TEXT, 0.9); c.arc(x, y, 7, 0, 6.2832); c.fill(); P.text(c, s, x, y - 26 if i < 5 else y + 46, 26, P.TEXT, 0.9, italic=True, align='c')
    P.label(S, 'seven stages', 'seven stages', y=180)


@scene(8, 'Then, in the nineteen nineties, the American political scientist Samuel Huntington', cam='left')
def huntington(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, 'Huntington: civilizations alive in the 1990s', 960, 180, 38, P.TEXT, 0.9, italic=True, align='c')
    lst = ['Western', 'Latin American', 'Orthodox', 'Chinese', 'Japanese', 'Hindu', 'Islamic']
    t0 = S.time('the Western, the Latin American'); t1 = S.time('and the Islamic')
    for i, s in enumerate(lst):
        c = S.new(0.6, at=t0 + (t1 - t0) * i / 6.0, fade=1.5); P.text(c, s, 400 + (i % 4) * 380, 400 + (i // 4) * 170, 36, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='with Africa as a possible eighth', fade=2); P.text(c, 'African (possible eighth)', 400 + 3 * 380, 570, 30, (170, 174, 160), 0.85, italic=True, align='c')
    c = S.new(0.6, at='was fiercely disputed', fade=3); P.note(c, 'fiercely disputed: cultures are not solid blocks', 960, 800, 28, align='c')


@scene(8, 'So we have eight, and nineteen, and twenty-one', cam='in')
def all_numbers(S):
    P.panel(S, glow=(960, 540, 1000))
    for i, (ph, n, who) in enumerate([('So we have eight', '8', 'Spengler'), ('and nineteen', '19', 'Toynbee'), ('and twenty-one', '21', 'Toynbee'), ('and twenty-nine', '29', 'Toynbee, with extras'),
                                      ('and sixteen', '16', 'Quigley'), ('and two dozen', '24', 'Quigley, in all'), ('and seven or eight still living', '7 – 8', 'Huntington, living')]):
        x = 300 + (i % 4) * 440; y = 400 + (i // 4) * 300; c = S.new(0.6, at=ph, fade=2); P.text(c, n, x, y, 120, P.TEXT, 0.9, align='c'); P.note(c, who, x, y + 60, 26, align='c')
    P.label(S, 'a civilization is not a thing with an edge', 'a civilization is not a thing with an edge', sub='it is a pattern people see in the flow of history', y=1010, hold=10)


@scene(8, 'There is one more counter, and his answer is the strangest of all', cam='out')
def central(S):
    pj = P.geo_map(S, 40, 28, 9.5, places=[])
    nodes = [(31, 27), (45, 32), (24, 38), (12.5, 42), (36, 34), (55, 33), (2, 48), (77, 28), (113, 34), (139, 36), (30, 60), (-75, 40), (-99, 19), (-77, -12), (28, -26), (135, -25), (106, -6)]
    c = S.new(0.8, at='Egypt and Mesopotamia stopped being separate', fade=3)
    P.line(c, [pj(*nodes[0]), pj(*nodes[1])], WARM, 4, 0.9); P.marker(S, c, *pj(*nodes[0]), 'Egypt', size=22); P.marker(S, c, *pj(*nodes[1]), 'Mesopotamia', size=22)
    t0 = S.time('that network grew'); t1 = S.time('it swallowed the last of them')
    r = random.Random(5)
    for i, n in enumerate(nodes[2:]):
        c = S.new(0.75, at=t0 + (t1 - t0) * i / 14.0, fade=3); k = r.randint(0, i + 1)
        P.line(c, [pj(*nodes[k]), pj(*n)], WARM, 2, 0.55); P.line(c, [pj(*nodes[max(0, i)]), pj(*n)], WARM, 1.5, 0.35); P.col(c, WARM, 0.9); c.arc(*pj(*n), 5, 0, 6.2832); c.fill()
    P.label(S, 'David Wilkinson: "Central Civilization"', 'He called it Central Civilization', sub='who was actually connected to whom?')
    c = S.new(0, at='It is one', fade=3, screen=True); P.text(c, 'civilizations on Earth today: 1', 960, 960, 44, P.TEXT, 0.92, italic=True, align='c')


# ---------------------------------------------------------------- Chapter 9
@scene(9, None, cam='in')
def map9(S):
    P.chapter_map(S, 5, 20, 8.4, (25.16, 35.3), 'Knossos', 'Chapter Nine', 'The ones that rose and fell', 'Crete, Anatolia, the Maya lowlands, Cambodia, the Mississippi, Zimbabwe, Rome',
                  'c. 3100 BCE – 1450 CE', -3100, 1450, extra=[(34.6, 40.0, 'Hattusa'), (-89.6, 17.2, 'Tikal'), (103.87, 13.41, 'Angkor'), (-90.06, 38.65, 'Cahokia'), (30.93, -20.27, 'Great Zimbabwe'), (12.5, 41.9, None)])


@scene(9, 'Begin on the island of Crete', cam='right')
def minoan(S):
    P.night(S, 'dawn', yh=600, stars=40, sun=(1560, 610), clouds=0.25)
    c = S.new(0.5); P.water(S, c, 600, 760, (40, 70, 90), (14, 30, 40), depth=0.5, seed=3, shine=(200, 180, 150)); P.boat(c, 400, 660, 150); P.boat(c, 760, 690, 110)
    c = S.new(0.7); P.ridge(c, 760, 30, 901, (50, 56, 44), (20, 22, 17))
    for lvl in range(3):                                             # a many-storied building around a court
        y = 740 - lvl * 78; w = 900 - lvl * 220; x = 1100 - w / 2
        P.block(c, x, y - 78, w, 78, (150, 132, 104), lvl, j=0.0, tex=False)
        for i in range(int(w / 60)):
            P.column(c, x + 30 + i * 60, y, 12, 60, (120, 50, 40), i, cap=False)
        P.line(c, [(x, y - 78), (x + w, y - 78)], (60, 50, 40), 5)
    P.fore(S, 1010, 4, (8, 9, 7), grass_rgb=(18, 26, 16))
    for i in range(4):
        P.tree(c, 300 + i * 90, 770, 120, 'pine', (10, 22, 16), seed=i)
    P.label(S, 'the Minoans', 'a Bronze Age society grew up there that we call Minoan', sub='their script, Linear A, has never been deciphered')
    P.label(S, 'paved roads, drains, clay water pipes', 'They had paved roads, drains, and clay pipes for water', hold=8)
    P.imagined(S, 'reconstruction simplified')


@scene(9, 'Around sixteen hundred before the common era, the volcano of Thera erupted', cam='in')
def thera(S):
    P.night(S, 'dusk', yh=640, stars=60, clouds=0.4)
    c = S.new(0.45); P.stone(c, [(700, 640), (880, 470), (960, 440), (1050, 470), (1240, 640)], (40, 36, 40), 3, tex=False)
    S.glow(960, 430, 220, (220, 110, 50), 0.45, strength=0.4, flicker=0.25, rate=0.6)
    S.drift('cloud', 0.4, -200, 480, (90, 80, 84), 0.7, v=(9, -3), scale=260)
    c = S.new(0.7); P.water(S, c, 640, 1100, (30, 34, 46), (8, 10, 16), depth=0.7, seed=5, shine=(180, 140, 120))
    S.drift('dust', 0.9, -200, 1000, (150, 140, 140), 0.25, v=(5, 9))
    P.label(S, 'Thera, c. 1600 BCE', 'the volcano of Thera erupted', sub='but Minoan life went on for a century and more')
    P.label(S, 'absorbed, not buried', 'They were absorbed by their neighbors', hold=8)
    P.imagined(S)


@scene(9, 'Now cross to the mainland of Turkey', cam='left')
def hattusa(S):
    c2, f = P.vista(S, 'violet', yh=560, seed=911, far=(40, 40, 56), mid=(34, 34, 40), stars=260, amp=130, jag=0.4, midamp=50, moonpos=(1480, 180))
    c = S.new(0.72); P.mound(c, 960, 800, 1900, 260, (38, 38, 42))
    P.citywall(c, 300, 1620, 600, 80, (86, 84, 82), 3, towers=8, gate=960)
    for i in range(6):
        P.block(c, 520 + i * 150, 470, 110, 60, (70, 68, 68), i, j=0.02, tex=False)
    for x in (700, 960, 1240):
        P.lamp(S, x, 560, 0.72, r=80, strength=0.3)
    P.fore(S, 1020, 5, (7, 7, 9), grass_rgb=(16, 16, 22))
    P.label(S, 'the Hittites, capital Hattusa', 'ruled a kingdom from a capital named Hattusa', sub='from about 1650 BCE')
    P.label(S, 'Kadesh, c. 1274 BCE; a peace treaty c. 1258', 'they fought the Egyptian pharaoh Ramesses the Second to a standstill at Kadesh', hold=9)
    P.imagined(S, 'reconstruction simplified')


@scene(9, 'Then, around eleven hundred and eighty, Hattusa was burned', cam='in')
def archive(S):
    c = S.new(0.3); P.sky(c, (10, 9, 8), (32, 24, 18), yh=1350)
    c = S.new(0.6)
    r = random.Random(4)
    for j in range(4):
        P.fillp(c, [(240, 300 + j * 180), (1680, 300 + j * 180), (1680, 316 + j * 180), (240, 316 + j * 180)], (60, 44, 32))
        for i in range(22):
            P.tablet(c, 260 + i * 64 + r.uniform(-3, 3), 300 + j * 180 - 110, 56, 108, (112, 94, 68), j * 30 + i, cols=3, rows=5, kind='cut', lines=False)
    P.lamp(S, 420, 240, 0.6, r=520, strength=0.45)
    S.drift('dust', 0.9, 100, 1000, (210, 180, 130), 0.1, v=(3, -1))
    P.label(S, 'forgotten for three thousand years', 'the Hittites dropped almost entirely out of memory', y=1030)
    P.label(S, '1906: about 10,000 clay tablets', 'about ten thousand clay tablets', sub='the language was deciphered nine years later', y=1010)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'marks are invented', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(9, 'The Hittites did not fall alone', cam='up')
def bronze_collapse(S):
    pj = P.geo_map(S, 31, 35.5, 62, places=[(25, 34, 'Mediterranean Sea', 22), (33, 40.3, 'ANATOLIA', 20), (30, 28, 'EGYPT', 22), (42.5, 36, 'ASSYRIA', 20)])
    for lo, la, nm, ph in [(34.6, 40.0, 'Hattusa', 'The palaces of Greece were destroyed'), (21.7, 37.03, 'Pylos', 'at Pylos'), (22.75, 37.73, 'Mycenae', 'at Mycenae'), (22.8, 37.6, None, 'at Tiryns'), (35.78, 35.6, 'Ugarit', 'Ugarit was sacked')]:
        x, y = pj(lo, la)
        c = S.new(0.8, until=ph, fade=4); P.marker(S, c, x, y, None, glow=False); S.glow(x, y, 80, (200, 140, 70), 0.8, strength=0.3, flicker=0.3, rate=0.45).alpha = (lambda t, t1=S.time(ph): 1 - E.smooth((t - t1) / 4.0))
        c = S.new(0.8); P.col(c, (120, 120, 120), 0.6); c.arc(x, y, 4, 0, 6.2832); c.fill()
        if nm: P.text(c, nm, x + 16, y + 8 if nm != 'Mycenae' else y - 10, 22, (150, 156, 150), 0.7)
    c = S.new(0.8, at='Assyria came through', fade=3)
    for lo, la, nm in [(43.15, 36.36, 'Assyria survives'), (35.2, 33.27, 'Phoenician cities prosper'), (31.2, 30, 'Egypt, weakened')]:
        P.marker(S, c, *pj(lo, la), nm, size=22)
    P.label(S, 'the Late Bronze Age collapse, c. 1200 BCE', 'the whole eastern Mediterranean came apart', y=180)
    P.label(S, 'drought, famine, disease, raiders, earthquakes', 'Drought has been proposed', sub='most scholars think several causes together', y=180, hold=10)


@scene(9, 'Cross the ocean now, to the forests of Guatemala and southern Mexico', cam='in')
def maya(S):
    P.night(S, 'teal', yh=620, stars=200, moonpos=(420, 170), r=24, clouds=0.3)
    c = S.new(0.5); P.ridge(c, 620, 30, 921, (14, 34, 28), (6, 14, 12)); P.woods(c, P.X0, P.X1, lambda x: 640, 60, 60, 120, 'oak', (10, 26, 20), seed=3)
    c = S.new(0.7); P.ziggurat(c, 1000, 840, 520, 560, (84, 90, 84), tiers=9, taper=0.78, seed=4)
    P.ziggurat(c, 440, 820, 300, 300, (70, 76, 70), tiers=7, taper=0.76, seed=5)
    c = S.new(0.82); P.woods(c, P.X0, P.X1, lambda x: 860, 40, 120, 260, 'oak', (8, 20, 15), seed=6)
    S.drift('mist', 0.8, 560, 860, (100, 140, 130), 0.2, v=(5, 0))
    P.fore(S, 1040, 7, (4, 9, 7), grass_rgb=(10, 24, 16))
    P.label(S, 'the southern Maya cities, abandoned', 'Tikal, Palenque, Copán, Calakmul, declined and were abandoned', sub='eighth and ninth centuries')
    P.imagined(S, 'reconstruction simplified')


@scene(9, 'Around the year seven hundred and fifty, the Maya were raising about forty dated monuments a year', cam='right')
def maya_curve(S):
    P.panel(S, glow=(960, 560, 900, (60, 110, 90)))
    c = S.new(0.6); P.axes(c, 420, 260, 1100, 520); P.note(c, 'dated monuments raised each year', 440, 240, 24); P.note(c, '750', 420, 820, 24, align='c'); P.note(c, '900', 1520, 820, 24, align='c'); P.note(c, '40', 390, 300, 24, align='r'); P.note(c, '0', 390, 780, 24, align='r')
    P.curve(S, 0.6, [(420 + 1100 * k / 60.0, 290 + 490 * E.smooth(k / 60.0)) for k in range(61)], WARM, 1, 7, w=5)
    P.label(S, 'drought is the leading explanation', 'The leading explanation today is drought', sub='but there are more than eighty theories', y=960)
    P.label(S, 'a way of governing ended; a people did not', 'A way of governing ended. A people did not', sub='millions of Maya people live there today', y=960, hold=10)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'curve shape schematic: only the two end values are from the record', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(9, 'Go next to Cambodia', cam='left')
def angkor(S):
    P.night(S, 'amber', yh=600, stars=40, sun=(960, 600), clouds=0.3)
    c = S.new(0.6)
    for i, (x, h) in enumerate([(640, 200), (800, 260), (960, 340), (1120, 260), (1280, 200)]):
        P.prang(c, x, 640, 110, h, (40, 36, 34))
    P.block(c, 500, 600, 920, 44, (36, 32, 30), 3, j=0.0, tex=False)
    P.woods(c, P.X0, 420, lambda x: 640, 14, 120, 240, 'oak', (16, 20, 14), seed=3); P.woods(c, 1500, P.X1, lambda x: 640, 14, 120, 240, 'oak', (16, 20, 14), seed=4)
    for i in range(6):
        P.palm(c, 180 + i * 300, 642, 200, (14, 16, 12), seed=i)
    c = S.new(0.75); P.water(S, c, 640, 1100, (70, 56, 44), (14, 12, 12), depth=0.75, seed=6, shine=(220, 170, 110), amax=0.45)
    P.fore(S, 1050, 8, (6, 6, 5))
    P.label(S, 'Angkor: at least 390 square miles', 'at least three hundred and ninety square miles', sub='the largest settlement by area before the industrial age')
    P.label(S, 'sacked in 1431, after years of drought and flood', 'an army from the neighboring kingdom of Ayutthaya sacked the city', hold=9)
    P.imagined(S, 'silhouette simplified')


@scene(9, 'Come now to North America, to the bank of the Mississippi', cam='in')
def cahokia(S):
    c2, f = P.vista(S, 'dawn', yh=600, seed=931, far=(44, 54, 60), mid=(34, 44, 36), stars=40, sun=(380, 610), amp=14, clouds=0.25)
    c = S.new(0.7); P.ground(c, 640, (40, 50, 36), (13, 16, 11))
    P.mound(c, 1050, 760, 900, 130, (56, 64, 44)); P.mound(c, 1090, 640, 560, 110, (62, 70, 48)); P.hut(c, 1090, 532, 120, 110, (60, 46, 32))
    for i, x in enumerate([300, 480, 1640, 1800]):
        P.mound(c, x, 720, 220, 50 + (i % 2) * 20, (52, 60, 42))
    c = S.new(0.82); P.ground(c, 800, (30, 38, 26), (9, 11, 8))
    for i in range(16):                                              # a circle of timber posts
        a = 6.2832 * i / 16; P.line(c, [(430 + 230 * math.cos(a), 880 + 56 * math.sin(a)), (430 + 230 * math.cos(a), 800 + 56 * math.sin(a))], (40, 30, 20), 6)
    S.walker([(900, 860), (1700, 850)], 0.82, h=32, speed=5)
    S.drift('mist', 0.85, 640, 860, (160, 170, 150), 0.16, v=(5, 0))
    P.fore(S, 1040, 9, (7, 9, 6), grass_rgb=(18, 28, 16))
    P.label(S, 'Cahokia, c. 1100 CE', 'a city stood here that we call Cahokia', sub='about 120 mounds; perhaps 15,000 to 20,000 people')
    P.label(S, 'Monks Mound: 100 feet high', 'Monks Mound, is a hundred feet high', sub='empty by about 1350', hold=9)
    P.imagined(S, 'reconstruction simplified')


@scene(9, 'In southern Africa, from the eleventh century', cam='right')
def great_zimbabwe(S):
    c2, f = P.vista(S, 'amber', yh=560, seed=941, far=(60, 50, 44), mid=(48, 42, 30), stars=40, sun=(1560, 570), amp=90, clouds=0.25, midamp=30)
    c = S.new(0.6)
    for i in range(5):
        P.boulder(c, 200 + i * 400, 600, 260, 160, (70, 62, 54), i, n=11)
    c = S.new(0.75); P.coursed(c, 260, 520, 1400, 300, 13, (112, 100, 84), 5, lmin=1.6, lmax=3.2)
    c.set_operator(P.CLEAR); c.move_to(240, 500); c.curve_to(700, 560, 1200, 560, 1680, 500); c.line_to(1680, 400); c.line_to(240, 400); c.fill(); c.set_operator(P.OVER)
    P.roundtower(c, 1260, 820, 150, 330, (104, 94, 78), 6, taper=0.5)
    c = S.new(0.85); P.ground(c, 820, (56, 46, 30), (16, 13, 9)); P.figure(c, 800, 832, 52, INK); P.figure(c, 860, 832, 48, INK)
    for i in range(3):
        P.tree(c, 120 + i * 60, 826, 220, 'oak', (20, 22, 14), seed=i)
    P.fore(S, 1040, 10, (9, 8, 6), grass_rgb=(30, 26, 14))
    P.label(S, 'Great Zimbabwe', 'built a city of stone at Great Zimbabwe', sub='built by the ancestors of the Shona people', y=200)
    P.label(S, 'walls up to 36 feet high, without mortar', 'stands up to thirty-six feet high', y=200)
    P.imagined(S, 'reconstruction simplified')


@scene(9, 'And then there is Rome', cam='left')
def rome(S):
    P.night(S, 'night', yh=660, stars=380, moonpos=(400, 200), r=28)
    c = S.new(0.5); P.ridge(c, 660, 30, 951, (18, 24, 30), (8, 10, 13))
    c = S.new(0.66)
    for i in range(7):                                               # an aqueduct in the distance
        x = 900 + i * 170; P.block(c, x, 520, 40, 200, (64, 62, 60), i, j=0.0, tex=False); P.col(c, (64, 62, 60)); c.set_line_width(26); c.arc(x + 105, 540, 66, 3.1416, 6.2832); c.stroke()
    P.block(c, 880, 470, 1240, 30, (70, 68, 66), 9, j=0.0, tex=False)
    c = S.new(0.8); P.ground(c, 800, (24, 26, 26), (8, 9, 9))
    for i, h in enumerate([420, 420, 250, 420, 130]):
        P.column(c, 260 + i * 130, 800, 50, h, STONE, i, cap=h > 300)
    P.block(c, 220, 348, 340, 34, STONE, 20, j=0.02); P.block(c, 800, 770, 160, 40, STONE, 21, j=0.06)
    P.fore(S, 1030, 11, (6, 7, 8), grass_rgb=(12, 18, 16))
    P.label(S, 'the western empire: 476 CE, by convention', 'The usual date for the fall of the western empire', sub='one historian listed 210 explanations', y=960)
    P.label(S, 'a long transformation, more than a sudden fall', 'a long transformation more than a sudden fall', y=960, hold=9)


@scene(9, 'So what does the row of ruins tell us?', cam='in')
def lifespans(S):
    P.panel(S, glow=(960, 600, 900))
    c = S.new(0.6); P.text(c, 'How long did ancient states and empires last?', 960, 170, 38, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='about three hundred and forty years', fade=3); P.bars(c, 520, 860, [('average', 340, 'about 340 years', (190, 150, 96))], w=200, hmax=560, vmax=1100, size=26)
    c = S.new(0.6, at='Some endured more than a thousand', fade=3); P.bars(c, 860, 860, [('the longest', 1100, 'more than 1,000', None)], w=200, hmax=560, vmax=1100, size=26)
    c = S.new(0.6, at='One lasted fourteen', fade=3); P.bars(c, 1200, 860, [('the shortest', 14, '14 years', None)], w=200, hmax=560, vmax=1100, size=26)
    c = S.new(0.6); P.note(c, 'from a study of dozens of states, 3000 BCE to 600 CE', 960, 970, 22, align='c')


@scene(9, 'But notice what kept happening at each stop', cam='right')
def start_again(S):
    c2, f = P.vista(S, 'dusk', yh=620, seed=961, far=(50, 44, 54), mid=(36, 34, 36), stars=140, amp=100, midamp=40, clouds=0.25)
    c = S.new(0.72); P.ground(c, 720, (40, 36, 34), (13, 12, 11))
    for i, h in enumerate([200, 120, 240, 80]):
        P.column(c, 260 + i * 90, 730, 34, h, (80, 78, 76), i, cap=False)
    P.ziggurat(c, 640, 730, 300, 120, (60, 56, 52), tiers=3, shrine=False, stair=False)
    for i in range(7):
        P.hut(c, 1300 + i * 90, 740 + (i % 2) * 26, 70, 64, (70, 54, 40)); P.lamp(S, 1300 + i * 90, 716 + (i % 2) * 26, 0.72, r=60, strength=0.32)
    for j in range(5):
        S.walker([(700, 860), (1300, 820)], 0.8, h=30, speed=5, start=j * 0.12, load=j % 2 == 0)
    S.drift('mist', 0.85, 640, 860, (130, 120, 130), 0.14, v=(5, 0))
    P.fore(S, 1030, 12, (8, 7, 8))
    P.label(S, 'the people moved a few valleys away, and started again', 'And the people moved a few valleys away, and started again')
    P.label(S, 'civilizations change their shape and their name', 'They change their shape and their name', hold=10)
    P.imagined(S)
