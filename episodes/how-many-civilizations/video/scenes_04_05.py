# Chapter 4: Uruk and the first city.  Chapter 5: Egypt and the Indus.
import math, random
INK = (8, 12, 16)
MUD = (110, 92, 68)
BRICK = (104, 78, 58)
WARM = (196, 150, 92)
CLAY = (112, 94, 68)


@scene(4, None, cam='in')
def map4(S):
    P.chapter_map(S, 43, 34, 92, (45.64, 31.32), 'Uruk', 'Chapter Four', 'Uruk and the first city', 'Southern Iraq, and Tell Brak in north-east Syria',
                  'c. 4000 – 3100 BCE', -4000, -3100, extra=[(41.06, 36.67, 'Tell Brak')], places=[(44.5, 33.8, 'MESOPOTAMIA', 22), (49.5, 28.3, 'Persian Gulf', 18), (37, 35, 'SYRIA', 20)])


def uruk_city(S, kind='amber', wall=True):
    c2, f = P.vista(S, kind, yh=600, seed=401, far=(50, 44, 44), mid=(44, 38, 30), stars=80, sun=(1560, 610), amp=16, clouds=0.25)
    c = S.new(0.62); P.ziggurat(c, 1120, 650, 520, 250, MUD, tiers=2, seed=3, lit=0.3)
    P.flatroofs(c, 250, 1750, 660, 3, MUD, 5, hw=(40, 80), hh=(20, 44), rise=16, ladders=False)
    if wall:
        c = S.new(0.7); P.citywall(c, 120, 1880, 720, 62, P.mix(MUD, (0, 0, 0), 0.15), 4, towers=11, gate=900)
    c = S.new(0.8); P.water(S, c, 760, 880, (30, 44, 50), (10, 18, 22), depth=0.8, seed=4, shine=(190, 160, 120)); P.boat(c, 500, 820, 170); P.boat(c, 1450, 850, 130, sail=False)
    c = S.new(0.92); P.ground(c, 880, (18, 16, 12), (6, 6, 5)); P.reeds(c, P.X0, P.X1, 886, 220, 60, seed=3)
    for i in range(4):
        P.palm(c, 80 + i * 560, 886, 210 + (i % 2) * 50, seed=i + 3)
    return c


@scene(4, 'Uruk lies in the south of Iraq', cam='right')
def uruk_first(S):
    uruk_city(S, wall=False)
    S.drift('dust', 0.9, 400, 900, (200, 170, 120), 0.1, v=(5, -1))
    P.label(S, 'Uruk', 'Uruk lies in the south of Iraq', sub='beside a dried-up channel of the Euphrates')


@scene(4, 'By around three thousand one hundred before the common era', cam='out')
def uruk_peak(S):
    uruk_city(S, 'dusk')
    for x in (520, 760, 1300, 1560):
        P.lamp(S, x, 640, 0.62, r=70, strength=0.3)
    P.label(S, 'about 600 acres, up to 50,000 people', 'It may have held as many as fifty thousand people', sub='the largest urban area on Earth, c. 3100 BCE')
    P.label(S, 'a wall nearly six miles long', 'a wall nearly six miles long', sub='credited in the Epic of Gilgamesh to Gilgamesh himself', hold=10)


@scene(4, 'At the heart of Uruk were two sacred districts', cam='up')
def white_temple(S):
    P.night(S, 'night', yh=700, stars=460, moonpos=(380, 200), r=28)
    c = S.new(0.6); P.ground(c, 800, (30, 28, 24), (10, 10, 9))
    c = S.new(0.7); P.ziggurat(c, 960, 820, 1300, 420, (92, 80, 62), tiers=2, seed=4, shrine=False, lit=0.2)
    P.block(c, 780, 300, 360, 106, (150, 148, 140), 5, j=0.0, tex=False)
    for i in range(9):
        P.col(c, (40, 40, 40), 0.5); c.rectangle(800 + i * 38, 318, 12, 88); c.fill()
    P.col(c, (6, 8, 10)); c.rectangle(940, 340, 40, 66); c.fill()
    P.lamp(S, 960, 380, 0.7, r=170, strength=0.45); P.lamp(S, 700, 800, 0.7, r=90, strength=0.3); P.lamp(S, 1220, 800, 0.7, r=90, strength=0.3)
    S.walker([(960, 820), (960, 420)], 0.7, h=30, speed=4)
    P.fore(S, 1010, 4, (7, 8, 8))
    P.label(S, 'Eanna, the district of the goddess Inanna', 'One, called Eanna, belonged to the goddess Inanna')
    P.label(S, 'the White Temple', 'archaeologists call the White Temple', sub='on a single enormous terrace')
    P.imagined(S, 'reconstruction simplified')


