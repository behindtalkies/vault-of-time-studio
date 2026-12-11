# Chapter 11: Living Through the Cold.  Chapter 12: The Sudden Spring.
import math, random
INK = (8, 12, 16)
COOL = (130, 166, 190)
WARM = (196, 150, 92)


def mudhouse(c, x, base, w, h, rgb=(70, 58, 44), seed=0):
    """Oval house: stone footing, mud-brick wall, flat reed roof."""
    c.new_path(); c.move_to(x - w / 2, base); c.line_to(x - w / 2, base - h * 0.7); c.curve_to(x - w / 2, base - h * 1.02, x + w / 2, base - h * 1.02, x + w / 2, base - h * 0.7); c.line_to(x + w / 2, base); c.close_path()
    P.lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, P.mix(rgb, (190, 170, 130), 0.2)), (1, P.mix(rgb, (0, 0, 0), 0.55))]); c.fill()
    for i in range(max(4, int(w / 22))):
        P.boulder(c, x - w / 2 + w * (i + 0.5) / max(4, int(w / 22)), base - h * 0.06, w / max(4, int(w / 22)) * 1.1, h * 0.16, (62, 62, 58), seed + i, tex=False)
    P.col(c, (6, 6, 7)); c.rectangle(x - w * 0.07, base - h * 0.5, w * 0.14, h * 0.44); c.fill()


def rain(S, amount=0.3, depth=1.0):
    c = S.new(depth); r = random.Random(4)
    for i in range(900):
        x = r.uniform(P.X0, P.X1); y = r.uniform(P.Y0 - 2600, P.Y1); l = r.uniform(26, 60)
        P.line(c, [(x, y), (x - l * 0.18, y + l)], (150, 170, 180), 1.5, amount * r.uniform(0.3, 1))
    S.set(vel=(-9, 52))


# ---------------------------------------------------------------- chapter 11
@scene(11, None, cam='in')
def map11(S):
    P.chapter_map(S, 9, 54.6, 62, (10.24, 53.67), 'Stellmoor', 'Chapter Eleven', 'Living Through the Cold', 'northern Germany, near present-day Hamburg',
                  'the people of the cold', 12900, 11700, bp=True,
                  places=[(10.5, 51.6, 'GERMANY', 26), (9.3, 56.2, 'DENMARK', 22), (19, 52.5, 'POLAND', 24), (3.5, 55.5, 'North Sea', 22), (15, 59, 'SWEDEN', 22)])


@scene(11, 'The land is open tundra', cam='right')
def hamburg_tundra(S):
    c, f = P.vista(S, 'teal', 660, 1101, (26, 46, 52), (24, 38, 38), moonpos=(1480, 180), r=26, stars=240, amp=18, mist=(90, 122, 124))
    for i, (x, y, w) in enumerate([(300, 760, 300), (900, 740, 200), (1400, 780, 360), (1850, 750, 220), (650, 840, 420)]):
        P.blob(c, [(x - w / 2, y), (x - w * 0.2, y - w * 0.05), (x + w * 0.3, y - w * 0.04), (x + w / 2, y), (x + w * 0.2, y + w * 0.05), (x - w * 0.3, y + w * 0.05)], (40, 70, 80), 0.8)
    P.woods(c, 1000, 1300, 730, 9, 50, 90, 'birch', (9, 14, 14), 3); P.woods(c, P.X0, P.X1, 730, 30, 12, 26, 'shrub', (10, 16, 15), 4, dy=30)
    c = S.new(0.86); g = P.ridge(c, 900, 12, 1102, (16, 24, 24), (8, 12, 12), freq=1 / 700); P.grass(c, P.X0, P.X1, 904, 700, (20, 30, 28), 20, 4, yj=30)
    c, _ = P.fore(S, 1010, 1103, (6, 10, 10)); P.woods(c, 1500, 2000, 1010, 4, 180, 280, 'birch', (4, 7, 7), 5)
    P.label(S, 'open tundra, ponds and small lakes', 'The ground is patterned with ponds', sub='Arctic birch and rowan only in sheltered places')
    P.label(S, 'dry land where the North Sea and Baltic now lie', 'where the North Sea and the Baltic now lie', hold=7)


@scene(11, 'Across this country, twice a year, come the reindeer', cam='left', amt=0.16)
def reindeer_come(S):
    c, f = P.vista(S, 'dawn', 660, 1111, (52, 58, 64), (36, 44, 42), stars=40, clouds=0.3, sun=(380, 680), amp=18, mist=(130, 128, 122))
    r = random.Random(5)
    for k, (y, h, n, d, v) in enumerate([(730, 24, 46, 0.6, 3), (790, 40, 30, 0.72, 5), (880, 70, 18, 0.86, 8)]):
        c = S.new(d); P.herd(c, 'reindeer', [(P.X0 + r.uniform(0, 2900), y + r.uniform(-14, 30)) for i in range(n)], h, P.mix(INK, (40, 46, 46), 0.5 - k * 0.2), k)
        S.set(vel=(v, 0))
    c = S.new(0.9, at='And where the reindeer come, there are people waiting', fade=4)
    P.crowd(c, [(1560, 950), (1610, 956), (1670, 948)], 70, (5, 7, 7), seed=3); P.bowman(c, 1480, 954, 74, (5, 7, 7), flip=True)
    c, _ = P.fore(S, 1010, 1112, (6, 9, 9), (14, 20, 18), 600, 34)
    P.label(S, 'the Ahrensburgians', 'Archaeologists call them the Ahrensburgians', sub='a culture of almost exactly the Younger Dryas centuries')


