# Chapter 9 (opium and China), chapter 10 (1857 and the end of the Company), chapter 11 (how much left India).
import math, random
L = P.EIC; sc = L.sc
ALL1856 = ['bengal', 'circars', 'south', 'doab', 'centre', 'assam', 'sindh', 'punjab', 'awadh']


def asia_route(S, at=None):
    proj, clip = P.imap(S, 100, 18, 30)
    P.region(S, proj, clip, [(68, 24), (74, 34), (80, 30), (88, 27), (92, 22), (87, 20), (80, 8), (73, 16)], P.RED, 0.6)
    c = S.new(0.6); P.mdot(c, proj, 88.36, 22.57, 'Calcutta', size=40, align='r'); P.mdot(c, proj, 113.3, 23.1, 'Canton', size=40)
    route = [proj(88.3, 21.5), proj(90, 15), proj(96, 7), proj(101, 3), proj(105, 8), proj(110, 15), proj(113, 22)]
    return proj, route


def ride(route, speed, i, n):
    def xf(t):
        u = ((t * speed + i / float(n)) % 1.0) * (len(route) - 1); k = int(u); f = u - k
        p, q = route[k], route[min(k + 1, len(route) - 1)]
        return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, 0, 0, 0)
    return xf


@sc(9, None, 1830, cam='in')
def map_1830(S):
    proj, route = asia_route(S)
    P.curve(S, 0.6, route, P.GOLD, 0.5, 5.0, w=6)
    c = S.new(0, at=-1.9, fade=0.8, screen=True)
    P.lgrad(c, 0, 0, 980, 0, [(0, (10, 14, 30), 0.9), (0.7, (10, 14, 30), 0.7), (1, (10, 14, 30), 0.0)]); c.rectangle(0, 0, 980, 1080); c.fill()
    P.col(c, P.RED); c.rectangle(96, 372, 120, 8); c.fill(); P.htext(c, 'अध्याय 9', 96, 440, 42, P.GOLD)
    P.htext(c, 'अफ़ीम और China', 96, 548, 80, P.PAPER, width=800); P.htext(c, 'Calcutta → Canton', 96, 900, 26, (214, 206, 188), bold=False)


@sc(9, 'Company की एक और बड़ी कमाई', 1830, cam='right')
def tea_for_silver(S):
    proj, clip = P.imap(S, 55, 32, 11)
    c = S.new(0.6); P.mdot(c, proj, -0.1, 51.5, 'London', size=40, align='r'); P.mdot(c, proj, 113.3, 23.1, 'China', size=40)
    route = [proj(-2, 50), proj(-12, 38), proj(-18, 15), proj(-5, -12), proj(18, -37), proj(50, -25), proj(75, -5), proj(95, 2), proj(106, 10), proj(113, 22)]
    P.curve(S, 0.6, route, P.SILVER, 0.0, 5.0, w=6)
    for i in range(10):
        c = S.new(0.62); P.coin(c, 0, 0, 14, 'silver', tilt=0.8); S.set(xform=ride(route, 0.07, i, 10))
    c = S.new(0.66); P.stack(c, P.crate, 1300, 1000, 4, 3, 110, rgb=(60, 110, 80), label='TEA')
    P.hlabel(S, 'England को चाय की आदत', 0.0, hold=5)
    P.hlabel(S, 'चाय की क़ीमत: चाँदी', 'चाय की क़ीमत चाँदी में', hold=6, accent=P.SILVER)


@sc(9, 'Company ने इसका हल', 1830, cam='in')
def poppy_to_warehouse(S):
    c = L.land(S, 'day', yh=560, far=(120, 150, 110), gnd=((110, 150, 90), (70, 100, 60)), clouds=0.3)
    for row in range(6):
        c = S.new(0.6 + row * 0.05); y = 640 + row * 70; h = 70 + row * 22
        for i in range(26 - row * 2):
            L.poppy(c, -300 + (2700 / (26 - row * 2)) * i + (row % 2) * 40, y, h, pod=(i + row) % 4 == 0)
        S.set(xform=lambda t, row=row: (0, 0, 0.6 * math.sin(1.1 * t + row), 960, 1200))
    t = 'इंतज़ाम ऐसा था'
    c = S.new(0.3, at=t, fade=1.0); P.lgrad(c, 0, P.Y0, 0, P.Y1, [(0, (90, 70, 56)), (1, (50, 38, 30))]); c.rectangle(P.X0, P.Y0, 2880, 1620); c.fill()
    c = S.new(0.5, at=t, fade=1.0)
    for x in range(-200, 2300, 360):
        P.col(c, (70, 50, 36)); c.rectangle(x, 150, 300, 640); c.fill()
        for k in range(6):
            P.col(c, (110, 80, 56)); c.rectangle(x, 220 + k * 100, 300, 14); c.fill()
            for j in range(6):
                P.col(c, (60, 44, 30)); c.arc(x + 30 + j * 48, 206 + k * 100, 20, 0, 6.2832); c.fill()
    c = S.new(0.75, at=t, fade=1.0)
    P.stack(c, P.crate, 200, 1000, 5, 3, 150, rgb=(120, 84, 50)); P.prow(c, 1200, 1800, 1010, 3, 300, 'farmer', seed=3)
    S.drift('dust', 0.9, 200, 900, (230, 210, 170), 0.15, v=(3, -2))
    P.hlabel(S, 'अफ़ीम', 'अफ़ीम।', hold=3.5, accent=P.RED)
    P.hlabel(S, 'खेती और ख़रीद पर Company का क़ब्ज़ा', 'Company ने अफ़ीम की खेती', hold=5, size=42)
    P.counter(S, 'एक पेटी', 0, 65, 'साठ से पैंसठ किलो', fmt=lambda v: '60–65 किलो' if v > 64 else '%d किलो' % round(v), secs=1.0)
    P.hlabel(S, 'Calcutta में खुली नीलामी', 'Calcutta में इन पेटियों', hold=5)


