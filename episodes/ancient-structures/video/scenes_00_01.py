# Welcome + Chapter 1: Gobekli Tepe.   (scene, P, E are injected by video.py)
import math, random
ST = (72, 82, 84)       # moonlit limestone
STD = (44, 52, 56)
EARTH = (30, 34, 34)
INK = (9, 13, 17)


@scene(0, None, cam='in')
def welcome(S):
    P.night(S, 'night', moonpos=(1420, 210), r=30, crescent=0.35, yh=780)
    c = S.new(0.45); P.ridge(c, 700, 70, 3, (22, 36, 48), (14, 24, 32), freq=1 / 900)
    c = S.new(0.7); f = P.ridge(c, 800, 40, 5, (14, 22, 28), (8, 13, 17), freq=1 / 1100)
    for i, x in enumerate([640, 720, 810, 905, 990, 1080, 1170]):
        P.block(c, x, f(x) - 60 - (i % 3) * 14, 26, 70 + (i % 3) * 14, (20, 30, 36), i, j=0.08)
    S.drift('mist', 0.8, 640, 900, (70, 96, 108), 0.2, v=(6, 0))
    c = S.new(1.0); P.ridge(c, 960, 30, 9, (7, 11, 14), freq=1 / 800); P.grass(c, P.X0, P.X1, 955, 500, (16, 24, 26), 26, 4)
    c = S.new(0, at=-3.5, fade=3.0, screen=True)
    P.text(c, 'VAULT OF TIME', 960, 430, 24, (160, 168, 158), 0.8, spacing=10, align='c')
    P.text(c, 'Ancient Structures We Still Can’t Explain', 960, 500, 50, P.TEXT, 0.9, align='c')
    P.text(c, 'a documentary for sleep', 960, 548, 26, (160, 166, 152), 0.8, italic=True, align='c')


@scene(0, 'So get comfortable.', cam='right')
def comfortable(S):
    P.night(S, 'teal', moonpos=(560, 250), r=40, yh=700)
    c = S.new(0.45); P.ridge(c, 640, 90, 12, (20, 40, 48), (12, 28, 34), freq=1 / 800)
    c = S.new(0.7); P.ground(c, 700, (14, 34, 42), (6, 14, 18))
    for i in range(26):   # calm water streaks
        y = 715 + i * 22; w = 60 + i * 26
        P.line(c, [(560 - w + (i * 37) % 90, y), (560 + w - (i * 53) % 80, y)], (110, 140, 140), 2.2, 0.10 + 0.004 * i)
    S.set(light=(0.10, 14))
    S.drift('mist', 0.75, 600, 780, (80, 110, 116), 0.22, v=(-5, 0))
    c = S.new(1.0); f = P.ridge(c, 990, 26, 21, (6, 10, 12), freq=1 / 600)
    P.grass(c, P.X0, P.X1, 985, 700, (14, 24, 24), 44, 2)


@scene(1, None, cam='in')
def map1(S):
    P.chapter_map(S, 37.5, 38.2, 105, (38.92, 37.22), 'Göbekli Tepe', 'Chapter One', 'Göbekli Tepe',
                  'near Şanlıurfa, south-eastern Turkey', 'c. 9600 – 8200 BCE', -9600, -8200,
                  places=[(33.0, 39.6, 'ANATOLIA', 30), (33.5, 35.3, 'Mediterranean Sea', 24), (35.5, 43.0, 'Black Sea', 24),
                          (41.5, 35.4, 'Upper Mesopotamia', 22)])


