# Chapter 2: A Flower in the Clay.  Chapter 3: Reading the Ice.
import math, random
INK = (8, 12, 16)
CLAY = [(1.0, (30, 34, 28)), (1.6, (64, 60, 48)), (1.3, (40, 50, 40)), (1.6, (70, 62, 46)), (1.5, (46, 56, 50)), (1.4, (50, 52, 54))]


def wob(x, y, w, h, vals, seed=0, amp=0.02):
    r = random.Random(seed); n = len(vals)
    return [(x + w * i / (n - 1), y + h - (v + r.uniform(-amp, amp)) * h) for i, v in enumerate(vals)]


def steps(seq, n=200):
    out = []
    for i in range(n + 1):
        u = i / n
        for (u0, v0), (u1, v1) in zip(seq[:-1], seq[1:]):
            if u0 <= u <= u1:
                out.append(v0 + (v1 - v0) * E.smooth((u - u0) / max(1e-6, u1 - u0))); break
    return out


def leaf(c, x, y, s, rgb, rot=0.0, kind='dryas'):
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    if kind == 'dryas':
        c.scale(0.45, 1); P.col(c, rgb); c.arc(0, 0, s, 0, 6.2832); c.fill(); P.line(c, [(0, -s), (0, s)], P.mix(rgb, (200, 200, 180), 0.3), 2.5, 0.6)
    elif kind == 'twig':
        P.line(c, [(-s, 0), (s, 0)], rgb, s * 0.16); P.line(c, [(-s * 0.2, 0), (s * 0.3, -s * 0.5)], rgb, s * 0.1); P.line(c, [(s * 0.2, 0), (s * 0.7, s * 0.4)], rgb, s * 0.1)
    else:
        P.col(c, rgb); c.arc(0, 0, s * 0.4, 0, 6.2832); c.fill()
    c.restore()


@scene(2, None, cam='in')
def map2(S):
    P.chapter_map(S, 12, 57.5, 62, (12.3, 55.86), 'Allerød', 'Chapter Two', 'A Flower in the Clay', 'the bogs and clay pits of Denmark and Sweden',
                  'the cold layer in the clay', 12900, 11700, bp=True,
                  places=[(9.3, 56.3, 'DENMARK', 24), (15, 59.5, 'SWEDEN', 26), (4, 56.5, 'North Sea', 22), (18.5, 56.2, 'Baltic Sea', 22), (9, 61, 'NORWAY', 24)])


@scene(2, 'You find it in the Arctic', cam='right')
def arctic_flower(S):
    c, f = P.vista(S, 'teal', 600, 201, (30, 52, 60), (26, 40, 44), moonpos=(1560, 170), r=26, stars=260, amp=120, jag=10)
    P.pebbles(c, P.X0, P.X1, 700, 900, 160, (40, 50, 52), 2)
    c = S.new(0.86); g = P.ridge(c, 860, 20, 202, (20, 28, 28), (10, 14, 14), freq=1 / 600)
    r = random.Random(7)
    for i in range(26):
        x = r.uniform(P.X0, P.X1); P.boulder(c, x, g(x) + r.uniform(10, 90), r.uniform(60, 180), r.uniform(30, 70), (40, 48, 48), i, tex=False)
    for (x, s) in [(520, 30), (700, 46), (980, 58), (1180, 40), (1420, 50), (1660, 28)]:
        P.dryas(c, x, g(x) - s * 0.2 + 40, s)
    S.set(xform=lambda t: (2.5 * math.sin(t * 0.9), 0, 0, 0, 0))
    S.drift('mist', 0.9, 620, 900, (90, 120, 126), 0.14, v=(9, 0))
    c, _ = P.fore(S, 1010, 203, (6, 10, 10))
    P.label(S, 'Dryas octopetala', 'Its scientific name is Dryas octopetala', sub='a low Arctic and mountain flower of the rose family')


