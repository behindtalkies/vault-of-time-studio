# Chapter 3: The Great Pyramid.  Chapter 4: Derinkuyu.
import math, random
INK = (9, 13, 17); LIME = (86, 84, 72); LIMED = (52, 50, 44); SAND = (58, 50, 38); WOOD = (58, 44, 30)
TUFF = (74, 70, 62); ROCK = (30, 28, 26)


def desert(S, c_y=700, seed=1, col1=(54, 46, 36), col2=(22, 19, 16), depth=0.74):
    c = S.new(depth); P.ridge(c, c_y, 14, seed, col1, col2, freq=1 / 1700)
    return c


@scene(3, None, cam='in')
def map3(S):
    P.chapter_map(S, 30.4, 28.3, 96, (31.134, 29.979), 'Giza', 'Chapter Three', 'The Great Pyramid',
                  'Giza, on the west bank of the Nile, Egypt', 'c. 2600 BCE', -2600, -2560,
                  places=[(28.6, 26.6, 'EGYPT', 28), (35.6, 25.6, 'Red Sea', 22), (29.5, 32.6, 'Mediterranean Sea', 24), (33.9, 29.5, 'Sinai', 20)],
                  extra=[(32.9, 24.09, 'Aswan'), (32.66, 28.89, 'Wadi al-Jarf')])


@scene(3, 'The numbers are worth hearing slowly.', cam='out')
def pyr_whole(S):
    P.night(S, 'night', moonpos=(420, 200), r=32, yh=700)
    c = S.new(0.45); P.ridge(c, 690, 16, 3, (30, 36, 44), (22, 26, 30), freq=1 / 2000)
    P.pyramid(c, 1700, 692, 300, 190, (44, 48, 52), (26, 30, 34))
    c = S.new(0.7); P.ground(c, 720, (44, 40, 34), (20, 18, 16))
    P.pyramid(c, 940, 760, 1120, 640, (96, 98, 92), (46, 48, 48), off=0.18)
    for i in range(7):
        P.figure(c, 420 + i * 40, 770 + (i % 3) * 5, 14, (10, 10, 10))
    S.set(light=(0.09, 16))
    c = S.new(1.0); P.ridge(c, 1010, 20, 5, (9, 8, 7), freq=1 / 600); P.pebbles(c, P.X0, 1000, P.X1, 1100, 120, (30, 27, 22), 3)
    S.drift('sand', 0.9, 760, 1000, (120, 104, 80), 0.16, v=(16, 0))
    P.label(S, '481 feet tall when finished', 'the summit stood four hundred and eighty-one feet', sub='each side about 756 feet long')
    P.label(S, 'about 2.3 million blocks', 'It is built of roughly two point three million blocks', sub='the tallest structure on Earth for 38 centuries')


@scene(3, 'Most of the stone did not travel far.', cam='right')
def pyr_quarry(S):
    P.night(S, 'dawn', yh=600, stars=80, clouds=0.25, sun=(1700, 610))
    c = S.new(0.45); P.ridge(c, 590, 12, 7, (70, 62, 54), (50, 46, 42), freq=1 / 2000)
    P.pyramid(c, 420, 596, 420, 150, (86, 76, 62), (52, 46, 40), steps=9)
    c = S.new(0.74)   # stepped quarry face
    for i in range(5):
        y = 600 + i * 70
        P.coursed(c, P.X0, y, 1500 - i * 190 + 480, 70, 70, LIME if i % 2 else (78, 76, 66), 20 + i, lmin=1.6, lmax=3.4, var=0.2)
    P.fillp(c, [(P.X0, 950), (P.X1, 950), (P.X1, P.Y1), (P.X0, P.Y1)], (34, 30, 24))
    P.fillp(c, [(1020 - 0, 600), (P.X1, 620), (P.X1, 950), (260, 950)], (40, 36, 28))
    for (x, y) in [(1100, 880), (1260, 892), (1190, 800)]:
        P.block(c, x, y - 70, 130, 70, LIME, x, j=0.03)
    P.fillp(c, [(1420, 900), (1700, 900), (1730, 884), (1730, 916), (1410, 916)], WOOD)
    P.block(c, 1470, 826, 170, 74, LIME, 9, j=0.03)
    for i in range(6):
        P.figure(c, 1790 + i * 46, 912, 58, INK, 'pull', flip=True)
    P.rope(c, [(1730, 890), (2030, 876)], (110, 96, 70), 2.2)
    S.set(light=(0.07, 14, (190, 160, 120)))
    c = S.new(0.74, at='The fine white limestone for the outer casing came from Tura')
    P.block(c, 430, 846, 150, 86, (120, 120, 110), 4, j=0.02); P.note(c, 'fine white casing stone — from Tura', 505, 820, 22, align='c')
    c = S.new(0.74, at='And the granite for the burial chamber')
    P.block(c, 700, 860, 300, 72, (84, 56, 50), 5, j=0.02); P.note(c, 'granite, 25 to 80 tons — from Aswan', 850, 834, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1010, 10, 8, (10, 9, 8), freq=1 / 600)
    c = S.new(1.0, at='The tools were simple.')
    P.fillp(c, [(200, 1040), (430, 1028), (436, 1044), (204, 1058)], (112, 74, 44)); P.fillp(c, [(430, 1022), (470, 1036), (432, 1050)], (128, 86, 50))   # copper chisel
    P.fillp(c, [(560, 1030), (900, 1024), (900, 1044), (560, 1050)], (112, 74, 44))
    for i in range(16):
        P.fillp(c, [(566 + i * 21, 1050), (576 + i * 21, 1062), (586 + i * 21, 1050)], (112, 74, 44))                                                     # copper saw
    P.boulder(c, 1050, 1040, 90, 70, (40, 42, 44), 3)                                                                                                    # pounding stone
    P.note(c, 'copper chisel', 320, 1000, 20, align='c'); P.note(c, 'copper saw', 730, 1000, 20, align='c'); P.note(c, 'pounding stone', 1050, 990, 20, align='c')
    S.drift('dust', 1.0, 300, 1000, (190, 170, 130), 0.14, v=(6, -2))
    P.label(S, 'local limestone for the core', 'The core of the pyramid is local limestone', y=150)


