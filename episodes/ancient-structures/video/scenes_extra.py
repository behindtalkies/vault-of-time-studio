# Extra beats that split the longest passages.
import math, random
INK = (9, 13, 17); WOOD = (58, 44, 30); PALE = (112, 104, 84)


@scene(4, 'It is likely that the truth is a long one', cam='right')
def generations(S):
    P.night(S, 'violet', yh=300, stars=200)
    c = S.new(0.5); P.ridge(c, 280, 20, 3, (30, 28, 44), (20, 20, 30), freq=1 / 1200, bottom=340)
    c = S.new(0.76)
    P.lgrad(c, 0, 300, 0, 1350, [(0, (50, 46, 40)), (1, (18, 16, 14))]); c.rectangle(P.X0, 300, P.X1 - P.X0, 1050); c.fill()
    P.speckle(c, P.X0, 310, P.X1, 1340, 1300, (10, 9, 8), 0.3, 3, 4)
    for x in (300, 900, 1500):
        P.block(c, x, 250, 150, 56, (34, 32, 34), x, j=0.03, tex=False)
    dk = (9, 8, 8)

    def room(c, x, y, w, h):
        c.move_to(x, y + h); c.line_to(x, y + 20); c.curve_to(x, y, x + w, y, x + w, y + 20); c.line_to(x + w, y + h); c.close_path(); P.col(c, dk); c.fill()
    room(c, 320, 340, 110, 70); S.glow(375, 384, 60, (190, 116, 54), 0.76, strength=0.4, flicker=0.2)
    P.note(c, 'a cellar', 375, 450, 22, align='c')
    c = S.new(0.76, at='and then become a few connected cellars', fade=6)
    room(c, 880, 340, 110, 70); room(c, 1040, 360, 120, 70); room(c, 930, 470, 130, 70); P.line(c, [(990, 390), (1040, 400)], dk, 14); P.line(c, [(960, 410), (980, 470)], dk, 14)
    S.glow(1000, 500, 60, (190, 116, 54), 0.76, strength=0.4, flicker=0.2); P.note(c, 'a few connected cellars', 1010, 580, 22, align='c')
    c = S.new(0.76, at='with a new passage cut after a hard year', fade=7)
    r = random.Random(3)
    for lvl in range(5):
        for k in range(3):
            x = 1440 + k * 150 + (lvl % 2) * 40; y = 340 + lvl * 120; room(c, x, y, 110, 66)
            if k: P.line(c, [(x - 44, y + 50), (x + 4, y + 50)], dk, 13)
        P.line(c, [(1500 + (lvl % 2) * 200, 400 + lvl * 120), (1540 + (lvl % 2) * 120, 470 + lvl * 120)], dk, 12)
        S.glow(1640, 380 + lvl * 120, 56, (190, 116, 54), 0.76, strength=0.4, flicker=0.2)
    P.note(c, 'many generations later', 1660, 980, 22, align='c')
    c = S.new(1.0); P.lgrad(c, 0, 1050, 0, 1350, [(0, (4, 4, 4), 0), (1, (4, 4, 4), 0.9)]); c.rectangle(P.X0, 1050, P.X1 - P.X0, 300); c.fill()
    S.drift('dust', 1.0, 200, 1200, (170, 150, 120), 0.1, v=(3, 2))
    P.label(S, 'the work of many peoples', 'It is likely that the truth is a long one', sub='farmers and their families, with hand tools', x=130, y=760)


