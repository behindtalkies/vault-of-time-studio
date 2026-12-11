# Opening + Chapter 1: The World Wakes from the Ice.   (scene, P, E are injected by video.py)
import math, random
INK = (8, 12, 16)
LAURENTIDE = [(-125, 48), (-116, 47.5), (-106, 47), (-100, 44.5), (-95, 41.5), (-90, 39.5), (-84, 40), (-78, 41), (-72, 41), (-67, 44), (-60, 46.5),
              (-55, 51), (-58, 57), (-62, 62), (-68, 68), (-78, 74), (-92, 78), (-110, 77), (-125, 73), (-136, 68), (-140, 61), (-134, 56), (-128, 51)]
SCAND = [(5, 58.5), (11, 55.5), (18, 54), (28, 55), (38, 59), (44, 65), (40, 70), (26, 72), (12, 69), (4, 63)]
BRIT = [(-9, 52.5), (-3, 52.5), (0, 56), (-3, 59.5), (-8, 58)]


def temp_curve(x, y, w, h, seq, n=160, seed=0):
    """seq = [(u, level)] breakpoints; returns chart points with a little year-to-year wobble."""
    r = random.Random(seed); pts = []
    for i in range(n + 1):
        u = i / n
        for (u0, v0), (u1, v1) in zip(seq[:-1], seq[1:]):
            if u0 <= u <= u1:
                v = v0 + (v1 - v0) * E.smooth((u - u0) / max(1e-6, u1 - u0)); break
        pts.append((x + u * w, y + h - (v + r.uniform(-0.025, 0.025)) * h))
    return pts


@scene(0, None, cam='in')
def crater_lake(S):
    P.night(S, 'teal', moonpos=(1450, 190), r=30, crescent=0.3, yh=640)
    c = S.new(0.45); f = P.ridge(c, 560, 46, 11, (18, 36, 42), (10, 22, 28), freq=1 / 800)
    P.woods(c, P.X0, P.X1, f, 220, 26, 60, ('spruce', 'oak'), (10, 22, 26), 3)
    c = S.new(0.7); P.ground(c, 610, (12, 22, 24), (6, 12, 14))
    lake = P.ering(960, 760, 760, 150, 60)
    P.poly(c, lake); P.lgrad(c, 0, 610, 0, 910, [(0, (22, 50, 60)), (1, (8, 20, 28))]); c.fill()
    P.shimmer(S, 0.7, lake, (120, 160, 168), n=90, seed=4, amax=0.4)
    S.drift('mist', 0.8, 560, 820, (80, 112, 120), 0.2, v=(5, 0))
    c, f = P.fore(S, 960, 5, (5, 9, 11), (12, 22, 20), 600, 34)
    P.woods(c, P.X0, 300, f, 9, 260, 420, 'spruce', (4, 8, 9), 6); P.woods(c, 1750, P.X1, f, 8, 240, 400, 'spruce', (4, 8, 9), 7)
    c = S.new(0, at=-1.2, fade=2.5, until=9.5, screen=True)
    P.text(c, 'VAULT OF TIME', 960, 120, 22, (150, 160, 150), 0.75, spacing=10, align='c')
    P.label(S, 'Meerfelder Maar, western Germany', 'there is a small, round lake', sub='a lake in the crater of an old volcano')
    P.label(S, 'about 12,000 yearly layers', 'about twelve thousand of them', sub='one pale and one dark for every year')


@scene(0, 'Scientists have read those pages', cam='right')
def diary_of_mud(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6)
    P.varves(c, 200, 300, 760, 480, 22, seed=3)                                  # calm years
    P.varves(c, 960, 300, 760, 480, 13, pale=(104, 96, 74), dark=(26, 26, 26), seed=8, rough=0.25)   # stormy years
    P.lgrad(c, 0, 300, 0, 780, [(0, (0, 0, 0), 0.35), (0.3, (0, 0, 0), 0), (1, (0, 0, 0), 0.45)]); c.rectangle(200, 300, 1520, 480); c.fill()
    S.set(light=(0.08, 20))
    c = S.new(0.6, at='the diary changes', fade=3)
    P.line(c, [(960, 250), (960, 830)], (200, 150, 90), 3, 0.8, dash=[10, 8])
    P.note(c, 'calm lake', 580, 860, 26, align='c'); P.note(c, 'stormy lake', 1340, 860, 26, align='c')
    P.label(S, '12,679 years before the present', 'twelve thousand six hundred and seventy nine', sub='the change falls between one year and the next', y=180)