@sc(9, 'China में अफ़ीम पर पाबंदी', 1830, cam='right')
def clipper_smuggle(S):
    L.coast(S, 'dusk', ys=600, sun=(1500, 560, 40), sea=((70, 80, 120), (20, 30, 60)))
    L.vessel(S, 700, 790, 900, depth=0.72, clipper=True, masts=3, hull=(30, 30, 40), drift=(14, 0))
    for i, x in enumerate((1450, 1650, 1820)):
        c = S.new(0.6); P.boat(c, x, 660 + i * 20, 130, (30, 26, 30), sail=False); P.bob(S, 3, 1.0, 1.2, i, (x, 660))
    c = S.new(0.45); P.ridge(c, 600, 30, 4, (50, 50, 70), freq=1 / 500, bottom=620)
    P.hlabel(S, 'China में अफ़ीम पर पाबंदी', 0.0, hold=4)
    P.hlabel(S, 'नीलामी में ख़रीदार: निजी व्यापारी', 'नीलामी में निजी व्यापारी', hold=5, size=42)
    P.hlabel(S, 'तेज़ जहाज़ · तस्करी', 'तेज़ जहाज़ों में लादते', hold=5)
    P.hlabel(S, 'हाथ Company के साफ़ · कमाई Company की', 'हाथ Company के साफ़', hold=4, accent=P.RED, size=42)


@sc(9, 'अठारह सौ से अठारह सौ अठारह', (1810, 1839, 0.0, 12.0), cam='in')
def chest_counter(S):
    L.coast(S, 'haze', ys=520, far=(150, 140, 120))
    c = S.new(0.7); P.ground(c, 760, (150, 130, 100), (90, 76, 60))
    for k, (at, cols, rows) in enumerate([(0.0, 3, 2), ('अठारह सौ इकतीस तक', 7, 4), ('फिर दुगुनी हो गई', 12, 6)]):
        c = S.new(0.72 + k * 0.01, at=at, fade=0.8); P.stack(c, P.crate, 1000 - cols * 52, 1040, cols, rows, 100, rgb=(120, 84, 50))
    P.counter(S, 'China जाने वाली पेटियाँ · हर साल', 0, 4000, 0.0, fmt=lambda v: '≈ ' + P.inr(round(v, -2)), secs=1.0, hold=None)
    P.counter(S, '1831 तक', 0, 20000, 'अठारह सौ इकतीस तक', fmt=lambda v: '≈ ' + P.inr(round(v, -3)), secs=1.2)
    P.counter(S, '1830 के दशक के अंत तक', 20000, 40000, 'फिर दुगुनी हो गई', fmt=lambda v: '≈ ' + P.inr(round(v, -3)), secs=1.2, src='फिर दुगुनी')


