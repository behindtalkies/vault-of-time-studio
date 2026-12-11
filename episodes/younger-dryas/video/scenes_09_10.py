# Chapter 9: The Last of the Giants.  Chapter 10: The People of the Fluted Point.
import math, random
INK = (8, 12, 16)
COOL = (130, 166, 190)
WARM = (196, 150, 92)
GREY = (150, 150, 140)


def spear(c, x, base, h, rgb=INK, lean=0.12):
    P.line(c, [(x, base - h * 0.2), (x + h * lean, base - h * 1.5)], rgb, max(1.5, h * 0.03))
    P.fillp(c, [(x + h * lean - h * 0.03, base - h * 1.5), (x + h * lean + h * 0.02, base - h * 1.66), (x + h * lean + h * 0.05, base - h * 1.5)], rgb)


def hunters(c, pts, h, rgb=INK, seed=0):
    for i, (x, y) in enumerate(pts):
        P.figure(c, x, y, h, rgb, 'walk' if i % 2 else 'stand'); spear(c, x + h * 0.08, y, h * 0.62, rgb)


@scene(9, None, cam='in')
def map9(S):
    P.chapter_map(S, -117.5, 35, 62, (-118.36, 34.06), 'Rancho La Brea', 'Chapter Nine', 'The Last of the Giants', 'southern California — and all of North America',
                  'the great animals disappear', 14000, 12700, bp=True,
                  places=[(-119.5, 37.2, 'CALIFORNIA', 26), (-123, 33, 'Pacific Ocean', 22), (-115, 39.5, 'NEVADA', 22), (-112, 34.3, 'ARIZONA', 22)])


@scene(9, 'The air is cooler and moister than today', cam='right')
def la_basin(S):
    c, f = P.vista(S, 'dusk', 640, 901, (46, 46, 58), (34, 40, 34), stars=120, clouds=0.25, sun=(1560, 680), amp=110, jag=6, mist=(120, 112, 110))
    P.woods(c, P.X0, P.X1, f, 26, 80, 170, ('oak', 'pine'), (12, 18, 14), 3)
    P.camel(c, 700, f(700) + 70, 110, INK, load=False); P.camel(c, 850, f(850) + 80, 96, INK, flip=True, load=False)
    P.herd(c, 'horse', [(1150, f(1150) + 60), (1250, f(1250) + 76)], 70, INK, 2); P.herd(c, 'bison', [(1500, f(1500) + 70), (1640, f(1640) + 84)], 84, INK, 3, flip=True)
    c = S.new(0.86); g = P.ridge(c, 880, 14, 902, (18, 22, 18), (8, 10, 8), freq=1 / 800)
    P.tree(c, 420, 900, 420, 'oak', (6, 9, 7), 4); P.beast(c, 'sloth', 300, 904, 190, (6, 8, 8))
    c = S.new(0.86, at='And following them, there are the hunters', fade=4)
    P.beast(c, 'sabertooth', 1040, 930, 84, (5, 7, 7)); P.herd(c, 'wolf', [(1400, 940), (1500, 950), (1600, 936)], 60, (5, 7, 7), 5, flip=True)
    c, _ = P.fore(S, 1010, 903, (5, 7, 6), (12, 16, 12), 600, 36)
    P.imagined(S)
    P.label(S, 'camels, ground sloths, horses, giant bison', 'There are camels, nearly a ton in weight', sub='about 14,000 years ago')
    P.label(S, 'sabertooth cats, dire wolves, American lions', 'Sabertooth cats. Dire wolves. American lions')


@scene(9, 'We know these animals were there because of a peculiar accident', cam='in')
def tar_pit(S):
    c, f = P.vista(S, 'night', 600, 911, (26, 36, 44), (22, 28, 26), moonpos=(1380, 170), r=30, stars=300, amp=70)
    P.woods(c, P.X0, P.X1, f, 22, 70, 150, 'oak', (8, 12, 10), 2)
    c = S.new(0.8); P.ground(c, 720, (22, 24, 20), (10, 10, 9))
    pool = P.ering(960, 900, 720, 150, 50); P.poly(c, pool); P.lgrad(c, 0, 750, 0, 1050, [(0, (6, 7, 8)), (1, (2, 2, 3))]); c.fill()
    P.shimmer(S, 0.8, pool, (120, 130, 124), n=36, seed=3, amax=0.3, lw=3)
    c = S.new(0.82); P.beast(c, 'bison', 900, 900, 120, (4, 5, 5))
    c.set_operator(P.CLEAR); c.rectangle(600, 868, 600, 200); c.fill(); c.set_operator(P.OVER)
    S.set(xform=lambda t: (1.5 * math.sin(t * 0.8), 5 * E.smooth(t / 60.0), 0, 0, 0))
    c, _ = P.fore(S, 1040, 912, (5, 6, 5)); P.grass(c, P.X0, P.X1, 1036, 400, (12, 16, 12), 30, 4)
    P.label(S, 'natural asphalt seeps', 'natural asphalt seeps up from underground', sub='animals blundered in, were trapped, and their bones preserved', y=200)
    P.label(S, 'Rancho La Brea — the tar pits', 'The place is called Rancho La Brea', y=200)