@scene(3, 'For a long time, the builders themselves were almost invisible.', cam='left')
def workers_town(S):
    P.night(S, 'amber', yh=620, stars=90, clouds=0.25)
    c = S.new(0.42); P.ridge(c, 610, 12, 11, (60, 50, 44), (40, 36, 34), freq=1 / 2000)
    L, C, R, A = P.pyramid(c, 1250, 612, 760, 300, (80, 68, 54), (46, 40, 36), steps=14)
    P.fillp(c, [(A[0] - 150, A[1] + 118), A, (A[0] + 110, A[1] + 118)], (36, 32, 34))    # still unfinished at the top
    P.fillp(c, [(R[0] - 40, 612), (R[0] + 520, 612), (A[0] + 150, A[1] + 150)], (58, 50, 42))  # a construction ramp
    c = S.new(0.74); P.ground(c, 660, (44, 38, 30), (18, 16, 14))
    r = random.Random(4)
    for row in range(4):
        y = 720 + row * 74
        for k in range(9):
            x = -300 + k * 300 + (row % 2) * 120
            P.block(c, x, y - 40, 250, 40, (58, 50, 40), row * 20 + k, j=0.02, tex=False)
            for d in range(3):
                P.col(c, (150, 96, 46), 0.55); c.rectangle(x + 36 + d * 80, y - 26, 14, 26); c.fill()
            if (k + row) % 3 == 0:
                S.glow(x + 120, y - 14, 110, (190, 112, 52), 0.74, strength=0.26, flicker=0.2)
    for (x, y) in [(300, 860), (640, 790), (1010, 870), (1500, 800), (1820, 880)]:
        P.figure(c, x, y, 44, (8, 8, 8))
    S.walker([(200, 960), (1000, 980), (1900, 960)], 0.74, h=50, speed=7, load=True)
    S.walker([(1800, 905), (600, 915)], 0.74, h=44, speed=6, start=0.5)
    c = S.new(1.0); P.ridge(c, 1030, 12, 12, (9, 8, 7), freq=1 / 600)
    for i, x in enumerate([180, 420, 700, 1500, 1760]):   # bread moulds and jars
        P.jar(c, x, 1050, 90 + (i % 2) * 30, (70, 48, 34))
    S.drift('cloud', 0.8, 420, 700, (130, 104, 80), 0.1, v=(5, -1.5))
    P.label(S, 'the workers’ town at Giza', 'found the town where they lived', sub='housing for as many as 20,000 people', y=150)
    P.label(S, 'about 13,000 workers on average', 'One study has estimated the workforce', sub='perhaps 40,000 at the busiest times', y=150)


@scene(3, 'And then, in twenty thirteen', cam='in')
def wadi(S):
    P.night(S, 'teal', moonpos=(1500, 190), r=30, yh=560)
    c = S.new(0.42); P.ground(c, 560, (12, 34, 42), (8, 22, 28)); P.ridge(c, 548, 10, 4, (18, 34, 40), (14, 30, 38), freq=1 / 2200, bottom=570)
    P.shimmer(S, 0.42, [(P.X0, 566), (P.X1, 566), (P.X1, 700), (P.X0, 700)], n=160, seed=9, amax=0.3)
    c = S.new(0.72)
    c.move_to(P.X0, 500); c.curve_to(200, 430, 700, 470, 1050, 600); c.curve_to(1400, 720, 1900, 700, P.X1, 720); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path()
    P.lgrad(c, 0, 450, 0, 1300, [(0, (60, 52, 42)), (1, (20, 18, 15))]); c.fill()
    for i in range(9):      # storage caves cut into the hillside
        x = -200 + i * 150; y = 640 + i * 12
        P.col(c, (8, 8, 9)); c.move_to(x, y + 70); c.line_to(x, y + 18); c.curve_to(x, y - 8, x + 70, y - 8, x + 70, y + 18); c.line_to(x + 70, y + 70); c.fill()
        if i % 2 == 0:
            P.block(c, x + 6, y + 26, 58, 44, (74, 66, 54), i, j=0.05)
    P.boat(c, 1500, 716, 200, (10, 12, 14), sail=False)
    S.set(light=(0.07, 16))
    c = S.new(1.0); P.ridge(c, 1000, 10, 14, (9, 8, 7), freq=1 / 600)
    c = S.new(1.0, at='Hidden away there were rolls of papyrus', fade=5)
    for i, (x, y, w) in enumerate([(700, 1010, 300), (760, 1050, 360), (1100, 1030, 260)]):
        P.fillp(c, [(x, y), (x + w, y - 8), (x + w, y + 22), (x, y + 30)], (104, 92, 64))
        P.col(c, (84, 72, 48)); c.save(); c.translate(x, y + 15); c.scale(0.5, 1); c.arc(0, 0, 15, 0, 6.2832); c.fill(); c.restore()
        for k in range(5):
            P.line(c, [(x + 30, y + 4 + k * 5), (x + w - 20, y - 3 + k * 5)], (50, 40, 26), 1.2, 0.6)
    P.lamp(S, 960, 1040, 1.0, r=380, strength=0.22)
    P.label(S, 'Wadi al-Jarf, on the Red Sea', 'at a place called Wadi al-Jarf', sub='an ancient harbour with some thirty storage caves', y=150)
    P.label(S, 'the oldest inscribed papyri ever found', 'Hidden away there were rolls of papyrus', y=150)


