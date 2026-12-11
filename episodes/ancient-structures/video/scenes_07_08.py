# Chapter 7: The stones of Baalbek.  Chapter 8: The Pantheon and Roman concrete.
import math, random
INK = (9, 13, 17); LS = (88, 82, 70); LSD = (54, 50, 44); WOOD = (58, 44, 30); CONC = (70, 70, 68)


@scene(7, None, cam='in')
def map7(S):
    P.chapter_map(S, 35.2, 34.3, 150, (36.204, 34.007), 'Baalbek', 'Chapter Seven', 'The Stones of Baalbek',
                  'the Bekaa valley, Lebanon', 'first century CE', 1, 60,
                  places=[(35.2, 33.3, 'LEBANON', 20), (33.3, 34.6, 'Mediterranean Sea', 24), (37.8, 35.2, 'SYRIA', 26)])


def temple(c, x, base, w, h, rgb, n=10, seed=0, pod=0.22):
    ph = h * pod
    P.coursed(c, x - w / 2, base - ph, w, ph, ph / 3.2, P.mix(rgb, (0, 0, 0), 0.15), seed, lmin=2.5, lmax=5)
    ch = h * 0.52
    for i in range(n):
        P.column(c, x - w * 0.46 + w * 0.92 * i / (n - 1), base - ph, w * 0.035, ch, rgb, seed + i)
    P.block(c, x - w * 0.49, base - ph - ch - h * 0.09, w * 0.98, h * 0.09, rgb, seed + 30, j=0.0, tex=False)
    P.fillp(c, [(x - w * 0.49, base - ph - ch - h * 0.09), (x, base - h), (x + w * 0.49, base - ph - ch - h * 0.09)], P.mix(rgb, (0, 0, 0), 0.12))


