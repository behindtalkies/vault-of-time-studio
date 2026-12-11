# Chapter 9: The moai of Rapa Nui.  Chapter 10: The walls of Sacsayhuaman.
import math, random
INK = (9, 13, 17); TUFFM = (70, 72, 66); WOOD = (58, 44, 30); GRASS = (30, 44, 36); INCA = (72, 76, 78); ANDE = (60, 66, 70)


@scene(9, None, cam='in')
def map9(S):
    P.chapter_map(S, -98, -22, 27, (-109.37, -27.12), 'Rapa Nui', 'Chapter Nine', 'The Moai of Rapa Nui',
                  'Easter Island, in the south-eastern Pacific', 'c. 1250 – 1500 CE', 1250, 1500,
                  places=[(-122, -12, 'Pacific Ocean', 30), (-63, -16, 'SOUTH AMERICA', 26)])


def sea(S, y, depth=0.5, col1=(14, 34, 44), col2=(6, 16, 22), seed=1, shim=(120, 150, 160), y1=None, n=220):
    c = S.new(depth); P.ground(c, y, col1, col2)
    P.shimmer(S, depth, [(P.X0, y + 4), (P.X1, y + 4), (P.X1, y1 or y + 320), (P.X0, y1 or y + 320)], n=n, seed=seed, color=shim, amax=0.3)
    return c


@scene(9, 'It was settled by Polynesians', cam='right')
def voyage(S):
    P.night(S, 'night', moonpos=(420, 180), r=34, yh=620)
    c = S.new(0.4); P.ground(c, 620, (14, 30, 42))
    c.move_to(1300, 624); c.curve_to(1400, 560, 1520, 600, 1600, 580); c.curve_to(1700, 560, 1800, 600, 1900, 624); P.col(c, (16, 24, 30)); c.fill()      # the island on the horizon
    sea(S, 624, 0.5, (14, 32, 44), (5, 14, 20), 3, y1=1100, n=320)
    c = S.new(0.74)     # a double-hulled voyaging canoe, far off
    for dy in (0, 16):
        c.move_to(560, 800 + dy); c.curve_to(620, 826 + dy, 820, 826 + dy, 880, 792 + dy); c.line_to(870, 812 + dy); c.line_to(580, 814 + dy); P.col(c, (8, 10, 12)); c.fill()
    P.line(c, [(720, 806), (720, 640)], (8, 10, 12), 4); P.fillp(c, [(724, 650), (840, 700), (724, 790)], (44, 46, 44), 0.9)
    for i in range(5):
        P.figure(c, 620 + i * 50, 808, 30, (8, 10, 12))
    S.set(xform=lambda t: (t * 2.4, math.sin(t * 0.45) * 3.0, 0, 0, 0))
    c = S.new(1.0)
    c.move_to(P.X0, 1040)
    for x in range(P.X0, P.X1 + 60, 60):
        c.line_to(x, 1040 + 14 * math.sin(x / 130.0))
    c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.col(c, (4, 10, 14)); c.fill()
    S.drift('mist', 0.6, 560, 720, (90, 120, 136), 0.16, v=(6, 0))
    P.label(S, 'settled by about 1250 CE', 'had peopled the island by about the year twelve hundred and fifty', sub='some 2,300 miles from South America', y=150)


def ahu(c, x0, x1, y, h=44, rgb=(50, 52, 50), seed=0):
    P.coursed(c, x0, y - h, x1 - x0, h, h / 2, rgb, seed, lmin=1.5, lmax=3)
    P.fillp(c, [(x0 - 140, y), (x0, y - h), (x0, y)], P.mix(rgb, (0, 0, 0), 0.2)); P.fillp(c, [(x1 + 140, y), (x1, y - h), (x1, y)], P.mix(rgb, (0, 0, 0), 0.3))


