# Chapter 2: Gobekli Tepe and Jericho.  Chapter 3: The town with no streets.
import math, random
INK = (8, 12, 16)
LIME = (96, 96, 88)
MUD = (110, 92, 68)
WARM = (196, 150, 92)


@scene(2, None, cam='in')
def map2(S):
    P.chapter_map(S, 37.5, 34.5, 95, (38.92, 37.22), 'Göbekli Tepe', 'Chapter Two', 'Before the line', 'Göbekli Tepe, Turkey, and Jericho, in the Jordan valley',
                  'c. 9500 – 8000 BCE', -9500, -8000, extra=[(35.44, 31.87, 'Jericho')], places=[(33, 39.5, 'ANATOLIA', 22), (31, 34, 'Mediterranean Sea', 20), (43, 33, 'Mesopotamia', 20)])


@scene(2, 'In the south-east of Turkey, on a rounded limestone hill', cam='right')
def hill(S):
    c2, f = P.vista(S, 'night', yh=640, seed=201, moonpos=(380, 180), stars=460, mist=(90, 110, 120))
    c = S.new(0.75); P.mound(c, 1000, 860, 1900, 260, (24, 30, 30))
    P.woods(c, 100, 500, lambda x: 800, 9, 30, 60, 'oak', seed=3)
    c = S.new(0.85); P.herd(c, 'gazelle', [(380, 900), (470, 915), (560, 898), (1500, 905)], 34, seed=2)
    P.fore(S, 1000, 4, (6, 9, 11), grass_rgb=(14, 22, 20))
    S.drift('mist', 0.9, 760, 1000, (100, 120, 130), 0.14, v=(6, 0))
    P.label(S, 'Göbekli Tepe', 'on a rounded limestone hill called Göbekli Tepe', sub='building began about 9500 BCE')
    P.label(S, 'no pottery, no metal, no wheel, no writing', 'There was no pottery yet', hold=8)


@scene(2, 'And yet here they raised rings of stone', cam='in')
def rings(S):
    P.night(S, 'deep', yh=560, stars=520, moonpos=(1500, 170), r=24)
    c = S.new(0.5); P.ridge(c, 560, 30, 211, (18, 26, 30), (8, 12, 14))
    c = S.new(0.7); P.ground(c, 620, (40, 38, 32), (14, 13, 11))
    P.ring(c, 960, 760, 520, 150, 11, 170, 40, 3.1416, 6.2832, LIME, 5)             # back half of the ring
    P.tpillar(c, 860, 800, 250, 52, LIME, 31); P.tpillar(c, 1070, 800, 250, 52, LIME, 32)   # the two tall pillars in the middle
    c = S.new(0.85); P.ring(c, 960, 760, 520, 150, 11, 170, 40, 0.0, 3.1416, P.mix(LIME, (0, 0, 0), 0.25), 6)
    c = S.new(0.85); P.figure(c, 1240, 880, 48, INK); P.campfire(S, c, 690, 880, 0.85, s=9, r=200)
    S.drift('dust', 0.9, 400, 1000, (170, 170, 160), 0.1, v=(4, -2))
    P.label(S, 'rings 30 to 100 feet across', 'thirty to a hundred feet across', sub='T-shaped limestone pillars, carved with animals')
    P.label(S, 'at least twenty enclosures', 'at least twenty of these enclosures', sub='about a tenth of the hill excavated by 2021', hold=9)


@scene(2, 'The archaeologist who began the work there', cam='left')
def temple_first(S):
    c2, f = P.vista(S, 'violet', yh=650, seed=221, stars=320, mist=(100, 96, 120))
    c = S.new(0.75); P.mound(c, 1300, 820, 1300, 200, (26, 26, 34))
    for i in range(6):
        P.tpillar(c, 1120 + i * 70, 640 - 8 * math.sin(i), 60, 14, (70, 70, 76), i)
    for k, path in enumerate([[(-200, 900), (500, 880), (1000, 760)], [(2200, 930), (1700, 880), (1400, 770)], [(200, 980), (900, 900), (1150, 780)]]):
        for j in range(4):
            S.walker(path, 0.85, h=26, speed=7, start=j * 0.07 + k * 0.03)
    P.fore(S, 1010, 5, (7, 8, 11), grass_rgb=(16, 18, 24))
    P.label(S, 'Klaus Schmidt: "the temple before the town"', 'The temple before the town', sub='a sanctuary where wandering hunters gathered')
    P.imagined(S, "an imagined scene: Schmidt's reading")


