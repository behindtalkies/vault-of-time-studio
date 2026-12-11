# Chapter 1 (second half) and Chapter 2: Stonehenge
import math, random
ST = (72, 82, 84); INK = (9, 13, 17); SARSEN = (70, 76, 78); BLUE = (52, 66, 74)
WOOD = (58, 44, 30)


@scene(1, 'The stone came from the limestone plateau', cam='in')
def quarry1(S):
    P.night(S, 'teal', moonpos=(1560, 180), r=30, yh=600)
    c = S.new(0.45); P.ridge(c, 560, 40, 61, (22, 44, 50), (14, 28, 34), freq=1 / 1300)
    c = S.new(0.74)  # bedrock bench
    P.fillp(c, [(P.X0, 620), (P.X1, 600), (P.X1, 880), (P.X0, 900)], (58, 66, 66))
    P.lgrad(c, 0, 600, 0, 900, [(0, (0, 0, 0), 0.25), (1, (0, 0, 0), 0.0)]); c.rectangle(P.X0, 590, P.X1 - P.X0, 320); c.fill()
    P.fillp(c, [(P.X0, 900), (P.X1, 880), (P.X1, P.Y1), (P.X0, P.Y1)], (26, 32, 34))
    P.speckle(c, P.X0, 610, P.X1, 890, 900, (20, 26, 28), 0.3, 3, 2)
    r = random.Random(2)
    for i in range(14):
        x = r.uniform(P.X0, P.X1); P.line(c, [(x, 900 + r.uniform(0, 30)), (x + r.uniform(-30, 30), 1100)], (10, 14, 16), 2, 0.5)
    S.set(light=(0.09, 20))
    T = [(520, 690), (700, 680), (706, 720), (1180, 700), (1186, 760), (712, 784), (716, 826), (536, 838)]   # pillar lying flat, seen at an angle
    c = S.new(0.74, at='The masons pecked the outline')
    P.poly(c, T); P.col(c, (16, 22, 24), 0.9); c.set_line_width(3); c.set_dash([3, 9]); c.stroke(); c.set_dash([])
    P.step_no(c, 1, 600, 668); P.note(c, 'outline pecked with flint points', 640, 668)
    c = S.new(0.74, at='cut down around it')
    P.poly(c, T); P.col(c, (6, 9, 11), 0.95); c.set_line_width(13); c.stroke()
    P.poly(c, T); P.col(c, (66, 76, 76)); c.fill()
    P.step_no(c, 2, 1240, 730); P.note(c, 'channels cut around the block', 1280, 730)
    c = S.new(0.74, at='levered the whole block free', fade=5)
    T2 = [(x, y - 26) for x, y in T]
    P.poly(c, [(x + 10, y + 16) for x, y in T]); P.col(c, (0, 0, 0), 0.5); c.fill()
    P.stone(c, T2, (80, 90, 90), 5)
    for (x0, y0, x1, y1) in [(480, 880, 560, 800), (760, 930, 800, 812), (1260, 800, 1170, 740)]:
        P.log(c, x0, y0, x1, y1, 5)
    P.figure(c, 462, 902, 74, INK, 'push'); P.figure(c, 752, 950, 78, INK, 'push'); P.figure(c, 1280, 822, 70, INK, 'push', flip=True)
    P.step_no(c, 3, 600, 960); P.note(c, 'levered free', 640, 960)
    c = S.new(0.74, at='How many people it took', fade=5)
    for i in range(9):
        P.figure(c, 1520 + i * 52, 700 - i * 3, 50, INK, 'pull', flip=True)
    P.rope(c, [(1190, 690), (1960, 648)], (110, 96, 70), 2.2)
    c = S.new(1.0); P.ridge(c, 1020, 14, 62, (6, 9, 10), freq=1 / 500)
    r = random.Random(11)
    for i in range(7):   # flint points
        x = 180 + i * 250 + r.uniform(-40, 40); y = 1040 + r.uniform(-10, 40); s = r.uniform(26, 44)
        P.stone(c, [(x - s, y), (x - s * 0.2, y - s * 0.34), (x + s * 1.2, y - s * 0.05), (x - s * 0.1, y + s * 0.3)], (50, 50, 48), i, tex=False, lit=0.45)
    S.drift('dust', 1.0, 300, 1000, (150, 160, 150), 0.15, v=(6, -2))
    P.label(S, 'quarry cuts in the bedrock', 'There are long channels', y=1000)