@sc(9, 'अब चाँदी का बहाव China', 1839, cam='right')
def lin_zexu(S):
    proj, route = asia_route(S)
    c = S.new(0.6); P.flow(c, [proj(112, 20), proj(103, 10), proj(95, 9), proj(90, 17)], P.SILVER, w=14, a=0.9, head=40)
    t = 'अठारह सौ उनतालीस में China'
    c = S.new(0.3, at=t, fade=1.0); P.sky(c, P.BSKY['haze'][0], P.BSKY['haze'][1], yh=600)
    c = S.new(0.5, at=t, fade=1.0); P.water(S, c, 560, 760, (90, 120, 130), (60, 90, 100), depth=0.5)
    c = S.new(0.6, at=t, fade=1.0); P.ground(c, 700, (190, 176, 140), (120, 110, 90))
    for x in (300, 800, 1300, 1800):
        P.col(c, (110, 100, 84)); c.rectangle(x - 200, 780, 400, 90); c.fill(); P.col(c, (90, 110, 110)); c.rectangle(x - 186, 790, 372, 70); c.fill()
        P.smoke(S, x, 780, 0.62, n=4, rise=160, r=70, rgb=(236, 236, 236), a=0.45, rate=0.15, at=t)
    c = S.new(0.75, at=t, fade=1.0); P.prow(c, 600, 1300, 1040, 4, 300, 'official', seed=2); P.stack(c, P.crate, 1500, 1040, 3, 2, 110, rgb=(120, 84, 50))
    P.hlabel(S, 'चाँदी का बहाव China में भी पलटा', 0.0, hold=6, accent=P.SILVER, size=44)
    P.hlabel(S, 'Canton · Lin Zexu · 1839', t, hold=5)
    P.counter(S, 'ज़ब्त कर नष्ट की गई पेटियाँ · जून 1839', 0, 20000, 'बीस हज़ार से ज़्यादा', fmt=lambda v: P.inr(round(v, -3)) + '+', secs=1.5)


@sc(9, 'जवाब में Britain ने', 1842, cam='in')
def opium_war(S):
    L.coast(S, 'storm', ys=560, far=(80, 90, 90))
    for i, (x, w) in enumerate([(500, 620), (1200, 520), (1750, 360)]):
        L.vessel(S, x, 760 - i * 40, w, depth=0.7 - i * 0.05, ph=i, hull=(40, 36, 40), sail=(200, 196, 186))
        P.smoke(S, x + w * 0.3, 700 - i * 40, 0.7, n=5, rise=120, r=60, rgb=(210, 210, 210), a=0.5, rate=0.22)
    c = S.new(0.8, at='Nanking की संधि', fade=0.6); P.paper(c, 960, 560, 560, 680, title='Nanking की संधि', sub='अगस्त 1842', lines=6, seal=P.RED, rot=-3, tsize=54)
    P.hlabel(S, 'पहला अफ़ीम युद्ध · 1839–1842', 0.0, hold=6)
    P.hlabel(S, 'China को: हर्जाना · 5 बंदरगाह · Hong Kong', 'Nanking की संधि', hold=8, size=42, accent=P.RED)


@sc(9, 'भारत के लिए इसका मतलब', 1850, cam='right')
def opium_share(S):
    P.ipanel(S)
    L.hbars(S, [('भारत के निर्यात में · 1840 का दशक', '≈ 40%', 40, 'चालीस percent', P.RED), ('सरकारी आमदनी में · 1800 के आसपास', '< 5%', 5, 'पाँच percent से कम', P.GOLD),
                ('सरकारी आमदनी में · सदी के अंत तक', '≈ 17%', 17, 'सत्रह percent', P.RED)], title='अफ़ीम का हिस्सा', y=330, lab=560, x=700, w=760)


@sc(9, 'पूरा चक्कर अब ऐसा था', 1850, cam='in')
def opium_loop(S):
    P.ipanel(S)
    pts = [(960, 190), (1520, 330), (1700, 640), (1350, 900), (570, 900), (220, 640), (400, 330)]
    names = [('किसान से लगान', 'भारत के किसान से'), ('खेत में अफ़ीम', 'भारत के खेत में'), ('अफ़ीम China में', 'अफ़ीम China में'), ('China की चाँदी', 'China की चाँदी से'),
             ('चाय', 'China की चाँदी से चाय'), ('London', 'चाय London में'), ('shareholders', 'मुनाफ़ा, shareholders')]
    for i, ((x, y), (s, at)) in enumerate(zip(pts, names)):
        if i:
            px, py = pts[i - 1]; P.harrow(S, px + (x - px) * 0.25, py + (y - py) * 0.25, px + (x - px) * 0.72, py + (y - py) * 0.72, at=at, w=7)
        c = S.new(0.6, at=at, fade=0.4); w = P.htext(c, s, 0, 0, 44, measure=True)[0]
        P.rrect(c, x - w / 2 - 24, y - 56, w + 48, 80, 14); P.col(c, P.PAPER); c.fill(); P.htext(c, s, x, y, 44, P.RED if i == 6 else P.INK, align='c', shadow=0)


# ---------------- Chapter 10 ----------------
@sc(10, None, 1856, cam='in')
def map_1856(S):
    L.chmap(S, 10, 'बग़ावत, और Company का अंत', regs=ALL1856, dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['delhi'] + ('दिल्ली', 'r'), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')],
            note='1856: हिंदुस्तान का बड़ा हिस्सा Company के क़ब्ज़े में (नक़्शा अंदाज़न)')