@scene(2, 'It is a beautiful idea, and it is still repeated everywhere', cam='up')
def lived_there(S):
    P.night(S, 'teal', yh=420, stars=240)
    c = S.new(0.6)                                                  # section through the hill: houses above, a cistern cut in the rock below
    P.cliff(c, [(P.X0, 520), (P.X1, 500), (P.X1, P.Y1), (P.X0, P.Y1)], (58, 58, 52), 3)
    for i, x in enumerate([300, 520, 760, 1500, 1720]):
        P.roundhut(c, x, 512, 150, 100, seed=i)
    c = S.new(0.6, at='They have found channels cut in the rock', fade=4)
    P.fillp(c, [(900, 560), (1300, 560), (1340, 900), (860, 900)], (12, 14, 16)); P.line(c, [(500, 508), (700, 520), (900, 560)], (10, 12, 14), 8)
    c = S.new(0.62, at='enough to hold about forty thousand gallons', fade=6); P.fillp(c, [(880, 700), (1320, 700), (1340, 900), (860, 900)], (30, 70, 90), 0.85)
    P.shimmer(S, 0.62, [(880, 702), (1320, 702), (1322, 730), (878, 730)], (130, 170, 184), n=30, seed=2, at='enough to hold about forty thousand gallons')
    c = S.new(0.64, at='more than seven thousand grinding stones', fade=4)
    for i in range(9):
        P.boulder(c, 180 + i * 62, 980 + (i % 2) * 22, 54, 24, (84, 82, 74), i)
    P.note(c, 'grinding stones', 420, 1050, 24, align='c')
    P.label(S, 'houses, cisterns, grinding stones', 'They have found domestic buildings', sub='the current excavators read it as a place where people lived', y=200)
    P.label(S, 'about 40,000 gallons of rainwater', 'enough to hold about forty thousand gallons', y=200)


@scene(2, 'Even the labor may have been smaller than it looks', cam='right')
def moving_pillar(S):
    c2, f = P.vista(S, 'dawn', yh=640, seed=231, far=(50, 48, 54), mid=(44, 40, 34), stars=60, sun=(300, 650))
    c = S.new(0.8); P.ground(c, 820, (50, 44, 34), (18, 15, 12))
    for i in range(7):
        P.roller(c, 760 + i * 70, 812, 9)
    P.block(c, 720, 750, 520, 54, LIME, 4); P.block(c, 1180, 730, 80, 96, LIME, 5)
    for i in range(6):
        P.figure(c, 420 + i * 44, 822, 46, INK, 'pull'); P.rope(c, [(440 + i * 44, 790), (720, 776)], w=1.6)
    for i in range(3):
        P.figure(c, 1290 + i * 40, 822, 46, INK, 'push', flip=True)
    S.set(xform=lambda t: (-1.2 * t, 0, 0, 0, 0))
    S.drift('dust', 0.9, 600, 900, (200, 170, 130), 0.16, v=(5, -1))
    P.fore(S, 1010, 6, (10, 9, 8))
    P.label(S, 'seven to fourteen people to move a pillar', 'seven to fourteen people could have moved one of the pillars', sub='by some estimates')
    P.imagined(S)


@scene(2, 'One thing has not changed', cam='left')
def no_farming(S):
    c2, f = P.vista(S, 'amber', yh=620, seed=241, stars=60, sun=(1500, 640), mist=(150, 120, 90))
    c = S.new(0.8); P.ground(c, 780, (44, 38, 26), (14, 12, 9)); P.cereal(c, P.X0, P.X1, 800, 1600, 30, 80, seed=6)
    c = S.new(0.85); P.herd(c, 'gazelle', [(500, 840), (590, 850), (700, 836), (820, 852), (930, 842)], 44, seed=4)
    S.set(xform=lambda t: (2.2 * t, 0, 0, 0, 0))
    c = S.new(0.95); P.cereal(c, P.X0, P.X1, 960, 900, 60, 150, seed=7); S.set(xform=lambda t: (4 * math.sin(t * 0.5), 0, 0, 0, 0))
    P.fore(S, 1030, 7, (9, 8, 6))
    P.label(S, 'no clear evidence of farming', 'There is no clear evidence that these people farmed', sub='hunters and gatherers built the oldest monuments on Earth')
    P.label(S, 'Karahan Tepe and other hills', 'at Karahan Tepe and at several other hills', sub='a regional tradition lasting about 1,500 years', hold=9)


