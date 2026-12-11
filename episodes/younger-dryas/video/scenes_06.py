# Chapter 6: The Great Lake and the Atlantic Current.
import math, random
INK = (8, 12, 16)
COOL = (130, 166, 190)
WARM = (196, 150, 92)
ICE_LATE = [(-128, 54), (-116, 52.5), (-106, 54), (-100, 54.5), (-93, 53.5), (-88, 51.5), (-82, 49), (-74, 48.5), (-66, 50), (-60, 53), (-57, 60), (-64, 66), (-76, 72), (-95, 76), (-118, 73), (-134, 66), (-136, 59)]
AGASSIZ = [(-104, 52), (-99, 49), (-96, 47), (-93, 48.5), (-91, 50.5), (-95, 52), (-100, 53)]


def namerica(S, k=27, lon0=-92, lat0=47, **kw):
    pj = P.geo_map(S, lon0, lat0, k, **kw)
    c = S.new(0.6); P.blob(c, [pj(*p) for p in ICE_LATE], (150, 176, 188), 0.5, edge=(190, 210, 218))
    P.blob(c, [pj(*p) for p in AGASSIZ], (60, 110, 140), 0.95, edge=(120, 170, 190))
    return pj


def section(S, lid=False):
    """Atlantic cut from the tropics (left) to the far north (right)."""
    c = S.new(0.3); P.sky(c, (10, 16, 28), (26, 36, 48), yh=330)
    c = S.new(0.5)
    P.lgrad(c, 0, 330, 0, 1000, [(0, (20, 56, 72)), (1, (4, 14, 26))]); c.rectangle(P.X0, 330, P.X1 - P.X0, 720); c.fill()
    P.lgrad(c, 200, 0, 1700, 0, [(0, (150, 90, 40), 0.22), (0.7, (150, 90, 40), 0.0)]); c.rectangle(P.X0, 330, P.X1 - P.X0, 170); c.fill()
    c.move_to(P.X0, 1000)
    for x in range(P.X0, P.X1 + 40, 40):
        c.line_to(x, 990 + 26 * math.sin(x / 210.0) + 14 * math.sin(x / 77.0))
    c.line_to(P.X1, P.Y1); c.line_to(P.X0, P.Y1); c.close_path(); P.col(c, (14, 16, 18)); c.fill()
    P.shimmer(S, 0.5, [(P.X0, 332), (P.X1, 332), (P.X1, 360), (P.X0, 360)], (120, 160, 170), n=60, seed=3, amax=0.35)
    c = S.new(0.5); P.note(c, 'tropics', 200, 300, 26, align='c'); P.note(c, 'far north', 1720, 300, 26, align='c')
    S.drift('dust', 0.55, 380, 980, (120, 150, 160), 0.12, v=(4, 1))


@scene(6, None, cam='in')
def map6(S):
    P.chapter_map(S, -45, 44, 13, (-97, 50.5), 'Lake Agassiz', 'Chapter Six', 'The Great Lake and the Atlantic Current', 'North America and the Atlantic Ocean',
                  'the leading explanation', 12900, 11700, bp=True, extra=[(-20, 66, 'where the water sinks')],
                  places=[(-100, 38, 'NORTH AMERICA', 22), (-40, 30, 'Atlantic Ocean', 24), (15, 20, 'AFRICA', 22), (15, 50, 'EUROPE', 20)])