@sc(10, 'रियासतों में, क्योंकि', 1856, cam='right')
def lapse(S):
    P.room(S, (120, 60, 50), (80, 40, 36), yf=780)
    c = S.new(0.5)
    for x in (300, 1620):
        P.column(c, x, 780, 70, 640, (214, 190, 150), seed=x)
    P.col(c, (226, 190, 110)); P.rrect(c, 760, 330, 400, 460, 30); c.fill(); P.col(c, (110, 40, 40)); P.rrect(c, 800, 380, 320, 330, 20); c.fill()
    P.col(c, (196, 160, 90)); c.rectangle(720, 780, 480, 50); c.fill()
    for k, (nm, at) in enumerate([('सतारा', 'सतारा, नागपुर'), ('नागपुर', 'सतारा, नागपुर'), ('झाँसी', 'झाँसी, इसी तरह'), ('अवध · 1856', 'अवध को')]):
        c = S.new(0.7, at=at, fade=0.4); x = 260 + k * 470
        P.paper(c, x, 940, 300, 210, title=nm, lines=2, rot=(-1) ** k * 4, tsize=46, stamp='Company')
    P.hlabel(S, 'Doctrine of Lapse', 'Doctrine of Lapse', sub='गोद लिया बेटा वारिस नहीं माना गया', hold=6)


@sc(10, 'और फ़ौज में', 1857, cam='in')
def cartridges(S):
    P.room(S, (90, 76, 64), (60, 50, 40), yf=760, window=(1500, 160, 260, 320, (20, 28, 60)))
    c = S.new(0.55)
    for i in range(14):
        x = 120 + i * 60; P.line(c, [(x, 760), (x + 10, 320)], (90, 60, 40), 10); P.line(c, [(x + 10, 320), (x + 12, 280)], (190, 190, 190), 4)
    c = S.new(0.65); P.col(c, (110, 80, 50)); c.rectangle(1050, 700, 520, 180); c.fill()
    for i in range(10):
        P.col(c, (226, 214, 190)); P.rrect(c, 1080 + i * 48, 620, 30, 110, 10); c.fill()
    P.candle(S, c, 980, 700, 110, 0.65, r=420)
    P.counter(S, 'Company की फ़ौज · 1857', 0, 300000, 'तीन लाख भारतीय सिपाही', fmt=lambda v: P.inr(round(v, -3)) + ' भारतीय', secs=1.5, src='और 40–50 हज़ार British सैनिक')
    P.hlabel(S, 'Enfield राइफ़ल · 1857', 'नई Enfield राइफ़ल', sub='ख़बर फैली: कारतूसों पर गाय और सूअर की चर्बी', hold=7)
    P.hlabel(S, 'अहम था: सिपाहियों का यक़ीन', 'सिपाहियों ने इस पर यक़ीन', hold=5, size=44)


@sc(10, 'दस मई अठारह सौ सत्तावन', 1857, cam='left')
def meerut_delhi(S):
    c = L.land(S, 'dusk', yh=620, gnd=((120, 100, 76), (60, 50, 40)), sun=(1600, 580, 40))
    for x in (1300, 1700):
        S.glow(x, 600, 260, (255, 140, 60), 0.4, strength=0.6, flicker=0.4, rate=1.5)
    P.smoke(S, 1500, 580, 0.42, n=6, rise=260, r=90, rgb=(90, 80, 80), a=0.45, rate=0.08)
    c = S.new(0.75)
    for i in range(8):
        P.pfig(c, 0, 0, 220, 'sepoy'); S.set(xform=lambda t, i=i: (200 + i * 90 - 30 * t, 960 + 3 * math.sin(4 * t + i), 0, 0, 0)); c = S.new(0.75)
    t = 'दिल्ली में उन्होंने'
    c = S.new(0.35, at=t, fade=1.0); P.sky(c, P.BSKY['dawn'][0], P.BSKY['dawn'][1], yh=700)
    c = S.new(0.6, at=t, fade=1.0); P.ground(c, 760, (150, 120, 90), (90, 70, 56)); P.citywall(c, -300, 2300, 760, 260, (176, 80, 60), seed=4, towers=7, gate=960)
    for x in (600, 960, 1320):
        P.col(c, (236, 226, 210)); c.arc(x, 460, 60, 3.1416, 6.2832); c.fill()
    P.hlabel(S, 'मेरठ · 10 मई 1857', 0.0, sub='सिपाहियों की बग़ावत · दिल्ली की तरफ़', hold=6)
    P.hlabel(S, 'दिल्ली · बहादुर शाह ज़फ़र', t, sub='81 साल · हिंदुस्तान के बादशाह घोषित', hold=7)


