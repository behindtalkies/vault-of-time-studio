# Chapter 5: The Nazca Lines.  Chapter 6: The water of Petra.
import math, random
INK = (9, 13, 17); PAVE = (46, 34, 30); PALE = (112, 104, 84); WOOD = (58, 44, 30)
ROSE = (86, 58, 50); ROSED = (48, 32, 30)

HUM = [(0, 0), (150, -8), (300, -4), (330, 10), (300, 22), (360, 60), (420, 150), (380, 140), (340, 70), (300, 60), (330, 120), (300, 190), (280, 110),
       (240, 60), (200, 90), (150, 100), (60, 70), (40, 110), (0, 130), (20, 80), (-20, 110), (-60, 110), (-20, 60), (60, 50), (150, 40), (200, 30), (150, 20), (0, 8)]
SPIDER = [(0, 0), (30, -40), (70, -50), (40, -20), (80, -10), (120, -40), (90, 0), (130, 10), (160, 50), (110, 30), (90, 50), (120, 90), (80, 70), (60, 90),
          (40, 120), (30, 80), (0, 100), (-40, 120), (-10, 70), (-50, 60), (-80, 90), (-50, 40), (-90, 20), (-120, 40), (-80, 0), (-110, -30), (-60, -10), (-70, -50), (-30, -40), (0, 0)]