@scene(0, 'More than a thousand miles away', cam='out')
def greenland_far(S):
    P.night(S, 'deep', moonpos=(420, 200), r=26, yh=700, stars=520, clouds=0.12)
    c = S.new(0.45); P.ridge(c, 650, 26, 21, (60, 84, 98), (30, 46, 58), freq=1 / 1500)
    c = S.new(0.7); P.ridge(c, 720, 18, 22, (52, 72, 86), (20, 32, 42), freq=1 / 1300)
    for i in range(30):
        P.line(c, [(-300 + i * 90, 760 + (i * 37) % 200), (-180 + i * 90, 752 + (i * 37) % 200)], (120, 150, 164), 3, 0.12)
    S.set(light=(0.09, 16))
    c, f = P.fore(S, 990, 23, (14, 24, 32)); P.drillcamp(c, 1380, 1000, 210, (6, 10, 14))
    P.snowfall(S, 0.22, v=(9, 14))
    P.label(S, 'the ice of Greenland', 'in the ice of Greenland', sub='the snowfall thins, the dust rises')


@scene(0, 'It stayed cold for about twelve hundred years', cam='left')
def long_winter(S):
    c, f = P.vista(S, 'night', 680, 31, (30, 46, 60), (40, 56, 68), moonpos=(1500, 180), r=28, stars=380, mist=(90, 116, 130))
    for x in (700, 840, 960):
        P.tent(c, x, f(x) + 26, 120, 76, (16, 20, 22))
    P.crowd(c, [(1040, f(1040) + 30), (1075, f(1075) + 34), (1120, f(1120) + 30)], 40, INK, seed=2)
    P.campfire(S, c, 1085, f(1085) + 40, 0.68, s=10, r=170)
    c, _ = P.fore(S, 990, 32, (20, 30, 38)); P.woods(c, 100, 500, 1000, 5, 60, 110, 'bare', (5, 8, 10), 4)
    P.snowfall(S, 0.26)
    P.imagined(S)
    P.label(S, 'about 1,200 years', 'about twelve hundred years', sub='some fifty generations')


@scene(0, 'And then it ended, faster than it had begun', cam='in')
def button(S):
    P.panel(S, glow=(1200, 420, 800, (90, 80, 60)))
    c = S.new(0.6); P.axes(c, 300, 260, 1320, 520, 'time', 'temperature over Greenland')
    S.set(alpha=None)
    pts = temp_curve(300, 280, 1320, 480, [(0, 0.2), (0.42, 0.2), (0.6, 0.85), (1, 0.86)], seed=2)
    P.curve(S, 0.6, pts, (196, 150, 92), 1.0, 13.0)
    P.label(S, 'about +10 °C  (18 °F)', 'about ten degrees Celsius', sub='within a single human lifetime', x=1180, y=560)


@scene(0, 'This cold spell has a name', cam='up')
def the_name(S):
    P.panel(S, (6, 12, 14), (16, 26, 26), glow=(960, 600, 700, (70, 90, 80)))
    c = S.new(0.6)
    r = random.Random(5)
    for i in range(60):
        P.boulder(c, r.uniform(P.X0, P.X1), r.uniform(880, 1250), r.uniform(60, 200), r.uniform(30, 80), (34, 40, 40), i, tex=False)
    c = S.new(0.8)
    for (x, y, s) in [(700, 660, 92), (960, 560, 128), (1230, 680, 84), (500, 780, 60), (1440, 790, 64)]:
        P.dryas(c, x, y, s)
    c = S.new(0, at=1.6, fade=3, screen=True)
    P.text(c, 'The Younger Dryas', 960, 250, 66, P.TEXT, 0.9, align='c')
    P.text(c, 'about 12,900 to 11,700 years ago', 960, 304, 27, (160, 166, 152), 0.8, italic=True, align='c')


