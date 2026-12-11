# Opening and Chapter 1: What counts as a civilization?
import math, random
INK = (8, 12, 16)
BRICK = (104, 78, 58)
MUD = (110, 92, 68)
WARM = (196, 150, 92)
COOL = (130, 166, 190)
CRADLES = [(45.6, 31.3, 'Mesopotamia'), (31.2, 27.0, 'Egypt'), (69.0, 27.5, 'the Indus'), (113.0, 34.5, 'China'), (-77.5, -10.9, 'Peru'), (-94.5, 18.0, 'Mexico')]


def world(S, k=7.6, lon0=10, lat0=18, **kw):
    return P.geo_map(S, lon0, lat0, k, **kw)


@scene(0, None, cam='in')
def indus_ruins(S):
    P.night(S, 'dusk', yh=640, stars=160, clouds=0.25, sun=(1380, 640))
    c = S.new(0.45); P.ridge(c, 640, 26, 11, (40, 40, 48), (22, 24, 30), freq=1 / 900)
    c = S.new(0.6); P.ground(c, 690, (46, 38, 32), (16, 14, 12))
    r = random.Random(4)
    for i in range(9):                                              # low brick walls of a buried city, in rows
        x = -300 + i * 300 + r.uniform(-40, 40); P.coursed(c, x, 660 - r.uniform(0, 30), r.uniform(120, 220), r.uniform(40, 70), 9, BRICK, i, var=0.25)
    c = S.new(0.8); P.ground(c, 800, (34, 28, 24), (10, 9, 8))
    for i in range(7):
        x = -200 + i * 360 + r.uniform(-50, 50); h = r.uniform(70, 150); P.coursed(c, x, 800 - h, r.uniform(180, 300), h + 20, 13, P.mix(BRICK, (0, 0, 0), 0.15), 20 + i, var=0.3)
    P.line(c, [(P.X0, 850), (P.X1, 850)], (0, 0, 0), 30, 0.35)                 # a straight street between the walls
    c = S.new(0.8); P.figure(c, 1240, 842, 46, INK); P.figure(c, 1290, 846, 44, INK, 'bend')
    S.drift('dust', 0.9, 300, 1000, (190, 160, 120), 0.16, v=(7, -1))
    c, _ = P.fore(S, 1000, 3, (8, 9, 10))
    P.label(S, 'September 1924', 'In September of nineteen twenty-four', sub='John Marshall announces the cities of the Indus')
    P.label(S, 'larger than Egypt and Mesopotamia together', 'larger than ancient Egypt and Mesopotamia put together', sub='perhaps several million people')


@scene(0, 'It had been missing', cam='out')
def indus_missing(S):
    pj = P.geo_map(S, 62, 27, 30, places=[(46, 33, 'Mesopotamia', 20), (31, 25, 'Egypt', 20), (78, 20, 'INDIA', 22), (62, 16, 'Arabian Sea', 20)])
    c = S.new(0.6, at=1.5, fade=5)
    P.blob(c, [pj(*p) for p in [(66, 36), (72, 35), (77, 31), (77, 28), (73, 22), (69, 21), (64, 24.5), (62, 27), (64, 31)]], (190, 140, 80), 0.3, edge=(210, 160, 96))
    c = S.new(0.8)
    for (lo, la, nm) in [(68.14, 27.33, 'Mohenjo-daro'), (72.87, 30.63, 'Harappa')]:
        P.marker(S, c, *pj(lo, la), nm)
    P.label(S, 'missing for more than three thousand years', 'It had been missing', hold=9)


