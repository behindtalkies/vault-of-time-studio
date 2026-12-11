# Chapter 4: Lake Mud, Pollen and Cave Stone.  Chapter 5: The Cold Returns.
import math, random
INK = (8, 12, 16)
COOL = (150, 176, 188)
WARM = (196, 150, 92)


@scene(4, None, cam='in')
def map4(S):
    P.chapter_map(S, 7, 50.3, 95, (6.76, 50.1), 'Meerfelder Maar', 'Chapter Four', 'Lake Mud, Pollen and Cave Stone', 'the Eifel hills, western Germany',
                  'a lake that kept every year', 12900, 11700, bp=True,
                  places=[(10.5, 51.3, 'GERMANY', 28), (3.5, 47.2, 'FRANCE', 28), (4.6, 51.0, 'BELGIUM', 20), (2.5, 53.2, 'North Sea', 22), (7.3, 49.55, 'Eifel', 20)])


@scene(4, 'It is a quiet little lake.', cam='up')
def maar_section(S):
    P.night(S, 'teal', moonpos=(1500, 150), r=24, yh=420, stars=220)
    c = S.new(0.5); f = P.ridge(c, 400, 16, 401, (18, 34, 38), (12, 22, 26), freq=1 / 700); P.woods(c, P.X0, P.X1, f, 120, 30, 70, ('spruce', 'oak'), (8, 16, 16), 3)
    c = S.new(0.7); P.ground(c, 430, (30, 30, 26), (12, 12, 12))
    bowl = [(380, 432)] + [(380 + 1160 * i / 40, 432 + 520 * math.sin(math.pi * i / 40) ** 0.7) for i in range(1, 40)] + [(1540, 432)]
    P.poly(c, bowl); P.lgrad(c, 0, 430, 0, 960, [(0, (20, 50, 62)), (1, (6, 18, 28))]); c.fill()
    c.save(); P.poly(c, bowl); c.clip(); P.varves(c, 380, 800, 1160, 170, 16, seed=3); P.lgrad(c, 0, 800, 0, 960, [(0, (0, 0, 0), 0.1), (1, (0, 0, 0), 0.5)]); c.rectangle(380, 800, 1160, 170); c.fill(); c.restore()
    P.shimmer(S, 0.7, [(400, 436), (1520, 436), (1500, 480), (420, 480)], (120, 160, 168), n=40, seed=4)
    S.drift('dust', 0.72, 440, 800, (150, 170, 150), 0.14, v=(1, 7))
    c = S.new(0.72, at='The mud at the bottom of Meerfelder Maar is layered', fade=3); P.note(c, 'yearly layers of mud', 960, 1010, 26, align='c'); P.note(c, 'deep, still water', 960, 620, 24, align='c')
    P.label(S, 'a lake in an old volcanic crater', 'It is a quiet little lake', y=180, x=120)


@scene(4, 'This happens only in special lakes', cam='down')
def varve_making(S):
    c = S.new(0.25); P.sky(c, (10, 30, 38), (4, 12, 18), yh=1100)
    c = S.new(0.3); P.halo(c, 960, -200, 1100, (90, 150, 140), 0.25)
    S.set(alpha=lambda t: 0.75 + 0.25 * math.sin(t * 0.25))
    S.drift('dust', 0.6, -260, 900, (150, 180, 130), 0.3, v=(1, 9)); S.drift('dust', 0.8, -260, 900, (120, 110, 90), 0.2, v=(-1, 6))
    c = S.new(0.85); P.varves(c, P.X0, 880, P.X1 - P.X0, 500, 10, pale=(96, 96, 78), dark=(30, 30, 30), seed=6)
    P.lgrad(c, 0, 880, 0, 1350, [(0, (0, 0, 0), 0.0), (1, (0, 0, 0), 0.6)]); c.rectangle(P.X0, 880, P.X1 - P.X0, 500); c.fill()
    for (at, s, y) in [('a pale layer forms', 'spring and summer: a pale layer of algae', 300), ('a darker layer of fine debris', 'autumn and winter: a dark layer of fine debris', 380)]:
        c = S.new(0, at=at, fade=3, screen=True); P.text(c, s, 960, y, 32, P.TEXT, 0.85, italic=True, align='c')
    P.label(S, 'varves', 'Scientists call these yearly pairs of layers varves', sub='one pale and one dark layer make a year', y=820)
    P.label(S, 'about 12,000 of them, unbroken', 'a run of about twelve thousand of them', y=820)