@sc(10, 'बग़ावत कानपुर, लखनऊ', (1857, 1858, 0.0, 18.0), cam='in')
def revolt_map(S):
    proj, clip = L.imapx(S, regs=ALL1856, lon0=79.5, lat0=26.0, k=72, names=False)
    for nm, lab, at in [('kanpur', 'कानपुर', 0.0), ('lucknow', 'लखनऊ · मार्च 1858', 'मार्च अठारह सौ अट्ठावन'), ('jhansi', 'झाँसी · 17 जून 1858', 'सत्रह जून'),
                        ('delhi', 'दिल्ली · सितंबर 1857', 'सितंबर अठारह सौ सत्तावन'), ('gwalior', 'ग्वालियर', 'ग्वालियर में'), ('meerut', 'मेरठ', 0.0)]:
        c = S.new(0.6, at=at, fade=0.4); x, y = P.mdot(c, proj, *L.DOT[nm], name=lab, size=36, r=11)
        S.glow(x, y, 120, (255, 120, 60), 0.6, strength=0.6, flicker=0.4, rate=1.5)
    P.hlabel(S, 'रानी लक्ष्मीबाई · 17 जून 1858', 'सत्रह जून', hold=5)
    P.hlabel(S, 'दोनों तरफ़ से बहुत ख़ून बहा', 'दोनों तरफ़ से बहुत', hold=4)


@sc(10, 'बग़ावत दबा दी गई', 1858, cam='right')
def to_london(S):
    P.bsky(S, 'london', yh=760, clouds=0.4)
    c = S.new(0.5); P.house(c, 960, 800, 1200, 300, (176, 160, 130), floors=3, bays=13, roof='flat', door=False)
    for sx in (-0.42, 0.42):
        P.col(c, (160, 146, 118)); c.rectangle(960 + sx * 1200 - 50, 380, 100, 420); c.fill(); P.fillp(c, [(960 + sx * 1200 - 56, 380), (960 + sx * 1200, 300), (960 + sx * 1200 + 56, 380)], (110, 96, 80))
    c = S.new(0.7); P.ground(c, 800, (70, 66, 70), (34, 32, 38))
    S.drift('mist', 0.8, 600, 1000, (210, 210, 220), 0.3, v=(10, 0))
    P.hlabel(S, 'London · 1858', 0.0, sub='एक company इतना बड़ा मुल्क नहीं चलाएगी', hold=8)


@sc(10, 'दो अगस्त अठारह सौ अट्ठावन', 1858, cam='in')
def crown_takeover(S):
    proj, clip = L.imapx(S, regs=ALL1856, lon0=86, lat0=22, k=40, names=False)
    c = S.new(0.55, at='Crown के नाम', fade=1.5); c.save(); clip(c); P.col(c, (70, 96, 176), 0.85)
    for r in ALL1856:
        P.blob(c, [proj(*p) for p in P.REGIONS[r]], (70, 96, 176), 0.85, tension=0.35)
    c.restore()
    c = S.new(0.65); P.paper(c, 1450, 520, 560, 700, title='Government of India Act', sub='2 अगस्त 1858', lines=6, seal=P.RED, rot=4, tsize=46)
    P.hlabel(S, 'Company का सब कुछ: British Crown का', 'Crown के नाम', hold=6, size=44)
    P.hlabel(S, 'Secretary of State + 15 की Council', 'Secretary of State', hold=5, size=42)
    P.hlabel(S, 'Viceroy · Lord Canning', 'पहले Viceroy बने', hold=5)
    c = S.new(0, screen=True); P.htext(c, 'नीला: British Crown का इलाक़ा (नक़्शा अंदाज़न)', 96, 640, 26, P.PAPER, bold=False)


@sc(10, 'एक नवंबर अठारह सौ अट्ठावन', 1874, cam='left')
def proclamation(S):
    c = L.land(S, 'day', yh=620, gnd=((190, 176, 140), (130, 116, 90)), clouds=0.3)
    c = S.new(0.6); P.col(c, (150, 110, 80)); c.rectangle(760, 640, 400, 120); c.fill(); P.pfig(c, 960, 640, 230, 'coat'); P.paper(c, 1040, 540, 90, 120, lines=4)
    c = S.new(0.78); P.prow(c, -200, 2100, 1040, 13, 280, 'farmer', seed=5)
    t = 'Company काग़ज़ों पर'
    c = S.new(0.3, at=t, fade=1.0); P.lgrad(c, 0, P.Y0, 0, P.Y1, [(0, (60, 54, 50)), (1, (40, 36, 34))]); c.rectangle(P.X0, P.Y0, 2880, 1620); c.fill()
    c = S.new(0.6, at=t, fade=1.0); P.col(c, (70, 46, 30)); c.rectangle(700, 200, 520, 800); c.fill(); P.col(c, (50, 32, 22)); c.rectangle(740, 240, 440, 720); c.fill()
    P.col(c, P.GOLD); c.arc(1130, 620, 16, 0, 6.2832); c.fill(); P.rrect(c, 760, 300, 400, 90, 8); P.col(c, (120, 110, 90)); c.fill(); P.htext(c, 'East India Company', 960, 360, 40, (60, 50, 40), align='c', shadow=0)
    S.drift('dust', 0.9, 100, 1000, (220, 210, 190), 0.25, v=(3, -2))
    P.hlabel(S, '1 नवंबर 1858', 0.0, sub='रानी Victoria का ऐलान · Company का राज ख़त्म', hold=7)
    P.hlabel(S, '1 जून 1874: Company भंग', 'एक जून अठारह सौ चौहत्तर', sub='1600 → 1874', hold=7, accent=P.RED)