def verdict(S, title, rows, x=560):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.text(c, title, 960, 190, 40, P.TEXT, 0.9, italic=True, align='c')
    for i, (ph, s, ok) in enumerate(rows):
        c = S.new(0.6, at=ph, fade=2.5); P.tick(c, x, 300 + i * 100 - 10, 20, ok); P.text(c, s, x + 50, 300 + i * 100, 32, P.TEXT, 0.9)


@scene(2, 'So, is this a civilization?', cam='in')
def gt_verdict(S):
    verdict(S, 'Göbekli Tepe against the ten signs', [('There are monuments, certainly', 'monuments', True), ('There is a powerful style of art', 'a powerful style of art', True),
            ('But there is no city', 'a city', False), ('no writing', 'writing', False), ('no sign of taxes or kings', 'taxes or kings', False), ('and no farming', 'farming', False)])


@scene(2, 'Now travel far to the south', cam='down')
def to_jericho(S):
    pj = P.geo_map(S, 36.5, 34.3, 120, places=[(33.5, 34.5, 'Mediterranean Sea', 22), (38.5, 35, 'SYRIA', 20)])
    c = S.new(0.8); P.marker(S, c, *pj(38.92, 37.22), 'Göbekli Tepe', glow=False)
    c = S.new(0.7, at=1, fade=4); P.flow(c, [pj(38.8, 37.0), pj(37.2, 35.2), pj(36.0, 33.4), pj(35.5, 32.1)], WARM, 4, 0.6, head=20)
    c = S.new(0.8, at='Beside that spring stands a mound', fade=3); P.marker(S, c, *pj(35.44, 31.87), 'Jericho (Tell es-Sultan)')
    c = S.new(0.6); P.line(c, [pj(35.57, 33.2), pj(35.56, 32.6), pj(35.55, 31.76)], (70, 120, 150), 3, 0.7); P.blob(c, [pj(35.4, 31.75), pj(35.6, 31.75), pj(35.58, 31.1), pj(35.4, 31.1)], (40, 90, 120), 0.9)
    P.label(S, 'a spring that still flows today', 'to a spring that still flows today', sub='hunter-gatherers camped here by about 10,000 BCE', hold=9)