@scene(9, 'These animals were only a part of the great company', cam='right', amt=0.18)
def roll_call(S):
    P.panel(S, (8, 10, 12), (18, 22, 22), glow=(960, 560, 1000, (70, 80, 76)))
    c = S.new(0.6); P.line(c, [(P.X0, 700), (P.X1, 700)], (90, 100, 96), 2, 0.5)
    rows = [('mammoth', 'There were mammoths', 'mammoth', 300, 230, False), ('mastodon', 'their distant cousins the mastodons', 'mastodon', 640, 190, False), ('mastodon', 'called the gomphothere', 'gomphothere', 960, 170, True),
            ('sloth', 'There were several kinds of ground sloth', 'ground sloths', 1240, 220, False), ('glyptodont', 'There were glyptodonts', 'glyptodont', 1520, 110, False), ('bison', 'an extinct relative of the moose', '', 1790, 0, False)]
    for (kind, at, nm, x, h, flip) in rows:
        if not h:
            continue
        c = S.new(0.62, at=at, fade=3); P.beast(c, kind, x, 700, h, (60, 68, 68), flip=flip); P.note(c, nm, x, 750, 26, align='c')
    c = S.new(0.62, at='There was a giant beaver', fade=4)
    P.text(c, 'giant beaver  ·  short-faced bear  ·  American cheetah  ·  tapirs  ·  peccaries  ·  stag-moose', 960, 880, 28, P.TEXT, 0.8, italic=True, align='c')
    P.label(S, 'each more than four and a half tons', 'Each of these weighed more than four and a half tons', y=210)


@scene(9, 'And then they were gone.', cam='left')
def gone(S):
    c, f = P.vista(S, 'violet', 700, 921, (36, 34, 56), (26, 28, 40), moonpos=(400, 230), r=34, stars=360, amp=50, mist=(90, 90, 120))
    P.grass(c, P.X0, P.X1, 780, 600, (26, 28, 34), 16, 3, yj=50)
    c, _ = P.fore(S, 1000, 922, (8, 9, 13), (16, 18, 24), 700, 44)
    S.drift('dust', 0.9, 400, 1000, (140, 140, 170), 0.12, v=(10, -1))
    P.label(S, 'North America lost 38 genera of mammals', 'North America had lost thirty eight groups of mammals', sub='more than seven in ten of its big animals')
    P.label(S, 'South America: around fifty', 'around fifty groups of large animals')
    P.label(S, 'two main explanations — and no agreement', 'There are two main explanations')


@scene(9, 'The first is that people did it.', cam='right')
def overkill(S):
    c, f = P.vista(S, 'dawn', 660, 931, (50, 56, 62), (36, 42, 38), stars=50, clouds=0.3, sun=(300, 680), mist=(130, 124, 114))
    P.beast(c, 'mammoth', 1300, f(1300) + 90, 230, INK, flip=True)
    c = S.new(0.86); g = P.ridge(c, 890, 14, 932, (16, 20, 16), (8, 10, 8), freq=1 / 700)
    hunters(c, [(420, 906), (500, 914), (590, 904), (680, 916)], 110, (5, 7, 6))
    c, _ = P.fore(S, 1010, 933, (5, 7, 6), (12, 16, 12), 600, 40)
    P.imagined(S)
    P.label(S, 'the overkill hypothesis', 'what became known as the overkill hypothesis', sub='proposed by Paul Martin in the 1960s')
    P.label(S, 'a new and highly skilled predator', 'the arrival of a new and highly skilled predator', sub='the animals had survived earlier swings of climate')