@sc(10, 'लेकिन व्यवस्था ख़त्म', 1874, cam='in')
def same_table(S):
    L.taxtable(S, 'मालिक: British Crown', 'day')
    P.hlabel(S, 'मालिक बदला · लगान वही', 0.0, hold=6, accent=P.RED)


# ---------------- Chapter 11 ----------------
@sc(11, None, (1858, 1938, 0.0, 6.0), cam='in')
def map_raj(S):
    L.chmap(S, 11, 'कुल कितना गया?', regs=ALL1856, crown=True, note='नीला: British राज (नक़्शा अंदाज़न)')


@sc(11, 'ये अनुमान अर्थशास्त्री', 1938, cam='right')
def patnaik_desk(S):
    P.desk(S, (80, 56, 40))
    c = S.new(0.6)
    for k in range(6):
        P.ledger(c, 360, 860 - k * 70, 420, 60, rot=(-1) ** k * 3)
    P.col(c, (0, 0, 0), 0.35); P.rrect(c, 1020, 230, 560, 680, 10); c.fill(); P.col(c, (150, 40, 40)); P.rrect(c, 1000, 210, 560, 680, 10); c.fill()
    P.col(c, P.GOLD); c.set_line_width(4); P.rrect(c, 1030, 240, 500, 620, 6); c.stroke(); P.text(c, 'Agrarian and', 1280, 440, 50, P.GOLD, 1, align='c', bold=True); P.text(c, 'Other Histories', 1280, 510, 50, P.GOLD, 1, align='c', bold=True)
    P.text(c, 'Columbia University Press · 2018', 1280, 760, 26, P.PAPER, 1, align='c')
    c = S.new(0.6); P.candle(S, c, 1720, 360, 130, 0.6, r=440)
    P.hlabel(S, 'Utsa Patnaik', 0.0, sub='अर्थशास्त्री · JNU', hold=6)
    P.counter(S, 'भारत से गई दौलत · 1765–1938', 0, 45, 'Columbia University Press', fmt=lambda v: '$%d ट्रिलियन' % round(v), est=True, src='Utsa Patnaik का अनुमान', secs=2.0)


@sc(11, 'ये सिर्फ़ East India Company', 1938, cam='in')
def two_eras(S):
    P.ipanel(S)
    P.big(S, '1765 से 1938 तक', 960, 230, 64, P.PAPER)
    c = S.new(0.6, at='Company के तिरानवे साल', fade=0.6); P.rrect(c, 200, 420, 1520 * 93 / 173, 160, 14); P.col(c, P.RED); c.fill(); P.htext(c, 'Company · 93 साल', 230, 525, 52, P.PAPER, shadow=0)
    c = S.new(0.6, at='British राज के अस्सी साल', fade=0.6); P.rrect(c, 200 + 1520 * 93 / 173 + 8, 420, 1520 * 80 / 173 - 8, 160, 14); P.col(c, (70, 96, 176)); c.fill(); P.htext(c, 'British राज · 80 साल', 1700, 525, 52, P.PAPER, align='r', shadow=0)
    c = S.new(0.6); P.htext(c, '1765', 200, 650, 36, P.GOLD); P.htext(c, '1858', 200 + 1520 * 93 / 173, 650, 36, P.GOLD, align='c'); P.htext(c, '1938', 1720, 650, 36, P.GOLD, align='r')


@sc(11, 'Patnaik का तरीक़ा ऐसा', 1900, cam='right')
def export_surplus(S):
    proj, clip = P.imap(S, 40, 30, 13.5)
    P.region(S, proj, clip, [(68, 24), (74, 34), (80, 30), (88, 27), (92, 22), (87, 20), (80, 8), (73, 16)], (70, 96, 176), 0.7)
    out = [proj(73, 18), proj(60, 5), proj(45, -15), proj(20, -38), proj(-15, -10), proj(-20, 20), proj(-5, 48)]
    for i in range(6):
        c = S.new(0.62); P.ship(c, 0, 0, 80); S.set(xform=ride(out, 0.05, i, 6))
    c = S.new(0.62, at='ये कमाई London में', fade=0.6); x, y = proj(-0.1, 51.5); P.chest(c, x, y + 90, 170, fill='gold'); P.htext(c, 'London', x, y - 60, 40, P.PAPER, align='c')
    P.hlabel(S, 'Export surplus', 'export surplus', sub='बेचा ज़्यादा, ख़रीदा कम', hold=6)
    P.hlabel(S, 'Patnaik: कमाई London में रख ली गई', 'ये कमाई London में', sub='उत्पादकों को भुगतान भारत के ही tax से', hold=8, size=42, accent=P.RED)