@scene(11, 'The most famous of their sites is a place called Stellmoor', cam='down')
def stellmoor_mud(S):
    P.night(S, 'teal', yh=330, stars=120, clouds=0.3)
    c = S.new(0.5); f = P.ridge(c, 300, 10, 1121, (20, 34, 36), (12, 22, 22), freq=1 / 800); P.reeds(c, P.X0, P.X1, 320, 200, 70, (8, 14, 12), 3)
    c = S.new(0.65); ys = P.strata(c, P.X0, 330, P.X1 - P.X0, 1020, [(0.5, (26, 30, 26)), (1.6, (16, 15, 13)), (1.2, (40, 40, 34))], 5, wav=10)
    S.set(light=(0.05, 14))
    c = S.new(0.68); r = random.Random(6); c.new_path()
    for i in range(26):                                             # antlers and bones in the wet mud
        x = r.uniform(120, 1800); y = r.uniform(ys[1][0] + 40, ys[1][1] - 30); s = r.uniform(40, 90); c.save(); c.translate(x, y); c.rotate(r.uniform(-1, 1))
        P.col(c, (124, 116, 96), 0.8); c.set_line_width(s * 0.09)
        if i % 2:
            c.move_to(-s, 0); c.curve_to(-s * 0.3, -s * 0.5, s * 0.4, -s * 0.5, s, -s * 0.1); c.stroke()
            for k in range(3):
                c.move_to(-s * 0.4 + k * s * 0.5, -s * 0.32); c.line_to(-s * 0.3 + k * s * 0.5, -s * 0.8); c.stroke()
        else:
            c.move_to(-s * 0.6, 0); c.line_to(s * 0.6, 0); c.stroke(); c.arc(-s * 0.6, 0, s * 0.08, 0, 6.2832); c.fill(); c.arc(s * 0.6, 0, s * 0.08, 0, 6.2832); c.fill()
        c.restore()
    P.label(S, 'Stellmoor — excavated in the 1930s', 'a German archaeologist named Alfred Rust excavated there', sub='wet, airless mud that preserved what normally rots', y=180)
    P.label(S, 'the remains of some 650 reindeer', 'some six hundred and fifty animals', sub='a camp used mainly in autumn', y=180)


@scene(11, 'And he found something else', cam='right')
def arrows(S):
    P.panel(S, (9, 10, 9), (20, 20, 16), glow=(960, 540, 900, (90, 80, 56)))
    c = S.new(0.6)
    for i in range(7):
        P.arrowshaft(c, 200 + (i % 3) * 60, 200 + i * 46, 1300 + (i * 37) % 160)
    S.set(light=(0.07, 18, (200, 170, 120)))
    c = S.new(0.62, at='Each arrow was built in two parts', fade=4)
    P.arrowshaft(c, 240, 760, 1440, joint=0.7)
    P.line(c, [(700, 790), (700, 850)], P.TEXT, 1.6, 0.5); P.note(c, 'long main shaft of pine', 700, 890, 26, align='c')
    c = S.new(0.62, at='a shorter foreshaft that fitted into its end', fade=3); P.line(c, [(1420, 790), (1420, 850)], P.TEXT, 1.6, 0.5); P.note(c, 'foreshaft', 1420, 890, 26, align='c')
    c = S.new(0.62, at='The foreshaft carried a small flint point with a tang', fade=3); P.point(c, 1740, 620, 150, 'tanged', seed=3); P.line(c, [(1680, 750), (1720, 690)], P.TEXT, 1.6, 0.5); P.note(c, 'tanged flint point', 1740, 520, 26, align='c')
    P.label(S, 'more than a hundred arrow shafts of pine', 'more than a hundred arrow shafts', y=1000, x=240)


@scene(11, 'These arrows from Stellmoor remain the oldest direct evidence', cam='in')
def the_bow(S):
    c, f = P.vista(S, 'dusk', 680, 1131, (44, 44, 58), (30, 36, 38), stars=160, clouds=0.25, sun=(1500, 700), amp=20)
    P.herd(c, 'reindeer', [(1300, 760), (1400, 780), (1500, 764)], 44, INK, 3)
    c = S.new(0.88); P.ridge(c, 930, 12, 1132, (14, 18, 18), (7, 9, 9), freq=1 / 700); P.bowman(c, 620, 944, 260, (5, 7, 7))
    c, _ = P.fore(S, 1030, 1133, (5, 7, 7), (12, 16, 15), 500, 34)
    P.label(S, 'the oldest direct evidence of the bow and arrow', 'the oldest direct evidence of the bow and arrow', sub='originals lost in the Second World War; a fragment since dated', x=900, hold=11)


@scene(11, 'Among the reindeer bones were some with flint arrow tips', cam='left')
def boats(S):
    P.night(S, 'dawn', yh=600, stars=40, clouds=0.25, sun=(1500, 620))
    c = S.new(0.45); f = P.ridge(c, 580, 16, 1141, (46, 52, 54), (30, 36, 38), freq=1 / 900)
    c = S.new(0.7); P.water(S, c, 600, P.Y1, (50, 60, 66), (12, 18, 22), depth=0.7, seed=5, shine=(190, 160, 130), n=120)
    r = random.Random(4)
    for i in range(16):                                              # swimming reindeer: heads and antlers above the water
        x = 700 + i * 60 + r.uniform(-20, 20); y = 700 + r.uniform(0, 90)
        c.save(); c.rectangle(x - 80, y - 160, 160, 160 + 2); c.clip(); P.beast(c, 'reindeer', x, y + 44, 50, INK); c.restore()
    S.set(xform=lambda t: (-5 * t / 6.0, 1.5 * math.sin(t * 0.8), 0, 0, 0))
    c = S.new(0.86, at='the hunters may have been shooting from skin boats', fade=5)
    P.skinboat(c, 420, 900, 330, (5, 7, 7)); P.skinboat(c, 140, 840, 240, (6, 8, 8), bow=False)
    c = S.new(1.0); P.reeds(c, P.X0, 500, 1080, 140, 330, (4, 7, 6), 3); P.reeds(c, 1700, P.X1, 1080, 80, 240, (4, 7, 6), 4)
    S.drift('mist', 0.8, 560, 760, (170, 160, 140), 0.16, v=(4, 0))
    P.imagined(S, 'an interpretation — it cannot be proven')
    P.label(S, 'arrows that struck from above and behind', 'many arrows struck from above and behind', x=900, y=980)


@scene(11, 'It would be wrong to picture them as a people merely clinging on', cam='out')
def ahrensburg_range(S):
    pj = P.geo_map(S, 10, 55, 40, places=[(10.5, 51, 'GERMANY', 22), (19.5, 52, 'POLAND', 22), (-2, 53, 'BRITAIN', 20), (25, 62, 'FINLAND', 18)])
    c = S.new(0.6, at=2, fade=5); P.blob(c, [pj(*p) for p in [(4, 51.5), (10, 52), (17, 51.5), (22, 53), (20, 55), (12, 56), (9, 58.5), (6, 60.5), (4, 59), (6, 56), (3, 53.5)]], WARM, 0.22, edge=WARM)
    c = S.new(0.7, at=4, fade=4); P.note(c, 'traces of the Ahrensburgians', *pj(11, 54.2), size=26, align='c')
    P.label(S, 'from Poland to the west of Scandinavia', 'from Poland to the west of Scandinavia', sub='a new weapon, a vast territory')
    P.label(S, 'fewer people in north-western Europe', 'fell significantly during the first half of the cold period', sub='those who remained had learned the reindeer')