@scene(9, 'But critics of overkill have raised serious difficulties', cam='in')
def kill_sites(S):
    P.panel(S, glow=(960, 520, 900))
    c = S.new(0.6, at='He found sixteen', fade=3)
    for i in range(16):
        x = 420 + i * 70 + (i // 5) * 26; P.line(c, [(x, 230), (x, 330)], P.TEXT, 5, 0.7)
    P.note(c, 'sound cases of Clovis-age people killing or scavenging a vanished animal: 16', 960, 390, 26, align='c')
    for i, (kind, nm, at) in enumerate([('mammoth', 'mammoth', 'Mammoth, mastodon, gomphothere, horse and camel'), ('mastodon', 'mastodon', 'Mammoth, mastodon, gomphothere, horse and camel'),
                                        ('mastodon', 'gomphothere', 'Mammoth, mastodon, gomphothere, horse and camel'), ('horse', 'horse', 'Mammoth, mastodon, gomphothere, horse and camel'), ('camel', 'camel', 'Mammoth, mastodon, gomphothere, horse and camel')]):
        c = S.new(0.6, at=S.time(at) + i * 0.9, fade=2); x = 330 + i * 310
        if kind == 'camel':
            P.camel(c, x, 700, 120, (60, 68, 68), load=False)
        else:
            P.beast(c, kind, x, 700, 130 if kind != 'horse' else 110, (60, 68, 68), flip=(i == 2))
        P.note(c, nm, x, 746, 24, align='c')
    c = S.new(0.6, at='For the other thirty three kinds', fade=3)
    P.text(c, 'the other thirty-three kinds: no archaeological evidence of hunting at all', 960, 900, 30, P.TEXT, 0.85, italic=True, align='c')


@scene(9, 'Another is timing.', cam='left')
def timing38(S):
    P.panel(S, glow=(960, 520, 900))
    groups = [(18, WARM, 'eighteen are known to have lasted', 'lasted until Clovis times: 18'), (15, COOL, 'Fifteen appear to have vanished earlier', 'vanished earlier: 15'), (5, (90, 96, 96), 'And for five', 'no good dates: 5')]
    n = 0
    for (k, rgb, at, nm) in groups:
        c = S.new(0.6, at=at, fade=3)
        for i in range(k):
            x = 320 + (n % 19) * 70; y = 400 + (n // 19) * 110; c.new_path(); P.col(c, rgb, 0.85); c.arc(x, y, 22, 0, 6.2832); c.fill(); n += 1
        P.note(c, nm, 320 + [0, 480, 960][groups.index((k, rgb, at, nm))], 700, 28, rgb=rgb)
    c = S.new(0.6); P.note(c, 'the thirty-eight lost groups of North American mammals', 960, 280, 28, align='c')


@scene(9, 'The second main explanation is that the climate did it.', cam='in')
def climate_did(S):
    P.panel(S, glow=(960, 540, 900))
    c = S.new(0.6); P.axes(c, 260, 240, 1400, 560, 'today', '')
    P.note(c, '50,000 years ago', 260, 836, 20)
    r = random.Random(4)
    clim = [(260 + 1400 * i / 140, 300 + 120 * math.sin(i / 9.0) + 60 * math.sin(i / 3.7) + r.uniform(-8, 8)) for i in range(141)]
    c = S.new(0.6); P.line(c, clim, COOL, 2.5, 0.6); P.note(c, 'climate', 300, 250, 24, rgb=COOL)
    pop = [(260 + 1400 * i / 140, 520 + 90 * math.sin(i / 9.0 + 0.4) + 200 * E.smooth((i - 60) / 70.0) + r.uniform(-6, 6)) for i in range(141)]
    P.curve(S, 0.6, pop, (150, 160, 120), 2, 16, w=3.5); c = S.new(0.6, at=3, fade=3); P.note(c, 'large-animal populations', 300, 470, 24, rgb=(150, 160, 120))
    c = S.new(0.6, at='some of these declines began well before people arrived', fade=3)
    P.line(c, [(260 + 1400 * 0.72, 230), (260 + 1400 * 0.72, 800)], WARM, 2, 0.6, dash=[8, 8]); P.note(c, 'people arrive', 260 + 1400 * 0.72, 212, 24, align='c', rgb=WARM)
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'ancient genetic material: steep declines', 'Ancient genetic material recovered from old bones', y=960, x=260)
    P.label(S, 'a 2021 study: the declines tracked climate', 'tracked the changes in climate', sub='and did not track the number of people', y=960, x=260)


@scene(9, 'So many researchers now lean toward a combination', cam='right')
def combination(S):
    P.panel(S, glow=(960, 540, 900))
    for i, (nm, rgb, kinds) in enumerate([('hunting', WARM, ['mammoth']), ('climate', COOL, ['horse']), ('both', GREY, ['mastodon', 'bison'])]):
        x = 380 + i * 580; c = S.new(0.6, at=['For some, hunting seemed the better explanation', 'For others, climate', 'For others, both'][i], fade=3)
        P.text(c, nm, x, 300, 40, rgb, 0.9, italic=True, align='c'); P.line(c, [(x - 180, 330), (x + 180, 330)], rgb, 2, 0.5)
        for k, kd in enumerate(kinds):
            P.beast(c, kd, x + (k - (len(kinds) - 1) / 2) * 200, 640, 150, (60, 68, 68))
    c = S.new(0.6); P.note(c, 'a 2018 study, one kind of animal at a time: mixed causes (the animals shown are illustrative)', 960, 880, 24, align='c')


@scene(9, 'The tar pits offer a vivid local example', cam='in')
def labrea_dates(S):
    P.panel(S, glow=(960, 540, 900))
    X0, W = 420, 1260
    fx = lambda ya: X0 + (14500 - ya) / 2500.0 * W
    c = S.new(0.6); P.line(c, [(X0, 880), (X0 + W, 880)], (130, 142, 136), 1.6, 0.7)
    for ya in (14500, 14000, 13500, 13000, 12500, 12000):
        P.line(c, [(fx(ya), 872), (fx(ya), 888)], (130, 142, 136), 1.4, 0.7); P.note(c, '{:,}'.format(ya), fx(ya), 920, 20, align='c')
    P.note(c, 'years ago', X0 + W, 956, 20, align='r')
    P.col(c, COOL, 0.12); c.rectangle(fx(12900), 200, fx(12000) - fx(12900), 680); c.fill(); P.note(c, 'Younger Dryas', fx(12450), 190, 24, align='c', rgb=COOL)
    rows = [('camels', 13050), ('ground sloths', 13050), ('sabertooth cats', 12950), ('dire wolves', 12950), ('American lions', 12930), ('horses', 12930), ('bison', 12920), ('coyotes', None)]
    for i, (nm, end) in enumerate(rows):
        y = 250 + i * 76
        c = S.new(0.6, at='They found that the camels and sloths vanished' if i < 2 else ('followed within a few centuries' if i < 7 else 'only the coyotes carried on'), fade=3)
        P.text(c, nm, X0 - 24, y + 8, 26, P.TEXT, 0.85, italic=True, align='r')
        P.line(c, [(X0, y), (fx(end) if end else X0 + W, y)], (150, 160, 120) if end else WARM, 16, 0.7)
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'approximate', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, '172 newly dated animals, published 2023', 'a hundred and seventy two newly dated animals', y=1010, x=130, hold=6)