@scene(6, 'The Atlantic is not a still body of water', cam='up')
def conveyor_map(S):
    pj = P.geo_map(S, -35, 38, 12.5, places=[(-95, 42, 'N. AMERICA', 20), (-58, -8, 'S. AMERICA', 20), (18, 12, 'AFRICA', 22), (12, 50, 'EUROPE', 18), (-40, 72, 'Greenland', 16)])
    c = S.new(0.7, at='Warm, salty water from the tropics flows northward', fade=5)
    P.flow(c, [pj(-30, -5), pj(-55, 14), pj(-78, 27), pj(-62, 40), pj(-35, 50), pj(-12, 62)], WARM, 9, 0.6, head=30)
    c = S.new(0.7, at='So it sinks', fade=4)
    x, y = pj(-10, 66); P.col(c, COOL, 0.8); c.new_path(); c.set_line_width(4); c.arc(x, y, 26, 0, 6.2832); c.stroke(); c.arc(x, y, 8, 0, 6.2832); c.fill(); P.note(c, 'cold, salty, dense: it sinks', x + 44, y + 8, 24)
    c = S.new(0.68, at='flows slowly back toward the south', fade=5)
    P.flow(c, [pj(-18, 60), pj(-42, 44), pj(-60, 30), pj(-48, 10), pj(-28, -12)], COOL, 6, 0.5, head=26)
    P.label(S, 'warm, salty water flows north near the surface', 'Warm, salty water from the tropics flows northward', sub='giving up its heat to the air along the way')
    P.label(S, 'cold water returns south along the bottom', 'flows slowly back toward the south')


@scene(6, 'Scientists call this the Atlantic meridional overturning circulation', cam='right')
def conveyor_section(S):
    section(S)
    c = S.new(0.6); P.flow(c, [(260, 420), (800, 410), (1400, 420)], WARM, 12, 0.6, head=36)
    c = S.new(0.6); P.flow(c, [(1640, 440), (1690, 640), (1640, 840)], COOL, 12, 0.6, head=36)
    c = S.new(0.6); P.flow(c, [(1520, 900), (900, 910), (300, 900)], COOL, 12, 0.5, head=36)
    c = S.new(0.6, at=3, fade=3); P.note(c, 'warm water north along the top', 820, 470, 26, align='c'); P.note(c, 'cold water south along the bottom', 900, 860, 26, align='c'); P.note(c, 'sinking', 1560, 650, 26, align='r')
    P.label(S, 'the Atlantic overturning circulation', 'the Atlantic meridional overturning circulation', sub='sometimes described as a conveyor belt', y=180)


@scene(6, 'Now notice what the sinking depends on', cam='left')
def fresh_lid(S):
    section(S)
    c = S.new(0.6, until='the conveyor slows', fade=6); P.flow(c, [(260, 420), (800, 410), (1400, 420)], WARM, 12, 0.6, head=36)
    P.flow(c, [(1640, 440), (1690, 640), (1640, 840)], COOL, 12, 0.6, head=36); P.flow(c, [(1520, 900), (900, 910), (300, 900)], COOL, 12, 0.5, head=36)
    c = S.new(0.6, at='the conveyor slows', fade=6); P.flow(c, [(260, 420), (600, 414), (900, 420)], WARM, 6, 0.35, head=22)
    c = S.new(0.62, at='If you were to pour a great deal of fresh water', fade=6)
    P.lgrad(c, 1100, 0, 2000, 0, [(0, (150, 200, 220), 0.0), (0.4, (150, 200, 220), 0.4), (1, (150, 200, 220), 0.45)]); c.rectangle(1100, 332, 1300, 60); c.fill()
    P.note(c, 'a lid of fresh, lighter water', 1560, 440, 26, align='c')
    c = S.new(0.62, at='it might freeze over rather than sink', fade=5)
    for i in range(8):
        P.floe(c, 1260 + i * 150, 336, 120, 22, i)
    P.label(S, 'the sinking depends on salt', 'that depends on its salt', sub='fresh water is lighter than salt water', y=180)
    P.label(S, 'the conveyor slows', 'the conveyor slows', sub='less warm water is drawn north', y=180)


@scene(6, 'This is the heart of the explanation', cam='in')
def heart(S):
    P.night(S, 'deep', moonpos=(420, 190), r=26, yh=600, stars=380, clouds=0.25)
    for k, (y, rgb, d, v) in enumerate([(610, (18, 40, 52), 0.5, 5), (700, (14, 32, 44), 0.7, -8), (820, (10, 24, 34), 0.85, 11), (960, (6, 14, 20), 1.0, -14)]):
        c = S.new(d); P.ridge(c, y, 22 + k * 8, 601 + k, rgb, P.mix(rgb, (0, 0, 0), 0.5), freq=1 / (240 + k * 60))
        S.set(xform=lambda t, v=v, k=k: (v * math.sin(t * 0.25 + k), 5 * math.sin(t * 0.6 + k * 1.3), 0, 0, 0), light=(0.07, 14 + k * 3))
    P.snowfall(S, 0.12, v=(14, 10))
    P.label(S, 'linked to a weakening of the Atlantic circulation', 'linked to a weakening of this Atlantic circulation', sub='widely agreed — the question is what weakened it', hold=10)