@scene(0, 'What most scientists think caused it', cam='right')
def the_story(S):
    c, f = P.vista(S, 'dusk', 690, 41, (44, 44, 60), (30, 36, 48), stars=200, clouds=0.25, sun=(300, 730))
    P.herd(c, 'mammoth', [(1180, f(1180) + 30), (1400, f(1400) + 44), (1560, f(1560) + 30)], 120, INK, 3)
    P.crowd(c, [(520, f(520) + 40), (560, f(560) + 44), (610, f(610) + 40)], 30, INK, 'walk', 4)
    c = S.new(0.3, at='and why a comet was proposed', fade=4, until='What became of the mammoths')
    P.streak(c, 1250, 90, 1640, 250, a=0.4); P.note(c, 'a comet?  proposed, and tested', 1250, 300, 24, align='l')
    c, _ = P.fore(S, 995, 42, (10, 14, 20), (18, 24, 28), 500, 30)
    S.drift('mist', 0.8, 660, 880, (120, 110, 120), 0.14, v=(4, 0))


@scene(0, 'Some of this is settled', cam='out')
def settled(S):
    P.night(S, 'deep', yh=760, stars=640, clouds=0.1, pole=(960, -500))
    c = S.new(0.5); f = P.ridge(c, 720, 30, 51, (40, 60, 74), (18, 30, 40), freq=1 / 1400)
    P.icewall(c, P.X0, P.X1, lambda x: 700 + 24 * math.sin(x / 260.0), 800, 6)
    c = S.new(0.75); P.water(S, c, 790, P.Y1, (14, 30, 42), (4, 10, 14), depth=0.75, seed=7)
    for i, (x, w) in enumerate([(380, 150), (900, 90), (1500, 190), (1820, 80)]):
        P.floe(c, x, 860 + (i % 2) * 70, w, w * 0.3, i)
    c = S.new(0, at='subscribe to Vault of Time', fade=2.5, until=S.time('subscribe to Vault of Time') + 7, screen=True)
    P.text(c, 'VAULT OF TIME', 960, 930, 26, (170, 176, 162), 0.85, spacing=10, align='c')
    P.text(c, 'long, quiet journeys into the past', 960, 972, 24, (150, 156, 144), 0.75, italic=True, align='c')


# ---------------------------------------------------------------- chapter 1
@scene(1, None, cam='in')
def map1(S):
    P.chapter_map(S, -70, 56, 19, (-85, 60), 'Laurentide Ice Sheet', 'Chapter One', 'The World Wakes from the Ice',
                  'the northern world at the height of the last Ice Age', 'the last Ice Age and the thaw', 20000, 12900, bp=True,
                  places=[(-100, 38, 'NORTH AMERICA', 26), (-40, 40, 'Atlantic Ocean', 24), (15, 48, 'EUROPE', 26), (-42, 73, 'Greenland', 20)],
                  extra=[(18, 64, 'Scandinavian ice')])


@scene(1, 'There is only ice.', cam='out')
def only_ice(S):
    pj = P.geo_map(S, -42, 58, 19, places=[(-100, 36, 'NORTH AMERICA', 26), (-35, 38, 'Atlantic Ocean', 24), (20, 46, 'EUROPE', 24)])
    c = S.new(0.6, at=1.0, fade=6); P.blob(c, [pj(*p) for p in LAURENTIDE], (150, 176, 188), 0.55, edge=(190, 210, 218))
    c = S.new(0.6, at='Across the ocean, a second great sheet', fade=5)
    P.blob(c, [pj(*p) for p in SCAND], (150, 176, 188), 0.55, edge=(190, 210, 218)); P.blob(c, [pj(*p) for p in BRIT], (150, 176, 188), 0.5, edge=(190, 210, 218))
    c = S.new(0.6, at=3, fade=5); P.blob(c, [pj(*p) for p in [(-50, 61), (-42, 61), (-24, 70), (-20, 80), (-40, 83), (-60, 81), (-70, 77), (-54, 68)]], (150, 176, 188), 0.4)
    c = S.new(0.62, at='Mountain ranges carry their own glaciers', fade=4)
    for (lo, la) in [(10, 46.5), (-114, 44), (-121.5, 45)]:
        x, y = pj(lo, la); P.blob(c, [(x - 22, y), (x, y - 12), (x + 22, y), (x, y + 12)], (170, 196, 206), 0.6)
    P.label(S, 'the Laurentide Ice Sheet', 'which geologists call the Laurentide Ice Sheet', sub='ice over much of northern North America')
    P.label(S, 'a second sheet over Scandinavia', 'a second great sheet lies over Scandinavia', sub='and glaciers in the Alps, Rockies and Cascades', hold=9)