@scene(1, 'We do know these people gathered and ate together.', cam='left')
def feast(S):
    P.night(S, 'deep', moonpos=(300, 200), r=26, crescent=0.3, yh=640)
    c = S.new(0.45); f = P.ridge(c, 600, 50, 81, (20, 28, 36), (12, 18, 24), freq=1 / 1000)
    for i in range(7):
        P.col(c, (12, 16, 20)); c.rectangle(1240 + i * 34, f(1240 + i * 34) - 24, 9, 30); c.fill()
    c = S.new(0.74); P.ground(c, 660, (26, 26, 24), (12, 12, 12))
    for (fx, fy, n) in [(620, 760, 7), (1180, 730, 6), (1620, 790, 5)]:
        P.campfire(S, c, fx, fy, 0.74, s=13, r=230, strength=0.45)
        for k in range(n):
            a = math.pi * (0.1 + 1.8 * k / n)
            P.figure(c, fx + 120 * math.cos(a), fy + 34 * math.sin(a) + 6, 54, (8, 8, 9), 'stand' if k % 3 else 'bend', flip=math.cos(a) > 0)
    c = S.new(0.74, at='They also managed water')
    ch = [(120, 880), (520, 850), (860, 870), (900, 890), (540, 874), (130, 904)]
    P.fillp(c, ch, (8, 12, 14)); cis = P.ering(1010, 900, 150, 44, 30)
    P.fillp(c, cis, (8, 14, 18)); P.line(c, cis + [cis[0]], (70, 76, 74), 3, 0.6)
    P.shimmer(S, 0.74, cis, seed=3, at='They also managed water'); P.shimmer(S, 0.74, ch, seed=4, n=30, at='They also managed water')
    c = S.new(1.0); P.ridge(c, 1010, 14, 82, (7, 8, 8), freq=1 / 500)
    r = random.Random(6)
    for i in range(8):   # grinding stones
        x = 100 + i * 260 + r.uniform(-50, 50); y = 1040 + r.uniform(-8, 30)
        P.boulder(c, x, y, 170, 60, (48, 46, 42), i); P.col(c, (16, 16, 15), 0.8); c.save(); c.translate(x, y - 6); c.scale(1, 0.3); c.arc(0, 0, 54, 0, 6.2832); c.fill(); c.restore()
        P.boulder(c, x + 20, y - 16, 50, 26, (64, 60, 54), i + 40)
    S.drift('dust', 1.0, 300, 1000, (190, 150, 100), 0.12, v=(-4, -3))
    P.label(S, 'more than 7,000 grinding stones', 'More than seven thousand grinding stones', x=1150)
    P.label(S, 'rock-cut channels and cisterns', 'Channels carved in the bedrock', x=1150)