def monument_row(S, at=None):
    """A long row of ruined monuments fading into the distance."""
    P.night(S, 'deep', yh=700, stars=520, clouds=0.15, moonpos=(1500, 200), r=26)
    S.glow(980, 690, 520, (170, 110, 60), 0.3, strength=0.35, flicker=0.05)
    kinds = ['zig', 'pyr', 'head', 'step', 'cols', 'mound', 'zig', 'pyr', 'step', 'cols', 'head', 'zig']
    for i in range(11, -1, -1):
        u = i / 11.0; sc = 1.0 / (1 + u * 3.4); d = 1.0 - 0.6 * u
        x = 960 + (-1 if i % 2 else 1) * (130 + 640 * sc); base = 700 + 230 * sc
        rgb = P.mix((70, 72, 74), (30, 46, 60), u)
        c = S.new(0.42 + 0.5 * (1 - u))
        k = kinds[i]; h = 400 * sc
        if k == 'zig': P.ziggurat(c, x, base, h * 1.4, h, rgb, tiers=3, seed=i)
        elif k == 'pyr': P.pyramid(c, x, base, h * 1.7, h * 1.1, P.mix(rgb, (200, 200, 190), 0.2), P.mix(rgb, (0, 0, 0), 0.5), steps=8)
        elif k == 'head': P.colossal_head(c, x, base, h * 0.8, rgb, i)
        elif k == 'step': P.ziggurat(c, x, base, h * 1.0, h * 1.1, rgb, tiers=8, taper=0.8, seed=i)
        elif k == 'mound': P.mound(c, x, base, h * 2.0, h * 0.5, rgb)
        else:
            for j in range(5):
                P.column(c, x - h * 0.5 + j * h * 0.25, base, h * 0.09, h * (0.9 if j % 2 == 0 else 0.5), rgb, i + j, cap=j % 2 == 0)
    c = S.new(0.95); P.ground(c, 940, (10, 12, 14), (3, 4, 5))
    S.drift('mist', 0.6, 560, 900, (120, 130, 140), 0.22, v=(6, 0))
    c = S.new(1.0); P.figure(c, 960, 968, 40, (2, 3, 4))


@scene(0, 'How many civilizations has the Earth really had', cam='in')
def how_many(S):
    monument_row(S)
    for i, (ph, s, x) in enumerate([('Six?', 'six?', 520), ('Twenty-one?', 'twenty-one?', 960), ('Only one?', 'only one?', 1400)]):
        c = S.new(0, at=ph, fade=1.6, screen=True); P.text(c, s, x, 250, 44, P.TEXT, 0.85, italic=True, align='c')
    P.label(S, 'and before human beings?', 'And could there have been anything at all before human beings')


@scene(0, 'In this documentary we will try to give an honest count', cam='right')
def six_lights(S):
    pj = world(S, places=[(-30, 35, 'Atlantic Ocean', 20), (80, -10, 'Indian Ocean', 20), (-120, 10, 'Pacific Ocean', 20)])
    c = S.new(0.8, at='We will visit the six places', fade=4)
    for (lo, la, nm) in CRADLES:
        P.marker(S, c, *pj(lo, la), nm, size=22)
    P.label(S, 'six places where it began on its own', 'the six places where it seems to have begun on its own')
    P.label(S, 'and the historians who tried to count', 'the historians who tried to number the civilizations', hold=8)


# ---------------------------------------------------------------- Chapter 1
@scene(1, None, cam='in')
def map1(S):
    P.chapter_map(S, 8, 47, 34, (2.35, 48.85), 'first used in French, 1757', 'Chapter One', 'What counts as a civilization?', 'A young word, and a famous checklist',
                  'the word: 1757', 1757, 1767, places=[(14, 52, 'EUROPE', 24), (-18, 46, 'Atlantic Ocean', 22)])


@scene(1, 'It comes from Latin roots', cam='right')
def the_word(S):
    P.panel(S, glow=(960, 520, 900))
    steps = [('civis, a citizen', 'civis', 'a citizen', 330), ('civitas, a city', 'civitas', 'a city', 760), ('seventeen fifty-seven', 'civilisation', 'French, 1757', 1190), ('seventeen sixty-seven', 'civilization', 'English, 1767', 1620)]
    for i, (ph, w, sub, x) in enumerate(steps):
        c = S.new(0.6, at=ph, fade=2.5); P.text(c, w, x, 520, 50, P.TEXT, 0.9, italic=True, align='c'); P.note(c, sub, x, 572, 24, align='c')
        if i:
            P.arrow(c, x - 300, 506, x - 150, 506, (150, 160, 150), 2, 0.5)
    c = S.new(0.6, at='To be civilized was to be further along a road of progress', fade=4)
    P.note(c, 'born in the Enlightenment, as the opposite of "barbarism"', 960, 760, 28, align='c')
    P.label(S, 'a word with an opinion attached', 'it was born with an opinion attached', y=200, x=130)