def glyph(c, pts, x, y, s, rgb=PALE, w=5, a=0.9, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P.poly(c, pts, False); c.restore(); P.col(c, rgb, a); c.set_line_width(w); c.stroke()


@scene(5, None, cam='in')
def map5(S):
    P.chapter_map(S, -76.4, -12.6, 92, (-75.13, -14.74), 'Nazca', 'Chapter Five', 'The Nazca Lines',
                  'the coastal desert of southern Peru', 'c. 1 – 700 CE', 1, 700,
                  places=[(-74.6, -9.6, 'PERU', 28), (-81.0, -14.6, 'Pacific Ocean', 24), (-72.2, -13.2, 'Andes', 20)], extra=[(-77.04, -12.05, 'Lima')])


def pampa(S, kind='dusk', yh=560, seed=1, **kw):
    P.night(S, kind, yh=yh, **kw)
    c = S.new(0.42); P.ridge(c, yh - 30, 90, seed, (52, 40, 48), (36, 30, 36), freq=1 / 800, jag=10)
    P.ridge(c, yh - 6, 30, seed + 1, (44, 36, 40), (34, 28, 30), freq=1 / 1100)
    return c


@scene(5, 'In the south of Peru', cam='right')
def nz_plain(S):
    pampa(S, 'dusk', stars=120, clouds=0.22)
    c = S.new(0.72); P.ground(c, 580, (54, 40, 34), (22, 16, 14))
    for i in range(7):
        y = 600 + i * i * 9; P.line(c, [(P.X0, y), (P.X1, y + 6)], (0, 0, 0), 2, 0.12)
    P.pebbles(c, P.X0, 620, P.X1, 1000, 1300, PAVE, 3, 2, 9)
    S.set(light=(0.05, 12, (190, 140, 110)))
    c = S.new(1.0); P.ridge(c, 1020, 10, 4, (10, 8, 7), freq=1 / 600); P.pebbles(c, P.X0, 1000, P.X1, 1100, 160, (34, 26, 22), 5, 8, 22)
    S.drift('sand', 0.9, 640, 980, (150, 110, 90), 0.1, v=(10, 0))
    S.drift('dust', 1.0, 300, 1000, (190, 150, 120), 0.1, v=(4, -1))
    P.label(S, 'one of the driest places on Earth', 'It is one of the driest places on Earth.', sub='a pavement of small stones, darkened by sun and air')


@scene(5, 'Some two thousand years ago', cam='in')
def nz_method(S):
    pampa(S, 'dawn', yh=420, seed=7, stars=60, clouds=0.2)
    c = S.new(0.74); P.ground(c, 440, (58, 44, 36), (26, 19, 16)); P.pebbles(c, P.X0, 460, P.X1, 1100, 1700, PAVE, 9, 3, 15)
    S.set(light=(0.05, 12, (190, 150, 120)))
    c = S.new(0.74, at='They picked up the dark stones and set them aside', fade=6)
    strip = [(900, 440), (980, 440), (1500, 1350), (300, 1350)]
    P.poly(c, strip); P.lgrad(c, 0, 440, 0, 1350, [(0, (100, 92, 76)), (1, (120, 110, 88))]); c.fill()
    P.speckle(c, 300, 440, 1500, 1350, 400, (70, 62, 50), 0.3, 3, 2)
    r = random.Random(4)
    for k in range(60):     # stones set aside along both edges
        u = r.uniform(0.02, 1); sd = r.choice((-1, 1))
        xl = 900 + (300 - 900) * u; xr = 980 + (1500 - 980) * u; y = 440 + 910 * u
        P.pebbles(c, (xl - 50 * u - 10) if sd < 0 else xr, y - 4, (xl) if sd < 0 else (xr + 50 * u + 10), y + 8, 4, (40, 30, 26), k, 4 + 14 * u, 6 + 18 * u)
    for (u, sd, ps) in [(0.3, -1, 'bend'), (0.42, 1, 'bend'), (0.62, -1, 'carry'), (0.2, 1, 'stand')]:
        x = (900 + (300 - 900) * u) if sd < 0 else (980 + 520 * u); y = 440 + 910 * u
        P.figure(c, x + sd * 30, y, 60 + 150 * u, INK, ps, flip=sd > 0)
    P.note(c, 'dark stones lifted and set aside', 1700, 800, 24, align='c'); P.note(c, 'the pale earth beneath shows as a line', 1700, 836, 22, align='c')
    c = S.new(1.0); P.pebbles(c, P.X0, 1040, P.X1, 1300, 90, (30, 22, 20), 6, 14, 34)
    S.drift('dust', 1.0, 300, 1000, (190, 160, 130), 0.12, v=(5, -1))


@scene(5, 'There are a great many of them.', cam='left')
def nz_aerial(S):
    c = S.new(0.3); P.sky(c, (30, 22, 22), (44, 32, 28), yh=1300); P.pebbles(c, P.X0, P.Y0, P.X1, P.Y1, 2600, (40, 30, 27), 2, 2, 7)
    for i in range(9):      # dry washes
        y = -200 + i * 190
        c.move_to(P.X0, y); c.curve_to(400, y + 90, 900, y - 60, 1500, y + 40); c.curve_to(1900, y + 100, 2200, y, P.X1, y + 60); P.col(c, (22, 16, 15), 0.5); c.set_line_width(14); c.stroke()
    c = S.new(0.74)
    for (x0, y0, x1, y1, w) in [(-400, 900, 2400, 200, 5), (-300, -100, 2300, 1200, 4), (200, 1350, 900, -270, 4), (1500, 1350, 1700, -270, 5), (-480, 500, 2400, 560, 3), (1000, -200, 2400, 900, 3)]:
        P.line(c, [(x0, y0), (x1, y1)], PALE, w, 0.75)
    P.fillp(c, [(1180, 1120), (1260, 1130), (1700, 520), (1690, 512)], PALE, 0.55)        # trapezoid
    pts = [(1420 + (20 + 9 * a) * math.cos(a), 300 + (20 + 9 * a) * math.sin(a) * 0.8) for a in [k * 0.25 for k in range(64)]]
    P.line(c, pts, PALE, 4, 0.8)                                                           # spiral
    glyph(c, HUM, 520, 520, 1.25, w=4.5, rot=-0.3); glyph(c, SPIDER, 1050, 840, 0.9, w=4)
    S.set(light=(0.05, 14, (200, 170, 130)))
    c = S.new(1.0)
    S.drift('cloud', 1.0, -270, 1350, (150, 120, 100), 0.14, v=(7, 2), scale=500)
    P.label(S, 'more than 800 straight lines', 'There are more than eight hundred straight lines', sub='some run for as much as thirty miles')
    P.label(S, 'about 70 figures of animals and plants', 'about seventy great pictures', sub='the largest stretch to 1,200 feet')


@scene(5, 'Most of this is credited to the Nasca people', cam='out')
def nz_pots(S):
    c = S.new(0.3); P.sky(c, (10, 8, 8), (24, 18, 15), yh=1100)
    c = S.new(0.5)      # woven cloth hanging behind
    P.lgrad(c, 0, 0, 0, 900, [(0, (60, 34, 30)), (1, (36, 22, 20))]); c.rectangle(P.X0, P.Y0, P.X1 - P.X0, 1000); c.fill()
    for i in range(34):
        x = P.X0 + i * 88
        for j in range(9):
            y = -200 + j * 110; cl = [(92, 70, 40), (40, 56, 56), (90, 44, 36)][(i + j) % 3]
            P.fillp(c, [(x + 44, y), (x + 80, y + 50), (x + 44, y + 100), (x + 8, y + 50)], cl, 0.55)
    c = S.new(0.76); P.ground(c, 800, (40, 30, 24), (14, 11, 9))
    for i, (x, h, cl) in enumerate([(430, 300, (96, 58, 40)), (900, 380, (104, 66, 44)), (1400, 280, (88, 54, 40)), (1760, 200, (98, 62, 42)), (120, 190, (90, 56, 40))]):
        P.jar(c, x, 840, h, cl, band=(34, 24, 20))
        glyph(c, HUM if i % 2 == 0 else SPIDER, x - h * 0.16, 840 - h * 0.52, h / 1300 if i % 2 == 0 else h / 800, rgb=(170, 150, 110), w=2.5, a=0.8)
    P.lamp(S, 1150, 640, 0.76, r=640, strength=0.34)
    c = S.new(1.0); P.ground(c, 1060, (8, 6, 6)); P.jar(c, 1880, 1160, 330, (30, 20, 16))
    S.drift('dust', 1.0, 100, 1000, (190, 150, 110), 0.14, v=(3, -2))
    P.label(S, 'the Nasca people', 'Most of this is credited to the Nasca people', sub='farmers, weavers and potters · c. 1 – 700 CE', y=150)


@scene(5, 'The drawing was a matter of proportion.', cam='right')
def nz_scale(S):
    pampa(S, 'violet', yh=400, seed=13, stars=160)
    c = S.new(0.74); P.ground(c, 420, (46, 36, 38), (22, 16, 16)); P.pebbles(c, P.X0, 440, P.X1, 1100, 1500, (40, 30, 30), 3, 3, 13)
    c = S.new(0.74, at='began with a small sketch or model', fade=4)
    P.block(c, 240, 760, 260, 190, (90, 76, 58), 3, j=0.03); glyph(c, SPIDER, 370, 840, 0.62, rgb=(40, 30, 24), w=3)
    P.step_no(c, 1, 370, 720); P.note(c, 'a small sketch', 370, 1000, 22, align='c')
    c = S.new(0.74, at='then enlarged it, step by step', fade=6)
    for k in range(7):
        a = -1.1 + k * 0.36
        P.line(c, [(370, 840), (370 + 1500 * math.cos(a) , 840 + 900 * math.sin(a) * 0.55)], (170, 170, 150), 1.4, 0.3, dash=[6, 10])
    glyph(c, SPIDER, 860, 800, 1.25, rgb=PALE, w=3, a=0.4)
    P.step_no(c, 2, 860, 600); P.note(c, 'enlarged, each part in proportion', 860, 1000, 22, align='c')
    c = S.new(0.74, at='one single, continuous line', fade=6)
    glyph(c, SPIDER, 1450, 760, 2.5, rgb=PALE, w=7, a=0.9)
    P.figure(c, 1150, 800, 60, INK, 'walk'); P.figure(c, 1760, 900, 70, INK, 'bend')
    P.step_no(c, 3, 1450, 470); P.note(c, 'one continuous line, made to be walked', 1480, 1040, 22, align='c')
    c = S.new(1.0); P.pebbles(c, P.X0, 1050, P.X1, 1300, 80, (28, 20, 20), 6, 14, 30)
    S.drift('dust', 1.0, 300, 1000, (160, 150, 150), 0.1, v=(-5, -1))


@scene(5, 'The first modern answer was astronomy.', cam='in')
def nz_sun(S):
    P.night(S, 'amber', yh=600, stars=70, clouds=0.25, sun=(960, 606))
    c = S.new(0.42); P.ridge(c, 596, 26, 3, (60, 44, 40), (44, 34, 32), freq=1 / 1300)
    c = S.new(0.74); P.ground(c, 610, (58, 42, 32), (20, 15, 12)); P.pebbles(c, P.X0, 640, P.X1, 1100, 1100, (44, 32, 26), 8, 3, 12)
    P.fillp(c, [(954, 610), (966, 610), (1130, 1350), (790, 1350)], (126, 110, 84), 0.9)      # the line running toward the sunset
    for (x0, x1) in [(-400, 700), (2300, 1200)]:
        P.line(c, [(x0, 1350), (x1, 610)], PALE, 3, 0.4)
    P.figure(c, 890, 1010, 130, (8, 7, 7))
    c = S.new(1.0); P.pebbles(c, P.X0, 1050, P.X1, 1300, 80, (26, 20, 17), 6, 14, 30)
    S.drift('sand', 0.9, 640, 980, (170, 120, 80), 0.1, v=(-10, 0))
    P.label(S, 'a book of the sky', 'He came to think of the desert as a vast book of the sky', sub='the astronomical idea — later tested, and challenged', y=150)


@scene(5, 'A second answer is water.', cam='left')
def nz_water(S):
    pampa(S, 'teal', yh=520, seed=23, moonpos=(1500, 180), r=30)
    c = S.new(0.6)
    c.move_to(500, 640); c.curve_to(700, 430, 1000, 400, 1300, 640); P.col(c, (30, 44, 46)); c.fill()        # a hill that is a source of water
    c = S.new(0.74); P.ground(c, 600, (36, 40, 38), (14, 15, 14)); P.pebbles(c, P.X0, 640, P.X1, 1100, 1100, (30, 30, 28), 8, 3, 12)
    for k in range(9):
        a = 0.25 + k * 0.33; P.line(c, [(900, 620), (900 + 2200 * math.cos(a), 620 + 1100 * math.sin(a))], PALE, 3.4, 0.6)
    bed = [(P.X0, 880), (300, 850), (900, 900), (1500, 860), (P.X1, 900), (P.X1, 960), (1500, 920), (900, 962), (300, 912), (P.X0, 944)]
    P.fillp(c, bed, (12, 28, 32)); P.shimmer(S, 0.74, bed, seed=3, n=90)
    c = S.new(0.74); glyph(c, SPIDER, 1500, 720, 0.7, w=3, a=0.7)
    S.set(light=(0.06, 14))
    c = S.new(1.0); P.pebbles(c, P.X0, 1050, P.X1, 1300, 80, (18, 20, 18), 6, 14, 30)
    for x in range(-400, 2400, 90):
        P.grass(c, x, x + 50, 1050, 9, (16, 30, 26), 60, x)
    S.drift('mist', 0.8, 800, 1000, (90, 130, 130), 0.16, v=(5, 0))
    P.label(S, 'lines and water', 'sixty-two points were identified', sub='straight lines fan out from hills that are sources of water', y=150)


@scene(5, 'A third answer, and the most widely held today', cam='out')
def nz_walk(S):
    pampa(S, 'dusk', yh=560, seed=33, stars=130)
    c = S.new(0.6); P.ground(c, 566, (46, 36, 36))
    for i, (x, w, h) in enumerate([(1500, 300, 70), (1750, 220, 50), (1300, 180, 40)]):      # adobe mounds of a ceremonial centre
        P.fillp(c, [(x - w / 2, 590), (x - w * 0.3, 590 - h), (x + w * 0.3, 590 - h), (x + w / 2, 590)], (40, 32, 34))
    c = S.new(0.76); P.ground(c, 600, (52, 40, 34), (20, 15, 13)); P.pebbles(c, P.X0, 630, P.X1, 1100, 1100, (42, 31, 27), 8, 3, 12)
    P.fillp(c, [(1480, 600), (1500, 600), (700, 1350), (200, 1350)], (118, 106, 84), 0.85)
    c = S.new(0.76)
    for i in range(12):
        u = 0.08 + i * 0.06; x = 1490 + (450 - 1490) * u * 1.3; y = 600 + 750 * u * 1.3
        P.figure(c, x, y, 30 + 190 * u, (8, 7, 7), 'walk', flip=True)
        if i % 3 == 0:
            S.glow(x + 8, y - (30 + 190 * u), 40 + 160 * u, (200, 124, 56), 0.76, strength=0.4, flicker=0.25)
    S.set(xform=lambda t: (t * 0.8, -t * 0.55, 0, 0, 0))
    c = S.new(1.0); P.pebbles(c, P.X0, 1060, P.X1, 1300, 70, (26, 20, 17), 6, 14, 30)
    S.drift('dust', 1.0, 300, 1000, (190, 150, 120), 0.1, v=(4, -1))
    P.label(S, 'paths for processions', 'the lines were paths', sub='made to be walked, as part of ceremonies', x=1150, y=960)


@scene(5, 'In twenty twenty-four, the picture gained', cam='right')
def nz_new(S):
    pampa(S, 'night', yh=360, seed=43, moonpos=(380, 150), r=28)
    c = S.new(0.72)
    c.move_to(P.X0, 520); c.curve_to(300, 380, 1100, 330, P.X1, 470); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path(); P.lgrad(c, 0, 350, 0, 1300, [(0, (48, 40, 40)), (1, (18, 14, 14))]); c.fill()
    P.pebbles(c, P.X0, 420, P.X1, 1100, 1300, (38, 30, 30), 8, 3, 12)
    c.move_to(P.X0, 900); c.curve_to(300, 760, 700, 980, 1100, 800); c.curve_to(1500, 640, 1900, 820, P.X1, 700)      # a winding footpath
    P.col(c, (96, 88, 74), 0.6); c.set_line_width(13); c.stroke()
    S.set(light=(0.07, 14))
    c = S.new(0.72, at='The new figures are mostly of a smaller, older kind.', fade=6)
    rel = (124, 114, 94)
    # small relief figures beside the path: a person, a llama, a head
    x, y = 520, 700
    P.col(c, rel, 0.85); c.arc(x, y - 96, 26, 0, 6.2832); c.fill(); c.rectangle(x - 22, y - 70, 44, 78); c.fill()
    P.line(c, [(x - 22, y - 60), (x - 60, y - 96)], rel, 12, 0.85); P.line(c, [(x + 22, y - 60), (x + 60, y - 96)], rel, 12, 0.85)
    P.line(c, [(x - 12, y + 8), (x - 16, y + 60)], rel, 13, 0.85); P.line(c, [(x + 12, y + 8), (x + 16, y + 60)], rel, 13, 0.85)
    x, y = 1180, 640
    P.col(c, rel, 0.85); c.rectangle(x - 60, y - 40, 120, 46); c.fill(); P.line(c, [(x + 50, y - 30), (x + 74, y - 100)], rel, 16, 0.85); c.rectangle(x + 62, y - 116, 40, 18); c.fill()
    for lx in (-48, -24, 26, 48):
        P.line(c, [(x + lx, y), (x + lx, y + 52)], rel, 11, 0.85)
    x, y = 1700, 600
    P.col(c, rel, 0.85); c.arc(x, y, 36, 0, 6.2832); c.fill(); P.col(c, (30, 24, 24)); c.arc(x - 12, y - 6, 5, 0, 6.2832); c.fill(); c.arc(x + 12, y - 6, 5, 0, 6.2832); c.fill()
    P.note(c, 'about 30 feet across · seen from the footpath', 1100, 1000, 22, align='c')
    S.walker([(-200, 890), (300, 800), (700, 930), (1100, 800), (1500, 690), (1900, 800), (2300, 720)], 0.72, h=44, speed=9)
    c = S.new(1.0); P.pebbles(c, P.X0, 1060, P.X1, 1300, 70, (22, 18, 18), 6, 14, 30)
    S.drift('dust', 1.0, 300, 1000, (150, 150, 150), 0.1, v=(-4, -1))
    P.label(S, '303 new figures', 'they confirmed three hundred and three new figures', sub='found with a computer system, then checked on foot', y=150)


# ------------------------------------------------------------------ Chapter 6
@scene(6, None, cam='in')
def map6(S):
    P.chapter_map(S, 34.6, 30.9, 118, (35.44, 30.33), 'Petra', 'Chapter Six', 'The Water of Petra',
                  'the sandstone mountains of southern Jordan', '4th century BCE – 1st century CE', -400, 106,
                  places=[(37.2, 31.6, 'JORDAN', 26), (35.0, 27.6, 'Red Sea', 20), (38.6, 28.6, 'Arabia', 24), (32.6, 32.9, 'Mediterranean Sea', 22), (31.2, 29.2, 'EGYPT', 24)])


@scene(6, 'You reach Petra the way travellers always have', cam='in', amt=0.14)
def siq(S):
    c = S.new(0.22); P.sky(c, (10, 16, 30), (40, 54, 70), yh=900); S.stars(n=160, ymax=700)
    c = S.new(0.45)     # the monument beyond, lit
    P.cliff(c, [(600, -270), (1320, -270), (1320, 1350), (600, 1350)], (96, 66, 54), 3, lit=0.3)
    P.facade(c, 960, 980, 380, 760, (112, 78, 62), cols=4, seed=5)
    c = S.new(0.74)
    P.cliff(c, [(P.X0, -270), (820, -270), (860, 200), (800, 620), (850, 1350), (P.X0, 1350)], ROSED, 4, strata=26)
    P.cliff(c, [(P.X1, -270), (1120, -270), (1060, 260), (1110, 700), (1070, 1350), (P.X1, 1350)], (40, 27, 26), 5, strata=26)
    c = S.new(1.0)
    P.cliff(c, [(P.X0, -270), (420, -270), (520, 300), (440, 800), (560, 1350), (P.X0, 1350)], (20, 14, 14), 6, strata=22, lit=0.05)
    P.cliff(c, [(P.X1, -270), (1560, -270), (1440, 380), (1500, 900), (1400, 1350), (P.X1, 1350)], (16, 11, 11), 7, strata=22, lit=0.05)
    P.figure(c, 900, 1130, 120, (6, 5, 5)); P.figure(c, 1010, 1140, 130, (6, 5, 5), flip=True)
    S.drift('dust', 1.0, 0, 1100, (200, 160, 130), 0.14, v=(1, 3))
    P.label(S, 'the Siq', 'through a crack in the mountain called the Siq', sub='a natural gorge more than a mile long', x=130, y=980)


@scene(6, 'Petra was the capital of the Nabataeans.', cam='left')
def caravan(S):
    P.night(S, 'night', moonpos=(1560, 200), r=32, crescent=0.25, yh=640)
    c = S.new(0.42); P.ridge(c, 600, 80, 9, (30, 34, 50), (20, 22, 32), freq=1 / 700, jag=12)
    c = S.new(0.66); f = P.ridge(c, 720, 60, 10, (34, 30, 34), (14, 13, 15), freq=1 / 1300)
    c = S.new(0.66)
    for i in range(11):
        x = 300 + i * 150; P.camel(c, x, f(x) + 6, 92, (8, 8, 10), load=True)
        if i % 2 == 0:
            P.figure(c, x + 74, f(x + 74) + 6, 50, (8, 8, 10), 'walk')
    S.set(xform=lambda t: (t * 2.2, 0, 0, 0, 0))
    c = S.new(1.0); P.ridge(c, 1000, 30, 11, (8, 7, 8), freq=1 / 600)
    S.drift('sand', 0.9, 760, 1000, (120, 110, 110), 0.12, v=(-14, 0))
    P.label(S, 'the Nabataeans', 'Petra was the capital of the Nabataeans.', sub='caravan traders in incense, spices and silk')


@scene(6, 'The puzzle of Petra is a simple one.', cam='out')
def petra_city(S):
    P.night(S, 'dusk', yh=520, stars=110, clouds=0.2)
    c = S.new(0.42); P.cliff(c, [(P.X0, 360), (300, 300), (800, 380), (1300, 280), (1900, 360), (P.X1, 300), (P.X1, 700), (P.X0, 700)], (70, 50, 50), 3, strata=14)
    c = S.new(0.7)
    P.cliff(c, [(P.X0, 480), (200, 430), (700, 470), (1200, 420), (1700, 460), (P.X1, 430), (P.X1, 860), (P.X0, 860)], ROSE, 4, strata=16)
    for i, (x, w, h) in enumerate([(240, 200, 260), (620, 260, 330), (1040, 180, 230), (1420, 280, 350), (1840, 200, 250)]):
        P.facade(c, x, 840, w, h, (98, 68, 58), cols=4, seed=i * 9)
    P.ground(c, 840, (44, 32, 28), (16, 12, 11))
    for i in range(16):
        x = 100 + i * 118; P.block(c, x, 880 + (i % 3) * 22, 64, 36, (56, 42, 36), i, j=0.03, tex=False)
        if i % 3 == 0:
            S.glow(x + 30, 900 + (i % 3) * 22, 70, (190, 112, 52), 0.7, strength=0.3, flicker=0.2)
    S.set(light=(0.06, 12, (200, 150, 120)))
    S.walker([(100, 990), (1800, 1000)], 0.7, h=40, speed=7); S.walker([(1700, 960), (200, 950)], 0.7, h=36, speed=6, start=0.4)
    c = S.new(1.0); P.ridge(c, 1040, 14, 13, (9, 7, 7), freq=1 / 600)
    S.drift('dust', 1.0, 300, 1000, (200, 160, 130), 0.1, v=(5, -1))
    P.label(S, 'about six inches of rain a year', 'This region receives about six inches of rain', sub='for a city of twenty thousand people or more', y=150)


@scene(6, 'First, they brought water from springs.', cam='right')
def siq_channel(S):
    c = S.new(0.3); P.sky(c, (12, 10, 12), (28, 20, 20), yh=1100)
    c = S.new(0.6); P.cliff(c, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, 760), (P.X0, 700)], ROSE, 3, strata=30)
    P.ground(c, 720, (36, 26, 24), (14, 10, 10))
    c = S.new(0.8)
    P.cliff(c, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, 940), (P.X0, 1000)], (74, 50, 44), 5, strata=34)
    c = S.new(0.8, at='you can see the channel carved into the cliff', fade=4)
    ch = [(P.X0, 600), (P.X1, 548), (P.X1, 610), (P.X0, 662)]
    P.fillp(c, ch, (30, 20, 18)); P.line(c, [(P.X0, 600), (P.X1, 548)], (110, 80, 66), 3, 0.6)
    P.step_no(c, 1, 300, 560); P.note(c, 'a channel cut along the cliff', 340, 560, 22)
    c = S.new(0.8, at='It was made of short sections of fired clay', fade=5)
    for i in range(26):
        x = -470 + i * 112; y = 628 - (x + 480) * 0.018
        P.lgrad(c, 0, y - 22, 0, y + 22, [(0, (150, 96, 66)), (1, (84, 50, 36))]); c.rectangle(x, y - 22, 104, 44); c.fill()
        P.col(c, (60, 36, 28)); c.rectangle(x + 100, y - 26, 12, 52); c.fill()
    P.step_no(c, 2, 1100, 700); P.note(c, 'clay pipe sections, fitted end to end', 1140, 700, 22)
    c = S.new(0.8, at='By one engineer', fade=5)
    wat = [(P.X0, 628), (P.X1, 576), (P.X1, 590), (P.X0, 642)]
    P.fillp(c, wat, (40, 80, 96), 0.55)
    P.shimmer(S, 0.8, wat, seed=5, n=120, at='By one engineer', color=(140, 180, 190))
    c = S.new(1.0); P.ground(c, 1060, (10, 7, 7)); P.figure(c, 1650, 1070, 220, (7, 5, 5))
    S.drift('dust', 1.0, 0, 1100, (200, 160, 130), 0.12, v=(2, 2))
    P.label(S, 'the spring of Ain Mousa', 'the spring called Ain Mousa', sub='water led for miles along the contours of the hills', y=150)


