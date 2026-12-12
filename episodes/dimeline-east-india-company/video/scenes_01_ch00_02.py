# Cold open, chapter 1 (the charter) and chapter 2 (the factories).
import math, random
L = P.EIC; sc = L.sc


@sc(0, None, 1803, cam='in')
def london_office(S):
    P.bsky(S, 'london', yh=760, clouds=0.35)
    c = S.new(0.45)
    for i, (x, w, h, col_) in enumerate([(-200, 420, 520, (96, 86, 84)), (260, 360, 610, (110, 96, 90)), (1500, 400, 640, (104, 92, 88)), (1930, 420, 540, (92, 84, 84))]):
        P.house(c, x, 900, w, h, col_, floors=4, bays=4, roof='hip', lit=0.25, seed=i)
    c = S.new(0.6)
    P.house(c, 620, 910, 440, 700, (124, 104, 96), floors=4, bays=4, roof='flat', lit=0.2, seed=7)
    P.house(c, 1300, 910, 440, 730, (118, 100, 94), floors=4, bays=4, roof='flat', lit=0.2, seed=8)
    P.house(c, 960, 910, 250, 560, (176, 150, 120), floors=3, bays=5, roof='gable', lit=0.7, seed=5)      # the narrow office: five windows wide
    c = S.new(0.8); P.ground(c, 905, (58, 54, 60), (30, 28, 34))
    for x in (420, 1500):
        P.line(c, [(x, 905), (x, 700)], (30, 30, 36), 7); P.col(c, (255, 214, 140)); c.arc(x, 690, 13, 0, 6.2832); c.fill()
        S.glow(x, 690, 190, (255, 190, 100), 0.8, strength=0.5, flicker=0.25, rate=1.6)
    S.drift('mist', 0.9, 700, 1000, (200, 200, 210), 0.22, v=(9, 0))
    c = S.new(0.5, at='और इसी दफ़्तर से', fade=2.0)
    P.army(c, -300, 2200, 800, 1040, 5, 60, 96, (176, 52, 46), seed=2)
    P.hlabel(S, 'London', 0.2, sub='Company का दफ़्तर: पाँच खिड़कियों जितना चौड़ा', hold=6)
    P.hlabel(S, 'सिर्फ़ 35 permanent employees', 'सिर्फ़ पैंतीस', hold=4.5)
    P.counter(S, 'Company की अपनी फ़ौज · 1803', 0, 260000, 'दो लाख साठ हज़ार', fmt=lambda v: P.inr(v) + ' सैनिक', secs=2.0)


@sc(0, 'ये कोई देश नहीं था', 1803, cam='right')
def boardroom(S):
    P.room(S, (86, 62, 54), (56, 38, 30), yf=760, window=(1380, 200, 300, 380, (150, 160, 180)))
    c = S.new(0.6)
    P.col(c, (70, 44, 30)); P.rrect(c, 300, 690, 1320, 110, 18); c.fill(); P.col(c, (50, 30, 22)); c.rectangle(340, 800, 40, 190); c.fill(); c.rectangle(1540, 800, 40, 190); c.fill()
    P.ledger(c, 760, 690, 300, 70); P.coinpile(c, 1150, 700, 200, 70, n=60, r=10, kind='gold'); P.paper(c, 520, 696, 150, 60, lines=3, rot=-4)
    P.candle(S, c, 960, 690, 110, 0.6, r=360)
    c = S.new(0.85)
    P.prow(c, 330, 1600, 1040, 6, 400, 'coat', seed=3, back=True, rgb=(60, 46, 60))
    P.hlabel(S, 'East India Company', 'नाम था East India Company', sub='एक company · shareholders · हर साल मुनाफ़ा', hold=5)


@sc(0, 'इस company ने भारत में', 1765, cam='in')
def four_steps(S):
    P.ipanel(S)
    L.chain(S, [('व्यापार', None, 'व्यापार से शुरुआत', L.ic_ship, P.GREEN), ('क़िले', None, 'फिर क़िले बनाए', L.ic_fort, P.GOLD),
                ('फ़ौज', None, 'फिर फ़ौज खड़ी की', L.ic_sepoys, P.RED), ('दीवानी: पूरा tax', None, 'और फिर एक दिन', L.ic_scroll, P.RED)], tsize=44)