@scene(2, 'In the late eighteen hundreds', cam='left')
def clay_pit(S):
    P.night(S, 'dusk', yh=560, stars=120, clouds=0.3)
    c = S.new(0.45); f = P.ridge(c, 520, 20, 211, (40, 42, 48), (26, 30, 34), freq=1 / 900); P.woods(c, P.X0, P.X1, f, 50, 30, 70, ('birch', 'oak'), (14, 18, 18), 2)
    c = S.new(0.7); P.ground(c, 560, (34, 36, 30), (16, 18, 16))
    P.strata(c, 300, 600, 1500, 330, CLAY, 5)                                # the cut face of the pit
    P.lgrad(c, 300, 0, 1800, 0, [(0, (0, 0, 0), 0.5), (0.2, (0, 0, 0), 0), (1, (0, 0, 0), 0.25)]); c.rectangle(300, 600, 1500, 330); c.fill()
    P.fillp(c, [(P.X0, 560), (300, 600), (300, 930), (P.X0, 1000)], (20, 22, 20))
    S.set(light=(0.07, 14, (190, 150, 110)))
    c = S.new(0.86); P.ground(c, 930, (22, 24, 20), (10, 11, 10))
    P.figure(c, 700, 950, 110, INK, 'bend'); P.figure(c, 1050, 952, 116, INK, 'stand'); P.figure(c, 1380, 950, 108, INK, 'bend', flip=True)
    P.line(c, [(1090, 880), (1130, 620)], INK, 5); P.lamp(S, 1100, 900, 0.86, r=260, strength=0.3)
    c, _ = P.fore(S, 1040, 212, (7, 8, 7))
    P.label(S, 'naturalists in Sweden and Denmark', 'naturalists in Sweden and Denmark', sub='digging into bogs and old lake beds')
    P.label(S, 'the clay pit at Allerød, Denmark', 'a clay pit at Allerod')


@scene(2, 'The method was simple and patient', cam='in')
def method(S):
    P.panel(S, (8, 10, 10), (18, 20, 18), glow=(960, 560, 900, (70, 64, 50)))
    c = S.new(0.6); P.strata(c, P.X0, 120, P.X1 - P.X0, 900, [(1, (58, 54, 44)), (1, (40, 46, 38)), (1, (64, 58, 44)), (1, (44, 50, 46))], 8, wav=12)
    S.set(light=(0.06, 16, (190, 160, 120)))
    r = random.Random(3)
    for k, (at, kind, rgb) in enumerate([('Leaves.', 'dryas', (70, 90, 60)), ('Seeds.', 'seed', (110, 92, 60)), ('Bits of wood.', 'twig', (84, 64, 44))]):
        c = S.new(0.62, at=at, fade=2.5)
        for i in range(16):
            leaf(c, r.uniform(200, 1720), r.uniform(200, 900), r.uniform(18, 34), rgb, r.uniform(0, 3.1), kind)
    c = S.new(0.6, at='from the bottom, which is oldest', fade=3)
    P.arrow(c, 1780, 960, 1780, 180, P.TEXT, 2.5, 0.5); P.note(c, 'oldest', 1760, 960, 24, align='r'); P.note(c, 'youngest', 1760, 200, 24, align='r')


@scene(2, 'At the bottom, just above the debris', cam='up')
def the_surprise(S):
    P.panel(S, (8, 10, 10), (16, 18, 18))
    c = S.new(0.6)
    L = [(0.6, (28, 30, 26)), (1.3, (70, 60, 42)), (1.3, (40, 54, 44)), (1.3, (70, 60, 42)), (1.3, (40, 54, 44)), (1.0, (54, 54, 58))]
    ys = P.strata(c, 260, 110, 900, 900, L, 9, wav=8)
    S.set(light=(0.06, 14))
    notes = [(4, 'At the bottom, just above the debris', 'Arctic leaves — Dryas', 'cold, bare tundra after the ice', 'dryas', (84, 110, 80)),
             (3, 'Higher up, the picture changed', 'remains of trees', 'the climate had warmed', 'twig', (96, 72, 48)),
             (2, 'But then came the surprise', 'Dryas again — on top of the forest', 'the cold had come back', 'dryas', (84, 110, 80)),
             (1, 'higher still in the mud', 'trees return for good', '', 'twig', (96, 72, 48))]
    r = random.Random(2)
    for (k, at, a, b, kind, rgb) in notes:
        y0, y1 = ys[k]; c = S.new(0.62, at=at, fade=3)
        for i in range(9):
            leaf(c, r.uniform(320, 1100), r.uniform(y0 + 30, y1 - 30), r.uniform(16, 26), rgb, r.uniform(0, 3.1), kind)
        P.line(c, [(1180, (y0 + y1) / 2), (1250, (y0 + y1) / 2)], P.TEXT, 2, 0.5)
        P.text(c, a, 1270, (y0 + y1) / 2 + 4, 32, P.TEXT, 0.85, italic=True)
        if b:
            P.text(c, b, 1270, (y0 + y1) / 2 + 40, 22, (160, 164, 152), 0.75)
    c = S.new(0.62); y0, y1 = ys[5]; P.note(c, 'debris left by the glaciers', 1270, (y0 + y1) / 2 + 6, 22)


