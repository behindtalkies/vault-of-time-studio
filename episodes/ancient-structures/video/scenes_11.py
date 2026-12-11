# Chapter 11: What the builders shared.
import math, random
INK = (9, 13, 17); WOOD = (58, 44, 30); ST = (70, 76, 78)


@scene(11, None, cam='in', amt=0.1)
def map11(S):
    sites = [(38.92, 37.22), (-1.83, 51.18), (31.13, 29.98), (34.73, 38.37), (-75.13, -14.74), (35.44, 30.33), (36.2, 34.0), (12.48, 41.9), (-109.37, -27.12), (-71.98, -13.51)]
    P.chapter_map(S, -34, 14, 9.3, sites[0], '', 'Chapter Eleven', 'What the Builders Shared',
                  'ten places, across most of the world', 'c. 9600 BCE – 1500 CE', -9600, 1500,
                  places=[(-35, 28, 'Atlantic Ocean', 22), (-125, -5, 'Pacific Ocean', 22)], extra=[(a, b, '') for a, b in sites[1:]])


@scene(11, 'It is often said that structures like these', cam='right')
def evidence(S):
    c = S.new(0.3); P.sky(c, (10, 9, 9), (22, 18, 15), yh=1100)
    c = S.new(0.55); P.lgrad(c, 0, 0, 0, 1000, [(0, (30, 26, 22)), (1, (20, 17, 14))]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    for i in range(30):
        P.line(c, [(P.X0, -200 + i * 54), (P.X1, -190 + i * 54)], (0, 0, 0), 2, 0.12)
    c = S.new(0.78)     # the tools, laid out on a cloth
    P.fillp(c, [(150, 380), (1780, 360), (1820, 860), (120, 880)], (56, 48, 38)); P.speckle(c, 150, 370, 1800, 870, 500, (30, 24, 18), 0.3, 3, 2)
    x = 300; P.stone(c, [(x - 70, 600), (x - 10, 520), (x + 90, 590), (x + 10, 660)], (52, 50, 48), 1, tex=False, lit=0.4); P.note(c, 'flint point', x, 760, 22, align='c')
    x = 620; c.move_to(x - 90, 660); c.curve_to(x - 40, 560, x + 40, 540, x + 100, 520); P.col(c, (120, 108, 86)); c.set_line_width(16); c.stroke(); P.line(c, [(x - 10, 590), (x + 20, 500)], (120, 108, 86), 12); P.note(c, 'antler pick', x, 760, 22, align='c')
    x = 940; P.fillp(c, [(x - 110, 590), (x + 80, 580), (x + 84, 600), (x - 106, 612)], (112, 74, 44)); P.fillp(c, [(x + 80, 574), (x + 120, 590), (x + 84, 606)], (128, 86, 50)); P.note(c, 'copper chisel', x, 760, 22, align='c')
    x = 1260; P.boulder(c, x, 600, 150, 120, (44, 46, 50), 4, n=12); P.note(c, 'hammerstone', x, 760, 22, align='c')
    x = 1580; P.fillp(c, [(x - 110, 560), (x + 110, 552), (x + 110, 640), (x - 110, 650)], (104, 92, 64))
    for k in range(6):
        P.line(c, [(x - 90, 576 + k * 12), (x + 90, 570 + k * 12)], (50, 40, 26), 1.3, 0.6)
    P.note(c, 'a working diary', x, 760, 22, align='c')
    P.lamp(S, 960, 560, 0.78, r=760, strength=0.3)
    c = S.new(1.0); P.rgrad(c, 960, 600, 600, 1700, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.8)]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    S.drift('dust', 1.0, 0, 1100, (200, 170, 130), 0.14, v=(3, -1))
    P.label(S, 'a great deal is known', 'In every case, a great deal is known.', sub='the builders, the quarries, the tools', y=1000)