@scene(7, 'In Roman times the town was called Heliopolis', cam='out')
def heliopolis(S):
    P.night(S, 'night', moonpos=(380, 180), r=34, yh=640)
    c = S.new(0.42); P.ridge(c, 560, 90, 3, (28, 36, 50), (20, 26, 36), freq=1 / 800, jag=8)
    c = S.new(0.6); P.ridge(c, 650, 20, 4, (26, 34, 36), (16, 22, 22), freq=1 / 1500)
    for x in range(-400, 2400, 130):
        P.col(c, (14, 20, 20)); c.save(); c.translate(x + (x * 13) % 50, 650); c.scale(1, 2.4); c.arc(0, -10, 12, 0, 6.2832); c.fill(); c.restore()
    c = S.new(0.76); P.ground(c, 800, (32, 34, 32), (12, 13, 12))
    temple(c, 960, 800, 980, 560, (92, 90, 80), n=10, seed=5)
    for i in range(5):
        P.figure(c, 420 + i * 260, 806, 30, (7, 8, 8))
    S.set(light=(0.1, 14))
    c = S.new(1.0); P.ridge(c, 1030, 14, 6, (7, 8, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1026, 300, (16, 20, 18), 30, 4)
    S.drift('mist', 0.7, 620, 820, (90, 110, 120), 0.14, v=(5, 0))
    P.label(S, 'Heliopolis — the city of the sun', 'In Roman times the town was called Heliopolis', sub='the great sanctuary of Jupiter')


@scene(7, 'The temple stands on a raised platform', cam='right')
def trilithon(S):
    P.night(S, 'teal', yh=300, stars=220)
    c = S.new(0.5)
    for i in range(7):
        P.column(c, 200 + i * 260, 250, 60, 700, (50, 56, 54), i)
    c = S.new(0.76)
    P.coursed(c, P.X0, 240, P.X1 - P.X0, 110, 55, (72, 70, 62), 3, lmin=2, lmax=4)
    for i in range(4):          # the three giants (one more runs off-frame)
        P.block(c, -420 + i * 842, 352, 836, 196, LS, 40 + i, j=0.004, lit=0.22)
    for i in range(8):          # the course of 350-ton blocks beneath
        P.block(c, -470 + i * 372, 552, 366, 150, (76, 72, 62), 60 + i, j=0.006, lit=0.2)
    P.coursed(c, P.X0, 704, P.X1 - P.X0, 200, 66, (64, 62, 54), 9, lmin=2, lmax=4)
    P.ground(c, 900, (30, 30, 26), (12, 12, 11))
    P.figure(c, 700, 906, 76, (6, 7, 7)); P.figure(c, 760, 908, 72, (6, 7, 7), flip=True)
    S.set(light=(0.1, 16))
    c = S.new(1.0); P.ridge(c, 1050, 12, 8, (7, 8, 7), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 300, (16, 20, 16), 34, 7)
    S.drift('dust', 1.0, 200, 1000, (150, 160, 150), 0.12, v=(5, -1))
    P.label(S, 'the Trilithon', 'They are known together as the Trilithon', sub='three blocks, each a single piece of limestone', y=150)
    P.label(S, 'about 63 feet long · close to 800 tons each', 'Each of them is about sixty-three feet long', y=150, hold=10)


@scene(7, 'The first question is who did this', cam='left')
def romans(S):
    P.night(S, 'dawn', yh=600, stars=70, clouds=0.25, sun=(1650, 608))
    c = S.new(0.42); P.ridge(c, 560, 80, 13, (70, 62, 62), (48, 46, 50), freq=1 / 800, jag=8)
    c = S.new(0.74); P.ground(c, 820, (46, 42, 36), (16, 15, 13))
    P.coursed(c, 300, 560, 1100, 260, 86, LS, 3, lmin=2.4, lmax=4.4)
    for x in range(330, 1400, 150):      # scaffolding
        P.line(c, [(x, 820), (x, 400)], WOOD, 6)
    for y in (700, 560, 440):
        P.line(c, [(320, y), (1400, y)], WOOD, 5)
    for i, (x, y, ps) in enumerate([(420, 558, 'bend'), (700, 558, 'stand'), (1000, 558, 'bend'), (1250, 558, 'stand'), (560, 438, 'stand'), (1120, 438, 'bend')]):
        P.figure(c, x, y, 56, INK, ps, flip=i % 2 == 0)
    P.block(c, 1520, 740, 300, 80, LS, 5, j=0.02); P.figure(c, 1560, 740, 56, INK, 'bend'); P.figure(c, 1760, 740, 56, INK, 'bend', flip=True)
    S.set(light=(0.06, 12, (200, 170, 130)))
    S.walker([(200, 900), (1800, 915)], 0.74, h=56, speed=8, load=True)
    c = S.new(1.0); P.ridge(c, 1030, 12, 14, (9, 8, 7), freq=1 / 600)
    for i, x in enumerate([260, 420, 1500]):   # masons' tools
        P.line(c, [(x, 1070), (x + 80, 1000)], WOOD, 6); P.fillp(c, [(x + 66, 986), (x + 110, 996), (x + 84, 1018)], (64, 64, 66))
    S.drift('dust', 1.0, 300, 1000, (200, 170, 130), 0.14, v=(5, -2))
    P.label(S, 'Roman work', 'in the first half of the first century', sub='first half of the first century CE', y=150)


@scene(7, 'About half a mile from the temple', cam='in')
def pregnant(S):
    P.night(S, 'violet', moonpos=(1520, 190), r=32, yh=560)
    c = S.new(0.42); P.ridge(c, 520, 70, 21, (40, 36, 56), (28, 26, 38), freq=1 / 800)
    temple(c, 300, 560, 300, 150, (50, 48, 56), n=8, seed=3)
    c = S.new(0.72)
    P.cliff(c, [(P.X0, 620), (600, 600), (1300, 650), (P.X1, 610), (P.X1, P.Y1), (P.X0, P.Y1)], (62, 58, 52), 4, strata=22)
    c = S.new(0.78)
    c.save(); c.translate(960, 800); c.rotate(-0.13)
    P.block(c, -640, -150, 1280, 250, LS, 7, j=0.006, lit=0.24)
    P.fillp(c, [(-640, -150), (640, -150), (720, -210), (-560, -210)], (104, 98, 84))
    c.restore()
    P.fillp(c, [(P.X0, 900), (700, 860), (1500, 940), (P.X1, 900), (P.X1, P.Y1), (P.X0, P.Y1)], (40, 38, 34))
    P.figure(c, 1640, 930, 84, (6, 7, 7))
    S.set(light=(0.1, 14))
    c = S.new(1.0); P.ridge(c, 1050, 12, 22, (7, 7, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1046, 260, (16, 16, 20), 34, 5)
    S.drift('dust', 1.0, 200, 1000, (150, 150, 160), 0.12, v=(-5, -1))
    P.label(S, 'the Stone of the Pregnant Woman', 'It is called the Stone of the Pregnant Woman.', sub='about 67 feet long · about 1,000 tons', y=150, hold=10)


@scene(7, 'And it is not alone.', cam='down')
def third_block(S):
    P.night(S, 'deep', yh=300, stars=200)
    c = S.new(0.45); P.ridge(c, 280, 30, 31, (16, 22, 30), (12, 16, 22), freq=1 / 900)
    c = S.new(0.76)
    P.cliff(c, [(P.X0, 330), (P.X1, 330), (P.X1, P.Y1), (P.X0, P.Y1)], (50, 48, 44), 3, strata=30, lit=0.1)
    c.save(); c.translate(820, 470); c.rotate(-0.1); P.block(c, -560, -110, 1120, 210, LS, 7, j=0.006); c.restore()
    c = S.new(0.76, at='a second block was found', fade=5)
    P.fillp(c, [(1500, 520), (2300, 500), (2300, 760), (1500, 780)], (12, 12, 12)); P.block(c, 1540, 560, 800, 190, (80, 76, 66), 9, j=0.006)
    P.note(c, 'a second block · more than 1,200 tons', 1900, 800, 22, align='c')
    c = S.new(0.76, at='and found a third', fade=6)
    P.fillp(c, [(200, 640), (1420, 620), (1440, 1010), (180, 1030)], (10, 10, 10))        # the excavation trench
    P.block(c, 240, 690, 1150, 300, (92, 86, 74), 11, j=0.004, lit=0.24)
    P.line(c, [(210, 650), (210, 1020)], WOOD, 5); P.line(c, [(260, 650), (260, 1020)], WOOD, 5)
    for k in range(9):
        P.line(c, [(210, 680 + k * 40), (260, 680 + k * 40)], WOOD, 4)
    P.figure(c, 1300, 690, 70, INK, 'bend'); P.figure(c, 700, 690, 70, INK)
    P.lamp(S, 1000, 700, 0.76, r=340, strength=0.26)
    c = S.new(1.0); P.lgrad(c, 0, 1060, 0, 1350, [(0, (5, 5, 5), 0), (1, (5, 5, 5), 0.9)]); c.rectangle(P.X0, 1060, P.X1 - P.X0, 300); c.fill()
    S.drift('dust', 1.0, 200, 1100, (190, 170, 130), 0.12, v=(3, 2))
    P.label(S, 'about 1,650 tons', 'Its weight is estimated at around sixteen hundred and fifty tons', sub='the largest stone block known from the ancient world', x=1150, y=180)


@scene(7, 'So we have a great deal.', cam='right')
def downhill(S):
    P.night(S, 'dusk', yh=560, stars=120, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 500, 90, 41, (52, 42, 54), (36, 30, 40), freq=1 / 800, jag=8)
    c = S.new(0.7)
    P.fillp(c, [(P.X0, 560), (300, 580), (1000, 700), (1700, 770), (P.X1, 790), (P.X1, P.Y1), (P.X0, P.Y1)], (46, 40, 36))
    P.lgrad(c, 0, 560, 0, 1300, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.6)]); c.rectangle(P.X0, 560, P.X1 - P.X0, 800); c.fill()
    P.cliff(c, [(-300, 420), (200, 430), (330, 590), (-300, 570)], (70, 64, 54), 3, strata=8)        # quarry, slightly higher
    c.save(); c.translate(120, 560); c.rotate(-0.1); P.block(c, -110, -22, 220, 44, LS, 4, j=0.01); c.restore()
    temple(c, 1620, 772, 420, 250, (76, 72, 66), n=9, seed=6)
    P.line(c, [(300, 590), (800, 668), (1400, 746)], (190, 170, 130), 2, 0.45, dash=[10, 12])
    P.note(c, 'quarry', 120, 400, 22, align='c'); P.note(c, 'temple', 1620, 500, 22, align='c'); P.note(c, 'about half a mile, gently downhill', 850, 640, 22, align='c')
    S.set(light=(0.05, 12, (200, 160, 130)))
    c = S.new(1.0); P.ridge(c, 1030, 14, 42, (9, 8, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1026, 300, (18, 16, 16), 34, 6)
    S.drift('mist', 0.8, 640, 860, (140, 110, 110), 0.14, v=(5, 1))
    P.label(S, 'the blocks never had to go uphill', 'The quarry is slightly higher than the temple.', y=150)


def capstan(c, x, y, s=1.0):
    P.col(c, (0, 0, 0), 0.4); c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, 120 * s, 0, 6.2832); c.fill(); c.restore()
    P.line(c, [(x, y), (x, y - 90 * s)], WOOD, 20 * s)
    for a in (0, 1.57, 3.14, 4.71):
        ex, ey = x + 115 * s * math.cos(a), y - 40 * s + 34 * s * math.sin(a)
        P.line(c, [(x, y - 40 * s), (ex, ey)], (70, 54, 36), 6 * s); P.figure(c, ex + 6, ey + 44 * s, 60 * s, INK, 'push', flip=math.cos(a) < 0)