@scene(4, 'It is also said that a tunnel several miles long', cam='left')
def kaymakli(S):
    P.night(S, 'night', moonpos=(960, 150), r=26, yh=380)
    c = S.new(0.5); P.ridge(c, 360, 24, 13, (22, 30, 44), (14, 20, 30), freq=1 / 1200, bottom=420)
    c = S.new(0.76)
    P.lgrad(c, 0, 380, 0, 1350, [(0, (46, 42, 38)), (1, (16, 15, 13))]); c.rectangle(P.X0, 380, P.X1 - P.X0, 970); c.fill()
    P.speckle(c, P.X0, 390, P.X1, 1340, 1300, (10, 9, 8), 0.3, 3, 14)
    for cx in (200, 1720):
        for i in range(6):
            P.block(c, cx - 170 + i * 60, 340 - (i * 7) % 16, 50, 44 + (i * 7) % 16, (30, 30, 34), i, j=0.03, tex=False)
        for lvl in range(4):
            for k in range(3):
                x = cx - 170 + k * 120; y = 430 + lvl * 90
                P.col(c, (9, 8, 8)); c.rectangle(x, y, 90, 50); c.fill()
        S.glow(cx, 560, 120, (190, 116, 54), 0.76, strength=0.3, flicker=0.2)
    c.move_to(380, 740); c.curve_to(700, 800, 1200, 800, 1540, 740); P.col(c, (9, 8, 8), 0.75); c.set_line_width(16); c.set_dash([30, 18]); c.stroke(); c.set_dash([])
    P.note(c, 'Derinkuyu', 200, 300, 24, align='c'); P.note(c, 'Kaymakli', 1720, 300, 24, align='c'); P.note(c, 'a tunnel long reported, not fully explored', 960, 860, 23, align='c')
    c = S.new(1.0); P.lgrad(c, 0, 1050, 0, 1350, [(0, (4, 4, 4), 0), (1, (4, 4, 4), 0.9)]); c.rectangle(P.X0, 1050, P.X1 - P.X0, 300); c.fill()
    S.drift('dust', 1.0, 300, 1200, (170, 150, 120), 0.1, v=(-3, 2))


@scene(5, 'They also sit in different places.', cam='left')
def nz_places(S):
    c = S.new(0.3); P.sky(c, (28, 22, 24), (40, 30, 30), yh=1300); P.pebbles(c, P.X0, P.Y0, P.X1, P.Y1, 2200, (38, 30, 30), 21, 2, 6)
    c = S.new(0.74)
    c.move_to(P.X0, 300); c.curve_to(200, 500, 500, 200, 800, 420); c.curve_to(900, 520, 700, 700, 900, 900); c.curve_to(1000, 1000, 800, 1200, 900, 1350)
    P.col(c, (104, 96, 80), 0.55); c.set_line_width(9); c.stroke()                                         # a winding footpath
    rel = (120, 112, 92)
    for (x, y) in [(330, 300), (720, 300), (930, 640), (760, 1000)]:                                        # small figures along it
        P.col(c, rel, 0.8); c.arc(x, y - 22, 9, 0, 6.2832); c.fill(); c.rectangle(x - 8, y - 12, 16, 30); c.fill()
    P.note(c, 'small figures beside winding footpaths', 500, 150, 23, align='c')
    for (x0, y0, x1, y1) in [(1100, -270, 1500, 1350), (1300, -270, 2400, 900), (1000, 1350, 2400, 300)]:
        P.line(c, [(x0, y0), (x1, y1)], PALE, 5, 0.7)
    P.fillp(c, [(1560, 1000), (1640, 1010), (2000, 500), (1990, 494)], PALE, 0.5)
    c.save(); c.translate(1560, 520); c.scale(0.9, 0.9); P.poly(c, [(0, 0), (150, -8), (300, -4), (330, 10), (300, 22), (360, 60), (420, 150), (380, 140), (340, 70), (300, 60), (330, 120), (300, 190), (280, 110), (240, 60), (200, 90), (150, 100), (60, 70), (40, 110), (0, 130), (20, 80), (-20, 110), (-60, 110), (-20, 60), (60, 50), (150, 40), (200, 30), (150, 20), (0, 8)], False); c.restore()
    P.col(c, PALE, 0.85); c.set_line_width(4.5); c.stroke()
    P.note(c, 'great line figures beside the straight lines', 1500, 1020, 23, align='c')
    S.set(light=(0.05, 12, (200, 170, 140)))
    S.walker([(-200, 330), (200, 470), (500, 250), (800, 420), (860, 640)], 0.74, h=26, speed=6)
    S.drift('cloud', 0.95, -270, 1350, (140, 120, 110), 0.14, v=(6, 1.5), scale=520)
    P.label(S, 'family trails and ceremonial ground', 'They also sit in different places.', y=1000, x=1150)