@scene(6, 'So let us go to that ice.', cam='right')
def ice_dam(S):
    P.night(S, 'night', moonpos=(520, 160), r=24, yh=520, stars=300)
    c = S.new(0.6)                                                # cross-section: land slopes down toward the ice (north, right)
    P.fillp(c, [(P.X0, 620), (700, 700), (1500, 900), (P.X1, 930), (P.X1, P.Y1), (P.X0, P.Y1)], (26, 28, 26))
    P.fillp(c, [(690, 700), (1250, 700), (1500, 900)], (30, 70, 96))
    P.icewall(c, 1250, P.X1, lambda x: 330 - 0.05 * (x - 1250), 930, 5, jag=20, lit=0.15)
    P.shimmer(S, 0.6, [(700, 702), (1250, 702), (1250, 730), (760, 730)], (130, 170, 184), n=40, seed=2)
    c = S.new(0.62, at='So the water pooled along the ice front', fade=4); P.note(c, 'meltwater lake', 980, 760, 26, align='c'); P.note(c, 'ice sheet', 1700, 620, 28, align='c'); P.note(c, 'land sloping down toward the ice', 420, 760, 24, align='c')
    P.arrow(c, 1150, 480, 1150, 680, COOL, 3, 0.6)
    P.snowfall(S, 0.12)
    P.label(S, 'the ice itself stood in the way like a dam', 'the ice itself stood in the way like a dam', y=190)


@scene(6, 'This lake has been named Lake Agassiz', cam='in')
def agassiz_map(S):
    pj = namerica(S, 46, -96, 51, places=[(-98, 55.5, 'Manitoba', 20), (-86, 51.5, 'Ontario', 20), (-106, 51.2, 'Saskatchewan', 18), (-94.5, 45.8, 'Minnesota', 18), (-100.5, 46.6, 'North Dakota', 18)])
    c = S.new(0.7); x, y = pj(-97, 50.3); P.text(c, 'Lake Agassiz', x, y, 30, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.7); P.note(c, 'ice sheet', *pj(-92, 57), size=28)
    P.shimmer(S, 0.6, [pj(*p) for p in AGASSIZ], (140, 190, 210), n=40, seed=5, amax=0.35)
    P.label(S, 'up to 440,000 square kilometers', 'four hundred and forty thousand square kilometers', sub='about 170,000 square miles — about the area of the Black Sea')


@scene(6, 'A lake held back by ice is not a stable thing', cam='down')
def south_route(S):
    pj = namerica(S, 24, -92, 42, places=[(-90, 26, 'Gulf of Mexico', 20), (-60, 36, 'Atlantic Ocean', 20)])
    c = S.new(0.7, at=3, fade=5, until='this flow stopped abruptly')
    P.flow(c, [pj(-96.5, 47), pj(-93, 43), pj(-90.5, 38), pj(-90.5, 33), pj(-89.5, 29)], (90, 160, 200), 8, 0.7, head=28)
    c = S.new(0.8, at='In nineteen seventy five', fade=3); x, y = pj(-91, 27); P.marker(S, c, x, y, 'sea-floor cores, 1975', glow=False, dx=-20, dy=44)
    P.label(S, 'south, down the Mississippi to the Gulf', 'down the Mississippi valley to the Gulf of Mexico')
    P.label(S, 'the flow stopped about 13,000 years ago', 'at around thirteen thousand years ago', sub='abruptly')


