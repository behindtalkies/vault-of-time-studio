# Chapter 10: The Silurian question.  Chapter 11: Where we sit: the honest count.
import math, random
INK = (8, 12, 16)
WARM = (196, 150, 92)
COOL = (130, 166, 190)
ROCK = [(0.1, (44, 48, 36)), (0.16, (86, 74, 56)), (0.12, (70, 66, 60)), (0.02, (16, 14, 14)), (0.2, (96, 84, 66)), (0.16, (74, 70, 66)), (0.24, (58, 52, 48))]
CRADLES = [(45.6, 31.3, 'Mesopotamia'), (31.2, 27.0, 'Egypt'), (69.0, 27.5, 'the Indus'), (113.0, 34.5, 'China'), (-77.5, -10.9, 'Peru'), (-94.5, 18.0, 'Mexico')]


def section(S, y=260, h=900, seed=3, depth=0.6):
    c = S.new(depth); lay = P.strata(c, P.X0, y, P.X1 - P.X0, h, ROCK, seed=seed)
    return c, lay


@scene(10, None, cam='in')
def map10(S):
    P.chapter_map(S, -84, 40, 30, (-77.61, 43.13), 'Rochester', 'Chapter Ten', 'The Silurian question', 'A thought experiment about the whole Earth, and deep time',
                  'asked in 2017', 2017, 2018, places=[(-96, 40, 'UNITED STATES', 22), (-62, 36, 'Atlantic Ocean', 22)])


@scene(10, 'Adam Frank is an astrophysicist at the University of Rochester', cam='right')
def office(S):
    c = S.new(0.3); P.sky(c, (8, 10, 14), (20, 24, 30), yh=1350)
    c = S.new(0.45); P.fillp(c, [(1000, 160), (1720, 160), (1720, 660), (1000, 660)], (6, 10, 20))             # a window on the night
    r = random.Random(3)
    for i in range(70):
        P.col(c, (200, 210, 220), r.uniform(0.2, 0.8)); c.arc(r.uniform(1010, 1710), r.uniform(170, 520), r.uniform(0.6, 1.6), 0, 6.2832); c.fill()
    P.skyline(c, 1000, 1720, 660, 150, (4, 6, 10), 5, lights=0.25)
    P.col(c, (40, 44, 50)); c.set_line_width(12); c.rectangle(1000, 160, 720, 500); c.stroke(); P.line(c, [(1360, 160), (1360, 660)], (40, 44, 50), 8)
    c = S.new(0.6); P.fillp(c, [(P.X0, 800), (P.X1, 800), (P.X1, P.Y1), (P.X0, P.Y1)], (22, 20, 20)); P.fillp(c, [(300, 720), (1100, 720), (1160, 800), (240, 800)], (50, 40, 32))
    P.figure(c, 520, 800, 330, (6, 8, 10)); P.figure(c, 880, 800, 320, (6, 8, 10), flip=True)
    P.globe(c, 700, 640, 54, seed=4)
    P.lamp(S, 700, 420, 0.6, r=420, strength=0.35)
    S.drift('dust', 0.9, 100, 1000, (170, 180, 190), 0.06, v=(3, -1))
    P.label(S, 'Adam Frank and Gavin Schmidt, 2017', 'Gavin Schmidt is a climate scientist', sub='an astrophysicist and a climate scientist', y=1000)
    P.label(S, '"How do you know we are the only time?"', 'How do you know we are the only time', y=1000, hold=9)
    P.imagined(S, y=60)


@scene(10, 'The two men realized that neither of them could give a rigorous answer', cam='in')
def paper(S):
    P.panel(S, top=(8, 10, 14), bot=(20, 22, 26), glow=(960, 500, 900))
    c = S.new(0.6); P.fillp(c, [(520, 150), (1400, 150), (1400, 960), (520, 960)], (150, 148, 138))
    P.text(c, 'INTERNATIONAL JOURNAL OF ASTROBIOLOGY', 960, 230, 22, (40, 40, 44), 0.85, align='c', spacing=2)
    P.text(c, 'The Silurian Hypothesis', 960, 340, 50, (26, 26, 30), 0.92, italic=True, align='c')
    P.text(c, 'would it be possible to detect an industrial', 960, 400, 26, (40, 40, 44), 0.85, italic=True, align='c'); P.text(c, 'civilization in the geological record?', 960, 436, 26, (40, 40, 44), 0.85, italic=True, align='c')
    P.text(c, 'G. A. Schmidt and A. Frank', 960, 500, 24, (40, 40, 44), 0.85, align='c')
    for i in range(13):
        P.line(c, [(610, 570 + i * 28), (1310 - (i % 4) * 50, 570 + i * 28)], (70, 70, 72), 2, 0.4)
    S.drift('dust', 0.9, 100, 1000, (170, 180, 190), 0.08, v=(3, -1))
    P.label(S, 'a thought experiment', 'It does not claim that there was an earlier civilization', sub='its authors strongly doubt there was one', x=1440, y=700)
    P.label(S, 'named after a 1970 Doctor Who story', 'The name comes from the British television series Doctor Who', x=1440, y=500)