@scene(1, 'That brings us to the larger debate', cam='out')
def debate1(S):
    P.night(S, 'violet', moonpos=(1500, 220), r=30, yh=640)
    c = S.new(0.45); P.ridge(c, 610, 44, 91, (34, 32, 52), (22, 22, 34), freq=1 / 1200)
    c = S.new(0.74); P.ground(c, 650, (36, 36, 44), (16, 16, 20))
    for (cx, cy, rx, sd) in [(640, 800, 300, 3), (1420, 780, 240, 9)]:
        P.ring(c, cx, cy, rx, rx * 0.27, 6, 120, 26, math.pi * 1.03, math.pi * 1.97, ST, sd, wallh=30)
        P.tpillar(c, cx - 50, cy + 14, 170, 34, (78, 86, 88), sd + 3); P.tpillar(c, cx + 56, cy + 18, 176, 34, (76, 84, 86), sd + 4)
        P.ring(c, cx, cy + 6, rx * 1.04, rx * 0.29, 5, 140, 30, math.pi * 0.1, math.pi * 0.9, (44, 50, 56), sd + 11, wallh=30)
    S.set(light=(0.08, 18))
    c = S.new(0.74, at='Then the excavations continued', fade=5)
    for i, (x, y) in enumerate([(980, 700), (1080, 720), (1010, 760), (1130, 680), (250, 690), (1760, 720)]):
        P.block(c, x, y - 34, 80, 34, (50, 50, 56), i, j=0.05); P.fillp(c, [(x - 6, y - 34), (x + 86, y - 34), (x + 78, y - 44), (x + 2, y - 44)], (30, 30, 34))
    P.campfire(S, c, 1060, 780, 0.74, s=8, r=120, strength=0.3)
    c = S.new(0.74, at='Even the roofs are uncertain.', fade=5)
    for (cx, cy, rx) in [(640, 800, 300), (1420, 780, 240)]:
        top = (cx, cy - rx * 0.95)
        for a in [math.pi * (1.05 + 0.9 * k / 8) for k in range(9)] + [math.pi * (0.1 + 0.8 * k / 4) for k in range(5)]:
            P.line(c, [(cx + rx * math.cos(a), cy + rx * 0.27 * math.sin(a) - 110), top], (170, 170, 160), 2, 0.4, dash=[8, 9])
    c = S.new(1.0); P.ridge(c, 1020, 16, 92, (7, 8, 10), freq=1 / 600); P.grass(c, P.X0, P.X1, 1016, 260, (16, 18, 22), 28, 7)
    S.drift('mist', 0.85, 620, 900, (110, 100, 130), 0.14, v=(5, 0))
    P.label(S, 'a sanctuary on a mountaintop', 'Schmidt saw Göbekli Tepe as a sanctuary')
    P.label(S, 'or a settlement', 'To many researchers these now suggest a settlement', sub='ordinary buildings, cisterns, grinding stones')
    P.label(S, 'open to the sky, or roofed', 'Even the roofs are uncertain.')


@scene(1, 'And then there is the ending.', cam='down')
def ending1(S):
    P.night(S, 'deep', yh=560, stars=380)
    c = S.new(0.45); P.ridge(c, 520, 40, 101, (16, 24, 34), (10, 16, 22), freq=1 / 1400)
    c = S.new(0.74)
    slope = [(P.X0, 300), (500, 430), (900, 640), (1500, 700), (P.X1, 860), (P.X1, P.Y1), (P.X0, P.Y1)]
    P.poly(c, slope); P.lgrad(c, 0, 300, 0, 1300, [(0, (36, 38, 38)), (1, (14, 16, 16))]); c.fill()
    P.ring(c, 1220, 740, 250, 60, 6, 130, 28, math.pi * 1.03, math.pi * 1.97, ST, 21, wallh=32)
    P.tpillar(c, 1170, 760, 180, 34, (78, 86, 88), 31); P.tpillar(c, 1280, 764, 186, 34, (76, 84, 86), 32)
    S.set(light=(0.07, 14))
    c = S.new(0.74, at='Terrace walls were built', fade=5)
    P.coursed(c, 760, 600, 180, 60, 20, (52, 56, 56), 5); P.coursed(c, 900, 640, 120, 50, 18, (50, 54, 54), 6)
    c = S.new(0.76, at='at least one of them was swamped', fade=8)   # the slide of earth and rubble
    sl = [(380, 420), (900, 600), (1180, 690), (1500, 760), (1560, 800), (1100, 800), (700, 700), (300, 520)]
    P.poly(c, sl); P.lgrad(c, 300, 400, 1500, 800, [(0, (44, 42, 38)), (1, (30, 30, 28))]); c.fill()
    P.pebbles(c, 420, 480, 1500, 800, 240, (60, 58, 52), 3, 4, 13)
    t0 = S.time('at least one of them was swamped')
    S.set(xform=lambda t, t0=t0: (-190 * (1 - E.smooth((t - t0) / 45.0)), -100 * (1 - E.smooth((t - t0) / 45.0)), 0, 0, 0))
    c = S.new(0.78, at='The pillars stood in the dark', fade=9)
    P.lgrad(c, 0, 560, 0, 900, [(0, (20, 20, 19), 0.0), (0.35, (20, 20, 19), 0.9), (1, (10, 10, 10), 0.96)]); c.rectangle(P.X0, 560, P.X1 - P.X0, 800); c.fill()
    c = S.new(1.0); P.ridge(c, 1040, 14, 102, (6, 7, 7), freq=1 / 600)
    S.drift('dust', 1.0, 200, 1000, (140, 140, 130), 0.12, v=(5, 3))
    P.label(S, 'buried slowly, by slides of earth', 'The newer reading is slower')