@scene(6, 'In nineteen eighty two, a scientist named Claes Rooth', cam='right')
def east_route(S):
    pj = namerica(S, 22, -72, 48, places=[(-45, 42, 'North Atlantic', 22), (-40, 72, 'Greenland', 18)])
    c = S.new(0.7, at='suddenly rerouted eastward', fade=6)
    P.flow(c, [pj(-93, 49), pj(-86, 46), pj(-79, 44), pj(-72, 46), pj(-64, 49), pj(-55, 48), pj(-45, 52)], (90, 160, 200), 8, 0.7, head=28)
    S.glow(*pj(-38, 56), 300, (90, 150, 190), 0.7, strength=0.25, flicker=0.2, rate=0.3)
    c = S.new(0.7, at='a lid of fresh water', fade=4); P.note(c, 'a lid of fresh water over the sinking region', *pj(-40, 58), size=24)
    P.label(S, 'a new, lower outlet to the east', 'a new, lower outlet to the east', sub='proposed in 1982, developed by Wallace Broecker and colleagues')
    P.label(S, 'through the Great Lakes and the Saint Lawrence', 'down the valley of the Saint Lawrence River')


@scene(6, 'It is an elegant idea', cam='left')
def missing_signal(S):
    P.night(S, 'dusk', yh=520, stars=120, clouds=0.3)
    c = S.new(0.6); P.water(S, c, 500, 760, (30, 44, 60), (10, 24, 36), depth=0.6, seed=3, shine=(170, 140, 130))
    P.lgrad(c, 0, 760, 0, 1250, [(0, (10, 24, 36)), (1, (3, 8, 14))]); c.rectangle(P.X0, 760, P.X1 - P.X0, 600); c.fill()
    c = S.new(0.7)                                                  # research ship and its coring line
    P.fillp(c, [(760, 470), (1160, 470), (1120, 520), (800, 520)], INK); P.fillp(c, [(900, 400), (1040, 400), (1040, 470), (900, 470)], INK); P.line(c, [(960, 400), (960, 300)], INK, 5)
    P.line(c, [(1100, 470), (1100, 1040)], (120, 130, 130), 1.6, 0.6); P.col(c, (90, 96, 96)); c.rectangle(1092, 960, 16, 90); c.fill()
    S.set(xform=lambda t: (0, 2.5 * math.sin(t * 0.7), 0, 0, 0))
    c = S.new(0.75); P.ground(c, 1040, (26, 24, 20), (10, 10, 9)); P.varves(c, P.X0, 1050, P.X1 - P.X0, 300, 9, pale=(50, 46, 38), dark=(30, 28, 24), seed=4)
    S.drift('dust', 0.8, 760, 1040, (120, 150, 160), 0.12, v=(3, 2))
    P.label(S, 'the expected signal was missing', 'the expected signal of fresh water at the right time was missing', sub='in good cores from the open western North Atlantic', y=190)


@scene(6, 'Then attention turned to another possible route', cam='up')
def northwest_route(S):
    pj = P.geo_map(S, -95, 64, 21, places=[(-100, 44, 'NORTH AMERICA', 22), (-150, 76, 'Arctic Ocean', 22), (-40, 73, 'Greenland', 18), (-20, 58, 'North Atlantic', 20)])
    c = S.new(0.6); P.blob(c, [pj(*p) for p in ICE_LATE[:12] + [(-88, 72), (-104, 66), (-116, 62), (-122, 58)]], (150, 176, 188), 0.5, edge=(190, 210, 218))
    P.blob(c, [pj(*p) for p in AGASSIZ], (60, 110, 140), 0.95, edge=(120, 170, 190))
    c = S.new(0.7, at='Down the valley of the Mackenzie River', fade=5)
    P.flow(c, [pj(-101, 53), pj(-110, 57), pj(-118, 62), pj(-128, 66), pj(-135, 69.5)], (90, 160, 200), 8, 0.7, head=28)
    c = S.new(0.8, at='the floor of the Beaufort Sea', fade=3); x, y = pj(-138, 71); P.marker(S, c, x, y, 'Beaufort Sea cores, 2018', glow=False, dx=-30, dy=-24)
    c = S.new(0.7, at='Fresh water entering the Arctic does not stay there', fade=6)
    P.flow(c, [pj(-140, 74), pj(-120, 82), pj(-60, 86), pj(-10, 82), pj(-8, 74), pj(-18, 67)], (90, 160, 200), 6, 0.6, head=26)
    P.label(S, 'northwest, down the Mackenzie to the Arctic', 'Down the valley of the Mackenzie River', x=1060)
    P.label(S, 'about 12,940 years ago, give or take 150', 'about twelve thousand nine hundred and forty years ago', sub='a fresh-water signal lasting about 700 years', x=1060, hold=11)
    P.label(S, 'out past Greenland, to where the water sinks', 'out through the passages east of Greenland', x=1060)