@sc(11, 'Company के दौर में ये सीधे', 1880, cam='in')
def council_bills(S):
    P.ipanel(S)
    L.chain(S, [('London में सोना-चाँदी', 'ख़रीदार देता है', 'बाहर के ख़रीदार London में', L.ic_goldcoins, P.GOLD), ('Council Bill', 'एक ख़ास काग़ज़', 'जिसे Council Bill', L.ic_scroll, P.RED),
                ('भारत में रुपये', 'भारत के ख़ज़ाने से', 'भारत में उस काग़ज़ के बदले', L.ic_silver, P.GREEN), ('सोना London में रहा', None, 'सोना London में रह जाता', L.ic_gold, P.RED)],
            title='1858 के बाद: Council Bills', h=420, tsize=34)
    P.hlabel(S, '1765–1858: लगान से माल ख़रीदा', 0.0, hold=8, size=42)


@sc(11, 'Patnaik ने इस पूरे दौर', 1938, cam='right')
def compounding(S):
    P.ipanel(S)
    c = S.new(0.6); P.axes(c, 200, 300, 1100, 560, rgb=(200, 200, 220))
    pts = [(200 + 1100 * i / 60, 860 - 540 * (1.05 ** (i * 4.2) - 1) / (1.05 ** 252 - 1) ** 0.42 ** 0) for i in range(61)]
    pts = [(200 + 1100 * u, 860 - 540 * ((math.exp(3.2 * u) - 1) / (math.exp(3.2) - 1))) for u in [i / 60 for i in range(61)]]
    P.curve(S, 0.6, pts, P.GOLD, 'पाँच percent सालाना ब्याज', 'दो हज़ार सोलह तक', w=8)
    for k, (nm, at) in enumerate([('हिस्सा 1', 'चार हिस्सों में'), ('हिस्सा 2', 'चार हिस्सों में'), ('हिस्सा 3', 'हर हिस्से का'), ('हिस्सा 4', 'हर हिस्से का')]):
        c = S.new(0.6, at=at, fade=0.4); P.rrect(c, 220 + k * 140, 800 - k * 20, 120, 50 + k * 20, 6); P.col(c, P.RED); c.fill()
    c = S.new(0.6); P.htext(c, '1765', 200, 910, 30, P.PAPER); P.htext(c, '2016', 1300, 910, 30, P.PAPER, align='r')
    P.counter(S, '5% ब्याज जोड़कर, 2016 तक', 0, 9.2, 'नौ दशमलव दो', fmt=lambda v: '£%.1f ट्रिलियन' % v, est=True, secs=2.0, x=1340, y=260, w=520)
    P.counter(S, 'dollar में', 0, 45, 'क़रीब पैंतालीस trillion', fmt=lambda v: '≈ $%d ट्रिलियन' % round(v), est=True, secs=1.5, x=1340, w=520)


@sc(11, 'यहाँ एक बात ध्यान से', 2016, cam='in')
def one_rupee(S):
    P.ipanel(S)
    c = S.new(0.6); P.coin(c, 330, 420, 60, 'silver', tilt=0.9); P.htext(c, '₹1', 330, 540, 50, P.PAPER, align='c')
    for k in range(18):
        c = S.new(0.62, at=1.0 + k * 0.6, fade=0.4); P.coinpile(c, 650 + k * 62, 860, 60, 40 + k * k * 1.6, n=6 + k * 3, r=14, seed=k)
    P.counter(S, '5% चक्रवृद्धि ब्याज · 150 साल', 1, 1500, 'डेढ़ सौ साल में', fmt=lambda v: '₹1 → ₹' + P.inr(v) + ('+' if v > 1499 else ''), secs=3.0)
    P.hlabel(S, 'इस आँकड़े का बड़ा हिस्सा: ब्याज', 'बहुत बड़ा हिस्सा ब्याज', hold=6, accent=P.RED)
    P.hlabel(S, 'Patnaik का तर्क: पैसा भारत में लगता तो बढ़ता', 'Patnaik का तर्क है', hold=6, size=40)