# ------------------------------------------------------------------ Chapter 2
@scene(2, None, cam='in')
def map2(S):
    P.chapter_map(S, -3.6, 54.3, 118, (-1.826, 51.179), 'Stonehenge', 'Chapter Two', 'Stonehenge',
                  'Salisbury Plain, southern England', 'c. 3000 – 2500 BCE', -3000, -2500,
                  places=[(-1.2, 52.9, 'ENGLAND', 26), (-3.7, 52.5, 'WALES', 20), (-4.3, 56.9, 'SCOTLAND', 26), (2.4, 55.5, 'North Sea', 24), (-8.0, 53.3, 'IRELAND', 22)],
                  extra=[(-4.75, 51.95, 'Preseli Hills'), (-3.3, 58.2, '')])


def plain(S, kind='night', yh=640, **kw):
    P.night(S, kind, yh=yh, **kw)
    c = S.new(0.45); P.ridge(c, yh - 20, 26, S.rnd.randint(0, 999), (24, 38, 44), (16, 28, 32), freq=1 / 1600)
    return c


@scene(2, 'Stonehenge was not built in a single effort.', cam='right')
def ditch(S):
    plain(S, 'teal', moonpos=(420, 170), r=30)
    c = S.new(0.74); P.ground(c, 640, (26, 44, 42), (12, 22, 22))
    for x in (250, 300, 356):       # the early pine posts
        P.line(c, [(x, 690), (x + 2, 520)], (20, 22, 22), 9)
    for k, (cl, w, a) in enumerate([((56, 70, 64), 26, 0.8), ((8, 12, 12), 15, 0.95)]):
        e = P.ering(1040, 830, 640 - k * 22, 130 - k * 6, 90); P.line(c, e + [e[0]], cl, w, a)
    for (x, y) in P.ering(1040, 830, 560, 110, 57)[:-1]:   # 56 pits
        P.col(c, (6, 9, 10), 0.9); c.save(); c.translate(x, y); c.scale(1, 0.45); c.arc(0, 0, 9, 0, 6.2832); c.fill(); c.restore()
    for i, a in enumerate([0.2, 0.9, 2.2, 2.9, 3.6, 4.4, 5.3]):
        P.figure(c, 1040 + 630 * math.cos(a), 834 + 126 * math.sin(a), 40 + 12 * math.sin(a), (6, 9, 10), 'bend', flip=i % 2 == 0)
    P.grass(c, P.X0, P.X1, 800, 900, (36, 56, 50), 12, 3, yj=160, a=0.5)
    S.set(light=(0.06, 16))
    S.walker([(700, 760), (1300, 772)], 0.74, h=34, speed=5); S.walker([(1500, 900), (900, 925)], 0.74, h=42, speed=6, start=0.3)
    c = S.new(1.0); P.ridge(c, 1030, 16, 5, (6, 10, 10), freq=1 / 600); P.grass(c, P.X0, P.X1, 1024, 800, (14, 26, 24), 46, 9)
    S.drift('mist', 0.85, 600, 820, (90, 130, 130), 0.18, v=(6, 0))
    P.label(S, 'c. 3000 BCE — a circular ditch and bank', 'The first monument we would call Stonehenge', sub='dug with tools of antler')
    P.label(S, 'a ring of 56 pits', 'cut a ring of fifty-six pits')


