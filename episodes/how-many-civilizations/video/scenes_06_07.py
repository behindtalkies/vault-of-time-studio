# Chapter 6: China.  Chapter 7: The Americas: Caral and the Olmec.
import math, random
INK = (8, 12, 16)
JADE = (96, 132, 104)
BRONZE = (54, 78, 66)
EARTH = (96, 82, 60)
WARM = (196, 150, 92)
BASALT = (70, 74, 74)


@scene(6, None, cam='in')
def map6(S):
    P.chapter_map(S, 113, 33.5, 70, (119.99, 30.38), 'Liangzhu', 'Chapter Six', 'China', 'The Yangtze delta and the Yellow River valley',
                  'c. 3300 – 1046 BCE', -3300, -1046, extra=[(112.69, 34.69, 'Erlitou'), (114.3, 36.1, 'Anyang')], places=[(108, 38.5, 'Yellow River', 20), (111, 29.6, 'Yangtze', 20), (124, 33, 'Yellow Sea', 18)])


@scene(6, 'Chinese tradition says that the first dynasty was called the Xia', cam='right')
def xia_legend(S):
    c2, f = P.vista(S, 'violet', yh=600, seed=601, far=(40, 40, 60), mid=(28, 30, 40), stars=260, amp=130, jag=0.5, mist=(110, 110, 140), moonpos=(400, 180))
    c = S.new(0.8); P.water(S, c, 760, 900, (22, 30, 44), (8, 12, 18), depth=0.8, seed=6); P.boat(c, 1200, 830, 160, sail=False)
    c = S.new(0.92); P.ground(c, 900, (10, 12, 14), (4, 5, 6)); P.woods(c, P.X0, P.X1, lambda x: 905, 16, 60, 150, 'pine', seed=4)
    S.drift('mist', 0.85, 560, 800, (130, 130, 160), 0.22, v=(7, 0))
    P.label(S, 'the Xia: a dynasty known only from later texts', 'no writing survives from the time of the Xia itself', sub='so we have to ask the ground')
    P.imagined(S)


@scene(6, 'Farming in China has two separate roots', cam='up')
def two_roots(S):
    pj = P.geo_map(S, 113, 33, 80, places=[(124, 33.5, 'Yellow Sea', 18), (105, 26, 'CHINA', 26)])
    c = S.new(0.7, at='In the north, along the Yellow River', fade=3); x, y = pj(112, 36.6); P.cereal(c, x - 90, x + 90, y, 26, 30, 50, seed=3); P.note(c, 'millet, by about 7000 BCE', x, y + 40, 26, align='c')
    c = S.new(0.7, at='In the south, along the Yangtze', fade=3); x, y = pj(114, 28.6); P.reeds(c, x - 90, x + 90, y, 26, 44, (60, 90, 60), seed=4); P.note(c, 'rice, at least as early', x, y + 40, 26, align='c')
    P.label(S, 'not carried in from the Fertile Crescent', 'These were not ideas carried in from the Fertile Crescent', sub='different crops, a separate invention', hold=9)


@scene(6, 'At its center was a city', cam='in')
def liangzhu_city(S):
    c2, f = P.vista(S, 'teal', yh=420, seed=611, stars=180, amp=90, far=(26, 44, 48), mid=(20, 34, 34), clouds=0.3)
    c = S.new(0.6); P.ground(c, 470, (24, 40, 34), (10, 18, 15))
    for i in range(5):                                               # dams between the hills, north of the city
        P.fillp(c, [(360 + i * 280, 470), (420 + i * 280, 446), (560 + i * 280, 446), (620 + i * 280, 470)], (70, 62, 44))
    c = S.new(0.7)
    pts = P.ering(960, 760, 760, 200, 60); P.poly(c, pts); P.col(c, (30, 60, 66)); c.set_line_width(46); c.stroke()            # moat
    P.poly(c, pts); P.col(c, (92, 80, 56)); c.set_line_width(24); c.stroke()                                                   # clay wall
    P.shimmer(S, 0.7, [(200, 560), (1720, 560), (1720, 600), (200, 600)], (120, 170, 170), n=30, seed=3, amax=0.3)
    P.fillp(c, [(720, 700), (1200, 700), (1260, 800), (660, 800)], (104, 90, 62))                                              # palace platform
    for i in range(5):
        P.hut(c, 780 + i * 90, 742, 70, 60, (70, 54, 40), door=False)
    r = random.Random(3)
    for i in range(34):
        a = r.uniform(0, 6.28); d = r.uniform(0.35, 0.82); x, y = 960 + 760 * d * math.cos(a), 760 + 200 * d * math.sin(a)
        if not (640 < x < 1280 and 680 < y < 820):
            P.hut(c, x, y, 40, 36, (60, 48, 36), door=False)
    for i in range(6):
        a = 6.2832 * i / 6 + 0.3; P.fillp(c, [(960 + 760 * math.cos(a) - 16, 760 + 200 * math.sin(a) - 12), (960 + 760 * math.cos(a) + 16, 760 + 200 * math.sin(a) - 12), (960 + 760 * math.cos(a) + 16, 760 + 200 * math.sin(a) + 12), (960 + 760 * math.cos(a) - 16, 760 + 200 * math.sin(a) + 12)], (10, 10, 10))
    P.lamp(S, 960, 730, 0.7, r=160, strength=0.3)
    P.fore(S, 1050, 6, (6, 10, 9))
    P.label(S, 'Liangzhu: clay walls, six gates, 720 acres', 'they enclosed about seven hundred and twenty acres', sub='c. 3300 – 2300 BCE')
    P.label(S, 'dams about five miles to the north', 'stood a line of dams', hold=8)
    P.imagined(S, 'layout simplified')