@sc(0, 'अंग्रेज़ी में एक शब्द है', 1765, cam='left')
def loot_word(S):
    P.desk(S, (80, 52, 36))
    c = S.new(0.6); P.paper(c, 960, 560, 1150, 760, lines=14, rot=-2)
    c = S.new(0.62); c.save(); c.translate(960, 560); c.rotate(-0.035)
    P.col(c, P.GOLD, 0.45); c.rectangle(-420, -150, 840, 150); c.fill()
    P.text(c, 'loot', -400, -40, 130, (50, 30, 20), 1, bold=True); P.text(c, 'noun, verb', -60, -50, 40, (90, 60, 40), 1, italic=True)
    c.restore()
    c = S.new(0.6); P.candle(S, c, 1640, 420, 130, 0.6, r=420)
    P.big(S, 'लूट', 1250, 620, 150, P.RED, at='ये हिंदुस्तानी का शब्द है', depth=0.64)
    P.hlabel(S, 'loot = लूट', 'ये हिंदुस्तानी का शब्द है', sub='अंग्रेज़ी में पहुँचे सबसे पहले भारतीय शब्दों में से एक', hold=5)


@sc(0, 'तो असल में कितना', 1938, cam='in')
def scale_question(S):
    P.ipanel(S)
    (lx, ly), (rx, ry) = L.scale(S, 960, 330, 900, tilt=-2)
    P.big(S, '$45 ट्रिलियन', lx + 20, ly + 170, 84, P.GOLD, at='पैंतालीस trillion dollar')
    P.big(S, 'हिसाब ही ग़लत?', rx - 20, ry + 170, 70, P.RED, at='दूसरे अर्थशास्त्री कहते हैं')
    P.counter(S, 'भारत से गई दौलत · 1765–1938', 0, 45, 'पैंतालीस trillion dollar', fmt=lambda v: '$%d ट्रिलियन' % round(v), est=True, src='Utsa Patnaik का अनुमान · इस पर बहस जारी है')


@sc(0, 'लेकिन उससे पहले', 1600, cam='right')
def follow_money(S):
    proj, clip = P.imap(S, 40, 30, 13.5)
    P.region(S, proj, clip, [(68, 24), (74, 34), (80, 30), (88, 27), (92, 22), (87, 20), (80, 8), (73, 16)], P.RED, 0.55)
    a, b = proj(88.3, 22.5), proj(-0.1, 51.5)
    route = [proj(88, 21), proj(82, 6), proj(60, -8), proj(42, -26), proj(18, -36), proj(-8, -10), proj(-18, 18), proj(-10, 44), b]
    P.curve(S, 0.6, route, P.GOLD, 0.0, 6.0, w=6)
    for i in range(9):
        c = S.new(0.62); P.coin(c, 0, 0, 16, 'silver', tilt=0.8)
        def xf(t, i=i, route=route):
            u = ((t * 0.07 + i / 9.0) % 1.0) * (len(route) - 1); k = int(u); f = u - k
            p, q = route[k], route[min(k + 1, len(route) - 1)]
            return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, 0, 0, 0)
        S.set(xform=xf)
    c = S.new(0.6); P.mdot(c, proj, 88.36, 22.57, 'भारत', size=40); P.mdot(c, proj, -0.1, 51.5, 'London', size=40, align='r')
    L.rows(S, [('किसने लिया', None, 'किसने लिया', P.PAPER), ('कितना लिया', None, 'कितना लिया', P.GOLD), ('कैसे लिया', None, 'और कैसे लिया', P.RED)], y=250, step=120, x=1500, size=66)
    c = S.new(0, at='अगर आपको इतिहास', fade=0.5, screen=True)
    P.rrect(c, 96, 860, 620, 84, 12); P.col(c, P.RED); c.fill(); P.htext(c, 'Dimeline को subscribe करें', 126, 916, 40, P.PAPER, shadow=0)