@scene(3, 'One of them was a logbook.', cam='right')
def merer_boat(S):
    P.night(S, 'dawn', yh=600, stars=70, clouds=0.25, sun=(300, 610))
    c = S.new(0.42); P.ridge(c, 590, 22, 9, (74, 66, 60), (50, 48, 48), freq=1 / 1500)
    P.pyramid(c, 1560, 596, 330, 190, (92, 84, 72), (56, 52, 48))
    for x in range(-400, 2400, 170):
        P.palm(c, x + (x * 7) % 60, 606, 60 + (x * 3) % 24, (30, 30, 30), x)
    c = S.new(0.66); P.ground(c, 610, (46, 58, 62), (16, 26, 30))
    river = [(P.X0, 612), (P.X1, 612), (P.X1, 1000), (P.X0, 1000)]
    P.shimmer(S, 0.66, river, n=260, seed=2, color=(170, 150, 120), amax=0.3)
    c = S.new(0.8)   # the boat with its load, moving slowly downstream
    P.boat(c, 700, 800, 520, (12, 13, 14), sail=True, cargo=4)
    for i in range(5):
        P.figure(c, 560 + i * 70, 780, 46, (8, 9, 9), 'stand')
    S.set(xform=lambda t: (t * 2.0, math.sin(t * 0.5) * 2.0, 0, 0, 0))
    c = S.new(1.0)
    c.move_to(P.X0, 1010); c.curve_to(400, 960, 1200, 1040, P.X1, 980); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path(); P.col(c, (9, 11, 10)); c.fill()
    r = random.Random(3); c.set_line_width(2)
    for i in range(240):    # reeds
        x = r.uniform(P.X0, P.X1); h = r.uniform(60, 170); P.col(c, (10, 14, 12))
        c.move_to(x, 1030); c.curve_to(x, 1030 - h * 0.6, x + 8, 1030 - h * 0.9, x + r.uniform(-20, 26), 1030 - h); c.stroke()
    S.drift('mist', 0.72, 560, 760, (170, 150, 130), 0.14, v=(6, 0))
    P.label(S, 'the logbook of Merer', 'It was kept by an official named Merer', sub='kept day by day, morning and afternoon', y=150)
    P.label(S, 'from the quarries at Tura to Giza', 'His team sailed to the quarries at Tura', sub='dated to the 27th year of Khufu', y=150)


@scene(3, 'Which brings us to the part that is still argued over', cam='out')
def ramps(S):
    P.night(S, 'dusk', yh=680, stars=120, clouds=0.25)
    c = S.new(0.45); P.ridge(c, 670, 12, 21, (50, 44, 50), (34, 32, 36), freq=1 / 2000)
    c = S.new(0.72); P.ground(c, 720, (48, 42, 34), (20, 18, 15))
    L, C, R, A = P.pyramid(c, 860, 780, 1100, 620, (84, 76, 62), (44, 40, 36), steps=22, off=0.2)
    P.fillp(c, [(A[0] - 300, A[1] + 300), A, (A[0] + 260, A[1] + 300)], (20, 22, 34))   # upper courses not yet built
    P.line(c, [(A[0] - 300, A[1] + 300), (A[0] + 15, A[1] + 314), (A[0] + 260, A[1] + 300)], (96, 88, 72), 3)
    S.set(light=(0.07, 14))
    c = S.new(0.72, at='described the stones being levered up step by step', fade=5)
    for i in range(4):
        x, y = 420 + i * 58, 700 - i * 62
        P.block(c, x, y - 30, 46, 30, LIME, i, j=0.04); P.log(c, x - 46, y + 6, x + 6, y - 18, 3); P.figure(c, x - 50, y + 10, 30, INK, 'push')
    P.note(c, 'levered up, step by step', 250, 520, 22, align='c')
    c = S.new(0.72, at='described earthen ramps', fade=5)
    P.fillp(c, [(R[0] - 30, 780), (R[0] + 760, 786), (A[0] + 250, A[1] + 310)], (62, 54, 42))
    P.line(c, [(R[0] + 760, 786), (A[0] + 250, A[1] + 310)], (90, 80, 62), 2, 0.6)
    P.note(c, 'an earthen ramp', 1900, 640, 22, align='c')
    for k in range(3):
        u = 0.25 + k * 0.25; x = R[0] + 760 + (A[0] + 250 - R[0] - 760) * u; y = 786 + (A[1] + 310 - 786) * u
        P.block(c, x - 20, y - 24, 40, 22, LIME, k, j=0.04)
        for j in range(5):
            P.figure(c, x - 40 - j * 17, y - 6 - j * 6.6, 22, INK, 'pull')
    c = S.new(1.0); P.ridge(c, 1020, 14, 22, (9, 8, 7), freq=1 / 600); P.pebbles(c, P.X0, 1010, P.X1, 1100, 100, (30, 27, 22), 3)
    S.drift('sand', 0.9, 760, 1000, (130, 110, 84), 0.15, v=(-14, 0))
    P.label(S, 'ramps, levers — no agreed answer', 'There is, at present, no agreed answer.', sub='how the upper courses were raised is still debated')


@scene(3, 'In twenty eighteen, a team working at an alabaster quarry', cam='up')
def hatnub(S):
    P.night(S, 'night', moonpos=(300, 160), r=28, yh=500)
    c = S.new(0.45); P.ridge(c, 480, 40, 31, (30, 34, 40), (20, 22, 26), freq=1 / 900, jag=10)
    c = S.new(0.74)   # quarry slope rising to the right
    P.fillp(c, [(P.X0, 980), (500, 960), (1500, 420), (P.X1, 380), (P.X1, P.Y1), (P.X0, P.Y1)], (50, 46, 38))
    P.lgrad(c, 0, 380, 0, 1300, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.6)]); c.rectangle(P.X0, 380, P.X1 - P.X0, 1000); c.fill()
    c = S.new(0.74, at='It was a steep ramp', fade=4)
    P.fillp(c, [(560, 936), (1460, 450), (1500, 500), (640, 980)], (70, 64, 52))                      # central ramp
    for side in (0, 1):                                                                                # two staircases
        for i in range(22):
            x = 520 + i * 41 + side * 130; y = 928 - i * 22.2 + side * 66
            P.fillp(c, [(x, y), (x + 40, y - 21), (x + 40, y - 8), (x, y + 13)], (40, 37, 31))
    P.step_no(c, 1, 420, 860); P.note(c, 'steep ramp between two staircases', 420, 900, 22, align='c')
    c = S.new(0.74, at='with rows of holes for wooden posts', fade=4)
    for side in (0, 1):
        for i in range(8):
            x = 600 + i * 112 + side * 96; y = 890 - i * 60.5 + side * 50
            P.line(c, [(x, y), (x, y - 64)], WOOD, 9)
    P.step_no(c, 2, 1620, 600); P.note(c, 'wooden posts set in rows of holes', 1700, 640, 22, align='c')
    t0 = S.time('a sledge carrying a block was tied by ropes')
    c = S.new(0.76, at='a sledge carrying a block was tied by ropes', fade=4)
    P.block(c, 700, 800, 120, 80, (104, 100, 88), 5, j=0.03); P.fillp(c, [(680, 884), (840, 884), (850, 896), (676, 896)], WOOD)
    S.set(xform=lambda t, t0=t0: (E.smooth((t - t0) / 60.0) * 330, -E.smooth((t - t0) / 60.0) * 178, -28.4, 760, 890))
    c = S.new(0.74, at='a sledge carrying a block was tied by ropes', fade=4)
    P.rope(c, [(900, 760), (1270, 560)], (120, 104, 76), 2.2); P.rope(c, [(1270, 560), (1180, 640)], (120, 104, 76), 2.2)
    for i in range(6):
        P.figure(c, 1150 - i * 44 + 96, 690 + i * 24, 44, INK, 'pull')
    P.step_no(c, 3, 620, 660); P.note(c, 'ropes around the posts multiply the pull', 620, 700, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1060, 10, 33, (8, 8, 7), freq=1 / 600)
    S.drift('dust', 1.0, 200, 1000, (150, 150, 140), 0.12, v=(5, -2))
    P.label(S, 'Hatnub, an alabaster quarry', 'called Hatnub', sub='in use by Khufu’s time at the latest', x=1180, y=960)