@sc(11, 'अब दूसरी तरफ़', 1938, cam='left')
def roy_one(S):
    P.ipanel(S)
    P.big(S, 'दूसरी तरफ़: Tirthankar Roy', 960, 190, 60, P.PAPER)
    P.card(S, 960, 520, 1200, 330, 'बाहर गए बहुत से भुगतान किसी सेवा के बदले थे', 'जैसे क़र्ज़ का ब्याज और तनख़्वाहें · Roy: Home Charges शायद ही कभी कुल आमदनी के 1% से ऊपर', at='एक: बाहर जाने वाले', icon=None, big='आपत्ति 1', tsize=42)


@sc(11, 'दो: ये मान लेना', 1938, cam='right')
def roy_two_three(S):
    P.ipanel(S)
    P.card(S, 520, 520, 760, 380, '"भारत में रहता तो तरक़्क़ी में लगता", ये साबित नहीं', 'K. N. Chaudhuri ने 1968 में ही उठाई थी', at=0.0, big='आपत्ति 2', tsize=38)
    P.card(S, 1400, 520, 760, 380, 'जो नापा गया उसकी साफ़ परिभाषा नहीं, इसलिए परखा नहीं जा सकता', 'Tirthankar Roy', at='तीन: Roy के मुताबिक़', big='आपत्ति 3', tsize=38, accent=P.GOLD)


@sc(11, 'तो सच क्या है', 1938, cam='in')
def balanced(S):
    P.ipanel(S)
    (lx, ly), (rx, ry) = L.scale(S, 960, 300, 900, tilt=0, sway=0.8)
    c = S.new(0.62); P.paper(c, lx, ly + 90, 220, 150, title='Patnaik', lines=2, tsize=36); P.paper(c, rx, ry + 90, 220, 150, title='Roy', lines=2, tsize=36)
    P.hlabel(S, 'कोई एक पक्का आँकड़ा नहीं', 0.0, hold=6)
    P.hlabel(S, '$45 ट्रिलियन = एक अनुमान', 'पैंतालीस trillion dollar एक अनुमान', sub='तरीक़ा बदलिए, आँकड़ा बदल जाएगा', hold=8, accent=P.RED)


@sc(11, 'लेकिन कुछ बातों पर बहस नहीं', 1950, cam='right')
def undisputed(S):
    P.ipanel(S)
    L.chain(S, [('100 नावों में ख़ज़ाना', '1757', 'Plassey के बाद बंगाल', L.ic_chestbox, P.GOLD), ('भारत का माल, भारत के लगान से', '1765 के बाद', 'सत्रह सौ पैंसठ के बाद Company', L.ic_cloth, P.RED),
                ('अकाल में लगान बढ़ा', '1770', 'अकाल के बीच लगान', L.ic_farmer, P.RED)], title='जिन पर बहस नहीं', y=470, h=380, tsize=34)
    P.counter(S, 'दुनिया की कमाई में भारत', 24, 4, 'Maddison के अनुमान में', fmt=lambda v: '1700: ~24%% → 1950: ~%d%%' % round(v), est=True, secs=3.0, x=430, y=760, w=1060, src='Angus Maddison · बाक़ी दुनिया में कारख़ाने भी लगे')


@sc(11, 'शुरुआत एक charter से', 1765, cam='in')
def two_pictures(S):
    L.coast(S, 'gold', ys=560, sun=(960, 300))
    c = S.new(0.75); P.ground(c, 800, (150, 116, 80), (80, 60, 44))
    P.chest(c, 420, 1000, 300, fill='silver'); P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62), 140, 1000, 2, 2, 110)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62), 1300, 1000, 4, 3, 110)
    c = S.new(0.76); P.line(c, [(960, 620), (960, 1100)], P.PAPER, 4)
    L.vessel(S, 1500, 650, 360, depth=0.55, drift=(-4, 0))
    P.hlabel(S, '1608: चाँदी देकर कपड़ा', 0.0, x=96, y=300, hold=14)
    P.hlabel(S, '1765 के बाद: बिना चाँदी', 'बिना चाँदी दिए', x=1060, y=300, hold=10, accent=P.RED)


@sc(11, 'कितना गया, इस पर', 1938, cam='out')
def ending(S):
    proj, clip = P.imap(S, 60, 20, 14, sea=((24, 40, 80), (12, 20, 46)), land=((150, 130, 100), (110, 96, 76)))
    route = [proj(73, 19), proj(60, 5), proj(45, -15), proj(20, -38)]
    for i in range(8):
        c = S.new(0.62); P.coin(c, 0, 0, 12, 'gold', tilt=0.8); S.set(xform=ride(route, 0.05, i, 8))
    L.rows(S, [('कितना गया: बहस जारी है', None, 0.0, P.PAPER), ('कैसे गया: अब आप जानते हैं', None, 'कैसे गया', P.GOLD)], y=380, step=150, size=70)
    c = S.new(0, at='ये था Dimeline', fade=0.8, screen=True); P.htext(c, 'Dimeline', 960, 860, 110, P.GOLD, align='c')