@scene(1, 'So when archaeologists use the word civilization now', cam='left')
def a_kind_of_society(S):
    c2, f = P.vista(S, 'amber', yh=640, seed=31, sun=(420, 650), stars=80, mist=(150, 120, 90))
    c = S.new(0.7); P.citywall(c, 300, 1700, 760, 70, MUD, 2, towers=7, gate=1000)
    P.ziggurat(c, 1250, 690, 330, 200, MUD, tiers=3, seed=5)
    rf = P.flatroofs(c, 380, 1640, 700, 2, MUD, 6, hw=(50, 90), hh=(26, 50), rise=22, ladders=False)
    c = S.new(0.85); P.ground(c, 800, (36, 30, 22), (10, 9, 7)); P.cereal(c, P.X0, P.X1, 830, 900, 16, 40, seed=3)
    for x in (620, 700, 1380):
        P.figure(c, x, 812, 34, INK, 'bend')
    S.walker([(900, 800), (1000, 770), (1000, 760)], 0.85, h=30, speed=5, load=True)
    for (x, y) in rf[::7]:
        P.lamp(S, x, y, 0.7, r=60, strength=0.3)
    S.drift('dust', 0.9, 500, 900, (200, 170, 120), 0.12, v=(6, -1))
    P.fore(S, 1010, 7, (8, 8, 7))
    P.label(S, 'a large, complex society', 'A large one. A complex one', sub='a state, cities, and some form of record keeping')
    P.label(S, 'not everyone grows food', 'A society where not everyone grows food', sub='potters, priests, soldiers and officials, fed by the farmers')


@scene(1, 'The most famous attempt to pin this down', cam='in')
def childe(S):
    P.panel(S, top=(10, 10, 12), bot=(26, 20, 16), glow=(700, 420, 700, (120, 80, 40)))
    c = S.new(0.5); P.ground(c, 800, (30, 22, 16), (10, 8, 6))                    # desk
    c = S.new(0.6)
    P.fillp(c, [(560, 300), (1260, 280), (1300, 780), (600, 800)], (150, 142, 120))  # journal page
    P.text(c, 'THE TOWN PLANNING REVIEW', 930, 380, 26, (40, 34, 28), 0.85, align='c', spacing=3)
    P.text(c, 'The Urban Revolution', 930, 470, 46, (30, 26, 22), 0.9, italic=True, align='c')
    P.text(c, 'V. Gordon Childe', 930, 530, 28, (40, 34, 28), 0.85, align='c')
    for i in range(7):
        P.line(c, [(660, 590 + i * 24), (1210 - (i % 3) * 60, 588 + i * 24)], (60, 54, 44), 2, 0.4)
    for i in range(3):
        P.book(c, 1420 + i * 56, 800, 48, 230 - i * 20, [(60, 40, 34), (40, 52, 50), (64, 54, 36)][i])
    P.lamp(S, 420, 330, 0.6, r=420, strength=0.45)
    P.label(S, 'V. Gordon Childe', 'Vere Gordon Childe', sub='"the urban revolution"')
    P.label(S, 'ten signs of the first civilizations, 1950', 'he set out ten signs', hold=9)


TEN = [('One. The settlements', 'larger, denser settlements'), ('Two. They hold', 'full-time specialists'), ('Three. The farmers', 'a surplus paid as tithe or tax'),
       ('Four. There are monumental', 'monumental public buildings'), ('Five. There is a ruling', 'a ruling class'), ('Six. There is writing', 'writing'),
       ('Seven. There are exact', 'exact sciences'), ('Eight. There is a developed', 'a developed style of art'), ('Nine. There is regular', 'long-distance trade'),
       ('And ten.', 'a state based on residence, not kinship')]


@scene(1, 'Here is his list, in plain words', cam='up')
def ten_signs(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, "Childe's ten signs", 960, 170, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, s) in enumerate(TEN):
        x = 330 if i < 5 else 1030; y = 300 + (i % 5) * 130
        c = S.new(0.6, at=ph, fade=2.0); P.step_no(c, i + 1, x, y); P.text(c, s, x + 44, y, 32, P.TEXT, 0.9)


@scene(1, 'It is a clear list', cam='left')
def fits_mesopotamia(S):
    P.night(S, 'teal', yh=660, stars=260, moonpos=(380, 200), r=26)
    c = S.new(0.5); P.ground(c, 680, (24, 34, 34), (10, 14, 14))
    c = S.new(0.65); P.ziggurat(c, 1180, 760, 620, 380, (92, 80, 64), tiers=3, seed=2); P.citywall(c, 200, 2000, 780, 60, (80, 70, 56), 3, towers=9)
    c = S.new(0.75); P.water(S, c, 800, 900, depth=0.75, seed=4); P.boat(c, 620, 850, 150)
    c = S.new(0.9); P.ground(c, 900, (12, 14, 12), (5, 6, 5)); P.reeds(c, P.X0, P.X1, 905, 240, 60, seed=2)
    for i in range(4):
        P.palm(c, 180 + i * 520, 905, 200 + (i % 2) * 60, seed=i)
    P.lamp(S, 1180, 420, 0.65, r=120, strength=0.4)
    P.label(S, 'it fits Mesopotamia well', 'it fits well', sub='the trouble begins when you carry it around the world', hold=9)