@scene(2, 'There are two kinds of stone at Stonehenge', cam='out')
def twokinds(S):
    plain(S, 'night', moonpos=(1500, 190), r=34, yh=700)
    c = S.new(0.74); P.ground(c, 720, (26, 38, 38), (12, 18, 18))
    S.set(light=(0.1, 18))
    c = S.new(0.74, at='The large ones are called sarsens.', fade=4)
    P.block(c, 560, 330, 250, 500, SARSEN, 4, j=0.07); P.figure(c, 470, 836, 150, INK)
    P.note(c, 'sarsen', 690, 290, 30, align='c'); P.note(c, 'about 25 tons · from 15–20 miles away', 690, 880, 22, align='c')
    c = S.new(0.74, at='The smaller ones are called bluestones.', fade=4)
    P.block(c, 1230, 630, 110, 200, BLUE, 8, j=0.08); P.figure(c, 1420, 836, 150, INK, flip=True)
    P.note(c, 'bluestone', 1285, 590, 30, align='c'); P.note(c, '2 to 5 tons · from west Wales, about 140 miles', 1300, 880, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1030, 12, 6, (6, 10, 10), freq=1 / 600); P.grass(c, P.X0, P.X1, 1026, 700, (14, 24, 22), 40, 12)
    S.drift('dust', 1.0, 200, 1000, (140, 150, 150), 0.12, v=(4, -1))
    P.label(S, 'the Preseli Hills, west Wales', 'They come from the Preseli Hills', y=150)


@scene(2, 'Take a moment with that distance.', cam='left')
def hauling(S):
    P.night(S, 'dusk', yh=620, stars=140, clouds=0.3)
    c = S.new(0.4); P.ridge(c, 520, 110, 14, (44, 42, 58), (30, 32, 44), freq=1 / 700)
    c = S.new(0.6); P.ridge(c, 640, 70, 15, (32, 40, 46), (20, 28, 30), freq=1 / 600)
    S.drift('mist', 0.66, 560, 760, (120, 110, 120), 0.2, v=(5, 0))
    c = S.new(0.8); g = P.ridge(c, 800, 20, 16, (24, 34, 32), (10, 16, 15), freq=1 / 1500)
    c = S.new(0.8, at='In a modern trial', fade=5)      # timber track
    for x in range(-460, 2400, 46):
        P.line(c, [(x, g(x) + 18), (x + 22, g(x + 22) + 40)], WOOD, 7)
    P.line(c, [(x, g(x) + 20) for x in range(-480, 2420, 60)], (70, 54, 36), 5); P.line(c, [(x + 16, g(x) + 38) for x in range(-480, 2420, 60)], (70, 54, 36), 5)
    P.note(c, 'a one-ton stone, a sledge, a track of timbers, ten people', 960, 990, 24, align='c')
    c = S.new(0.8)   # sledge + stone + team, moving very slowly
    P.fillp(c, [(300, 806), (560, 806), (590, 786), (590, 822), (290, 822)], (48, 38, 26))
    P.boulder(c, 430, 760, 230, 100, BLUE, 3)
    for i in range(10):
        P.figure(c, 760 + i * 58, 812 + (i % 2) * 8, 66, INK, 'pull', flip=True)
    P.rope(c, [(590, 790), (1300, 770)], (110, 96, 70), 2.4)
    S.set(xform=lambda t: (t * 1.5 + 60, 0, 0, 0, 0))
    c = S.new(1.0); P.ridge(c, 1040, 18, 17, (6, 9, 9), freq=1 / 500); P.grass(c, P.X0, P.X1, 1034, 600, (14, 22, 20), 50, 13)