@scene(11, 'Now let us travel a long way to the south and east', cam='in')
def levant_map(S):
    pj = P.geo_map(S, 36.8, 33.6, 120, places=[(33.6, 33.4, 'Mediterranean Sea', 24), (37.5, 31.6, 'JORDAN', 22), (38.3, 34.4, 'SYRIA', 24), (35.0, 31.5, 'ISRAEL', 18), (35.9, 33.9, 'LEBANON', 18)])
    c = S.new(0.8); x, y = pj(35.58, 33.09); P.marker(S, c, x, y, 'a Natufian village by a marshy lake', dx=26)
    c = S.new(0.8, at=6, fade=4); x, y = pj(38.4, 35.87); P.marker(S, c, x, y, 'Abu Hureyra', glow=False)
    c = S.new(0.6); P.flow(c, [pj(38.0, 36.9), pj(38.3, 36.1), pj(38.9, 35.8), pj(40.0, 35.2), pj(40.8, 34.5)], (70, 110, 130), 4, 0.6, head=0); P.note(c, 'Euphrates', *pj(39.6, 35.75), size=20)
    P.label(S, 'the Natufians', 'Archaeologists call them the Natufians', sub='the hills and valleys of the eastern Mediterranean shore', x=130, y=200)


@scene(11, 'The early Natufians lived among open woodland', cam='right')
def natufian_lake(S):
    c, f = P.vista(S, 'night', 600, 1151, (26, 36, 48), (22, 30, 28), moonpos=(1420, 170), r=30, stars=320, amp=120)
    P.woods(c, P.X0, P.X1, f, 60, 60, 140, 'oak', (10, 15, 12), 2)
    c = S.new(0.75); P.water(S, c, 720, 880, (18, 34, 40), (8, 16, 18), depth=0.75, seed=3); P.reeds(c, P.X0, P.X1, 730, 200, 60, (8, 13, 10), 4)
    P.herd(c, 'gazelle', [(300, 716), (380, 722), (470, 714)], 46, INK, 2)
    c = S.new(0.88); g = P.ridge(c, 900, 12, 1152, (18, 18, 15), (8, 8, 7), freq=1 / 800)
    for i, x in enumerate([820, 1060, 1320, 1540]):
        P.roundhut(c, x, 930 + (i % 2) * 30, 210, 120, seed=10 + i)
    P.crowd(c, [(940, 950), (1200, 966), (1450, 960)], 54, (5, 6, 6), seed=2); P.campfire(S, c, 1190, 990, 0.88, s=11, r=200)
    c, _ = P.fore(S, 1040, 1153, (5, 6, 5))
    P.label(S, 'settled hunters of gazelle', 'They hunted gazelle above all', sub='nuts, fruits and wild grasses from open woodland', y=200)
    P.label(S, 'dwellings with stone foundations', 'substantial dwellings with stone foundations', sub='lived in for much or all of the year', y=200)


@scene(11, 'Then the Younger Dryas came, and in this region it came mainly as drought', cam='left')
def drought(S):
    c, f = P.vista(S, 'amber', 620, 1161, (70, 58, 44), (54, 44, 30), stars=0, clouds=0.15, sun=(1300, 560), amp=120)
    P.woods(c, P.X0, P.X1, f, 14, 60, 130, 'bare', (20, 16, 12), 2); P.woods(c, P.X0, P.X1, f, 8, 60, 120, 'oak', (20, 18, 12), 3)
    P.grass(c, P.X0, P.X1, 760, 400, (44, 36, 22), 12, 4, yj=50)
    c = S.new(0.86); g = P.ridge(c, 900, 12, 1162, (30, 24, 16), (12, 10, 7), freq=1 / 700)
    for i in range(22):
        P.line(c, [(-300 + i * 130, 950 + (i * 41) % 90), (-240 + i * 130, 990 + (i * 41) % 90), (-170 + i * 130, 960 + (i * 41) % 90)], (8, 6, 4), 2, 0.5)       # cracked ground
    S.drift('sand', 0.8, 600, 900, (170, 136, 90), 0.22, v=(14, 0)); S.drift('dust', 0.95, 200, 1000, (180, 150, 100), 0.18, v=(12, -2))
    c, _ = P.fore(S, 1030, 1163, (10, 8, 6))
    P.label(S, 'cooler and a good deal drier', 'The climate turned cooler and a good deal drier', sub='woodland shrank back; dry steppe spread')


@scene(11, 'The later Natufians, the people of these dry centuries', cam='right')
def later_natufians(S):
    c, f = P.vista(S, 'dusk', 660, 1171, (50, 44, 50), (40, 36, 28), stars=100, clouds=0.2, sun=(300, 690), amp=70)
    c = S.new(0.86); g = P.ridge(c, 900, 12, 1172, (24, 22, 16), (10, 9, 7), freq=1 / 800)
    P.cereal(c, 200, 1300, 905, 260, 40, 90, (40, 38, 24), (72, 62, 34), 3)
    P.figure(c, 560, 910, 120, (5, 6, 6), 'bend'); P.figure(c, 860, 912, 116, (5, 6, 6), 'bend', flip=True); P.figure(c, 1420, 910, 120, (5, 6, 6), 'carry')
    P.tent(c, 1640, 900, 200, 110, (16, 15, 12))
    P.boulder(c, 1180, 930, 110, 40, (60, 60, 56), 4); P.boulder(c, 1180, 908, 50, 24, (70, 70, 66), 5)                # grinding stone
    c, _ = P.fore(S, 1030, 1173, (6, 6, 5))
    P.label(S, 'smaller, lighter camps — on the move again', 'They appear to have gone back to moving around', y=200)
    P.label(S, 'a wider diet: small seeds, tortoises', 'They widened their diet', sub='flint sickle blades and grinding stones', y=200)