@scene(9, 'What did coincide with the disappearance was fire', cam='left')
def fire_country(S):
    P.night(S, 'amber', yh=680, stars=0, clouds=0.45)
    c = S.new(0.45); f = P.ridge(c, 600, 90, 941, (40, 26, 20), (20, 14, 12), freq=1 / 600, jag=6)
    for i in range(14):
        x = -300 + i * 190; S.glow(x, f(x) - 6, 150, (190, 90, 30), 0.45, strength=0.4, flicker=0.3, rate=1.3)
    c = S.new(0.7); g = P.ridge(c, 760, 60, 942, (22, 14, 10), (10, 7, 6), freq=1 / 500); P.woods(c, P.X0, P.X1, g, 40, 60, 140, 'bare', (5, 4, 4), 3)
    S.drift('cloud', 0.5, -200, 620, (80, 54, 40), 0.5, v=(12, -3), scale=240); S.drift('dust', 0.95, 100, 1000, (210, 130, 60), 0.2, v=(6, -12))
    c, _ = P.fore(S, 1010, 943, (6, 4, 4))
    P.label(S, 'three hundred years of intense charcoal', 'a three hundred year stretch of intense charcoal', sub='in mud from a nearby lake, from about 13,200 years ago')
    P.label(S, 'a drying climate — and people with fire', "The researchers' interpretation", sub='their reading of one region; it may not hold elsewhere', hold=10)


@scene(9, 'As for where the Younger Dryas itself fits in', cam='right')
def last_mainland(S):
    c, f = P.vista(S, 'night', 690, 951, (30, 44, 56), (36, 50, 60), moonpos=(1500, 200), r=28, stars=260, mist=(100, 124, 136))
    P.herd(c, 'mammoth', [(700, f(700) + 60), (930, f(930) + 80), (1120, f(1120) + 56)], 140, INK, 3)
    P.beast(c, 'mastodon', 400, f(400) + 70, 110, INK)
    c, _ = P.fore(S, 1010, 952, (14, 22, 28))
    P.snowfall(S, 0.3, v=(14, 16)); P.snowfall(S, 0.14, v=(9, 12), depth=0.75)
    P.label(S, 'mainland mammoths and mastodons: until roughly 12,700 years ago', 'roughly twelve thousand seven hundred years ago', sub='the cold was one more blow — not the whole explanation', hold=11)