@scene(10, 'Think first about objects', cam='left')
def cities_vanish(S):
    P.night(S, 'deep', yh=520, stars=420)
    c = S.new(0.55, until='Whether a city leaves any trace at all', fade=12); P.skyline(c, 300, 1620, 520, 260, (10, 14, 20), 7, lights=0.3)
    c, lay = section(S, 520, 900, seed=5)
    c = S.new(0.62, at='Whether a city leaves any trace at all', fade=8); P.skyline(c, 500, 1100, lay[2][1], 50, (20, 18, 18), 9)
    S.drift('sand', 0.8, 380, 560, (150, 150, 140), 0.2, v=(14, 0))
    P.label(S, 'less than 3% of the surface is urban', "less than three percent of the Earth's surface is urban", y=200)
    P.label(S, 'little exposed land is older than 2.5 million years', 'is older than about two and a half million years', y=200)
    P.imagined(S)


@scene(10, 'Then think about fossils', cam='up')
def fossils(S):
    c, lay = section(S, P.Y0, 1700, seed=7)
    c = S.new(0.62)
    for (x, y, s) in [(520, 420, 1.0), (1500, 820, 0.8)]:                 # a very few bones in a great deal of rock
        P.col(c, (170, 164, 140), 0.8); c.set_line_width(7 * s)
        c.move_to(x - 90 * s, y); c.curve_to(x - 30 * s, y - 30 * s, x + 30 * s, y - 30 * s, x + 90 * s, y + 6 * s); c.stroke()
        for i in range(7):
            c.set_line_width(4 * s); c.move_to(x - 60 * s + i * 20 * s, y - 16 * s); c.line_to(x - 66 * s + i * 20 * s, y + 34 * s); c.stroke()
        c.arc(x + 104 * s, y + 2 * s, 16 * s, 0, 6.2832); c.fill()
    S.drift('dust', 0.9, -200, 1300, (190, 180, 160), 0.06, v=(2, 1))
    P.label(S, 'fossilization is extremely rare', 'Fossilization is extremely rare', sub='one rough estimate: one dinosaur fossil per 10,000 years', y=1000)
    P.label(S, 'our industrial age: about 300 years', 'Our own industrial civilization is about three hundred years old', y=1000, hold=8)


SIGNS = [('a sudden change in the forms of carbon', 'a shift in carbon isotopes'), ('There will be a pulse of warming', 'a pulse of warming'), ('There will be signs of heavy erosion', 'heavy erosion, large deltas'),
         ('There will be traces of nitrogen', 'nitrogen from fertilizer'), ('There will be unusual concentrations of metals', 'unusual metals'), ('There will be molecules that nature does not make', 'plastics and synthetic molecules'),
         ('And there may be rare radioactive elements', 'rare radioactive elements')]


@scene(10, 'So after a few million years, the cities and the skeletons would be gone', cam='right')
def our_layer(S):
    P.night(S, 'deep', yh=260, stars=200)
    c, lay = section(S, 200, 1000, seed=9)
    y = (lay[3][0] + lay[3][1]) / 2
    S.glow(700, y, 200, (200, 150, 80), 0.6, strength=0.3, flicker=0.2, rate=0.4)
    c = S.new(0.6); P.arrow(c, 980, y, 760, y, (200, 204, 190), 2, 0.7); P.note(c, 'our layer', 1000, y + 8, 28)
    for i, (ph, s) in enumerate(SIGNS):
        c = S.new(0, at=ph, fade=2, screen=True); P.text(c, s, 1240, 330 + i * 72, 30, P.TEXT, 0.9, italic=True)
    c = S.new(0, at='Chemistry.', fade=2, screen=True); P.text(c, 'what might remain: chemistry', 1240, 250, 34, (200, 170, 124), 0.9)
    P.label(S, 'a layer a hair\'s breadth thick', "a layer of rock that is only a hair's breadth", sub='300 years against half a billion', y=1010)