@scene(4, 'You may picture the first writing as poetry', cam='in')
def first_tablets(S):
    P.panel(S, top=(12, 10, 8), bot=(30, 22, 16), glow=(960, 520, 900, (120, 80, 40)))
    c = S.new(0.6, at='About a hundred and ninety of the very earliest', fade=3)
    for i in range(3):
        P.tablet(c, 200 + i * 150, 380 + (i % 2) * 150, 130, 100, CLAY, i, cols=3, rows=2, kind='num', lines=False)
    P.note(c, 'about 190 tablets: numbers only', 400, 720, 24, align='c'); P.note(c, 'c. 3500 BCE', 400, 752, 22, align='c')
    c = S.new(0.6, at='Then come nearly two thousand tablets from the next level', fade=3)
    for i in range(4):
        P.tablet(c, 720 + (i % 2) * 210, 330 + (i // 2) * 180, 190, 150, CLAY, 10 + i, cols=4, rows=3, kind='num')
    P.note(c, 'nearly 2,000 from the next level', 930, 720, 24, align='c')
    c = S.new(0.6, at='and more than three thousand from the level after that', fade=3)
    for i in range(4):
        P.tablet(c, 1290 + (i % 2) * 210, 330 + (i // 2) * 180, 190, 150, CLAY, 20 + i, cols=4, rows=3, kind='sign')
    P.note(c, 'more than 3,000 from the level after', 1500, 720, 24, align='c')
    P.lamp(S, 300, 250, 0.6, r=360, strength=0.4)
    P.label(S, 'the oldest tablets are bookkeeping', 'The oldest tablets from Uruk are bookkeeping', y=950)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'marks are invented, not copied from real tablets', 1790, 1030, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(4, 'On a few of those barley tablets there is a name', cam='left')
def kushim(S):
    P.panel(S, top=(12, 10, 8), bot=(30, 22, 16), glow=(760, 520, 800, (120, 80, 40)))
    c = S.new(0.6); P.tablet(c, 460, 260, 640, 480, CLAY, 7, cols=6, rows=4, kind='sign')
    c = S.new(0.7); P.cereal(c, 1250, 1750, 760, 60, 260, 420, seed=3); S.set(xform=lambda t: (3 * math.sin(t * 0.5), 0, 0, 0, 0))
    P.fillp(c, [(1200, 760), (1800, 760), (1760, 800), (1240, 800)], (60, 44, 30))
    P.lamp(S, 380, 240, 0.6, r=420, strength=0.45)
    P.label(S, 'Kushim', 'there is a name: Kushim', sub='the earliest personal name known in writing')
    P.label(S, 'someone keeping track of barley', 'It was someone keeping track of barley', hold=8)


@scene(4, "So in Uruk, within a few centuries, almost all of Childe's ten signs appear together", cam='in')
def uruk_ticks(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.text(c, 'Uruk against the ten signs', 960, 190, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, s) in enumerate([('A huge, dense settlement', 'a huge, dense settlement'), ('Full-time specialists', 'full-time specialists'), ('A surplus gathered by the temple', 'a surplus gathered by the temple'),
                                 ('Monumental buildings', 'monumental buildings'), ('Writing. Arithmetic', 'writing and arithmetic'), ('Long-distance trade', 'long-distance trade')]):
        c = S.new(0.6, at=ph, fade=2); P.tick(c, 620, 300 + i * 100 - 10, 20, True); P.text(c, s, 670, 300 + i * 100, 32, P.TEXT, 0.9)
    P.label(S, 'often called the first true city', 'many scholars call Uruk the first true city', y=980)


@scene(4, 'But is that the whole truth?', cam='up')
def to_brak(S):
    pj = P.geo_map(S, 43, 34.2, 150, places=[(44.6, 33.2, 'MESOPOTAMIA', 24), (38.5, 35, 'SYRIA', 22), (48.9, 29.6, 'Persian Gulf', 18)])
    c = S.new(0.6); P.line(c, [pj(38.0, 37.2), pj(40, 35.5), pj(42, 34.2), pj(44.5, 32.5), pj(46.5, 31.2), pj(47.8, 30.4)], (70, 120, 150), 3, 0.6)
    P.line(c, [pj(41, 37.5), pj(43.2, 35.5), pj(44.4, 33.4), pj(46.4, 31.8), pj(47.8, 30.4)], (70, 120, 150), 3, 0.6)
    c = S.new(0.8); P.marker(S, c, *pj(45.64, 31.32), 'Uruk')
    c = S.new(0.8, at='there is another great mound, called Tell Brak', fade=3); P.marker(S, c, *pj(41.06, 36.67), 'Tell Brak')
    P.label(S, 'Tell Brak: walls and a lower town by c. 4200 – 3900 BCE', 'it had walls and a lower town', sub='about 135 acres, then about 320')
    P.label(S, 'the north grew up on its own', 'the north of Mesopotamia was developing independently', hold=9)


@scene(4, 'Tell Brak had its own great shrine', cam='right')
def eye_temple(S):
    P.panel(S, top=(8, 10, 14), bot=(22, 22, 22), glow=(960, 600, 900, (90, 90, 80)))
    c = S.new(0.5); P.ground(c, 820, (30, 28, 24), (10, 10, 9))
    c = S.new(0.65)
    r = random.Random(6)
    for i in range(13):                                             # small stone figures with wide eyes (simplified)
        x = 240 + i * 120; h = r.uniform(150, 260); w = h * 0.5
        P.stone(c, [(x - w / 2, 820), (x - w * 0.42, 820 - h * 0.62), (x - w * 0.5, 820 - h), (x + w * 0.5, 820 - h), (x + w * 0.42, 820 - h * 0.62), (x + w / 2, 820)], (150, 148, 136), i, lit=0.2)
        for sx in (-1, 1):
            P.col(c, (30, 30, 30), 0.8); c.set_line_width(3); c.save(); c.translate(x + sx * w * 0.24, 820 - h * 0.82); c.scale(1, 0.7); c.arc(0, 0, w * 0.17, 0, 6.2832); c.restore(); c.stroke()
            c.arc(x + sx * w * 0.24, 820 - h * 0.82, w * 0.05, 0, 6.2832); c.fill()
    S.glow(960, 500, 700, (180, 150, 100), 0.6, strength=0.25, flicker=0.12)
    S.drift('dust', 0.9, 200, 1000, (190, 180, 160), 0.1, v=(3, -1))
    P.label(S, 'the Eye Temple', 'known as the Eye Temple', sub='thousands of small figures with wide, staring eyes', y=980)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'figures simplified', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(4, 'So the first city may not have been a single place', cam='left')
def first_city_claims(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, 'Which was the first city?', 960, 190, 40, P.TEXT, 0.9, italic=True, align='c')
    rows = [('For the largest early settlement', 'the largest early settlement', 'the mega-sites of Ukraine'), ('For the earliest walled town', 'the earliest walled town', 'Jericho'),
            ('For the earliest city with temples, officials and written accounts', 'temples, officials, written accounts', 'Uruk, with Tell Brak close beside it')]
    for i, (ph, a, b) in enumerate(rows):
        c = S.new(0.6, at=ph, fade=3); y = 380 + i * 170
        P.text(c, a, 900, y, 32, (170, 174, 160), 0.85, italic=True, align='r'); P.arrow(c, 930, y - 10, 1010, y - 10, (150, 160, 150), 2, 0.5); P.text(c, b, 1040, y, 34, P.TEXT, 0.92)
    P.label(S, 'it depends what you mean by a city', 'It depends what you mean by a city', y=1000)


@scene(4, 'And what did this first civilization actually invent', cam='in')
def sumer_invented(S):
    P.panel(S, top=(10, 10, 10), bot=(28, 22, 16), glow=(960, 540, 1000, (110, 80, 50)))
    c = S.new(0.6); P.text(c, 'Sumer: what it can fairly claim', 960, 170, 38, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='Writing, yes', fade=3); P.tablet(c, 220, 300, 240, 180, CLAY, 3, kind='sign'); P.note(c, 'writing', 340, 530, 28, align='c')
    c = S.new(0.6, at='City-states, yes', fade=3); P.citywall(c, 560, 860, 470, 60, MUD, 2, towers=3, gate=710); P.ziggurat(c, 710, 410, 160, 100, MUD, tiers=2); P.note(c, 'city-states', 710, 530, 28, align='c')
    c = S.new(0.6, at='A way of counting in sixties', fade=3)
    for i in range(60):
        a = 6.2832 * i / 60; l = 14 if i % 10 else 30; P.line(c, [(1100 + (100 - l) * math.cos(a), 390 + (100 - l) * math.sin(a)), (1100 + 100 * math.cos(a), 390 + 100 * math.sin(a))], (170, 174, 160), 2, 0.7)
    P.note(c, 'counting in sixties', 1100, 530, 28, align='c')
    c = S.new(0.6, at='Written law', fade=3); P.tablet(c, 1380, 280, 200, 220, CLAY, 9, cols=5, rows=5, kind='sign'); P.note(c, 'the oldest law code found so far', 1480, 530, 28, align='c')
    c = S.new(0.6, at='Beer was brewed here very early', fade=3); P.jar(c, 960, 860, 150, (96, 72, 52), band=(60, 44, 30)); P.jar(c, 1100, 860, 110, (86, 66, 48)); P.note(c, 'beer: a ration tablet of c. 3000 BCE', 1010, 910, 28, align='c')
    S.drift('dust', 0.9, 100, 1000, (200, 180, 140), 0.08, v=(3, -1))


@scene(4, 'But the wheel is a different matter', cam='right')
def wheel(S):
    pj = P.geo_map(S, 30, 42, 30, places=[(15, 52, 'EUROPE', 24), (44, 30, 'Mesopotamia', 20), (48, 46, 'Caucasus', 20), (22, 36, 'Mediterranean Sea', 18)])
    c = S.new(0.8, at=2, fade=3)
    for lo, la, nm in [(45, 32.5, 'Mesopotamia'), (41, 44.5, 'northern Caucasus'), (16, 49, 'central Europe')]:
        P.marker(S, c, *pj(lo, la), nm)
    c = S.new(0, at=3, fade=3, screen=True)                           # a solid plank wheel, turning slowly
    P.col(c, (70, 54, 38)); c.arc(1560, 760, 150, 0, 6.2832); c.fill(); P.col(c, (30, 22, 16)); c.set_line_width(5); c.arc(1560, 760, 150, 0, 6.2832); c.stroke(); c.arc(1560, 760, 24, 0, 6.2832); c.fill()
    P.line(c, [(1490, 628), (1490, 892)], (30, 22, 16), 4); P.line(c, [(1630, 628), (1630, 892)], (30, 22, 16), 4)
    P.label(S, 'wheeled vehicles: mid fourth millennium BCE', 'Wheeled vehicles appear in the middle of the fourth millennium', sub='in three regions at almost the same moment')
    P.label(S, 'nobody can say who made the first one', 'Nobody can say who made the first one', hold=8)


@scene(4, 'So Sumer was not the inventor of everything', cam='up')
def gathered(S):
    c = uruk_city(S, 'violet')
    for x in (420, 700, 1040, 1380, 1620):
        P.lamp(S, x, 650, 0.62, r=80, strength=0.32)
    S.drift('mist', 0.85, 700, 900, (120, 110, 140), 0.14, v=(5, 0))
    P.label(S, 'the city, the temple, the tablet, the tax', 'the city, the temple, the tablet, the tax', sub='many inventions, gathered into one way of life', hold=10)


# ---------------------------------------------------------------- Chapter 5
@scene(5, None, cam='in')
def map5(S):
    P.chapter_map(S, 50, 28, 32, (31.92, 26.18), 'Abydos', 'Chapter Five', 'Egypt and the Indus', 'The Nile valley, and the Indus valley in Pakistan and India',
                  'c. 3300 – 1900 BCE', -3300, -1900, extra=[(68.14, 27.33, 'Mohenjo-daro')], places=[(27, 22, 'EGYPT', 22), (45, 34, 'Mesopotamia', 18), (77, 22, 'INDIA', 22), (62, 17, 'Arabian Sea', 20)])


@scene(5, 'This is the puzzle of Egypt', cam='right')
def nile_villages(S):
    c2, f = P.vista(S, 'dawn', yh=620, seed=501, far=(60, 54, 54), mid=(50, 44, 34), stars=60, sun=(380, 640), amp=40)
    c = S.new(0.7); P.water(S, c, 700, 860, (40, 60, 70), (12, 24, 30), depth=0.7, seed=5, shine=(200, 170, 130))
    P.boat(c, 1100, 780, 220, sail=False)
    c = S.new(0.8); P.ground(c, 860, (30, 34, 22), (10, 12, 8))
    for i in range(7):
        P.hut(c, 240 + i * 120, 862, 90, 80, (80, 66, 46))
    for i in range(5):
        P.palm(c, 1300 + i * 130, 866, 220 + (i % 2) * 60, seed=i)
    P.reeds(c, P.X0, P.X1, 866, 200, 50, seed=5)
    S.walker([(200, 880), (1100, 874)], 0.8, h=32, speed=5, load=True)
    P.fore(S, 1010, 5, (8, 9, 7))
    P.label(S, 'farming villages along the Nile', 'Along the Nile, farming villages are known', sub='from around 6000 BCE')
    P.label(S, 'one kingdom, c. 3100 BCE', 'Upper and Lower Egypt were joined under a single king', sub='remembered as Narmer or as Menes', hold=9)


@scene(5, 'Now look closely at the objects from just before that moment', cam='in')
def borrowed(S):
    P.panel(S, top=(10, 10, 12), bot=(26, 22, 18), glow=(960, 540, 1000, (110, 90, 60)))
    c = S.new(0.6, at='There are cylinder seals', fade=3)
    P.lgrad(c, 250, 0, 370, 0, [(0, (150, 150, 140)), (1, (50, 50, 48))]); c.rectangle(250, 330, 120, 200); c.fill(); P.glyphs(c, 262, 350, 4, 5, 22, 3, (30, 30, 28), 0.7)
    P.note(c, 'cylinder seals', 310, 590, 26, align='c')
    c = S.new(0.6, at='There are buildings with walls of recessed panels', fade=3)
    for i in range(7):
        P.block(c, 560 + i * 44, 330 if i % 2 else 350, 40, 200 if i % 2 else 180, P.mix(MUD, (0, 0, 0), 0.25 * (i % 2)), i, j=0.0, tex=False)
    P.note(c, 'recessed-panel walls', 710, 590, 26, align='c')
    c = S.new(0.6, at='There is a famous flint knife with an ivory handle', fade=3)
    P.fillp(c, [(1010, 520), (1040, 330), (1110, 300), (1090, 520)], (150, 140, 120)); P.fillp(c, [(1016, 520), (1086, 520), (1076, 660), (1026, 660)], (190, 180, 150)); P.glyphs(c, 1030, 536, 2, 5, 18, 5, (60, 50, 40), 0.6)
    P.note(c, 'the Gebel el-Arak knife', 1050, 710, 26, align='c')
    c = S.new(0.6, at='And there is lapis lazuli', fade=3)
    for i in range(7):
        P.col(c, (40, 70, 150)); c.arc(1400 + i * 44, 440 + 16 * math.sin(i), 17, 0, 6.2832); c.fill(); P.col(c, (120, 150, 220), 0.5); c.arc(1395 + i * 44, 434 + 16 * math.sin(i), 5, 0, 6.2832); c.fill()
    P.note(c, 'lapis lazuli, imported from far to the east', 1530, 520, 26, align='c')
    S.drift('dust', 0.9, 100, 1000, (200, 180, 140), 0.08, v=(3, -1))
    P.label(S, 'Mesopotamian touches in early Egypt', 'There are cylinder seals, a thoroughly Mesopotamian invention', y=950)
    P.label(S, 'fashions and trade goods, not founders', 'they look like fashions and trade goods', sub='the old "dynastic race" theory has no academic support', y=950, hold=9)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'objects simplified', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(5, 'What about writing?', cam='left')
def uj_labels(S):
    P.panel(S, top=(12, 10, 8), bot=(30, 22, 16), glow=(960, 520, 900, (120, 80, 40)))
    c = S.new(0.6)
    r = random.Random(5)
    for i in range(10):
        x = 420 + (i % 5) * 230 + r.uniform(-14, 14); y = 320 + (i // 5) * 230 + r.uniform(-10, 10)
        P.block(c, x, y, 120, 120, (196, 184, 150), i, j=0.03, tex=False); P.glyphs(c, x + 24, y + 30, 2, 2, 30, 40 + i, (50, 40, 30), 0.75)
        P.col(c, (40, 30, 24)); c.arc(x + 104, y + 16, 5, 0, 6.2832); c.fill()
    c = S.new(0.6, at='Did the Egyptians hear of the idea from the east', fade=3); P.text(c, 'borrowed idea, or independent invention?', 960, 860, 34, P.TEXT, 0.9, italic=True, align='c')
    P.lamp(S, 300, 250, 0.6, r=380, strength=0.4)
    P.label(S, 'ivory labels from tomb U-j, Abydos', 'small ivory labels carrying signs', sub='c. 3400 – 3200 BCE', y=1000)
    P.label(S, 'no definite answer', 'there is simply no definite answer', y=1000, hold=8)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'marks are invented, not copied from real labels', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(5, 'Most lists today count Egypt as an independent beginning', cam='up')
def four_scripts(S):
    pj = P.geo_map(S, 20, 22, 7.6, places=[(-30, 35, 'Atlantic Ocean', 20), (80, -10, 'Indian Ocean', 20)])
    c = S.new(0.8, at='has four names on it', fade=3)
    for lo, la, nm in [(45.6, 31.3, 'Mesopotamia'), (31.2, 27, 'Egypt (?)'), (113, 34.5, 'China'), (-92, 17, 'Mesoamerica')]:
        P.marker(S, c, *pj(lo, la), nm, size=24)
    P.label(S, 'writing invented from nothing: four places', 'the usual list of places where writing was invented from nothing', sub='Egypt carries a small question mark')


@scene(5, 'What is not in question is what Egypt went on to do', cam='in')
def djoser(S):
    P.night(S, 'amber', yh=640, stars=60, sun=(1560, 640), clouds=0.2)
    c = S.new(0.5); P.ridge(c, 640, 14, 511, (70, 54, 42), (30, 24, 20))
    c = S.new(0.65); P.ziggurat(c, 860, 760, 760, 400, (140, 118, 86), tiers=6, taper=0.74, shrine=False, stair=False, lit=0.3)
    P.coursed(c, 200, 700, 1500, 64, 12, (120, 102, 76), 3)
    c = S.new(0.8); P.ground(c, 770, (84, 66, 44), (24, 19, 13))
    S.walker([(300, 840), (1500, 830)], 0.8, h=34, speed=5); S.walker([(1500, 880), (300, 870)], 0.8, h=38, speed=4, load=True)
    S.drift('sand', 0.9, 700, 1000, (210, 170, 110), 0.16, v=(14, 0))
    P.fore(S, 1020, 6, (12, 10, 7))
    P.label(S, "the first large building in stone", "the world's first large-scale building in stone", sub='the funeral complex of King Djoser')
    P.label(S, 'papyrus, planked boats, medical texts', 'It made paper from the papyrus reed', hold=9)


@scene(5, 'And it lasted', cam='right')
def egypt_lasted(S):
    P.panel(S, glow=(960, 600, 1000, (110, 90, 60)))
    c = S.new(0.6); x0, x1, y = 240, 1700, 600
    P.line(c, [(x0, y), (x1, y)], (130, 142, 136), 2, 0.7); fx = lambda yr: x0 + (yr + 4000) / 6000.0 * (x1 - x0)
    for yr in range(-4000, 2001, 1000):
        P.line(c, [(fx(yr), y - 8), (fx(yr), y + 8)], (130, 142, 136), 1.4, 0.7); P.text(c, ('%d BCE' % -yr) if yr < 0 else ('year 1' if yr == 0 else str(yr)), fx(yr), y + 40, 20, (130, 142, 136), 0.7, align='c')
    P.curve(S, 0.6, [(fx(-3150) + (fx(-30) - fx(-3150)) * k / 60.0, y - 30) for k in range(61)], WARM, 1, 9, w=16)
    c = S.new(0.6, at='is more than three thousand years', fade=3); P.text(c, 'more than 3,000 years', (fx(-3150) + fx(-30)) / 2, y - 70, 38, P.TEXT, 0.9, italic=True, align='c')
    P.note(c, 'unification, c. 3150 BCE', fx(-3150), y - 120, 22, align='c'); P.note(c, 'Rome, 30 BCE', fx(-30), y - 120, 22, align='c')
    P.label(S, 'a civilization that simply went on', 'but simply went on', y=900)


@scene(5, 'Now we turn east, to the civilization from the beginning of our story', cam='left')
def harappa_dig(S):
    P.night(S, 'dusk', yh=560, stars=100, clouds=0.3)
    c = S.new(0.5); P.ridge(c, 560, 16, 521, (46, 40, 44), (22, 20, 22))
    c = S.new(0.7); P.mound(c, 700, 780, 1500, 220, (70, 56, 44)); P.mound(c, 1750, 780, 900, 150, (60, 50, 40))
    for i in range(6):
        P.coursed(c, 380 + i * 120, 600 + (i % 2) * 20, 100, 70, 9, BRICK, i, var=0.25)
    c = S.new(0.82); P.ground(c, 800, (40, 32, 26), (12, 10, 9))
    for x, p in [(560, 'bend'), (640, 'stand'), (900, 'carry'), (1000, 'bend')]:
        P.figure(c, x, 812, 44, INK, p)
    P.tent(c, 1400, 815, 150, 100, (120, 110, 90)); P.lamp(S, 1400, 780, 0.82, r=140, strength=0.35)
    S.drift('dust', 0.9, 400, 950, (200, 160, 120), 0.14, v=(6, -1))
    P.fore(S, 1010, 7, (9, 8, 7))
    P.label(S, 'Harappa and Mohenjo-daro', 'Harappa and Mohenjo-daro', sub='dug in the early 1920s; announced in 1924')
    P.imagined(S)


@scene(5, 'What they had found was a civilization with no name', cam='out')
def indus_extent(S):
    pj = P.geo_map(S, 71, 27.5, 58, places=[(78, 23, 'INDIA', 24), (66, 33.5, 'AFGHANISTAN', 20), (64, 21, 'Arabian Sea', 20), (67, 30.2, 'PAKISTAN', 20)])
    c = S.new(0.6, at=2, fade=5)
    P.blob(c, [pj(*p) for p in [(66, 36), (72, 35), (77, 31), (77.5, 28), (73, 21.5), (69, 21), (64, 24.5), (62, 27), (64, 31)]], (190, 140, 80), 0.25, edge=(210, 160, 96))
    c = S.new(0.8, at='There were five great cities', fade=3)
    for lo, la, nm in [(68.14, 27.33, 'Mohenjo-daro'), (72.87, 30.63, 'Harappa'), (71.15, 28.5, 'Ganeriwala'), (70.21, 23.89, 'Dholavira'), (76.11, 29.29, 'Rakhigarhi')]:
        P.marker(S, c, *pj(lo, la), nm, size=22)
    P.label(S, 'the Indus Valley, or Harappan, civilization', 'the Indus Valley civilization, or the Harappan', sub='c. 2600 – 1900 BCE at its height')
    P.label(S, 'more than a thousand settlements', 'More than a thousand of its settlements have been reported', sub='fewer than a hundred excavated', hold=9)


@scene(5, 'Walk into Mohenjo-daro in your mind', cam='in')
def mohenjo_street(S):
    P.night(S, 'amber', yh=520, stars=40, sun=(960, 520), clouds=0.25)
    c = S.new(0.7); vx, vy = 960, 520
    for side in (-1, 1):
        for i in range(8):
            u0, u1 = i / 8.0, (i + 0.86) / 8.0; x0 = vx + side * (90 + 1000 * u0 ** 1.6); x1 = vx + side * (90 + 1000 * u1 ** 1.6)
            h0, h1 = 50 + 460 * u0 ** 1.6, 50 + 460 * u1 ** 1.6; b0, b1 = vy + 24 + 480 * u0 ** 1.6, vy + 24 + 480 * u1 ** 1.6
            P.stone(c, [(x0, b0 - h0), (x1, b1 - h1), (x1, b1), (x0, b0)], P.mix(BRICK, (0, 0, 0), 0.15 + 0.12 * (i % 2)), i + (20 if side > 0 else 0), lit=0.2)
            for k in range(1, 6):
                P.line(c, [(x0, b0 - h0 * k / 6), (x1, b1 - h1 * k / 6)], (0, 0, 0), 1, 0.2)
    P.fillp(c, [(vx - 84, vy + 24), (vx + 84, vy + 24), (vx + 1090, 1030), (vx - 1090, 1030)], (60, 46, 34))
    c = S.new(0.72, at='The waste water runs out into covered drains', fade=4)
    P.fillp(c, [(vx + 40, vy + 24), (vx + 60, vy + 24), (vx + 860, 1030), (vx + 660, 1030)], (20, 16, 14))
    for i in range(9):
        u = (i + 1) / 10.0; P.line(c, [(vx + 40 + 620 * u ** 1.6, vy + 24 + 1006 * u ** 1.6 * 0.5 + 0), (vx + 60 + 800 * u ** 1.6, vy + 24 + 1006 * u ** 1.6 * 0.5)], (110, 84, 62), 3, 0.7)
    c = S.new(0.75); c.save(); c.translate(560, 900); c.scale(1, 0.4); c.arc(0, 0, 70, 0, 6.2832); c.restore(); P.col(c, (10, 10, 12)); c.fill()         # a household well
    c.save(); c.translate(560, 900); c.scale(1, 0.4); c.arc(0, 0, 80, 0, 6.2832); c.restore(); P.col(c, BRICK); c.set_line_width(10); c.stroke()
    S.walker([(1000, 1020), (950, 580)], 0.72, h=50, speed=6); S.walker([(900, 600), (860, 1020)], 0.72, h=46, speed=5, load=True)
    S.drift('dust', 0.9, 300, 1000, (220, 180, 120), 0.12, v=(3, -1))
    P.label(S, 'a street grid of baked brick', 'The streets are laid out on a grid', y=200)
    P.label(S, 'wells, bathing rooms, covered drains', 'covered drains that follow the main streets', y=200)
    P.imagined(S)


@scene(5, 'On a raised part of the town stands a large sunken tank of brick', cam='left')
def great_bath(S):
    P.night(S, 'teal', yh=420, stars=200)
    c = S.new(0.55); P.coursed(c, 100, 330, 1720, 170, 15, BRICK, 5)
    for i in range(9):
        P.col(c, (6, 8, 10)); c.rectangle(200 + i * 190, 380, 60, 120); c.fill()
    c = S.new(0.7); P.fillp(c, [(260, 560), (1660, 560), (1900, 900), (20, 900)], (70, 54, 42))
    P.fillp(c, [(460, 610), (1460, 610), (1600, 840), (320, 840)], (20, 50, 62))
    P.shimmer(S, 0.7, [(460, 612), (1460, 612), (1600, 840), (320, 840)], (120, 170, 180), n=70, seed=4)
    for i in range(6):
        P.line(c, [(880 + i * 6, 560 + i * 9), (1040 - i * 6, 560 + i * 9)], (130, 100, 76), 3, 0.7)
    P.lamp(S, 380, 520, 0.7, r=130, strength=0.35); P.lamp(S, 1540, 520, 0.7, r=130, strength=0.35)
    c = S.new(0.9); P.ground(c, 920, (30, 24, 20), (8, 7, 6))
    P.label(S, 'the Great Bath', 'known as the Great Bath', sub='probably for ritual washing: no one can be sure', y=1000)


@scene(5, 'In the markets, the traders use small cubes of stone as weights', cam='right')
def weights_seals(S):
    P.panel(S, top=(12, 10, 8), bot=(30, 22, 16), glow=(960, 560, 900, (120, 80, 40)))
    c = S.new(0.6)
    for i, s in enumerate([22, 34, 48, 68, 96, 136]):
        x = 240 + sum([22, 34, 48, 68, 96, 136][:i]) + i * 40; P.block(c, x, 600 - s, s, s, (120, 104, 84), i, j=0.0); P.fillp(c, [(x, 600 - s), (x + s * 0.3, 600 - s * 1.3), (x + s * 1.3, 600 - s * 1.3), (x + s, 600 - s)], (150, 132, 108))
    P.note(c, 'stone weights in a regular series', 560, 660, 26, align='c')
    c = S.new(0.6, at='And there is a script', fade=3)
    for i in range(3):
        x = 1160 + i * 220; P.block(c, x, 380, 180, 180, (176, 168, 150), 10 + i, j=0.02, tex=False); P.glyphs(c, x + 18, 400, 5, 1, 26, 60 + i, (50, 44, 36), 0.8)
        P.col(c, (60, 52, 44), 0.6); c.set_line_width(3); c.rectangle(x + 40, 460, 100, 70); c.stroke()
    P.note(c, 'seals: about five signs each, never deciphered', 1470, 620, 26, align='c')
    P.lamp(S, 300, 260, 0.6, r=380, strength=0.4)
    P.label(S, 'a basic unit of about an ounce', 'the basic unit weighs about an ounce', y=950)
    P.label(S, '400 to 600 signs; longest text, 34', 'There are some four to six hundred different signs', sub='not even agreed to be true writing', y=950, hold=10)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'marks are invented, not copied from real seals', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(5, "Now, remember Childe's list", cam='in')
def no_kings(S):
    P.night(S, 'violet', yh=620, stars=300, moonpos=(1500, 200), r=24)
    c = S.new(0.6); P.ground(c, 640, (26, 22, 26), (10, 9, 10))
    r = random.Random(7)
    for row in range(4):
        c = S.new(0.62 + row * 0.07)
        for i in range(16):
            x = -300 + i * 170 + (row % 2) * 70; h = r.uniform(70, 120); P.coursed(c, x, 640 + row * 80 - h, 150, h, 10, P.mix(BRICK, (20, 16, 30), 0.3), row * 20 + i, var=0.2)
    for i in range(7):
        P.lamp(S, 200 + i * 260, 700 + (i % 3) * 70, 0.75, r=70, strength=0.3)
    P.fore(S, 1030, 8, (7, 6, 8))
    P.label(S, 'no certain palace, no certain temple', 'no building that can be shown for certain to be a palace or a temple', sub='who set the rules is an open question')
    P.label(S, 'Meluhha', 'a distant land called Meluhha', sub='probably the Indus region, in Sumerian texts', hold=8)


@scene(5, 'And then, slowly, they emptied', cam='right')
def indus_empties(S):
    c2, f = P.vista(S, 'amber', yh=600, seed=541, far=(70, 54, 44), mid=(56, 44, 34), stars=30, sun=(300, 600), amp=20)
    c = S.new(0.7); P.ground(c, 700, (76, 60, 44), (26, 20, 15))
    P.fillp(c, [(P.X0, 760), (P.X1, 740), (P.X1, 800), (P.X0, 830)], (50, 40, 30))                          # a dry river bed
    for i in range(5):
        P.coursed(c, 1100 + i * 150, 640 + (i % 2) * 14, 120, 60 - (i % 2) * 14, 9, BRICK, i, var=0.3)
    for j in range(7):
        S.walker([(700, 900), (2300, 880)], 0.85, h=30, speed=5, start=j * 0.06, load=j % 2 == 0)
    S.drift('sand', 0.9, 650, 1000, (220, 180, 120), 0.2, v=(16, 0))
    P.fore(S, 1020, 9, (12, 10, 8))
    P.label(S, 'a drier climate, weaker monsoon', 'the summer monsoon rains weakened', sub='from about 1900 BCE')
    P.label(S, 'the people moved, largely eastward', 'They moved, largely eastward, into smaller villages', hold=9)
    P.imagined(S)