@scene(1, 'For a long time, nobody thought much of it.', cam='left')
def hill1963(S):
    P.night(S, 'dusk', yh=720, stars=160, clouds=0.3)
    c = S.new(0.45); P.ridge(c, 650, 60, 31, (40, 40, 52), (26, 30, 38), freq=1 / 1000)
    c = S.new(0.7)
    # the low rounded hill
    c.move_to(P.X0, 800); c.curve_to(300, 760, 620, 520, 1000, 500); c.curve_to(1400, 510, 1700, 760, P.X1, 790)
    c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path()
    P.lgrad(c, 0, 500, 0, 1100, [(0, (46, 46, 44)), (1, (20, 24, 24))]); c.fill()
    r = random.Random(4)
    for i in range(9):      # worn limestone tops showing through the soil
        x = 720 + i * 62 + r.uniform(-14, 14); y = 512 + abs(i - 4) * 9 + r.uniform(-4, 8)
        P.block(c, x, y - 14 - r.uniform(0, 12), 30 + r.uniform(0, 26), 26, ST, i, j=0.18)
    P.grass(c, 300, 1700, 560, 260, (36, 40, 34), 16, 3, yj=60)
    S.set(light=(0.07, 16))
    c = S.new(1.0); P.ridge(c, 930, 24, 8, (12, 14, 14), (6, 8, 9), freq=1 / 500)
    r = random.Random(9)
    for i in range(46):     # flint tools on the surface
        x, y = r.uniform(-300, 2200), r.uniform(950, 1120); s = r.uniform(8, 20)
        a = r.uniform(0, 3.1)
        P.stone(c, [(x, y - s * 0.5), (x + s * 0.7 * math.cos(a) + s * 0.4, y), (x + s * 0.2, y + s * 0.45), (x - s * 0.6, y + s * 0.1)],
                (58, 54, 50), i, tex=False, lit=0.4)
    P.grass(c, P.X0, P.X1, 940, 420, (22, 26, 22), 38, 5, yj=14)
    S.drift('dust', 1.0, 300, 1100, (150, 140, 120), 0.16, v=(7, -1.5))
    P.label(S, 'a survey in 1963', 'In nineteen sixty-three', sub='worn limestone and flint tools on the surface')
    P.label(S, 'excavation begins, 1995', 'Digging began the following year')


@scene(1, 'Picture a ring of stone', cam='out')
def enclosure(S):
    P.night(S, 'night', moonpos=(380, 170), r=36, yh=640)
    c = S.new(0.45); P.ridge(c, 600, 50, 44, (24, 38, 50), (16, 26, 34), freq=1 / 1200)
    c = S.new(0.72); P.ground(c, 640, (30, 38, 40), (14, 18, 20))
    P.ring(c, 960, 760, 560, 150, 7, 170, 34, math.pi * 1.02, math.pi * 1.98, ST, 10)
    # two central pillars, taller
    P.tpillar(c, 860, 800, 300, 52, (84, 94, 94), 71); P.tpillar(c, 1075, 806, 310, 54, (80, 90, 92), 72)
    P.col(c, (0, 0, 0), 0.3); c.save(); c.translate(960, 815); c.scale(1, 0.16); c.arc(0, 0, 300, 0, 6.2832); c.fill(); c.restore()
    S.set(light=(0.11, 22))
    c = S.new(0.9)
    P.ring(c, 960, 770, 590, 165, 6, 215, 42, math.pi * 0.08, math.pi * 0.92, (40, 48, 52), 30)
    c = S.new(1.0); P.ridge(c, 1010, 20, 77, (6, 9, 11), freq=1 / 700)
    P.figure(c, 300, 1012, 62, (5, 8, 10)); P.grass(c, P.X0, P.X1, 1008, 300, (14, 20, 20), 30, 6)
    S.drift('dust', 1.0, 200, 1000, (140, 150, 150), 0.13, v=(5, -1))
    P.label(S, 'T-shaped pillars', 'each shaped like a capital letter T', sub='each cut from a single piece of limestone')
    P.label(S, 'up to 18 feet tall', 'The largest reach about eighteen feet')
    P.label(S, 'four enclosures uncovered — at least twenty in all', 'Four of these great enclosures', hold=9)