@scene(11, 'There is one village where this whole story can be followed', cam='in')
def abu_hureyra(S):
    c, f = P.vista(S, 'dawn', 600, 1181, (56, 58, 60), (44, 44, 34), stars=30, clouds=0.25, sun=(1560, 620), amp=30)
    c = S.new(0.6); P.flow(c, [(P.X0, 700), (500, 680), (1100, 720), (1700, 690), (P.X1, 710)], (70, 96, 104), 70, 0.8, head=0)
    P.shimmer(S, 0.6, [(P.X0, 670), (P.X1, 670), (P.X1, 740), (P.X0, 740)], (170, 180, 170), n=50, seed=3, amax=0.3)
    P.reeds(c, P.X0, P.X1, 760, 220, 70, (14, 20, 14), 5)
    c = S.new(0.86); g = P.ridge(c, 880, 14, 1182, (30, 28, 20), (12, 11, 8), freq=1 / 800)
    for i, (x, w) in enumerate([(500, 170), (720, 200), (960, 180), (1200, 210), (1440, 170), (840, 150), (1090, 160)]):
        P.roundhut(c, x, 900 + (i % 3) * 30 + (40 if i > 4 else 0), w, w * 0.42, seed=30 + i)
    P.crowd(c, [(620, 960), (1320, 970), (1560, 950)], 50, (5, 6, 6), seed=4)
    c, _ = P.fore(S, 1040, 1183, (7, 7, 5))
    P.label(S, 'Abu Hureyra, on the Euphrates', 'It is called Abu Hureyra', sub='excavated in 1972 and 1973 — now beneath a reservoir', y=200)
    P.label(S, 'small round huts, perhaps two hundred people', 'small round huts dug partly into the ground', sub='gazelle hunters; gatherers of wild wheat and rye', y=200)


@scene(11, 'And here we arrive at a famous and disputed claim', cam='left')
def rye_claim(S):
    P.panel(S, (10, 10, 8), (20, 18, 14), glow=(700, 560, 800, (90, 80, 50)))
    c = S.new(0.6); r = random.Random(4); c.new_path()
    for i in range(70):                                              # charred grains, floated out of the soil
        x = r.uniform(180, 1000); y = r.uniform(240, 880); c.save(); c.translate(x, y); c.rotate(r.uniform(0, 3.1)); c.scale(1, 0.42)
        P.rgrad(c, -4, -6, 1, 22, [(0, (70, 62, 50)), (1, (18, 16, 14))]); c.arc(0, 0, r.uniform(14, 22), 0, 6.2832); c.fill(); c.restore()
    S.set(light=(0.07, 16, (200, 170, 120)))
    c = S.new(0.62, at='there were signs of rye being grown as a crop', fade=4); P.cereal(c, 1200, 1720, 900, 70, 300, 520, (60, 56, 34), (110, 96, 50), 6, yj=10)
    P.text(c, 'rye, sown and tended?', 1460, 240, 36, P.TEXT, 0.9, italic=True, align='c'); P.note(c, 'reported in 2001 — about 13,000 years ago', 1460, 286, 24, align='c')
    c = S.new(0.62, at='But it has not won general agreement', fade=4); P.note(c, 'not generally accepted: wild rye grains are hard to tell apart', 1460, 990, 24, align='c')
    P.label(S, 'charred seeds, floated out of the soil', 'Their suggestion was that the people of Abu Hureyra', sub='one of the best records of ancient plant foods anywhere', y=1000, x=180, hold=6)


@scene(11, 'There is a second argument, about the Natufians as a whole', cam='right')
def adapted(S):
    c, f = P.vista(S, 'night', 660, 1191, (30, 34, 46), (26, 26, 24), moonpos=(520, 190), r=26, stars=360, amp=100)
    for i in range(9):
        x = 1100 + i * 90; S.glow(x, f(x) + 20, 110, (190, 100, 40), 0.68, strength=0.3, flicker=0.3, rate=1.2)       # grass fire set to encourage plants
    c = S.new(0.86); g = P.ridge(c, 900, 12, 1192, (16, 16, 14), (7, 7, 6), freq=1 / 800)
    c, _ = P.fore(S, 1030, 1193, (5, 5, 5), (12, 13, 10), 400, 30)
    for i in range(6):
        S.walker([(-200, 912 + (i % 3) * 7), (2200, 906 + (i % 2) * 9)], 0.86, h=76 + (i % 3) * 8, speed=8, color=(5, 6, 6), start=0.1 + i * 0.04, load=(i % 2 == 1))
    P.imagined(S)
    P.label(S, 'not a failure — an adaptation', 'They adapted, skillfully', sub='moving more, eating more widely, using fire', y=200)
    P.label(S, 'farming came afterward', 'It came afterward, when the climate allowed it', sub='in this view, not invented in desperation', y=200)


@scene(11, 'So, in the north of Europe, people who followed the reindeer', cam='out')
def three_ways(S):
    pj = P.geo_map(S, -30, 42, 12.5, places=[(-100, 50, 'NORTH AMERICA', 20), (15, 56, 'EUROPE', 18), (20, 18, 'AFRICA', 20)])
    for (lo, la, kind, nm, at) in [(10, 54, 'reindeer', 'the reindeer', 0.5), (-103, 37, 'bison', 'the bison', 'On the American plains'), (37, 33.5, 'gazelle', 'the road', 'In the Near East')]:
        c = S.new(0.8, at=at, fade=3); x, y = pj(lo, la); P.halo(c, x, y - 30, 120, WARM, 0.18)
        P.beast(c, kind, x - 16, y, 70, (6, 8, 9)); P.figure(c, x + 60, y, 50, (6, 8, 9), 'walk'); P.note(c, nm, x + 10, y + 44, 26, align='c')
    P.label(S, 'none knew the others existed', 'None of them knew the others existed', sub='all found a way through the same long winter', x=130, y=980)


# ---------------------------------------------------------------- chapter 12
@scene(12, None, cam='in')
def map12(S):
    P.chapter_map(S, 5, 50, 15, (-38.5, 72.6), 'Greenland ice', 'Chapter Twelve', 'The Sudden Spring', 'from Greenland to the valley of the Jordan',
                  'the end of the cold', 11700, 11600, bp=True, extra=[(35.44, 31.87, 'Jericho'), (10.2, 53.7, '')],
                  places=[(15, 46, 'EUROPE', 22), (-30, 45, 'Atlantic Ocean', 22), (20, 22, 'AFRICA', 22), (70, 45, 'ASIA', 22)])