@scene(7, 'A detailed study was made', cam='in')
def capstans(S):
    P.night(S, 'night', moonpos=(300, 170), r=28, yh=560)
    c = S.new(0.42); P.ridge(c, 520, 70, 51, (26, 34, 48), (18, 24, 34), freq=1 / 800)
    c = S.new(0.74); P.ground(c, 620, (36, 36, 34), (14, 14, 13))
    c = S.new(0.74, at='laid a roadway of long timbers', fade=5)
    for y in (770, 850):
        P.line(c, [(P.X0, y), (P.X1, y - 20)], WOOD, 14)
    for x in range(-460, 2400, 90):
        P.line(c, [(x, 760), (x + 26, 862)], (44, 34, 24), 8)
    P.step_no(c, 1, 200, 940); P.note(c, 'a roadway of long timbers', 240, 940, 22)
    c = S.new(0.76, at='moved the blocks along it on rollers', fade=5)
    for i in range(9):
        P.roller(c, 330 + i * 86, 838, 19)
    P.block(c, 290, 640, 760, 180, LS, 5, j=0.005, lit=0.24)
    P.step_no(c, 2, 620, 600); P.note(c, 'the block on rollers', 660, 600, 22)
    S.set(xform=lambda t: (max(0.0, t) * 1.3, 0, 0, 0, 0))
    c = S.new(0.74, at='came from capstans', fade=5)
    capstan(c, 1500, 800, 1.0); capstan(c, 1800, 900, 1.15)
    P.rope(c, [(1050, 760), (1500, 760)], (120, 104, 76), 2.6); P.rope(c, [(1050, 790), (1800, 850)], (120, 104, 76), 2.6)
    P.step_no(c, 3, 1560, 620); P.note(c, 'capstans and pulleys multiply the pull', 1600, 620, 22)
    c = S.new(1.0); P.ridge(c, 1050, 12, 52, (7, 8, 8), freq=1 / 600)
    S.drift('dust', 1.0, 200, 1000, (150, 160, 150), 0.12, v=(5, -1))


@scene(7, 'As for placing the giants on top of the wall', cam='left')
def onto_wall(S):
    P.night(S, 'teal', yh=520, stars=180)
    c = S.new(0.42); P.ridge(c, 480, 60, 61, (20, 40, 46), (14, 28, 32), freq=1 / 900)
    c = S.new(0.74); P.ground(c, 880, (32, 36, 34), (12, 14, 13))
    P.coursed(c, 1100, 620, 1300, 260, 130, (72, 70, 62), 4, lmin=2.2, lmax=3.4)     # the wall, already at height
    c = S.new(0.74, at='The timber road was raised as the wall rose.', fade=6)
    P.fillp(c, [(P.X0, 880), (-200, 880), (700, 620), (1100, 620), (1100, 880)], (48, 42, 34))                   # raised approach
    for k in range(7):
        P.line(c, [(-200 + k * 150 + 60, 880 - k * 43), (1100, 880 - k * 43)], WOOD, 9, 0.8)
    P.line(c, [(-200, 874), (700, 612), (1100, 612)], (80, 62, 42), 10)
    P.note(c, 'the approach is built up, course by course', 500, 960, 22, align='c')
    t0 = S.time('drawn across onto the wall at their own level')
    c = S.new(0.76, at='The timber road was raised as the wall rose.', fade=6)
    for i in range(6):
        P.roller(c, 720 + i * 80, 598, 14)
    P.block(c, 700, 440, 480, 144, LS, 5, j=0.005, lit=0.24)
    S.set(xform=lambda t, t0=t0: (-420 + 880 * E.smooth((t - t0 + 8) / 50.0), 0, 0, 0, 0))
    c = S.new(0.74, at='drawn across onto the wall at their own level', fade=5)
    P.rope(c, [(1500, 540), (2200, 560)], (120, 104, 76), 2.4)
    for i in range(7):
        P.figure(c, 1820 + i * 50, 622, 60, INK, 'pull', flip=True)
    P.note(c, 'drawn across at its own level — never lifted', 1700, 440, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1050, 12, 62, (7, 8, 8), freq=1 / 600)
    P.label(S, 'a reconstruction, not a record', 'It is a sober and plausible account.', y=150)
    S.drift('dust', 1.0, 200, 1000, (150, 160, 150), 0.12, v=(-5, -1))