@scene(2, 'The warming out of the Ice Age had not been a smooth climb', cam='right')
def relapse_land(S):
    c, f = P.vista(S, 'night', 680, 221, (30, 44, 56), (34, 48, 58), moonpos=(380, 200), r=30, stars=300, mist=(100, 124, 136))
    P.woods(c, P.X0, P.X1, f, 46, 60, 150, 'bare', (10, 14, 16), 3)
    c = S.new(0.86); g = P.ridge(c, 880, 14, 222, (26, 38, 46), (12, 18, 22), freq=1 / 800)
    for (x, s) in [(500, 22), (860, 30), (1300, 26), (1600, 20)]:
        P.dryas(c, x, g(x) + 20, s)
    P.woods(c, 100, 1900, g, 6, 120, 200, 'bare', (6, 9, 10), 5)
    c, _ = P.fore(S, 1010, 223, (10, 16, 20))
    P.snowfall(S, 0.2); P.imagined(S)


@scene(2, 'The early papers describing these Dryas layers', cam='out')
def naming(S):
    P.panel(S, glow=(700, 540, 800))
    names = [('Younger Dryas', 'cold', (60, 84, 98)), ('Allerød', 'warm', (84, 70, 46)), ('Older Dryas', 'cold', (52, 72, 84)), ('Bølling', 'warm', (84, 70, 46)), ('Oldest Dryas', 'cold', (48, 66, 78))]
    ats = ['The Younger Dryas. The most recent time', 'lying on top of the warm Allerod layer', 'the Oldest Dryas and the Older Dryas', 'the Oldest Dryas and the Older Dryas', 'the Oldest Dryas and the Older Dryas']
    for i, ((nm, kind, rgb), at) in enumerate(zip(names, ats)):
        c = S.new(0.6); y = 170 + i * 150
        P.strata(c, 360, y, 620, 146, [(1, rgb)], 30 + i, wav=0)
        c = S.new(0.62, at=at, fade=3)
        P.text(c, nm, 1040, y + 80, 42 if i == 0 else 34, P.TEXT, 0.9 if i == 0 else 0.75, italic=True); P.note(c, kind, 1040, y + 116, 22)
        if kind == 'cold':
            P.dryas(c, 300, y + 70, 26, leaves=False)
    P.label(S, 'first described in 1897 and 1901', 'in eighteen ninety seven and in nineteen oh one', y=1000)


@scene(2, 'Before we come to those', cam='left')
def pollen_wind(S):
    c, f = P.vista(S, 'dawn', 650, 231, (50, 58, 60), (30, 42, 36), stars=40, clouds=0.25, sun=(1500, 680))
    P.woods(c, P.X0, P.X1, f, 70, 90, 200, 'pine', (10, 18, 14), 4)
    c = S.new(0.8); P.water(S, c, 800, P.Y1, (30, 44, 44), (8, 14, 14), depth=0.8, seed=2, shine=(170, 160, 120))
    S.drift('dust', 0.75, 420, 820, (190, 170, 96), 0.4, v=(12, 3)); S.drift('dust', 0.9, 500, 900, (180, 160, 90), 0.3, v=(9, 5))
    c, _ = P.fore(S, 1010, 232, (6, 10, 8)); P.woods(c, P.X0, 200, 1010, 5, 380, 560, 'pine', (4, 8, 6), 6)
    P.label(S, 'pollen', 'That tool is pollen', sub='a fine rain on the lake, buried year after year in the mud', x=900)


@scene(2, 'Pollen grains are tiny', cam='in')
def under_scope(S):
    c = S.new(0.5); P.scope(c, 960, 540, 520)
    S.drift('dust', 0.6, 100, 1000, (150, 150, 110), 0.12, v=(3, 2))
    for (kind, x, y, r, at, nm) in [('pine', 700, 430, 110, 'the grain of a pine', 'pine'), ('birch', 1180, 380, 84, 'the grain of a birch', 'birch'),
                                    ('grass', 1240, 700, 80, 'the grain of a grass', 'grass'), ('herb', 760, 740, 78, 'a tundra herb', 'tundra herb')]:
        c = S.new(0.7, at=at, fade=2.5); P.pollen(c, kind, x, y, r); P.note(c, nm, x, y + r + 44, 26, align='c')
    P.label(S, 'a tough outer wall', 'their outer wall is astonishingly tough', sub='sealed in wet mud, it lasts many thousands of years', x=1380, y=980)