@scene(1, 'All of that ice is made of water', cam='right')
def low_sea(S):
    c, f = P.vista(S, 'dawn', 640, 61, (52, 56, 66), (40, 46, 44), stars=90, clouds=0.3, sun=(1560, 660), amp=30)
    riv = [(900, 690), (1000, 760), (880, 840), (1040, 930), (900, 1100)]
    P.flow(c, riv, (70, 96, 104), 26, 0.55, head=0)
    P.herd(c, 'horse', [(420, 760), (500, 790), (590, 765), (330, 800)], 44, INK, 5)
    P.herd(c, 'reindeer', [(1300, 770), (1390, 800), (1480, 772), (1560, 810)], 40, INK, 6, flip=True)
    P.crowd(c, [(1100, 850), (1130, 856), (1168, 850)], 26, INK, 'walk', 3)
    c = S.new(0.5); P.lgrad(c, 0, 640, 0, 668, [(0, (60, 80, 90)), (1, (40, 56, 64))]); c.rectangle(1300, 648, 1200, 16); c.fill()
    c = S.new(0.6, at="Sea level in those cold ages", fade=4)
    P.line(c, [(P.X0, 520), (P.X1, 520)], (120, 160, 176), 2.5, 0.5, dash=[16, 12]); P.note(c, "today's sea level", 1880, 506, 24, align='r')
    P.arrow(c, 1700, 530, 1700, 640, (120, 160, 176), 2, 0.5)
    c, _ = P.fore(S, 990, 62, (12, 16, 14), (26, 30, 22), 700, 40)
    P.label(S, 'sea level about 100 meters lower', 'something like a hundred meters lower', sub='coasts that are seabed today were open country')


@scene(1, 'It is a dry world, and a dusty one', cam='left')
def dusty(S):
    c, f = P.vista(S, 'amber', 690, 71, (70, 58, 46), (50, 42, 34), stars=0, clouds=0.35, sun=(520, 640), amp=40)
    P.grass(c, P.X0, P.X1, 770, 500, (40, 34, 24), 14, 3, yj=40)
    S.drift('sand', 0.8, 560, 900, (150, 120, 84), 0.28, v=(16, 0)); S.drift('dust', 0.9, 200, 1000, (170, 140, 100), 0.2, v=(14, -1))
    c, _ = P.fore(S, 990, 72, (16, 13, 10), (36, 30, 20), 500, 26)
    P.label(S, 'far more dust in the air', 'carried far more dust', sub='much of it blown from the deserts of Asia')
    P.label(S, 'thin in carbon dioxide', 'a world thin in carbon dioxide')


@scene(1, 'And it is a restless world', cam='in')
def restless(S):
    P.panel(S, glow=(960, 520, 900))
    c = S.new(0.6); P.axes(c, 200, 280, 1520, 480, 'today', 'Greenland temperature')
    P.note(c, '120,000 years ago', 200, 800, 20, align='l')
    r = random.Random(4); seq = [(0, 0.3)]; u = 0.02
    for i in range(25):
        seq += [(u, 0.25 + r.uniform(0, 0.1)), (u + 0.006, 0.6 + r.uniform(0, 0.2))]; u += 0.034
    seq += [(0.9, 0.28), (0.93, 0.9), (1, 0.9)]
    P.curve(S, 0.6, temp_curve(200, 300, 1520, 440, seq, 420, 1), (150, 176, 188), 2.0, 22.0, w=3, parts=26)
    P.label(S, '25 or 26 sharp swings', 'twenty-five or twenty-six sharp swings', sub='abrupt warmings, then a slide back to cold', y=180)