@scene(6, 'Second, they caught the rain.', cam='in')
def cisterns(S):
    P.night(S, 'night', yh=420, stars=200, clouds=0.35)
    c = S.new(0.45); P.cliff(c, [(P.X0, 300), (500, 240), (1100, 320), (1700, 230), (P.X1, 300), (P.X1, 700), (P.X0, 700)], (44, 38, 48), 3, strata=12)
    c = S.new(0.76)
    P.cliff(c, [(P.X0, 420), (400, 440), (1000, 620), (1500, 700), (P.X1, 720), (P.X1, P.Y1), (P.X0, P.Y1)], (70, 50, 46), 4, strata=30)
    c = S.new(0.76, at='cut small channels to steer the runoff into cisterns', fade=5)
    for (pts) in [[(-200, 470), (300, 520), (800, 640), (1010, 700)], [(200, 600), (600, 690), (1000, 720)], [(600, 470), (900, 590), (1040, 690)]]:
        P.line(c, pts, (30, 44, 56), 7, 0.9); P.line(c, pts, (90, 130, 150), 2, 0.5)
    c.move_to(1000, 700); c.line_to(1000, 1000); c.curve_to(1000, 1060, 1420, 1060, 1420, 1000); c.line_to(1420, 760); c.line_to(1320, 742); c.line_to(1320, 780); c.line_to(1080, 780); c.line_to(1080, 716); c.close_path()
    P.col(c, (14, 12, 14)); c.fill()
    wat = [(1004, 860), (1416, 860), (1416, 1010), (1300, 1046), (1100, 1046), (1004, 1010)]
    P.fillp(c, wat, (24, 54, 70), 0.9); P.note(c, 'a cistern hollowed from the rock', 1210, 1100, 22, align='c')
    P.shimmer(S, 0.76, wat, seed=6, n=70, at='cut small channels to steer the runoff into cisterns')
    c = S.new(0.76, at='There were small dams across the gullies', fade=5)
    P.coursed(c, 1560, 640, 60, 150, 24, (86, 64, 56), 4); P.fillp(c, [(1620, 690), (2000, 716), (2000, 790), (1620, 790)], (24, 54, 70), 0.8)
    P.note(c, 'a small dam', 1590, 620, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1100, 10, 15, (8, 6, 6), freq=1 / 600)
    c = S.new(0.9); r = random.Random(3)     # a passing shower, very soft
    for i in range(420):
        x = r.uniform(P.X0, P.X1); y = r.uniform(-1600, 1300); P.line(c, [(x, y), (x - 5, y + 30)], (150, 170, 190), 1.1, r.uniform(0.05, 0.22))
    S.set(vel=(-3, 22))
    P.label(S, 'catching the rain', 'Second, they caught the rain.', sub='every bare slope steered into a cistern', y=150)