@scene(2, 'One stone made a longer journey still.', cam='in')
def altar(S):
    P.night(S, 'teal', moonpos=(1300, 200), r=36, yh=600)
    c = S.new(0.4); P.ridge(c, 560, 60, 24, (20, 40, 46), (14, 30, 36), freq=1 / 900, jag=14)
    c = S.new(0.6); P.ground(c, 600, (12, 34, 42), (6, 16, 22))
    sea = [(P.X0, 602), (P.X1, 602), (P.X1, 900), (P.X0, 900)]
    P.shimmer(S, 0.6, sea, n=220, seed=5, color=(110, 150, 156), amax=0.35)
    c = S.new(0.82)   # shore
    c.move_to(P.X0, 860); c.curve_to(400, 800, 900, 880, 1400, 830); c.curve_to(1800, 800, 2100, 850, P.X1, 820); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path()
    P.lgrad(c, 0, 800, 0, 1300, [(0, (34, 40, 40)), (1, (12, 14, 14))]); c.fill()
    P.pebbles(c, P.X0, 860, P.X1, 1100, 300, (48, 54, 54), 4, 4, 12)
    P.stone(c, [(700, 900), (1180, 876), (1230, 930), (1220, 990), (730, 1010), (690, 960)], (58, 74, 66), 12)   # the greenish slab
    P.figure(c, 1330, 1000, 110, INK)
    S.set(light=(0.1, 20))
    c = S.new(1.0); P.ridge(c, 1070, 10, 25, (5, 8, 8), freq=1 / 500)
    S.drift('mist', 0.7, 520, 700, (90, 130, 136), 0.2, v=(-6, 0))
    P.label(S, 'the Altar Stone', 'It is called the Altar Stone.', sub='about six tons of greenish sandstone', y=120)
    P.label(S, 'north-east Scotland', 'the fingerprint matched', sub='at least 460 miles from Stonehenge — route unknown', y=120, hold=10)


@scene(2, 'What we do know is how the stones were worked', cam='right')
def workshop(S):
    plain(S, 'dawn', yh=640, stars=80, clouds=0.3, sun=(300, 650))
    c = S.new(0.74); P.ground(c, 660, (40, 46, 40), (16, 20, 18))
    P.henge(c, 1500, 700, 150, 30, 9, 70, 16, (30, 34, 36), 3, a0=math.pi, a1=2 * math.pi)
    P.stone(c, [(420, 800), (1120, 770), (1170, 840), (1150, 900), (440, 930), (400, 870)], SARSEN, 7)
    for (x, y, fl, ps) in [(520, 800, False, 'bend'), (760, 790, True, 'bend'), (1000, 780, False, 'bend'), (1240, 900, True, 'stand')]:
        P.figure(c, x, y, 96, INK, ps, flip=fl)
    P.pebbles(c, 300, 920, 1300, 990, 160, (70, 74, 72), 5, 2, 7)
    S.set(light=(0.07, 16, (190, 160, 120)))
    c = S.new(1.0); P.ridge(c, 1010, 12, 31, (7, 9, 8), freq=1 / 500)
    for i, (x, s) in enumerate([(260, 62), (520, 44), (900, 74), (1340, 50), (1640, 66)]):
        P.boulder(c, x, 1030, s * 2, s * 1.6, (56, 58, 56), i, n=11)
    P.grass(c, P.X0, P.X1, 1012, 300, (18, 22, 18), 36, 2)
    S.drift('dust', 1.0, 300, 1000, (190, 170, 130), 0.14, v=(5, -2))
    P.label(S, 'hammerstones of sarsen and flint', 'Large hammers of sarsen and flint', sub='the stones were shaped by pounding', y=150)


@scene(2, 'And then there are the joints', cam='up')
def joints(S):
    c = S.new(0.22); P.sky(c, (7, 12, 20), (24, 36, 44), yh=1100); S.stars(n=300, ymax=900)
    S.drift('cloud', 0.3, -200, 700, (70, 90, 100), 0.2, v=(4, 0))
    c = S.new(0.6); P.ridge(c, 940, 20, 41, (16, 26, 28), (8, 12, 12), freq=1 / 1500)
    c = S.new(0.8)
    for x in (430, 900, 1370):
        P.block(c, x, 480, 200, 620, SARSEN, x, j=0.03)
        for k in (0.3, 0.7):   # tenon knobs
            P.boulder(c, x + 200 * k, 476, 44, 30, (86, 94, 94), int(x + k * 10), n=8)
    S.set(light=(0.1, 16))
    t0 = S.time('a carved knob fitting into a carved hollow')
    c = S.new(0.82)   # first lintel, lowering slowly
    P.block(c, 400, 330, 620, 130, (78, 84, 86), 5, j=0.02)
    P.fillp(c, [(1020, 372), (1052, 380), (1052, 410), (1020, 418)], (78, 84, 86))      # tongue
    for x in (490, 570, 960 - 0, 1040 - 80):
        P.col(c, (10, 14, 16), 0.8); c.save(); c.translate(x, 460); c.scale(1, 0.5); c.arc(0, 0, 24, math.pi, 2 * math.pi); c.fill(); c.restore()
    S.set(xform=lambda t, t0=t0: (0, -150 * (1 - E.smooth((t - t0 + 6) / 22.0)), 0, 0, 0))
    t1 = S.time('a tongue that slides into a groove')
    c = S.new(0.82)   # second lintel slides in sideways
    P.block(c, 1052, 330, 560, 130, (74, 80, 82), 6, j=0.02)
    P.fillp(c, [(1046, 370), (1084, 378), (1084, 412), (1046, 420)], (10, 14, 16), 0.8)  # groove
    S.set(xform=lambda t, t1=t1: (260 * (1 - E.smooth((t - t1 + 4) / 22.0)), 0, 0, 0, 0))
    c = S.new(1.0); P.ground(c, 1090, (6, 9, 9))
    P.figure(c, 250, 1094, 150, (5, 8, 8))
    P.label(S, 'mortise and tenon', 'a carved knob fitting into a carved hollow', sub='a joint borrowed from carpentry', x=1180, y=960)
    P.label(S, 'tongue and groove', 'a tongue that slides into a groove', x=1180, y=960)