@scene(10, 'Here is the part that made the paper famous', cam='in')
def petm(S):
    P.panel(S, glow=(960, 560, 900, (120, 70, 50)))
    c = S.new(0.6); P.axes(c, 380, 260, 1200, 500); P.note(c, 'global temperature', 400, 240, 24); P.note(c, 'time: about 200,000 years', 980, 810, 24, align='c')
    pts = []
    for k in range(121):
        u = k / 120.0; v = 0.08 + 0.8 * E.smooth(min(1, u / 0.12)) * (1 - E.smooth(max(0, (u - 0.2) / 0.75)))
        pts.append((380 + 1200 * u, 750 - 440 * v))
    P.curve(S, 0.6, pts, (210, 130, 80), 'The best known happened about fifty-six million years ago', 'The warmth lasted for about two hundred thousand years', w=5)
    c = S.new(0.6, at='The planet warmed by nine to fourteen degrees Fahrenheit', fade=3); P.note(c, '+9 to 14 °F', 700, 330, 34)
    P.label(S, 'the Paleocene-Eocene Thermal Maximum', 'the Paleocene-Eocene Thermal Maximum', sub='about 56 million years ago', y=960)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'curve shape schematic', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(10, 'So, was that someone', cam='left')
def volcanoes(S):
    P.night(S, 'deep', yh=620, stars=200, clouds=0.5)
    c = S.new(0.5); P.water(S, c, 620, 1100, (16, 26, 40), (4, 8, 14), depth=0.5, seed=4)
    c = S.new(0.6)
    for i, x in enumerate([500, 960, 1420]):
        P.stone(c, [(x - 260, 640), (x - 60, 470 + i * 14), (x + 50, 470 + i * 14), (x + 260, 640)], (24, 22, 26), i, tex=False)
        S.glow(x, 470 + i * 14, 200, (230, 110, 40), 0.6, strength=0.45, flicker=0.3, rate=0.7)
    S.drift('cloud', 0.5, -200, 480, (90, 70, 70), 0.6, v=(8, -2), scale=280)
    P.label(S, 'the leading explanation is natural', 'The leading explanation is natural', sub='volcanic activity in the North Atlantic')
    P.label(S, 'and the pace is wrong: far slower than ours', 'And the pace is wrong', hold=9)
    P.imagined(S)