@scene(12, 'Follow the sequence as the ice records it', cam='down')
def sequence(S):
    P.panel(S, glow=(600, 540, 800))
    c = S.new(0.6)
    P.varves(c, 320, P.Y0, 320, 620 - P.Y0, 44, pale=(104, 110, 104), dark=(76, 80, 74), seed=3)       # dusty, thin layers
    P.varves(c, 320, 620, 320, P.Y1 - 620, 14, pale=(104, 132, 146), dark=(64, 90, 106), seed=4)       # clean, thick layers
    P.lgrad(c, 320, 0, 640, 0, [(0, (200, 220, 226), 0.2), (0.35, (0, 0, 0), 0), (1, (0, 0, 0), 0.55)]); c.rectangle(320, P.Y0, 320, P.Y1 - P.Y0); c.fill()
    S.set(light=(0.07, 14))
    c = S.new(0.6); P.arrow(c, 250, 300, 250, 900, P.TEXT, 2, 0.4); P.note(c, 'time', 240, 600, 22, align='r')
    steps = [('First, the dust begins to thin', '1', 'the dust thins', 'rains return to the deserts of Asia', 380), ('comes the flip', '2', 'the moisture signal flips', 'within one to three years, about a decade later', 540),
             ('Then the snow', '3', 'the layers thicken', 'by one estimate, the snowfall doubled', 700), ('And then the warmth itself', '4', 'the warmth', '10 °C or more, over about sixty years', 860)]
    for (at, n, a, b, y) in steps:
        c = S.new(0.62, at=at, fade=3); P.line(c, [(650, y - 10), (760, y - 10)], P.TEXT, 1.6, 0.5); P.step_no(c, n, 800, y)
        P.text(c, a, 850, y, 36, P.TEXT, 0.9, italic=True); P.text(c, b, 850, y + 38, 23, (160, 164, 152), 0.8)


@scene(12, 'It was the fastest part of the whole story', cam='right')
def asymmetry(S):
    P.panel(S, glow=(960, 540, 900, (80, 70, 50)))
    c = S.new(0.6); P.axes(c, 240, 260, 1440, 520, 'time', 'temperature over Greenland')
    r = random.Random(5); pts = []
    for i in range(241):
        u = i / 240; v = 0.8 - 0.6 * E.smooth((u - 0.1) / 0.16) + 0.62 * E.smooth((u - 0.82) / 0.035)
        pts.append((240 + 1440 * u, 760 - (v + r.uniform(-0.02, 0.02)) * 460))
    P.curve(S, 0.6, pts, WARM, 0.3, 8.5, parts=24)
    c = S.new(0.6, at='had taken perhaps two centuries to settle', fade=3); P.note(c, 'about two centuries to settle in', 240 + 1440 * 0.18, 300, 24, align='c')
    c = S.new(0.6, at='It was gone in the span of one long life', fade=3); P.note(c, 'gone within one long life', 240 + 1440 * 0.84, 860, 24, align='c')
    c = S.new(0.6, at=4, fade=3); P.note(c, 'about twelve centuries of cold', 240 + 1440 * 0.54, 720, 24, align='c')


@scene(12, 'As for why it ended', cam='up')
def resumes(S):
    pj = P.geo_map(S, -30, 45, 14, places=[(-95, 42, 'N. AMERICA', 20), (15, 50, 'EUROPE', 18), (-40, 72, 'Greenland', 16), (10, 15, 'AFRICA', 20)])
    c = S.new(0.6); P.blob(c, [pj(*p) for p in [(-100, 56), (-88, 54), (-78, 52), (-68, 53), (-62, 58), (-66, 66), (-80, 70), (-96, 66)]], (150, 176, 188), 0.45, edge=(190, 210, 218))
    c = S.new(0.7, until='The sinking resumed', fade=5); P.flow(c, [pj(-60, 20), pj(-70, 32), pj(-50, 42), pj(-30, 48)], WARM, 4, 0.35, head=18)
    c = S.new(0.7, at='The sinking resumed', fade=6)
    P.flow(c, [pj(-45, 8), pj(-70, 24), pj(-72, 34), pj(-50, 44), pj(-25, 54), pj(-8, 64)], WARM, 10, 0.65, head=32)
    x, y = pj(-6, 67); P.col(c, COOL, 0.8); c.new_path(); c.set_line_width(4); c.arc(x, y, 26, 0, 6.2832); c.stroke(); c.arc(x, y, 8, 0, 6.2832); c.fill()
    P.label(S, 'smaller ice sheets, less fresh water', 'The flow of fresh water to the sensitive regions', sub='the surface water grew saltier, and heavier')
    P.label(S, 'the overturning circulation strengthened', 'The great overturning circulation of the Atlantic strengthened', sub='and this time, there was no relapse', hold=10)