@scene(1, 'Take number six, writing', cam='right')
def fails_writing(S):
    c2, f = P.vista(S, 'dawn', yh=620, seed=44, far=(46, 44, 50), mid=(40, 36, 30), stars=60, sun=(1500, 640))
    c = S.new(0.7); P.ground(c, 720, (52, 44, 34), (20, 17, 13))
    P.ziggurat(c, 760, 730, 640, 220, (88, 76, 60), tiers=4, seed=3, shrine=False)
    P.mound(c, 1500, 730, 440, 110, (74, 64, 50))
    c = S.new(0.8); c.save(); c.translate(1220, 860); c.scale(1, 0.3); c.arc(0, 0, 210, 0, 6.2832); c.restore(); P.col(c, (16, 13, 10)); c.fill()   # sunken round plaza
    c.save(); c.translate(1220, 860); c.scale(1, 0.3); c.arc(0, 0, 222, 0, 6.2832); c.restore(); P.col(c, (120, 104, 80), 0.6); c.set_line_width(5); c.stroke()
    S.walker([(300, 900), (900, 880), (1500, 900)], 0.85, h=28, speed=6)
    S.drift('sand', 0.9, 700, 1000, (190, 160, 120), 0.14, v=(12, 0))
    P.fore(S, 1010, 9, (12, 10, 8))
    P.label(S, 'coast of Peru, about 5,000 years ago', 'On the coast of Peru', sub='great mounds and plazas: no writing, no pottery')


@scene(1, 'Take number four and number five, monuments and rulers', cam='in')
def fails_rulers(S):
    P.night(S, 'violet', yh=560, stars=260)
    c = S.new(0.5); P.ground(c, 560, (30, 26, 30), (14, 12, 14))
    c = S.new(0.7)                                                  # a straight street between brick houses, drawn in perspective
    vx, vy = 960, 540
    for side in (-1, 1):
        for i in range(7):
            u0, u1 = i / 7.0, (i + 0.9) / 7.0; x0 = vx + side * (120 + 900 * u0 ** 1.5); x1 = vx + side * (120 + 900 * u1 ** 1.5)
            h0, h1 = 60 + 380 * u0 ** 1.5, 60 + 380 * u1 ** 1.5; b0, b1 = vy + 30 + 420 * u0 ** 1.5, vy + 30 + 420 * u1 ** 1.5
            P.stone(c, [(x0, b0 - h0), (x1, b1 - h1), (x1, b1), (x0, b0)], P.mix(BRICK, (0, 0, 0), 0.2 + 0.1 * (i % 2)), i + (10 if side > 0 else 0), lit=0.15)
    P.fillp(c, [(vx - 110, vy + 30), (vx + 110, vy + 30), (vx + 1000, 1010), (vx - 1000, 1010)], (22, 18, 16))
    P.fillp(c, [(vx + 60, vy + 30), (vx + 84, vy + 30), (vx + 800, 1010), (vx + 620, 1010)], (8, 8, 9))     # covered drain along the street
    S.walker([(900, 1000), (950, 640)], 0.7, h=44, speed=5)
    P.lamp(S, 700, 720, 0.7, r=110, strength=0.3); P.lamp(S, 1260, 760, 0.7, r=120, strength=0.3)
    S.drift('dust', 0.9, 300, 1000, (160, 150, 170), 0.1, v=(3, -1))
    P.label(S, 'the cities of the Indus', 'The cities of the Indus', sub='straight streets, drains, standard weights')
    P.label(S, 'no palace or temple found for certain', 'no one has found conclusive evidence there of a palace or a temple', y=200)


@scene(1, "So scholars today mostly treat Childe's list", cam='right')
def bundle(S):
    P.panel(S, glow=(960, 540, 900))
    r = random.Random(8)
    c = S.new(0.6)
    for i, (_, s) in enumerate(TEN):
        a = 6.2832 * i / 10; x, y = 960 + 560 * math.cos(a), 540 + 300 * math.sin(a)
        P.line(c, [(960, 540), (x, y)], (120, 140, 140), 1.2, 0.25); P.text(c, s, x, y, 24, P.TEXT, 0.8, italic=True, align='c')
    S.glow(960, 540, 260, (190, 140, 80), 0.6, strength=0.4, flicker=0.2, rate=0.4)
    P.label(S, 'features that tend to travel together', 'a bundle of features that tend to travel together', sub='not a test to be passed line by line', y=1000, x=130)