@scene(2, 'Imagine a small town of round houses', cam='in')
def jericho_town(S):
    c2, f = P.vista(S, 'dusk', yh=600, seed=251, far=(56, 46, 50), mid=(44, 36, 32), stars=120, clouds=0.25)
    c = S.new(0.7); P.ground(c, 700, (54, 44, 36), (20, 16, 13))
    r = random.Random(5)
    for i in range(14):
        P.roundhut(c, 520 + (i % 7) * 130 + r.uniform(-20, 20), 690 + (i // 7) * 40, 110, 80, (60, 50, 38), seed=i)
    c = S.new(0.78); P.coursed(c, 300, 720, 1320, 76, 13, (96, 90, 78), 3); P.roundtower(c, 1380, 716, 150, 190, (100, 94, 82), 4)
    c = S.new(0.84); P.fillp(c, [(200, 800), (1720, 800), (1800, 880), (120, 880)], (10, 9, 8))     # the rock-cut ditch
    P.line(c, [(200, 800), (1720, 800)], (120, 110, 96), 2, 0.5)
    for i in range(4):
        P.palm(c, 60 + i * 60, 800, 170 + (i % 2) * 50, seed=i)
    for x in (640, 980, 1180):
        P.lamp(S, x, 690, 0.7, r=70, strength=0.3)
    P.fore(S, 1000, 8, (9, 8, 7))
    P.label(S, 'a wall twelve feet high', 'about twelve feet high and six feet thick at the base', sub='around a town of about ten acres')
    P.label(S, 'a ditch cut in solid rock', 'a ditch has been cut down into solid rock', sub='27 feet wide and 9 feet deep')


@scene(2, 'The tower of Jericho is twenty-eight feet tall', cam='up')
def tower(S):
    P.night(S, 'night', yh=700, stars=420, moonpos=(1480, 220))
    c = S.new(0.6); P.ground(c, 860, (36, 32, 28), (12, 11, 10))
    c = S.new(0.7); P.roundtower(c, 960, 860, 420, 560, (100, 94, 84), 9)
    P.fillp(c, [(900, 860), (940, 860), (1020, 330), (990, 320)], (8, 8, 8), 0.9)                          # cutaway: the stair inside
    for i in range(22):
        u = i / 22.0; x = 905 + 88 * u; y = 850 - 520 * u; P.line(c, [(x, y), (x + 34, y)], (150, 140, 120), 3, 0.8)
    c = S.new(0.7); P.figure(c, 1260, 862, 110, INK)
    P.arrow(c, 1420, 860, 1420, 310, (150, 160, 150), 2, 0.5); P.note(c, '28 feet', 1440, 590, 26)
    S.walker([(905, 852), (990, 330)], 0.7, h=40, speed=4)
    S.drift('dust', 0.9, 200, 900, (160, 160, 150), 0.1, v=(3, -1))
    P.label(S, 'twenty-two stone steps inside', 'a stairway of twenty-two stone steps', sub='built around 8000 BCE')
    P.label(S, 'about 11,000 working days', 'eleven thousand working days', sub='one estimate', hold=8)
    P.label(S, 'Kathleen Kenyon, 1950s', 'Kathleen Kenyon uncovered it', hold=8)


@scene(2, 'But what was it all for?', cam='left')
def what_for(S):
    c2, f = P.vista(S, 'amber', yh=560, seed=261, far=(60, 46, 40), mid=(46, 36, 30), stars=40, sun=(260, 520), amp=120)
    c = S.new(0.7); P.ground(c, 700, (70, 56, 40), (24, 19, 14))
    r = random.Random(6)
    for i in range(12):
        P.roundhut(c, 900 + (i % 6) * 140 + r.uniform(-20, 20), 720 + (i // 6) * 50, 110, 76, (70, 56, 40), seed=i)
    P.roundtower(c, 760, 740, 130, 200, (110, 98, 80), 4); P.coursed(c, 300, 740, 400, 60, 12, (100, 90, 74), 2)
    c = S.new(0.72, at='the shadow of the nearby hills would have fallen first on the tower', fade=5)    # the evening shadow reaches the tower, then the town
    P.lgrad(c, -2400, 0, 800, 0, [(0, (6, 6, 10), 0.6), (0.75, (6, 6, 10), 0.55), (1, (6, 6, 10), 0)]); c.rectangle(-2400, -300, 3200, 1700); c.fill()
    S.set(xform=lambda t, S=S: (min(1500.0, max(0.0, (t - S.time('the shadow of the nearby hills would have fallen first on the tower')) * 60)), 0, 0, 0, 0))
    P.fore(S, 1010, 9, (9, 8, 7))
    P.label(S, 'a fortress? no known enemy', 'The first guess was defense', sub='no invasions of the region are known from that date')
    P.label(S, 'a solstice shadow? (proposed in 2011)', 'on the evening of the summer solstice', sub='not proven either')
    P.imagined(S)


@scene(2, 'And so Jericho is often called the oldest city in the world', cam='in')
def oldest_city(S):
    P.panel(S, top=(8, 10, 14), bot=(20, 22, 24), glow=(960, 620, 900))
    c = S.new(0.6); lay = P.strata(c, 360, 420, 1200, 480, [(0.2, (70, 62, 50)), (0.16, (84, 72, 54)), (0.1, (30, 30, 30)), (0.2, (92, 80, 60)), (0.34, (60, 58, 52))], seed=3)
    P.note(c, 'later towns', 1600, lay[0][0] + 50, 24); P.note(c, 'the mound lies empty for centuries', 1600, lay[2][0] + 34, 24); P.note(c, 'the first walled town', 1600, lay[3][0] + 56, 24)
    c = S.new(0.6, until='the phrase used for it was narrower', fade=3); P.text(c, '"the oldest city in the world"', 960, 300, 44, P.TEXT, 0.85, italic=True, align='c')
    c = S.new(0.6, at='the phrase used for it was narrower', fade=3); P.text(c, '"the oldest fortified city in the world"', 960, 300, 44, P.TEXT, 0.9, italic=True, align='c'); P.note(c, 'World Heritage listing, 2023', 960, 350, 24, align='c')
    P.label(S, 'a town, or a proto-city', 'Archaeologists generally call it a town, or a proto-city', sub='200 to 3,000 people: the estimates are disputed', y=1000)


@scene(2, 'So here are two places that break the rules', cam='right')
def two_places(S):
    P.night(S, 'deep', yh=640, stars=520)
    c = S.new(0.5); P.ridge(c, 640, 20, 271, (16, 22, 28), (8, 10, 12))
    c = S.new(0.75); P.ground(c, 780, (26, 28, 28), (9, 10, 10))
    for i in range(5):
        P.tpillar(c, 260 + i * 110, 780, 220 + (i % 2) * 40, 44, LIME, i)
    P.roundtower(c, 1500, 780, 200, 300, (96, 90, 80), 4); P.coursed(c, 1150, 716, 300, 64, 12, (90, 84, 74), 3)
    S.glow(960, 700, 520, (120, 100, 70), 0.6, strength=0.25, flicker=0.05)
    P.fore(S, 1000, 10, (6, 8, 9), grass_rgb=(12, 18, 18))
    c = S.new(0, at=2, fade=3, screen=True); P.note(c, 'monuments without a town', 480, 900, 28, align='c'); P.note(c, 'a walled town without a state', 1480, 900, 28, align='c')
    P.label(S, 'a long slope, thousands of years long', 'It was a long slope, thousands of years long', y=200)


# ---------------------------------------------------------------- Chapter 3
@scene(3, None, cam='in')
def map3(S):
    P.chapter_map(S, 31.5, 43, 62, (32.83, 37.67), 'Çatalhöyük', 'Chapter Three', 'The town with no streets', 'Çatalhöyük, Turkey, and the mega-sites of Ukraine',
                  'c. 7500 – 3500 BCE', -7500, -3500, extra=[(30.61, 48.8, 'Talianki')], places=[(34, 43.3, 'Black Sea', 22), (30, 51, 'UKRAINE', 22), (36, 39.5, 'ANATOLIA', 20)])


@scene(3, 'On the Konya plain, in the south of what is now Turkey', cam='right')
def konya_mound(S):
    c2, f = P.vista(S, 'dawn', yh=660, seed=301, far=(44, 50, 60), mid=(40, 40, 34), stars=80, sun=(1600, 670), amp=30)
    c = S.new(0.75); P.mound(c, 960, 800, 1300, 200, (70, 60, 46))
    P.flatroofs(c, 560, 1360, 640, 3, MUD, 3, hw=(36, 64), hh=(18, 32), rise=14, ladders=False, hatch=False)
    c = S.new(0.85); P.ground(c, 800, (40, 40, 28), (12, 12, 9)); P.cereal(c, P.X0, P.X1, 830, 1200, 20, 50, seed=3)
    P.fore(S, 1010, 3, (9, 9, 7))
    S.drift('mist', 0.9, 700, 900, (150, 150, 140), 0.14, v=(6, 0))
    P.label(S, 'Çatalhöyük', 'The place is called Çatalhöyük', sub='a mound about 65 feet high, made entirely of houses')


@scene(3, 'Picture it at its height', cam='left')
def rooftops(S):
    P.night(S, 'amber', yh=420, stars=80, sun=(360, 430), clouds=0.3)
    c = S.new(0.6); rf = P.flatroofs(c, P.X0, P.X1, 760, 9, MUD, 7, rise=44)
    c = S.new(0.8); rf2 = P.flatroofs(c, P.X0, P.X1, 1100, 5, P.mix(MUD, (0, 0, 0), 0.2), 8, hw=(120, 220), hh=(70, 130), rise=70)
    r = random.Random(2)
    for (x, y) in r.sample(rf, 14):
        c.new_path()
    c = S.new(0.62)
    for (x, y) in r.sample(rf, 16):
        P.figure(c, x + 20, y + 2, 26, INK, r.choice(['stand', 'walk', 'bend']))
    for (x, y) in r.sample(rf, 6):
        P.lamp(S, x, y - 4, 0.6, r=60, strength=0.3)
        S.drift('mist', 0.62, int(y - 220), int(y - 20), (150, 130, 110), 0.12, v=(3, -6), scale=120)
    S.walker([(300, 632), (900, 640), (1500, 628)], 0.62, h=26, speed=6)
    P.label(S, 'no streets: the rooftops are the streets', 'The rooftops are the streets', sub='around 7000 BCE')


@scene(3, 'To go home, you find the opening in your own roof', cam='in')
def inside(S):
    c = S.new(0.3); P.sky(c, (10, 8, 8), (30, 22, 16), yh=1350)
    c = S.new(0.6)                                                  # one room in section
    P.fillp(c, [(360, 240), (1560, 240), (1560, 300), (360, 300)], (60, 48, 36)); P.fillp(c, [(360, 300), (420, 300), (420, 860), (360, 860)], (70, 56, 42)); P.fillp(c, [(1500, 300), (1560, 300), (1560, 860), (1500, 860)], (70, 56, 42))
    P.fillp(c, [(420, 300), (1500, 300), (1500, 860), (420, 860)], (88, 74, 58)); P.fillp(c, [(860, 240), (980, 240), (980, 300), (860, 300)], (16, 18, 24))
    P.line(c, [(880, 250), (800, 860)], (40, 30, 20), 5); P.line(c, [(950, 250), (870, 860)], (40, 30, 20), 5)
    for i in range(8):
        y = 310 + i * 68; P.line(c, [(880 - (y - 250) * 0.131, y), (950 - (y - 250) * 0.131, y)], (40, 30, 20), 4)
    P.fillp(c, [(1100, 760), (1500, 760), (1500, 860), (1100, 860)], (104, 90, 70))                      # sleeping platform
    P.fillp(c, [(300, 860), (1620, 860), (1620, 1350), (300, 1350)], (40, 32, 26))
    c.new_path(); P.col(c, (20, 16, 14)); c.save(); c.translate(1300, 960); c.scale(1, 0.4); c.arc(0, 0, 150, 0, 6.2832); c.restore(); c.fill()   # burial under the platform
    P.col(c, (150, 140, 120), 0.7); c.set_line_width(5); c.arc(1260, 960, 26, 2.2, 5.6); c.stroke(); c.arc(1310, 950, 13, 0, 6.2832); c.fill()
    # bull's head on the wall, and a painted band
    P.fillp(c, [(560, 480), (640, 480), (630, 560), (570, 560)], (120, 108, 90)); P.col(c, (150, 140, 120)); c.set_line_width(7); c.new_path(); c.arc(540, 470, 40, 3.5, 5.6); c.stroke(); c.new_path(); c.arc(660, 470, 40, 3.8, 5.9); c.stroke()
    for i in range(12):
        P.fillp(c, [(1080 + i * 34, 420), (1096 + i * 34, 400), (1112 + i * 34, 420), (1096 + i * 34, 440)], (130, 60, 40), 0.7)
    c = S.new(0.6); P.campfire(S, c, 700, 852, 0.6, s=14, r=420, strength=0.5); P.figure(c, 990, 860, 120, INK, 'bend'); P.jar(c, 480, 860, 70, (90, 70, 52))
    P.label(S, 'in through the roof, down a ladder', 'climb down a ladder into a single main room', y=1000)
    P.label(S, 'the dead were buried under the floors', 'the dead were laid under the floors of the houses', y=1000)
    P.imagined(S, 'an imagined interior', y=60)


@scene(3, 'The people here farmed, and they traded', cam='up')
def obsidian(S):
    pj = P.geo_map(S, 33.5, 36.3, 150, places=[(31.5, 34.6, 'Mediterranean Sea', 22), (37.6, 35.2, 'SYRIA', 22), (33.5, 39.2, 'ANATOLIA', 22)])
    c = S.new(0.8); P.marker(S, c, *pj(32.83, 37.67), 'Çatalhöyük')
    c = S.new(0.7, at='which they worked into blades and exchanged', fade=4)
    P.flow(c, [pj(33.4, 36.2), pj(33.2, 36.9), pj(32.9, 37.5)], (120, 170, 190), 4, 0.7, head=18); P.note(c, 'seashells', *pj(33.5, 36.0), size=24)
    P.flow(c, [pj(36.8, 35.6), pj(35, 37), pj(33.1, 37.6)], WARM, 4, 0.7, head=18); P.note(c, 'flint', *pj(37.0, 35.5), size=24)
    c = S.new(0, at=2, fade=3, screen=True)                          # obsidian blades
    for i in range(5):
        x = 1380 + i * 70; P.fillp(c, [(x, 860), (x + 16, 700 - i * 8), (x + 34, 860)], (14, 16, 20)); P.line(c, [(x + 16, 700 - i * 8), (x + 17, 860)], (110, 120, 130), 1.4, 0.6)
    P.note(c, 'obsidian blades', 1550, 910, 24, align='c')
    P.label(S, 'obsidian, the black volcanic glass', 'Their great industry was obsidian')


@scene(3, 'One of their wall paintings has become famous', cam='right')
def map_mural(S):
    c = S.new(0.3); P.sky(c, (26, 20, 16), (50, 40, 30), yh=1350)
    c = S.new(0.6); P.stone(c, [(200, 180), (1720, 160), (1740, 900), (180, 920)], (120, 104, 82), 4, lit=0.15)
    r = random.Random(3)
    for j in range(4):                                              # rows of boxes like houses seen from above
        for i in range(16):
            x = 330 + i * 80 + r.uniform(-6, 6); y = 560 + j * 70 + r.uniform(-5, 5)
            P.col(c, (120, 50, 34), 0.75); c.set_line_width(3.5); c.rectangle(x, y, 60 + r.uniform(-8, 8), 46); c.stroke(); c.arc(x + 30, y + 22, 3, 0, 6.2832); c.fill()
    P.col(c, (120, 50, 34), 0.75); c.set_line_width(4); c.move_to(620, 520); c.curve_to(760, 330, 820, 260, 880, 420); c.curve_to(940, 250, 1040, 300, 1200, 520); c.stroke()
    for i in range(40):
        c.arc(r.uniform(700, 1120), r.uniform(330, 500), 3.5, 0, 6.2832); c.fill()
    S.glow(500, 420, 520, (190, 120, 60), 0.6, strength=0.35, flicker=0.2)
    S.drift('dust', 0.9, 100, 1000, (200, 170, 130), 0.1, v=(3, -1))
    P.label(S, 'a map of the town, with a volcano behind?', 'It is often called the oldest map in the world', y=1010)
    P.label(S, 'or a leopard skin and a pattern?', 'the twin peaks are a leopard skin', sub='we do not know', y=1010)
    c = S.new(0, at=1, fade=3, screen=True); P.text(c, 'a drawing after the wall painting, simplified', 1790, 60, 21, (150, 156, 144), 0.6, italic=True, align='r')


@scene(3, 'The site was found in nineteen fifty-eight', cam='in')
def dig3(S):
    P.night(S, 'dusk', yh=520, stars=80, clouds=0.3)
    c = S.new(0.6); P.mound(c, 960, 760, 2200, 260, (64, 54, 42))
    c = S.new(0.75)                                                 # stepped excavation trench
    for i in range(5):
        P.fillp(c, [(500 + i * 60, 620 + i * 50), (1420 - i * 60, 620 + i * 50), (1420 - i * 60, 680 + i * 50), (500 + i * 60, 680 + i * 50)], P.mix((84, 70, 54), (0, 0, 0), 0.12 * i))
        P.line(c, [(500 + i * 60, 620 + i * 50), (1420 - i * 60, 620 + i * 50)], (150, 130, 100), 1.5, 0.4)
    for x, p in [(700, 'bend'), (900, 'stand'), (1100, 'bend'), (1240, 'carry')]:
        P.figure(c, x, 880, 44, INK, p)
    P.lamp(S, 960, 700, 0.75, r=260, strength=0.3)
    P.fore(S, 1010, 4, (8, 8, 7))
    P.label(S, 'James Mellaart, 1958', 'James Mellaart', sub='a second project ran from 1993 to 2018')
    P.label(S, '5,000 to 7,000 people? or 600 to 800?', 'Early estimates gave the town five to seven thousand people', sub='the number is still argued over', hold=10)


@scene(3, 'The second is the thing that makes Çatalhöyük so hard to classify', cam='left')
def equals(S):
    verdict(S, 'Çatalhöyük: found, and not found', [('here is a large, long-lived, artistic, trading community', 'a large, long-lived town', True), ('No palace.', 'a palace', False), ('No temple.', 'a temple', False),
            ('No great storehouse.', 'a great storehouse', False), ('No house that is clearly grander than the others', 'a house grander than the others', False), ('No writing.', 'writing', False)])


@scene(3, 'And Çatalhöyük is not the only community of that kind', cam='right')
def megasite(S):
    c2, f = P.vista(S, 'teal', yh=420, seed=331, stars=160, amp=14, clouds=0.3)
    c = S.new(0.6); P.ground(c, 460, (30, 44, 36), (10, 16, 13))
    r = random.Random(9)
    for k in range(5, 0, -1):                                       # rings of houses around an open centre, seen from a low height
        rx, ry = 220 * k, 62 * k; n = 14 * k
        for i in range(n):
            a = 6.2832 * i / n + k
            if math.sin(a) > 0: continue
            P.hut(c, 960 + rx * math.cos(a), 760 + ry * math.sin(a), 30, 30, (74, 62, 46), door=False)
    c = S.new(0.75)
    for k in range(5, 0, -1):
        rx, ry = 220 * k, 62 * k; n = 14 * k
        for i in range(n):
            a = 6.2832 * i / n + k
            if math.sin(a) <= 0: continue
            P.hut(c, 960 + rx * math.cos(a), 760 + ry * math.sin(a), 34, 34, (66, 56, 42), door=False)
    for i in range(7):
        a = r.uniform(0, 6.28); S.drift('mist', 0.75, 520, 640, (150, 150, 140), 0.04, v=(4, -3), scale=160) if i < 2 else None
    S.glow(960, 760, 400, (150, 120, 80), 0.7, strength=0.2, flicker=0.1)
    P.fore(S, 1040, 12, (7, 10, 9), grass_rgb=(14, 24, 18))
    P.label(S, 'Cucuteni-Trypillia mega-sites', 'a culture called Cucuteni-Trypillia', sub='Ukraine, Moldova and Romania, c. 4100 – 3500 BCE')
    P.label(S, 'Talianki: about 830 acres', 'covered about eight hundred and thirty acres', sub='perhaps 15,000 people; some estimates go far higher', hold=10)
    P.imagined(S, 'layout simplified')


@scene(3, 'If those figures are right', cam='in')
def sizes(S):
    P.panel(S, glow=(960, 600, 900))
    c = S.new(0.6); P.text(c, 'How large? (acres)', 960, 170, 38, P.TEXT, 0.9, italic=True, align='c')
    P.bars(c, 420, 850, [('Jericho', 10, '10', None), ('Çatalhöyük', 31, '31', None), ('Tell Brak', 320, '320', None), ('Uruk, c. 3100 BCE', 620, '620', None), ('Talianki', 830, '830', (190, 150, 96))], w=120, gap=110, hmax=540)
    c = S.new(0.6); P.note(c, 'areas only: how densely each was lived in is another question', 960, 960, 22, align='c')
    P.label(S, 'no ranks, no palaces, no royal tombs', 'no political elite that we can detect', y=260, x=130)


@scene(3, 'They also had a custom that still puzzles archaeologists', cam='up')
def burning(S):
    P.night(S, 'deep', yh=600, stars=380)
    c = S.new(0.6); P.ground(c, 640, (22, 26, 22), (8, 10, 8))
    r = random.Random(4)
    for i in range(16):
        x = 200 + i * 100 + r.uniform(-20, 20); y = 700 + (i % 3) * 50
        P.hut(c, x, y, 70, 70, (40, 30, 24), door=False); S.glow(x, y - 30, 120, (200, 100, 40), 0.6, strength=0.3, flicker=0.35, rate=0.8)
    S.drift('mist', 0.7, 200, 660, (120, 90, 70), 0.2, v=(4, -8), scale=200)
    c = S.new(0.8, at='One site has thirteen levels', fade=4)
    P.strata(c, 1300, 300, 420, 330, [(1 / 13.0, (70 + 10 * (i % 2), 56 + 8 * (i % 2), 44)) for i in range(13)], seed=5); P.note(c, 'thirteen levels, one above another', 1510, 670, 24, align='c')
    P.fore(S, 1010, 13, (6, 7, 6))
    P.label(S, 'burned and rebuilt every 60 to 80 years', 'Every sixty to eighty years or so', sub='ritual, practical, or something else: still debated')
    P.imagined(S)


@scene(3, 'So what do we do with Çatalhöyük and Talianki in our count', cam='right')
def two_meanings(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.line(c, [(960, 220), (960, 860)], (130, 142, 136), 1.5, 0.5)
    c = S.new(0.6, at='If civilization means a large, settled, cooperative society', fade=3)
    P.text(c, 'a large, settled, cooperative society', 500, 330, 32, P.TEXT, 0.9, italic=True, align='c'); P.text(c, 'with art and trade', 500, 376, 32, P.TEXT, 0.9, italic=True, align='c')
    P.note(c, 'then: Anatolia 9,000 years ago,', 500, 520, 26, align='c'); P.note(c, 'Ukraine 6,000 years ago', 500, 556, 26, align='c'); P.tick(c, 500, 660, 30, True)
    c = S.new(0.6, at='If it means cities with a government and written records', fade=3)
    P.text(c, 'cities with a government', 1420, 330, 32, P.TEXT, 0.9, italic=True, align='c'); P.text(c, 'and written records', 1420, 376, 32, P.TEXT, 0.9, italic=True, align='c')
    P.note(c, 'then: we have not reached', 1420, 520, 26, align='c'); P.note(c, 'the beginning yet', 1420, 556, 26, align='c'); P.tick(c, 1420, 660, 30, False)
    P.label(S, 'the strict meaning quietly requires rulers', 'It quietly defines civilization by the presence of rulers', y=980)