@scene(4, 'A team of German scientists took cores', cam='in')
def one_year(S):
    c = S.new(0.5); P.scope(c, 960, 540, 530, (40, 38, 30))
    c = S.new(0.6); c.new_path(); c.arc(960, 540, 520, 0, 6.2832); c.clip()
    P.varves(c, 400, 0, 560, 1100, 26, seed=11, vertical=False)
    P.varves(c, 960, 0, 600, 1100, 15, pale=(110, 100, 76), dark=(24, 24, 24), seed=12, rough=0.3)
    P.rgrad(c, 960, 540, 300, 530, [(0, (0, 0, 0), 0), (1, (0, 0, 0), 0.7)]); c.paint()
    S.set(light=(0.07, 16))
    c = S.new(0.62, at='this change takes place from one year to the next', fade=3)
    P.line(c, [(960, 40), (960, 1040)], (200, 150, 90), 3, 0.7, dash=[10, 8])
    P.label(S, 'calm, then stormy — from one year to the next', 'this change takes place from one year to the next', sub='placed 12,679 years before the present', x=1240, y=960)


@scene(4, 'Their reading of this was that the westerly winds', cam='right')
def westerlies(S):
    pj = P.geo_map(S, -18, 56, 26, places=[(-40, 46, 'North Atlantic', 24), (18, 47, 'EUROPE', 24), (-42, 71, 'Greenland', 22)])
    c = S.new(0.7)
    for i in range(6):
        P.flow(c, [pj(-60 + j * 11, 44 + i * 3.4 + 2.5 * math.sin(j * 0.8 + i * 0.7)) for j in range(8)], COOL, 4, 0.45, head=18)
    S.set(vel=(7, 0))
    c = S.new(0.8); x, y = pj(-38.5, 72.6); P.marker(S, c, x, y, 'Greenland ice: 1 to 3 years'); x, y = pj(6.76, 50.1); P.marker(S, c, x, y, 'German lake: one year', dx=-30, dy=50)
    P.label(S, 'westerly winds strengthened and shifted', 'had abruptly strengthened and shifted', sub='two archives, more than a thousand miles apart, agree', hold=10)


@scene(4, 'Let us travel on, to the warm sea north of Venezuela', cam='in')
def cariaco(S):
    pj = P.geo_map(S, -66, 13, 70, places=[(-66, 7, 'VENEZUELA', 26), (-68, 16.5, 'Caribbean Sea', 24), (-58, 14, 'Atlantic', 20)], sea=((8, 22, 34), (10, 30, 44)))
    c = S.new(0.8); x, y = pj(-64.7, 10.6); P.marker(S, c, x, y, 'Cariaco Basin')
    P.shimmer(S, 0.5, [(P.X0, P.Y0), (P.X1, P.Y0), (P.X1, 520), (P.X0, 520)], (100, 150, 170), n=120, seed=3, amax=0.18)
    P.label(S, 'sea surface about 3 °C cooler', 'cooled by about three degrees Celsius', sub='and the northern tropics became drier')


@scene(4, 'Researchers who compared records like these', cam='out')
def together(S):
    pj = P.geo_map(S, 20, 38, 10.5, wrap=True, places=[(-100, 45, 'N. AMERICA', 20), (90, 50, 'ASIA', 22), (20, 5, 'AFRICA', 22)])
    sites = [(-38.5, 72.6, 'Greenland ice'), (6.76, 50.1, 'German lake'), (-64.7, 10.6, 'Cariaco Basin'), (119.2, 32.5, 'caves in China')]
    c = S.new(0.8)
    for (lo, la, nm) in sites:
        x, y = pj(lo, la); P.marker(S, c, x, y, nm, size=24)
    c = S.new(0.78, at='were matched in distant places', fade=5)
    for a, b in zip(sites[:-1], sites[1:]):
        P.line(c, [pj(a[0], a[1]), pj(b[0], b[1])], WARM, 2, 0.4, dash=[10, 8])
    P.line(c, [pj(sites[0][0], sites[0][1]), pj(sites[3][0], sites[3][1])], WARM, 2, 0.4, dash=[10, 8])
    P.label(S, 'matched within thirty years or less', 'thirty years or less', sub='much of the Northern Hemisphere felt it almost together')