@scene(7, 'And there is a second open question', cam='out')
def left_behind(S):
    P.night(S, 'amber', yh=600, stars=80, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 560, 80, 71, (64, 50, 46), (44, 38, 38), freq=1 / 800)
    c = S.new(0.74); P.cliff(c, [(P.X0, 640), (700, 620), (1500, 660), (P.X1, 630), (P.X1, P.Y1), (P.X0, P.Y1)], (58, 50, 42), 3, strata=20)
    c.save(); c.translate(900, 800); c.rotate(-0.12); P.block(c, -700, -130, 1400, 240, (84, 76, 62), 7, j=0.005)
    P.line(c, [(-120, -130), (-90, -40), (-130, 30), (-100, 110)], (20, 16, 14), 3, 0.8)       # the fine crack
    c.restore()
    S.set(light=(0.06, 12, (200, 160, 120)))
    c = S.new(1.0); P.ridge(c, 1010, 12, 72, (9, 8, 7), freq=1 / 600)
    for i, (x, rot) in enumerate([(380, 0.2), (560, -0.4), (1300, 0.5), (1480, -0.1)]):    # tools put down
        c.save(); c.translate(x, 1050); c.rotate(rot); P.line(c, [(-60, 0), (50, 0)], WOOD, 7); P.fillp(c, [(50, -16), (84, -8), (84, 8), (50, 16)], (60, 60, 62)); c.restore()
    P.pebbles(c, 200, 1030, 1700, 1090, 60, (50, 44, 38), 3, 5, 12)
    S.drift('dust', 1.0, 300, 1000, (200, 160, 120), 0.12, v=(4, -1))
    P.label(S, 'why they were left — not recorded', 'It may be that they were flawed.', sub='perhaps a crack; perhaps a change of plan', y=150)


# ------------------------------------------------------------------ Chapter 8
@scene(8, None, cam='in')
def map8(S):
    P.chapter_map(S, 11.4, 42.2, 118, (12.4769, 41.8986), 'Rome', 'Chapter Eight', 'The Pantheon and Roman Concrete',
                  'Rome, Italy', 'c. 126 CE', 118, 128,
                  places=[(12.6, 43.6, 'ITALY', 26), (10.4, 40.2, 'Tyrrhenian Sea', 22), (15.9, 43.4, 'Adriatic Sea', 20)], extra=[(14.12, 40.82, 'Bay of Naples')])


@scene(8, 'You come upon the Pantheon', cam='left')
def pan_outside(S):
    P.night(S, 'night', moonpos=(1500, 170), r=32, crescent=0.3, yh=700)
    c = S.new(0.45)
    for i in range(16):
        x = -440 + i * 190; h = 180 + (i * 53) % 120
        P.block(c, x, 700 - h, 180, h + 100, (26, 30, 38), i, j=0.0, tex=False)
        for k in range(3):
            P.col(c, (150, 104, 56), 0.35); c.rectangle(x + 30 + k * 50, 700 - h + 40 + (k * 31) % 60, 12, 18); c.fill()
    c = S.new(0.74); P.ground(c, 840, (30, 30, 30), (12, 12, 12))
    c.move_to(520, 480); c.curve_to(560, 190, 1360, 190, 1400, 480); P.lgrad(c, 520, 200, 1400, 480, [(0, (70, 74, 76)), (1, (30, 33, 36))]); c.fill()     # dome
    for k in range(5):
        y = 480 - k * 22; w = 880 + 20 - k * 30; P.col(c, (0, 0, 0), 0.18); c.rectangle(960 - w / 2, y - 22, w, 3); c.fill()
    P.coursed(c, 500, 480, 920, 360, 60, (62, 60, 56), 3, lmin=1.5, lmax=3)                                                                              # rotunda
    P.block(c, 660, 420, 600, 420, (50, 48, 46), 5, j=0.0, tex=False)
    for i in range(8):
        P.column(c, 690 + i * 77, 840, 34, 300, (86, 82, 78), i)
    P.block(c, 650, 486, 620, 44, (80, 76, 72), 7, j=0.0, tex=False); P.fillp(c, [(650, 486), (960, 370), (1270, 486)], (70, 67, 64))
    P.col(c, (5, 5, 6)); c.rectangle(910, 620, 100, 220); c.fill()
    S.glow(960, 760, 240, (190, 120, 60), 0.74, strength=0.25, flicker=0.12)
    for (x, fl) in [(560, False), (1420, True), (1100, False)]:
        P.figure(c, x, 850, 54, (6, 6, 7), flip=fl)
    S.set(light=(0.09, 14))
    c = S.new(1.0); P.ground(c, 1040, (7, 7, 8))
    for x in range(-460, 2400, 120):
        P.line(c, [(x, 1040), (x - 60, 1350)], (16, 16, 18), 2, 0.6)
    S.drift('mist', 0.8, 700, 900, (90, 100, 120), 0.12, v=(-5, 0))
    P.label(S, 'the Pantheon', 'You come upon the Pantheon', sub='in use for about nineteen hundred years', y=150)


def coffers(c, cx, cy, R, rings=5, n=28, a0=math.pi, a1=2 * math.pi, k=0.62, rgb=(60, 60, 58)):
    """Coffered dome seen from inside: rings of sunken panels shrinking toward the oculus."""
    for r in range(rings):
        r0 = R * (1 - 0.15 * r); r1 = R * (1 - 0.15 * (r + 1) + 0.03)
        for i in range(n):
            b0 = a0 + (a1 - a0) * (i + 0.12) / n; b1 = a0 + (a1 - a0) * (i + 0.88) / n
            pts = [(cx + r0 * math.cos(b0), cy + r0 * k * math.sin(b0)), (cx + r0 * math.cos(b1), cy + r0 * k * math.sin(b1)),
                   (cx + r1 * math.cos(b1), cy + r1 * k * math.sin(b1)), (cx + r1 * math.cos(b0), cy + r1 * k * math.sin(b0))]
            P.fillp(c, pts, P.mix(rgb, (0, 0, 0), 0.5))
            mx = sum(p[0] for p in pts) / 4; my = sum(p[1] for p in pts) / 4
            P.fillp(c, [(mx + (p[0] - mx) * 0.6, my + (p[1] - my) * 0.6) for p in pts], P.mix(rgb, (0, 0, 0), 0.72))