@scene(3, 'And the pyramid has other quiet secrets.', cam='in')
def voids(S):
    c = S.new(0.22); P.sky(c, (5, 8, 16), (14, 22, 34), yh=900); S.stars(n=360, ymax=880)
    c = S.new(0.3)      # muons: faint tracks falling slowly through everything
    r = random.Random(5)
    for i in range(160):
        x = r.uniform(P.X0, P.X1); y = r.uniform(-1500, 1300); l = r.uniform(30, 90)
        P.line(c, [(x, y), (x + l * 0.12, y + l)], (130, 170, 190), 1.2, r.uniform(0.08, 0.3))
    S.set(vel=(2.2, 18))
    c = S.new(0.7); P.ground(c, 900, (24, 22, 20), (10, 9, 8))
    A, L, R = (960, 190), (300, 900), (1620, 900)
    P.poly(c, [L, R, A]); P.lgrad(c, 0, 190, 0, 900, [(0, (40, 44, 50), 0.9), (1, (28, 30, 34), 0.95)]); c.fill()
    P.poly(c, [L, R, A]); P.col(c, (110, 116, 112), 0.6); c.set_line_width(2); c.stroke()
    dk = (8, 10, 14)
    P.line(c, [(1250, 560), (1040, 760), (880, 620)], dk, 9)                    # entrance passage, ascending passage
    P.fillp(c, [(880, 620), (700, 462), (724, 440), (904, 598)], dk)             # the great gallery
    P.col(c, dk); c.rectangle(640, 430, 70, 44); c.fill()                        # king's chamber
    c.rectangle(900, 600, 50, 36); c.fill(); P.line(c, [(1040, 760), (930, 880)], dk, 8)
    P.note(c, 'gallery', 860, 540, 19); P.note(c, 'chamber', 560, 420, 19)
    c = S.new(0.7, at='They reported a large void', fade=6)
    P.fillp(c, [(840, 500), (690, 370), (712, 350), (862, 480)], (60, 84, 98), 0.85)
    P.note(c, 'the large void · at least 100 feet long', 960, 330, 22)
    S.glow(776, 426, 150, (90, 140, 170), 0.7, strength=0.3, flicker=0.25, rate=0.4).alpha
    c = S.new(0.7, at='a second, smaller space was confirmed', fade=6)
    P.fillp(c, [(1190, 500), (1120, 500), (1120, 484), (1190, 484)], (60, 84, 98), 0.85)
    P.note(c, 'corridor behind the north face', 1260, 470, 22)
    c = S.new(1.0); P.ridge(c, 1040, 10, 41, (6, 7, 8), freq=1 / 600)
    P.label(S, 'muon imaging', 'tiny particles that rain down', sub='particles from the upper atmosphere pass through the stone')


@scene(3, 'The casing stones that Merer', cam='left')
def core_today(S):
    P.night(S, 'deep', moonpos=(1480, 230), r=36, crescent=0.3, yh=700)
    c = S.new(0.45); P.ridge(c, 690, 12, 51, (20, 26, 34), (14, 18, 22), freq=1 / 2000)
    for i in range(40):     # far lights of the city
        S.glow(-300 + i * 70 + (i * 37) % 40, 684 + (i * 13) % 10, 22, (190, 140, 80), 0.45, strength=0.3, flicker=0.25, rate=0.6)
    c = S.new(0.72); P.ground(c, 720, (30, 30, 30), (12, 12, 12))
    P.pyramid(c, 900, 790, 1250, 700, (62, 66, 68), (30, 33, 36), steps=44, off=0.2)
    for i in range(9):
        P.block(c, 330 + i * 60, 792, 54, 34, (86, 90, 90), i, j=0.03)
    S.set(light=(0.09, 15))
    c = S.new(1.0); P.ridge(c, 1020, 14, 52, (7, 7, 7), freq=1 / 600)
    P.figure(c, 1560, 1024, 70, (5, 6, 6))
    S.drift('sand', 0.9, 780, 1000, (110, 110, 110), 0.12, v=(14, 0))


# ------------------------------------------------------------------ Chapter 4
@scene(4, None, cam='in')
def map4(S):
    P.chapter_map(S, 33.2, 39.1, 110, (34.735, 38.374), 'Derinkuyu', 'Chapter Four', 'Derinkuyu',
                  'Cappadocia, central Turkey', 'begun long ago — exact age unknown', -800, 1000,
                  places=[(35.7, 39.4, 'Cappadocia', 22), (33.5, 35.4, 'Mediterranean Sea', 24), (35.5, 43.0, 'Black Sea', 24)])