@scene(4, 'Now we turn south', cam='left')
def antarctica(S):
    P.night(S, 'violet', yh=720, stars=620, clouds=0.1, pole=(500, 100))
    c = S.new(0.45); P.ridge(c, 640, 60, 411, (50, 56, 84), (30, 34, 54), freq=1 / 700, jag=8)
    c = S.new(0.7); P.icewall(c, P.X0, P.X1, lambda x: 690 + 30 * math.sin(x / 330.0), 840, 9, rgb=(104, 116, 150), dark=(34, 40, 66))
    S.set(light=(0.08, 14))
    c = S.new(0.82); P.water(S, c, 830, P.Y1, (16, 22, 44), (4, 6, 14), depth=0.82, seed=6, shine=(130, 140, 180))
    for i, (x, w) in enumerate([(240, 170), (1100, 240), (1640, 120)]):
        P.floe(c, x, 930 + i * 30, w, w * 0.25, 20 + i, rgb=(104, 116, 150))
    P.label(S, 'Antarctica', 'In Antarctica, too, there are deep ice cores', sub='no cold spell there at the same time')
    P.label(S, 'while Greenland froze, Antarctica warmed', 'while Greenland froze, Antarctica warmed', sub='so did the Andes and New Zealand', hold=10)


@scene(4, 'Scientists have a homely name for this', cam='in')
def seesaw(S):
    P.panel(S, glow=(960, 620, 800))
    c = S.new(0.6); P.fillp(c, [(960, 600), (880, 800), (1040, 800)], (60, 70, 76)); P.line(c, [(500, 800), (1420, 800)], (90, 100, 104), 3, 0.6)
    c = S.new(0.62)
    P.line(c, [(340, 600), (1580, 600)], (120, 132, 136), 14)
    P.col(c, COOL, 0.9); c.new_path(); c.arc(400, 540, 60, 0, 6.2832); c.fill(); P.col(c, WARM, 0.9); c.arc(1520, 540, 60, 0, 6.2832); c.fill()
    P.text(c, 'N', 400, 556, 44, (10, 20, 26), 1, align='c', bold=True); P.text(c, 'S', 1520, 556, 44, (30, 20, 10), 1, align='c', bold=True)
    S.set(xform=lambda t: (0, 0, -9 * E.smooth((t - 3) / 9.0) + 18 * E.smooth((t - 17) / 9.0) - 18 * E.smooth((t - 31) / 9.0), 960, 600))
    c = S.new(0.6); P.note(c, 'north', 400, 880, 28, align='c'); P.note(c, 'south', 1520, 880, 28, align='c')
    P.label(S, 'the bipolar seesaw', 'They call it the bipolar seesaw', sub='when the north cools, the south warms', y=220, x=700)


@scene(4, 'This seesaw is an important clue', cam='up')
def heat_moved(S):
    pj = P.geo_map(S, -30, 12, 9.5, places=[(-70, 45, 'N. AMERICA', 20), (-58, -12, 'S. AMERICA', 20), (18, 10, 'AFRICA', 22), (10, 52, 'EUROPE', 18)])
    c = S.new(0.7, at='Instead, heat seems to have been moved', fade=4)
    P.flow(c, [pj(-10, -40), pj(-28, -10), pj(-45, 20), pj(-35, 45), pj(-15, 62)], WARM, 9, 0.55, head=30)
    c = S.new(0.7, at='the answer they come to is the ocean', fade=4); P.note(c, 'heat carried north by the ocean', *pj(-24, 28), size=28)
    S.glow(*pj(-30, 62), 260, (60, 110, 150), 0.7, strength=0.3, flicker=0.2, rate=0.3); S.glow(*pj(-20, -45), 260, (150, 100, 50), 0.7, strength=0.22, flicker=0.2, rate=0.3)
    P.label(S, 'not a dimmed sun, not a veil of dust', 'both hemispheres should have cooled together', sub='the two halves of the world moved in opposite directions')