@scene(9, 'There is one last thing to tell about the mammoths', cam='in')
def islands(S):
    pj = P.geo_map(S, -176, 64, 36, wrap=True, places=[(-150, 64, 'ALASKA', 26), (165, 66, 'SIBERIA', 26), (-176, 59.5, 'Bering Sea', 22), (-170, 74, 'Arctic Ocean', 22)])
    c = S.new(0.8, at='On Saint Paul Island', fade=3); x, y = pj(-170.3, 57.2); P.marker(S, c, x, y, 'Saint Paul Island — until about 5,600 years ago', glow=False)
    c = S.new(0.8, at='And on Wrangel Island', fade=3); x, y = pj(-179.5, 71.2); P.marker(S, c, x, y, 'Wrangel Island — until about 4,000 years ago', glow=False, dy=-20)
    P.label(S, 'stranded as the seas rose', 'they cut off pieces of the old northern mainland', sub='small herds of woolly mammoths lived on')


@scene(9, 'Four thousand years ago, the great pyramids of Egypt', cam='left')
def wrangel(S):
    P.night(S, 'dawn', yh=640, stars=40, clouds=0.3, sun=(1300, 640))
    c = S.new(0.5); P.water(S, c, 620, 760, (60, 64, 70), (30, 40, 50), depth=0.5, seed=4, shine=(190, 150, 110))
    c = S.new(0.7); f = P.ridge(c, 720, 40, 961, (40, 46, 40), (20, 26, 20), freq=1 / 900)
    P.herd(c, 'mammoth', [(700, f(700) + 50), (860, f(860) + 70), (1060, f(1060) + 46), (1220, f(1220) + 74)], 96, INK, 5)
    c, g = P.fore(S, 1000, 962, (8, 11, 8), (22, 28, 16), 900, 60)
    S.set(xform=lambda t: (3 * math.sin(t * 0.7), 0, 0, 0, 0))
    P.label(S, 'the last mammoths', 'the last mammoths were still walking through the summer grass', sub='when the great pyramids of Egypt had already been built')


# ---------------------------------------------------------------- chapter 10
@scene(10, None, cam='in')
def map10(S):
    P.chapter_map(S, -103.5, 35.3, 95, (-103.32, 34.28), 'Blackwater Draw', 'Chapter Ten', 'The People of the Fluted Point', 'eastern New Mexico, near the town of Clovis',
                  'Clovis', 13050, 12750, bp=True, extra=[(-103.92, 36.85, 'Folsom')],
                  places=[(-106.2, 34.9, 'NEW MEXICO', 26), (-101.2, 33.4, 'TEXAS', 26), (-105.5, 38.2, 'COLORADO', 22), (-99.5, 36.6, 'OKLAHOMA', 20)])


@scene(10, 'In nineteen twenty nine', cam='right')
def blackwater(S):
    c, f = P.vista(S, 'amber', 640, 1001, (66, 56, 46), (52, 44, 32), stars=0, clouds=0.2, sun=(1500, 620), amp=14, midamp=8)
    P.grass(c, P.X0, P.X1, 700, 500, (40, 34, 22), 12, 3, yj=30)
    c = S.new(0.84); P.ground(c, 800, (40, 34, 26), (16, 14, 11))
    P.fillp(c, [(500, 800), (1500, 800), (1400, 1010), (600, 1010)], (22, 19, 15))                 # the trench
    P.line(c, [(700, 950), (1100, 930)], (136, 128, 106), 16, 0.8); c.new_path(); P.col(c, (136, 128, 106), 0.8); c.set_line_width(13); c.arc(1180, 1000, 110, 3.6, 5.2); c.stroke()
    for i in range(5):
        P.line(c, [(760 + i * 60, 900), (780 + i * 60, 980)], (136, 128, 106), 9, 0.8)
    P.point(c, 1010, 880, 76, 'clovis', seed=2, rot=0.8)
    P.figure(c, 380, 810, 130, INK, 'stand'); P.figure(c, 1560, 812, 120, INK, 'bend', flip=True)
    S.set(light=(0.06, 14, (200, 160, 110)))
    c, _ = P.fore(S, 1060, 1002, (12, 10, 8)); S.drift('dust', 0.95, 300, 1000, (180, 150, 110), 0.16, v=(12, -1))
    P.label(S, 'Blackwater Draw, 1929', 'found something in the ground at Blackwater Draw', sub='large stone spear points, lying with the bones of mammoths', y=200)
    P.label(S, 'named for the nearby town: Clovis', 'They were named after the nearby town', y=200)