@scene(11, 'What remains unknown is real', cam='left')
def unknown_step(S):
    P.night(S, 'deep', moonpos=(1500, 180), r=30, crescent=0.3, yh=640)
    c = S.new(0.42); P.ridge(c, 600, 60, 3, (16, 22, 32), (10, 14, 20), freq=1 / 900)
    c = S.new(0.74); P.ground(c, 680, (22, 28, 30), (9, 11, 12))
    P.stone(c, [(760, 760), (1120, 730), (1190, 800), (1170, 880), (790, 900), (740, 830)], ST, 5)
    P.line(c, [(P.X0, 860), (300, 820), (700, 850)], (170, 170, 150), 2.5, 0.4, dash=[10, 14])
    c.move_to(1200, 820); c.curve_to(1500, 760, 1700, 700, 1900, 560); P.col(c, (170, 170, 150), 0.4); c.set_line_width(2.5); c.set_dash([10, 14]); c.stroke(); c.set_dash([])
    S.set(light=(0.1, 12))
    S.drift('mist', 0.8, 620, 980, (80, 100, 120), 0.26, v=(6, 0))
    c = S.new(1.0); P.ridge(c, 1050, 12, 4, (5, 7, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 400, (10, 16, 18), 40, 3)
    P.label(S, 'usually one particular step', 'It is usually one particular step.', sub='gaps in the record — not in what people could do', y=150)


@scene(11, 'The first is time.', cam='in')
def time_(S):
    c = S.new(0.22); P.sky(c, (5, 8, 16), (18, 28, 40), yh=760)
    c2 = S.new(0.23)        # star trails: long arcs about the pole
    r = random.Random(4)
    for i in range(170):
        rad = r.uniform(60, 1700); a0 = r.uniform(0, 6.28); P.col(c2, (150, 150, 140), r.uniform(0.08, 0.3)); c2.set_line_width(1.2)
        c2.arc(960, 250, rad, a0, a0 + r.uniform(0.3, 0.6)); c2.stroke()
    S.set(xform=lambda t: (0, 0, t * 0.12, 960, 250))
    c = S.new(0.5); P.ridge(c, 720, 40, 5, (18, 28, 34), (10, 16, 20), freq=1 / 1000)
    c = S.new(0.76); P.ground(c, 800, (22, 30, 30), (9, 12, 12))
    for i in range(7):          # a wall rising unevenly, generation by generation
        h = [60, 120, 190, 260, 190, 110, 50][i]
        P.coursed(c, 380 + i * 170, 800 - h, 168, h, 46, (62, 68, 68), i, lmin=1.4, lmax=2.6)
    for (x, y) in [(560, 680), (900, 540), (1400, 750)]:
        P.figure(c, x, y, 50, INK, 'bend')
    S.set(light=(0.08, 10))
    c = S.new(1.0); P.ridge(c, 1050, 12, 6, (5, 7, 8), freq=1 / 600)
    P.label(S, 'time', 'The first is time.', sub='begun by people who knew they would not see it finished', y=1000)


@scene(11, 'The second is organisation.', cam='right')
def organisation(S):
    P.night(S, 'dawn', yh=600, stars=60, clouds=0.25, sun=(1700, 610))
    c = S.new(0.42); P.ridge(c, 570, 40, 13, (70, 62, 60), (48, 46, 48), freq=1 / 1000)
    c = S.new(0.74); P.ground(c, 660, (44, 42, 36), (16, 15, 13))
    c = S.new(0.76)
    P.fillp(c, [(120, 806), (520, 806), (540, 790), (540, 822), (110, 822)], WOOD); P.block(c, 170, 690, 320, 110, ST, 5, j=0.03)
    for row in range(3):
        P.rope(c, [(540, 790 + row * 8), (1900, 760 + row * 40)], (120, 104, 76), 2.4)
        for i in range(22):
            P.figure(c, 640 + i * 58 + row * 18, 800 + row * 44 - i * 1.2, 64 + row * 8, INK, 'pull', flip=True)
    S.set(xform=lambda t: (t * 1.4, 0, 0, 0, 0))
    c = S.new(0.9)
    for i, x in enumerate([300, 520]):
        P.jar(c, x, 1010, 90, (70, 48, 34))
    P.campfire(S, c, 420, 1020, 0.9, s=11, r=170); P.figure(c, 360, 1024, 60, (8, 8, 8), 'bend')
    c = S.new(1.0); P.ridge(c, 1060, 10, 14, (9, 8, 7), freq=1 / 600)
    S.drift('dust', 1.0, 300, 1000, (200, 170, 130), 0.12, v=(-5, -1))
    P.label(S, 'organisation', 'The second is organisation.', sub='hundreds of people pulling in the same direction, fed and counted', y=150)


@scene(11, 'The third is skill.', cam='up')
def skill(S):
    c = S.new(0.3); P.sky(c, (10, 10, 12), (20, 19, 18), yh=1100)
    c = S.new(0.6)
    P.stone(c, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, P.Y1), (P.X0, P.Y1)], (62, 62, 58), 3, lit=0.15)
    for i in range(26):         # the grain of the limestone bed
        y = -200 + i * 60; c.move_to(P.X0, y)
        for x in range(P.X0, P.X1 + 100, 100):
            c.line_to(x, y + 10 * math.sin(x / 190.0 + i))
        P.col(c, (0, 0, 0), 0.14); c.set_line_width(3); c.stroke()
    r = random.Random(5)
    for i in range(46):         # neat rows of chisel marks
        for j in range(9):
            x = 300 + i * 30 + (j % 2) * 15; y = 260 + j * 60; P.line(c, [(x, y), (x + 9, y + 36)], (14, 14, 14), 4, 0.45)
    c = S.new(0.8)
    P.fillp(c, [(1100, 330), (1500, 60), (1530, 100), (1130, 370)], (112, 74, 44)); P.fillp(c, [(1100, 330), (1082, 372), (1130, 370)], (128, 86, 50))     # chisel
    c.save(); c.translate(1640, -40); c.rotate(0.6); P.block(c, -90, -60, 180, 120, (60, 46, 30), 4, j=0.05); P.line(c, [(0, 60), (0, 420)], WOOD, 26); c.restore()   # wooden mallet
    S.set(xform=lambda t: (4 * math.sin(t * 0.8), 6 * math.sin(t * 0.8), 0, 0, 0))
    P.lamp(S, 700, 420, 0.8, r=700, strength=0.26)
    c = S.new(1.0); P.rgrad(c, 960, 540, 500, 1700, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.8)]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    S.drift('dust', 1.0, 0, 1100, (200, 180, 150), 0.16, v=(2, 2))
    P.label(S, 'skill', 'The third is skill.', sub='knowledge that lives in the hands, and is rarely written down', y=1000)


