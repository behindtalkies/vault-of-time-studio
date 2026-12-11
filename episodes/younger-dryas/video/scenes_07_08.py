# Chapter 7: The Comet Hypothesis.  Chapter 8: Weighing the Comet.
import math, random
INK = (8, 12, 16)
COOL = (130, 166, 190)
WARM = (196, 150, 92)
SOIL = [(1.2, (44, 40, 32)), (0.35, (10, 10, 10)), (1.6, (64, 56, 42)), (1.2, (50, 46, 38))]


def page(c, x, y, w, h, lines=14, seed=0, title=None, rot=0.0):
    """A plain printed page (no real journal design): heading bar and grey text lines."""
    r = random.Random(seed)
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.translate(-w / 2, -h / 2)
    P.col(c, (0, 0, 0), 0.4); c.rectangle(8, 10, w, h); c.fill()
    P.lgrad(c, 0, 0, w, h, [(0, (112, 110, 100)), (1, (80, 78, 72))]); c.rectangle(0, 0, w, h); c.fill()
    P.col(c, (40, 40, 38), 0.8); c.rectangle(w * 0.1, h * 0.08, w * 0.6, h * 0.03); c.fill(); c.rectangle(w * 0.1, h * 0.125, w * 0.45, h * 0.03); c.fill()
    for i in range(lines):
        P.col(c, (50, 50, 48), 0.45); c.rectangle(w * 0.1, h * (0.22 + 0.7 * i / lines), w * r.uniform(0.6, 0.8), h * 0.012); c.fill()
    c.restore()


def box(c, x, y, w, h, s, rgb=(150, 160, 156), size=26, a=0.85):
    P.col(c, (16, 24, 32), 0.9); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    P.col(c, rgb, 0.6); c.set_line_width(1.8); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()
    lines = s.split('\n')
    for i, ln in enumerate(lines):
        P.text(c, ln, x, y + 9 + (i - (len(lines) - 1) / 2) * (size + 6), size, P.TEXT, a, align='c')


def bones(c, x, y, s, seed=0):
    r = random.Random(seed)
    for i in range(7):
        a = r.uniform(-0.5, 0.5); l = s * r.uniform(0.5, 1.2); bx = x + r.uniform(-s, s); by = y + r.uniform(-s * 0.2, s * 0.2)
        P.line(c, [(bx - l / 2 * math.cos(a), by - l / 2 * math.sin(a)), (bx + l / 2 * math.cos(a), by + l / 2 * math.sin(a))], (130, 124, 104), s * 0.09, 0.8)
        for e in (-1, 1):
            P.col(c, (130, 124, 104), 0.8); c.new_path(); c.arc(bx + e * l / 2 * math.cos(a), by + e * l / 2 * math.sin(a), s * 0.07, 0, 6.2832); c.fill()
    c.new_path(); P.col(c, (130, 124, 104), 0.8); c.set_line_width(s * 0.08); c.arc(x + s * 1.4, y - s * 0.1, s * 0.7, 2.4, 4.4); c.stroke()        # a curved tusk


def scales(S, tilt, at=None):
    c = S.new(0.6); P.line(c, [(960, 300), (960, 860)], (110, 120, 124), 10); P.fillp(c, [(860, 880), (1060, 880), (1000, 850), (920, 850)], (110, 120, 124))
    c = S.new(0.62)
    P.line(c, [(480, 330), (1440, 330)], (130, 140, 144), 9)
    for x in (480, 1440):
        P.line(c, [(x, 330), (x - 110, 560)], (130, 140, 144), 2); P.line(c, [(x, 330), (x + 110, 560)], (130, 140, 144), 2)
        P.col(c, (130, 140, 144)); c.new_path(); c.save(); c.translate(x, 560); c.scale(1, 0.18); c.arc(0, 0, 130, 0, 6.2832); c.fill(); c.restore()
    t0 = S.time(at) if at else 2.0
    S.set(xform=lambda t: (0, 0, tilt * E.smooth((t - t0) / 10.0), 960, 330))


# ---------------------------------------------------------------- chapter 7
@scene(7, None, cam='in')
def map7(S):
    P.chapter_map(S, -100, 44, 25, (-104, 39), 'Clovis-age sites with a "black mat"', 'Chapter Seven', 'The Comet Hypothesis', 'North America, about 12,900 years ago',
                  'the proposed impact', 12900, 12800, bp=True,
                  places=[(-100, 55, 'NORTH AMERICA', 26), (-60, 34, 'Atlantic Ocean', 20), (-135, 34, 'Pacific Ocean', 20)])