@scene(9, 'The statues are called moai.', cam='left')
def moai_row(S):
    P.night(S, 'teal', moonpos=(1500, 160), r=32, yh=560)
    sea(S, 560, 0.45, (12, 34, 42), (8, 22, 28), 4, y1=700)
    c = S.new(0.74)
    c.move_to(P.X0, 700); c.curve_to(400, 660, 1400, 670, P.X1, 690); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.lgrad(c, 0, 660, 0, 1300, [(0, GRASS), (1, (10, 16, 13))]); c.fill()
    ahu(c, 420, 1560, 720, 50, seed=3)
    for i in range(7):
        P.moai(c, 500 + i * 164, 672, 250 + (i * 37) % 70, TUFFM, i, pukao=(i in (1, 4)))
    S.set(light=(0.11, 14))
    c = S.new(0.9)
    for i, (x, y) in enumerate([(200, 940), (520, 980), (1500, 960), (1840, 930)]):       # the village they watch over
        c.save(); c.translate(x, y); c.scale(1, 0.42); P.col(c, (16, 18, 15)); c.arc(0, 0, 110, math.pi, 2 * math.pi); c.fill(); c.restore()
        S.glow(x, y - 12, 120, (190, 112, 52), 0.9, strength=0.3, flicker=0.2)
    for (x, fl) in [(380, False), (1660, True), (1000, False)]:
        P.figure(c, x, 990, 50, (6, 8, 7), flip=fl)
    c = S.new(1.0); P.ridge(c, 1050, 12, 7, (5, 8, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 500, (12, 22, 16), 44, 3)
    S.drift('mist', 0.6, 520, 660, (90, 130, 136), 0.14, v=(-6, 0))
    P.label(S, 'moai', 'The statues are called moai.', sub='nearly a thousand were carved', y=150)
    P.label(S, 'facing inland, toward the villages', 'almost all of them face inland', sub='understood to represent honoured ancestors', y=150)


@scene(9, 'The figures have a form you would know at once.', cam='up')
def moai_close(S):
    P.night(S, 'violet', yh=900, stars=300, ymax=860)
    sea(S, 900, 0.45, (20, 22, 40), (8, 10, 18), 5, y1=1000, n=80)
    c = S.new(0.78); P.moai(c, 960, 1500, 1500, TUFFM, 3)
    S.set(light=(0.12, 12))
    c = S.new(0.78, at='Some later ones wear a cylinder of red stone', fade=6)
    P.block(c, 740, -330, 440, 240, (80, 44, 38), 9, j=0.04); P.block(c, 880, -400, 160, 80, (74, 40, 36), 10, j=0.06)
    c = S.new(0.78, at='And they once had eyes.', fade=6)
    for sx in (-1, 1):
        x = 960 + sx * 108
        c.save(); c.translate(x, 308); c.scale(1, 0.55); P.col(c, (150, 150, 140)); c.arc(0, 0, 56, 0, 6.2832); c.fill(); c.restore(); P.col(c, (20, 16, 14)); c.arc(x, 308, 20, 0, 6.2832); c.fill()
    c = S.new(1.0); P.ridge(c, 1080, 10, 9, (6, 7, 9), freq=1 / 600)
    P.figure(c, 420, 1090, 150, (5, 6, 7))
    P.label(S, 'a topknot of red stone', 'Some later ones wear a cylinder of red stone', x=1300, y=900)
    P.label(S, 'eyes of white coral', 'And they once had eyes.', x=1300, y=900)
    P.label(S, 'about 13 feet and 14 tons on average', 'An average moai stands about thirteen feet tall', sub='the largest raised: 33 feet, more than 80 tons', x=1300, y=900, hold=9)


@scene(9, 'Almost all of them came from one place.', cam='right')
def raraku(S):
    P.night(S, 'dusk', yh=500, stars=120, clouds=0.25)
    c = S.new(0.42)
    c.move_to(P.X0, 520); c.curve_to(200, 300, 700, 180, 1100, 200); c.curve_to(1300, 140, 1700, 260, P.X1, 520); P.lgrad(c, 0, 150, 0, 520, [(0, (62, 54, 58)), (1, (44, 40, 46))]); c.fill()
    c = S.new(0.74)
    c.move_to(P.X0, 560); c.curve_to(300, 420, 1200, 380, P.X1, 620); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.lgrad(c, 0, 400, 0, 1300, [(0, (56, 56, 48)), (1, (16, 18, 15))]); c.fill()
    P.cliff(c, [(300, 430), (1500, 400), (1560, 560), (260, 590)], (66, 64, 56), 3, strata=8)                     # the quarry face
    for (x, y, rot, h) in [(560, 540, -1.45, 300), (980, 520, -1.5, 380)]:                                         # figures still lying in the rock
        c.save(); c.translate(x, y); c.rotate(rot); P.moai(c, 0, 0, h, (74, 72, 64), int(x)); c.restore()
    for i, (x, y, h, ln) in enumerate([(300, 820, 230, -6), (560, 880, 280, 4), (860, 800, 200, -3), (1160, 900, 300, 8), (1480, 840, 240, -5), (1760, 900, 260, 3)]):
        P.moai(c, x, y + h * 0.45, h, TUFFM, i, lean=ln)                                                             # buried to their shoulders
        P.fillp(c, [(x - h * 0.4, y), (x + h * 0.4, y - 6), (x + h * 0.5, y + h * 0.5), (x - h * 0.5, y + h * 0.5)], (40, 42, 36))
    S.set(light=(0.07, 12, (200, 170, 140)))
    c = S.new(1.0); P.ridge(c, 1050, 14, 11, (8, 9, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 500, (18, 22, 16), 44, 5)
    P.line(c, [(300, 1070), (380, 1010)], WOOD, 6); P.boulder(c, 392, 1002, 44, 30, (40, 42, 44), 3)                 # a stone pick
    S.drift('dust', 1.0, 300, 1000, (200, 170, 140), 0.1, v=(5, -1))
    P.label(S, 'Rano Raraku', 'called Rano Raraku', sub='the quarry — nearly half of all moai are still there', y=150)
    P.label(S, 'an unfinished giant', 'One unfinished figure', sub='it would have stood about 69 feet tall', y=150)


@scene(9, 'Hundreds of statues left that quarry', cam='in')
def moai_sledge(S):
    P.night(S, 'night', moonpos=(300, 170), r=30, yh=600)
    c = S.new(0.42); P.ridge(c, 560, 60, 13, (24, 36, 44), (16, 26, 30), freq=1 / 900)
    c = S.new(0.74); g = P.ridge(c, 720, 24, 14, (30, 44, 38), (12, 18, 15), freq=1 / 1300)
    P.line(c, [(x, g(x) + 70) for x in range(-480, 2420, 60)], (44, 50, 40), 36, 0.8)        # the road
    c = S.new(0.74, at='The most common proposal was that the statues were laid flat', fade=6)
    for i in range(8):
        P.roller(c, 380 + i * 70, 800, 13)
    P.fillp(c, [(340, 770), (920, 770), (940, 786), (330, 786)], WOOD)
    c.save(); c.translate(360, 770); c.rotate(math.pi / 2); P.moai(c, 0, 0, 520, TUFFM, 5); c.restore()
    for i in range(12):
        P.figure(c, 1040 + i * 54, 800 + (i % 2) * 8, 64, INK, 'pull', flip=True)
    P.rope(c, [(930, 776), (1680, 760)], (120, 104, 76), 2.4)
    P.note(c, 'laid flat on a wooden sledge, over rollers', 900, 920, 23, align='c')
    S.set(xform=lambda t: (max(0.0, t) * 1.2, 0, 0, 0, 0))
    c = S.new(1.0); P.ridge(c, 1050, 12, 15, (6, 9, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 400, (14, 22, 18), 40, 6)
    S.drift('dust', 1.0, 300, 1000, (150, 160, 150), 0.1, v=(-5, -1))
    P.label(S, 'the moai walked', 'that the moai walked', sub='the oral tradition of Rapa Nui', y=150)


@scene(9, 'Then two American archaeologists', cam='left')
def road_moai(S):
    P.night(S, 'dawn', yh=560, stars=70, clouds=0.25, sun=(1700, 570))
    c = S.new(0.42); c.move_to(P.X0, 580); c.curve_to(0, 420, 400, 380, 800, 580); P.col(c, (70, 62, 60)); c.fill(); P.ridge(c, 570, 16, 23, (64, 60, 56), (44, 44, 42), freq=1 / 1400)
    c = S.new(0.74); P.ground(c, 600, (46, 50, 40), (16, 18, 14))
    P.fillp(c, [(900, 600), (960, 600), (1500, 1350), (300, 1350)], (60, 58, 48), 0.9)                        # the ancient road, slightly hollow
    P.line(c, [(930, 600), (900, 1350)], (30, 30, 26), 20, 0.4)
    for i, (u, sd, rot) in enumerate([(0.18, -1, 1.45), (0.36, 1, -1.5), (0.62, -1, 1.5)]):
        x = 930 + sd * (40 + 260 * u); y = 600 + 750 * u; h = 120 + 420 * u
        c.save(); c.translate(x, y); c.rotate(rot); P.moai(c, 0, 0, h, TUFFM, i, wide=1.25); c.restore()
    S.set(light=(0.06, 12, (200, 170, 140)))
    c = S.new(0.74, at='The road moai are wider at the base', fade=6)
    P.moai(c, 1560, 900, 330, (80, 80, 72), 9, lean=9, wide=1.3)
    P.line(c, [(1560, 900), (1560, 540)], (170, 170, 150), 1.5, 0.5, dash=[6, 8]); P.note(c, 'wide base · leaning forward 6 to 15°', 1580, 960, 22, align='c'); P.note(c, 'no eye sockets yet', 1580, 992, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1060, 10, 24, (9, 9, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 400, (20, 22, 16), 40, 7)
    S.drift('mist', 0.8, 560, 760, (160, 140, 120), 0.14, v=(5, 0))
    P.label(S, 'road moai', 'The road moai are wider at the base', sub='statues abandoned along the ancient roads', y=150)


@scene(9, 'In twenty twelve, the two men tested the idea', cam='out')
def walking(S):
    P.night(S, 'teal', moonpos=(1560, 170), r=30, yh=600)
    c = S.new(0.42); P.ridge(c, 570, 50, 31, (20, 40, 44), (14, 28, 30), freq=1 / 900)
    c = S.new(0.74); P.ground(c, 640, (28, 44, 38), (10, 16, 14))
    P.fillp(c, [(P.X0, 800), (P.X1, 780), (P.X1, 900), (P.X0, 920)], (44, 50, 42), 0.8)
    c = S.new(0.76)     # rope teams: left, right and behind
    for i in range(4):
        P.figure(c, 420 + i * 46, 780 - i * 4, 78, INK, 'pull'); P.figure(c, 1360 + i * 46, 960 + i * 4, 84, INK, 'pull', flip=True)
    for i in range(6):
        P.figure(c, 330 + i * 40, 930 + (i % 2) * 10, 82, INK, 'pull')
    P.rope(c, [(590, 730), (930, 430)], (130, 112, 80), 2.4); P.rope(c, [(1350, 900), (990, 430)], (130, 112, 80), 2.4); P.rope(c, [(560, 880), (950, 450)], (130, 112, 80), 2.4)
    P.note(c, 'left', 480, 700, 22, align='c'); P.note(c, 'right', 1440, 1010, 22, align='c'); P.note(c, 'behind, to steady it', 420, 1010, 22, align='c')
    c = S.new(0.78)     # the statue, rocking slowly from edge to edge
    P.moai(c, 960, 860, 470, (84, 86, 78), 4, lean=5, wide=1.3)
    S.set(xform=lambda t: (max(0.0, t) * 0.9, 0, 3.6 * math.sin(t * 0.9), 960, 860))
    c = S.new(1.0); P.ridge(c, 1060, 10, 32, (6, 9, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 400, (14, 24, 20), 40, 8)
    S.drift('dust', 1.0, 300, 1000, (150, 160, 160), 0.1, v=(4, -1))
    P.label(S, 'eighteen people, three ropes', 'A crew of eighteen people', sub='more than a hundred yards in forty minutes', y=150)


@scene(9, 'They also point to the way the fallen statues lie.', cam='right')
def fallen_slope(S):
    P.night(S, 'violet', yh=520, stars=200)
    c = S.new(0.42); P.ridge(c, 500, 40, 41, (34, 32, 52), (24, 24, 36), freq=1 / 1000)
    c = S.new(0.74)
    hill = [(P.X0, 900), (300, 860), (960, 520), (1620, 860), (P.X1, 900), (P.X1, P.Y1), (P.X0, P.Y1)]
    P.poly(c, hill); P.lgrad(c, 0, 520, 0, 1300, [(0, (48, 52, 50)), (1, (14, 16, 16))]); c.fill()
    P.line(c, [(300, 850), (960, 510), (1620, 850)], (70, 70, 62), 14, 0.7)
    # uphill stretch: fallen on their backs; downhill stretch: fallen on their faces
    for (x, y, rot) in [(520, 720, -2.05), (760, 596, -2.05)]:
        c.save(); c.translate(x, y); c.rotate(rot); P.moai(c, 0, 0, 170, TUFFM, int(x)); c.restore()
    for (x, y, rot) in [(1160, 640, 2.05), (1400, 764, 2.05)]:
        c.save(); c.translate(x, y); c.rotate(rot); P.moai(c, 0, 0, 170, TUFFM, int(x)); c.restore()
    P.arrow(c, 380, 760, 820, 530, a=0.4); P.arrow(c, 1100, 530, 1540, 760, a=0.4)
    P.note(c, 'going uphill: most lie on their backs', 420, 480, 22, align='c'); P.note(c, 'going downhill: more lie on their faces', 1500, 480, 22, align='c')
    S.set(light=(0.08, 12))
    c = S.new(1.0); P.ridge(c, 1060, 10, 42, (7, 7, 9), freq=1 / 600)
    S.drift('mist', 0.8, 760, 960, (110, 100, 130), 0.14, v=(-5, 0))
    P.label(S, 'a strong case, with serious critics', 'It is a persuasive case.', sub='more than one method may have been used', y=1000)


@scene(9, 'There is a larger argument too', cam='left')
def island(S):
    P.night(S, 'amber', yh=560, stars=70, clouds=0.25)
    sea(S, 560, 0.42, (40, 44, 48), (16, 22, 26), 6, shim=(170, 140, 110), y1=700)
    c = S.new(0.42, at='slave raiders from Peru', fade=8)
    for x in (500, 760):
        P.boat(c, x, 580, 120, (14, 14, 16), sail=True)
    c = S.new(0.74)
    c.move_to(P.X0, 720); c.curve_to(200, 600, 700, 660, 1100, 640); c.curve_to(1500, 600, 1900, 560, P.X1, 660); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.lgrad(c, 0, 600, 0, 1300, [(0, (52, 54, 40)), (1, (16, 17, 13))]); c.fill()
    for i in range(14):         # fields sheltered with stones, and houses
        x = -200 + i * 180; P.pebbles(c, x, 800 + (i % 3) * 40, x + 120, 840 + (i % 3) * 40, 26, (60, 60, 54), i, 4, 9)
    for i, x in enumerate([300, 700, 1300, 1700]):
        c.save(); c.translate(x, 780); c.scale(1, 0.4); P.col(c, (22, 22, 18)); c.arc(0, 0, 90, math.pi, 2 * math.pi); c.fill(); c.restore()
        S.glow(x, 770, 90, (190, 112, 52), 0.74, strength=0.28, flicker=0.2)
    for i in range(4):
        P.moai(c, 1500 + i * 70, 664, 90, (40, 42, 40), i)
    S.walker([(100, 900), (1800, 880)], 0.74, h=44, speed=7); S.walker([(1700, 950), (200, 960)], 0.74, h=50, speed=6, start=0.3, load=True)
    c = S.new(1.0); P.ridge(c, 1050, 12, 51, (9, 9, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 500, (22, 22, 14), 44, 4)
    P.label(S, 'no sign of a population crash', 'It found no sign of a sharp population crash', sub='a DNA study of 2024 — disputed by some scholars', y=150)
    P.label(S, 'the catastrophe came from outside', 'slave raiders from Peru', sub='in the 1860s, raiders carried off a third of the people', y=150)


@scene(9, 'By eighteen sixty-eight', cam='in')
def toppled(S):
    P.night(S, 'dusk', yh=600, stars=120, clouds=0.25)
    sea(S, 600, 0.45, (36, 34, 48), (14, 14, 22), 7, shim=(170, 130, 130), y1=720)
    c = S.new(0.74)
    c.move_to(P.X0, 730); c.curve_to(500, 690, 1400, 700, P.X1, 720); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.lgrad(c, 0, 690, 0, 1300, [(0, (40, 44, 38)), (1, (12, 14, 12))]); c.fill()
    ahu(c, 300, 1100, 760, 50, seed=5)
    for i, x in enumerate([380, 620, 880]):        # toppled, face down in front of the platform
        c.save(); c.translate(x, 800 + i * 6); c.rotate(1.5); P.moai(c, 0, 0, 230, (56, 58, 54), i); c.restore()
    ahu(c, 1320, 1900, 740, 46, seed=6)
    for i in range(4):                              # raised again
        P.moai(c, 1400 + i * 140, 696, 220, TUFFM, 10 + i)
    S.set(light=(0.07, 12, (200, 160, 150)))
    c = S.new(1.0); P.ridge(c, 1050, 12, 61, (7, 8, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 500, (16, 20, 16), 44, 9)
    S.drift('mist', 0.6, 560, 700, (150, 120, 130), 0.14, v=(6, 0))
    P.label(S, 'about fifty have been raised again', 'About fifty have since been raised again.', y=150)


# ------------------------------------------------------------------ Chapter 10
@scene(10, None, cam='in')
def map10(S):
    P.chapter_map(S, -74.2, -11.6, 92, (-71.98, -13.51), 'Cusco', 'Chapter Ten', 'The Walls of Sacsayhuamán',
                  'above Cusco, in the Andes of Peru', 'mid-1400s CE', 1438, 1500,
                  places=[(-75.6, -8.6, 'PERU', 28), (-81.0, -13.6, 'Pacific Ocean', 24), (-73.4, -14.6, 'Andes', 20)])


@scene(10, 'The city of Cusco lies in a green valley', cam='right')
def cusco(S):
    P.night(S, 'night', moonpos=(380, 160), r=30, yh=520)
    c = S.new(0.4); P.ridge(c, 420, 150, 3, (30, 38, 52), (22, 28, 38), freq=1 / 600, jag=14)
    for x in (300, 1100, 1900):        # snow on the high peaks
        P.halo(c, x, 330, 120, (120, 130, 140), 0.12)
    c = S.new(0.58); P.ridge(c, 560, 90, 4, (26, 38, 40), (16, 26, 26), freq=1 / 700)
    c = S.new(0.74); f = P.ridge(c, 760, 30, 5, (24, 36, 30), (10, 16, 13), freq=1 / 1500)
    r = random.Random(2)
    for i in range(70):                # the city in the valley
        x = 500 + r.uniform(0, 1200); y = 790 + r.uniform(0, 90); w = r.uniform(26, 50)
        P.block(c, x, y - 20, w, 20, (40, 36, 34), i, j=0.03, tex=False); P.fillp(c, [(x - 4, y - 20), (x + w / 2, y - 34), (x + w + 4, y - 20)], (30, 24, 22))
        if i % 4 == 0:
            S.glow(x + w / 2, y - 8, 40, (190, 116, 54), 0.74, strength=0.34, flicker=0.2)
    c.move_to(-200, 760); c.curve_to(0, 560, 300, 540, 520, 760); P.col(c, (26, 34, 30)); c.fill()              # the hill at the northern edge
    for k in range(3):
        P.line(c, [(40 + k * 20 + i * 44, 690 + k * 24 + (10 if i % 2 else -6)) for i in range(9)], (64, 68, 68), 5)
    c = S.new(1.0); P.ridge(c, 1040, 20, 6, (6, 9, 8), freq=1 / 500); P.grass(c, P.X0, P.X1, 1034, 500, (12, 22, 16), 46, 5)
    S.drift('mist', 0.66, 600, 800, (90, 110, 120), 0.18, v=(5, 0))
    P.label(S, 'Cusco, capital of the Inca', 'This was the capital of the Inca', sub='more than two miles above the sea', y=150)
    P.label(S, 'Sacsayhuamán', 'It is called Sacsayhuamán.', y=150)


def zigzag(c, x0, x1, y, h, seg, rgb, seed, cell=44):
    """One terrace wall running in sharp angles."""
    r = random.Random(seed); x = x0; i = 0
    while x < x1:
        w = seg * r.uniform(0.8, 1.2); lit = i % 2 == 0
        c.save(); P.poly(c, [(x, y - h), (x + w, y - h + (10 if lit else -10)), (x + w, y), (x, y)]); c.clip()
        P.polywall(c, x - 4, y - h - 14, w + 8, h + 28, cell, rgb if lit else P.mix(rgb, (0, 0, 0), 0.4), seed + i, lit=0.3 if lit else 0.1)
        c.restore(); x += w; i += 1


@scene(10, 'What survives today is mostly three great walls', cam='left')
def three_walls(S):
    P.night(S, 'teal', moonpos=(1540, 150), r=32, yh=420)
    c = S.new(0.42); P.ridge(c, 380, 110, 13, (20, 40, 46), (14, 28, 32), freq=1 / 700, jag=12)
    c = S.new(0.6); P.ground(c, 430, (24, 40, 36))
    zigzag(c, P.X0, P.X1, 520, 90, 150, (58, 64, 64), 3, cell=30)
    c = S.new(0.74); P.ground(c, 520, (24, 40, 34), (18, 30, 26))
    zigzag(c, P.X0, P.X1, 700, 150, 230, (66, 72, 72), 5, cell=42)
    S.set(light=(0.09, 12))
    c = S.new(0.88); P.ground(c, 700, (22, 36, 30), (10, 16, 13))
    zigzag(c, P.X0, P.X1, 960, 220, 330, INCA, 7, cell=60)
    P.figure(c, 760, 966, 70, (5, 7, 7)); P.figure(c, 830, 968, 66, (5, 7, 7), flip=True)
    S.set(light=(0.1, 16))
    c = S.new(1.0); P.ridge(c, 1060, 10, 14, (6, 9, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 500, (12, 24, 18), 44, 8)
    P.label(S, 'three zigzag walls', 'What survives today is mostly three great walls', sub='the longest about 1,300 feet from end to end', y=150)


@scene(10, 'But the size is not the thing people remember most.', cam='in')
def polygonal(S):
    c = S.new(0.3); P.sky(c, (6, 10, 16), (6, 10, 16))
    c = S.new(0.74); P.polywall(c, P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0 - 240, 250, INCA, 11, grow=0.7, gap=2.0)
    S.set(light=(0.12, 12))
    c = S.new(0.9); P.ground(c, 1090, (16, 22, 20), (6, 9, 8)); P.figure(c, 1500, 1096, 200, (5, 7, 7))
    c = S.new(1.0); P.grass(c, P.X0, P.X1, 1110, 600, (10, 18, 14), 70, 3); P.ground(c, 1120, (5, 8, 7))
    S.drift('dust', 1.0, 0, 1100, (150, 160, 160), 0.1, v=(3, -1))
    P.label(S, 'no mortar', 'These walls are built without mortar.', sub='every stone shaped to fit its neighbours', x=130, y=980)


@scene(10, 'We know who built it.', cam='right')
def mita(S):
    P.night(S, 'dawn', yh=520, stars=70, clouds=0.25, sun=(300, 530))
    c = S.new(0.42); P.ridge(c, 440, 130, 23, (70, 62, 64), (50, 48, 52), freq=1 / 600, jag=12)
    c = S.new(0.74)
    P.fillp(c, [(P.X0, 900), (600, 860), (1700, 600), (P.X1, 560), (P.X1, P.Y1), (P.X0, P.Y1)], (48, 48, 40))
    P.lgrad(c, 0, 560, 0, 1300, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.6)]); c.rectangle(P.X0, 560, P.X1 - P.X0, 800); c.fill()
    zigzag(c, 1500, P.X1, 620, 110, 200, (64, 68, 68), 3, cell=40)
    c = S.new(0.76)     # a block hauled up the slope with great cables
    c.save(); c.translate(700, 836); c.rotate(-0.232)
    P.fillp(c, [(-150, 0), (170, 0), (190, 14), (-160, 14)], WOOD); P.boulder(c, 10, -60, 290, 130, INCA, 4)
    for k in range(2):
        P.rope(c, [(150, -40 + k * 30), (900, -30 + k * 26)], (110, 90, 60), 3)
        for i in range(13):
            P.figure(c, 240 + i * 52, 6 + k * 34, 62, INK, 'pull', flip=True)
    c.restore()
    S.set(xform=lambda t: (max(0.0, t) * 1.3, -max(0.0, t) * 0.3, 0, 0, 0))
    c = S.new(0.9)
    for i, x in enumerate([180, 340, 520]):
        P.tent(c, x, 1010, 150, 80, (26, 24, 20))
    P.campfire(S, c, 700, 1020, 0.9, s=11, r=170)
    c = S.new(1.0); P.ridge(c, 1060, 10, 24, (9, 9, 8), freq=1 / 600)
    P.label(S, 'the Inca ruler Pachacuti', 'credited to the Inca ruler Pachacuti', sub='mid-1400s, carried on by his successors', y=150)
    P.label(S, 'about 20,000 workers, serving in rotation', 'about twenty thousand workers', sub='reported by a Spanish chronicler in 1553', y=150)


@scene(10, 'And thanks to one patient researcher', cam='out')
def inca_quarry(S):
    P.night(S, 'violet', moonpos=(1500, 160), r=30, yh=480)
    c = S.new(0.42); P.ridge(c, 420, 120, 33, (36, 34, 54), (26, 26, 38), freq=1 / 600, jag=12)
    c = S.new(0.74); P.cliff(c, [(P.X0, 520), (500, 470), (1200, 540), (P.X1, 480), (P.X1, 900), (P.X0, 900)], (62, 60, 62), 3, strata=16)
    P.ground(c, 880, (36, 36, 36), (14, 14, 14))
    for i, (x, w, h) in enumerate([(300, 300, 150), (760, 240, 120), (1200, 360, 170), (1700, 260, 130)]):
        P.boulder(c, x, 880 - h * 0.4, w, h, ANDE, i, n=8)
    P.fillp(c, [(P.X0, 700), (400, 760), (1000, 860), (1000, 880), (400, 790), (P.X0, 730)], (50, 48, 46))       # a slide for the blocks
    S.set(light=(0.09, 12))
    c = S.new(1.0); P.ridge(c, 1000, 10, 34, (9, 9, 10), freq=1 / 600)
    for i, (x, s) in enumerate([(300, 26), (460, 40), (680, 62), (960, 86), (1300, 54), (1560, 34)]):               # hammerstones, egg-sized to twenty pounds
        P.boulder(c, x, 1050 - s * 0.4, s * 2, s * 1.5, (44, 46, 50), 40 + i, n=12)
    S.drift('dust', 1.0, 300, 1000, (150, 150, 170), 0.1, v=(-4, -1))
    P.label(S, 'hammerstones', 'They were hammerstones.', sub='river cobbles, from the size of an egg to nearly twenty pounds', y=150)


@scene(10, 'There was no carving in the usual sense.', cam='in')
def pounding(S):
    c = S.new(0.3); P.sky(c, (8, 10, 14), (22, 24, 26), yh=1100)
    c = S.new(0.55); P.cliff(c, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, 800), (P.X0, 800)], (36, 36, 38), 3, strata=20, lit=0.1); P.ground(c, 800, (26, 26, 26), (10, 10, 10))
    c = S.new(0.78)
    P.stone(c, [(420, 560), (1500, 520), (1560, 980), (380, 1000)], ANDE, 5, lit=0.26)
    r = random.Random(4)
    for i in range(900):        # pit scars, finer toward the edges
        x = r.uniform(430, 1500); y = r.uniform(540, 990); e = min(x - 420, 1500 - x, y - 540, 990 - y)
        s = 1.2 + min(5.0, e / 40.0); P.col(c, (10, 12, 14), 0.35); c.arc(x, y, s, 0, 6.2832); c.fill()
    P.figure(c, 300, 1000, 240, INK, 'bend')
    S.set(light=(0.08, 12, (200, 180, 150)))
    c = S.new(0.8)              # the hammerstone, dropped at an angle and caught again
    P.boulder(c, 760, 430, 130, 100, (40, 42, 46), 9, n=12)
    S.set(xform=lambda t: (22 * math.sin(t * 1.3), 46 * math.cos(t * 1.3), 8 * math.sin(t * 1.3), 760, 430))
    c = S.new(0.78, at='the pits grow finer toward the edges', fade=5)
    P.note(c, 'pounding scars — finer toward the edges', 960, 1040, 23, align='c')
    P.lamp(S, 1300, 420, 0.78, r=460, strength=0.26)
    c = S.new(1.0); P.ground(c, 1100, (7, 7, 7))
    S.drift('dust', 1.0, 0, 1100, (200, 180, 150), 0.14, v=(2, 1))
    P.label(S, 'shaped by pounding', 'The Inca masons shaped their stone by pounding.', sub='one face of a small block dressed in about twenty minutes', y=150)


@scene(10, 'Then he turned to the fit itself', cam='left')
def fitting(S):
    P.night(S, 'night', yh=420, stars=220)
    c = S.new(0.45); P.ridge(c, 380, 100, 43, (24, 34, 48), (16, 24, 34), freq=1 / 700, jag=10)
    c = S.new(0.74); P.ground(c, 900, (30, 34, 32), (12, 14, 13))
    c = S.new(0.76, at='The lower stone was set in place.', fade=4)
    low = [(420, 900), (400, 640), (700, 600), (980, 660), (1260, 610), (1520, 650), (1500, 900)]
    P.stone(c, low, INCA, 5); P.step_no(c, 1, 300, 800); P.note(c, 'the lower stone is set', 300, 850, 22, align='c')
    c = S.new(0.77, at='its outline was marked on the stone beneath', fade=5, until='pounded out a matching bed')
    P.line(c, [(690, 604), (860, 690), (1100, 700), (1270, 612)], (190, 170, 120), 3, 0.8, dash=[7, 8]); P.step_no(c, 2, 1660, 560); P.note(c, 'the outline is marked', 1700, 610, 22, align='c')
    c = S.new(0.77, at='pounded out a matching bed', fade=7)
    P.fillp(c, [(696, 596), (860, 690), (1100, 700), (1264, 606), (1264, 590), (696, 580)], (12, 14, 16))
    P.step_no(c, 3, 1660, 700); P.note(c, 'a matching bed is pounded out', 1700, 750, 22, align='c')
    t0 = S.time('and tried the fit again')
    c = S.new(0.78, at='The next stone was brought up', fade=4)
    up = [(700, 330), (1260, 340), (1264, 606), (1100, 700), (860, 690), (696, 596)]
    P.stone(c, up, (78, 82, 84), 8)
    S.set(xform=lambda t, t0=t0: (0, -130 + 130 * E.smooth((t - t0 - 2) / 16.0) - 40 * math.sin(min(1.0, max(0.0, (t - t0 + 30) / 28.0)) * math.pi), 0, 0, 0))
    c = S.new(0.76)
    P.figure(c, 540, 906, 110, INK, 'push'); P.figure(c, 1420, 906, 110, INK, 'push', flip=True); P.log(c, 600, 880, 720, 640, 5); P.log(c, 1360, 880, 1250, 640, 5)
    c = S.new(1.0); P.ridge(c, 1060, 10, 44, (6, 8, 8), freq=1 / 600)
    P.label(S, 'fitted by trial and error', 'it was done by trial and error', sub='one stone fitted to another in about ninety minutes', y=1000)


@scene(10, 'What remains unexplained is narrower', cam='out')
def giant(S):
    P.night(S, 'dusk', yh=480, stars=120, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 420, 120, 53, (52, 44, 56), (36, 32, 42), freq=1 / 600, jag=12)
    c = S.new(0.74); P.ground(c, 860, (38, 40, 36), (14, 15, 13))
    P.polywall(c, 1200, 560, 1300, 300, 110, (62, 66, 66), 5)
    P.fillp(c, [(P.X0, 860), (300, 860), (1200, 560), (1200, 860)], (46, 44, 38))          # earthen ramp
    c = S.new(0.76)
    P.stone(c, [(420, 420), (900, 380), (1060, 520), (1020, 760), (480, 800), (360, 620)], INCA, 7)       # a block of a hundred tons or more
    for i in range(5):
        P.roller(c, 500 + i * 110, 800 - i * 22, 16)
    for i in range(14):
        P.figure(c, 1240 + (i % 7) * 50, 560 - 2 + (i // 7) * 0, 50, INK, 'pull', flip=True)
    P.rope(c, [(1040, 560), (1600, 540)], (120, 100, 70), 3)
    for (x, y) in [(330, 860), (400, 866), (1100, 600)]:
        P.figure(c, x, y, 56, INK, 'push')
    c = S.new(0.76, at='But exactly how a stone of a hundred tons or more was raised', fade=6)
    P.poly(c, [(1210, 300), (1690, 260), (1850, 400), (1810, 556), (1270, 558), (1150, 480)]); P.col(c, (190, 180, 150), 0.5); c.set_line_width(2.5); c.set_dash([10, 10]); c.stroke(); c.set_dash([])
    P.note(c, 'raised, held, tested and set — not yet demonstrated', 1500, 230, 23, align='c')
    S.set(light=None)
    c = S.new(1.0); P.ridge(c, 1060, 10, 54, (8, 8, 8), freq=1 / 600)
    S.drift('dust', 1.0, 300, 1000, (200, 160, 140), 0.1, v=(4, -1))
    P.label(S, 'the largest stones', 'the handling of the largest stones was something he had not solved', sub='routes and ramps are known; the last steps are not', y=1000)


@scene(10, 'The walls we see are only a part', cam='right')
def towers(S):
    P.night(S, 'deep', moonpos=(420, 150), r=34, crescent=0.3, yh=520)
    c = S.new(0.42); P.ridge(c, 470, 100, 63, (16, 22, 32), (10, 14, 20), freq=1 / 700, jag=10)
    c = S.new(0.74)
    c.move_to(P.X0, 760); c.curve_to(400, 560, 1500, 540, P.X1, 740); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.lgrad(c, 0, 560, 0, 1300, [(0, (30, 36, 34)), (1, (10, 13, 12))]); c.fill()
    zigzag(c, 100, 1900, 800, 120, 210, (56, 60, 62), 3, cell=44)
    S.set(light=(0.09, 12))
    c = S.new(0.74, at='There were towers on the hilltop', fade=7)
    for (x, w, h, rnd) in [(960, 240, 260, True), (600, 150, 150, False), (1320, 150, 140, False)]:
        P.col(c, (150, 160, 160), 0.5); c.set_line_width(2); c.set_dash([8, 8])
        c.rectangle(x - w / 2, 590 - h, w, h); c.stroke()
        if rnd:
            for k in range(1, 4):
                c.move_to(x - w / 2, 590 - h * k / 4); c.line_to(x + w / 2, 590 - h * k / 4); c.stroke()
        c.set_dash([])
    P.note(c, 'towers and buildings, taken down after the conquest', 960, 290, 23, align='c')
    c = S.new(0.9)
    for i in range(5):
        S.walker([(1500 - i * 120, 900 + i * 14), (2300, 1020)], 0.9, h=46, speed=6, start=i * 0.17, load=True)
    c = S.new(1.0); P.ridge(c, 1060, 10, 64, (6, 7, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 400, (12, 18, 16), 40, 4)


@scene(10, 'Each year, at the winter solstice', cam='in')
def inti(S):
    P.night(S, 'amber', yh=500, stars=70, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 440, 120, 73, (66, 54, 52), (46, 40, 42), freq=1 / 600, jag=12)
    c = S.new(0.72); P.ground(c, 560, (40, 42, 34)); zigzag(c, P.X0, P.X1, 720, 190, 300, (70, 70, 66), 5, cell=58)
    S.set(light=(0.06, 12, (200, 160, 120)))
    c = S.new(0.86); P.ground(c, 720, (42, 44, 32), (14, 15, 11))
    r = random.Random(6)
    for i in range(90):         # the crowd on the grass
        x = r.uniform(-300, 2200); y = 800 + r.uniform(0, 150); P.figure(c, x, y, 40 + (y - 800) * 0.2, (10, 9, 8), 'stand', flip=r.random() < 0.5)
    for x in (500, 960, 1420):
        P.campfire(S, c, x, 800, 0.86, s=13, r=220, strength=0.4)
    c = S.new(1.0); P.ridge(c, 1060, 10, 74, (9, 8, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 500, (20, 20, 14), 44, 6)
    S.drift('cloud', 0.9, 420, 800, (150, 120, 90), 0.08, v=(4, -1.5))
    P.label(S, 'the festival of the sun', 'the festival of the sun is held again', y=150)


@scene(10, 'Others have tried to fill the gap.', cam='up')
def lowering(S):
    P.night(S, 'teal', yh=420, stars=200)
    c = S.new(0.45); P.ridge(c, 380, 100, 83, (20, 40, 46), (14, 28, 32), freq=1 / 700, jag=10)
    c = S.new(0.74); P.ground(c, 900, (26, 36, 32), (10, 14, 13))
    P.polywall(c, 300, 640, 500, 260, 120, (62, 66, 66), 3); P.polywall(c, 1180, 640, 500, 260, 120, (60, 64, 64), 4)
    c = S.new(0.76, at='lowered into position on stacks of logs', fade=6)
    for k in range(4):
        for j in range(4):
            P.roller(c, 860 + j * 88, 880 - k * 40, 19)
    t0 = S.time('lowered into position on stacks of logs')
    c = S.new(0.78)
    P.stone(c, [(810, 420), (1170, 400), (1190, 560), (1160, 720), (840, 730), (800, 580)], INCA, 6)
    S.set(xform=lambda t, t0=t0: (0, 26 * E.smooth((t - t0) / 40.0), 0, 0, 0))
    c = S.new(0.76)
    P.figure(c, 720, 640, 70, INK, 'push'); P.figure(c, 1270, 640, 70, INK, 'push', flip=True); P.log(c, 740, 620, 830, 700, 4); P.log(c, 1250, 620, 1170, 700, 4)
    P.note(c, 'one proposal: shape the block first, then lower it on stacked logs', 960, 1000, 23, align='c')
    c = S.new(1.0); P.ridge(c, 1070, 10, 84, (6, 9, 8), freq=1 / 600)
    S.drift('dust', 1.0, 300, 1000, (150, 160, 160), 0.1, v=(-4, -1))
    P.label(S, 'tested, with only limited success', 'His experiments had only limited success.', y=150)