@scene(6, 'Third, they tamed the floods.', cam='left')
def flood(S):
    P.night(S, 'teal', yh=380, stars=160, clouds=0.3)
    c = S.new(0.45); P.cliff(c, [(P.X0, 260), (600, 200), (1300, 280), (P.X1, 210), (P.X1, 700), (P.X0, 700)], (30, 44, 50), 3, strata=12)
    c = S.new(0.74)
    P.cliff(c, [(P.X0, 340), (700, 360), (760, 900), (P.X0, 900)], (64, 48, 44), 4, strata=24)          # left wall of the gorge mouth
    P.cliff(c, [(1160, 380), (P.X1, 330), (P.X1, 900), (1100, 900)], (58, 42, 40), 5, strata=24)        # right wall
    P.ground(c, 880, (36, 28, 26), (14, 11, 10))
    P.fillp(c, [(760, 880), (1100, 880), (1060, 560), (800, 560)], (10, 8, 8))                         # the dark mouth of the Siq
    c = S.new(0.74, at='built a dam across its entrance', fade=5)
    P.coursed(c, 730, 760, 400, 130, 30, (90, 66, 58), 6); P.note(c, 'dam across the entrance', 930, 740, 22, align='c')
    c = S.new(0.74, at='cut a tunnel through solid rock', fade=5)
    P.col(c, (6, 6, 7)); c.move_to(1300, 880); c.line_to(1300, 720); c.curve_to(1300, 640, 1470, 640, 1470, 720); c.line_to(1470, 880); c.fill()
    P.note(c, 'tunnel turning the floodwater aside', 1500, 610, 22, align='c')
    fl = [(P.X0, 960), (700, 930), (1200, 900), (1300, 880), (1470, 880), (1300, 960), (700, 1010), (P.X0, 1060)]
    P.fillp(c, fl, (26, 56, 66), 0.85)
    P.shimmer(S, 0.74, fl, seed=7, n=120, at='cut a tunnel through solid rock')
    c = S.new(0.74, at='And fourth, they kept the water clean.', fade=5)
    P.block(c, 240, 620, 330, 110, (84, 60, 52), 8, j=0.02); P.fillp(c, [(256, 640), (554, 640), (554, 716), (256, 716)], (26, 56, 70))
    P.fillp(c, [(256, 700), (554, 700), (554, 716), (256, 716)], (96, 80, 60)); P.note(c, 'settling basin: grit sinks, clear water flows on', 400, 600, 22, align='c')
    c = S.new(1.0); P.ridge(c, 1090, 10, 16, (7, 6, 6), freq=1 / 600)
    S.drift('mist', 0.8, 780, 1000, (90, 130, 136), 0.16, v=(7, 0))
    P.label(S, 'taming the floods', 'Third, they tamed the floods.', sub='a dam and a tunnel of the first century CE', y=150)