@scene(4, 'Because of the seesaw, the Younger Dryas was not a deep freeze', cam='right')
def net_cooling(S):
    P.night(S, 'deep', yh=1300, stars=500, clouds=0, ymax=1300, pole=(960, 540))
    c = S.new(0.6); c.new_path()
    P.rgrad(c, 860, 440, 40, 420, [(0, (40, 70, 84)), (1, (10, 20, 30))]); c.arc(960, 540, 360, 0, 6.2832); c.fill()
    c.save(); c.arc(960, 540, 360, 0, 6.2832); c.clip()
    P.halo(c, 900, 300, 300, (130, 170, 200), 0.6); P.halo(c, 980, 840, 240, (170, 120, 70), 0.3)
    for i in range(5):
        c.save(); c.translate(960, 540); c.scale(1, 0.2 + i * 0.2); P.col(c, (120, 150, 160), 0.14); c.set_line_width(1.5); c.arc(0, 0, 360, 0, 6.2832); c.stroke(); c.restore()
    c.restore()
    S.set(alpha=lambda t: 0.9 + 0.1 * math.sin(t * 0.4))
    c = S.new(0.6); P.note(c, 'strongest around the North Atlantic', 1360, 320, 26); P.note(c, 'slight warming in the far south', 1300, 860, 26)
    P.label(S, 'net global cooling: about 0.6 °C', 'only about six tenths of one degree Celsius', sub='a sharp, far-reaching disturbance — not a full Ice Age everywhere', x=110, y=960)


@scene(4, 'So now the evidence is laid out side by side', cam='left')
def side_by_side(S):
    P.panel(S, glow=(960, 520, 1000))
    items = [('Leaves in Scandinavian clay', 'clay'), ('Pollen in lake mud', 'pollen'), ('Layers of ice in Greenland', 'ice'), ('Layers of mud in a German crater lake', 'varve'), ('Ice in Antarctica', 'ant')]
    for i, (at, kind) in enumerate(items):
        x = 130 + i * 345; c = S.new(0.6, at=at, fade=2.5)
        if kind == 'clay':
            P.strata(c, x, 300, 280, 420, [(1, (70, 60, 42)), (1, (40, 54, 44)), (1, (70, 60, 42)), (1, (40, 54, 44))], 3); P.dryas(c, x + 140, 460, 34, leaves=False)
        elif kind == 'pollen':
            P.col(c, (26, 30, 26)); c.rectangle(x, 300, 280, 420); c.fill()
            for k, (kd, px, py) in enumerate([('pine', 90, 400), ('birch', 200, 470), ('herb', 100, 590), ('grass', 200, 650)]):
                P.pollen(c, kd, x + px, py, 40)
        elif kind in ('ice', 'ant'):
            P.varves(c, x, 300, 280, 420, 18 if kind == 'ice' else 30, pale=(96, 122, 136) if kind == 'ice' else (104, 112, 144), dark=(58, 82, 98) if kind == 'ice' else (60, 66, 96), seed=i)
        else:
            P.varves(c, x, 300, 280, 420, 20, seed=i)
        P.lgrad(c, x, 0, x + 280, 0, [(0, (200, 210, 210), 0.1), (0.5, (0, 0, 0), 0), (1, (0, 0, 0), 0.45)]); c.rectangle(x, 300, 280, 420); c.fill()
        P.note(c, ['Scandinavian clay', 'pollen', 'Greenland ice', 'lake varves', 'Antarctic ice'][i], x + 140, 770, 24, align='c')
    P.label(S, 'real — fast to begin — over a thousand years — very fast to end', 'The Younger Dryas was real', y=920, x=330, size=30, hold=12)