@scene(8, 'Then you walk through the doors', cam='up')
def pan_inside(S):
    c = S.new(0.3); P.sky(c, (30, 30, 30), (20, 20, 20))
    c = S.new(0.55)     # the dome
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 960, 200, 80, 1500, [(0, (74, 74, 70)), (1, (22, 22, 22))]); c.fill()
    coffers(c, 960, 620, 1300, k=0.55, a0=math.pi * 0.98, a1=math.pi * 2.02, n=30)
    P.col(c, (20, 30, 46)); c.save(); c.translate(960, 180); c.scale(1, 0.5); c.arc(0, 0, 150, 0, 6.2832); c.fill(); c.restore()       # the oculus, open to the sky
    for i in range(14):
        P.col(c, (150, 150, 140), 0.5); c.arc(900 + (i * 37) % 120, 160 + (i * 23) % 40, 1.4, 0, 6.2832); c.fill()
    c = S.new(0.76)     # the drum wall with niches and columns
    P.block(c, P.X0, 640, P.X1 - P.X0, 60, (66, 62, 56), 3, j=0.0, tex=False)
    P.lgrad(c, 0, 700, 0, 1100, [(0, (50, 46, 42)), (1, (26, 24, 22))]); c.rectangle(P.X0, 700, P.X1 - P.X0, 400); c.fill()
    for i in range(7):
        x = -300 + i * 420
        P.col(c, (16, 15, 14)); c.move_to(x, 1080); c.line_to(x, 830); c.curve_to(x, 730, x + 200, 730, x + 200, 830); c.line_to(x + 200, 1080); c.fill()
        P.column(c, x - 40, 1080, 34, 330, (78, 70, 60), i); P.column(c, x + 240, 1080, 34, 330, (78, 70, 60), i + 9)
    S.glow(520, 600, 150, (200, 180, 130), 0.76, strength=0.4, flicker=0.03, move=(520, 180))      # the circle of sunlight, travelling
    S.glow(520, 600, 60, (210, 190, 140), 0.76, strength=0.45, flicker=0.03, move=(520, 180))
    c = S.new(1.0); P.ground(c, 1080, (14, 13, 12))
    P.figure(c, 760, 1090, 90, (5, 5, 5)); P.figure(c, 1240, 1092, 84, (5, 5, 5), flip=True)
    S.drift('dust', 1.0, 0, 1100, (200, 190, 150), 0.14, v=(2, 2))
    P.label(S, 'the oculus', 'At its very top there is a round opening', sub='about thirty feet across, open to the sky', x=1250, y=980)


@scene(8, 'The proportions are very simple.', cam='in')
def pan_section(S):
    c = S.new(0.3); P.sky(c, (8, 12, 20), (18, 26, 36), yh=1100); S.stars(n=240, ymax=900)
    c = S.new(0.6); P.ground(c, 900, (20, 22, 24), (8, 9, 10))
    c = S.new(0.78)
    R = 330; cx, cy = 960, 570
    c.arc(cx, cy, R + 60, math.pi, 2 * math.pi); c.line_to(cx + R + 90, cy); c.line_to(cx + R + 90, cy + R); c.line_to(cx - R - 90, cy + R); c.line_to(cx - R - 90, cy); c.close_path()
    P.lgrad(c, 0, 200, 0, 900, [(0, (74, 74, 72)), (1, (48, 48, 48))]); c.fill()
    c.arc(cx, cy, R, math.pi, 2 * math.pi); c.line_to(cx + R, cy + R); c.line_to(cx - R, cy + R); c.close_path(); P.col(c, (12, 15, 20)); c.fill()
    P.col(c, (12, 15, 20)); c.rectangle(cx - 34, cy - R - 64, 68, 70); c.fill()            # oculus
    c = S.new(0.78, at='If you could set a great ball inside the room', fade=6)
    c.arc(cx, cy, R - 4, 0, 6.2832); P.rgrad(c, cx - 90, cy - 110, 20, R, [(0, (96, 110, 120), 0.5), (1, (40, 56, 70), 0.25)]); c.fill()
    c.arc(cx, cy, R - 4, 0, 6.2832); P.col(c, (150, 170, 176), 0.6); c.set_line_width(2); c.set_dash([8, 9]); c.stroke(); c.set_dash([])
    c = S.new(0.78, at='The dome is about one hundred and forty-two feet across', fade=4)
    P.arrow(c, cx, cy + R + 50, cx + R, cy + R + 50, a=0.6); P.arrow(c, cx, cy + R + 50, cx - R, cy + R + 50, a=0.6); P.note(c, '142 feet across', cx, cy + R + 96, 24, align='c')
    P.arrow(c, cx + R + 150, cy, cx + R + 150, cy - R, a=0.6); P.arrow(c, cx + R + 150, cy, cx + R + 150, cy + R, a=0.6); P.note(c, '142 feet high', cx + R + 176, cy + 8, 24)
    c = S.new(1.0); P.ridge(c, 1060, 8, 3, (6, 7, 8), freq=1 / 700)
    S.drift('dust', 1.0, 100, 1000, (150, 160, 170), 0.1, v=(3, -1))


@scene(8, 'The building we see was put up under the emperor Hadrian', cam='right')
def pan_front(S):
    P.night(S, 'violet', yh=300, stars=200)
    c = S.new(0.5); c.move_to(P.X0, 300); c.curve_to(300, -200, 1620, -200, P.X1, 300); P.col(c, (34, 34, 44)); c.fill()
    c = S.new(0.78)
    P.fillp(c, [(P.X0, 300), (960, -80), (P.X1, 300)], (64, 60, 62)); P.fillp(c, [(-200, 290), (960, -30), (2120, 290)], (46, 44, 48))
    P.block(c, P.X0, 300, P.X1 - P.X0, 150, (82, 78, 74), 3, j=0.0, tex=False)
    P.text(c, 'M · AGRIPPA · L · F · COS · TERTIVM · FECIT', 960, 400, 56, (30, 28, 28), 0.9, spacing=6, align='c')
    P.block(c, P.X0, 450, P.X1 - P.X0, 40, (70, 66, 62), 4, j=0.0, tex=False)
    for i in range(9):
        P.column(c, -160 + i * 280, 1350, 110, 830, (84, 78, 74), i)
    S.set(light=(0.09, 14))
    c = S.new(1.0); P.lgrad(c, 0, 900, 0, 1350, [(0, (4, 4, 5), 0), (1, (4, 4, 5), 0.95)]); c.rectangle(P.X0, 900, P.X1 - P.X0, 450); c.fill()
    S.drift('dust', 1.0, 0, 1100, (150, 150, 170), 0.1, v=(4, -1))
    P.label(S, 'rebuilt under Hadrian', 'The building we see was put up under the emperor Hadrian', sub='dedicated around 126 CE — Agrippa’s name was kept on the front', y=1000)