@scene(6, 'An American engineer named Charles Ortloff', cam='up')
def pipeflow(S):
    c = S.new(0.3); P.sky(c, (10, 12, 16), (22, 22, 24), yh=1200)
    c = S.new(0.55); P.cliff(c, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, P.Y1), (P.X0, P.Y1)], (46, 34, 32), 3, strata=40, lit=0.1)
    c = S.new(0.78, at='designed to run only partly full', fade=5)
    # a pipe in section, running partly full
    P.col(c, (120, 78, 56)); c.rectangle(240, 300, 1440, 26); c.fill(); c.rectangle(240, 474, 1440, 26); c.fill()
    for x in range(240, 1700, 180):
        c.rectangle(x - 8, 290, 16, 220); P.col(c, (96, 60, 44)); c.fill()
    air = [(248, 326), (1672, 326), (1672, 392), (248, 392)]; wat = [(248, 392), (1672, 392), (1672, 474), (248, 474)]
    P.fillp(c, air, (16, 16, 18)); P.fillp(c, wat, (30, 74, 92), 0.9)
    P.note(c, 'air above', 960, 366, 22, align='c'); P.note(c, 'water below — less pressure, fewer leaks at the joints', 960, 560, 22, align='c')
    P.shimmer(S, 0.78, wat, seed=4, n=110, at='designed to run only partly full', color=(140, 190, 200))
    c = S.new(0.78, at='descends at a steady slope of a little under three degrees', fade=5)
    for i, (ang, lab, a) in enumerate([(1.0, 'too shallow: carries less, leaks more', 0.5), (2.8, 'a little under 3°: steady flow', 1.0), (6.0, 'too steep: the water surges', 0.5)]):
        y = 700 + i * 110; dy = math.tan(math.radians(ang)) * 700
        P.line(c, [(300, y), (1000, y + dy)], (130, 84, 60), 12, a); P.line(c, [(300, y), (1000, y + dy)], (40, 90, 110), 4, a)
        P.note(c, lab, 1060, y + dy / 2 + 8, 22, a=0.5 + 0.3 * a)
    c = S.new(1.0); P.ground(c, 1100, (8, 6, 6))
    S.drift('dust', 1.0, 0, 1100, (200, 170, 140), 0.1, v=(2, 1))
    P.label(S, 'partial flow', 'designed to run only partly full', sub='a pipeline with some 42,000 joints', y=180)