# ---------------- Chapter 1 ----------------
@sc(1, None, 1600, cam='in')
def map_1600(S):
    L.chmap(S, 1, 'एक charter, और कुछ व्यापारी', note='1600: Company का इलाक़ा शून्य · हिंदुस्तान पर मुग़लों का राज')


@sc(1, 'England की रानी', 1600, cam='right')
def charter(S):
    P.desk(S, (74, 46, 34))
    c = S.new(0.6); P.paper(c, 900, 560, 980, 700, title='शाही Charter', sub='31 दिसंबर 1600', lines=9, seal=P.RED, rot=2, tsize=64)
    c = S.new(0.66); P.line(c, [(1500, 880), (1700, 300)], (240, 236, 224), 10); P.fillp(c, [(1700, 300), (1760, 180), (1640, 250)], (240, 236, 224)); P.col(c, (30, 30, 40)); c.arc(1470, 930, 46, 0, 6.2832); c.fill()
    c = S.new(0.6); P.candle(S, c, 250, 420, 140, 0.6, r=460)
    P.hlabel(S, '31 दिसंबर 1600', 0.0, sub='रानी Elizabeth प्रथम का charter', hold=6)
    P.hlabel(S, 'Earl of Cumberland + 218 लोग', 'अर्ज़ी देने वालों में', sub='ज़्यादातर London के व्यापारी', hold=6)


@sc(1, 'Company का पूरा नाम', 1600, cam='left')
def london_dock(S):
    L.coast(S, 'london', ys=640, sea=((70, 96, 110), (30, 44, 56)), clouds=0.4)
    c = S.new(0.45); P.skyline(c, -400, 2400, 640, 150, (70, 74, 86), seed=3)
    L.vessel(S, 520, 700, 520, depth=0.6, ph=1)
    c = S.new(0.8); P.ground(c, 860, (84, 70, 58), (40, 32, 28))
    P.house(c, 1560, 862, 620, 420, (120, 92, 76), floors=3, bays=5, roof='gable', lit=0.3, seed=2)
    P.stack(c, P.crate, 640, 870, 5, 3, 84); P.stack(c, P.crate, 1090, 866, 3, 2, 70, rgb=(110, 84, 60))
    P.prow(c, 250, 600, 1010, 3, 300, 'coat', seed=6, rgb=(70, 60, 80))
    P.hlabel(S, 'Governor and Company of Merchants of London', 'Governor and Company', sub='Trading into the East-Indies', hold=7, size=38)
    P.counter(S, 'शुरुआती पूँजी', 0, 68000, 'शुरुआती पूँजी', fmt=lambda v: '≈ £' + P.inr(round(v, -3)), secs=2.0)


@sc(1, 'सोलह सौ एक में पहला सफ़र', 1601, cam='right')
def red_dragon(S):
    L.coast(S, 'day', ys=640, sun=(1500, 260), clouds=0.35)
    L.vessel(S, 860, 760, 900, depth=0.7, hull=(120, 44, 36), drift=(5, 0))
    L.vessel(S, 1700, 668, 220, depth=0.5, ph=2, drift=(2, 0))
    P.hlabel(S, '1601 · पहला सफ़र', 0.0, sub='कमान: James Lancaster', hold=5)
    P.hlabel(S, 'जहाज़: Red Dragon', 'जहाज़ का नाम था', hold=5)