@scene(8, 'The dome is made of concrete', cam='out')
def pan_grading(S):
    c = S.new(0.3); P.sky(c, (10, 10, 14), (24, 22, 22), yh=1100)
    c = S.new(0.55); P.ground(c, 960, (22, 20, 19), (9, 8, 8))
    c = S.new(0.78)
    cx, cy, Ro, Ri = 960, 940, 760, 640

    def band(a0, a1, rgb, thick0, thick1, seed, kind):
        n = 16; outer = []; inner = []
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n; u = (a - math.pi) / (math.pi / 2); u = u if u <= 1 else 2 - u
            th = thick0 + (thick1 - thick0) * 0
            ro = Ri + (Ro - Ri) * (1 - 0.72 * u)
            outer.append((cx + ro * math.cos(a), cy + ro * math.sin(a))); inner.append((cx + Ri * math.cos(a), cy + Ri * math.sin(a)))
        pts = outer + inner[::-1]
        P.poly(c, pts); P.col(c, rgb); c.fill()
        c.save(); P.poly(c, pts); c.clip()
        r = random.Random(seed)
        for _ in range(260):
            a = r.uniform(a0, a1); d = r.uniform(Ri, Ro); x, y = cx + d * math.cos(a), cy + d * math.sin(a); s = r.uniform(5, 13)
            if kind == 0:
                P.block(c, x, y, s * 1.6, s, (96, 92, 82), r.randint(0, 999), j=0.2, tex=False)
            elif kind == 1:
                P.block(c, x, y, s * 1.8, s * 0.6, (110, 66, 48), r.randint(0, 999), j=0.2, tex=False)
            else:
                P.col(c, (120, 118, 110), 0.7); c.arc(x, y, s * 0.5, 0, 6.2832); c.fill(); P.col(c, (40, 40, 40), 0.6); c.arc(x, y, s * 0.2, 0, 6.2832); c.fill()
        c.restore()
    P.col(c, CONC); c.rectangle(cx - Ro - 20, cy, 160, 200); c.fill(); c.rectangle(cx + Ro - 140, cy, 160, 200); c.fill()
    band(math.pi, math.pi * 1.5 - 0.09, (64, 64, 62), 0, 0, 0, -1); band(math.pi * 1.5 + 0.09, 2 * math.pi, (60, 60, 58), 0, 0, 0, -1)
    S.set(light=(0.06, 12, (200, 180, 150)))
    c2 = c
    for (phr, a0, a1, kind, lab, lx, ly) in [('those chunks are heavy stone', math.pi, math.pi * 1.17, 0, 'heavy travertine at the base · 21 feet thick', 330, 1000),
                                             ('the builders switched to broken tile and brick', math.pi * 1.17, math.pi * 1.33, 1, 'broken tile and brick', 300, 420),
                                             ('they used the lightest materials they had', math.pi * 1.33, math.pi * 1.5 - 0.09, 2, 'tufa and pumice at the top · 4 feet thick', 760, 130)]:
        c = S.new(0.78, at=phr, fade=5)
        band(a0, a1, (64, 64, 62), 0, 0, int(a0 * 100), kind); band(3 * math.pi - a1, 3 * math.pi - a0, (60, 60, 58), 0, 0, int(a0 * 100) + 1, kind)
        P.note(c, lab, lx, ly, 23)
    c = S.new(1.0); P.ground(c, 1100, (6, 6, 6))
    P.figure(c, 960, 1104, 60, (5, 5, 5))
    S.drift('dust', 1.0, 0, 1100, (200, 180, 150), 0.1, v=(2, 1))
    P.label(S, 'unreinforced concrete', 'The dome is made of concrete', sub='still the largest dome of its kind in the world', x=1250, y=1000)


@scene(8, 'Then there are the coffers.', cam='down')
def pan_coffers(S):
    c = S.new(0.3); P.sky(c, (20, 26, 38), (20, 26, 38))
    c = S.new(0.6)
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 960, -60, 100, 1700, [(0, (72, 72, 68)), (1, (24, 24, 24))]); c.fill()
    coffers(c, 960, -60, 1500, k=0.74, a0=0, a1=math.pi, n=24, rings=5)
    c.set_operator(P.CLEAR); c.save(); c.translate(960, -60); c.scale(1, 0.74); c.arc(0, 0, 360, 0, 6.2832); c.fill(); c.restore(); c.set_operator(P.OVER)
    c = S.new(0.8); P.ground(c, 940, (40, 36, 32), (16, 14, 13))        # the floor, very slightly sloped, with drain holes
    for i in range(9):
        for j in range(3):
            x = -300 + i * 300 + j * 60; y = 960 + j * 46
            P.fillp(c, [(x, y), (x + 280 + j * 14, y), (x + 296 + j * 16, y + 44), (x - 12, y + 44)], [(50, 40, 34), (40, 40, 44), (56, 50, 42)][(i + j) % 3], 0.7)
    c = S.new(0.8, at='Rain does come in through it.', fade=6)
    for (x, y) in [(860, 990), (960, 1010), (1060, 990), (910, 1040), (1010, 1040)]:
        P.col(c, (4, 4, 5)); c.save(); c.translate(x, y); c.scale(1, 0.5); c.arc(0, 0, 7, 0, 6.2832); c.fill(); c.restore()
    wet = P.ering(960, 1010, 330, 70, 30); P.fillp(c, wet, (60, 80, 96), 0.25); P.note(c, 'small drain holes in the floor', 960, 1120, 22, align='c')
    P.shimmer(S, 0.8, wet, seed=4, n=50, at='Rain does come in through it.')
    c = S.new(0.9, at='Rain does come in through it.', fade=8); r = random.Random(3)
    for i in range(300):
        x = 960 + r.uniform(-300, 300); y = r.uniform(-2000, 1000); P.line(c, [(x, y), (x, y + 34)], (150, 170, 190), 1.2, r.uniform(0.06, 0.25))
    S.set(vel=(0, 26))
    c = S.new(1.0); P.lgrad(c, 0, 1150, 0, 1350, [(0, (4, 4, 4), 0), (1, (4, 4, 4), 0.9)]); c.rectangle(P.X0, 1150, P.X1 - P.X0, 200); c.fill()
    P.label(S, '140 coffers', 'five rings of twenty-eight', sub='every hollow is concrete that did not have to be held up', x=130, y=860)