@scene(1, 'And yet, across that restless world', cam='right')
def giants_south(S):
    c, f = P.vista(S, 'dusk', 660, 81, (40, 44, 58), (30, 38, 40), stars=140, clouds=0.25, sun=(1700, 700), mist=(110, 104, 110))
    P.woods(c, 0, 500, f, 10, 80, 150, 'spruce', (10, 16, 16), 2)
    P.beast(c, 'mammoth', 820, f(820) + 60, 170, INK); P.beast(c, 'mammoth', 1010, f(1010) + 44, 110, INK)
    P.beast(c, 'mastodon', 1330, f(1330) + 70, 140, INK, flip=True)
    c = S.new(0.84); P.ridge(c, 900, 16, 82, (16, 20, 20), (8, 10, 10), freq=1 / 800)
    P.beast(c, 'sloth', 400, 916, 150, (6, 9, 10)); P.camel(c, 1560, 920, 110, (6, 9, 10), load=False); P.beast(c, 'horse', 1750, 926, 84, (6, 9, 10))
    c = S.new(0.84, at='There were sabertooth cats', fade=4); P.beast(c, 'sabertooth', 1060, 930, 66, (5, 7, 8)); P.beast(c, 'wolf', 1200, 940, 52, (5, 7, 8), flip=True)
    c, _ = P.fore(S, 1000, 83, (6, 9, 9), (14, 20, 16), 600, 36)
    P.label(S, 'mammoths and mastodons', 'there were mammoths and mastodons', sub='each more than four and a half tons')
    P.label(S, 'ground sloths, camels, native horses', 'There were ground sloths', sub='sabertooth cats and dire wolves')


@scene(1, 'In Europe and northern Asia', cam='left')
def steppe_people(S):
    c, f = P.vista(S, 'night', 700, 91, (26, 40, 52), (24, 34, 40), moonpos=(400, 200), r=30, stars=320, amp=24)
    r = random.Random(3)
    P.herd(c, 'reindeer', [(900 + i * 58 + r.uniform(-20, 20), 770 + r.uniform(0, 80)) for i in range(15)], 38, INK, 4)
    P.herd(c, 'horse', [(200 + i * 70, 790 + r.uniform(0, 50)) for i in range(6)], 40, INK, 5)
    c = S.new(0.86, at='And among all of these animals, there were people', fade=4)
    P.tent(c, 520, 930, 130, 80, (14, 16, 16)); P.crowd(c, [(640, 936), (680, 940), (730, 934)], 44, (5, 7, 8), seed=6)
    c2 = S.new(0.86, at='And among all of these animals, there were people', fade=4); P.fire(c2, 700, 950, 10)
    L = S.glow(700, 944, 170, (190, 110, 50), 0.86, strength=0.4, flicker=0.22)
    c, _ = P.fore(S, 1000, 92, (6, 10, 12), (14, 22, 22), 600, 26)
    P.label(S, 'small bands of hunters and gatherers', 'Small bands of hunters and gatherers', sub='in the Americas by 16,000 to 15,000 years ago', hold=10)


@scene(1, 'Then, slowly at first, the grip of the ice', cam='in')
def orbit(S):
    P.night(S, 'deep', yh=1300, stars=600, clouds=0, ymax=1300, pole=(960, 540))
    c = S.new(0.5)
    P.halo(c, 880, 540, 300, (190, 140, 70), 0.4); P.col(c, (190, 150, 90)); c.arc(880, 540, 44, 0, 6.2832); c.fill()
    for k, (rx, a) in enumerate([(640, 0.5), (700, 0.22)]):
        c.save(); c.translate(960, 540); c.scale(1, 0.42); P.col(c, (120, 140, 150), a); c.set_line_width(2.2); c.set_dash([14, 10] if k else []); c.arc(0, 0, rx, 0, 6.2832); c.stroke(); c.restore()
    c.set_dash([])
    c = S.new(0.7)
    P.col(c, (40, 70, 90)); c.arc(1560, 610, 30, 0, 6.2832); c.fill(); P.col(c, (150, 176, 188), 0.7); c.arc(1560, 588, 16, 3.5, 5.9); c.set_line_width(7); c.stroke()
    P.line(c, [(1544, 664), (1576, 556)], (150, 160, 160), 1.6, 0.7)
    S.set(xform=lambda t: (-520 * math.sin(t / 60.0), -230 * (1 - math.cos(t / 60.0)) * 0.5, 0, 0, 0))
    P.label(S, "slow changes in the Earth's orbit", 'the way the Earth circles the sun', sub='cycles of tens of thousands of years set the stage', hold=10)