@scene(2, 'To raise an upright, they dug a pit', cam='out')
def raising(S):
    plain(S, 'night', moonpos=(320, 180), r=30, yh=600)
    c = S.new(0.76)
    gp = [(P.X0, 640), (700, 640), (860, 860), (1000, 860), (1000, 640), (P.X1, 640), (P.X1, P.Y1), (P.X0, P.Y1)]   # ground with pit: sloping side on the left
    P.poly(c, gp); P.lgrad(c, 0, 640, 0, 1300, [(0, (40, 46, 42)), (0.06, (30, 32, 28)), (1, (12, 13, 12))]); c.fill()
    for i in range(6):   # stakes lining the back of the pit
        P.line(c, [(1000 - i * 0, 650 + i * 34), (1008, 680 + i * 34)], WOOD, 6)
    P.line(c, [(1006, 640), (1006, 860)], WOOD, 7)
    P.note(c, 'pit with one sloping side', 600, 930, 22, align='c'); P.note(c, 'wooden stakes', 1150, 800, 22)
    t0 = S.time('hauled upright with ropes')
    c = S.new(0.78)   # the stone, tilting up about its foot
    P.block(c, 880, 250, 120, 600, SARSEN, 9, j=0.03)
    S.set(xform=lambda t, t0=t0: (0, 0, -52 * (1 - E.smooth((t - t0 + 2) / 30.0)), 990, 850))
    c = S.new(0.76, at='hauled upright with ropes', fade=5)
    P.log(c, 1180, 640, 1300, 300, 7); P.log(c, 1420, 640, 1300, 300, 7)       # timber A-frame
    P.rope(c, [(1300, 300), (1900, 620)], (110, 96, 70), 2.4); P.rope(c, [(960, 300), (1300, 300)], (110, 96, 70), 2.4, sag=30)
    for i in range(9):
        P.figure(c, 1560 + i * 54, 642, 70, INK, 'pull', flip=True)
    c = S.new(0.79, at='The pit was packed tight', fade=6)
    P.fillp(c, [(704, 642), (872, 642), (872, 858), (862, 858)], (36, 38, 34)); P.pebbles(c, 720, 650, 870, 850, 90, (64, 66, 60), 3, 4, 10)
    c = S.new(0.76, at='The lintels were probably lifted', fade=6)
    for k in range(6):      # timber platform raised a little at a time
        for j in range(5):
            P.line(c, [(160 + j * 60 if k % 2 else 150, 630 - k * 30), (160 + j * 60 if k % 2 else 450, 630 - k * 30)], WOOD, 12 if k % 2 == 0 else 22)
    P.block(c, 150, 400, 300, 60, (78, 84, 86), 12, j=0.03); P.note(c, 'timber platform', 300, 370, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1060, 10, 51, (5, 8, 8), freq=1 / 600)
    S.drift('dust', 1.0, 200, 1000, (140, 150, 150), 0.13, v=(-5, -1))