@sc(1, 'भारत तक पहुँचने में', 1608, cam='in')
def surat_harbour(S):
    L.coast(S, 'haze', ys=620, sun=(420, 250), far=(170, 150, 110))
    c = S.new(0.45); P.citywall(c, 900, 2300, 622, 60, (206, 180, 130), seed=2, towers=7)
    for x in (1100, 1380, 1720):
        P.col(c, (226, 200, 150)); c.arc(x, 560, 46, 3.1416, 6.2832); c.fill(); c.rectangle(x - 46, 560, 92, 20); c.fill(); P.line(c, [(x, 514), (x, 486)], (226, 200, 150), 4)
    for x in (1000, 1560, 1900):
        P.palm(c, x, 624, 130, (60, 90, 50), seed=x)
    L.vessel(S, 560, 760, 760, depth=0.7)
    for i, (x, y) in enumerate([(1250, 700), (1500, 730), (1150, 800)]):
        c = S.new(0.65); P.boat(c, x, y, 170, (60, 40, 30)); P.bob(S, 3, 0.9, 1.2, i, (x, y))
    L.vessel(S, 1760, 690, 300, depth=0.55, ph=2, hull=(40, 40, 50), sail=(214, 200, 180))
    P.hlabel(S, 'Surat · 1608', 'सोलह सौ आठ में', sub='Company के जहाज़ पहली बार भारत के बंदरगाह पर', hold=6)
    P.hlabel(S, 'मुग़लों का राज · समंदर में पुर्तगाली', 'उस वक़्त हिंदुस्तान पर', hold=5, size=40)


@sc(1, 'सोलह सौ बारह में Surat', 1612, cam='left')
def swally_and_roe(S):
    L.coast(S, 'dusk', ys=620, sun=(960, 560, 40), clouds=0.3)
    L.vessel(S, 520, 720, 560, depth=0.65); L.vessel(S, 1420, 700, 480, depth=0.6, ph=2, hull=(40, 40, 50))
    P.smoke(S, 800, 650, 0.66, n=6, rise=120, r=70, rgb=(230, 220, 210), a=0.5, rate=0.2)
    P.smoke(S, 1180, 640, 0.62, n=6, rise=110, r=60, rgb=(230, 220, 210), a=0.5, rate=0.17)
    P.hlabel(S, 'Swally · 1612', 0.0, sub='Company के जहाज़ों ने पुर्तगालियों को हराया', hold=5.5)
    # the Mughal court, three years later
    t = 'तीन साल बाद'
    c = S.new(0.3, at=t, fade=1.2); P.lgrad(c, 0, P.Y0, 0, 800, [(0, (70, 30, 30)), (1, (150, 70, 50))]); c.rectangle(P.X0, P.Y0, 2880, 1070); c.fill()
    P.lgrad(c, 0, 800, 0, P.Y1, [(0, (176, 140, 96)), (1, (90, 66, 44))]); c.rectangle(P.X0, 800, 2880, 600); c.fill()
    c = S.new(0.5, at=t, fade=1.2)
    for x in range(-300, 2300, 330):
        P.column(c, x, 800, 60, 620, (214, 190, 150), seed=x)
        P.col(c, (120, 50, 40)); c.move_to(x + 30, 200); c.curve_to(x + 110, 60, x + 220, 60, x + 300, 200); c.line_to(x + 300, 150); c.line_to(x + 30, 150); c.fill()
    P.col(c, (226, 190, 110)); P.rrect(c, 800, 330, 320, 250, 14); c.fill(); P.col(c, (90, 30, 30)); P.rrect(c, 830, 360, 260, 220, 10); c.fill()   # throne balcony, empty
    P.col(c, (196, 160, 90)); c.rectangle(760, 580, 400, 30); c.fill()
    c = S.new(0.75, at=t, fade=1.2)
    P.prow(c, 150, 700, 950, 4, 270, 'noble', seed=2); P.prow(c, 1250, 1800, 950, 4, 270, 'noble', seed=5, rgb=(120, 60, 90))
    P.pfig(c, 960, 990, 300, 'coat', back=True)
    P.hlabel(S, '1615 · जहाँगीर का दरबार', t, sub='James प्रथम के दूत: Sir Thomas Roe', hold=6)
    P.hlabel(S, 'Surat में Company की factory', 'और Surat में Company की factory', hold=4)