@scene(4, 'On these points there is no real dispute', cam='in')
def question_why(S):
    c, f = P.vista(S, 'night', 700, 421, (26, 40, 54), (30, 44, 56), moonpos=(960, 230), r=40, stars=420, mist=(96, 120, 136))
    P.woods(c, P.X0, P.X1, f, 12, 40, 90, 'bare', (8, 12, 14), 3)
    c, _ = P.fore(S, 1000, 422, (14, 22, 28))
    P.snowfall(S, 0.16)


# ---------------------------------------------------------------- chapter 5
@scene(5, None, cam='in')
def map5(S):
    P.chapter_map(S, -25, 57, 21, (-38.5, 72.6), 'Greenland', 'Chapter Five', 'The Cold Returns', 'the lands around the North Atlantic',
                  'the Younger Dryas', 12900, 11700, bp=True,
                  places=[(-95, 42, 'NORTH AMERICA', 24), (22, 50, 'EUROPE', 24), (-38, 45, 'North Atlantic', 24), (5, 25, 'North Africa', 20)])


@scene(5, 'It is important to begin with a correction', cam='out')
def uneven(S):
    pj = P.geo_map(S, -25, 50, 15, places=[(-95, 42, 'NORTH AMERICA', 22), (25, 52, 'EUROPE', 22), (-38, 38, 'Atlantic Ocean', 22)])
    for (lo, la, r, st) in [(-38, 70, 420, 0.42), (-30, 55, 520, 0.3), (5, 55, 360, 0.26), (-70, 46, 300, 0.24)]:
        S.glow(*pj(lo, la), r, (70, 130, 180), 0.7, strength=st, flicker=0.12, rate=0.3)
    P.label(S, 'strongest around the North Atlantic', 'It was strongest around the North Atlantic Ocean', sub='Greenland, Europe, eastern North America')


@scene(5, 'And it was, above all, a change in the winters', cam='right')
def winters(S):
    P.night(S, 'deep', moonpos=(1300, 200), r=30, yh=640, stars=520, clouds=0.12)
    c = S.new(0.5); P.ridge(c, 610, 40, 501, (34, 50, 64), (18, 30, 40), freq=1 / 700, jag=6)
    c = S.new(0.75); P.ground(c, 650, (24, 40, 52), (6, 12, 18))
    r = random.Random(5)
    for i in range(70):                                              # sea ice plates to the horizon
        y = 660 + (i / 70.0) ** 1.6 * 520; k = (y - 650) / 500; x = r.uniform(P.X0, P.X1); w = r.uniform(120, 320) * (0.3 + k)
        P.blob(c, [(x - w / 2, y), (x - w * 0.2, y - w * 0.07), (x + w * 0.3, y - w * 0.06), (x + w / 2, y + w * 0.01), (x + w * 0.1, y + w * 0.08), (x - w * 0.3, y + w * 0.07)],
               P.mix((70, 96, 110), (110, 136, 150), r.uniform(0, 1)), 0.75)
    S.set(light=(0.1, 16))
    P.snowfall(S, 0.16, v=(12, 10))
    P.label(S, 'above all, colder winters', 'Northern winters became much colder', sub='springs cooled less; summers changed little')
    P.label(S, 'sea ice spreading over the northern ocean', 'with sea ice spreading widely', hold=7)


@scene(5, 'We begin in Greenland, at the center of the cold', cam='in')
def greenland_dust(S):
    P.night(S, 'amber', yh=700, stars=0, clouds=0.4, sun=(960, 600))
    c = S.new(0.5); P.ridge(c, 680, 12, 511, (70, 76, 80), (40, 48, 56), freq=1 / 1900)
    c = S.new(0.8); P.ridge(c, 800, 14, 512, (56, 66, 72), (20, 28, 34), freq=1 / 1000)
    S.drift('sand', 0.7, 300, 900, (150, 130, 100), 0.3, v=(20, 0)); S.drift('dust', 0.95, 100, 1000, (170, 150, 120), 0.25, v=(16, 2))
    c, _ = P.fore(S, 1020, 513, (20, 26, 30))
    P.label(S, 'Greenland: as much as 15 °C colder', 'as much as fifteen degrees Celsius colder', sub='meager snow, air full of dust')