@scene(6, 'This was a society with sharp ranks', cam='left')
def jade(S):
    P.panel(S, top=(6, 10, 10), bot=(14, 24, 22), glow=(960, 520, 900, (50, 110, 90)))
    c = S.new(0.6); P.jade_bi(c, 620, 520, 200, JADE)
    c = S.new(0.65); P.jade_cong(c, 1260, 760, 240, 460, JADE, bands=5)
    S.glow(620, 520, 420, (70, 150, 110), 0.6, strength=0.22, flicker=0.12, rate=0.5); S.glow(1260, 540, 420, (70, 150, 110), 0.6, strength=0.2, flicker=0.12, rate=0.4)
    S.drift('dust', 0.9, 100, 1000, (150, 200, 170), 0.1, v=(3, -1))
    c = S.new(0.6, at='One is a disc, called a bi', fade=2.5); P.note(c, 'bi', 620, 780, 34, align='c')
    c = S.new(0.6, at='The other is a kind of cylinder, called a cong', fade=2.5); P.note(c, 'cong', 1260, 830, 34, align='c')
    P.label(S, 'jade for the elite, pottery for the rest', 'In the graves of the elite there is silk, ivory, lacquer and, above all, jade', y=1000)
    P.label(S, 'the largest cong: nearly eight pounds', 'The largest cong found weighs nearly eight pounds', y=1000, hold=8)


@scene(6, 'Liangzhu flourished until about two thousand three hundred', cam='right')
def liangzhu_flood(S):
    P.night(S, 'deep', yh=560, stars=0, clouds=0.6)
    c = S.new(0.5); P.ridge(c, 540, 60, 621, (16, 26, 28), (8, 12, 13))
    c = S.new(0.7); P.ground(c, 640, (22, 34, 30), (9, 14, 12))
    for i in range(9):
        P.hut(c, 300 + i * 160, 690 + (i % 2) * 30, 110, 96, (44, 38, 30), door=False)
    c = S.new(0.74, at=4, fade=18); P.lgrad(c, 0, 640, 0, 1100, [(0, (30, 56, 60), 0.85), (1, (10, 20, 24), 0.95)]); c.rectangle(P.X0, 660, P.X1 - P.X0, 700); c.fill()
    P.shimmer(S, 0.74, [(P.X0, 662), (P.X1, 662), (P.X1, 900), (P.X0, 900)], (120, 160, 160), n=80, seed=5, at=8, amax=0.3)
    S.drift('dust', 1.0, -260, 1340, (150, 170, 180), 0.5, v=(-8, 60))          # steady rain
    S.drift('mist', 0.8, 400, 700, (100, 120, 124), 0.25, v=(-6, 0))
    P.label(S, 'decades of heavy rain and flooding', 'decades of unusually heavy rain and flooding', sub='a study of 2021')
    P.label(S, '"an early state"', 'they were described as an early state', sub='World Heritage listing, 2019', hold=8)
    P.imagined(S)