@sc(1, 'यहाँ "factory" का मतलब', 1615, cam='in')
def factory_cutaway(S):
    P.bsky(S, 'haze', yh=760, clouds=0.25)
    c = S.new(0.5); P.ground(c, 880, (186, 160, 110), (120, 100, 70))
    P.col(c, (214, 190, 150)); c.rectangle(330, 300, 1260, 590); c.fill(); P.fillp(c, [(300, 300), (960, 170), (1620, 300)], (150, 80, 60))
    for (x, y, w, h, colr) in [(360, 600, 600, 270, (96, 70, 50)), (990, 600, 570, 270, (120, 90, 70)), (360, 330, 1200, 240, (150, 120, 100))]:
        P.col(c, colr); c.rectangle(x, y, w, h); c.fill()
    c = S.new(0.6)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62), 420, 866, 5, 3, 96, gap=6)
    P.col(c, (70, 44, 30)); c.rectangle(1090, 780, 300, 16); c.fill(); c.rectangle(1110, 796, 14, 70); c.fill(); c.rectangle(1356, 796, 14, 70); c.fill()
    P.ledger(c, 1180, 768, 130, 40); P.pfig(c, 1300, 866, 190, 'clerk'); P.candle(S, c, 1100, 780, 60, 0.6, r=200)
    for x in (520, 820, 1150, 1420):
        P.col(c, (236, 226, 200)); c.rectangle(x - 70, 500, 140, 16); c.fill(); P.col(c, (110, 70, 50)); c.rectangle(x - 76, 516, 152, 40); c.fill()
    P.pfig(c, 700, 566, 150, 'coat'); P.pfig(c, 1300, 566, 150, 'coat', flip=True)
    for (s, x, y, at) in [('गोदाम', 660, 650, 'एक गोदाम'), ('दफ़्तर', 1270, 650, 'एक दफ़्तर'), ('रहने की जगह', 960, 380, 'और रहने की जगह')]:
        c = S.new(0.62, at=at, fade=0.4); w = P.htext(c, s, 0, 0, 40, measure=True)[0]
        P.rrect(c, x - w / 2 - 20, y - 44, w + 40, 62, 10); P.col(c, P.INK, 0.9); c.fill(); P.htext(c, s, x, y, 40, P.GOLD, align='c', shadow=0)
    P.hlabel(S, 'factory = व्यापार की चौकी', 'factory का मतलब था', sub='कारख़ाना नहीं', hold=9)


@sc(1, 'अभी तक ये कहानी', 1615, cam='right')
def cloth_for_silver(S):
    L.coast(S, 'gold', ys=560, sun=(1500, 300), far=(150, 130, 100))
    L.vessel(S, 1500, 640, 420, depth=0.5, ph=1)
    c = S.new(0.75); P.ground(c, 800, (150, 116, 80), (80, 60, 44))
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(236, 220, 190)), 230, 960, 4, 3, 150, gap=8)
    P.bale(c, 300, 740, 150, 92, rgb=(196, 80, 60)); P.bale(c, 470, 740, 150, 92, rgb=(70, 110, 150))
    P.chest(c, 1420, 980, 420, fill='silver', seed=2)
    P.pfig(c, 880, 1000, 330, 'noble'); P.pfig(c, 1090, 1000, 330, 'coat', flip=True)
    P.coinfall(S, 1300, 1540, 620, 790, n=8, depth=0.75, r=13, speed=150, at='उसकी क़ीमत किस चीज़')
    P.hlabel(S, 'ख़रीद: कपड़ा', 'वो यहाँ ख़रीदने क्या आई थी', hold=7)
    P.hlabel(S, 'क़ीमत: चाँदी', 'उसकी क़ीमत किस चीज़', hold=5, accent=P.SILVER)