@scene(8, 'Modern concrete, for all its strength', cam='left')
def naples(S):
    P.night(S, 'dusk', yh=600, stars=110, clouds=0.25)
    c = S.new(0.42)
    c.move_to(700, 620); c.curve_to(900, 560, 1040, 330, 1120, 300); c.line_to(1180, 318); c.line_to(1230, 296); c.curve_to(1320, 340, 1500, 560, 1750, 620); P.lgrad(c, 0, 300, 0, 620, [(0, (60, 46, 58)), (1, (40, 34, 44))]); c.fill()
    S.drift('cloud', 0.42, 150, 330, (120, 100, 110), 0.16, v=(4, -0.6))
    c = S.new(0.66); P.ground(c, 610, (30, 40, 52), (10, 16, 22))
    bay = [(P.X0, 614), (P.X1, 614), (P.X1, 960), (P.X0, 960)]
    P.shimmer(S, 0.66, bay, n=240, seed=4, color=(170, 140, 130), amax=0.3)
    c = S.new(0.74)
    P.boat(c, 600, 760, 300, (10, 11, 13), sail=True); P.boat(c, 1500, 700, 200, (12, 13, 16), sail=True)
    S.set(xform=lambda t: (t * 1.6, math.sin(t * 0.4) * 1.5, 0, 0, 0))
    c = S.new(1.0)
    c.move_to(P.X0, 980); c.curve_to(500, 900, 1100, 1000, P.X1, 940); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path(); P.col(c, (12, 11, 11)); c.fill()
    for i in range(7):          # heaps and sacks of volcanic ash on the quay
        x = 200 + i * 240; P.fillp(c, [(x - 90, 1010), (x, 940 - (i % 2) * 20), (x + 90, 1010)], (38, 34, 34))
    for (x, fl) in [(420, False), (1300, True)]:
        P.figure(c, x, 1020, 90, (5, 5, 5), 'carry', flip=fl)
    S.drift('mist', 0.7, 560, 760, (140, 110, 120), 0.14, v=(6, 0))
    P.label(S, 'volcanic ash from the Bay of Naples', 'a volcanic ash from the Bay of Naples', sub='mixed with lime, it forms an unusually stable cement', y=150)


@scene(8, 'According to the team, the lumps act as a reserve.', cam='in')
def clasts(S):
    c = S.new(0.3); P.sky(c, (30, 30, 30), (30, 30, 30))
    c = S.new(0.6)
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 800, 400, 100, 1700, [(0, (74, 72, 68)), (1, (36, 35, 34))]); c.fill()
    r = random.Random(5)
    for i in range(240):        # aggregate
        x, y = r.uniform(P.X0, P.X1), r.uniform(P.Y0, P.Y1); s = r.uniform(14, 60)
        P.boulder(c, x, y, s * 1.4, s, r.choice([(60, 58, 54), (84, 60, 48), (52, 52, 56), (80, 78, 70)]), i, n=7, tex=False, lit=0.15)
    c = S.new(0.78)
    cl = []
    for i in range(46):         # lime clasts
        x, y = r.uniform(P.X0, P.X1), r.uniform(P.Y0, P.Y1); s = r.uniform(8, 22); cl.append((x, y, s))
        P.boulder(c, x, y, s * 2, s * 1.7, (150, 150, 142), 300 + i, n=9, tex=False, lit=0.2, edge=False)
    crack = [(300, -270), (420, 60), (380, 260), (560, 470), (700, 520), (760, 760), (980, 900), (1040, 1120), (1200, 1350)]
    c = S.new(0.78, at='When a crack forms in the concrete', fade=6)
    P.line(c, crack, (8, 8, 9), 9, 0.95); P.line(c, [(560, 470), (820, 420), (1000, 300)], (8, 8, 9), 5, 0.9)
    P.step_no(c, 1, 1240, 300); P.note(c, 'a crack forms, and runs through the lime', 1280, 300, 23)
    c = S.new(0.78, at='When rainwater then seeps into the crack', fade=6, until='filling the crack from the inside')
    P.line(c, crack, (60, 110, 140), 5, 0.8); P.step_no(c, 2, 1240, 380); P.note(c, 'rainwater seeps in and dissolves it', 1280, 380, 23)
    c = S.new(0.78, at='filling the crack from the inside', fade=9)
    P.line(c, crack, (140, 140, 132), 10, 0.95); P.line(c, [(560, 470), (820, 420), (1000, 300)], (140, 140, 132), 6, 0.95)
    P.step_no(c, 3, 1240, 460); P.note(c, 'new mineral hardens and fills the crack', 1280, 460, 23)
    c = S.new(1.0); P.rgrad(c, 960, 540, 600, 1700, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.75)]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    S.drift('dust', 1.0, 0, 1100, (200, 200, 190), 0.08, v=(2, 1))
    P.label(S, 'self-healing', 'In effect, the concrete heals itself.', sub='in tests, cracks sealed within two weeks', y=1000)