@scene(6, 'There is also a good deal we simply do not have.', cam='right')
def buried(S):
    P.night(S, 'violet', moonpos=(420, 190), r=30, yh=520)
    c = S.new(0.45); P.cliff(c, [(P.X0, 380), (500, 320), (1200, 400), (P.X1, 330), (P.X1, 700), (P.X0, 700)], (44, 36, 54), 3, strata=12)
    c = S.new(0.74); P.facade(c, 1350, 860, 420, 430, (70, 54, 56), seed=4)
    f = P.ridge(c, 760, 60, 5, (64, 52, 48), (24, 20, 19), freq=1 / 800)     # drifted sand
    r = random.Random(5)
    for i in range(9):      # broken pipe sections, half buried
        x = 100 + i * 190 + r.uniform(-30, 30); y = f(x) + r.uniform(20, 110)
        c.save(); c.translate(x, y); c.rotate(r.uniform(-0.5, 0.5)); P.lgrad(c, 0, -16, 0, 16, [(0, (120, 80, 60)), (1, (60, 38, 30))]); c.rectangle(-44, -16, 88, 32); c.fill()
        P.col(c, (14, 10, 10)); c.save(); c.translate(44, 0); c.scale(0.4, 1); c.arc(0, 0, 13, 0, 6.2832); c.fill(); c.restore(); c.restore()
    for i in range(5):
        P.boulder(c, 300 + i * 360, f(300 + i * 360) + 60, 130, 80, (62, 48, 46), i)
    S.set(light=(0.07, 14))
    c = S.new(1.0); P.ridge(c, 1030, 20, 6, (9, 7, 8), freq=1 / 600)
    S.drift('sand', 0.9, 720, 1000, (140, 120, 120), 0.14, v=(14, 0))
    P.label(S, 'a first approximation', 'describes the current map of the system as a first approximation', sub='pipes carried off, channels buried, whole sections missing')