@scene(10, 'A Clovis point is a beautiful object', cam='in')
def clovis_point(S):
    P.panel(S, (8, 9, 10), (18, 18, 18), glow=(960, 540, 700, (90, 86, 76)))
    c = S.new(0.7); P.point(c, 960, 540, 800, 'clovis', (92, 90, 82), 6)
    S.set(light=(0.1, 18))
    c = S.new(0.7, at='The largest are more than ten centimeters long', fade=3)
    P.arrow(c, 660, 150, 660, 930, P.TEXT, 2, 0.5); P.arrow(c, 660, 930, 660, 150, P.TEXT, 2, 0.5); P.note(c, 'up to about 4 inches', 640, 550, 26, align='r')
    c = S.new(0.7, at='The edges are keen', fade=3); P.line(c, [(1090, 520), (1250, 480)], P.TEXT, 1.6, 0.5); P.note(c, 'keen edges', 1270, 486, 26)
    c = S.new(0.7, at='The base is slightly hollowed', fade=3); P.line(c, [(1010, 936), (1250, 960)], P.TEXT, 1.6, 0.5); P.note(c, 'hollowed base', 1270, 968, 26)
    c = S.new(0.7, at='Archaeologists call this channel a flute', fade=3); P.line(c, [(990, 800), (1250, 760)], WARM, 2, 0.7); P.text(c, 'the flute', 1270, 768, 34, P.TEXT, 0.9, italic=True)
    P.label(S, 'flint, chert, jasper — sometimes volcanic glass', 'flint or chert or jasper', x=110, y=980)


@scene(10, 'From the base, on each face, the maker struck off', cam='right')
def making(S):
    P.panel(S, (8, 9, 10), (18, 18, 18), glow=(960, 560, 900, (90, 80, 60)))
    c = S.new(0.6); P.boulder(c, 330, 560, 300, 380, (80, 78, 70), 3); P.step_no(c, 1, 330, 860); P.note(c, 'a piece of fine stone', 330, 910, 24, align='c')
    c = S.new(0.6, at=5, fade=3); P.point(c, 760, 560, 400, 'stemmed', (84, 82, 74), 4)
    c.set_operator(P.CLEAR); c.rectangle(600, 690, 320, 100); c.fill(); c.set_operator(P.OVER)
    P.blob(c, [(700, 690), (820, 690), (800, 760), (720, 760)], (70, 68, 62), 1); P.step_no(c, 2, 760, 860); P.note(c, 'flaked thin and even, both faces', 760, 910, 24, align='c')
    c = S.new(0.6, at=11, fade=3)
    P.point(c, 1180, 560, 400, 'clovis', (88, 86, 78), 5); P.step_no(c, 3, 1180, 860); P.note(c, 'one long flake struck from the base', 1180, 910, 24, align='c')
    P.blob(c, [(1420, 700), (1450, 520), (1470, 700), (1450, 740)], (104, 100, 90), 0.9); P.arrow(c, 1250, 700, 1400, 660, P.TEXT, 2, 0.5)
    c = S.new(0.6, at='generally thought to have helped in fixing the point to its shaft', fade=4)
    P.line(c, [(1680, 980), (1680, 620)], (96, 80, 56), 26); P.point(c, 1680, 480, 330, 'clovis', (88, 86, 78), 7)
    for k in range(7):
        P.line(c, [(1660, 610 + k * 9), (1700, 614 + k * 9)], (60, 50, 36), 4, 0.9)
    P.step_no(c, 4, 1680, 1040)
    P.label(S, 'fluting is difficult', 'Fluting is difficult', sub='a blow slightly wrong can ruin the point', y=150)


@scene(10, 'More than ten thousand Clovis points have now been recovered', cam='out')
def clovis_spread(S):
    pj = P.geo_map(S, -98, 40, 25, places=[(-60, 30, 'Atlantic Ocean', 20), (-130, 32, 'Pacific Ocean', 20), (-102, 22.5, 'MEXICO', 20)])
    c = S.new(0.6); P.blob(c, [pj(*p) for p in [(-128, 54), (-116, 52), (-104, 52), (-96, 51), (-88, 49.5), (-80, 48), (-70, 48.5), (-60, 52), (-55, 62), (-140, 64)]], (150, 176, 188), 0.45, edge=(190, 210, 218))
    r = random.Random(10); k = 0
    for (lo, la, dl, dla, n) in [(-108, 34, 6, 4, 22), (-100, 40, 6, 5, 26), (-85, 37, 8, 5, 36), (-78, 41, 4, 3, 12), (-102, 26, 4, 4, 8), (-118, 40, 4, 5, 8)]:
        for i in range(n):
            c = S.new(0.8, at=1.5 + (k % 28) * 0.5, fade=2) if k % 4 == 0 else c; k += 1
            x, y = pj(lo + r.uniform(-dl, dl), la + r.uniform(-dla, dla)); P.col(c, WARM, 0.8); c.new_path(); c.arc(x, y, 4.5, 0, 6.2832); c.fill()
    c = S.new(0, at=1, fade=2, screen=True); P.note(c, 'schematic — not individual find spots', 1800, 1030, 21, align='r', a=0.6)
    P.label(S, 'more than 10,000 Clovis points', 'More than ten thousand Clovis points', sub='across most of North America south of the ice')