@scene(8, 'One part of the Pantheon', cam='right')
def formwork(S):
    P.night(S, 'dawn', yh=640, stars=60, clouds=0.25, sun=(300, 650))
    c = S.new(0.45); P.ridge(c, 630, 14, 3, (70, 62, 60), (48, 46, 48), freq=1 / 1600)
    c = S.new(0.76); P.ground(c, 900, (44, 40, 36), (16, 15, 14))
    cx, cy, R = 960, 900, 620
    P.coursed(c, cx - R - 90, 600, 90, 300, 50, (70, 66, 60), 3); P.coursed(c, cx + R, 600, 90, 300, 50, (70, 66, 60), 4)
    c.set_line_width(26); P.col(c, (70, 70, 66)); c.arc(cx, 600, R + 40, math.pi, math.pi * 1.3); c.stroke(); c.arc(cx, 600, R + 40, math.pi * 1.7, 2 * math.pi); c.stroke()      # dome partly cast
    c = S.new(0.76, at='The form for the Pantheon would have been', fade=6)
    c.set_line_width(9); P.col(c, WOOD, 0.9); c.arc(cx, 600, R, math.pi, 2 * math.pi); c.stroke()
    for k in range(13):
        a = math.pi + math.pi * k / 12; x, y = cx + R * math.cos(a), 600 + R * math.sin(a)
        P.line(c, [(x, y), (x, 900)], WOOD, 6, 0.75, dash=[14, 8])
    for y in (760, 620, 480, 340):
        w = math.sqrt(max(0, R * R - (600 - y) ** 2)) if y < 600 else R
        P.line(c, [(cx - w, y), (cx + w, y)], WOOD, 5, 0.75, dash=[14, 8])
    P.note(c, 'a great timber form — how it was built is not recorded', cx, 980, 23, align='c')
    for (x, y) in [(700, 900), (1200, 900), (860, 620), (1100, 480)]:
        P.figure(c, x, y, 50, INK, 'stand')
    S.set(light=None)
    S.walker([(300, 960), (1600, 970)], 0.76, h=50, speed=7, load=True)
    c = S.new(1.0); P.ridge(c, 1060, 10, 5, (9, 8, 7), freq=1 / 600)
    S.drift('dust', 1.0, 200, 1000, (200, 180, 140), 0.12, v=(4, -1))


@scene(8, 'In the year six hundred and nine', cam='in')
def oculus_up(S):
    c = S.new(0.22); P.sky(c, (8, 12, 24), (8, 12, 24)); S.stars(n=700, pole=(960, 540), speed=0.25, ymax=2000)
    c = S.new(0.62)
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 960, 540, 200, 1500, [(0, (66, 66, 64)), (1, (16, 16, 16))]); c.fill()
    coffers(c, 960, 540, 1560, k=1.0, a0=0, a1=2 * math.pi, n=28, rings=5)
    c.set_operator(P.CLEAR); c.arc(960, 540, 300, 0, 6.2832); c.fill(); c.set_operator(P.OVER)
    c.arc(960, 540, 304, 0, 6.2832); P.col(c, (90, 90, 86), 0.7); c.set_line_width(8); c.stroke()
    S.set(light=(0.08, 10))
    c = S.new(1.0); P.rgrad(c, 960, 540, 500, 1500, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.8)]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    S.drift('cloud', 0.3, 200, 900, (90, 100, 120), 0.12, v=(4, 1))


@scene(8, 'But there was another feature that nobody had explained.', cam='left')
def speckled_wall(S):
    P.night(S, 'teal', moonpos=(1500, 170), r=30, yh=420)
    c = S.new(0.45); P.ridge(c, 400, 40, 81, (20, 40, 46), (14, 28, 32), freq=1 / 900)
    c = S.new(0.78)     # an ancient town wall: facing stones fallen away, concrete core showing
    P.fillp(c, [(P.X0, 300), (500, 330), (1100, 300), (1700, 350), (P.X1, 320), (P.X1, 980), (P.X0, 980)], (66, 66, 62))
    r = random.Random(8)
    for i in range(700):
        x, y = r.uniform(P.X0, P.X1), r.uniform(330, 980); s = r.uniform(8, 26)
        P.boulder(c, x, y, s * 1.5, s, r.choice([(52, 52, 50), (80, 58, 46), (58, 58, 62), (76, 74, 66)]), i, n=6, tex=False, lit=0.12, edge=False)
    for i in range(170):
        P.col(c, (150, 150, 142), 0.9); c.arc(r.uniform(P.X0, P.X1), r.uniform(330, 980), r.uniform(2, 5.5), 0, 6.2832); c.fill()
    P.coursed(c, P.X0, 760, 900, 220, 56, (70, 66, 58), 4); P.coursed(c, 1500, 640, 900, 340, 56, (68, 64, 56), 5)
    P.ground(c, 980, (30, 32, 30), (12, 13, 12))
    P.figure(c, 1240, 990, 110, (6, 7, 7))
    S.set(light=(0.1, 14))
    c = S.new(1.0); P.ridge(c, 1060, 10, 82, (6, 8, 8), freq=1 / 600); P.grass(c, P.X0, P.X1, 1056, 300, (14, 22, 20), 36, 6)
    S.drift('dust', 1.0, 200, 1000, (150, 160, 160), 0.12, v=(-5, -1))
    P.label(S, 'lime clasts', 'They are bits of lime.', sub='tiny white lumps, long dismissed as a flaw', y=150)


@scene(8, 'The little white lumps, they found, had been formed at high temperature.', cam='out')
def hot_mixing(S):
    P.night(S, 'amber', yh=600, stars=70, clouds=0.2)
    c = S.new(0.45); P.ridge(c, 580, 20, 91, (60, 50, 46), (40, 36, 36), freq=1 / 1400)
    P.coursed(c, 1300, 380, 700, 220, 44, (60, 54, 50), 3)
    c = S.new(0.76); P.ground(c, 640, (44, 38, 32), (16, 14, 12))
    P.fillp(c, [(560, 800), (1360, 800), (1300, 900), (620, 900)], (50, 40, 30)); P.fillp(c, [(590, 806), (1330, 806), (1290, 850), (630, 850)], (96, 94, 88))    # mixing trough
    P.pebbles(c, 640, 808, 1280, 846, 60, (150, 150, 142), 3, 4, 9)
    for (x, fl, ps) in [(520, False, 'push'), (1400, True, 'push'), (900, False, 'carry'), (1120, True, 'bend')]:
        P.figure(c, x, 800 if ps != 'carry' else 790, 110, INK, ps, flip=fl)
    for i, x in enumerate([200, 290, 1640, 1730]):
        P.jar(c, x, 880, 120, (72, 50, 36))
    P.fillp(c, [(1560, 900), (1900, 900), (1820, 800), (1640, 800)], (120, 118, 110))     # heap of quicklime
    S.glow(960, 800, 330, (200, 150, 100), 0.76, strength=0.22, flicker=0.12)
    S.drift('cloud', 0.8, 380, 820, (170, 160, 150), 0.2, v=(2, -5), scale=200)            # steam rising from the mix
    c = S.new(1.0); P.ridge(c, 1050, 10, 92, (9, 8, 7), freq=1 / 600)
    P.label(S, 'hot mixing', 'The team called the process hot mixing.', sub='quicklime added directly to the mix, giving off great heat', y=150)