@scene(5, 'Next, the North Atlantic itself', cam='left')
def cold_sea(S):
    P.night(S, 'teal', yh=600, stars=200, clouds=0.35)
    c = S.new(0.6); P.water(S, c, 580, P.Y1, (16, 40, 50), (4, 12, 16), depth=0.6, seed=8, n=140)
    c = S.new(0.75)
    for i, (x, y, w) in enumerate([(200, 700, 300), (760, 660, 160), (1250, 720, 380), (1750, 680, 200), (480, 880, 460), (1500, 940, 520)]):
        P.floe(c, x, y, w, w * 0.4, 30 + i)
    S.set(xform=lambda t: (0, 3 * math.sin(t * 0.5), 0, 0, 0))
    S.drift('mist', 0.85, 540, 760, (100, 136, 146), 0.24, v=(8, 0))
    P.label(S, 'sea surface 5 to 10 °C cooler', 'between five and ten degrees Celsius', sub='off eastern Canada — a very large change for an ocean')


@scene(5, 'Now Europe.', cam='right')
def europe_tundra(S):
    c, f = P.vista(S, 'night', 660, 521, (28, 42, 54), (28, 40, 44), moonpos=(500, 180), r=26, crescent=0.25, stars=300, mist=(90, 116, 126))
    P.woods(c, P.X0, P.X1, f, 26, 50, 130, 'bare', (9, 13, 14), 2); P.woods(c, P.X0, P.X1, f, 40, 14, 30, 'shrub', (12, 18, 18), 3, dy=14)
    c = S.new(0.86); g = P.ridge(c, 880, 16, 522, (20, 30, 32), (10, 14, 16), freq=1 / 700)
    P.grass(c, P.X0, P.X1, 890, 700, (26, 38, 36), 20, 4, yj=30)
    for (x, s) in [(400, 20), (760, 26), (1180, 22), (1500, 28)]:
        P.dryas(c, x, g(x) + 30, s)
    P.herd(c, 'reindeer', [(1000, 900), (1100, 912), (900, 916)], 60, INK, 3)
    c, _ = P.fore(S, 1010, 523, (8, 12, 14))
    P.label(S, 'Europe: 2 to 6 °C cooler', 'two to six degrees Celsius', sub='forest gave way to open tundra again')


@scene(5, 'The ice itself responded', cam='up')
def glaciers_advance(S):
    P.night(S, 'night', moonpos=(1560, 160), r=24, yh=560, stars=360)
    c = S.new(0.42); P.ridge(c, 420, 200, 531, (40, 56, 72), (22, 32, 44), freq=1 / 420, jag=26)
    c = S.new(0.6); P.ridge(c, 560, 150, 532, (24, 34, 44), (12, 18, 24), freq=1 / 500, jag=18)
    c = S.new(0.66)                                                    # glacier tongue coming down the valley
    tongue = [(930, 470), (1010, 470), (1070, 640), (1200, 820), (1330, 1010), (1260, 1120), (760, 1120), (640, 1010), (800, 820), (900, 640)]
    P.blob(c, tongue, (96, 122, 138), 0.95, edge=(150, 180, 192))
    for i in range(9):
        u = (i + 0.5) / 9
        P.flow(c, [(935 + 70 * u, 480), (910 + 150 * u, 650), (820 + 370 * u, 830), (680 + 620 * u, 1040)], (50, 72, 88), 2.2, 0.35, head=0)
    S.set(light=(0.1, 14))
    c = S.new(0.7)                                                     # valley walls closing in on the ice from both sides
    for sgn, pts in ((-1, [(P.X0, 330), (300, 420), (700, 400), (905, 470), (820, 700), (700, 900), (560, 1130), (P.X0, 1350)]),
                     (1, [(P.X1, 300), (1700, 430), (1300, 410), (1040, 470), (1130, 700), (1290, 900), (1420, 1130), (P.X1, 1350)])):
        P.cliff(c, pts, (22, 30, 38), 540 + sgn, strata=14, lit=0.12)
    c, _ = P.fore(S, 1060, 533, (8, 12, 16)); P.woods(c, P.X0, 500, 1060, 9, 160, 300, 'spruce', (5, 8, 10), 4)
    P.label(S, 'ice advanced again', 'advanced again', sub='the Scandinavian ice sheet, and glaciers in the Alps', x=1200)
    P.label(S, 'western Norway: sea about 10 m higher on the shore', 'by about ten meters', sub='the returning weight of ice pressed the land down', x=1050, hold=7)