@scene(11, 'And the fourth, perhaps, is care.', cam='in')
def care(S):
    c = S.new(0.3); P.sky(c, (6, 10, 14), (6, 10, 14))
    c = S.new(0.74)
    seam = [(1010, -270), (980, 100), (1040, 380), (960, 640), (1000, 900), (950, 1350)]
    P.stone(c, [(P.X0, P.Y0)] + seam + [(P.X0, P.Y1)], (70, 76, 78), 3, lit=0.3)
    P.stone(c, seam + [(P.X1, P.Y1), (P.X1, P.Y0)], (64, 70, 74), 4, lit=0.22)
    r = random.Random(6)
    for i in range(2600):       # pounding scars, finer toward the seam
        x = r.uniform(P.X0, P.X1); y = r.uniform(P.Y0, P.Y1); d = abs(x - 990); s = 0.8 + min(5, d / 150.0)
        P.col(c, (8, 10, 12), 0.3); c.arc(x, y, s, 0, 6.2832); c.fill()
    P.line(c, seam, (4, 6, 8), 2.2, 0.95)
    S.set(light=(0.14, 12))
    c = S.new(1.0); P.rgrad(c, 960, 540, 500, 1700, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.8)]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    S.drift('dust', 1.0, 0, 1100, (150, 170, 180), 0.1, v=(2, 1))
    P.label(S, 'care', 'And the fourth, perhaps, is care.', sub='an edge worked until the seam nearly disappears', y=1000)


@scene(11, 'So if there is one thing to carry with you', cam='left')
def decided(S):
    P.night(S, 'dusk', yh=620, stars=110, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 560, 90, 23, (52, 44, 56), (36, 32, 42), freq=1 / 800)
    c = S.new(0.74); P.ground(c, 700, (40, 40, 38), (14, 14, 13))
    P.stone(c, [(700, 760), (780, 420), (1200, 360), (1560, 470), (1620, 760)], ST, 5)        # a block the size of a house
    for i, (x, ps, fl) in enumerate([(380, 'stand', False), (450, 'stand', False), (520, 'stand', True), (300, 'stand', False), (590, 'stand', False)]):
        P.figure(c, x, 772 + (i % 2) * 8, 84, INK, ps, flip=fl)
    S.set(light=(0.07, 12, (200, 160, 150)))
    c = S.new(1.0); P.ridge(c, 1050, 12, 24, (8, 8, 9), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 400, (16, 16, 18), 40, 5)
    S.drift('mist', 0.8, 660, 900, (140, 110, 130), 0.14, v=(5, 0))
    P.label(S, 'fewer tools, and far more patience', 'They had fewer tools and far more patience.', y=150)