@scene(6, 'Now we move north, to the Yellow River, and forward in time', cam='in')
def erlitou(S):
    c2, f = P.vista(S, 'dawn', yh=560, seed=631, far=(56, 54, 60), mid=(48, 44, 36), stars=40, sun=(1580, 580), amp=40)
    c = S.new(0.7); P.ground(c, 620, (66, 56, 40), (22, 18, 13))
    P.fillp(c, [(500, 640), (1420, 640), (1560, 860), (360, 860)], (84, 72, 52))                           # rammed-earth platform
    P.coursed(c, 560, 600, 800, 40, 10, EARTH, 3)
    for i in range(3):
        x = 700 + i * 260; P.fillp(c, [(x - 110, 600), (x + 110, 600), (x + 110, 520), (x - 110, 520)], (70, 50, 38)); P.fillp(c, [(x - 140, 524), (x, 440), (x + 140, 524)], (40, 34, 30))
        for k in range(5):
            P.line(c, [(x - 90 + k * 45, 600), (x - 90 + k * 45, 524)], (30, 22, 16), 5)
    c = S.new(0.78)                                                 # four roads around the palace district, with wheel ruts
    P.fillp(c, [(P.X0, 880), (P.X1, 880), (P.X1, 950), (P.X0, 950)], (52, 44, 32)); P.line(c, [(P.X0, 902), (P.X1, 902)], (30, 24, 18), 3, 0.7); P.line(c, [(P.X0, 930), (P.X1, 930)], (30, 24, 18), 3, 0.7)
    S.walker([(100, 916), (1900, 916)], 0.78, h=34, speed=7, load=True)
    S.drift('dust', 0.9, 500, 1000, (210, 180, 130), 0.12, v=(5, -1))
    P.fore(S, 1030, 7, (10, 9, 7))
    P.label(S, 'Erlitou, c. 1750 – 1500 BCE', 'At a place called Erlitou', sub='about 740 acres; perhaps 24,000 people at its height')
    P.label(S, 'the earliest wagon tracks in China', 'ruts in the ground left by wheeled vehicles', hold=8)
    P.imagined(S, 'reconstruction simplified')


@scene(6, 'And there were foundries', cam='left')
def foundry(S):
    c = S.new(0.3); P.sky(c, (10, 8, 8), (34, 20, 14), yh=1350)
    c = S.new(0.6); P.ground(c, 820, (36, 26, 20), (10, 8, 6))
    P.fillp(c, [(260, 820), (300, 560), (480, 560), (520, 820)], (60, 44, 36)); P.fillp(c, [(330, 600), (450, 600), (440, 700), (340, 700)], (20, 10, 6))     # furnace
    S.glow(390, 650, 380, (230, 120, 40), 0.6, strength=0.6, flicker=0.3, rate=1.2)
    S.drift('mist', 0.6, 200, 560, (120, 80, 60), 0.25, v=(2, -14), scale=160)
    steps = [('cast in molds built up from separate sections', 'a mold in sections'), ('Among them is the earliest known example of a vessel called a ding', 'the earliest known ding')]
    c = S.new(0.65, at=steps[0][0], fade=3)
    for i in range(3):
        P.block(c, 760 + i * 100, 640, 90, 180, (120, 100, 78), i, j=0.03)
    P.step_no(c, 1, 900, 900); P.note(c, steps[0][1], 930, 900, 26)
    c = S.new(0.65, at=steps[1][0], fade=3); P.ding(c, 1440, 820, 300, BRONZE); P.step_no(c, 2, 1320, 900); P.note(c, steps[1][1], 1350, 900, 26)
    c = S.new(0.65); P.figure(c, 600, 822, 120, INK, 'bend'); P.figure(c, 1150, 822, 110, INK)
    P.label(S, 'bronze on a large scale', 'the earliest culture in China to produce bronze on a large scale', sub='ritual vessels, under the control of the elite', y=200)
    P.imagined(S)