def chimney(c, x, base, h, w, rgb, seed=0, door=False):
    r = random.Random(seed)
    pts = [(x - w / 2, base), (x - w * 0.3, base - h * 0.5), (x - w * 0.12, base - h * 0.86), (x, base - h), (x + w * 0.14, base - h * 0.86), (x + w * 0.32, base - h * 0.5), (x + w / 2, base)]
    P.stone(c, pts, rgb, seed, lit=0.26)
    P.stone(c, [(x - w * 0.2, base - h * 0.84), (x - w * 0.06, base - h * 1.06), (x + w * 0.1, base - h * 1.05), (x + w * 0.22, base - h * 0.84)], P.mix(rgb, (0, 0, 0), 0.4), seed + 1)
    if door:
        for k in range(r.randint(1, 3)):
            dx = r.uniform(-0.2, 0.2) * w; dy = r.uniform(0.08, 0.5) * h
            P.col(c, (120, 76, 36), 0.7); c.rectangle(x + dx, base - dy - 16, 11, 16); c.fill()
        P.col(c, (6, 6, 6)); c.rectangle(x - 9, base - 30, 18, 30); c.fill()


@scene(4, 'In the middle of Turkey lies a high plateau', cam='right')
def chimneys(S):
    P.night(S, 'violet', moonpos=(1420, 190), r=34, yh=640)
    c = S.new(0.42); P.ridge(c, 600, 50, 3, (38, 34, 54), (26, 24, 36), freq=1 / 1000)
    r = random.Random(1)
    for i in range(26):
        x = -420 + i * 112 + r.uniform(-30, 30); chimney(c, x, 640 + r.uniform(-8, 14), r.uniform(70, 150), r.uniform(40, 70), (46, 42, 56), i)
    c = S.new(0.66); P.ridge(c, 720, 18, 4, (44, 40, 44), (22, 20, 22), freq=1 / 900)
    for i in range(12):
        x = -380 + i * 240 + r.uniform(-50, 50); chimney(c, x, 760 + r.uniform(-10, 20), r.uniform(190, 330), r.uniform(90, 140), TUFF, 40 + i)
    S.set(light=(0.09, 16))
    S.drift('mist', 0.72, 640, 860, (110, 100, 130), 0.18, v=(5, 0))
    c = S.new(1.0); P.ridge(c, 1010, 20, 5, (8, 8, 9), freq=1 / 500)
    chimney(c, 180, 1040, 520, 210, (20, 19, 20), 77); chimney(c, 1800, 1050, 430, 190, (18, 17, 18), 78)
    P.label(S, 'Cappadocia', 'called Cappadocia', sub='a landscape made by volcanic ash')
    P.label(S, 'tuff', 'a pale, crumbly rock called tuff', sub='soft enough to carve, firm enough to hold its shape')


@scene(4, 'Tuff has a useful double nature.', cam='in')
def rockhomes(S):
    P.night(S, 'dusk', yh=560, stars=110, clouds=0.25)
    c = S.new(0.45); P.ridge(c, 540, 40, 11, (50, 42, 50), (32, 28, 34), freq=1 / 900)
    c = S.new(0.74); P.ground(c, 800, (40, 36, 32), (16, 15, 14))
    r = random.Random(7)
    for i, (x, h, w) in enumerate([(260, 520, 330), (700, 640, 400), (1180, 560, 360), (1640, 680, 420), (2080, 500, 320), (-160, 560, 340)]):
        chimney(c, x, 830, h, w, TUFF, i)
        for k in range(5):
            dx = r.uniform(-0.22, 0.22) * w; dy = r.uniform(0.05, 0.55) * h
            P.col(c, (8, 8, 8)); c.move_to(x + dx, 830 - dy); c.line_to(x + dx, 830 - dy - 34); c.curve_to(x + dx, 830 - dy - 52, x + dx + 26, 830 - dy - 52, x + dx + 26, 830 - dy - 34); c.line_to(x + dx + 26, 830 - dy); c.fill()
            if k % 2 == 0:
                S.glow(x + dx + 13, 830 - dy - 22, 70, (190, 112, 52), 0.74, strength=0.34, flicker=0.2)
    for (x, ps, fl) in [(470, 'bend', False), (940, 'stand', True), (1420, 'bend', True)]:
        P.figure(c, x, 850, 70, INK, ps, flip=fl)
    S.set(light=(0.06, 14, (190, 150, 120)))
    S.walker([(100, 900), (1900, 915)], 0.74, h=58, speed=8, load=True)
    c = S.new(1.0); P.ridge(c, 1030, 14, 13, (8, 8, 8), freq=1 / 500)
    for i, x in enumerate([300, 380, 1500]):       # hand tools and a basket of cut rock
        P.line(c, [(x, 1060), (x + 70, 990)], WOOD, 6); P.fillp(c, [(x + 60, 980), (x + 96, 986), (x + 74, 1004)], (60, 60, 60))
    P.fillp(c, [(900, 1000), (1040, 1000), (1020, 1070), (920, 1070)], (50, 40, 28)); P.pebbles(c, 910, 985, 1030, 1004, 26, (70, 66, 58), 2, 6, 12)
    P.label(S, 'more than 360 underground settlements', 'One count lists', sub='known across Cappadocia', y=150)