@scene(1, 'This matters for our count', cam='in')
def three_lines(S):
    P.panel(S, glow=(960, 620, 1000))
    c = S.new(0.6); x0, x1, y = 260, 1700, 640
    P.line(c, [(x0, y), (x1, y)], (130, 142, 136), 2, 0.7)
    fx = lambda ya: x1 - (x1 - x0) * ya / 12000.0
    for ya in range(0, 12001, 2000):
        P.line(c, [(fx(ya), y - 8), (fx(ya), y + 8)], (130, 142, 136), 1.4, 0.7); P.text(c, ('%d,000 years ago' % (ya // 1000)) if ya else 'today', fx(ya), y + 40, 20, (130, 142, 136), 0.7, align='c')
    for ph, ya, s, h in [('Draw it at the first monument', 11500, 'the first monument', 230), ('Draw it at the first large town', 9000, 'the first large town', 160), ('Draw it at cities with writing and kings', 5200, 'cities, writing and kings', 90)]:
        c = S.new(0.6, at=ph, fade=3); P.line(c, [(fx(ya), y), (fx(ya), y - h)], WARM, 3, 0.9); P.halo(c, fx(ya), y - h, 40, WARM, 0.4); P.text(c, s, fx(ya), y - h - 22, 30, P.TEXT, 0.9, italic=True, align='c')
    P.label(S, 'the answer depends on where you draw the line', 'depends completely on where you draw the line', y=220)


@scene(1, 'There is one more idea we need before we set out', cam='left')
def six_cradles(S):
    pj = world(S, places=[(-30, 35, 'Atlantic Ocean', 20), (80, -10, 'Indian Ocean', 20)])
    for (lo, la, nm), ph in zip(CRADLES, ['Mesopotamia, Egypt', 'Egypt, the Indus', 'the Indus valley, China', 'China, the coast of Peru', 'the coast of Peru', 'and the Gulf coast of Mexico']):
        c = S.new(0.8, at=ph, fade=2.5); P.marker(S, c, *pj(lo, la), nm, size=22, glow=False)
        x, y = pj(lo, la); S.glow(x, y, 90, (200, 140, 70), 0.8, strength=0.3, flicker=0.3, rate=0.45)
    P.label(S, 'cradles of civilization', 'cradles of civilization', sub='places where people crossed the line on their own')


@scene(1, 'A century ago, many scholars believed', cam='out')
def ripples(S):
    pj = world(S, k=9.5, lon0=40, lat0=25)
    x, y = pj(44, 33)
    for i in range(5):
        c = S.new(0.7, until='That view has been given up', fade=5); P.col(c, (190, 150, 96), 0.5 - i * 0.07); c.set_line_width(2.2); c.arc(x, y, 90 + i * 150, 0, 6.2832); c.stroke()
    c = S.new(0.8, at='The evidence now says it happened several times', fade=4)
    for (lo, la, nm) in CRADLES:
        P.marker(S, c, *pj(lo, la), None)
    P.label(S, 'the old view: invented once, then spread', 'had been invented once, in the Near East', sub='now given up')
    P.label(S, 'it happened several times', 'it happened several times', sub='among people who had never heard of each other', hold=10)


@scene(1, 'That is a remarkable thing, when you think about it', cam='up')
def before_the_cradles(S):
    c2, f = P.vista(S, 'night', yh=660, seed=71, moonpos=(1420, 190), stars=420, mist=(90, 110, 120))
    c = S.new(0.75); P.mound(c, 960, 800, 1500, 170, (20, 26, 26))
    for i in range(7):
        P.tpillar(c, 720 + i * 80, 660 - 12 * math.sin(i * 1.1), 70 + (i % 3) * 14, 16, (60, 62, 60), i)
    c = S.new(0.85); P.campfire(S, c, 500, 840, 0.85, s=9, r=170); P.crowd(c, [(450, 846), (540, 850), (585, 838)], 30, INK)
    P.fore(S, 1000, 12, (6, 9, 11), grass_rgb=(14, 22, 20))
    P.label(S, 'built too early, by the wrong kind of people', 'Places that were built too early', sub='a hilltop in Turkey, before the first farm', hold=10)
    P.imagined(S)