def sil(c, kind, x, base, s, rgb):
    """Small silhouettes of the ten places, for the closing recap."""
    P.col(c, rgb)
    if kind == 0:   # T pillars
        for dx in (-60, 0, 70):
            c.rectangle(x + dx - 9 * s, base - 110 * s, 18 * s, 110 * s); c.fill(); c.rectangle(x + dx - 24 * s, base - 128 * s, 48 * s, 20 * s); c.fill()
    elif kind == 1:  # trilithons
        for dx in (-90, 40):
            c.rectangle(x + dx, base - 120 * s, 22 * s, 120 * s); c.fill(); c.rectangle(x + dx + 60 * s, base - 120 * s, 22 * s, 120 * s); c.fill(); c.rectangle(x + dx - 6 * s, base - 140 * s, 96 * s, 20 * s); c.fill()
    elif kind == 2:  # pyramid
        P.fillp(c, [(x - 170 * s, base), (x + 20 * s, base - 200 * s), (x + 190 * s, base)], rgb)
    elif kind == 3:  # rock cones with doors
        for dx, h in ((-70, 150), (20, 200), (100, 130)):
            P.fillp(c, [(x + dx - 40 * s, base), (x + dx, base - h * s), (x + dx + 40 * s, base)], rgb)
    elif kind == 4:  # lines on the desert
        for k in range(4):
            P.line(c, [(x - 160 + k * 40, base), (x + 10 + k * 70, base - 60)], (90, 88, 76), 3, 0.7)
    elif kind == 5:  # rock-cut front
        c.rectangle(x - 80 * s, base - 170 * s, 160 * s, 170 * s); c.fill(); P.fillp(c, [(x - 90 * s, base - 170 * s), (x, base - 220 * s), (x + 90 * s, base - 170 * s)], rgb)
    elif kind == 6:  # great blocks
        for k in range(3):
            c.rectangle(x - 150 * s + k * 102 * s, base - 60 * s, 98 * s, 60 * s); c.fill()
    elif kind == 7:  # dome
        c.arc(x, base - 80 * s, 110 * s, math.pi, 2 * math.pi); c.fill(); c.rectangle(x - 110 * s, base - 80 * s, 220 * s, 80 * s); c.fill()
    elif kind == 8:  # moai
        for dx in (-70, 0, 70):
            c.rectangle(x + dx - 16 * s, base - 130 * s, 32 * s, 130 * s); c.fill()
    else:            # zigzag wall
        P.fillp(c, [(x - 180 * s, base), (x - 180 * s, base - 70 * s), (x - 110 * s, base - 84 * s), (x - 40 * s, base - 70 * s), (x + 30 * s, base - 84 * s), (x + 100 * s, base - 70 * s), (x + 170 * s, base - 84 * s), (x + 170 * s, base)], rgb)


@scene(11, 'We began on a hill in Anatolia', cam='right', amt=0.2)
def recap(S):
    P.night(S, 'night', moonpos=(960, 170), r=30, crescent=0.3, yh=640)
    c = S.new(0.42); P.ridge(c, 600, 60, 3, (20, 30, 44), (14, 20, 30), freq=1 / 900)
    c = S.new(0.7); f = P.ridge(c, 720, 20, 4, (20, 28, 32), (10, 14, 16), freq=1 / 1500)
    for k in range(5):      # the first five places, far along the road behind
        x = -360 + k * 290; sil(c, k, x, f(x) + 6, 0.8, (10, 15, 19))
    c = S.new(0.88); g = P.ridge(c, 860, 16, 5, (14, 19, 21), (7, 9, 10), freq=1 / 1300)
    for k in range(5):      # the second five, nearer
        x = 1000 + k * 300; sil(c, 5 + k, x, g(x) + 6, 1.0, (6, 9, 11))
    P.line(c, [(x, g(x) + 60) for x in range(-480, 2420, 60)], (30, 36, 38), 14, 0.6)
    S.walker([(-300, 930), (2300, 925)], 0.88, h=40, speed=12)
    c = S.new(1.0); P.ridge(c, 1040, 12, 6, (4, 6, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1034, 500, (9, 14, 16), 44, 3)
    S.drift('mist', 0.8, 640, 900, (70, 90, 110), 0.18, v=(6, 0))