@scene(5, 'And the land was drier.', cam='left')
def drier(S):
    c, f = P.vista(S, 'amber', 660, 541, (64, 54, 46), (44, 38, 30), stars=0, clouds=0.2, sun=(1500, 640), amp=90, jag=6)
    P.grass(c, P.X0, P.X1, 760, 300, (36, 30, 22), 12, 3, yj=40)
    S.drift('dust', 0.9, 300, 1000, (170, 140, 100), 0.22, v=(15, -2))
    c, _ = P.fore(S, 1000, 542, (14, 12, 9)); P.pebbles(c, P.X0, P.X1, 1000, 1120, 120, (36, 32, 26), 5)
    P.label(S, 'drier: Scotland, Anatolia, North Africa', 'Scotland became more arid', sub='more dust lifted into the air')


@scene(5, 'Cross the Atlantic now, to North America', cam='in')
def patchwork(S):
    pj = P.geo_map(S, -95, 42, 27, places=[(-60, 30, 'Atlantic Ocean', 20), (-132, 32, 'Pacific Ocean', 20)])
    c = S.new(0.6); P.blob(c, [pj(*p) for p in [(-128, 54), (-112, 51), (-98, 51.5), (-90, 49.5), (-80, 48), (-70, 48.5), (-60, 52), (-55, 62), (-140, 64)]], (150, 176, 188), 0.4)
    marks = [(-71.5, 43, 'New England: tundra', 'New England became tundra', COOL, 'r'), (-69, 45.5, 'Maine: summers up to 7.5 °C cooler', 'In Maine, unusually', COOL, 'r'),
             (-80, 38.5, 'Appalachians: spruce and tamarack', 'In the central Appalachian Mountains', COOL, 'r'), (-109, 46.5, 'Rockies and Cascades: glaciers grew', 'glaciers grew in the Rocky Mountains', COOL, 'l'),
             (-121, 42.5, 'Pacific Northwest: 2 to 3 °C cooler', 'In the Pacific Northwest', COOL, 'l'), (-93, 39.5, 'Midwest: drier', 'The American Midwest became drier', (176, 160, 120), 'l'),
             (-84, 32.5, 'Southeast: warmer and wetter', 'warmer and wetter during the Younger Dryas', WARM, 'r')]
    for (lo, la, nm, at, rgb, al) in marks:
        c = S.new(0.8, at=at, fade=3); x, y = pj(lo, la)
        P.col(c, rgb, 0.9); c.new_path(); c.arc(x, y, 7, 0, 6.2832); c.fill()
        P.text(c, nm, x + (20 if al == 'l' else -20), y + 8, 24, rgb, 0.9, italic=True, align=al)
    P.label(S, 'a patchwork', 'Here the picture is a patchwork', x=130, y=1000)


@scene(5, 'But in the southeast of what is now the United States', cam='right')
def southeast(S):
    c, f = P.vista(S, 'amber', 640, 551, (60, 56, 44), (34, 40, 28), stars=0, clouds=0.3, sun=(420, 640), mist=(150, 140, 100))
    P.woods(c, P.X0, P.X1, f, 70, 90, 190, 'oak', (14, 20, 12), 3)
    c = S.new(0.84); P.water(S, c, 800, P.Y1, (36, 42, 30), (10, 12, 8), depth=0.84, seed=4, shine=(170, 160, 110))
    P.woods(c, P.X0, P.X1, 830, 9, 260, 420, 'oak', (8, 11, 7), 6); P.reeds(c, P.X0, P.X1, 860, 160, 80, (10, 14, 8), 2)
    c, _ = P.fore(S, 1030, 552, (6, 8, 5)); P.reeds(c, P.X0, P.X1, 1030, 200, 140, (6, 9, 5), 7)
    S.drift('dust', 1.0, 300, 900, (200, 190, 120), 0.12, v=(2, -3))
    P.label(S, 'some places lose, and some places gain', 'Some places lose, and some places gain', hold=6)