@scene(1, 'For a long while the change was hesitant', cam='right')
def three_years(S):
    P.panel(S, glow=(960, 420, 900))
    c = S.new(0.6); P.icecore(c, 180, 250, 1560, 150, 60, 4)
    S.set(light=(0.1, 22))
    c = S.new(0.6); P.axes(c, 180, 520, 1560, 330, 'years', 'air temperature over Greenland')
    P.curve(S, 0.6, temp_curve(180, 540, 1560, 290, [(0, 0.18), (0.5, 0.18), (0.53, 0.82), (1, 0.84)], seed=6), (196, 150, 92), 'In the Greenland ice, this moment', 'in about three years')
    c = S.new(0.6, at='in about three years', fade=3)
    P.line(c, [(960, 240), (960, 850)], (200, 150, 90), 2, 0.5, dash=[8, 8])
    P.label(S, 'about 14,700 years ago', 'around fourteen thousand seven hundred years ago', y=180)
    P.label(S, 'cold to warm in about three years', 'in about three years', sub='more than 10 °C  (18 °F) over Greenland', y=180, hold=12)


@scene(1, 'Scientists call the warm period that followed', cam='up')
def allerod_woods(S):
    c, f = P.vista(S, 'dawn', 680, 101, (50, 60, 66), (34, 46, 40), stars=60, clouds=0.3, sun=(1300, 700), mist=(130, 130, 120))
    P.grass(c, P.X0, P.X1, 760, 500, (30, 40, 30), 14, 3, yj=40)
    for k, (at, n, seed) in enumerate([(2, 30, 1), ('In Europe, trees crept north', 60, 2), ('woodland spread across plains', 90, 3)]):
        c = S.new(0.68 + 0.04 * k, at=at, fade=8)
        P.woods(c, P.X0, P.X1, lambda x, k=k: 730 + k * 50 + 10 * math.sin(x / 200.0), n, 50 + k * 30, 110 + k * 50, ('birch', 'pine', 'birch'), (12, 20, 16), seed)
    c, _ = P.fore(S, 1000, 102, (8, 12, 10), (18, 26, 18), 700, 40)
    P.label(S, 'the Bølling–Allerød warm period', 'the Bolling-Allerod', sub='close to two thousand years of warmth')


@scene(1, 'In the Near East, in the hills and valleys', cam='left')
def natufian_first(S):
    c, f = P.vista(S, 'amber', 640, 111, (64, 56, 50), (48, 44, 34), stars=0, clouds=0.25, sun=(360, 650), amp=70)
    P.woods(c, P.X0, P.X1, f, 60, 50, 110, 'oak', (16, 20, 14), 4)
    c = S.new(0.84); g = P.ridge(c, 850, 20, 112, (30, 28, 22), (14, 14, 12), freq=1 / 900)
    for i, x in enumerate([640, 860, 1090, 1300]):
        P.roundhut(c, x, g(x) + 40 + (i % 2) * 24, 170, 96, seed=i)
    P.crowd(c, [(760, 912), (990, 930), (1200, 920)], 40, INK, seed=3); P.figure(c, 1420, 930, 40, INK, 'bend')
    P.campfire(S, c, 980, 950, 0.84, s=9, r=150)
    c, _ = P.fore(S, 1000, 113, (9, 9, 8)); P.cereal(c, P.X0, P.X1, 1010, 300, 50, 110, seed=5)
    P.label(S, 'the Natufians', 'archaeologists call the Natufians', sub='houses on stone foundations, lived in season after season')