@scene(4, 'In more recent times it was almost forgotten', cam='left')
def basement(S):
    c = S.new(0.3); P.sky(c, (4, 4, 5), (10, 9, 8), yh=1200)
    c.move_to(760, 1350); c.line_to(880, 340); c.curve_to(900, 200, 1060, 200, 1080, 340); c.line_to(1200, 1350); P.rgrad(c, 980, 700, 20, 520, [(0, (34, 28, 22)), (1, (6, 6, 6))]); c.fill()   # the passage beyond
    for i in range(5):
        P.col(c, (0, 0, 0), 0.4); c.set_line_width(3); c.arc(980, 620 + i * 20, 60 + i * 44, math.pi, 2 * math.pi); c.stroke()
    c = S.new(0.62)     # the hidden room behind the wall
    P.lgrad(c, 0, 0, 0, 1100, [(0, (20, 18, 16)), (1, (12, 11, 10))]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    c.set_operator(cairo_clear()); c.move_to(800, 1350); c.line_to(860, 420); c.curve_to(880, 250, 1080, 250, 1100, 420); c.line_to(1160, 1350); c.fill(); c.set_operator(cairo_over())
    c = S.new(0.82)     # the basement wall, broken through
    P.coursed(c, P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0 - 190, 86, (58, 52, 44), 3, lmin=1.3, lmax=2.4, var=0.25)
    c.set_operator(cairo_clear())
    hole = [(620, 1160), (600, 800), (680, 520), (840, 330), (1040, 300), (1230, 380), (1330, 600), (1360, 900), (1340, 1160)]
    P.poly(c, hole); c.fill(); c.set_operator(cairo_over())
    P.line(c, hole, (10, 9, 8), 10, 0.8)
    c = S.new(1.0); P.ground(c, 1090, (16, 14, 12), (6, 6, 6))
    r = random.Random(2)
    for i in range(22):
        P.block(c, 560 + r.uniform(0, 800), 1080 + r.uniform(-30, 30), r.uniform(50, 110), r.uniform(30, 60), (60, 54, 46), i, j=0.12)
    P.line(c, [(380, 1090), (470, 760)], WOOD, 9); P.block(c, 430, 730, 90, 50, (50, 50, 52), 5, j=0.05)   # the hammer left against the wall
    P.lamp(S, 300, 880, 0.82, r=560, strength=0.3)
    S.drift('dust', 1.0, 0, 1100, (190, 160, 120), 0.2, v=(3, 3))
    P.label(S, 'Derinkuyu, 1963', 'In nineteen sixty-three, a man in the town', sub='a hidden room behind a basement wall', x=1150)


def cairo_clear():
    import cairo
    return cairo.OPERATOR_CLEAR


def cairo_over():
    import cairo
    return cairo.OPERATOR_OVER


@scene(4, 'What he had opened was an entrance to a city.', cam='down')
def section(S):
    P.night(S, 'deep', yh=260, stars=200, clouds=0.15)
    c = S.new(0.5); P.ridge(c, 240, 14, 5, (18, 22, 28), (12, 14, 18), freq=1 / 1500, bottom=300)
    c = S.new(0.74)
    P.lgrad(c, 0, 250, 0, 1350, [(0, (48, 44, 38)), (1, (18, 16, 14))]); c.rectangle(P.X0, 250, P.X1 - P.X0, 1100); c.fill()
    P.speckle(c, P.X0, 260, P.X1, 1340, 1500, (10, 9, 8), 0.3, 3, 4)
    for i in range(16):         # the town on the surface
        x = 200 + i * 100; P.block(c, x, 214 - (i * 7) % 16, 70, 38 + (i * 7) % 16, (30, 30, 32), i, j=0.03, tex=False)
        if i % 3 == 0:
            P.col(c, (150, 96, 46), 0.6); c.rectangle(x + 28, 228, 10, 12); c.fill()
    r = random.Random(12); rooms = []
    for lvl in range(8):        # eight mapped levels
        y = 330 + lvl * 122; n = 7 - lvl // 2; x = 330 + lvl * 34 + r.uniform(-20, 20)
        for k in range(n):
            w = r.uniform(90, 190); h = r.uniform(52, 84)
            c.new_path(); rr = 22
            c.arc(x + rr, y + rr, rr, math.pi, 1.5 * math.pi); c.arc(x + w - rr, y + rr, rr, 1.5 * math.pi, 0); c.line_to(x + w, y + h); c.line_to(x, y + h); c.close_path()
            P.col(c, (9, 8, 8)); c.fill()
            rooms.append((x + w / 2, y + h / 2, lvl))
            if k:
                P.line(c, [(x - 30, y + h - 12), (x + 4, y + h - 12)], (9, 8, 8), 16)
            x += w + r.uniform(26, 50)
    for (x, y, lvl) in rooms:
        if lvl < 7 and r.random() < 0.5:
            P.line(c, [(x, y + 20), (x + 40, y + 122)], (9, 8, 8), 13)
    P.line(c, [(1500, 250), (1500, 1300)], (9, 8, 8), 30)       # main shaft
    for (x, y, lvl) in rooms[::3]:
        S.glow(x, y + 8, 60, (190, 116, 54), 0.74, strength=0.4, flicker=0.2)
    P.line(c, [(1640, 330), (1640, 1300)], (150, 156, 146), 1.2, 0.5); P.note(c, 'about 280 feet', 1660, 820, 22)
    c = S.new(1.0)
    P.lgrad(c, 0, 1000, 0, 1350, [(0, (4, 4, 4), 0), (1, (4, 4, 4), 0.9)]); c.rectangle(P.X0, 1000, P.X1 - P.X0, 350); c.fill()
    S.drift('dust', 1.0, 200, 1300, (170, 150, 120), 0.1, v=(2, 4))
    P.label(S, 'about 280 feet deep', 'It descends to about two hundred and eighty feet', sub='eight levels, or eighteen, depending on how they are counted', x=1150, y=180)
    P.label(S, 'more than 600 entrances', 'More than six hundred entrances', x=1150, y=180)


@scene(4, 'Imagine walking down into it.', cam='in', amt=0.14)
def tunnel(S):
    c = S.new(0.3); P.sky(c, (5, 5, 5), (5, 5, 5)); P.halo(c, 960, 560, 300, (150, 96, 50), 0.5)
    for k, (d, s, colr) in enumerate([(0.45, 0.34, (40, 34, 28)), (0.6, 0.52, (48, 42, 34)), (0.78, 0.76, (40, 35, 29)), (1.0, 1.1, (20, 18, 15))]):
        c = S.new(d)
        c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 960, 560, 300 * s, 1500 * s + 300, [(0, colr), (1, P.mix(colr, (0, 0, 0), 0.75))]); c.fill()
        w, h = 520 * s, 900 * s
        c.set_operator(cairo_clear()); c.move_to(960 - w / 2, 560 + h / 2); c.line_to(960 - w / 2, 560 - h * 0.2)
        c.curve_to(960 - w / 2, 560 - h * 0.56, 960 + w / 2, 560 - h * 0.56, 960 + w / 2, 560 - h * 0.2); c.line_to(960 + w / 2, 560 + h / 2); c.close_path(); c.fill(); c.set_operator(cairo_over())
        P.speckle(c, 0, 0, 1920, 1080, 500, (0, 0, 0), 0.25, 4, k)
        if k < 3:
            S.glow(960 - w * 0.62, 560 - h * 0.05, 120 * s + 30, (190, 116, 54), d, strength=0.4, flicker=0.2)
            P.col(c, (150, 96, 46), 0.8); c.arc(960 - w * 0.62, 560 - h * 0.05, 6 * s + 2, 0, 6.2832); c.fill()
    S.drift('dust', 1.0, 0, 1100, (190, 160, 120), 0.14, v=(1, 2))
    P.label(S, 'narrow passages, cool steady air', 'The passage is narrow, and the ceiling is low')