def relief(c, kind, x, y, s, base):
    """Simple raised animal figure on a pillar face."""
    for dx, dy, cl, a in [(2.5, 3.5, (0, 0, 0), 0.5), (-1.5, -2, (190, 200, 196), 0.35), (0, 0, P.mix(base, (200, 205, 200), 0.16), 1)]:
        c.save(); c.translate(x + dx, y + dy); c.scale(s, s); P.col(c, cl, a)
        if kind == 'fox':
            c.move_to(-60, 0); c.curve_to(-40, -34, 30, -34, 46, -10); c.line_to(78, -16); c.line_to(64, 2); c.curve_to(40, 16, -30, 18, -60, 0); c.fill()
            c.move_to(-56, 0); c.curve_to(-96, -6, -110, 26, -86, 44); c.curve_to(-92, 26, -78, 14, -52, 10); c.fill()
            for lx in (-34, -14, 22, 38):
                c.rectangle(lx, 6, 9, 34); c.fill()
            c.move_to(46, -22); c.line_to(52, -40); c.line_to(60, -22); c.fill()
        elif kind == 'boar':
            c.move_to(-60, 6); c.curve_to(-58, -44, 30, -50, 56, -16); c.line_to(84, -6); c.line_to(60, 12); c.curve_to(30, 26, -40, 26, -60, 6); c.fill()
            for lx in (-40, -22, 22, 38):
                c.rectangle(lx, 14, 11, 26); c.fill()
            c.move_to(70, -4); c.line_to(80, -22); c.line_to(76, -2); c.fill()
        elif kind == 'snake':
            c.set_line_width(13); c.set_line_cap(1)
            c.move_to(0, -90); c.curve_to(40, -60, -40, -30, 0, 0); c.curve_to(40, 30, -40, 60, 0, 90); c.stroke()
            c.move_to(-14, -96); c.line_to(0, -122); c.line_to(14, -96); c.fill()
        elif kind == 'vulture':
            c.move_to(-30, 30); c.curve_to(-70, -10, -40, -60, 0, -50); c.curve_to(10, -80, 36, -84, 44, -62); c.line_to(64, -58); c.line_to(46, -48)
            c.curve_to(40, -30, 50, 10, 20, 34); c.close_path(); c.fill()
            c.rectangle(-16, 30, 7, 30); c.fill(); c.rectangle(4, 30, 7, 30); c.fill()
        elif kind == 'crane':
            c.move_to(-34, 10); c.curve_to(-30, -30, 30, -34, 36, -4); c.curve_to(20, 16, -10, 20, -34, 10); c.fill()
            c.set_line_width(6); c.move_to(30, -10); c.curve_to(50, -40, 40, -70, 54, -84); c.stroke(); c.move_to(54, -84); c.line_to(78, -80); c.stroke()
            c.move_to(-6, 14); c.line_to(-10, 70); c.stroke(); c.move_to(8, 14); c.line_to(14, 70); c.stroke()
        c.restore()


@scene(1, 'The pillars are carved.', cam='up')
def carved(S):
    c = S.new(0.22); P.sky(c, (6, 9, 14), (20, 22, 24), yh=1200)
    c = S.new(0.5)  # ring wall behind
    P.coursed(c, P.X0, 420, P.X1 - P.X0, 500, 46, (36, 40, 40), 5, lmin=0.8, lmax=1.9, var=0.3)
    P.lgrad(c, 0, 420, 0, 1350, [(0, (0, 0, 0), 0.25), (1, (0, 0, 0), 0.75)]); c.rectangle(P.X0, 420, P.X1 - P.X0, 930); c.fill()
    c = S.new(0.78)  # left pillar with animals
    P.block(c, 250, -40, 520, 1500, (62, 65, 61), 3, j=0.01, lit=0.2)
    P.block(c, 60, -330, 900, 300, (66, 69, 64), 4, j=0.01, lit=0.2)
    relief(c, 'fox', 520, 150, 1.5, (62, 65, 61)); relief(c, 'snake', 400, 470, 1.15, (62, 65, 61)); relief(c, 'snake', 640, 520, 1.0, (62, 65, 61))
    relief(c, 'boar', 520, 800, 1.5, (62, 65, 61)); relief(c, 'crane', 520, 1060, 1.3, (62, 65, 61))
    relief(c, 'vulture', 420, -160, 1.3, (66, 69, 64))
    S.set(light=(0.10, 18, (190, 150, 100)))
    c = S.new(0.84)  # right pillar: a standing figure in stone
    P.block(c, 1180, -40, 500, 1500, (58, 62, 59), 8, j=0.01, lit=0.2)
    P.block(c, 1000, -330, 860, 300, (62, 66, 62), 9, j=0.01, lit=0.2)
    S.set(light=(0.09, 15, (190, 150, 100)))
    c = S.new(0.84, at='On the two central stones', fade=5)
    for dx, dy, cl, a in [(3, 4, (0, 0, 0), 0.5), (-2, -2, (190, 200, 196), 0.3), (0, 0, (80, 84, 78), 1)]:
        P.col(c, cl, a); c.set_line_width(26); c.set_line_join(0)
        c.move_to(1660 + dx, 120 + dy); c.line_to(1600 + dx, 560 + dy); c.line_to(1330 + dx, 640 + dy); c.stroke()   # arm bending at the elbow
        c.set_line_width(9)
        for k in range(5):  # fingers
            c.move_to(1330 + dx, 610 + k * 15 + dy); c.line_to(1250 + dx, 616 + k * 15 + dy); c.stroke()
        c.set_line_width(40); c.move_to(1182 + dx, 760 + dy); c.line_to(1678 + dx, 760 + dy); c.stroke()            # belt
        c.set_line_width(8)
        c.move_to(1380 + dx, 790 + dy); c.line_to(1350 + dx, 980 + dy); c.line_to(1430 + dx, 1010 + dy); c.line_to(1510 + dx, 980 + dy); c.line_to(1480 + dx, 790 + dy); c.stroke()
    c = S.new(1.0); P.ground(c, 1180, (8, 9, 9))
    P.lamp(S, 960, 1130, 0.9, r=620, strength=0.32)
    S.drift('dust', 1.0, -100, 1100, (170, 150, 120), 0.14, v=(3, -3))
    P.label(S, 'foxes, boars, snakes, vultures', 'Along their broad faces', sub='wild creatures, every one', x=820, y=980)
    P.label(S, 'arms, hands and a belt', 'long thin arms are carved', sub='the pillars are standing figures', x=820, y=980)