@scene(10, 'For much of the twentieth century', cam='up')
def not_first(S):
    pj = P.geo_map(S, -85, 10, 9.4, places=[(-100, 48, 'NORTH AMERICA', 20), (-58, -10, 'SOUTH AMERICA', 20)])
    c = S.new(0.7); x, y = pj(-100, 37); P.point(c, x, y, 110, 'clovis', seed=1); P.note(c, 'Clovis', x + 40, y + 8, 26)
    c = S.new(0.7, at='In the far west, other groups', fade=3); x, y = pj(-119, 41); P.point(c, x, y, 100, 'stemmed', seed=2); P.note(c, 'stemmed points', x - 36, y + 8, 26, align='r')
    c = S.new(0.7, at='In the south of South America', fade=3); x, y = pj(-68, -42); P.point(c, x, y, 100, 'tanged', seed=3); P.note(c, 'another style again', x + 40, y + 8, 26)
    P.label(S, 'people in the Americas by 16,000 to 15,000 years ago', 'by sixteen to fifteen thousand years ago', sub='Clovis was not the beginning', x=1000)


@scene(10, 'As for how these people lived', cam='right')
def on_the_move(S):
    c, f = P.vista(S, 'dusk', 660, 1011, (46, 44, 56), (34, 38, 34), stars=120, clouds=0.25, sun=(1600, 690), amp=120, jag=8)
    P.herd(c, 'mammoth', [(1380, f(1380) + 50), (1520, f(1520) + 64)], 70, INK, 2)
    c = S.new(0.86); g = P.ridge(c, 890, 16, 1012, (18, 20, 18), (8, 9, 8), freq=1 / 800)
    c, _ = P.fore(S, 1010, 1013, (5, 7, 6), (12, 16, 12), 600, 40)
    for i in range(7):
        S.walker([(-200, 902 + (i % 3) * 8), (2200, 896 + (i % 2) * 10)], 0.86, h=70 + (i % 3) * 8, speed=9, color=(5, 7, 7), start=0.12 + i * 0.035, load=(i % 2 == 0))
    P.imagined(S)
    P.label(S, 'stone carried hundreds of miles', 'hundreds of miles from the outcrop', sub='hunters and gatherers who moved often and far')
    P.label(S, 'mammoth, mastodon and bison — and smaller game and plants', 'They ate smaller animals and plants as well', hold=8)


@scene(10, 'At a place now called the Anzick site, in Montana', cam='in')
def anzick(S):
    c, f = P.vista(S, 'night', 600, 1021, (26, 36, 50), (20, 28, 34), moonpos=(1420, 170), r=24, crescent=0.3, stars=520, amp=150, jag=10)
    c = S.new(0.8); P.ground(c, 780, (22, 24, 24), (9, 10, 10))
    c = S.new(0.84)                                                   # the cache of tools, laid out with care
    r = random.Random(3)
    for i in range(9):
        P.point(c, 620 + i * 86, 900 + 14 * math.sin(i), 120 + r.uniform(-20, 30), 'clovis', (96, 78, 66) if i % 3 == 0 else (84, 84, 78), i, rot=r.uniform(-0.3, 0.3))
    S.set(light=(0.09, 16))
    c, _ = P.fore(S, 1040, 1022, (6, 8, 9)); P.grass(c, P.X0, P.X1, 1036, 500, (14, 18, 18), 30, 5)
    P.label(S, 'the Anzick site, Montana', 'the Anzick site, in Montana', sub='a cache of Clovis tools, buried with an infant boy', y=200)
    P.label(S, 'about 12,800 years ago', 'about twelve thousand eight hundred years ago', y=200)
    P.label(S, 'not a lost race — ancestors', 'They were ancestors', sub='closely related to many Native American peoples living today', y=200)