@scene(11, 'Most of them are nameless now.', cam='out')
def nameless(S):
    P.night(S, 'night', moonpos=(380, 170), r=30, yh=640)
    c = S.new(0.42); P.ridge(c, 600, 50, 33, (22, 32, 46), (14, 22, 32), freq=1 / 900)
    c = S.new(0.6); P.ground(c, 650, (20, 28, 30))
    r = random.Random(7)
    for i in range(60):         # far fires across the plain
        S.glow(r.uniform(-400, 2300), 664 + r.uniform(0, 60), r.uniform(14, 30), (200, 130, 60), 0.6, strength=0.4, flicker=0.3, rate=0.8)
    c = S.new(0.8); P.ground(c, 740, (22, 28, 28), (9, 11, 11))
    for i, (x, y, s) in enumerate([(300, 860, 1.0), (760, 900, 1.2), (1240, 850, 0.9), (1660, 910, 1.15)]):
        P.tent(c, x - 130 * s, y, 170 * s, 100 * s, (26, 26, 24)); P.campfire(S, c, x, y + 6, 0.8, s=11 * s, r=190 * s)
        for k in range(4):
            a = 0.4 + k * 0.7; P.figure(c, x + 100 * s * math.cos(a), y + 10 + 24 * s * math.sin(a), 56 * s, (7, 8, 8), 'bend' if k % 2 else 'stand', flip=math.cos(a) > 0)
    c = S.new(1.0); P.ridge(c, 1060, 10, 34, (5, 7, 8), freq=1 / 600)
    S.drift('cloud', 0.9, 500, 860, (110, 110, 110), 0.07, v=(4, -1.5))
    P.label(S, 'quarrymen, rope-makers, carriers of water, cooks', 'the quarrymen and rope-makers', y=150)


@scene(11, 'The places themselves are quiet at this hour.', cam='right')
def quiet_a(S):
    P.night(S, 'deep', yh=700, stars=560)
    c = S.new(0.42); P.ridge(c, 680, 30, 43, (14, 20, 28), (10, 14, 20), freq=1 / 1400)
    c = S.new(0.74); P.ground(c, 740, (16, 24, 22), (7, 10, 9))
    c.move_to(200, 760); c.curve_to(400, 640, 800, 640, 1000, 760); P.col(c, (20, 26, 26)); c.fill()               # the hill, under its shelter roof
    c.move_to(330, 700); c.curve_to(500, 610, 700, 610, 870, 700); P.col(c, (40, 46, 48), 0.8); c.set_line_width(5); c.stroke()
    for x in (360, 480, 600, 720, 840):
        P.line(c, [(x, 704 - 60 * math.sin((x - 330) / 540 * math.pi)), (x, 740)], (30, 36, 38), 3)
    for i, x in enumerate([1300, 1380, 1470, 1570, 1660]):      # stones on the plain
        P.block(c, x, 700 - (i % 2) * 20, 40, 70 + (i % 2) * 20, (26, 32, 34), i, j=0.08)
    P.block(c, 1290, 668, 130, 22, (28, 34, 36), 9, j=0.08)
    c = S.new(1.0); P.ridge(c, 1040, 14, 44, (4, 6, 6), freq=1 / 600); P.grass(c, P.X0, P.X1, 1034, 900, (9, 16, 14), 60, 3)
    S.drift('mist', 0.8, 700, 900, (60, 80, 90), 0.2, v=(8, 0))