@scene(12, 'Geologists have chosen this moment', cam='in')
def boundary(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.icecore(c, 140, 420, 820, 220, 46, 6, dust=0.6); P.icecore(c, 960, 420, 820, 220, 16, 7)
    S.set(light=(0.09, 18))
    c = S.new(0.62, at='It marks the end of the epoch they call the Pleistocene', fade=3); P.text(c, 'Pleistocene', 550, 360, 50, P.TEXT, 0.9, italic=True, align='c'); P.note(c, 'the age of ice', 550, 720, 26, align='c')
    c = S.new(0.62, at='the beginning of the epoch they call the Holocene', fade=3); P.text(c, 'Holocene', 1370, 360, 50, P.TEXT, 0.9, italic=True, align='c'); P.note(c, 'in which we are still living', 1370, 720, 26, align='c')
    c = S.new(0.62, at='The boundary is defined, formally', fade=3)
    P.line(c, [(960, 300), (960, 780)], WARM, 4, 0.8); P.halo(c, 960, 530, 120, WARM, 0.3); P.note(c, '11,700 years ago — defined in the Greenland ice', 960, 840, 28, align='c')


@scene(12, 'A child born on the plains of northern Europe', cam='right')
def child(S):
    c, f = P.vista(S, 'dusk', 680, 1201, (46, 46, 60), (32, 38, 40), stars=140, clouds=0.25, sun=(1560, 700), amp=20, mist=(120, 114, 120))
    r = random.Random(3); P.herd(c, 'reindeer', [(300 + i * 80 + r.uniform(-20, 20), 760 + r.uniform(0, 60)) for i in range(11)], 42, INK, 4)
    c = S.new(0.88); P.ridge(c, 920, 12, 1202, (14, 18, 18), (7, 9, 9), freq=1 / 700)
    P.figure(c, 1300, 934, 130, (5, 7, 7)); P.figure(c, 1390, 936, 70, (5, 7, 7)); P.tent(c, 1620, 930, 240, 150, (12, 14, 14))
    c, _ = P.fore(S, 1030, 1203, (5, 7, 7), (12, 16, 15), 500, 34)
    P.imagined(S)


@scene(12, 'By the time that child was old', cam='left')
def birch_returns(S):
    c, f = P.vista(S, 'dawn', 680, 1211, (56, 60, 62), (36, 46, 36), stars=30, clouds=0.3, sun=(420, 700), amp=20, mist=(140, 134, 120))
    P.herd(c, 'reindeer', [(1500, 740), (1580, 750), (1660, 742)], 26, INK, 2)
    for k, (at, n, seed) in enumerate([(0.5, 16, 1), ('Birch trees would have been spreading', 40, 2), ('would have lived in woodland', 80, 3)]):
        c = S.new(0.7 + 0.06 * k, at=at, fade=9)
        P.woods(c, P.X0, P.X1, lambda x, k=k: 740 + k * 60 + 8 * math.sin(x / 190.0), n, 70 + k * 40, 150 + k * 70, ('birch', 'birch', 'pine'), (12, 20, 14), seed + 20)
    c = S.new(0.9, at='would have lived in woodland', fade=6); P.bowman(c, 700, 980, 120, (5, 7, 6)); P.beast(c, 'gazelle', 1200, 960, 60, (5, 7, 6), flip=True)
    c, _ = P.fore(S, 1040, 1212, (6, 9, 7), (16, 24, 16), 700, 44)
    P.imagined(S)
    P.label(S, 'the reindeer shift north; the forest returns', 'The reindeer would have been shifting their routes northward', y=200)


@scene(12, 'And in the Near East, the rains came back.', cam='in')
def rains(S):
    c, f = P.vista(S, 'teal', 620, 1221, (30, 46, 50), (26, 40, 30), stars=0, clouds=0.55, amp=120)
    P.woods(c, P.X0, P.X1, f, 40, 60, 130, 'oak', (10, 16, 11), 2); P.grass(c, P.X0, P.X1, 760, 700, (26, 40, 26), 18, 3, yj=60)
    c = S.new(0.86); g = P.ridge(c, 900, 14, 1222, (14, 22, 15), (7, 10, 7), freq=1 / 700); P.cereal(c, P.X0, P.X1, 910, 260, 40, 80, (24, 34, 20), (50, 60, 30), 4)
    c, _ = P.fore(S, 1030, 1223, (5, 8, 5))
    rain(S, 0.32); S.drift('mist', 0.8, 560, 820, (110, 140, 130), 0.2, v=(-6, 0))


@scene(12, 'In the centuries right after the end of the Younger Dryas', cam='right')
def jericho(S):
    c, f = P.vista(S, 'dusk', 600, 1231, (50, 46, 54), (40, 36, 28), stars=120, clouds=0.2, sun=(300, 640), amp=130, jag=6)
    c = S.new(0.8); g = P.ridge(c, 800, 12, 1232, (32, 28, 20), (14, 12, 9), freq=1 / 900)
    for i in range(7):
        P.palm(c, 140 + i * 300 + (i * 67) % 90, 810, 170 + (i * 31) % 60, (9, 12, 9), i)
    r = random.Random(8)
    for i in range(13):
        x = 420 + (i % 7) * 180 + r.uniform(-30, 30); y = 880 + (i // 7) * 90 + r.uniform(-10, 10); mudhouse(c, x, y, 160, 90, seed=i * 5)
    P.crowd(c, [(700, 1000), (1100, 1010), (1500, 996)], 60, (5, 6, 6), seed=3); P.lamp(S, 1280, 950, 0.8, r=170, strength=0.3)
    c, _ = P.fore(S, 1060, 1233, (7, 6, 5)); P.cereal(c, P.X0, P.X1, 1066, 200, 60, 120, (30, 28, 16), (70, 60, 30), 6)
    P.label(S, 'the Pre-Pottery Neolithic', 'Archaeologists call this period the Pre-Pottery Neolithic', sub='villages larger than any before', y=200)
    P.label(S, 'Jericho, in the valley of the Jordan', 'one of them was at a place called Jericho', sub='oval houses: stone foundations, mud-brick walls', y=200)
    P.label(S, 'gathering turned into growing', 'gathering turned into growing', sub='above all, wild barley', y=200)


@scene(12, 'It was not a single invention on a single day', cam='in')
def gradual(S):
    P.panel(S, (9, 10, 8), (20, 20, 14), glow=(960, 600, 900, (90, 84, 50)))
    c = S.new(0.6); P.line(c, [(P.X0, 820), (P.X1, 820)], (70, 64, 44), 3, 0.7)
    for i, (at, nm, n, col_, ear) in enumerate([(1.0, 'tending wild stands', 26, (44, 46, 28), (80, 74, 40)), ('then sowing them', 'sowing them', 46, (50, 50, 28), (100, 90, 46)),
                                                ('before the plants themselves changed', 'plants changed into domestic forms', 70, (60, 56, 28), (130, 112, 54))]):
        x = 200 + i * 560; c = S.new(0.62, at=at, fade=4)
        P.cereal(c, x, x + 400, 820, n, 200 + i * 60, 330 + i * 70, col_, ear, 10 + i, yj=6); P.step_no(c, i + 1, x + 200, 900); P.note(c, nm, x + 200, 950, 26, align='c')
        if i < 2:
            P.arrow(c, x + 430, 600, x + 530, 600, P.TEXT, 2, 0.4)
    c = S.new(0.6); P.note(c, 'over many generations', 960, 200, 28, align='c')


@scene(12, 'By about ten thousand years ago', cam='left')
def farmers(S):
    c, f = P.vista(S, 'amber', 600, 1241, (70, 60, 46), (50, 44, 28), stars=0, clouds=0.2, sun=(1500, 600), amp=40)
    c = S.new(0.7); P.flow(c, [(P.X0, 680), (600, 660), (1300, 690), (P.X1, 670)], (90, 100, 96), 50, 0.7, head=0)
    for i in range(22):
        x = 300 + (i % 11) * 120 + (i * 13) % 40; mudhouse(c, x, 770 + (i // 11) * 50, 110, 60, (64, 52, 38), i)
    c = S.new(0.86); g = P.ridge(c, 900, 10, 1242, (40, 36, 20), (16, 14, 8), freq=1 / 900)
    for k in range(5):
        P.cereal(c, P.X0, P.X1, 920 + k * 30, 240, 40, 70, (50, 46, 24), (110, 96, 46), 20 + k, yj=6)
    P.herd(c, 'sheep', [(1500, 910), (1560, 918), (1640, 908), (1700, 920)], 40, (10, 10, 8), 3); P.figure(c, 1420, 914, 70, (8, 8, 6))
    c, _ = P.fore(S, 1060, 1243, (8, 7, 5))
    S.drift('dust', 0.95, 300, 1000, (200, 170, 110), 0.1, v=(5, -2))
    P.label(S, 'committed farmers, about 10,000 years ago', 'had become committed farmers', y=200)
    P.label(S, 'Abu Hureyra again: several thousand people', 'grew to several thousand inhabitants', sub='wheat, barley and rye — and sheep', y=200)


@scene(12, 'Not long afterward, and quite independently', cam='out')
def elsewhere(S):
    pj = P.geo_map(S, 20, 15, 8.6, wrap=True)
    for (lo, la) in [(37, 34), (112, 33), (-98, 18), (-72, -12), (145, -6)]:
        S.glow(*pj(lo, la), 130, (190, 150, 80), 0.7, strength=0.32, flicker=0.25, rate=0.4)
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'the same turn, with other plants, in other parts of the world', 'made the same turn with other plants', sub='all of it in the Holocene')


@scene(12, 'Why it happened then is one of the deep questions', cam='in')
def stability(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.axes(c, 220, 260, 1480, 520, 'today', 'climate')
    r = random.Random(9); pts = []; v = 0.3
    for i in range(301):
        u = i / 300
        if u < 0.72:
            if i % 9 == 0:
                v = r.uniform(0.12, 0.6)
            y = v + r.uniform(-0.05, 0.05)
        else:
            y = 0.8 + r.uniform(-0.015, 0.015)
        pts.append((220 + 1480 * u, 760 - y * 460))
    P.curve(S, 0.6, pts, (150, 176, 188), 2, 22, w=3, parts=24)
    c = S.new(0.6, at='It was dry, it was poor in carbon dioxide', fade=3); P.note(c, 'Ice Age: cold, dry, low in carbon dioxide — and unstable', 220 + 1480 * 0.36, 230, 26, align='c')
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'a hypothesis of 2001', 'put forward in two thousand and one by three American scholars', sub='an unstable climate, liable to swing within decades', y=960, x=220, hold=12)


@scene(12, 'In such a world, they argued', cam='left')
def bad_years(S):
    c, f = P.vista(S, 'night', 660, 1295, (28, 40, 52), (30, 40, 44), moonpos=(1500, 190), r=26, crescent=0.3, stars=300, amp=40, mist=(96, 116, 126))
    c = S.new(0.86); g = P.ridge(c, 900, 10, 1296, (22, 30, 32), (10, 14, 15), freq=1 / 800)
    r = random.Random(3); c.set_line_width(1.6)
    for i in range(420):                                            # a frost-killed stand: bent, broken stalks
        x = r.uniform(P.X0, P.X1); y = 910 + r.uniform(-10, 90); h = r.uniform(30, 80); P.col(c, (60, 70, 72), 0.7)
        c.move_to(x, y); c.line_to(x + r.uniform(-4, 4), y - h * 0.6); c.line_to(x + r.uniform(8, 30), y - h * 0.3); c.stroke()
    P.figure(c, 1240, 920, 90, (5, 7, 8)); P.roundhut(c, 520, 930, 220, 120, (24, 26, 26), (44, 50, 52), 7)
    c, _ = P.fore(S, 1040, 1297, (8, 12, 14)); P.snowfall(S, 0.16)
    P.imagined(S)
    P.label(S, 'a run of bad years', 'ruined by a run of bad years', sub='the argument: farming could not take hold in such a climate', y=200)


@scene(12, 'The Holocene, by contrast, has been warm', cam='right')
def steady(S):
    c, f = P.vista(S, 'amber', 640, 1298, (72, 64, 48), (50, 50, 30), stars=0, clouds=0.2, sun=(420, 600), amp=60)
    P.woods(c, P.X0, P.X1, f, 30, 60, 130, 'oak', (20, 24, 12), 4)
    c = S.new(0.86); g = P.ridge(c, 880, 10, 1299, (44, 42, 22), (18, 17, 9), freq=1 / 900)
    for k in range(6):
        P.cereal(c, P.X0, P.X1, 890 + k * 30, 260, 50, 90, (56, 52, 26), (124, 108, 50), 40 + k, yj=6)
    S.set(xform=lambda t: (3 * math.sin(t * 0.6), 0, 0, 0, 0))
    c, _ = P.fore(S, 1060, 1300, (9, 8, 5)); S.drift('dust', 1.0, 300, 1000, (210, 190, 120), 0.12, v=(4, -3))
    P.label(S, 'the Holocene: warm, moist, steady', 'The Holocene, by contrast, has been warm', sub='a hypothesis — and not everyone accepts it', y=200, hold=12)


@scene(12, 'What can be said without much dispute is this', cam='right')
def long_calm(S):
    c, f = P.vista(S, 'dusk', 640, 1251, (52, 46, 56), (36, 34, 28), stars=160, clouds=0.2, sun=(1620, 670), amp=50)
    c = S.new(0.75); g = P.ridge(c, 760, 10, 1252, (28, 26, 20), (12, 11, 9), freq=1 / 1000)
    P.coursed(c, 520, 640, 900, 124, 22, (60, 52, 40), 3)                                   # a walled town of mud brick
    for i in range(12):
        P.block(c, 560 + i * 70, 560 + (i * 37) % 50, 60, 84 - (i * 37) % 50, (66, 56, 42), i, j=0.02, tex=False)
    for i in range(7):
        S.glow(600 + i * 120, 610 + (i % 3) * 16, 40, (200, 140, 70), 0.75, strength=0.4, flicker=0.3, rate=1.0)
    for k in range(4):
        P.cereal(c, P.X0, P.X1, 800 + k * 26, 220, 30, 56, (40, 38, 20), (90, 80, 40), 30 + k, yj=5)
    c, _ = P.fore(S, 1040, 1253, (7, 6, 5)); P.palm(c, 240, 1050, 420, (5, 6, 5), 2); P.palm(c, 1740, 1060, 360, (5, 6, 5), 3)
    P.label(S, 'every farm, every city, every written word', 'Every farming society that has ever existed', sub='all within the long calm that began when the Younger Dryas ended', y=200, hold=12)


@scene(12, 'We are, all of us, children of that sudden spring', cam='up')
def spring(S):
    P.night(S, 'dawn', yh=660, stars=30, clouds=0.25, sun=(960, 650), pole=(960, -600))
    c = S.new(0.45); f = P.ridge(c, 620, 80, 1261, (60, 62, 58), (36, 44, 34), freq=1 / 700)
    c = S.new(0.7); P.ridge(c, 740, 30, 1262, (36, 48, 30), (16, 24, 14), freq=1 / 900); P.flow(c, [(900, 760), (1000, 840), (860, 940), (1060, 1100)], (130, 130, 110), 40, 0.6, head=0)
    P.woods(c, P.X0, P.X1, 770, 30, 80, 170, ('birch', 'oak'), (12, 20, 12), 4)
    c, _ = P.fore(S, 1040, 1263, (7, 11, 6), (20, 32, 16), 900, 50)
    for (x, s) in [(360, 26), (520, 20), (1500, 28), (1660, 20)]:
        P.dryas(c, x, 1010, s)
    S.drift('dust', 1.0, 300, 1000, (210, 200, 140), 0.12, v=(3, -4))


@scene(12, 'Almost thirteen thousand years ago, the northern world', cam='left')
def recap(S):
    P.night(S, 'teal', moonpos=(1500, 200), r=28, yh=640, stars=360)
    c = S.new(0.45); P.icewall(c, P.X0, P.X1, lambda x: 560 + 26 * math.sin(x / 350.0), 660, 21, lit=0.1)
    c = S.new(0.7); P.water(S, c, 650, 900, (16, 36, 44), (6, 14, 18), depth=0.7, seed=6)
    c = S.new(0.88); g = P.ridge(c, 900, 14, 1271, (14, 22, 22), (7, 10, 10), freq=1 / 700)
    for (x, s) in [(500, 36), (760, 50), (1100, 40), (1400, 30)]:
        P.dryas(c, x, g(x) + 30, s)
    c, _ = P.fore(S, 1040, 1272, (5, 8, 8))
    P.label(S, 'a stumbling of the great Atlantic current', 'a stumbling of the great current of the Atlantic', sub='most likely from meltwater — the exact trigger still argued over', y=200)
    P.label(S, 'a comet: proposed, not persuasive to most who tested it', 'A smaller number have proposed a comet', y=200)
    P.label(S, 'and the people came through', 'came through', y=200, hold=6)


@scene(12, 'So much has been learned, from such small things', cam='in')
def small_things(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6, at='A grain of pollen', fade=3); P.pollen(c, 'pine', 420, 520, 130); P.note(c, 'a grain of pollen', 420, 760, 28, align='c')
    c = S.new(0.6, at='A layer of mud', fade=3); P.varves(c, 780, 380, 360, 280, 7, seed=4); P.note(c, 'a layer of mud', 960, 760, 28, align='c')
    c = S.new(0.6, at='A bubble of old air', fade=3); c.new_path()
    P.rgrad(c, 1460, 480, 10, 150, [(0, (90, 120, 136)), (1, (30, 50, 64))]); c.arc(1500, 520, 140, 0, 6.2832); c.fill()
    P.col(c, (190, 215, 224), 0.5); c.set_line_width(3); c.arc(1500, 520, 140, 0, 6.2832); c.stroke(); c.arc(1500, 520, 110, 3.6, 4.6); c.stroke(); P.note(c, 'a bubble of old air', 1500, 760, 28, align='c')


@scene(12, 'And some of it remains unknown', cam='right')
def still_reading(S):
    P.night(S, 'deep', moonpos=(380, 200), r=24, yh=720, stars=560, clouds=0.1)
    c = S.new(0.5); P.ridge(c, 700, 12, 1281, (48, 68, 82), (24, 36, 46), freq=1 / 1800)
    c = S.new(0.8); P.ridge(c, 820, 12, 1282, (40, 58, 70), (16, 26, 34), freq=1 / 1200); P.drillcamp(c, 1300, 830, 170, (6, 9, 12)); P.lamp(S, 1300, 790, 0.8, r=160, strength=0.3)
    c, _ = P.fore(S, 1030, 1283, (14, 22, 30)); P.snowfall(S, 0.1, v=(6, 8))


@scene(12, 'The fire has burned low now', cam='out')
def embers(S):
    c, f = P.vista(S, 'night', 680, 1291, (24, 34, 46), (18, 26, 26), moonpos=(1460, 190), r=30, stars=460, amp=40, mist=(80, 100, 110))
    P.woods(c, P.X0, P.X1, f, 40, 60, 130, ('birch', 'pine'), (8, 13, 11), 3)
    c = S.new(0.88); g = P.ridge(c, 910, 10, 1292, (12, 16, 14), (6, 8, 7), freq=1 / 800)
    P.tent(c, 700, 920, 260, 160, (10, 12, 11)); P.fire(c, 1040, 940, 9); S.glow(1040, 934, 150, (190, 90, 40), 0.88, strength=0.3, flicker=0.18, rate=0.5)
    c, _ = P.fore(S, 1030, 1293, (4, 6, 5), (10, 14, 11), 500, 30)
    c = S.new(0, at='Thank you for listening', fade=3, screen=True); P.text(c, 'VAULT OF TIME', 960, 300, 26, (160, 168, 158), 0.8, spacing=10, align='c')