@scene(5, 'As for how quickly all this came on', cam='in')
def how_quickly(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.line(c, [(360, 820), (1700, 820)], (130, 142, 136), 1.6, 0.7)
    for i, s in enumerate(['start', '50 years', '100 years', '150 years', '200 years']):
        x = 360 + i * 335; P.line(c, [(x, 810), (x, 830)], (130, 142, 136), 1.4, 0.7); P.note(c, s, x, 866, 22, align='c')
    rows = [('the winds', 0.02, 'The winds, it seems, changed first', COOL, 'a year or a few years'), ('air over Greenland', 0.9, 'The cooling of the air over Greenland followed', WARM, 'decades — about two centuries to its full depth'),
            ('the forests', 1.0, 'The retreat of forests', (120, 150, 96), 'generations, as trees died and failed to reseed')]
    for i, (nm, frac, at, rgb, sub) in enumerate(rows):
        y = 300 + i * 160; c = S.new(0.6, at=at, fade=3)
        P.text(c, nm, 330, y + 10, 30, P.TEXT, 0.85, italic=True, align='r')
        P.line(c, [(360, y), (360 + 1340 * frac, y)], rgb, 22, 0.75); P.note(c, sub, 380, y + 52, 23)


@scene(5, 'For a person on the ground, then', cam='left')
def grandmother(S):
    c = S.new(0.25); P.sky(c, (10, 8, 8), (24, 16, 12), yh=1300)
    c = S.new(0.5)                                                    # inside a skin tent: poles and hide
    for i in range(9):
        P.line(c, [(960 + (i - 4) * 330, 1200), (960 + (i - 4) * 40, -200)], (30, 21, 15), 14, 0.55)
    P.fillp(c, [(800, 1100), (960, 200), (1120, 1100)], (8, 12, 20)); P.speckle(c, 860, 300, 1060, 1000, 60, (170, 180, 190), 0.5, 2, 4)
    c = S.new(0.8); P.ground(c, 900, (20, 14, 10), (8, 6, 5))
    P.figure(c, 640, 930, 230, (5, 5, 6), 'bend'); P.crowd(c, [(1180, 940), (1290, 946), (1390, 940)], 130, (5, 5, 6), seed=2)
    P.campfire(S, c, 930, 960, 0.8, s=26, r=520, strength=0.5)
    S.drift('dust', 1.0, 200, 900, (200, 140, 80), 0.12, v=(1, -8))
    P.imagined(S)
    P.label(S, 'a matter of a lifetime', 'It was more likely a matter of a lifetime', sub='each generation with worse winters to describe')


@scene(5, 'It lasted a very long time by human standards', cam='right')
def fifty_generations(S):
    c, f = P.vista(S, 'night', 720, 561, (26, 40, 54), (28, 42, 52), moonpos=(1600, 170), r=24, stars=420, mist=(90, 112, 126))
    for k in range(5):
        c = S.new(0.86, at=S.time('that is something like fifty generations') - 6 + k * 3, fade=3)
        for i in range(10):
            n = k * 10 + i; P.figure(c, 130 + n * 34, 900 + 8 * math.sin(n * 0.7), 40 + (n * 7) % 9, INK, 'walk' if n % 3 else 'stand')
    c, _ = P.fore(S, 1010, 562, (12, 20, 26))
    P.snowfall(S, 0.14)
    P.label(S, 'about 1,200 years — some fifty generations', 'that is something like fifty generations', sub='for all of them, it was simply the world', y=220)