@scene(1, 'Now for the detail that makes this hill', cam='right')
def hunters(S):
    P.night(S, 'dawn', yh=690, stars=120, clouds=0.3, sun=(1500, 700))
    c = S.new(0.42)
    # the hill with its ring, far away
    c.move_to(200, 700); c.curve_to(420, 540, 760, 530, 1000, 700); P.col(c, (64, 60, 64)); c.fill()
    for i in range(6):
        P.col(c, (40, 40, 46)); c.rectangle(520 + i * 30, 560 + abs(i - 2.5) * 5, 7, 22); c.fill()
    f = P.ridge(c, 660, 40, 52, (58, 56, 62), (40, 42, 48), freq=1 / 1100)
    c = S.new(0.68); f = P.ridge(c, 740, 22, 53, (48, 46, 40), (24, 26, 24), freq=1 / 900)
    r = random.Random(3)
    for i in range(17):       # gazelle herd, far off
        x = 1050 + i * 44 + r.uniform(-16, 16); y = f(x) + 26 + r.uniform(0, 50); s = r.uniform(0.75, 1.1)
        P.col(c, (18, 18, 18)); c.save(); c.translate(x, y); c.scale(s, s)
        c.save(); c.scale(1, 0.5); c.arc(0, -36, 15, 0, 6.2832); c.fill(); c.restore()
        c.set_line_width(2.2)
        for lx in (-10, -5, 6, 11):
            c.move_to(lx, -14); c.line_to(lx + 1, 0); c.stroke()
        c.move_to(12, -22); c.line_to(20, -34); c.stroke(); c.arc(21, -36, 3.4, 0, 6.2832); c.fill()
        c.move_to(21, -38); c.line_to(19, -48); c.stroke()
        c.restore()
    S.drift('mist', 0.75, 660, 860, (150, 130, 110), 0.16, v=(4, 0))
    c = S.new(0.86); f2 = P.ridge(c, 880, 16, 57, (26, 26, 22), (12, 13, 12), freq=1 / 700)
    P.tent(c, 420, 890, 150, 86, (30, 28, 24)); P.tent(c, 600, 896, 120, 70, (26, 25, 22))
    P.figure(c, 500, 900, 46, (8, 9, 9), 'stand'); P.figure(c, 690, 902, 44, (8, 9, 9), 'bend')
    P.campfire(S, c, 760, 906, 0.86, s=12, r=190)
    c = S.new(1.0); P.ridge(c, 1000, 20, 58, (8, 10, 9), freq=1 / 500)
    r = random.Random(5); c.set_line_width(1.6)
    for i in range(520):      # wild wheat and barley
        x = r.uniform(P.X0, P.X1); y = 1010 + r.uniform(-12, 40); h = r.uniform(50, 120)
        P.col(c, (20, 22, 16)); c.move_to(x, y); c.curve_to(x, y - h * 0.6, x + 8, y - h * 0.9, x + 14, y - h); c.stroke()
        P.col(c, (46, 44, 28), 0.9); c.save(); c.translate(x + 14, y - h); c.rotate(0.5); c.scale(1, 3.2); c.arc(0, 0, 2.6, 0, 6.2832); c.fill(); c.restore()
    P.label(S, 'about 11,500 years ago', 'That is roughly eleven and a half thousand years ago', sub='before pottery, metal or writing')
    P.label(S, 'hunter-gatherers', 'The people who built here are described as hunter-gatherers', sub='wild wheat, wild barley, herds of gazelle')