@scene(10, 'Now we come to the question of time', cam='right')
def three_centuries(S):
    P.panel(S, glow=(960, 540, 900))
    X0, W = 260, 1400
    fx = lambda ya: X0 + (13400 - ya) / 1000.0 * W
    c = S.new(0.6); P.line(c, [(X0, 760), (X0 + W, 760)], (130, 142, 136), 1.6, 0.7)
    for ya in range(13400, 12399, -200):
        P.line(c, [(fx(ya), 752), (fx(ya), 768)], (130, 142, 136), 1.4, 0.7); P.note(c, '{:,}'.format(ya), fx(ya), 804, 20, align='c')
    P.note(c, 'years ago', X0 + W, 840, 20, align='r')
    c = S.new(0.6, at='between about thirteen thousand and fifty years ago', fade=4)
    P.line(c, [(fx(13050), 520), (fx(12750), 520)], WARM, 44, 0.75); P.text(c, 'Clovis points', (fx(13050) + fx(12750)) / 2, 470, 32, P.TEXT, 0.9, italic=True, align='c')
    c = S.new(0.6, at='They end right at the beginning of the Younger Dryas', fade=4)
    P.col(c, COOL, 0.13); c.rectangle(fx(12900), 300, fx(12400) - fx(12900), 460); c.fill(); P.note(c, 'Younger Dryas', fx(12650), 290, 26, align='c', rgb=COOL)
    c = S.new(0.6, at='the last mammoths and mastodons of the mainland', fade=4)
    P.beast(c, 'mammoth', fx(12950), 690, 80, (60, 68, 68)); P.line(c, [(fx(13400), 650), (fx(12700), 650)], (110, 120, 116), 8, 0.6); P.note(c, 'mainland mammoths and mastodons', fx(13380), 630, 22)
    P.label(S, 'three hundred years — perhaps twelve generations', 'Three hundred years. Perhaps twelve generations', sub='from ten carefully dated sites, Montana to Virginia', y=960, x=260, hold=10)


@scene(10, 'After Clovis, the fluted point does not disappear', cam='in')
def folsom(S):
    P.panel(S, (8, 9, 10), (18, 18, 18), glow=(960, 520, 800, (90, 86, 76)))
    c = S.new(0.7); P.point(c, 620, 520, 640, 'clovis', (90, 88, 80), 8); P.note(c, 'Clovis', 620, 900, 32, align='c')
    S.set(light=(0.09, 16))
    c = S.new(0.7, at='This is the Folsom point', fade=4); P.point(c, 1300, 560, 470, 'folsom', (104, 92, 80), 9); P.note(c, 'Folsom', 1300, 900, 32, align='c')
    P.note(c, 'smaller, finer, with a much larger flute', 1300, 944, 24, align='c')
    P.label(S, 'for some generations, made side by side', 'the two were made side by side', y=1010, x=640)


@scene(10, 'What changed most clearly was the prey', cam='left')
def bison_hunters(S):
    c, f = P.vista(S, 'dawn', 680, 1031, (54, 58, 62), (40, 46, 38), stars=40, clouds=0.3, sun=(1500, 700), amp=20, mist=(140, 130, 116))
    r = random.Random(7)
    P.herd(c, 'bison', [(300 + i * 110 + r.uniform(-30, 30), 760 + r.uniform(0, 90)) for i in range(13)], 70, INK, 4)
    c = S.new(0.86); P.ridge(c, 900, 12, 1032, (18, 22, 16), (8, 10, 8), freq=1 / 700); hunters(c, [(1500, 912), (1580, 920), (1660, 910)], 100, (5, 7, 6))
    c, _ = P.fore(S, 1010, 1033, (6, 8, 6), (16, 20, 12), 800, 50)
    S.drift('dust', 0.8, 600, 900, (170, 150, 120), 0.14, v=(8, -1))
    P.imagined(S)
    P.label(S, 'the Folsom hunters were bison hunters', 'The Folsom hunters were bison hunters', sub='no Folsom point has been found with a mammoth')


@scene(10, 'So the most sober reading of the evidence is this', cam='right')
def adjusted(S):
    c, f = P.vista(S, 'night', 700, 1041, (26, 38, 50), (22, 30, 30), moonpos=(360, 200), r=28, stars=420, amp=30)
    c = S.new(0.86); g = P.ridge(c, 880, 12, 1042, (16, 20, 18), (7, 9, 8), freq=1 / 800)
    P.tent(c, 620, 890, 220, 140, (14, 15, 14)); P.tent(c, 1420, 894, 180, 116, (12, 13, 12))
    P.figure(c, 880, 900, 90, (5, 6, 6), 'bend'); P.figure(c, 1140, 902, 96, (5, 6, 6), 'bend', flip=True); P.figure(c, 1260, 900, 100, (5, 6, 6))
    P.campfire(S, c, 1010, 910, 0.86, s=16, r=300, strength=0.45)
    c, _ = P.fore(S, 1020, 1043, (5, 7, 7), (12, 16, 14), 500, 30)
    S.drift('dust', 1.0, 300, 900, (200, 140, 80), 0.08, v=(2, -7))
    P.imagined(S)
    P.label(S, 'the people did not vanish — they adjusted', 'The people did not vanish', sub='a heavy point for mammoth gave way to a lighter one for bison', y=200)