# ---------------- Chapter 2 ----------------
@sc(2, None, (1611, 1690, 0.5, 5.0), cam='in')
def map_factories(S):
    L.chmap(S, 2, 'Surat से Calcutta तक', dots=[L.DOT['surat'] + ('Surat',), L.DOT['masuli'] + ('Masulipatnam',), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r'), L.DOT['calcutta'] + ('Calcutta',)],
            note='1690: Company के पास सिर्फ़ कुछ चौकियाँ')


@sc(2, 'सोलह सौ ग्यारह में पूर्वी तट', 1640, cam='up')
def fort_st_george(S):
    L.coast(S, 'day', ys=700, sun=(300, 220), clouds=0.3)
    c = S.new(0.5); P.ground(c, 660, (226, 206, 150), (196, 170, 120), bottom=720)
    P.fort(c, 1100, 664, 900, 130, (214, 196, 160), towers=5)
    for x in (480, 560, 1650, 1740, 1820):
        P.palm(c, x, 664, 170, (50, 90, 50), seed=x)
    c = S.new(0.52); P.house(c, 1000, 600, 200, 120, (236, 226, 204), floors=2, bays=4, roof='hip', door=False); P.house(c, 1250, 596, 160, 100, (226, 214, 190), floors=2, bays=3, roof='hip', door=False)
    L.vessel(S, 420, 850, 520, depth=0.75)
    for i, x in enumerate((900, 1250, 1500)):
        c = S.new(0.7); P.boat(c, x, 800 + i * 30, 150, (70, 44, 30), sail=False); P.bob(S, 4, 1.0, 1.5, i, (x, 800))
    P.hlabel(S, 'Masulipatnam · 1611', 0.0, hold=3.2)
    P.hlabel(S, 'Surat', 'फिर Surat', hold=2.5)
    P.hlabel(S, 'Madras · 1639', 'सोलह सौ उनतालीस में Madras', hold=4)
    P.hlabel(S, 'Fort St. George · 1640', 'Fort St. George खड़ा हुआ', hold=4)


@sc(2, 'सोलह सौ इकसठ में Bombay', 1661, cam='right')
def bombay_then_calcutta(S):
    L.coast(S, 'day', ys=640, clouds=0.3, far=(110, 140, 110))
    c = S.new(0.5)
    for (x, w) in [(300, 520), (1000, 700), (1700, 420)]:
        c.move_to(x - w / 2, 646); c.curve_to(x - w / 4, 560, x + w / 4, 560, x + w / 2, 646); P.col(c, (110, 150, 100)); c.fill()
    P.fort(c, 1000, 600, 360, 70, (206, 190, 160), towers=3)
    for x in (760, 820, 1240, 1300, 320):
        P.palm(c, x, 610, 120, (40, 80, 50), seed=x)
    L.vessel(S, 520, 800, 560, depth=0.72)
    P.hlabel(S, 'Bombay · 1661', 0.0, sub='पुर्तगाल से दहेज में · Catherine of Braganza', hold=7.5)
    t = 'और बंगाल में Job Charnock'
    c = S.new(0.25, at=t, fade=1.2); P.sky(c, P.BSKY['haze'][0], P.BSKY['haze'][1], yh=700)
    c = S.new(0.45, at=t, fade=1.2); P.ridge(c, 560, 14, 9, (120, 150, 110), freq=1 / 1100); P.woods(c, -400, 2400, lambda x: 566, 60, 60, 120, 'oak', (70, 110, 70), 4)
    c = S.new(0.55, at=t, fade=1.2); P.lgrad(c, 0, 600, 0, 1300, [(0, (120, 150, 150)), (1, (60, 90, 100))]); c.rectangle(P.X0, 600, 2880, 800); c.fill()
    c = S.new(0.6, at=t, fade=1.2); P.ground(c, 690, (150, 140, 90), (110, 100, 64), bottom=800)
    for i, x in enumerate((260, 420, 900, 1060, 1560, 1730)):
        P.hut(c, x, 700, 150, 90, (150, 110, 70), roof=(190, 160, 90)); P.palm(c, x + 90, 700, 150, (40, 80, 50), seed=i)
    c = S.new(0.6, at='सोलह सौ नब्बे तक', fade=1.5); P.fort(c, 1330, 690, 420, 90, (206, 180, 150), towers=3)
    for i, x in enumerate((500, 1000, 1500)):
        c = S.new(0.7, at=t, fade=1.2); P.boat(c, x, 860 + (i % 2) * 50, 220, (60, 40, 30)); P.bob(S, 4, 0.8, 1.2, i, (x, 860), drift=(6, 0))
    P.hlabel(S, 'बंगाल · 1686', t, sub='Job Charnock ने तीन गाँव किराए पर लिए', hold=5.5)
    P.hlabel(S, 'Fort William · 1690', 'सोलह सौ नब्बे तक', sub='यही तीन गाँव आगे चलकर Calcutta बने', hold=6)


@sc(2, 'तीन शहर, तीन क़िले', 1700, cam='in')
def three_forts_and_looms(S):
    proj, clip = L.imapx(S, dots=[L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r'), L.DOT['calcutta'] + ('Calcutta',)], size=44, k=44)
    for nm in ('madras', 'bombay', 'calcutta'):
        x, y = proj(*L.DOT[nm]); S.glow(x, y, 120, (255, 200, 90), 0.55, strength=0.7, flicker=0.4, rate=1.2)
    t = 'अब सवाल ये है'
    L2 = S.new(0.25, at=t, fade=1.0); P.sky(L2, P.BSKY['gold'][0], P.BSKY['gold'][1], yh=700)
    c = S.new(0.5, at=t, fade=1.0); P.ground(c, 640, (176, 150, 100), (110, 90, 60))
    for i, x in enumerate((-100, 520, 1140, 1760)):
        P.fillp(c, [(x - 40, 420), (x + 290, 300), (x + 620, 420)], (170, 130, 70)); P.col(c, (120, 84, 54)); c.rectangle(x, 420, 20, 300); c.fill(); c.rectangle(x + 560, 420, 20, 300); c.fill()
    for i, x in enumerate((230, 850, 1470)):
        c = S.new(0.6, at=t, fade=1.0); P.pfig(c, x - 150, 760, 250, 'weaver')
        P.loom(S, x + 60, 760, 300, 300, depth=0.6, cloth=[(236, 228, 210), (220, 120, 90), (120, 160, 200)][i]); S.set(at=t, fade=1.0)
    c = S.new(0.8, at=t, fade=1.0)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.6, rgb=(236, 220, 190)), 1380, 1010, 4, 2, 130, gap=6)
    P.hlabel(S, 'Madras · Bombay · Calcutta', 0.0, hold=6)
    P.hlabel(S, 'सबसे ज़्यादा: कपड़ा', 'सबसे ज़्यादा कपड़ा', hold=5)
    P.hlabel(S, 'Dutch के कपड़ा आयात का 50%+ बंगाल से', 'Dutch व्यापारी Asia से', hold=6.5, size=40)


@sc(2, 'और यहाँ सबसे ज़रूरी बात', 1700, cam='left')
def silver_inflow(S):
    proj, clip = P.imap(S, 42, 30, 13.5)
    P.region(S, proj, clip, [(68, 24), (74, 34), (80, 30), (88, 27), (92, 22), (87, 20), (80, 8), (73, 16)], P.GOLD, 0.6)
    route = [proj(-2, 50), proj(-12, 40), proj(-19, 16), proj(-6, -12), proj(18, -37), proj(44, -26), proj(62, -6), proj(72, 12), proj(73, 19)]
    P.curve(S, 0.6, route, P.SILVER, 0.0, 5.0, w=6)
    for i in range(10):
        c = S.new(0.62); P.coin(c, 0, 0, 15, 'silver', tilt=0.8)
        def xf(t, i=i):
            u = ((t * 0.08 + i / 10.0) % 1.0) * (len(route) - 1); k = int(u); f = u - k
            p, q = route[k], route[min(k + 1, len(route) - 1)]
            return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, 0, 0, 0)
        S.set(xform=xf)
    c = S.new(0.6); P.mdot(c, proj, 78, 21, 'भारत', size=44); P.mdot(c, proj, 5, 50, 'Europe', size=44, align='r')
    P.hlabel(S, 'क़ीमत: सोना और चाँदी', 'क़ीमत चुकानी पड़ती थी', hold=6)
    P.counter(S, '1600–1800 · भारत में आया सोना-चाँदी', 0, 28000, 'अट्ठाईस हज़ार टन', fmt=lambda v: P.inr(round(v, -2)) + ' टन', est=True, src='Prasannan Parthasarathi का अनुमान', secs=2.2)