@scene(1, 'In North America, the edges of the ice sheet drew back', cam='in')
def ice_front_lake(S):
    P.night(S, 'night', moonpos=(1500, 170), r=30, yh=600, stars=300)
    c = S.new(0.5); P.icewall(c, P.X0, P.X1, lambda x: 430 + 40 * math.sin(x / 400.0), 650, 12, jag=34, lit=0.2)
    S.set(light=(0.1, 18))
    c = S.new(0.72); P.water(S, c, 640, P.Y1, (16, 36, 48), (5, 12, 16), depth=0.72, seed=3, n=110)
    for i, (x, y, w) in enumerate([(300, 730, 200), (820, 700, 110), (1250, 780, 260), (1700, 720, 130), (600, 880, 300)]):
        P.floe(c, x, y, w, w * 0.32, i + 3)
    S.drift('mist', 0.8, 580, 760, (110, 140, 150), 0.2, v=(6, 0))
    c, _ = P.fore(S, 1010, 121, (6, 10, 12)); P.pebbles(c, P.X0, P.X1, 1000, 1150, 120, (30, 36, 38), 5)
    P.label(S, 'Lake Agassiz', 'has been given the name Lake Agassiz', sub='meltwater pooled along the retreating ice')
    P.label(S, 'south to the Gulf of Mexico', 'down the valley of the Mississippi', sub='the route the meltwater took for thousands of years')


@scene(1, 'So this is the world on the eve of our story', cam='right')
def eve(S):
    c, f = P.vista(S, 'dusk', 660, 131, (46, 46, 60), (28, 38, 36), stars=160, clouds=0.25, sun=(1500, 690))
    P.woods(c, P.X0, P.X1, f, 80, 70, 160, ('pine', 'birch'), (10, 16, 14), 6)
    c = S.new(0.8); P.water(S, c, 780, P.Y1, (30, 40, 52), (8, 12, 16), depth=0.8, seed=5, shine=(170, 130, 110))
    P.beast(c, 'reindeer', 520, 800, 70, INK)
    c, g = P.fore(S, 990, 132, (6, 9, 9), (14, 20, 16), 500, 34); P.reeds(c, 1200, 2000, 990, 90, 120, (6, 10, 9), 3)
    P.crowd(c, [(300, 990), (350, 994)], 56, (4, 6, 6), seed=4)


@scene(1, 'It was not quite over.', cam='in')
def the_relapse(S):
    P.panel(S, glow=(1000, 520, 900))
    c = S.new(0.6); P.axes(c, 220, 260, 1480, 520, 'today', 'temperature around the North Atlantic')
    P.note(c, '16,000 years ago', 220, 820, 20, align='l')
    seq = [(0, 0.15), (0.16, 0.15), (0.19, 0.72), (0.44, 0.68), (0.47, 0.22), (0.63, 0.2), (0.645, 0.86), (1, 0.9)]
    P.curve(S, 0.6, temp_curve(220, 280, 1480, 470, seq, 300, 9), (196, 150, 92), 1.5, 20, parts=24)
    c = S.new(0.6, at='Scientists call this cold interval the Younger Dryas', fade=3)
    P.col(c, (150, 176, 188), 0.12); c.rectangle(220 + 1480 * 0.45, 270, 1480 * 0.195, 500); c.fill()
    P.text(c, 'Younger Dryas', 220 + 1480 * 0.547, 250, 30, P.TEXT, 0.85, align='c', italic=True)
    P.label(S, 'about 12,900 years ago', 'Around twelve thousand nine hundred years ago', sub='the warming stopped, and reversed', x=1180, y=840)
    P.label(S, 'cold for about 1,200 years', 'something like twelve hundred years', x=1180, y=840)


@scene(1, 'There is no need to hold on to the dates', cam='left', amt=0.2)
def slow_train(S):
    P.night(S, 'violet', moonpos=(1300, 220), r=30, yh=700, stars=300)
    for k, (y, col_, d) in enumerate([(600, (36, 36, 60), 0.35), (660, (28, 30, 50), 0.5), (730, (20, 24, 40), 0.68), (820, (12, 16, 26), 0.85)]):
        c = S.new(d); P.ridge(c, y, 60 - k * 8, 140 + k, col_, P.mix(col_, (0, 0, 0), 0.4), freq=1 / (700 + k * 150))
    c, _ = P.fore(S, 990, 145, (6, 8, 12)); P.pebbles(c, P.X0, P.X1, 990, 1100, 80, (26, 30, 36), 5)
    c = S.new(1.0, at='We begin with a small flower', fade=3)
    P.dryas(c, 1320, 900, 56); P.dryas(c, 1440, 940, 40)