@scene(7, 'A popular book followed in two thousand and six', cam='up')
def idea_begins(S):
    P.night(S, 'deep', yh=780, stars=700, clouds=0.1, pole=(400, -300))
    c = S.new(0.3, at=2, fade=5); P.streak(c, 1100, 140, 1500, 300, a=0.4)
    c = S.new(0.3, at=3, fade=4); P.text(c, '?', 1560, 270, 70, P.TEXT, 0.5, italic=True)
    c, f = P.vista(S, 'deep', 760, 701, (20, 30, 42), (12, 18, 24), stars=0, clouds=0)
    P.woods(c, P.X0, P.X1, f, 60, 40, 110, 'pine', (6, 10, 12), 3)
    c, _ = P.fore(S, 1010, 702, (5, 8, 10))
    P.label(S, '2001: first set out — 2007: the paper', 'in two thousand and seven, came the paper', sub='the idea reaches the scientific world')


@scene(7, 'It was published in a respected American journal', cam='right')
def the_paper(S):
    P.panel(S, (10, 10, 12), (20, 18, 16), glow=(900, 560, 800, (90, 76, 56)))
    c = S.new(0.6); page(c, 560, 180, 560, 760, 18, 3, rot=-0.05); page(c, 980, 240, 520, 700, 16, 5, rot=0.06)
    S.set(light=(0.06, 16, (190, 160, 120)))
    P.lamp(S, 1500, 300, 0.7, r=520, strength=0.22)
    P.label(S, 'a paper with twenty-six authors, 2007', 'It had twenty six authors', sub='claim: an impact 12,900 years ago behind the extinctions and the cooling', y=1000, hold=14)


@scene(7, 'The starting point is a layer in the ground', cam='in')
def black_mat(S):
    P.panel(S, (8, 9, 9), (16, 16, 14), dust=0.08)
    c = S.new(0.6); ys = P.strata(c, P.X0, 150, P.X1 - P.X0, 900, SOIL, 6, wav=9)
    S.set(light=(0.06, 14, (190, 160, 120)))
    c = S.new(0.62, at='The bones of mammoths and other vanished animals lie beneath it', fade=4)
    bones(c, 620, ys[2][0] + 150, 110, 3); P.point(c, 1260, ys[2][0] + 170, 150, 'clovis', seed=2, rot=1.2)
    P.note(c, 'mammoth bones and Clovis points: below', 960, ys[2][1] - 20, 26, align='c')
    c = S.new(0.62, at='there are neither', fade=3); P.note(c, 'above: neither', 960, ys[0][0] + 120, 26, align='c')
    P.label(S, 'the black mat', 'the black mat', sub='a thin, dark, carbon-rich band at around fifty Clovis-age sites', x=1150, y=ys[1][0] - 90 + 270)
    P.label(S, 'base dated to roughly 12,900 years ago', 'roughly twelve thousand nine hundred years ago', x=1150, y=ys[1][0] - 90 + 270)


@scene(7, 'The authors of the two thousand and seven paper reported', cam='left')
def markers(S):
    c = S.new(0.5); P.scope(c, 960, 540, 520, (34, 32, 28))
    r = random.Random(8)
    items = [('There were tiny magnetic grains', 'magnetic grains', 'grain'), ('microscopic spheres of once molten material', 'tiny spheres', 'sphere'), ('There was charcoal and soot', 'charcoal and soot', 'char'),
             ('small balls of carbon', 'carbon balls', 'ball'), ('contained nanodiamonds', 'nanodiamonds (reported)', 'dia')]
    for i, (at, nm, kind) in enumerate(items):
        a = -2.2 + i * 1.15; x, y = 960 + 300 * math.cos(a), 540 + 270 * math.sin(a); c = S.new(0.7, at=at, fade=2.5); c.new_path()
        for k in range(7):
            px, py = x + r.uniform(-70, 70), y + r.uniform(-60, 60)
            if kind == 'grain':
                P.boulder(c, px, py, 22, 16, (60, 60, 66), k, tex=False)
            elif kind == 'sphere':
                P.rgrad(c, px - 3, py - 3, 1, 12, [(0, (150, 140, 120)), (1, (50, 44, 38))]); c.arc(px, py, 11, 0, 6.2832); c.fill()
            elif kind == 'char':
                P.fillp(c, [(px - 14, py - 4), (px + 8, py - 10), (px + 14, py + 6), (px - 6, py + 9)], (14, 13, 12))
            elif kind == 'ball':
                P.col(c, (26, 24, 22)); c.arc(px, py, 13, 0, 6.2832); c.fill(); P.col(c, (70, 66, 60), 0.5); c.arc(px - 3, py - 3, 5, 0, 6.2832); c.fill()
            else:
                P.fillp(c, [(px, py - 9), (px + 8, py), (px, py + 9), (px - 8, py)], (130, 150, 160), 0.8)
        P.note(c, nm, x, y + 96, 24, align='c')
    P.label(S, 'iridium: more common in meteorites', 'the rare metal iridium', x=1360, y=1000)