@sc(2, 'मतलब उस वक़्त पैसे', 1700, cam='in')
def world_share_1700(S):
    P.ipanel(S)
    P.big(S, 'पैसे का बहाव: Europe → भारत', 960, 190, 60, P.PAPER)
    c = S.new(0.6); P.rrect(c, 260, 420, 1400, 130, 16); P.col(c, (70, 84, 120)); c.fill()
    c = S.new(0.6, at='दुनिया की कुल कमाई', fade=0.8); P.rrect(c, 260, 420, 1400 * 0.24, 130, 16); P.col(c, P.GOLD); c.fill()
    P.htext(c, 'भारत', 280, 505, 54, P.INK, shadow=0); P.htext(c, 'बाक़ी दुनिया', 1640, 505, 44, P.PAPER, align='r', shadow=0)
    P.coinfall(S, 300, 580, 250, 410, n=10, depth=0.6, r=12, speed=130)
    P.counter(S, '1700 · दुनिया की कमाई में भारत', 0, 24, 'तेईस से चौबीस percent', fmt=lambda v: '≈ %d%%' % round(v), est=True, src='Angus Maddison का अनुमान', x=680, y=640)


@sc(2, 'England में इसका असर', 1700, cam='right')
def calico_acts(S):
    P.bsky(S, 'london', yh=720, clouds=0.4)
    c = S.new(0.45)
    for i, x in enumerate(range(-300, 2400, 330)):
        P.house(c, x, 760, 300, 300 + (i % 3) * 50, [(120, 100, 90), (140, 116, 100), (104, 92, 88)][i % 3], floors=3, bays=3, roof='gable', lit=0.1, seed=i)
    c = S.new(0.6); P.ground(c, 760, (80, 74, 70), (40, 38, 40))
    P.loom(S, 420, 960, 300, 300, depth=0.7, cloth=(200, 190, 170), still=True); P.loom(S, 860, 960, 300, 300, depth=0.7, cloth=(200, 190, 170), still=True)
    c = S.new(0.7); P.pfig(c, 640, 965, 280, 'coat', rgb=(80, 76, 70)); P.pfig(c, 1090, 965, 280, 'coat', rgb=(70, 80, 76), flip=True)
    c = S.new(0.75, at='Parliament ने क़ानून बनाकर', fade=0.6)
    P.bale(c, 1500, 760, 520, 380, rgb=(214, 120, 90)); P.paper(c, 1500, 560, 420, 300, title='Calico Act', sub='1700', lines=3, rot=-6, tsize=50, stamp='पाबंदी')
    c = S.new(0.76, at='सत्रह सौ इक्कीस में दूसरा', fade=0.5); P.paper(c, 1560, 800, 380, 250, title='Calico Act', sub='1721', lines=2, rot=5, tsize=46, stamp='पाबंदी')
    P.hlabel(S, 'England के ऊन और रेशम के कारीगर', 'ऊन और रेशम के कारीगर', sub='भारतीय कपड़े से परेशान', hold=6, size=42)
    P.hlabel(S, 'Calico Acts · 1700 · 1721', 'इन्हें Calico Acts', hold=4)


@sc(2, 'तो तस्वीर ये थी', 1750, cam='in')
def silver_question(S):
    P.ipanel(S)
    L.chain(S, [('भारत बेच रहा था', 'कपड़ा', 'भारत बेच रहा था', L.ic_cloth, P.GREEN), ('Europe ख़रीद रहा था', 'चाँदी देकर', 'Europe चाँदी देकर', L.ic_silver, P.GOLD),
                ('चाँदी देना कैसे बंद हो?', 'Company का असली सवाल', 'Company के लिए असली सवाल', L.ic_q, P.RED)], h=360, tsize=38)
    P.hlabel(S, 'जवाब: बंगाल', 'इसका जवाब उसे बंगाल', hold=4)