@scene(2, 'So a scientist can take a long core of mud', cam='down')
def counting(S):
    P.panel(S, (10, 10, 8), (20, 18, 14), glow=(500, 540, 700, (70, 60, 44)))
    c = S.new(0.6); P.varves(c, 300, P.Y0, 240, P.Y1 - P.Y0, 60, pale=(70, 64, 50), dark=(40, 40, 34), seed=4)
    P.lgrad(c, 300, 0, 540, 0, [(0, (200, 200, 180), 0.18), (0.4, (0, 0, 0), 0), (1, (0, 0, 0), 0.6)]); c.rectangle(300, P.Y0, 240, P.Y1 - P.Y0); c.fill()
    rows = [('pine', 'So many grains of pine'), ('birch', 'So many of birch'), ('grass', 'So many of grasses'), ('herb', 'the herbs of open ground')]
    r = random.Random(4)
    for i, (kind, at) in enumerate(rows):
        c = S.new(0.62, at=at, fade=2.5); y = 300 + i * 160
        P.line(c, [(540, y), (700, y)], P.TEXT, 1.5, 0.4); P.pollen(c, kind, 780, y, 46)
        for k in range(r.randint(9, 17)):
            x = 900 + k * 26 + (k // 5) * 22; P.line(c, [(x, y - 26), (x, y + 26)], P.TEXT, 3, 0.6)
    P.label(S, 'slice by slice, counting', 'Sitting at the microscope, and counting', x=900, y=1000)


@scene(2, 'When the counts are drawn out as a chart', cam='right')
def pollen_chart(S):
    P.panel(S, glow=(960, 540, 900, (60, 80, 60)))
    c = S.new(0.6); P.axes(c, 260, 220, 1400, 600, 'younger', 'share of pollen')
    P.note(c, 'older', 260, 856, 20, align='l')
    trees = steps([(0, 0.08), (0.25, 0.1), (0.4, 0.72), (0.55, 0.7), (0.62, 0.2), (0.8, 0.22), (0.86, 0.8), (1, 0.84)])
    herbs = steps([(0, 0.8), (0.25, 0.78), (0.4, 0.2), (0.55, 0.22), (0.62, 0.74), (0.8, 0.72), (0.86, 0.14), (1, 0.1)])
    P.curve(S, 0.6, wob(260, 240, 1400, 560, herbs, 1), (130, 160, 172), 'Here, at the bottom, the pollen of open tundra', 'In pollen records from Europe', parts=20)
    P.curve(S, 0.6, wob(260, 240, 1400, 560, trees, 2), (120, 150, 96), 'Here, the trees arrive', 'In pollen records from Europe', parts=20)
    c = S.new(0.6, at='in the layers of the Younger Dryas', fade=3)
    P.col(c, (150, 176, 188), 0.1); c.rectangle(260 + 1400 * 0.6, 230, 1400 * 0.23, 590); c.fill(); P.note(c, 'Younger Dryas', 260 + 1400 * 0.715, 210, 26, align='c')
    c = S.new(0.6, at=3, fade=3); P.note(c, 'tundra herbs', 300, 300, 24, rgb=(130, 160, 172)); P.note(c, 'trees', 300, 800, 24, rgb=(120, 150, 96))


@scene(2, 'And the pattern did not stay in Europe', cam='in')
def america_pollen(S):
    pj = P.geo_map(S, -96, 39, 30, places=[(-100, 50, 'NORTH AMERICA', 26), (-60, 32, 'Atlantic Ocean', 22), (-130, 30, 'Pacific Ocean', 22)])
    c = S.new(0.6, at=1, fade=5); P.blob(c, [pj(*p) for p in [(-125, 52), (-110, 50.5), (-98, 51), (-90, 49), (-80, 47.5), (-70, 47.5), (-60, 50), (-55, 60), (-140, 62)]], (150, 176, 188), 0.4)
    for (lo, la, nm, at, sub) in [(-71, 43.5, 'New England: tundra', 'In New England', ''), (-80, 38.5, 'central Appalachians: spruce and tamarack', 'in the central Appalachians', ''),
                                  (-117, 35, 'cooler, drier plant communities', 'In California and the American Southwest', '')]:
        c = S.new(0.8, at=at, fade=3); x, y = pj(lo, la); P.marker(S, c, x, y, None, glow=False)
        P.text(c, nm, x + (24 if lo < -100 else -24), y + (44 if lo > -100 else 9), 25, P.TEXT, 0.85, italic=True, align='l' if lo < -100 else 'r')


@scene(2, 'What the mud and the pollen could not easily say', cam='left')
def how_fast(S):
    P.panel(S, (8, 10, 10), (18, 18, 16))
    c = S.new(0.6); P.strata(c, P.X0, 300, P.X1 - P.X0, 520, [(1, (40, 54, 44)), (0.5, (70, 60, 42)), (1, (46, 56, 50))], 14, wav=10)
    S.set(light=(0.06, 15))
    c = S.new(0.62, at='The change from forest to tundra might have taken', fade=3)
    P.text(c, 'a thousand years?', 620, 240, 44, P.TEXT, 0.85, italic=True, align='c'); P.text(c, 'or a hundred?', 1340, 240, 44, P.TEXT, 0.85, italic=True, align='c')


@scene(2, 'To learn the true speed of the Younger Dryas', cam='up')
def to_greenland(S):
    P.night(S, 'deep', yh=820, stars=700, clouds=0.08, pole=(960, -300))
    c = S.new(0.3)
    for i in range(5):
        P.halo(c, 500 + i * 240, 330 + 40 * math.sin(i * 1.3), 420, (50, 120, 100), 0.1)
    S.set(alpha=lambda t: 0.6 + 0.4 * math.sin(t * 0.3))
    c = S.new(0.6); P.ridge(c, 800, 20, 241, (58, 80, 94), (26, 40, 50), freq=1 / 1600)
    c, _ = P.fore(S, 1000, 242, (18, 30, 38))
    P.snowfall(S, 0.12, v=(6, 8))


# ---------------------------------------------------------------- chapter 3
@scene(3, None, cam='in')
def map3(S):
    P.chapter_map(S, -40, 71, 44, (-38.5, 72.6), 'Summit', 'Chapter Three', 'Reading the Ice', 'the Greenland ice sheet',
                  'the Younger Dryas in the ice', 12900, 11700, bp=True, extra=[(-42.3, 75.1, 'northern core')],
                  places=[(-44, 68, 'GREENLAND', 26), (-18, 65, 'Iceland', 20), (-65, 72, 'Baffin Bay', 20), (-10, 74, 'Greenland Sea', 20)])


@scene(3, 'All of it began as snow.', cam='left')
def began_as_snow(S):
    P.night(S, 'teal', yh=740, stars=160, clouds=0.4)
    c = S.new(0.5); P.ridge(c, 700, 16, 301, (64, 90, 100), (34, 52, 62), freq=1 / 1800)
    c = S.new(0.75); f = P.ridge(c, 800, 12, 302, (56, 78, 90), (22, 34, 42), freq=1 / 1200)
    for i in range(40):
        x = -400 + i * 74; P.line(c, [(x, 840 + (i * 53) % 240), (x + 160, 830 + (i * 53) % 240)], (130, 160, 172), 3, 0.1)
    S.set(light=(0.08, 14))
    P.snowfall(S, 0.3, v=(5, 26)); P.snowfall(S, 0.16, v=(8, 18), depth=0.8)
    c, _ = P.fore(S, 1030, 303, (20, 32, 40))
    P.label(S, 'snow that does not melt', 'and it does not melt', sub='each year, a new layer on top of the last', hold=6)


@scene(3, 'The weight of the new snow presses', cam='down')
def snow_to_ice(S):
    P.panel(S, (8, 14, 20), (10, 18, 26), dust=0)
    c = S.new(0.6)
    P.lgrad(c, 0, 100, 0, 1300, [(0, (96, 120, 132)), (0.4, (70, 96, 110)), (1, (30, 50, 66))]); c.rectangle(P.X0, 100, P.X1 - P.X0, 1300); c.fill()
    r = random.Random(3); c.new_path()
    for i in range(900):                                         # fluffy flakes -> grains -> ice with bubbles
        x = r.uniform(P.X0, P.X1); y = r.uniform(100, 1300); u = (y - 100) / 1200
        if u < 0.35:
            P.col(c, (190, 205, 212), 0.25 * (1 - u)); c.set_line_width(1.6)
            for k in range(3):
                a = k * 1.047 + r.uniform(0, 1); l = 10 * (1 - u); c.move_to(x - l * math.cos(a), y - l * math.sin(a)); c.line_to(x + l * math.cos(a), y + l * math.sin(a)); c.stroke()
        elif u < 0.65:
            P.col(c, (160, 185, 196), 0.18); c.arc(x, y, r.uniform(4, 9), 0, 6.2832); c.fill()
        elif i % 3 == 0:
            P.col(c, (190, 215, 224), 0.3); c.set_line_width(1.4); c.arc(x, y, r.uniform(2, 6), 0, 6.2832); c.stroke()
    S.set(light=(0.07, 12))
    for (y, at, a, b) in [(300, 0.5, 'fresh snow', ''), (640, 'the old snow is squeezed', 'grainy, compacted snow', 'pressed by the weight above'),
                          (980, 'small pockets of air', 'solid ice', 'old air sealed in as bubbles')]:
        c = S.new(0.62, at=at, fade=3); P.text(c, a, 1280, y, 38, P.TEXT, 0.9, italic=True)
        if b:
            P.text(c, b, 1280, y + 38, 23, (170, 176, 166), 0.8)
    P.snowfall(S, 0.3, v=(3, 20), depth=0.9)


@scene(3, 'So the ice sheet is a stack of old snowfalls', cam='up')
def stack(S):
    P.night(S, 'deep', yh=300, stars=260, clouds=0.1)
    c = S.new(0.6)
    P.varves(c, P.X0, 300, P.X1 - P.X0, 800, 70, pale=(84, 108, 122), dark=(60, 84, 98), seed=5)
    P.lgrad(c, 0, 300, 0, 1100, [(0, (150, 180, 190), 0.25), (1, (4, 10, 16), 0.7)]); c.rectangle(P.X0, 300, P.X1 - P.X0, 800); c.fill()
    P.ground(c, 1100, (20, 20, 22), (8, 8, 9))
    S.set(light=(0.06, 14))
    c = S.new(0.6, at=2, fade=4)
    P.arrow(c, 1500, 320, 1500, 1080, P.TEXT, 2.5, 0.5)
    for (y, s) in [(340, 'snow that fell recently'), (700, 'tens of thousands of years ago'), (1060, 'about 125,000 years')]:
        P.note(c, s, 1530, y, 26)
    c = S.new(0.6); P.drillcamp(c, 500, 300, 110, (5, 8, 10))


@scene(3, 'To read this archive, scientists drill', cam='right')
def drilling(S):
    P.night(S, 'night', moonpos=(300, 170), r=28, yh=700, stars=420)
    c = S.new(0.5); P.ridge(c, 690, 14, 311, (52, 74, 88), (28, 42, 52), freq=1 / 1700)
    c = S.new(0.78); f = P.ridge(c, 800, 10, 312, (46, 66, 80), (18, 28, 36), freq=1 / 1300)
    P.drillcamp(c, 1100, 810, 420, (6, 9, 12))
    for i in range(5):
        P.icecore(c, 330 + i * 14, 812 + i * 19, 330, 14, 14, i)
    P.figure(c, 760, 900, 56, INK, 'bend'); P.figure(c, 1330, 830, 58, INK)
    P.lamp(S, 1100, 760, 0.78, r=300, strength=0.3)
    c, _ = P.fore(S, 1020, 313, (14, 22, 30))
    P.snowfall(S, 0.14, v=(10, 10))
    P.label(S, 'a hollow drill cuts a cylinder of ice', 'They use a hollow drill', sub='brought up section by section')
    P.label(S, 'two projects near the summit, early 1990s', 'two great drilling projects', sub='one American, one European — and a later core in the north', hold=10)


@scene(3, 'The first remarkable thing about these cores', cam='in')
def count_years(S):
    P.panel(S, glow=(960, 520, 900))
    c = S.new(0.6); P.icecore(c, 100, 380, 1720, 260, 24, 7)
    S.set(light=(0.1, 20))
    n = 24
    for k in range(4):
        c = S.new(0.62, at=S.time('So down the length of the core') + k * 3.0, fade=2.5)
        for i in range(k * 6, (k + 1) * 6):
            x = 100 + 1720 * (i + 0.5) / n; P.line(c, [(x, 660), (x, 690)], P.TEXT, 2, 0.6); P.text(c, str(i + 1), x, 724, 20, P.TEXT, 0.7, align='c')
    c = S.new(0.62, at='So down the length of the core', fade=3); P.note(c, 'one pair of bands for each year — summer snow, winter snow', 960, 330, 28, align='c')
    P.label(S, 'counted, and checked: accurate to about 1%', 'accurate to about one percent', sub='an uncertainty of only a century or so', y=900)


@scene(3, 'Begin with temperature', cam='left')
def thermometer(S):
    P.panel(S, (6, 12, 18), (12, 22, 30), glow=(600, 520, 700))
    c = S.new(0.6)
    for (x, y, big, at) in [(520, 420, False, 0), (760, 620, True, 0)]:      # water molecules: lighter and heavier
        P.col(c, (70, 110, 130) if not big else (110, 120, 150)); c.new_path(); c.arc(x, y, 70 if not big else 86, 0, 6.2832); c.fill()
        for a in (-0.9, 0.9):
            P.col(c, (150, 170, 176)); c.arc(x + 100 * math.sin(a), y + 80 * math.cos(a) * (1 if not big else 1.1), 34, 0, 6.2832); c.fill()
        P.note(c, 'heavier' if big else 'lighter', x, y + 190, 26, align='c')
    c = S.new(0.6, at='So by measuring that balance', fade=3)
    P.col(c, (150, 170, 176), 0.6); c.set_line_width(3); c.new_path(); c.move_to(1360, 240); c.line_to(1360, 760); c.stroke(); c.arc(1360, 800, 44, 0, 6.2832); c.stroke()
    P.col(c, (150, 176, 190), 0.8); c.arc(1360, 800, 32, 0, 6.2832); c.fill(); c.rectangle(1350, 520, 20, 250); c.fill()
    for i in range(9):
        P.line(c, [(1384, 280 + i * 56), (1410, 280 + i * 56)], P.TEXT, 2, 0.5)
    P.note(c, 'a thermometer for past air', 1360, 900, 28, align='c')
    P.label(S, 'light and heavy forms of hydrogen and oxygen', 'lighter and heavier forms', sub='their balance in snow depends on how cold the air was', y=980)
    P.snowfall(S, 0.16, v=(3, 12))


@scene(3, 'Then there is the thickness of the layers themselves', cam='right')
def thickness(S):
    P.panel(S, glow=(960, 520, 900))
    c = S.new(0.6); P.icecore(c, 160, 300, 1600, 170, 12, 3); P.icecore(c, 160, 620, 1600, 170, 34, 4)
    S.set(light=(0.09, 18))
    c = S.new(0.62, at='A thick annual layer means', fade=3); P.note(c, 'thick layers: heavy snowfall, warmer air', 160, 270, 28)
    c = S.new(0.62, at='A thin one means a dry year', fade=3); P.note(c, 'thin layers: little snow, colder air', 160, 590, 28)


@scene(3, 'Then there is dust.', cam='left')
def asian_dust(S):
    c, f = P.vista(S, 'amber', 700, 321, (72, 60, 46), (56, 46, 34), stars=0, clouds=0.3, sun=(1450, 660), amp=50, midamp=40)
    c = S.new(0.84); P.ridge(c, 880, 50, 322, (40, 32, 24), (18, 14, 10), freq=1 / 500)
    S.drift('sand', 0.8, 520, 920, (160, 126, 86), 0.34, v=(22, -1)); S.drift('dust', 0.95, 100, 1000, (180, 146, 100), 0.26, v=(18, -2))
    c, _ = P.fore(S, 1010, 323, (16, 12, 9))
    P.label(S, 'dust from the deserts of Asia', 'traced to the deserts of Asia', sub='dry deserts and strong winds: more dust on Greenland')


@scene(3, 'Now let us come down the core', cam='in')
def the_turn(S):
    P.panel(S, glow=(1000, 540, 900))
    rows = [('temperature', steps([(0, 0.2), (0.12, 0.2), (0.15, 0.8), (0.55, 0.76), (0.75, 0.2), (1, 0.18)]), (196, 150, 92), 'The temperature signal falls'),
            ('snowfall (layer thickness)', steps([(0, 0.25), (0.12, 0.25), (0.15, 0.8), (0.55, 0.78), (0.72, 0.4), (1, 0.38)]), (140, 170, 184), 'The annual layers grow thinner'),
            ('dust', steps([(0, 0.8), (0.12, 0.8), (0.15, 0.16), (0.55, 0.16), (0.72, 0.8), (1, 0.82)]), (150, 126, 90), 'The dust rises')]
    for i, (nm, vals, rgb, at) in enumerate(rows):
        y = 180 + i * 270
        c = S.new(0.6); P.axes(c, 300, y, 1380, 210); P.note(c, nm, 320, y + 30, 24, rgb=rgb)
        k = 110                                                         # the part before the turn is already drawn
        c = S.new(0.6); P.line(c, wob(300, y + 10, 1380, 190, vals, i)[:k + 1], rgb, 3.5, 0.9)
        P.curve(S, 0.6, wob(300, y + 10, 1380, 190, vals, i)[k:], rgb, at, S.time(at) + 9, w=3.5, parts=10)
    c = S.new(0.6, at='the record turns', fade=3)
    P.line(c, [(300 + 1380 * 0.56, 150), (300 + 1380 * 0.56, 960)], (200, 150, 90), 2, 0.5, dash=[8, 8]); P.note(c, 'about 12,900 years ago', 300 + 1380 * 0.56, 130, 24, align='c')
    c = S.new(0.6, at=1, fade=3); P.note(c, '14,700', 300 + 1380 * 0.14, 130, 22, align='c'); P.note(c, 'warm centuries of the Bølling–Allerød', 300 + 1380 * 0.35, 1000, 22, align='c')
    P.label(S, 'colder, drier and dustier', 'colder, drier and dustier', sub='layers a third thinner, about five times the dust', x=1250, y=1010)


@scene(3, 'As for how cold it became', cam='out')
def summit_cold(S):
    P.night(S, 'deep', moonpos=(1560, 200), r=22, crescent=0.4, yh=720, stars=520, clouds=0.1)
    c = S.new(0.55); P.ridge(c, 700, 10, 331, (40, 58, 72), (20, 32, 42), freq=1 / 2000)
    c = S.new(0.8); f = P.ridge(c, 830, 20, 332, (34, 50, 62), (12, 20, 28), freq=1 / 900)
    r = random.Random(2)
    for i in range(50):                                                 # wind-carved snow ridges
        x = r.uniform(P.X0, P.X1); y = r.uniform(850, 1100); w = r.uniform(80, 240)
        P.fillp(c, [(x, y), (x + w, y - 8), (x + w * 0.9, y + 6)], (90, 116, 130), 0.16)
    S.set(light=(0.1, 20))
    S.drift('sand', 0.9, 760, 1000, (150, 176, 190), 0.26, v=(26, 0)); P.snowfall(S, 0.2, v=(30, 8))
    P.label(S, 'as much as 15 °C colder than today', 'as much as fifteen degrees Celsius colder', sub='about 27 °F — at the summit of Greenland')


@scene(3, 'It is worth noticing one detail here', cam='right')
def winds_flip(S):
    pj = P.geo_map(S, -30, 55, 19, places=[(-95, 45, 'NORTH AMERICA', 24), (20, 50, 'EUROPE', 24), (-38, 73, 'Greenland', 20), (-40, 38, 'Atlantic Ocean', 22)])
    for k, (lat0, a0, a1) in enumerate([(48, 0, 'that measurement flipped'), (40, 'that measurement flipped', None)]):
        c = S.new(0.7, at=a0 if a0 else None, fade=3, until=a1)
        for i in range(5):
            la = lat0 + i * 5 - 8
            pts = [pj(-80 + j * 12, la + (4 if k == 0 else -3) * math.sin(j * 0.9 + i)) for j in range(8)]
            P.flow(c, pts, (150, 176, 188) if k else (176, 150, 110), 3.5, 0.5, head=16)
        S.set(vel=(5, 0))
    P.label(S, 'the moisture signal flipped in 1 to 3 years', 'within one to three years', sub='the winds of the Northern Hemisphere rearranged almost at once', hold=11)


@scene(3, 'The cold state persisted for something like twelve centuries', cam='left', amt=0.25)
def twelve_centuries(S):
    P.panel(S, glow=(960, 540, 900))
    for i in range(5):
        c = S.new(0.5 + i * 0.1); P.icecore(c, P.X0 + i * 60, 150 + i * 170, P.X1 - P.X0 - 120, 120, 150, 20 + i, dust=0.6)
        S.set(light=(0.08, 12 + i * 3))


@scene(3, 'And then, about eleven thousand seven hundred years ago', cam='in')
def the_end_in_ice(S):
    P.panel(S, glow=(1100, 540, 900, (80, 70, 50)))
    rows = [('dust', steps([(0, 0.8), (0.4, 0.8), (0.52, 0.16), (1, 0.14)]), (150, 126, 90), 'The first signal to change is the dust', 'falls to a fifth over about four decades'),
            ('snowfall', steps([(0, 0.3), (0.5, 0.3), (0.53, 0.76), (1, 0.78)]), (140, 170, 184), 'The annual layers thicken', 'doubles — perhaps in one to three years'),
            ('temperature', steps([(0, 0.2), (0.5, 0.2), (0.62, 0.82), (1, 0.84)]), (196, 150, 92), 'And the temperature climbs', 'about 10 °C within decades')]
    for i, (nm, vals, rgb, at, sub) in enumerate(rows):
        y = 180 + i * 270
        c = S.new(0.6); P.axes(c, 300, y, 1380, 210); P.note(c, nm, 320, y + 30, 24, rgb=rgb)
        c = S.new(0.6); P.line(c, wob(300, y + 10, 1380, 190, vals, i)[:80], rgb, 3.5, 0.9)
        P.curve(S, 0.6, wob(300, y + 10, 1380, 190, vals, i)[79:], rgb, at, S.time(at) + 10, w=3.5, parts=12)
        c = S.new(0.6, at=S.time(at) + 4, fade=3); P.note(c, sub, 1660, y + 200, 23, align='r')
    P.label(S, 'about 11,700 years ago', 'about eleven thousand seven hundred years ago', y=120, x=300)


@scene(3, 'A Danish scientist who worked on that northern core', cam='up')
def as_if_button(S):
    P.night(S, 'dawn', yh=720, stars=80, clouds=0.25, sun=(960, 730))
    c = S.new(0.5); P.ridge(c, 700, 14, 341, (80, 86, 92), (44, 52, 60), freq=1 / 1800)
    c = S.new(0.8); P.ridge(c, 820, 14, 342, (64, 74, 82), (24, 32, 40), freq=1 / 1100); P.drillcamp(c, 1420, 830, 160, (10, 12, 14))
    S.set(light=(0.1, 18, (190, 150, 110)))
    c, _ = P.fore(S, 1020, 343, (22, 28, 34))
    S.drift('mist', 0.85, 700, 900, (160, 140, 120), 0.14, v=(5, 0))