@scene(2, 'It would have taken hundreds', cam='left')
def durrington(S):
    P.night(S, 'amber', yh=640, stars=100, clouds=0.3)
    c = S.new(0.45); f = P.ridge(c, 610, 30, 55, (50, 44, 44), (32, 30, 32), freq=1 / 1400)
    P.henge(c, 380, 606, 90, 16, 9, 40, 9, (26, 26, 30), 3, a0=math.pi, a1=2 * math.pi)
    c = S.new(0.74); P.ground(c, 650, (40, 38, 32), (16, 16, 14))
    r = random.Random(8)
    for i, (x, y, s) in enumerate([(520, 740, 1.0), (820, 720, 0.9), (1130, 760, 1.1), (1440, 730, 0.95), (1740, 770, 1.05), (240, 780, 1.1), (980, 840, 1.25), (1560, 870, 1.3)]):
        P.block(c, x - 60 * s, y - 40 * s, 120 * s, 40 * s, (44, 40, 34), i, j=0.04, tex=False)
        P.fillp(c, [(x - 76 * s, y - 38 * s), (x, y - 110 * s), (x + 76 * s, y - 38 * s)], (30, 27, 22))
        P.col(c, (120, 76, 36), 0.5); c.rectangle(x - 9 * s, y - 28 * s, 18 * s, 28 * s); c.fill()
        S.glow(x, y - 12 * s, 90 * s, (190, 110, 50), 0.74, strength=0.3, flicker=0.2)
    for (x, y) in [(660, 800), (700, 806), (1280, 820), (1330, 812), (1880, 850), (400, 860)]:
        P.figure(c, x, y, 54, (8, 8, 8))
    P.campfire(S, c, 1250, 900, 0.74, s=12, r=200)
    S.walker([(300, 900), (900, 930), (1500, 915)], 0.74, h=52, speed=7, load=True)
    c = S.new(1.0); P.ridge(c, 1030, 14, 56, (8, 8, 7), freq=1 / 500); P.grass(c, P.X0, P.X1, 1026, 400, (20, 20, 16), 36, 3)
    S.drift('cloud', 0.8, 380, 700, (120, 100, 80), 0.1, v=(4, -1.5))   # hearth smoke
    P.label(S, 'Durrington Walls', 'at a place called Durrington Walls', sub='where the builders may have lived', y=150)


@scene(2, 'As for what it was for', cam='in')
def solstice(S):
    c = P.night(S, 'dawn', yh=700, stars=90, clouds=0.25)
    S.glow(960, 700, 520, (190, 120, 60), 0.22, strength=0.42, flicker=0.05, move=(0, -70))
    S.glow(960, 700, 120, (200, 150, 90), 0.22, strength=0.5, flicker=0.04, move=(0, -70))
    c = S.new(0.5); P.ridge(c, 690, 16, 71, (50, 46, 46), (30, 30, 30), freq=1 / 1800)
    c = S.new(0.76); P.ground(c, 720, (30, 32, 28), (10, 12, 11))
    P.henge(c, 960, 800, 520, 86, 14, 230, 54, (26, 28, 30), 5, a0=math.pi * 1.02, a1=math.pi * 1.98, skip=(6, 7))
    P.trilithon(c, 760, 850, 150, 300, (22, 24, 26), 31); P.trilithon(c, 1160, 850, 150, 300, (22, 24, 26), 35)
    P.line(c, [(960, 720), (960, 1000)], (200, 150, 90), 2, 0.25, dash=[4, 14])
    c = S.new(0.9)
    P.henge(c, 960, 830, 560, 96, 10, 280, 64, (14, 16, 18), 9, a0=math.pi * 0.1, a1=math.pi * 0.9, skip=(4, 5))
    c = S.new(1.0); P.ridge(c, 1040, 10, 72, (6, 7, 7), freq=1 / 500); P.grass(c, P.X0, P.X1, 1036, 900, (18, 18, 14), 50, 8)
    S.drift('mist', 0.8, 660, 860, (150, 120, 100), 0.16, v=(5, 0))
    P.label(S, 'midsummer sunrise · midwinter sunset', 'It faces the sunrise at midsummer', sub='the whole monument is aligned on the sun', y=140)