@scene(6, 'In the year one hundred and six', cam='out')
def petra_night(S):
    P.night(S, 'deep', moonpos=(1380, 170), r=38, yh=460)
    c = S.new(0.42); P.cliff(c, [(P.X0, 330), (400, 260), (900, 340), (1500, 250), (P.X1, 320), (P.X1, 700), (P.X0, 700)], (26, 26, 36), 3, strata=12)
    c = S.new(0.7)
    P.cliff(c, [(P.X0, 470), (P.X1, 440), (P.X1, 800), (P.X0, 800)], (50, 42, 46), 4, strata=14)
    for i, (x, w, h) in enumerate([(-100, 240, 280), (330, 300, 320), (800, 220, 250), (1200, 340, 330), (1700, 260, 280), (2150, 240, 300)]):
        P.facade(c, x, 790, w, h, (66, 56, 58), seed=i * 5)
    P.ground(c, 790, (30, 26, 28), (12, 10, 11))
    for i in range(10):         # a colonnaded street, some columns fallen
        if i not in (3, 7):
            P.column(c, 200 + i * 170, 900, 20, 110, (70, 62, 62), i)
    S.set(light=(0.1, 13))
    c = S.new(1.0); P.ridge(c, 1010, 10, 17, (7, 6, 7), freq=1 / 600)
    P.fillp(c, [(P.X0, 1010), (P.X1, 990), (P.X1, 1030), (P.X0, 1050)], (16, 13, 14))     # the dry channel
    S.drift('mist', 0.8, 700, 920, (90, 100, 130), 0.14, v=(-5, 0))
    P.label(S, 'found again in 1812', 'It was only in eighteen twelve', y=150)