@scene(4, 'Near the top are the stables', cam='right')
def storerooms(S):
    c = S.new(0.3); P.sky(c, (12, 10, 9), (20, 17, 14), yh=1100)
    c = S.new(0.5)
    P.lgrad(c, 0, 0, 0, 1100, [(0, (34, 30, 25)), (1, (20, 18, 15))]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); c.fill()
    for x in range(-300, 2400, 520):       # vaulted room: arches cut in the back wall
        P.col(c, (9, 8, 7)); c.move_to(x, 860); c.line_to(x, 480); c.curve_to(x, 300, x + 300, 300, x + 300, 480); c.line_to(x + 300, 860); c.fill()
    c = S.new(0.74); P.ground(c, 860, (34, 30, 25), (14, 12, 10))
    for x in range(-420, 2400, 520):       # pillars of living rock
        P.block(c, x + 320, 200, 170, 680, (56, 50, 42), x, j=0.03, lit=0.2)
    for i, (x, h) in enumerate([(120, 150), (230, 120), (660, 170), (760, 130), (1180, 150), (1700, 160), (1810, 120)]):
        P.jar(c, x, 880, h, (78, 52, 36), band=(40, 28, 20))
    P.block(c, 1290, 800, 200, 80, (60, 54, 46), 7, j=0.04); P.block(c, 1340, 740, 100, 60, (70, 62, 52), 8, j=0.05); P.line(c, [(1390, 740), (1390, 640)], WOOD, 12)   # a press
    P.col(c, (10, 8, 7)); c.arc(420, 880, 70, math.pi, 2 * math.pi); c.fill()                                                                                       # clay oven
    S.glow(420, 860, 170, (200, 110, 46), 0.74, strength=0.5, flicker=0.25)
    P.lamp(S, 1560, 520, 0.74, r=300, strength=0.3)
    S.set(light=None)
    c = S.new(1.0)
    P.block(c, -260, -300, 330, 1700, (16, 14, 12), 3, j=0.01, tex=False); P.block(c, 1900, -300, 330, 1700, (16, 14, 12), 4, j=0.01, tex=False)
    P.ground(c, 1060, (8, 7, 6))
    S.drift('dust', 1.0, 0, 1100, (190, 160, 120), 0.15, v=(3, 1))
    P.label(S, 'stables, storerooms, kitchens, chapels', 'Near the top are the stables', sub='pillars of living rock hold up the floors above', x=600)


@scene(4, 'And all the way down, there is fresh air.', cam='down')
def airwater(S):
    P.night(S, 'night', yh=220, stars=200, clouds=0.15)
    c = S.new(0.74)
    P.lgrad(c, 0, 210, 0, 1350, [(0, (46, 42, 36)), (1, (18, 16, 14))]); c.rectangle(P.X0, 210, P.X1 - P.X0, 1140); c.fill()
    P.speckle(c, P.X0, 220, P.X1, 1340, 1400, (10, 9, 8), 0.3, 3, 9)
    dk = (9, 8, 8)
    P.line(c, [(960, 200), (960, 1120)], dk, 56)       # main shaft
    for i in range(6):                                 # staggered openings on each level
        y = 330 + i * 130; sd = 1 if i % 2 else -1
        P.line(c, [(960, y), (960 + sd * 420, y)], dk, 60); P.line(c, [(960 + sd * 420, y - 20), (960 + sd * 620, y - 20)], dk, 90)
    P.note(c, 'main shaft · about ten feet across', 1010, 270, 22)
    c = S.new(0.74, at='Smaller vents branch from it', fade=5)
    for i in range(6):
        y = 330 + i * 130; sd = 1 if i % 2 else -1
        for k in range(3):
            P.arrow(c, 960 + sd * 60, y - 6 + k * 6, 960 + sd * (240 + k * 60), y - 6 + k * 6, (130, 170, 190), 1.6, 0.4, head=9)
    for x in (300, 420, 540, 1380, 1500, 1620):
        P.line(c, [(x, 205), (x, 330)], dk, 7)
    P.note(c, 'narrow vents to the upper floors', 300, 190, 20)
    c = S.new(0.74, at='Water came from below.', fade=5)
    P.line(c, [(1760, 205), (1760, 1180)], dk, 24); wt = [(P.X0, 1180), (P.X1, 1180), (P.X1, 1350), (P.X0, 1350)]
    P.fillp(c, wt, (12, 30, 40), 0.9); P.note(c, 'well shaft to the water table · 180 feet', 1500, 1150, 22, align='r')
    P.shimmer(S, 0.74, wt, seed=3, n=120, at='Water came from below.')
    c = S.new(0.76)   # air: faint motes sinking down the shaft
    r = random.Random(3)
    for i in range(200):
        P.col(c, (150, 180, 190), r.uniform(0.1, 0.4)); c.arc(960 + r.uniform(-22, 22), r.uniform(-2400, 1100), r.uniform(1, 2.4), 0, 6.2832); c.fill()
    S.set(vel=(0, 16))
    c = S.new(1.0); P.lgrad(c, 0, -270, 0, 215, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0)]); c.rectangle(0, 0, 1, 1); c.fill()
    P.label(S, 'fresh air, all the way down', 'A main shaft, about ten feet across', x=130, y=1000)