@scene(6, 'Was Erlitou the capital of the Xia?', cam='in')
def xia_question(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.text(c, 'Erlitou = the Xia?', 960, 240, 46, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='Many Chinese archaeologists think so', fade=3); P.text(c, 'many Chinese archaeologists: yes', 960, 400, 32, (170, 190, 170), 0.9, align='c')
    c = S.new(0.6, at='Many scholars elsewhere think the claim is premature', fade=3); P.text(c, 'many scholars elsewhere: premature', 960, 480, 32, (190, 176, 150), 0.9, align='c')
    c = S.new(0.6, at='A few marks scratched on pottery have been found', fade=3); P.glyphs(c, 800, 600, 8, 1, 36, 5, (170, 160, 140), 0.7, 'cut'); P.note(c, 'pottery marks: no proven link to later characters', 960, 720, 24, align='c')
    P.label(S, 'a city cannot tell us its own name', 'a city cannot tell us its own name', y=950)


@scene(6, 'In eighteen ninety-nine, scholars in China noticed something odd', cam='right')
def dragon_bones(S):
    c = S.new(0.3); P.sky(c, (12, 10, 8), (36, 26, 18), yh=1350)
    c = S.new(0.55)
    for j in range(3):                                              # pharmacy drawers
        for i in range(9):
            P.block(c, 150 + i * 185, 170 + j * 150, 170, 136, (70, 48, 34), j * 9 + i, j=0.0, tex=False); P.col(c, (150, 120, 70)); c.arc(235 + i * 185, 238 + j * 150, 7, 0, 6.2832); c.fill()
    c = S.new(0.65); P.fillp(c, [(P.X0, 700), (P.X1, 700), (P.X1, P.Y1), (P.X0, P.Y1)], (50, 34, 24))
    P.oracle_bone(c, 700, 860, 260, 230, 'scapula', seed=3); P.oracle_bone(c, 1080, 880, 210, 260, 'shell', seed=4); P.jar(c, 1420, 900, 150, (90, 80, 70))
    P.lamp(S, 400, 520, 0.6, r=420, strength=0.45)
    S.drift('dust', 0.9, 100, 1000, (210, 180, 130), 0.08, v=(3, -1))
    P.label(S, '"dragon bones", 1899', 'old bones, known as dragon bones', sub='traced to Anyang; excavations from 1928', y=640)
    P.imagined(S, y=60)


@scene(6, 'The bones were the shoulder blades of oxen and the shells of turtles', cam='in')
def oracle(S):
    P.panel(S, top=(10, 10, 10), bot=(26, 22, 18), glow=(960, 520, 900, (110, 90, 60)))
    c = S.new(0.6); P.oracle_bone(c, 640, 540, 560, 600, 'scapula', seed=8, marks=False)
    c = S.new(0.6); P.oracle_bone(c, 1340, 560, 420, 520, 'shell', seed=9, marks=False)
    c = S.new(0.62, at='A question was inscribed on the bone, and so was the answer', fade=5)
    P.glyphs(c, 500, 560, 7, 5, 32, 21, (30, 22, 14), 0.75, 'cut'); P.glyphs(c, 1220, 420, 5, 6, 32, 22, (30, 22, 14), 0.75, 'cut')
    S.drift('dust', 0.9, 100, 1000, (200, 180, 140), 0.08, v=(3, -1))
    P.label(S, 'questions put to the unseen world', 'The Shang court had used them for divination', sub='politics, the economy, religion, medicine', y=1000)
    P.label(S, 'the oldest Chinese writing known', 'They are the oldest Chinese writing known', sub='from about 1250 BCE; over 100,000 pieces found', y=1000, hold=9)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'marks are invented, not real characters', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(6, 'In nineteen seventy-six, at Anyang, archaeologists opened a tomb', cam='down')
def fu_hao(S):
    P.night(S, 'night', yh=300, stars=260)
    c = S.new(0.6); P.strata(c, P.X0, 300, P.X1 - P.X0, 1050, [(0.12, (40, 44, 30)), (0.3, (74, 62, 46)), (0.58, (56, 48, 38))], seed=3)
    P.fillp(c, [(620, 300), (1300, 300), (1240, 980), (680, 980)], (14, 12, 10))                             # the tomb shaft
    c = S.new(0.66)
    for i, x in enumerate([740, 840, 950, 1070, 1170]):
        P.ding(c, x, 976, 90 + (i % 2) * 40, BRONZE, legs=3)
    for i in range(4):
        P.jade_bi(c, 780 + i * 130, 800, 22, JADE)
    S.glow(960, 880, 420, (120, 170, 140), 0.66, strength=0.25, flicker=0.15, rate=0.5)
    S.drift('dust', 0.7, 300, 980, (170, 180, 160), 0.12, v=(1, 3))
    P.label(S, 'the tomb of Fu Hao', 'It belonged to a woman named Fu Hao', sub="a king's consort, and a general", y=200)
    P.label(S, 'more than 200 bronze ritual vessels', 'more than two hundred bronze ritual vessels', y=200)


@scene(6, 'The Shang fell around ten forty-six before the common era', cam='left')
def china_continues(S):
    P.panel(S, glow=(960, 560, 1000, (110, 90, 60)))
    c = S.new(0.6); x0, x1, y = 240, 1700, 620; fx = lambda yr: x0 + (yr + 3500) / 3500.0 * (x1 - x0)
    P.line(c, [(x0, y), (x1, y)], (130, 142, 136), 2, 0.7)
    for yr in range(-3500, 1, 500):
        P.line(c, [(fx(yr), y - 8), (fx(yr), y + 8)], (130, 142, 136), 1.4, 0.7); P.text(c, ('%d BCE' % -yr) if yr else 'year 1', fx(yr), y + 40, 20, (130, 142, 136), 0.7, align='c')
    for i, (a, b, nm, cc) in enumerate([(-3300, -2300, 'Liangzhu', JADE), (-1750, -1500, 'Erlitou', (150, 130, 90)), (-1600, -1046, 'Shang', (120, 150, 130)), (-1046, -256, 'Zhou', (150, 140, 160))]):
        c = S.new(0.6, at=1.5 + i * 2.5, fade=2.5); P.line(c, [(fx(a), y - 40 - (i % 2) * 70), (fx(b), y - 40 - (i % 2) * 70)], cc, 18, 0.9); P.text(c, nm, (fx(a) + fx(b)) / 2, y - 66 - (i % 2) * 70, 28, P.TEXT, 0.9, italic=True, align='c')
    P.label(S, 'dynasties changed; the civilization continued', 'Dynasties changed, and the civilization continued', y=900)


# ---------------------------------------------------------------- Chapter 7
@scene(7, None, cam='in')
def map7(S):
    P.chapter_map(S, -86, 4, 26, (-77.52, -10.89), 'Caral', 'Chapter Seven', 'The Americas: Caral and the Olmec', 'The coast of Peru, and the Gulf coast of Mexico',
                  'c. 3500 – 400 BCE', -3500, -400, extra=[(-94.76, 17.75, 'San Lorenzo')], places=[(-100, 6, 'Pacific Ocean', 22), (-62, -8, 'SOUTH AMERICA', 22), (-80, 22, 'Caribbean', 18)])


@scene(7, 'You would need an experiment', cam='right')
def experiment(S):
    pj = P.geo_map(S, -30, 15, 8.2, places=[(-35, 30, 'Atlantic Ocean', 22), (-130, 20, 'Pacific Ocean', 22)])
    c = S.new(0.6, at='cut them off completely', fade=4)
    P.line(c, [pj(-32, 80), pj(-34, 40), pj(-28, 0), pj(-20, -50)], (150, 170, 180), 3, 0.5, dash=[14, 12])
    P.line(c, [pj(-170, 80), pj(-160, 30), pj(-130, -50)], (150, 170, 180), 3, 0.5, dash=[14, 12])
    c = S.new(0.8, at='They built civilization. In fact they built it twice', fade=3)
    P.marker(S, c, *pj(-77.5, -10.9), 'Peru'); P.marker(S, c, *pj(-94.5, 18), 'Mexico')
    P.label(S, 'no known influence from the Old World', 'with no known influence from the civilizations of Asia, Africa or Europe', sub='the experiment nobody planned')
    P.label(S, 'they built it twice', 'In fact they built it twice', hold=8)


@scene(7, 'About a hundred miles north of modern Lima', cam='left')
def supe_valley(S):
    c2, f = P.vista(S, 'dusk', yh=520, seed=701, far=(60, 50, 56), mid=(70, 56, 44), stars=60, amp=150, jag=0.4, clouds=0.3, midamp=40)
    c = S.new(0.7); P.ground(c, 640, (84, 68, 50), (30, 24, 18))
    P.blob(c, [(P.X0, 760), (400, 720), (900, 760), (1400, 720), (P.X1, 770), (P.X1, 840), (1400, 800), (900, 840), (400, 800), (P.X0, 840)], (30, 56, 40), 0.95)   # green valley floor
    P.line(c, [(P.X0, 790), (400, 760), (900, 800), (1400, 760), (P.X1, 800)], (60, 110, 130), 6, 0.8)
    for i, x in enumerate([500, 820, 1180, 1500]):
        P.ziggurat(c, x, 730, 180 - (i % 2) * 40, 70 - (i % 2) * 14, (100, 84, 62), tiers=3, shrine=False, stair=True)
    S.drift('sand', 0.9, 600, 1000, (210, 170, 120), 0.14, v=(12, 0))
    P.fore(S, 1020, 4, (12, 10, 8))
    P.label(S, 'Caral-Supe, or Norte Chico', 'the Caral-Supe civilization, or the Norte Chico', sub='building from c. 3500 BCE; as many as thirty centers')
    P.imagined(S, 'layout simplified')


@scene(7, 'Its best-known city, Caral, lies in the Supe valley', cam='in')
def caral(S):
    c2, f = P.vista(S, 'amber', yh=560, seed=711, far=(74, 58, 46), mid=(64, 52, 40), stars=30, sun=(360, 560), amp=120, jag=0.4, midamp=30)
    c = S.new(0.7); P.ground(c, 660, (92, 74, 52), (30, 24, 17))
    P.ziggurat(c, 1180, 760, 760, 300, (112, 94, 68), tiers=5, shrine=False, seed=3, taper=0.6)
    P.ziggurat(c, 420, 700, 360, 120, (100, 84, 62), tiers=3, shrine=False)
    c = S.new(0.82); c.save(); c.translate(1100, 900); c.scale(1, 0.3); c.arc(0, 0, 260, 0, 6.2832); c.restore(); P.col(c, (40, 32, 24)); c.fill()
    c.save(); c.translate(1100, 900); c.scale(1, 0.3); c.arc(0, 0, 276, 0, 6.2832); c.restore(); P.col(c, (130, 110, 82), 0.8); c.set_line_width(8); c.stroke()
    P.crowd(c, [(1000, 900), (1060, 912), (1130, 906), (1190, 896)], 32, INK); P.campfire(S, c, 1100, 900, 0.82, s=8, r=160)
    P.arrow(c, 1640, 760, 1640, 470, (150, 160, 150), 2, 0.5); P.note(c, '60 feet', 1660, 620, 24)
    S.drift('sand', 0.9, 650, 1000, (220, 180, 120), 0.12, v=(10, 0))
    P.fore(S, 1040, 5, (12, 10, 8))
    P.label(S, 'six platform mounds, two sunken plazas', 'There are six great platform mounds and two sunken circular plazas', sub='the central zone covers about 160 acres')
    P.label(S, 'lived in from about 2600 BCE', 'People had been living at Caral from about two thousand six hundred', sub='dated by Ruth Shady and colleagues, 2001', hold=9)
    P.imagined(S, 'reconstruction simplified')


@scene(7, 'What makes Caral so important for our count is not only its age', cam='up')
def caral_without(S):
    P.panel(S, glow=(960, 540, 900, (110, 90, 60)))
    c = S.new(0.6); P.text(c, 'Caral: a civilization without…', 960, 190, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, s) in enumerate([('These people had no pottery', 'pottery'), ('They had almost no visual art that survives', 'visual art that survives'), ('They had no writing', 'writing')]):
        c = S.new(0.6, at=ph, fade=2.5); P.tick(c, 640, 320 + i * 120 - 10, 22, False); P.text(c, s, 700, 320 + i * 120, 36, P.TEXT, 0.9)


@scene(7, 'But at Caral, excavators have reported finding a quipu', cam='right')
def quipu_scene(S):
    P.panel(S, top=(12, 10, 8), bot=(30, 22, 16), glow=(960, 420, 900, (120, 80, 40)))
    c = S.new(0.6); P.quipu(c, 420, 260, 1080, 600, n=30, seed=4)
    S.set(xform=lambda t: (0, 0, 0.5 * math.sin(t * 0.4), 960, 260))
    S.drift('dust', 0.9, 100, 1000, (210, 180, 130), 0.08, v=(3, -1))
    P.label(S, 'a quipu: records kept in knots', 'a bundle of knotted cords', sub='reported at Caral, but not yet formally published', y=1000)


@scene(7, 'They had music', cam='left')
def flutes(S):
    P.night(S, 'deep', yh=620, stars=520, moonpos=(1460, 180), r=24)
    c = S.new(0.6); P.ridge(c, 620, 90, 721, (18, 20, 26), (8, 9, 11), jag=0.4)
    c = S.new(0.75); P.ground(c, 760, (26, 22, 18), (8, 7, 6)); P.ziggurat(c, 1400, 770, 520, 180, (44, 38, 30), tiers=4, shrine=False)
    c = S.new(0.85); P.campfire(S, c, 700, 880, 0.85, s=12, r=260, strength=0.5)
    for i, x in enumerate([560, 620, 790, 850, 910]):
        P.figure(c, x, 892, 60, INK, flip=x < 700); P.line(c, [(x + (12 if x > 700 else -12), 845), (x + (40 if x > 700 else -40), 852)], (170, 160, 130), 3)
    P.fore(S, 1030, 6, (6, 6, 6))
    P.label(S, 'thirty-two flutes of pelican bone', 'Thirty-two flutes have been found at Caral', y=200)
    P.label(S, 'no fortifications, no clear sign of war', 'And they seem to have had no war', sub='thirty centers, apparently without walls', y=200, hold=9)
    P.imagined(S)


@scene(7, 'What held it together? One part of the answer is cotton', cam='in')
def cotton_and_fish(S):
    P.night(S, 'teal', yh=520, stars=120, clouds=0.3)
    c = S.new(0.6); P.water(S, c, 520, 760, (20, 46, 56), (8, 20, 26), depth=0.6, seed=7)
    c = S.new(0.66); P.boat(c, 700, 640, 240, sail=False); P.figure(c, 660, 626, 46, INK); P.figure(c, 740, 626, 46, INK, 'bend')
    P.col(c, (150, 140, 110), 0.5); c.set_line_width(1.2)
    for i in range(12):
        c.move_to(760 + i * 14, 640); c.line_to(820 + i * 22, 740); c.stroke()
    for j in range(5):
        c.move_to(766, 650 + j * 20); c.line_to(1090, 660 + j * 20); c.stroke()
    S.set(xform=lambda t: (0, 3 * math.sin(t * 0.7), 0, 0, 0))
    c = S.new(0.85); P.ground(c, 780, (50, 44, 30), (14, 12, 9))
    r = random.Random(4)
    for i in range(120):                                            # cotton plants with pale bolls
        x = r.uniform(P.X0, P.X1); y = r.uniform(800, 960); P.line(c, [(x, y), (x + r.uniform(-4, 4), y - 30)], (30, 40, 26), 2)
        P.col(c, (190, 190, 176), 0.8); c.arc(x, y - 32, 5, 0, 6.2832); c.fill()
    P.fore(S, 1040, 7, (8, 8, 6))
    P.label(S, 'cotton inland, nets and fish on the coast', 'which was made into cloth and into fishing nets', sub='anchovies and sardines')
    P.label(S, 'most food came from plants', 'most of what people ate came from plants', sub='a study of 2022', hold=8)
    P.imagined(S)


@scene(7, 'Caral faded from about eighteen hundred before the common era', cam='right')
def caral_fades(S):
    c2, f = P.vista(S, 'violet', yh=560, seed=731, far=(44, 40, 56), mid=(40, 34, 40), stars=200, amp=120, jag=0.4, midamp=30)
    c = S.new(0.7); P.ground(c, 660, (50, 42, 44), (16, 13, 14)); P.ziggurat(c, 600, 740, 620, 220, (70, 60, 56), tiers=4, shrine=False)
    for j in range(6):
        S.walker([(900, 900), (2300, 860)], 0.85, h=30, speed=5, start=j * 0.05, load=j % 2 == 1)
    S.drift('sand', 0.9, 650, 1000, (170, 150, 150), 0.16, v=(12, 0))
    P.fore(S, 1030, 8, (9, 8, 9))
    P.label(S, 'a long drought; the people moved away', 'links the abandonment of the city to a long drought', sub='recent work led by Ruth Shady')
    P.label(S, 'monuments and cities, without pottery, writing or war', 'So here is a civilization with monuments, cities and organized labor', hold=10)
    P.imagined(S)


@scene(7, 'The second American beginning lay far to the north', cam='up')
def gulf_coast(S):
    c2, f = P.vista(S, 'teal', yh=560, seed=741, far=(20, 44, 40), mid=(14, 30, 26), stars=140, amp=40, clouds=0.35, mist=(90, 130, 120))
    c = S.new(0.72); P.water(S, c, 700, 840, (16, 40, 40), (6, 16, 16), depth=0.72, seed=8); P.mound(c, 1100, 700, 1100, 130, (24, 40, 30))
    for i in range(6):
        P.hut(c, 820 + i * 100, 574, 70, 60, (50, 44, 30))
    c = S.new(0.86); P.ground(c, 850, (10, 20, 14), (4, 8, 6)); P.cereal(c, P.X0, P.X1, 880, 700, 60, 130, rgb=(20, 40, 22), ear=(90, 96, 40), seed=5)
    for i in range(7):
        P.palm(c, -200 + i * 420, 860, 240 + (i % 3) * 50, seed=10 + i)
    P.fore(S, 1040, 9, (4, 8, 6))
    P.label(S, 'San Lorenzo, c. 1400 BCE', 'at a place now called San Lorenzo', sub='the people we call the Olmec')
    P.label(S, '"Olmec": a later Aztec word, borrowed by mistake', 'Archaeologists borrowed the name by mistake', hold=9)
    P.imagined(S)


@scene(7, 'They are best known for their colossal heads', cam='in')
def heads(S):
    P.night(S, 'night', yh=640, stars=420, moonpos=(380, 190), r=26)
    c = S.new(0.5); P.ridge(c, 640, 30, 751, (14, 26, 24), (6, 10, 10))
    c = S.new(0.68); P.ground(c, 720, (18, 28, 24), (7, 10, 9)); P.colossal_head(c, 1480, 760, 260, P.mix(BASALT, (0, 0, 0), 0.25), 4)
    c = S.new(0.8); P.ground(c, 860, (14, 22, 18), (5, 7, 6)); P.colossal_head(c, 840, 900, 560, BASALT, 3)
    P.figure(c, 1240, 902, 96, INK)
    S.set(light=(0.06, 16))
    S.drift('mist', 0.85, 700, 950, (100, 130, 120), 0.16, v=(5, 0))
    P.fore(S, 1040, 10, (5, 8, 7), grass_rgb=(12, 22, 16))
    P.label(S, 'seventeen colossal heads', 'Seventeen have been found', sub='each a single block of volcanic stone', y=200)
    P.label(S, 'five to eleven feet tall, up to 55 tons', 'The heaviest are estimated at twenty-five to fifty-five tons', y=200)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'heads stylised, not portraits of the originals', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(7, 'The stone came from mountains dozens of miles away', cam='left')
def moving_head(S):
    c2, f = P.vista(S, 'dawn', yh=560, seed=761, far=(44, 60, 60), mid=(30, 44, 36), stars=40, sun=(1600, 580), amp=150, jag=0.3, midamp=30)
    c = S.new(0.8); P.ground(c, 800, (30, 40, 28), (10, 13, 9))
    for i in range(9):
        P.roller(c, 760 + i * 60, 794, 10)
    P.fillp(c, [(730, 760), (1290, 760), (1290, 782), (730, 782)], (50, 38, 26)); P.boulder(c, 1010, 660, 300, 220, BASALT, 5)
    for i in range(12):
        P.figure(c, 240 + i * 40, 806, 44, INK, 'pull')
    P.rope(c, [(250, 772), (730, 770)], w=2)
    for i in range(4):
        P.figure(c, 1320 + i * 38, 806, 44, INK, 'push', flip=True)
    S.set(xform=lambda t: (-1.0 * t, 0, 0, 0, 0))
    S.drift('mist', 0.9, 640, 900, (150, 170, 150), 0.14, v=(5, 0))
    P.fore(S, 1030, 11, (6, 9, 6), grass_rgb=(14, 26, 16))
    P.label(S, '1,500 people for three or four months', 'fifteen hundred people three or four months', sub='one estimate, for a single head')
    P.imagined(S)


@scene(7, 'Around nine hundred before the common era San Lorenzo was largely abandoned', cam='in')
def la_venta(S):
    P.night(S, 'amber', yh=620, stars=40, sun=(1500, 620), clouds=0.3)
    c = S.new(0.5); P.ridge(c, 620, 20, 771, (30, 44, 34), (12, 18, 14))
    c = S.new(0.68); P.ground(c, 700, (40, 50, 34), (12, 16, 11)); P.mound(c, 900, 760, 820, 420, (60, 66, 44), top=0.14)
    for i in range(14):
        P.line(c, [(900 + (i - 7) * 8, 345), (900 + (i - 7) * 56, 760)], (0, 0, 0), 1.5, 0.18)
    c = S.new(0.8); P.ground(c, 800, (26, 36, 24), (8, 11, 8))
    for i in range(18):
        P.block(c, 420 + i * 56, 800, 50, 26, (70, 110, 90), i, j=0.04)
    P.figure(c, 1420, 812, 44, INK); P.figure(c, 1460, 812, 40, INK)
    for i in range(5):
        P.palm(c, 100 + i * 80, 806, 200 + (i % 2) * 60, seed=i)
    P.fore(S, 1030, 12, (5, 8, 5), grass_rgb=(14, 26, 16))
    P.label(S, 'La Venta: a pyramid 110 feet high', 'a great pyramid still stands a hundred and ten feet high', sub='about a thousand tons of buried serpentine blocks')
    P.imagined(S, 'reconstruction simplified')


@scene(7, 'Did the Olmec write? Possibly', cam='right')
def cascajal(S):
    P.panel(S, top=(10, 12, 10), bot=(22, 26, 20), glow=(960, 520, 900, (80, 110, 80)))
    c = S.new(0.6); P.block(c, 560, 220, 800, 620, (96, 110, 96), 6, j=0.02)
    P.glyphs(c, 640, 290, 10, 6, 56, 77, (30, 40, 32), 0.75, 'sign')
    S.drift('dust', 0.9, 100, 1000, (170, 200, 170), 0.08, v=(3, -1))
    c = S.new(0.6, at='The Olmec are also sometimes credited', fade=3); P.note(c, 'the calendar and zero: uncertain', 960, 920, 28, align='c')
    P.label(S, 'the Cascajal Block: 62 signs', 'carries sixty-two signs', sub='c. 1100 – 900 BCE; the earliest American writing, or not', y=1010)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'signs are invented, not copied from the block', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(7, 'For many years the Olmec were called the mother culture of Mesoamerica', cam='up')
def six_times(S):
    pj = P.geo_map(S, 10, 18, 7.6, places=[(-30, 35, 'Atlantic Ocean', 20), (80, -10, 'Indian Ocean', 20)])
    c = S.new(0.8, at='But the larger point stands', fade=4)
    for lo, la, nm in [(45.6, 31.3, None), (31.2, 27, None), (69, 27.5, None), (113, 34.5, None), (-77.5, -10.9, None), (-94.5, 18, None)]:
        P.marker(S, c, *pj(lo, la), nm)
    c = S.new(0, at='So civilization began at least six times', fade=3, screen=True); P.text(c, 'at least six beginnings', 960, 930, 46, P.TEXT, 0.9, italic=True, align='c')
    P.label(S, '"mother culture": a picture since softened', 'That picture has been softened', sub='the heartland emptied c. 400 – 350 BCE; cause unknown', y=180)