@scene(7, 'From all of this, the authors drew a bold picture', cam='out')
def as_proposed(S):
    P.night(S, 'deep', yh=700, stars=600, clouds=0.1, pole=(300, -500))
    c = S.new(0.3, at=2, fade=6)
    for (x0, y0, x1, y1, a) in [(300, 60, 780, 260, 0.4), (620, 20, 1000, 200, 0.3), (980, 80, 1380, 290, 0.35), (1300, 30, 1620, 180, 0.25)]:
        P.streak(c, x0, y0, x1, y1, a=a, w=4)
    c = S.new(0.5); P.icewall(c, P.X0, P.X1, lambda x: 600 + 40 * math.sin(x / 500.0), 760, 14, lit=0.1)
    c = S.new(0.75); f = P.ridge(c, 780, 16, 711, (16, 24, 30), (8, 12, 16), freq=1 / 800); P.woods(c, P.X0, P.X1, f, 70, 40, 100, 'spruce', (6, 10, 12), 4)
    c, _ = P.fore(S, 1010, 712, (5, 8, 10))
    P.imagined(S, 'the hypothesis, as its supporters picture it')
    P.label(S, 'one or more objects from space', 'one or more objects from space', sub='perhaps fragments of a comet, bursting in the air or striking the ice')


@scene(7, 'The consequences, as they imagined them, came in a chain', cam='right')
def chain(S):
    P.panel(S, glow=(960, 540, 1000))
    steps = [('The heat and shock would have set off wildfires', 'heat and shock'), ('That was their explanation for the charcoal and soot', 'wildfires\nacross the continent'),
             ('The fires and the blast would have killed', 'animals and hunters\nstruck down'), ('the impact would have broken the dam of ice', 'the ice dam of\nLake Agassiz breaks'),
             ('That fresh water would have slowed the Atlantic circulation', 'fresh water slows\nthe Atlantic current'), ('and so brought on the Younger Dryas', 'the Younger Dryas')]
    for i, (at, s) in enumerate(steps):
        x = 330 + (i % 3) * 630; y = 380 + (i // 3) * 300; c = S.new(0.6, at=at, fade=3)
        box(c, x, y, 480, 150, s)
        if i:
            px = 330 + ((i - 1) % 3) * 630; py = 380 + ((i - 1) // 3) * 300
            if py == y:
                P.arrow(c, px + 250, y, x - 250, y, P.TEXT, 2.5, 0.5)
            else:
                P.flow(c, [(px, py + 85), (960, 530), (x, y - 85)], P.TEXT, 2.5, 0.5, head=14)
    c = S.new(0.6); P.note(c, 'the chain of events as the 2007 paper proposed it', 960, 200, 26, align='c')


@scene(7, 'Notice that, in its original form', cam='in')
def two_triggers(S):
    P.panel(S, glow=(960, 600, 900))
    c = S.new(0.6); box(c, 960, 620, 620, 120, 'fresh water in the North Atlantic'); box(c, 960, 860, 420, 110, 'the cooling'); P.arrow(c, 960, 690, 960, 800, P.TEXT, 2.5, 0.5)
    c = S.new(0.6, at='the ordinary retreat of an ice margin', fade=3); box(c, 520, 330, 520, 130, 'a retreating ice margin\nopens a new drainage route', COOL); P.flow(c, [(520, 400), (700, 500), (860, 556)], COOL, 3, 0.6, head=16)
    c = S.new(0.6, at='it puts a blow from the sky', fade=3); box(c, 1400, 330, 420, 130, 'a blow from the sky', WARM); P.flow(c, [(1400, 400), (1220, 500), (1060, 556)], WARM, 3, 0.6, head=16)
    c = S.new(0.6, at='What it adds is a different trigger', fade=3); P.note(c, 'same mechanism — a different trigger', 960, 180, 30, align='c')


@scene(7, 'And it offered something that the ordinary explanation did not', cam='left')
def one_cause(S):
    P.panel(S, (6, 8, 14), (14, 18, 26), glow=(960, 300, 600, (90, 76, 50)))
    c = S.new(0.6); P.streak(c, 700, 120, 960, 240, a=0.5)
    for i, (at, nm) in enumerate([('The sudden cold', 'the sudden cold'), ('The disappearance of the mammoths', 'the vanished giants'), ('And the end of the Clovis way of life', 'the end of Clovis')]):
        x = 420 + i * 540; c = S.new(0.6, at=at, fade=3)
        P.flow(c, [(960, 260), ((960 + x) / 2, 420), (x, 560)], P.TEXT, 2, 0.35, head=14)
        if i == 0:
            for k in range(6):
                a = k * 1.047; P.line(c, [(x - 70 * math.cos(a), 700 - 70 * math.sin(a)), (x + 70 * math.cos(a), 700 + 70 * math.sin(a))], COOL, 5, 0.8)
        elif i == 1:
            P.beast(c, 'mammoth', x - 10, 780, 150, (60, 66, 70))
        else:
            P.point(c, x, 700, 190, 'clovis', seed=4)
        P.note(c, nm, x, 860, 28, align='c')


@scene(7, 'In the years after two thousand and seven', cam='out')
def fifty_sites(S):
    pj = P.geo_map(S, 10, 25, 9.6, wrap=True)
    r = random.Random(12)
    zones = [(-105, 38, 16, 9, 22), (-65, -30, 8, 14, 5), (5, 50, 12, 6, 9), (38, 35, 8, 5, 5), (25, -25, 8, 8, 3), (100, 40, 20, 10, 6)]
    k = 0
    for (lo, la, dl, dla, n) in zones:
        for i in range(n):
            c = S.new(0.8, at=2 + k * 0.5, fade=2); x, y = pj(lo + r.uniform(-dl, dl), la + r.uniform(-dla, dla)); k += 1
            P.col(c, WARM, 0.8); c.new_path(); c.arc(x, y, 5, 0, 6.2832); c.fill(); P.halo(c, x, y, 16, WARM, 0.3)
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic — not the actual site locations', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'by their own count: more than fifty sites on five continents', 'more than fifty sites on five continents', sub='with added markers: shocked quartz, high-temperature glass', hold=10)


@scene(7, 'Then, in two thousand and thirteen', cam='in')
def platinum(S):
    P.panel(S, glow=(1000, 540, 900))
    c = S.new(0.6); P.icecore(c, 200, 200, 1520, 130, 70, 5, dust=0.2)
    S.set(light=(0.09, 20))
    c = S.new(0.6); P.axes(c, 200, 440, 1520, 400, 'time', 'platinum in the ice')
    pts = [(200 + 1520 * i / 200, 820 - (0.03 + 0.9 * math.exp(-((i - 104) / 7.0) ** 2) + 0.02 * math.sin(i * 1.7)) * 360) for i in range(201)]
    P.curve(S, 0.6, pts, (176, 186, 196), 'They found a striking rise in platinum', S.time('They found a striking rise in platinum') + 10)
    c = S.new(0.6, at='They did not find a matching rise in iridium', fade=3)
    P.line(c, [(200 + 1520 * i / 40, 812 + 3 * math.sin(i)) for i in range(41)], (150, 126, 90), 3, 0.7); P.note(c, 'iridium: no matching rise', 1700, 790, 24, align='r', rgb=(170, 146, 110))
    P.label(S, 'a Harvard team tests the idea in Greenland ice', 'A team of scientists at Harvard University', y=950, x=200)
    P.label(S, 'platinum: about a hundredfold', 'about a hundredfold', sub='right around the beginning of the cold', y=950, x=200)


@scene(7, 'And in two thousand and eighteen there was a further stir', cam='down')
def hiawatha(S):
    P.night(S, 'deep', yh=330, stars=260, clouds=0.1)
    c = S.new(0.55)
    P.lgrad(c, 0, 320, 0, 760, [(0, (110, 136, 150)), (1, (44, 66, 82))]); c.rectangle(P.X0, 320, P.X1 - P.X0, 460); c.fill()
    P.varves(c, P.X0, 320, P.X1 - P.X0, 440, 30, pale=(100, 126, 140), dark=(84, 110, 124), seed=3)
    P.lgrad(c, 0, 320, 0, 760, [(0, (160, 190, 200), 0.2), (1, (10, 20, 30), 0.5)]); c.rectangle(P.X0, 320, P.X1 - P.X0, 440); c.fill()
    c = S.new(0.6)                                                   # bedrock with a broad bowl
    c.move_to(P.X0, 740)
    for x in range(P.X0, P.X1 + 20, 20):
        d = (x - 960) / 520.0; bowl = 150 * max(0.0, 1 - d * d) - 36 * math.exp(-((abs(d) - 1.0) / 0.12) ** 2)
        c.line_to(x, 740 + bowl + 6 * math.sin(x / 50.0))
    c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path(); P.lgrad(c, 0, 720, 0, 1300, [(0, (52, 48, 44)), (1, (14, 13, 12))]); c.fill()
    c = S.new(0.62, at=3, fade=3)
    P.arrow(c, 440, 1000, 1480, 1000, P.TEXT, 2, 0.5); P.arrow(c, 1480, 1000, 440, 1000, P.TEXT, 2, 0.5); P.note(c, '31 kilometers across', 960, 1040, 26, align='c')
    P.note(c, 'about a kilometer of ice', 1560, 540, 26); P.arrow(c, 1530, 340, 1530, 740, P.TEXT, 2, 0.4)
    P.snowfall(S, 0.1, v=(10, 8))
    P.label(S, 'the Hiawatha crater, north-west Greenland', 'They named it Hiawatha', sub='found beneath the ice in 2018 — its age not yet known', y=150)


@scene(7, 'Meanwhile, the idea had travelled far beyond the scientific journals', cam='right')
def beyond_journals(S):
    P.panel(S, (10, 9, 9), (22, 18, 16), glow=(1300, 500, 700, (60, 80, 110)))
    c = S.new(0.6); r = random.Random(5); P.col(c, (16, 14, 12)); c.rectangle(P.X0, 880, P.X1 - P.X0, 500); c.fill()
    x = 220
    for i in range(11):                                              # a shelf of unnamed books
        w = r.uniform(46, 90); h = r.uniform(300, 430)
        P.block(c, x, 880 - h, w, h, P.mix((70, 44, 36), (36, 52, 66), r.random()), i, j=0.0, tex=False); x += w + 4
    c = S.new(0.62); P.col(c, (10, 10, 12)); c.rectangle(1140, 330, 560, 350); c.fill(); P.col(c, (4, 4, 5)); c.rectangle(1380, 680, 80, 200); c.fill()
    P.rgrad(c, 1420, 500, 20, 300, [(0, (70, 100, 130)), (1, (20, 30, 44))]); c.rectangle(1160, 350, 520, 310); c.fill()
    S.glow(1420, 500, 520, (70, 110, 150), 0.62, strength=0.3, flicker=0.3, rate=1.6)
    P.label(S, 'best-selling books and television', 'best selling books and in television documentaries', sub='the lost-civilization story is not part of the scientific hypothesis', y=1000)


@scene(7, 'So that is the case, set out as fairly as we can', cam='in')
def the_case(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.strata(c, 260, 420, 1400, 300, SOIL, 9, wav=6)
    for i, (at, nm) in enumerate([('A dark layer in the earth', 'a dark layer'), ('Microscopic spheres, tiny diamonds, rare metals', 'spheres, diamonds, rare metals'), ('A spike of platinum in the ice', 'a platinum spike'),
                                  ('A crater under Greenland', 'a crater under Greenland'), ('one event proposed to explain', 'one event for a cold snap, an extinction, a culture')]):
        c = S.new(0.62, at=at, fade=3); P.note(c, nm, 300 + (i % 2) * 720, 250 + (i // 2) * 60 if i < 4 else 830, 28 if i < 4 else 30)
    c = S.new(0.3, at=2, fade=5); P.streak(c, 1280, 80, 1620, 200, a=0.3)


# ---------------------------------------------------------------- chapter 8
@scene(8, None, cam='in')
def map8(S):
    P.chapter_map(S, -52, 73, 34, (-66.5, 78.7), 'Hiawatha crater', 'Chapter Eight', 'Weighing the Comet', 'the evidence, tested piece by piece',
                  'the hypothesis under test', 12900, 12800, bp=True, extra=[(-38.5, 72.6, 'platinum in the ice')],
                  places=[(-42, 66, 'GREENLAND', 26), (-85, 72, 'Arctic Canada', 20), (-18, 65, 'Iceland', 20)])


@scene(8, 'So in the years after two thousand and seven', cam='right')
def retest(S):
    P.panel(S, (9, 10, 12), (20, 20, 20), glow=(700, 500, 800, (90, 80, 60)))
    c = S.new(0.6); P.col(c, (18, 16, 14)); c.rectangle(P.X0, 820, P.X1 - P.X0, 600); c.fill()
    P.col(c, INK)                                                    # a microscope and sample jars on a bench
    c.rectangle(560, 790, 260, 30); c.fill(); c.rectangle(670, 420, 36, 370); c.fill(); c.new_path()
    c.save(); c.translate(660, 470); c.rotate(-0.5); c.rectangle(-30, -170, 60, 260); c.fill(); c.restore(); c.rectangle(600, 690, 170, 16); c.fill()
    for i in range(6):
        P.jar(c, 1040 + i * 120, 820, 120 + (i % 3) * 20, (60, 66, 62))
    P.lamp(S, 760, 380, 0.6, r=420, strength=0.3)
    P.label(S, 'independent teams, fresh samples', 'a number of independent teams went looking', sub='repeating the observations, one marker at a time', y=1000)


@scene(8, 'Begin with the tiny magnetic spheres', cam='in')
def spheres_retest(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.axes(c, 260, 260, 1400, 520, 'depth in the sediment', 'magnetic spheres')
    rep = [(260 + 1400 * i / 120, 760 - (0.05 + 0.8 * math.exp(-((i - 60) / 5.0) ** 2)) * 460) for i in range(121)]
    c = S.new(0.6); P.line(c, rep, WARM, 3, 0.55, dash=[12, 9]); P.note(c, 'the reported peak', 1040, 330, 26, rgb=(190, 160, 120))
    r = random.Random(2)
    P.curve(S, 0.6, [(260 + 1400 * i / 120, 730 + r.uniform(-9, 9)) for i in range(121)], COOL, 'They could not reproduce the spike', S.time('They could not reproduce the spike') + 8)
    c = S.new(0.6, at='They could not reproduce the spike', fade=3); P.note(c, 'the independent search, 2009', 1300, 700, 26, rgb=COOL, align='c')


@scene(8, 'Next, the nanodiamonds', cam='left')
def diamonds_retest(S):
    P.panel(S, (6, 8, 12), (12, 16, 22), glow=(960, 520, 700))
    c = S.new(0.6, until='did not find the diamonds that had been reported', fade=6)
    for i in range(7):
        for j in range(5):
            x = 600 + i * 120 + (j % 2) * 60; y = 300 + j * 110
            if i < 6:
                P.line(c, [(x, y), (x + 120, y)], (110, 130, 140), 2, 0.5)
            if j < 4:
                P.line(c, [(x, y), (x + (60 if j % 2 == 0 else -60), y + 110)], (110, 130, 140), 2, 0.5)
            P.col(c, (150, 170, 180), 0.8); c.new_path(); c.arc(x, y, 9, 0, 6.2832); c.fill()
    P.label(S, 'not found in the re-examined samples', 'did not find the diamonds that had been reported', sub='and an air burst could not supply the pressure to make them', y=930, x=560, hold=11)


@scene(8, 'Then the black mat itself', cam='right')
def wet_ground(S):
    c, f = P.vista(S, 'teal', 660, 801, (22, 40, 44), (16, 28, 26), moonpos=(1480, 180), r=26, stars=240, mist=(84, 116, 112))
    c = S.new(0.82); P.water(S, c, 800, P.Y1, (10, 22, 22), (3, 7, 7), depth=0.82, seed=5, shine=(110, 150, 140), n=60)
    for i in range(8):
        x = -200 + i * 330; P.blob(c, [(x, 860 + (i % 3) * 60), (x + 120, 836 + (i % 3) * 60), (x + 260, 862 + (i % 3) * 60), (x + 130, 892 + (i % 3) * 60)], (8, 10, 9), 0.95)
    P.reeds(c, P.X0, P.X1, 880, 260, 110, (8, 14, 11), 4)
    c, _ = P.fore(S, 1020, 802, (4, 6, 5)); P.reeds(c, P.X0, P.X1, 1020, 240, 170, (4, 7, 6), 6)
    P.label(S, 'the remains of ancient wet ground', 'the remains of ancient wet ground', sub='black mats form wherever the water table rises')
    P.label(S, 'thirteen sites in the Atacama Desert', 'thirteen sites in the Atacama Desert', sub='many of them older than the Younger Dryas')


@scene(8, 'In two thousand and eleven, a group of scientists', cam='in')
def requiem(S):
    P.panel(S, (10, 9, 9), (20, 17, 14), glow=(960, 620, 800, (90, 70, 46)))
    c = S.new(0.6)
    for i in range(6):
        page(c, 660 + i * 14, 560 - i * 22, 620, 420, 10, i, rot=0.02 * (i % 3 - 1))
    S.set(light=(0.05, 14, (190, 160, 120)))
    P.lamp(S, 1500, 400, 0.6, r=420, strength=0.26)
    P.label(S, 'a 2011 review: "a requiem"', 'They called it a requiem for the hypothesis', sub='findings not reproduced; markers read as ordinary earthly materials', y=180, hold=11)


@scene(8, 'First, the crater beneath the ice of Greenland', cam='right')
def crater_age(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.line(c, [(200, 560), (1720, 560)], (130, 142, 136), 2, 0.7)
    P.note(c, 'today', 1720, 610, 24, align='r'); P.note(c, '58 million years ago', 200, 610, 24)
    c = S.new(0.6, at='The crater is about fifty eight million years old', fade=4)
    P.halo(c, 200, 560, 70, WARM, 0.5); P.col(c, WARM); c.new_path(); c.arc(200, 560, 12, 0, 6.2832); c.fill(); P.text(c, 'Hiawatha impact', 200, 480, 34, P.TEXT, 0.9, italic=True)
    c = S.new(0.6, at='It has nothing to do with the Younger Dryas', fade=4)
    P.col(c, COOL); c.new_path(); c.arc(1719.7, 560, 8, 0, 6.2832); c.fill(); P.text(c, 'Younger Dryas', 1720, 480, 30, P.TEXT, 0.9, italic=True, align='r')
    P.note(c, '12,900 years ago — too close to "today" to separate at this scale', 1720, 440, 22, align='r')
    P.label(S, 'dated in 2022 by two independent methods', 'They dated these using two independent methods', sub='thousands of times older than the cold spell', y=900, x=200, hold=12)


@scene(8, 'Second, the platinum in the Greenland ice', cam='in')
def platinum_timing(S):
    P.panel(S, glow=(1000, 540, 900))
    c = S.new(0.6); P.axes(c, 240, 240, 1440, 560, 'years', '')
    cool = [(240 + 1440 * i / 200, 330 + 300 * E.smooth((i - 50) / 130.0)) for i in range(201)]
    c = S.new(0.6); P.line(c, cool, COOL, 4, 0.8); P.note(c, 'temperature', 300, 300, 24, rgb=COOL)
    P.line(c, [(240 + 1440 * 0.25, 230), (240 + 1440 * 0.25, 800)], P.TEXT, 1.6, 0.5, dash=[8, 8]); P.note(c, 'cooling begins', 240 + 1440 * 0.25, 210, 24, align='c')
    pt = [(240 + 1440 * i / 200, 780 - 330 * math.exp(-((i - 104) / 8.0) ** 2)) for i in range(201)]
    P.curve(S, 0.6, pt, (176, 186, 196), 'It reported that the platinum rise began', S.time('It reported that the platinum rise began') + 8)
    c = S.new(0.6, at='about forty five years after the start of the cooling', fade=3)
    P.arrow(c, 240 + 1440 * 0.25, 860, 240 + 1440 * 0.47, 860, WARM, 2.5, 0.7); P.note(c, 'about 45 years later', 240 + 1440 * 0.36, 900, 24, align='c', rgb=WARM)
    P.note(c, 'platinum — lasting about 14 years', 240 + 1440 * 0.62, 520, 24)
    P.label(S, 'a 2025 study of the timing', 'a new study looked again at the timing', sub='a signal that arrives after the cold has begun cannot be its cause', y=1000, x=240, hold=12)


@scene(8, 'And a signal that lasts for fourteen years', cam='up')
def iceland(S):
    P.night(S, 'deep', yh=700, stars=420, clouds=0.25)
    c = S.new(0.5); c.move_to(P.X0, 700); c.line_to(500, 690); c.line_to(840, 420); c.line_to(900, 400); c.line_to(1010, 404); c.line_to(1070, 430); c.line_to(1500, 690); c.line_to(P.X1, 700); c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1)
    P.lgrad(c, 0, 400, 0, 900, [(0, (30, 28, 30)), (1, (12, 12, 14))]); c.fill()
    P.fillp(c, [(925, 401), (990, 403), (975, 440), (945, 462)], (140, 66, 30), 0.45)
    S.glow(955, 390, 300, (190, 90, 40), 0.5, strength=0.5, flicker=0.25, rate=0.8)
    S.drift('cloud', 0.45, -200, 420, (70, 56, 50), 0.5, v=(9, -2), scale=220)
    c = S.new(0.8); P.water(S, c, 760, P.Y1, (14, 18, 24), (4, 5, 8), depth=0.8, seed=3, shine=(170, 100, 60))
    P.label(S, 'a long volcanic eruption in Iceland?', 'a long volcanic eruption in Iceland', sub="the study's suggested source for the platinum")


@scene(8, 'There are other difficulties, of a broader kind', cam='left')
def dating_problem(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.axes(c, 300, 220, 1300, 620, 'age  →  younger', '')
    P.line(c, [(950, 210), (950, 840)], COOL, 3, 0.6); P.note(c, 'start of the Younger Dryas', 950, 190, 24, align='c', rgb=COOL)
    r = random.Random(6)
    for i in range(22):
        y = 260 + i * 26; x = 950 + r.uniform(-260, 260); e = r.uniform(60, 260) if i not in (5, 14) else 18
        c2 = S.new(0.6, at=2 + i * 0.6, fade=2)
        P.line(c2, [(x - e, y), (x + e, y)], (150, 150, 140), 2, 0.6); P.col(c2, WARM if e < 30 else (150, 150, 140)); c2.new_path(); c2.arc(x, y, 5, 0, 6.2832); c2.fill()
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'few sites are dated precisely enough', 'very few of the sites are dated precisely enough', y=960, x=300)


@scene(8, 'Another is the simplest of all', cam='right')
def not_at_once(S):
    c, f = P.vista(S, 'dawn', 680, 811, (50, 56, 64), (36, 44, 44), stars=60, clouds=0.3, sun=(380, 700), mist=(130, 126, 120))
    P.herd(c, 'mammoth', [(1100, f(1100) + 40), (1300, f(1300) + 60)], 110, INK, 2, flip=True)
    P.herd(c, 'bison', [(600, f(600) + 60), (700, f(700) + 80), (800, f(800) + 56)], 60, INK, 3)
    c = S.new(0.86); P.ridge(c, 900, 14, 812, (18, 22, 20), (8, 10, 9), freq=1 / 700); P.crowd(c, [(1500, 916), (1550, 920), (1610, 914), (1660, 922)], 58, (5, 7, 7), 'walk', 4)
    c, _ = P.fore(S, 1010, 813, (6, 8, 7), (14, 18, 14), 500, 30)
    P.label(S, 'the animals did not all vanish at one moment', 'the great animals did not all vanish at one moment', sub='and the people did not vanish at all')


@scene(8, 'In two thousand and twenty three, a group of thirteen scientists', cam='in')
def refutation(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6)
    for i in range(13):
        P.figure(c, 420 + i * 90, 330, 110, (40, 50, 56))
    P.note(c, 'thirteen scientists, 2023: a "comprehensive refutation"', 960, 400, 28, align='c')
    for i, (at, s) in enumerate([('there are no craters of the right age', 'no craters of the right age'), ('the microscopic evidence is poorly identified', 'markers poorly identified, and not unique to impacts'),
                                 ('show no sign of a sudden continental catastrophe', 'no sign of a sudden continental catastrophe'), ('the hypothesis should be rejected', 'conclusion: the hypothesis should be rejected')]):
        c = S.new(0.6, at=at, fade=3); P.text(c, s, 960, 520 + i * 90, 32, P.TEXT, 0.85, italic=True, align='c')


@scene(8, 'In fairness, the supporters have not accepted this', cam='left')
def rebuttal(S):
    P.panel(S, (10, 9, 9), (20, 17, 14), glow=(960, 560, 900, (80, 66, 46)))
    c = S.new(0.6)
    for i in range(5):
        page(c, 300 + i * 12, 420 - i * 16, 520, 380, 9, i, rot=-0.03)
    for i in range(3):
        page(c, 1110 + i * 12, 440 - i * 16, 520, 380, 9, 20 + i, rot=0.03)
    c = S.new(0.6, at=2, fade=3); P.note(c, 'the critics', 560, 880, 28, align='c'); P.note(c, 'the 2024 rebuttal', 1370, 880, 28, align='c')
    P.label(S, 'two of the group\'s other papers were withdrawn', 'have been formally withdrawn by the journal', y=180)


@scene(8, 'So let us say plainly where things stand', cam='in')
def where_it_stands(S):
    P.panel(S, glow=(960, 500, 900))
    scales(S, -7, 'It is not accepted by most scientists')
    c = S.new(0.6, at='It is not accepted by most scientists', fade=3); P.note(c, 'most scientists: not accepted', 480, 720, 28, align='c')
    c = S.new(0.6, at='A small group of researchers continues to defend it', fade=3); P.note(c, 'a small group defends it', 1440, 720, 28, align='c')
    P.label(S, 'a hypothesis', 'The Younger Dryas impact hypothesis is a hypothesis', sub='new evidence would need independent teams and secure dates', y=960, x=700, hold=12)


@scene(8, 'And so the title of our story remains honest', cam='right')
def still_open(S):
    P.night(S, 'night', moonpos=(1380, 210), r=34, yh=640, stars=420)
    for k, (y, rgb, d, v) in enumerate([(650, (20, 42, 54), 0.5, 5), (760, (14, 30, 42), 0.72, -8), (900, (8, 18, 26), 0.92, 11)]):
        c = S.new(d); P.ridge(c, y, 20 + k * 8, 821 + k, rgb, P.mix(rgb, (0, 0, 0), 0.5), freq=1 / (260 + k * 70))
        S.set(xform=lambda t, v=v, k=k: (v * math.sin(t * 0.25 + k), 4 * math.sin(t * 0.6 + k * 1.3), 0, 0, 0), light=(0.08, 14 + k * 3))
    c = S.new(0.6); P.floe(c, 500, 700, 220, 70, 3); P.floe(c, 1500, 760, 300, 90, 4)
    P.label(S, 'the mechanism is understood — the trigger is not pinned down', 'has not been pinned down', hold=9)