@scene(6, 'Let us be plain, then, about what is agreed', cam='in')
def agreed(S):
    P.panel(S, glow=(960, 540, 1000))
    c = S.new(0.6); P.text(c, 'widely agreed', 480, 230, 40, P.TEXT, 0.9, italic=True, align='c'); P.text(c, 'not settled', 1440, 230, 40, P.TEXT, 0.9, italic=True, align='c')
    P.line(c, [(960, 180), (960, 900)], (130, 142, 136), 1.5, 0.5)
    L = [('That is the mainstream view', 'the Atlantic circulation weakened'), ('Most also think that meltwater', 'meltwater from the shrinking ice sheets had a central part')]
    R = [('Which route the water took', 'the route: east, northwest, or both'), ('Whether it came as one catastrophic outburst', 'one outburst, or centuries of changed drainage'),
         ('Whether meltwater from the ice sheet of Scandinavia', 'a part for Scandinavian meltwater'), ('And whether fresh water alone was enough', 'whether fresh water alone was enough')]
    for i, (at, s) in enumerate(L):
        c = S.new(0.6, at=at, fade=3); P.text(c, s, 480, 340 + i * 110, 27, (170, 190, 170), 0.85, align='c')
    for i, (at, s) in enumerate(R):
        c = S.new(0.6, at=at, fade=3); P.text(c, s, 1440, 340 + i * 110, 27, (190, 176, 150), 0.85, align='c')


@scene(6, 'It is also worth knowing that the Younger Dryas was not a one of a kind event', cam='right')
def not_unique(S):
    P.panel(S, glow=(960, 540, 900))
    r = random.Random(3)
    for i in range(3):
        y = 190 + i * 260; c = S.new(0.6); P.axes(c, 320, y, 1300, 200); P.note(c, ['the last thaw', 'an earlier thaw', 'an earlier thaw still'][i], 340, y + 28, 22)
        a = 0.45 + r.uniform(-0.06, 0.06)
        seq = [(0, 0.15), (a - 0.2, 0.2), (a - 0.12, 0.62), (a, 0.6), (a + 0.03, 0.3), (a + 0.14, 0.3), (a + 0.17, 0.82), (1, 0.86)]
        vals = []
        for k in range(161):
            u = k / 160
            for (u0, v0), (u1, v1) in zip(seq[:-1], seq[1:]):
                if u0 <= u <= u1:
                    vals.append(v0 + (v1 - v0) * E.smooth((u - u0) / (u1 - u0)) + r.uniform(-0.02, 0.02)); break
        P.curve(S, 0.6, [(320 + 1300 * k / 160, y + 190 - v * 180) for k, v in enumerate(vals)], WARM if i == 0 else (150, 150, 140), 2 + i * 5, 12 + i * 5, w=3.5)
    P.label(S, 'a stumble on the way out of an ice age', 'this kind of stumble may be a normal part', sub='similar reversals appear at the ends of earlier ice ages', y=990, x=320)


@scene(6, 'There are, however, people who have looked at the Younger Dryas', cam='up')
def from_the_sky(S):
    P.night(S, 'deep', yh=820, stars=720, clouds=0.08, pole=(1200, -400))
    c = S.new(0.3, at=3, fade=6); P.streak(c, 520, 180, 980, 330, a=0.35)
    c = S.new(0.6); P.icewall(c, P.X0, P.X1, lambda x: 790 + 20 * math.sin(x / 300.0), 900, 8)
    c, _ = P.fore(S, 1000, 641, (10, 16, 22))