@scene(11, 'At Giza, the desert has cooled', cam='left')
def quiet_b(S):
    P.night(S, 'night', moonpos=(1560, 220), r=44, yh=700)
    c = S.new(0.42); P.ridge(c, 690, 12, 53, (20, 28, 40), (14, 20, 28), freq=1 / 2000)
    P.pyramid(c, 500, 694, 300, 180, (22, 28, 38), (14, 18, 26)); P.pyramid(c, 760, 694, 180, 110, (20, 26, 36), (14, 18, 26))
    c = S.new(0.6); d = P.ridge(c, 760, 30, 54, (26, 30, 36), (12, 14, 17), freq=1 / 700)
    S.set(light=(0.08, 10))
    c = S.new(0.8); P.ridge(c, 880, 40, 55, (18, 20, 24), (8, 9, 11), freq=1 / 600)
    for k in range(4):          # pale lines, lying under the moon
        P.line(c, [(P.X0 + k * 300, 1350), (700 + k * 260, 900)], (90, 94, 92), 3, 0.35)
    c = S.new(1.0); P.ridge(c, 1040, 20, 56, (5, 6, 8), freq=1 / 500)
    S.drift('sand', 0.9, 780, 1000, (90, 100, 110), 0.12, v=(-12, 0))


@scene(11, 'On Rapa Nui, the surf breaks', cam='in')
def quiet_c(S):
    P.night(S, 'teal', moonpos=(960, 200), r=38, yh=600)
    c = S.new(0.45); P.ground(c, 600, (12, 34, 40), (6, 18, 22))
    P.shimmer(S, 0.45, [(P.X0, 604), (P.X1, 604), (P.X1, 800), (P.X0, 800)], n=260, seed=8, color=(120, 160, 160), amax=0.35)
    c = S.new(0.62)             # lines of surf, slowly coming in
    for k in range(4):
        y = 700 + k * 26; c.move_to(P.X0, y)
        for x in range(P.X0, P.X1 + 80, 80):
            c.line_to(x, y + 5 * math.sin(x / 150.0 + k))
        P.col(c, (130, 160, 160), 0.22); c.set_line_width(4); c.stroke()
    S.set(xform=lambda t: (12 * math.sin(t * 0.25), 7 * math.sin(t * 0.25), 0, 0, 0))
    c = S.new(0.84)
    c.move_to(P.X0, 800); c.curve_to(500, 760, 1400, 770, P.X1, 790); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); P.col(c, (8, 12, 12)); c.fill()
    for i in range(6):          # seen from behind: they stand with their backs to the sea
        x = 480 + i * 190; h = 300 + (i * 41) % 70; w = h * 0.36
        P.fillp(c, [(x - w * 0.62, 790), (x - w * 0.56, 790 - h * 0.5), (x - w * 0.42, 790 - h * 0.56), (x - w * 0.44, 790 - h * 0.93), (x - w * 0.3, 790 - h),
                    (x + w * 0.3, 790 - h), (x + w * 0.44, 790 - h * 0.93), (x + w * 0.42, 790 - h * 0.56), (x + w * 0.56, 790 - h * 0.5), (x + w * 0.62, 790)], (7, 10, 11))
    c = S.new(1.0); P.ridge(c, 1050, 12, 63, (4, 6, 6), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 600, (8, 14, 12), 50, 3)
    S.drift('mist', 0.7, 560, 720, (90, 130, 130), 0.16, v=(6, 0))


@scene(11, 'They have all stood through a great many nights', cam='out', amt=0.1)
def restwell(S):
    c = S.new(0.22); P.sky(c, (4, 6, 12), (14, 22, 34), yh=900); S.stars(n=760, pole=(960, 200), speed=0.2, ymax=880)
    S.drift('cloud', 0.3, -200, 800, (60, 76, 96), 0.16, v=(4, 0))
    c = S.new(0.6); P.ridge(c, 900, 40, 73, (10, 15, 21), (6, 9, 12), freq=1 / 1100)
    c = S.new(1.0); P.ridge(c, 1010, 20, 74, (3, 5, 6), freq=1 / 700)
    S.drift('mist', 0.8, 840, 1040, (50, 66, 80), 0.2, v=(5, 0))
    c = S.new(0, at='Thank you for spending this time', fade=4, screen=True)
    P.text(c, 'VAULT OF TIME', 960, 500, 24, (150, 158, 150), 0.75, spacing=10, align='c')
    P.text(c, 'Rest well.', 960, 560, 46, P.TEXT, 0.85, italic=True, align='c')