@scene(5, 'The lines were noticed by a Peruvian archaeologist', cam='up')
def nz_plane(S):
    c = S.new(0.3); P.sky(c, (34, 26, 24), (46, 34, 30), yh=1300); P.pebbles(c, P.X0, P.Y0, P.X1, P.Y1, 2200, (42, 32, 28), 12, 2, 6)
    c = S.new(0.5)
    for (x0, y0, x1, y1, w) in [(-480, 300, 2400, 900, 5), (300, -270, 1300, 1350, 4), (-480, 1100, 2400, 700, 3), (1500, -270, 1900, 1350, 4)]:
        P.line(c, [(x0, y0), (x1, y1)], PALE, w, 0.6)
    glyph(c, HUM, 900, 420, 1.5, w=4.5, a=0.7, rot=0.4)
    S.set(light=(0.05, 12, (200, 170, 130)))
    c = S.new(0.7)      # shadow of the aeroplane on the desert
    P.col(c, (0, 0, 0), 0.3); c.rectangle(500, 760, 300, 26); c.fill(); c.rectangle(610, 700, 50, 190); c.fill(); c.rectangle(590, 880, 90, 14); c.fill()
    S.set(xform=lambda t: (t * 5.0, -t * 1.6, 0, 0, 0))
    c = S.new(1.0)      # a small aeroplane of the 1930s, seen from above
    P.col(c, (16, 16, 18)); c.rectangle(380, 520, 640, 60); c.fill(); c.rectangle(650, 420, 100, 380); c.fill(); c.rectangle(600, 780, 200, 34); c.fill()
    P.col(c, (30, 30, 34)); c.arc(700, 420, 50, math.pi, 2 * math.pi); c.fill()
    S.set(xform=lambda t: (t * 6.0 - 200, -t * 2.0 + 60, 0, 0, 0))
    S.drift('cloud', 0.9, -270, 1350, (150, 130, 110), 0.14, v=(-5, 1), scale=500)
    P.label(S, 'first studied in 1926', 'The lines were noticed by a Peruvian archaeologist', sub='seen whole only from the air, a decade later', y=1000)


@scene(5, 'Meanwhile, the hummingbird lies where it was drawn', cam='in')
def nz_hummingbird(S):
    P.night(S, 'deep', moonpos=(1460, 200), r=40, yh=470)
    c = S.new(0.42); P.ridge(c, 440, 80, 53, (18, 22, 32), (12, 14, 20), freq=1 / 800, jag=10)
    c = S.new(0.76); P.ground(c, 480, (30, 28, 30), (12, 11, 12)); P.pebbles(c, P.X0, 500, P.X1, 1100, 1300, (26, 24, 26), 8, 3, 12)
    c.save(); c.translate(520, 640); c.transform(__import__('cairo').Matrix(1, 0, -0.5, 0.5, 0, 0)); P.poly(c, [(x * 2.6, y * 2.6) for x, y in HUM], False); c.restore()
    P.col(c, (120, 120, 110), 0.85); c.set_line_width(6); c.stroke()
    S.set(light=(0.12, 12))
    c = S.new(1.0); P.pebbles(c, P.X0, 1050, P.X1, 1300, 80, (16, 15, 16), 6, 14, 30)
    S.drift('dust', 1.0, 300, 1000, (140, 150, 160), 0.1, v=(3, -1))


@scene(6, 'These features may have been worked out', cam='left')
def pipe_layers(S):
    P.night(S, 'dusk', yh=520, stars=110, clouds=0.25)
    c = S.new(0.42); P.cliff(c, [(P.X0, 380), (500, 300), (1200, 400), (P.X1, 320), (P.X1, 700), (P.X0, 700)], (60, 44, 50), 13, strata=12)
    c = S.new(0.74)
    P.cliff(c, [(P.X0, 520), (600, 600), (1300, 720), (P.X1, 860), (P.X1, P.Y1), (P.X0, P.Y1)], (72, 52, 46), 14, strata=30)
    P.line(c, [(P.X0, 600), (600, 680), (1300, 800), (P.X1, 940)], (30, 20, 18), 26)
    for i in range(11):
        x = -300 + i * 150; y = 628 + (x + 300) * 0.142
        c.save(); c.translate(x, y); c.rotate(0.14); P.lgrad(c, 0, -14, 0, 14, [(0, (150, 96, 66)), (1, (84, 50, 36))]); c.rectangle(0, -14, 132, 28); c.fill(); c.restore()
    for (x, ps, fl) in [(1400, 'bend', False), (1560, 'carry', True), (1750, 'stand', False), (1120, 'bend', True)]:
        y = 628 + (x + 300) * 0.142 - 20
        P.figure(c, x, y, 96, INK, ps, flip=fl)
    P.lamp(S, 1480, 800, 0.74, r=300, strength=0.3)
    S.set(light=(0.05, 12, (200, 150, 120)))
    c = S.new(1.0); P.ridge(c, 1080, 10, 15, (9, 7, 7), freq=1 / 600)
    S.drift('dust', 1.0, 300, 1000, (200, 160, 130), 0.12, v=(5, -1))
    P.label(S, 'reasoning, or long trial and repair', 'These features may have been worked out', y=150)