@scene(10, "Schmidt's test for a true industrial signal", cam='in')
def fingerprints(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.text(c, 'the test: many fingerprints in the same thin layer', 960, 190, 36, P.TEXT, 0.9, italic=True, align='c')
    names = [('the carbon', 'carbon'), ('and the metals', 'metals'), ('and the synthetic molecules', 'synthetic molecules'), ('and the radioactivity', 'radioactivity')]
    for i, (ph, s) in enumerate(names):
        c = S.new(0.6); y = 330 + i * 120; P.line(c, [(420, y), (1500, y)], (130, 142, 136), 1.5, 0.5); P.note(c, s, 400, y + 8, 26, align='r')
        P.curve(S, 0.6, [(420 + 1080 * k / 90.0, y - 70 * math.exp(-((k - 45) / 3.0) ** 2)) for k in range(91)], WARM, S.time(ph), S.time(ph) + 2.5, w=4)
    c = S.new(0.6, at='So far, no layer like that has been found anywhere', fade=3); P.text(c, 'no such layer has been found, from any age', 960, 860, 36, (200, 170, 124), 0.92, italic=True, align='c')


@scene(10, 'Other scientists have added their own cautions', cam='right')
def moon(S):
    P.night(S, 'deep', yh=900, stars=900, clouds=0, ymax=820)
    c = S.new(0.3); P.globe(c, 1380, 300, 130, seed=6)
    c = S.new(0.7); P.ridge(c, 780, 40, 1001, (70, 72, 74), (20, 21, 22), freq=1 / 500)
    r = random.Random(5)
    for i in range(16):
        x = r.uniform(P.X0, P.X1); y = r.uniform(840, 1060); w = r.uniform(60, 220)
        c.save(); c.translate(x, y); c.scale(1, 0.28); c.arc(0, 0, w, 0, 6.2832); c.restore(); P.col(c, (30, 31, 33), 0.8); c.fill()
        c.save(); c.translate(x, y); c.scale(1, 0.28); c.arc(0, 0, w, 3.3, 6.0); c.restore(); P.col(c, (120, 122, 124), 0.5); c.set_line_width(3); c.stroke()
    S.drift('dust', 0.9, 600, 1100, (160, 160, 160), 0.05, v=(2, 0))
    P.label(S, 'the Moon might keep the evidence longer', 'the best place to look for a very ancient technology', sub='Jason Wright; and Jan Zalasiewicz doubts a civilization could hide', y=200)
    P.imagined(S)


@scene(10, 'Schmidt and Frank also asked when such a civilization could have found its fuel', cam='left')
def coal_forest(S):
    P.night(S, 'teal', yh=640, stars=80, clouds=0.5)
    c = S.new(0.5); P.ridge(c, 640, 20, 1011, (12, 34, 30), (5, 14, 12))
    for d, n, h in [(0.6, 12, 300), (0.78, 9, 460), (0.92, 6, 640)]:
        c = S.new(d); P.ground(c, 700 + (d - 0.6) * 700, (10, 26, 20), (4, 10, 8))
        for i in range(n):
            P.palm(c, P.X0 + (i + 0.5) * (P.X1 - P.X0) / n + 40 * math.sin(i * 2.1 + d * 9), 700 + (d - 0.6) * 700, h * (0.8 + 0.2 * ((i * 7) % 5) / 4.0), (6, 16 + int(d * 10), 14), seed=int(d * 100) + i)
    c = S.new(0.7); P.water(S, c, 780, 830, (14, 40, 36), (6, 16, 14), depth=0.7, seed=5)
    S.drift('mist', 0.85, 500, 900, (90, 140, 120), 0.22, v=(4, 0))
    P.label(S, 'fuel since the Carboniferous', 'since the Carboniferous period', sub='about 350 million years ago: a very long window')
    P.imagined(S)


@scene(10, 'So the honest summary of the Silurian question is this', cam='in')
def silurian_summary(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6, at='Could an earlier industrial species have existed without our knowing', fade=3); P.text(c, 'Could one have existed, unseen?', 960, 330, 40, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='In principle, yes', fade=3); P.text(c, 'in principle, yes', 960, 410, 36, (170, 190, 170), 0.9, align='c')
    c = S.new(0.6, at='Is there any evidence that one did', fade=3); P.text(c, 'Is there any evidence that one did?', 960, 610, 40, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='No. None at all', fade=3); P.text(c, 'no: none at all', 960, 690, 36, (200, 170, 124), 0.92, align='c')


@scene(10, 'And what of the more popular version of the idea', cam='right')
def ice_age(S):
    c2, f = P.vista(S, 'night', yh=600, seed=1021, far=(40, 56, 70), mid=(30, 42, 50), moonpos=(1500, 180), stars=360, amp=80)
    c = S.new(0.6); P.icewall(c, P.X0, P.X1, lambda x: 500 + 20 * math.sin(x / 300.0), 640, 4)
    c = S.new(0.8); P.ground(c, 780, (40, 50, 54), (12, 16, 18)); P.herd(c, 'mammoth', [(700, 830), (980, 850)], 150, seed=3); P.herd(c, 'reindeer', [(1400, 820), (1480, 836), (1560, 824)], 60, seed=4)
    c = S.new(0.9); P.campfire(S, c, 320, 920, 0.9, s=9, r=180); P.crowd(c, [(260, 928), (370, 930), (410, 922)], 40, INK); P.tent(c, 180, 930, 120, 80, (40, 36, 30))
    P.snowfall(S, 0.14, v=(8, 12))
    P.fore(S, 1040, 6, (8, 12, 14))
    P.label(S, 'a lost Ice Age civilization?', 'a lost human civilization of the Ice Age', sub='here the evidence points the other way', y=200)
    P.imagined(S)


@scene(10, 'Here the evidence is far stronger', cam='up')
def farming_centres(S):
    pj = P.geo_map(S, 10, 18, 7.6)
    cen = [(40, 35, 'Fertile Crescent'), (112, 36, 'northern China'), (114, 29, 'southern China'), (145, -6, 'New Guinea'), (-98, 18, 'Mesoamerica'), (-70, -14, 'South America'), (38, 9, 'Ethiopia'), (0, 13, 'the Sahel'), (-86, 37, 'eastern North America')]
    t0 = S.time('We can see farming begin'); 
    for i, (lo, la, nm) in enumerate(cen):
        c = S.new(0.8, at=t0 + i * 1.6, fade=2.5); x, y = pj(lo, la); P.cereal(c, x - 24, x + 24, y + 6, 7, 18, 30, rgb=(120, 130, 70), ear=(190, 170, 90), seed=i); P.note(c, nm, x, y + 34, 20, align='c')
    P.label(S, 'farming begins separately, after the ice', 'in every one of them it begins after the ice has gone', sub='with long periods of tending wild plants first', y=180)
    P.label(S, 'contradicted by the evidence', 'a great deal of evidence contradicts it', sub='the response of archaeologists to a 2022 television series', y=180, hold=9)


@scene(10, 'Our species is at least three hundred thousand years old', cam='in')
def long_bar(S):
    P.panel(S, glow=(960, 560, 1000))
    c = S.new(0.6); x0, x1, y = 200, 1720, 560
    P.line(c, [(x0, y), (x1, y)], (120, 140, 150), 30, 0.5); P.note(c, '300,000 years ago', x0, y + 70, 24); P.note(c, 'today', x1, y + 70, 24, align='r')
    P.note(c, 'our species', 960, y - 50, 30, align='c')
    c = S.new(0.6, at='The first walls are at Jericho', fade=3); xa = x1 - (x1 - x0) * 10000 / 300000.0; P.line(c, [(xa, y), (x1, y)], WARM, 30, 0.95); P.arrow(c, xa - 200, y - 120, xa + 10, y - 26, (200, 204, 190), 2, 0.7); P.note(c, 'walls, towns, cities: the last 10,000 years', xa - 210, y - 130, 26, align='r')
    c = S.new(0.6, at='So for the count before humanity', fade=4); P.text(c, '0', 960, 900, 180, P.TEXT, 0.9, align='c'); P.note(c, 'that we can find', 960, 950, 28, align='c')


# ---------------------------------------------------------------- Chapter 11
@scene(11, None, cam='in')
def map11(S):
    P.chapter_map(S, 10, 18, 7.6, (45.6, 31.3), None, 'Chapter Eleven', 'Where we sit: the honest count', 'The whole Earth',
                  'the last 11,500 years', -9500, 2000, extra=[(lo, la, None) for lo, la, _ in CRADLES[1:]])


@scene(11, 'But the answer is not one number', cam='right')
def ladder(S):
    P.night(S, 'deep', yh=900, stars=700, clouds=0.1, ymax=1000)
    c = S.new(0.6); P.line(c, [(820, 1100), (900, 60)], (90, 76, 56), 10); P.line(c, [(1100, 1100), (1020, 60)], (90, 76, 56), 10)
    for i in range(7):
        y = 1000 - i * 150; u = (1100 - y) / 1040.0; P.line(c, [(820 + 80 * u, y), (1100 - 80 * u, y)], (110, 94, 70), 8)
    S.glow(960, 200, 500, (120, 140, 170), 0.5, strength=0.2, flicker=0.08)
    S.drift('dust', 0.9, -200, 1200, (170, 180, 190), 0.08, v=(2, -3))
    P.label(S, 'not one number, but a short ladder of numbers', 'It is a short ladder of numbers', sub='each rung honest in its own terms')


@scene(11, 'Before human beings: none that we can find', cam='down')
def rung_zero(S):
    P.night(S, 'deep', yh=360, stars=420)
    c, lay = section(S, 360, 1000, seed=13)
    S.drift('dust', 0.9, 300, 1300, (190, 180, 160), 0.06, v=(2, 1))
    big_y = 760
    c = S.new(0, at=1.5, fade=3, screen=True); P.text(c, '0', 420, big_y, 240, P.TEXT, 0.92, align='c'); P.note(c, 'before human beings', 420, big_y + 60, 28, align='c')
    c = S.new(0, at='Before the end of the Ice Age: none', fade=3, screen=True); P.text(c, '0', 1500, big_y, 240, P.TEXT, 0.92, align='c'); P.note(c, 'before the end of the Ice Age', 1500, big_y + 60, 28, align='c')


@scene(11, 'Then the slope begins', cam='left')
def the_slope(S):
    P.night(S, 'dawn', yh=760, stars=120, sun=(1700, 420), clouds=0.2)
    c = S.new(0.5); P.ridge(c, 700, 30, 1101, (40, 44, 54), (18, 20, 24))
    c = S.new(0.75); P.fillp(c, [(P.X0, 980), (300, 900), (800, 760), (1300, 600), (1800, 430), (P.X1, 300), (P.X1, P.Y1), (P.X0, P.Y1)], (22, 24, 26))
    items = [('hunters raise the carved pillars', 360), ('the people of Jericho cut a ditch', 820), ('families at Çatalhöyük are walking home', 1260), ('the mega-sites of the Ukrainian plain', 1680)]
    for i, (ph, x) in enumerate(items):
        y = [884, 752, 612, 470][i]; c = S.new(0.75, at=ph, fade=3)
        if i == 0:
            for k in range(3): P.tpillar(c, x - 50 + k * 50, y, 90, 20, (100, 100, 96), k)
        elif i == 1: P.roundtower(c, x, y, 60, 110, (104, 98, 86), 3)
        elif i == 2: P.flatroofs(c, x - 110, x + 110, y, 2, (110, 92, 68), 4, hw=(34, 56), hh=(22, 36), rise=16, ladders=False)
        else:
            for k in range(7): P.hut(c, x - 110 + k * 36, y + (k % 2) * 8, 34, 34, (84, 70, 50), door=False)
        P.note(c, ['11,500 years ago', '10,000 years ago', '9,000 years ago', '6,000 years ago'][i], x, y + 60, 24, align='c')
    S.walker([(100, 944), (800, 760), (1300, 600), (1800, 430)], 0.75, h=30, speed=8)
    S.drift('mist', 0.8, 400, 900, (150, 150, 160), 0.12, v=(5, -1))
    P.label(S, 'steps on the way', 'All of them are steps on the way', sub='none is usually counted as a civilization', y=220)


@scene(11, 'The next rung is the one with the firmest footing', cam='in')
def six_icons(S):
    P.night(S, 'violet', yh=700, stars=300, clouds=0.2)
    c = S.new(0.5); P.ridge(c, 700, 16, 1111, (22, 22, 34), (9, 9, 14))
    c = S.new(0.75); P.ground(c, 800, (24, 22, 28), (8, 8, 10))
    xs = [230, 530, 830, 1130, 1430, 1700]
    phs = ['Mesopotamia. Egypt', 'Egypt. The Indus', 'The Indus. China', 'China. The coast of Peru', 'The coast of Peru. The Gulf coast of Mexico', 'The Gulf coast of Mexico. We have seen']
    for i, (x, ph) in enumerate(zip(xs, phs)):
        c = S.new(0.75, at=ph, fade=2.5)
        if i == 0: P.ziggurat(c, x, 800, 250, 190, (104, 88, 66), tiers=3)
        elif i == 1: P.pyramid(c, x, 800, 260, 200, (150, 130, 96), (70, 60, 46))
        elif i == 2: P.coursed(c, x - 110, 690, 220, 110, 12, (104, 78, 58), 4)
        elif i == 3: P.ding(c, x, 800, 190, (54, 78, 66))
        elif i == 4: P.ziggurat(c, x, 800, 260, 130, (110, 92, 66), tiers=4, shrine=False)
        else: P.colossal_head(c, x, 800, 190, (70, 74, 74), 5)
        P.note(c, CRADLES[i][2], x, 870, 28, align='c')
    S.drift('dust', 0.9, 300, 900, (180, 170, 190), 0.08, v=(3, -1))
    P.fore(S, 1040, 7, (6, 6, 8))
    P.label(S, 'six beginnings', 'The usual answer is six', sub='a cautious scholar might say five, or seven', y=220)


@scene(11, 'Each of those six began differently, and each gave something', cam='up')
def gifts(S):
    pj = P.geo_map(S, 10, 18, 7.6)
    gifts_ = ['the written account, the city-state', 'building in stone; 3,000 years of continuity', 'the planned street, the covered drain', 'jade, cast bronze, the oracle bones', 'monuments before pottery; records in knots', 'great sculpture; perhaps the first New World writing']
    phs = ['From Mesopotamia', 'From Egypt', 'From the Indus', 'From China', 'From Peru', 'From Mexico']
    for i, ((lo, la, nm), g, ph) in enumerate(zip(CRADLES, gifts_, phs)):
        c = S.new(0.8, at=ph, fade=2.5); x, y = pj(lo, la); P.marker(S, c, x, y, None)
        c = S.new(0, at=ph, fade=1.5, until=(S.time(phs[i + 1]) - 1.0) if i < 5 else S.time(ph) + 8, screen=True); P.text(c, nm[0].upper() + nm[1:] + ': ' + g, 960, 980, 34, P.TEXT, 0.9, italic=True, align='c')


@scene(11, 'Climb one more rung', cam='right')
def the_range(S):
    P.panel(S, glow=(960, 560, 1000))
    c = S.new(0.6); x0, x1, y = 300, 1620, 600; fx = lambda n: x0 + (x1 - x0) * n / 32.0
    P.line(c, [(x0, y), (x1, y)], (130, 142, 136), 2, 0.7)
    for n in range(0, 33, 4):
        P.line(c, [(fx(n), y - 8), (fx(n), y + 8)], (130, 142, 136), 1.4, 0.7); P.text(c, str(n), fx(n), y + 42, 22, (130, 142, 136), 0.7, align='c')
    for ph, n, who, up in [('Spengler said eight', 8, 'Spengler', 1), ('Quigley said sixteen', 16, 'Quigley', 1), ('and perhaps two dozen altogether', 24, 'Quigley, in all', 0), ('Toynbee said nineteen', 19, 'Toynbee', 0), ('or twenty-one', 21, '', 1), ('or twenty-three', 23, '', 0), ('as many as twenty-nine', 29, 'Toynbee, with extras', 1)]:
        c = S.new(0.6, at=ph, fade=2); P.col(c, WARM, 0.9); c.arc(fx(n), y, 9, 0, 6.2832); c.fill()
        if who: P.note(c, who, fx(n), y - 34 if up else y + 90, 24, align='c')
    c = S.new(0.6, at='somewhere between twenty and thirty', fade=3); P.line(c, [(fx(20), y - 110), (fx(30), y - 110)], (200, 170, 124), 10, 0.9); P.text(c, 'twenty to thirty', fx(25), y - 140, 44, P.TEXT, 0.92, italic=True, align='c')
    P.label(S, 'a single exact number tells you about definitions', 'is telling you about their definitions, and not about the past', y=960)


@scene(11, 'And remember what we saw among the ruins', cam='in')
def carried_on(S):
    c2, f = P.vista(S, 'dawn', yh=620, seed=1131, far=(50, 54, 64), mid=(36, 40, 40), stars=60, sun=(1500, 640), amp=70, midamp=30)
    c = S.new(0.72); P.ground(c, 720, (40, 42, 36), (13, 14, 12))
    P.ziggurat(c, 420, 730, 360, 200, (66, 62, 56), tiers=5, shrine=False, stair=False, taper=0.8)
    for i in range(9):
        P.hut(c, 900 + i * 100, 742 + (i % 2) * 24, 80, 72, (74, 58, 42)); 
        if i % 2 == 0: P.lamp(S, 900 + i * 100, 716, 0.72, r=60, strength=0.3)
    c = S.new(0.85); P.ground(c, 820, (30, 34, 24), (9, 10, 7)); P.cereal(c, P.X0, P.X1, 850, 900, 20, 60, seed=4)
    S.walker([(700, 836), (1500, 832)], 0.85, h=32, speed=5, load=True); S.walker([(1600, 880), (600, 872)], 0.85, h=36, speed=4)
    P.fore(S, 1040, 8, (7, 8, 6))
    P.label(S, 'what ends is a government, a capital, a script', 'What ends, as a rule, is a government, a capital, a way of writing', sub='the people move on')
    P.imagined(S)


@scene(11, 'Which brings us to the top of the ladder', cam='out')
def one_world(S):
    P.night(S, 'deep', yh=1200, stars=900, clouds=0, ymax=1200)
    c = S.new(0.6); cen = P.globe(c, 960, 560, 400, seed=8, lights=520)
    c = S.new(0.62, at="But think back to David Wilkinson's test", fade=6)
    r = random.Random(6)
    for i in range(26):
        a, b = r.sample(cen, 2); mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - r.uniform(30, 120)
        P.col(c, (214, 170, 96), 0.35); c.set_line_width(1.6); c.move_to(*a); c.curve_to(mx, my, mx, my, *b); c.stroke()
    S.glow(960, 560, 640, (60, 110, 160), 0.6, strength=0.2, flicker=0.08)
    P.label(S, 'today: more than eight billion people', 'more than eight billion human beings', sub='more than half live in cities', y=1000)
    P.label(S, 'by the test of connection, there is now only one', 'By that test, there is now only one', y=1000)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'a schematic globe, not a map', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(11, 'It has a comforting side and a troubling one', cam='left')
def elsewhere(S):
    P.night(S, 'night', yh=700, stars=420)
    c = S.new(0.5); P.ridge(c, 700, 60, 1141, (18, 24, 32), (8, 10, 14))
    c = S.new(0.75); P.ground(c, 820, (16, 20, 22), (6, 7, 8))
    xs = [260, 560, 860, 1160, 1460, 1720]
    for i, x in enumerate(xs):
        P.hut(c, x, 824 - (i % 2) * 40, 110, 100, (40, 34, 30))
        L = S.glow(x, 780 - (i % 2) * 40, 150, (210, 150, 80), 0.75, strength=0.4, flicker=0.2)
        if i == 2:
            t1 = S.time('when a civilization failed'); L.alpha = lambda t, t1=t1: 1 - E.smooth((t - t1) / 5.0)
    c = S.new(0.76, at='The troubling side is the same fact', fade=6)
    for i in range(5):
        P.line(c, [(xs[i], 790 - (i % 2) * 40), (xs[i + 1], 790 - ((i + 1) % 2) * 40)], WARM, 2.5, 0.6)
    P.fore(S, 1040, 9, (5, 7, 8))
    P.label(S, 'when one failed, there were others', 'there were others to carry on', sub='for five thousand years')
    P.label(S, 'there is no longer an elsewhere', 'There is no longer an elsewhere', hold=10)
    P.imagined(S)


@scene(11, 'In nineteen sixty-four, the Soviet astronomer Nikolai Kardashev', cam='in')
def kardashev(S):
    P.panel(S, top=(4, 6, 12), bot=(10, 14, 24), glow=(960, 520, 1000))
    c = S.new(0.6, at='A Type One civilization', fade=3); P.globe(c, 420, 480, 90, seed=3, lights=120); P.note(c, 'Type I: a planet', 420, 640, 28, align='c')
    c = S.new(0.6, at='A Type Two', fade=3); P.halo(c, 960, 480, 220, (230, 180, 100), 0.6); P.col(c, (230, 190, 120)); c.arc(960, 480, 60, 0, 6.2832); c.fill(); P.note(c, 'Type II: a star', 960, 640, 28, align='c')
    c = S.new(0.6, at='A Type Three', fade=3)
    r = random.Random(4)
    for i in range(500):
        a = r.uniform(0, 14); d = a * 12 + r.gauss(0, 9); arm = r.choice([0, 3.1416]); P.col(c, (200, 205, 230), r.uniform(0.2, 0.8)); c.arc(1500 + d * math.cos(a + arm), 480 + d * 0.55 * math.sin(a + arm), r.uniform(0.6, 1.8), 0, 6.2832); c.fill()
    P.note(c, 'Type III: a galaxy', 1500, 640, 28, align='c')
    c = S.new(0.6, at='humanity stood, in twenty twenty-one, at about zero point seven three', fade=3)
    P.line(c, [(300, 820), (1620, 820)], (130, 142, 136), 2, 0.7)
    for k, s in enumerate(['0', 'I', 'II', 'III']):
        P.line(c, [(300 + k * 440, 810), (300 + k * 440, 830)], (130, 142, 136), 1.5, 0.7); P.text(c, s, 300 + k * 440, 868, 24, (130, 142, 136), 0.8, align='c')
    P.col(c, WARM); c.arc(300 + 0.73 * 440, 820, 10, 0, 6.2832); c.fill(); P.text(c, 'us: about 0.73', 300 + 0.73 * 440, 790, 28, P.TEXT, 0.9, italic=True, align='c')
    S.drift('dust', 0.9, 100, 1000, (170, 180, 210), 0.06, v=(2, -1))
    P.label(S, 'the Kardashev scale, 1964', 'a way of ranking civilizations by the energy they command', y=220)


@scene(11, 'And measured against time, it is younger still', cam='up')
def thin_layer(S):
    P.night(S, 'deep', yh=380, stars=320)
    c = S.new(0.6); P.strata(c, P.X0, 330, P.X1 - P.X0, 1040, [(0.2, (86, 74, 56)), (0.16, (70, 66, 60)), (0.24, (96, 84, 66)), (0.18, (74, 70, 66)), (0.22, (58, 52, 48))], seed=17)
    P.line(c, [(P.X0, 330), (P.X1, 330)], (210, 170, 96), 3, 0.95)
    S.glow(960, 330, 520, (200, 150, 80), 0.6, strength=0.28, flicker=0.15, rate=0.4)
    c = S.new(0.6); P.arrow(c, 1180, 250, 1080, 322, (200, 204, 190), 2, 0.7); P.note(c, 'our layer', 1196, 248, 28)
    S.drift('dust', 0.9, 300, 1300, (190, 180, 160), 0.06, v=(2, 1))
    P.label(S, 'the Anthropocene: not made official', 'the committee responsible voted not to make it official', sub='a vote of 12 to 4, in March 2024', y=1000)
    P.label(S, 'industry: 300 years. The slope: 12,000. Life on land: half a billion', 'Our whole industrial age is three hundred years deep', y=1000, hold=11)


@scene(11, 'So here is the honest count, one last time', cam='in')
def final_count(S):
    P.night(S, 'deep', yh=1200, stars=800, clouds=0.1, ymax=1200)
    S.glow(960, 560, 700, (70, 90, 130), 0.4, strength=0.22, flicker=0.06)
    rows = [('Before us, none that we can find', 'before us', '0'), ('Beginnings: about six', 'beginnings', 'about 6'), ('Civilizations in all: twenty or thirty', 'civilizations in all', '20 to 30'), ('And today: one', 'today', '1')]
    for i, (ph, a, b) in enumerate(rows):
        c = S.new(0, at=ph, fade=2.5, screen=True); y = 330 + i * 160
        P.text(c, a, 900, y, 44, (170, 174, 160), 0.9, italic=True, align='r'); P.text(c, b, 1000, y + 8, 76, P.TEXT, 0.95)


@scene(11, 'Whether a future geologist will find our layer in the rock', cam='out')
def closing(S):
    P.night(S, 'dawn', yh=700, stars=260, sun=(960, 720), clouds=0.2)
    c = S.new(0.5); P.ridge(c, 700, 20, 1151, (30, 34, 46), (12, 14, 18))
    c = S.new(0.7)
    sil = (10, 12, 16)
    P.ziggurat(c, 300, 780, 300, 190, sil, tiers=3, lit=0.0); P.pyramid(c, 620, 780, 300, 210, (14, 16, 20), (8, 9, 12)); P.colossal_head(c, 900, 780, 150, sil, 2)
    P.ziggurat(c, 1160, 780, 220, 250, sil, tiers=8, taper=0.8, lit=0.0)
    for j in range(4):
        P.column(c, 1400 + j * 50, 780, 18, 170 if j % 2 == 0 else 100, sil, j, cap=False)
    P.skyline(c, 1640, 2000, 780, 260, sil, 3, lights=0.2)
    c = S.new(0.85); P.ground(c, 780, (8, 10, 12), (3, 4, 5))
    c = S.new(0.9); P.figure(c, 960, 900, 60, (2, 3, 4))
    S.drift('mist', 0.8, 620, 820, (150, 140, 140), 0.16, v=(5, 0))
    P.fore(S, 1040, 12, (3, 4, 5))
    c = S.new(0, at='Thank you for watching Vault of Time', fade=3, screen=True); P.text(c, 'Vault of Time', 960, 300, 60, P.TEXT, 0.9, italic=True, align='c')