@scene(4, 'And then there are the doors.', cam='in')
def doors(S):
    c = S.new(0.3); P.sky(c, (4, 4, 4), (8, 7, 6)); P.halo(c, 1300, 600, 420, (150, 96, 50), 0.35)
    c = S.new(0.55)
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.col(c, (26, 23, 19)); c.fill()
    c.set_operator(cairo_clear()); c.move_to(1040, 900); c.line_to(1040, 470); c.curve_to(1040, 300, 1500, 300, 1500, 470); c.line_to(1500, 900); c.fill(); c.set_operator(cairo_over())
    c = S.new(0.78)   # near wall with the doorway and the slot
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.lgrad(c, 0, 0, 1920, 0, [(0, (40, 36, 30)), (1, (54, 48, 40))]); c.fill()
    P.speckle(c, P.X0, P.Y0, P.X1, P.Y1, 1600, (0, 0, 0), 0.25, 4, 6)
    c.set_operator(cairo_clear()); c.move_to(900, 960); c.line_to(900, 420); c.curve_to(900, 180, 1600, 180, 1600, 420); c.line_to(1600, 960); c.fill(); c.set_operator(cairo_over())
    P.ground(c, 960, (22, 19, 16), (8, 7, 6))
    S.lamp = P.lamp(S, 520, 420, 0.78, r=420, strength=0.3)
    t0 = S.time('could be rolled across the passage')
    c = S.new(0.84)   # the rolling door
    P.col(c, (0, 0, 0), 0.4); c.save(); c.translate(560, 968); c.scale(1, 0.12); c.arc(0, 0, 330, 0, 6.2832); c.fill(); c.restore()
    c.arc(560, 640, 330, 0, 6.2832); P.rgrad(c, 470, 540, 30, 420, [(0, (92, 84, 72)), (1, (40, 36, 30))]); c.fill()
    P.col(c, (16, 14, 12)); c.arc(560, 640, 40, 0, 6.2832); c.fill()
    r = random.Random(4)
    for i in range(140):
        a = r.uniform(0, 6.28); d = r.uniform(50, 320); P.col(c, (10, 9, 8), 0.3); c.arc(560 + d * math.cos(a), 640 + d * math.sin(a), r.uniform(2, 6), 0, 6.2832); c.fill()

    def roll(t, t0=t0):
        u = E.smooth((t - t0 + 3) / 34.0); dx = 690 * u
        return (dx, 0, math.degrees(dx / 330.0), 560, 640)
    S.set(xform=roll)
    c = S.new(1.0); P.ground(c, 1100, (6, 5, 5))
    S.drift('dust', 1.0, 0, 1100, (190, 160, 120), 0.14, v=(2, 2))
    P.label(S, 'rolling stone doors', 'great rounded doors of stone', sub='closed from the inside, level by level', y=160)
    P.label(S, 'a refuge', 'It was a refuge.', sub='people, animals and food, sealed below', y=160)


@scene(4, 'And danger came often.', cam='left')
def refuge(S):
    P.night(S, 'dusk', yh=620, stars=120, clouds=0.3)
    c = S.new(0.42); f = P.ridge(c, 580, 50, 61, (48, 40, 52), (30, 28, 36), freq=1 / 900)
    for i in range(14):     # a distant line of torches crossing the plateau
        S.glow(1300 + i * 46, 596 + (i % 3) * 5, 26, (200, 130, 60), 0.42, strength=0.5, flicker=0.3, move=(-260, 10))
    c = S.new(0.7); g = P.ridge(c, 700, 16, 62, (40, 36, 36), (18, 17, 17), freq=1 / 1200)
    for i in range(12):
        x = 200 + i * 96; P.block(c, x, 690 - (i * 5) % 14, 74, 44 + (i * 5) % 14, (36, 33, 34), i, j=0.03, tex=False)
    c.set_line_width(1)
    P.col(c, (6, 6, 6)); c.rectangle(760, 716, 40, 30); c.fill(); S.glow(780, 736, 90, (190, 116, 54), 0.7, strength=0.4, flicker=0.2)     # a way down
    for k in range(9):
        P.figure(c, 880 + k * 44, 760 + (k % 2) * 6, 42, (7, 7, 7), 'walk', flip=True)
    P.figure(c, 1330, 770, 34, (7, 7, 7)); P.figure(c, 1400, 772, 30, (7, 7, 7))
    c = S.new(1.0); P.ridge(c, 1020, 16, 63, (7, 7, 7), freq=1 / 500)
    chimney(c, 1700, 1060, 500, 220, (16, 15, 16), 3)
    S.drift('mist', 0.8, 620, 860, (130, 110, 120), 0.14, v=(-5, 0))
    P.label(S, 'enlarged in Byzantine times', 'the underground cities were enlarged', sub='used again in the 14th century, and into the 20th')


@scene(4, 'So we know what it was', cam='in')
def digger(S):
    c = S.new(0.3); P.sky(c, (6, 5, 5), (12, 10, 9))
    c = S.new(0.55); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.rgrad(c, 1050, 560, 100, 1300, [(0, (58, 50, 40)), (1, (14, 12, 10))]); c.fill()
    r = random.Random(8)
    for i in range(240):    # pick marks on the rock face
        x, y = r.uniform(300, 1900), r.uniform(60, 880); P.line(c, [(x, y), (x + r.uniform(14, 40), y + r.uniform(20, 50))], (10, 9, 8), 2, 0.35)
    c = S.new(0.78); P.ground(c, 880, (30, 26, 22), (10, 9, 8))
    P.figure(c, 1080, 890, 330, (9, 8, 8), 'bend'); P.line(c, [(1150, 700), (1330, 560)], WOOD, 9); P.fillp(c, [(1300, 540), (1380, 560), (1330, 596)], (50, 50, 52))
    P.fillp(c, [(640, 800), (840, 800), (810, 900), (670, 900)], (56, 44, 30)); P.pebbles(c, 650, 776, 830, 804, 30, (74, 68, 58), 2, 8, 15)
    P.pebbles(c, 1100, 880, 1700, 960, 80, (66, 60, 52), 3, 6, 16)
    P.lamp(S, 760, 620, 0.78, r=520, strength=0.36)
    c = S.new(1.0)
    c.rectangle(P.X0, P.Y0, P.X1 - P.X0, P.Y1 - P.Y0); P.col(c, (7, 6, 6)); c.fill()
    c.set_operator(cairo_clear()); c.move_to(250, 1350); c.line_to(250, 380); c.curve_to(250, -80, 1700, -80, 1700, 380); c.line_to(1700, 1350); c.fill(); c.set_operator(cairo_over())
    S.drift('dust', 1.0, 0, 1100, (190, 160, 120), 0.2, v=(-2, 2))
    P.label(S, 'who began it — unknown', 'So there are theories.', sub='Hittites, Phrygians, or early Christians', x=330, y=1000)
