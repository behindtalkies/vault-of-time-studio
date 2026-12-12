# Chapter 6 (the bailout), chapter 7 (land tax, army and the drain), chapter 8 (textiles).
import math, random
L = P.EIC; sc = L.sc
ALL1813 = ['bengal', 'circars', 'south', 'doab']


def london(S, kind='london', lit=0.2):
    P.bsky(S, kind, yh=760, clouds=0.4)
    c = S.new(0.45)
    for i, x in enumerate(range(-400, 2500, 300)):
        P.house(c, x, 800, 280, 380 + (i * 37) % 160, [(110, 96, 90), (126, 108, 98), (98, 88, 86)][i % 3], floors=4, bays=3, roof='hip', lit=lit, seed=i)
    c = S.new(0.7); P.ground(c, 800, (70, 66, 70), (34, 32, 38))
    return c


def parliament(c, x, base, w, h, rgb=(176, 160, 130)):
    P.house(c, x, base, w, h * 0.6, rgb, floors=3, bays=11, roof='flat', door=False)
    for sx in (-0.42, 0.42):
        P.col(c, P.mix(rgb, (0, 0, 0), 0.1)); c.rectangle(x + sx * w - w * 0.045, base - h, w * 0.09, h); c.fill()
        P.fillp(c, [(x + sx * w - w * 0.05, base - h), (x + sx * w, base - h * 1.18), (x + sx * w + w * 0.05, base - h)], P.mix(rgb, (0, 0, 0), 0.4))
    P.fillp(c, [(x - w * 0.14, base - h * 0.6), (x, base - h * 0.82), (x + w * 0.14, base - h * 0.6)], P.mix(rgb, (0, 0, 0), 0.25))


@sc(6, None, 1772, cam='in')
def map_1772(S):
    L.chmap(S, 6, 'Company डूबने लगी', regs=['bengal'], dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')], note='1772: बंगाल Company के हाथ में, और Company क़र्ज़ में')


@sc(6, 'उधर London में Company', 1772, cam='right')
def tea_warehouse(S):
    P.room(S, (84, 70, 62), (60, 46, 38), yf=800, window=(1500, 120, 240, 300, (170, 176, 186)))
    c = S.new(0.5); P.stack(c, P.crate, -200, 800, 16, 7, 150, rgb=(64, 104, 80))
    c = S.new(0.7); P.stack(c, P.crate, 60, 990, 6, 4, 190, rgb=(70, 116, 86), label='TEA')
    P.stack(c, P.crate, 1380, 1000, 3, 2, 190, rgb=(70, 116, 86), label='TEA')
    c = S.new(0.75); P.ledger(c, 1120, 900, 330, 90, rot=-4, red=True)
    S.drift('dust', 0.9, 100, 900, (230, 224, 210), 0.2, v=(3, -2))
    P.hlabel(S, 'Company क़र्ज़ में', 'Bank of England की क़र्ज़दार', sub='Bank of England और सरकार की क़र्ज़दार', hold=5, accent=P.RED)
    P.counter(S, 'गोदामों में सड़ती चाय', 0, 1.5, 'क़रीब डेढ़ करोड़ pound वज़न', fmt=lambda v: '≈ %.1f करोड़ pound वज़न' % v, secs=1.8)
    P.hlabel(S, 'America: तस्करी की सस्ती Dutch चाय', 'America में लोग तस्करी', hold=5, size=42)


@sc(6, 'सत्रह सौ बहत्तर तक हालत', 1773, cam='left')
def to_parliament(S):
    c = london(S)
    c = S.new(0.6); P.house(c, 330, 800, 250, 480, (176, 150, 120), floors=3, bays=5, roof='gable', lit=0.5, seed=5); parliament(c, 1420, 800, 760, 430)
    c = S.new(0.8)
    for i in range(4):
        P.pfig(c, 0, 0, 230, 'coat', rgb=(60, 50, 70))
        S.set(xform=lambda t, i=i: (560 + i * 95 + 22 * max(0.0, t), 990 + 3 * math.sin(t * 5 + i), 0, 0, 0)); c = S.new(0.8)
    S.drift('mist', 0.9, 700, 1050, (200, 200, 210), 0.2, v=(8, 0))
    P.hlabel(S, '1772 · Company को सरकार से क़र्ज़ चाहिए', 0.0, hold=6, size=42)
    P.hlabel(S, 'जनवरी 1773 · loan की अर्ज़ी', 'जनवरी सत्रह सौ तिहत्तर', sub='और America के चाय बाज़ार में खुली छूट', hold=6)
    P.hlabel(S, 'सबसे अमीर सूबे का लगान, फिर भी bailout', 'वो सरकार के दरवाज़े पर bailout', hold=4, size=42, accent=P.RED)


@sc(6, 'Bailout मिला', 1773, cam='in')
def regulating_act(S):
    P.desk(S, (40, 84, 64))
    c = S.new(0.6); P.paper(c, 720, 560, 760, 840, title='Regulating Act', sub='जून 1773 · Parliament', lines=9, seal=P.RED, rot=-3, tsize=76)
    c = S.new(0.62); P.coinpile(c, 1450, 760, 420, 160, n=150, r=16, kind='gold')
    P.coinfall(S, 1330, 1570, 360, 640, n=9, depth=0.62, r=15, speed=160, kind='gold')
    P.counter(S, 'सरकारी क़र्ज़ (bailout)', 0, 15, 'पंद्रह लाख pound', fmt=lambda v: '£%d लाख' % round(v), secs=1.6)
    P.hlabel(S, 'Regulating Act · जून 1773', 'Regulating Act पास किया', sub='Bailout, लेकिन शर्तों के साथ', hold=4.5)


def ic_govhouse(c, x, y, s): P.house(c, x, y + s * 0.45, s * 1.3, s * 0.7, (236, 226, 204), floors=2, bays=7, roof='hip')
def ic_locked(c, x, y, s):
    P.chest(c, x, y + s * 0.45, s * 0.9, open_=False)
    P.col(c, (60, 60, 70)); c.set_line_width(s * 0.05); c.arc(x, y + s * 0.02, s * 0.12, 3.1416, 6.2832); c.stroke(); P.col(c, (40, 40, 50)); c.rectangle(x - s * 0.15, y + s * 0.02, s * 0.3, s * 0.22); c.fill()
def ic_dial(c, x, y, s):
    P.col(c, (70, 84, 120)); c.set_line_width(s * 0.12); c.arc(x, y + s * 0.4, s * 0.55, 3.1416, 6.2832); c.stroke()
    P.col(c, P.RED); c.arc(x, y + s * 0.4, s * 0.55, 3.1416, 3.1416 + 0.9); c.stroke(); P.line(c, [(x, y + s * 0.4), (x - s * 0.36, y - s * 0.02)], P.INK, s * 0.05)


@sc(6, 'इसमें तीन बड़ी बातें', 1773, cam='right')
def three_points(S):
    P.ipanel(S)
    L.chain(S, [('Governor-General: Warren Hastings', 'Madras और Bombay, बंगाल के नीचे', 'एक: Warren Hastings', ic_govhouse, P.GOLD),
                ('निजी व्यापार और "तोहफ़े" बंद', 'Company के नौकरों के लिए', 'दो: Company के नौकरों', ic_locked, P.RED),
                ('Dividend 6% से ऊपर नहीं', 'जब तक क़र्ज़ न चुके', 'तीन: जब तक क़र्ज़', ic_dial, P.GREEN)], title='Regulating Act: तीन बड़ी बातें', h=460, gap=0.01, tsize=34)


@sc(6, '"तोहफ़ों" पर रोक', 1767, cam='in')
def nabob_house(S):
    c = L.land(S, 'day', yh=600, far=(110, 150, 120), gnd=((110, 160, 90), (60, 100, 56)), clouds=0.35, sun=(1600, 200))
    P.woods(c, -300, 500, lambda x: 660, 14, 200, 330, 'oak', (50, 100, 56), 2); P.woods(c, 1500, 2300, lambda x: 660, 14, 200, 330, 'oak', (50, 100, 56), 5)
    c = S.new(0.62); P.house(c, 960, 720, 900, 420, (226, 214, 190), floors=3, bays=9, roof='hip', seed=2)
    for x in (700, 830, 1090, 1220):
        P.column(c, x, 720, 40, 300, (240, 234, 220), seed=x)
    P.smoke(S, 720, 260, 0.62, n=5, rise=150, r=46, rgb=(230, 230, 230), a=0.4)
    c = S.new(0.8); P.ground(c, 900, (190, 176, 140), (130, 116, 90))
    P.col(c, (70, 46, 30)); c.rectangle(300, 880, 420, 70); c.fill()
    for x in (360, 660):
        P.col(c, (40, 30, 24)); c.arc(x, 960, 60, 0, 6.2832); c.fill(); P.col(c, (110, 80, 50)); c.arc(x, 960, 20, 0, 6.2832); c.fill()
    P.chest(c, 430, 880, 190, fill='gold'); P.chest(c, 620, 880, 170, fill='silver', seed=3)
    P.chest(c, 1180, 1000, 300, fill='gold', seed=5); P.col(c, (150, 50, 60)); P.rrect(c, 1420, 930, 330, 70, 30); c.fill()
    P.prow(c, 820, 1060, 1010, 2, 280, 'coat', seed=2)
    P.counter(S, 'Clive की दौलत · 1767', 0, 1.8, 'एक लाख अस्सी हज़ार pound', fmt=lambda v: '£%.1f लाख' % v, secs=1.6)
    P.hlabel(S, 'कई अफ़सर भारत से अमीर होकर लौटे', 'और वो अकेले नहीं थे', hold=5, size=44)


@sc(6, 'सत्रह सौ चौरासी में Pitt', 1784, cam='left')
def board_of_control(S):
    c = london(S, 'dusk', lit=0.5)
    c = S.new(0.6); parliament(c, 520, 800, 760, 470); P.house(c, 1500, 800, 260, 460, (176, 150, 120), floors=3, bays=5, roof='gable', lit=0.8, seed=5)
    c = S.new(0.62, at='Board of Control बना', fade=0.8)
    c.set_dash([20, 14]); P.col(c, P.GOLD); c.set_line_width(7); c.move_to(700, 420); c.curve_to(1000, 200, 1300, 200, 1480, 340); c.stroke(); c.set_dash([])
    P.fillp(c, [(1480, 340), (1430, 330), (1462, 292)], P.GOLD)
    S.glow(520, 430, 220, (255, 200, 100), 0.6, strength=0.6, flicker=0.3, rate=1.4)
    P.hlabel(S, "Pitt's India Act · 1784", 0.0, hold=4)
    P.hlabel(S, 'Board of Control', 'Board of Control बना', sub='Company के कामकाज पर सरकार की नज़र', hold=5.5)
    P.hlabel(S, 'Company वसूलती है · सरकार निगरानी करती है', 'Company वसूलती है', hold=7, size=42, accent=P.RED)


# ---------------- Chapter 7 ----------------
@sc(7, None, 1793, cam='in')
def map_1793(S):
    L.chmap(S, 7, 'लगान, फ़ौज और Drain', regs=['bengal', 'circars'], dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')])


@sc(7, 'सत्रह सौ तिरानवे में Governor-General', 1793, cam='right')
def permanent_settlement(S):
    P.desk(S, (80, 52, 36))
    c = S.new(0.6); P.ledger(c, 640, 600, 900, 620, rot=-3)
    c = S.new(0.62); P.paper(c, 1380, 520, 560, 640, title='Permanent Settlement', sub='स्थायी बंदोबस्त · 1793', lines=6, seal=P.RED, rot=5, tsize=52, stamp='हमेशा के लिए तय')
    c = S.new(0.6); P.candle(S, c, 200, 300, 130, 0.6, r=440)
    P.hlabel(S, 'Lord Cornwallis · 1793', 0.0, sub='Governor-General', hold=5)
    P.hlabel(S, 'फ़सल हो या न हो, रक़म वही', 'चाहे फ़सल हो या न हो', hold=5, size=44)
    P.counter(S, 'बंगाल का लगान · सालाना', 0, 30, 'क़रीब तीस लाख pound', fmt=lambda v: '≈ £%d लाख' % round(v), secs=1.6)
    P.counter(S, 'Plassey से पहले की माँग से', 0, 20, 'बीस percent ज़्यादा', fmt=lambda v: '+%d%%' % round(v), est=True, secs=1.0)


@sc(7, 'जो ज़मींदार वक़्त पर', 1800, cam='in')
def auction(S):
    c = L.land(S, 'haze', yh=600, gnd=((150, 160, 100), (96, 104, 64)))
    P.woods(c, -300, 400, lambda x: 660, 10, 220, 330, 'oak', (56, 100, 60), 3)
    c = S.new(0.62); P.house(c, 1150, 740, 820, 400, (226, 206, 170), floors=2, bays=7, roof='hip', seed=4)
    for x in (860, 1000, 1300, 1440):
        P.column(c, x, 740, 40, 260, (240, 230, 210), seed=x)
    c = S.new(0.8)
    P.line(c, [(520, 960), (520, 560)], (70, 50, 40), 12); P.col(c, P.PAPER); P.rrect(c, 330, 520, 380, 200, 10); c.fill(); P.htext(c, 'नीलाम', 520, 650, 92, P.RED, align='c', shadow=0)
    P.prow(c, 900, 1700, 1020, 6, 300, 'noble', seed=7, back=True); P.pfig(c, 760, 1020, 300, 'coat')
    P.counter(S, 'बंगाल की ज़मींदारियाँ नीलाम', 0, 33, 'एक-तिहाई तक ज़मींदारियाँ', fmt=lambda v: '⅓ तक' if v > 32 else '%d%%' % round(v), secs=1.2)


@sc(7, 'दक्षिण में Thomas Munro', 1820, cam='left')
def ryotwari(S):
    L.taxtable(S, 'रैयतवाड़ी: सीधे किसान से', 'day')
    P.hlabel(S, 'Thomas Munro · रैयतवाड़ी', 0.0, sub='दक्षिण: Company सीधे किसान से लगान लेती थी', hold=7)
    P.counter(S, 'सरकारी आमदनी में ज़मीन का लगान', 0, 50, 'क़रीब आधा हिस्सा', fmt=lambda v: '≈ आधा' if v > 49 else '%d%%' % round(v), secs=1.4)


@sc(7, 'ये पैसा जाता कहाँ था', 1800, cam='in')
def tax_to_army(S):
    c = L.land(S, 'dusk', yh=620, gnd=((120, 100, 80), (60, 50, 46)), sun=(1500, 560, 44))
    c = S.new(0.7); P.chest(c, 330, 960, 460, fill='gold'); P.coinpile(c, 720, 990, 360, 60, n=80, r=13, kind='gold')
    P.coinfall(S, 560, 900, 700, 960, n=8, depth=0.7, r=13, speed=150, kind='gold')
    c = S.new(0.72); P.army(c, 950, 2350, 700, 1000, 7, 34, 150, (176, 50, 44), seed=4)
    P.harrow(S, 780, 800, 1000, 800, at='बड़ा हिस्सा फ़ौज पर', depth=0.75, w=14)
    P.hlabel(S, 'लगान → फ़ौज', 'बड़ा हिस्सा फ़ौज पर', sub='बंगाल के लगान से बाक़ी हिंदुस्तान की लड़ाइयाँ', hold=6.5)


@sc(7, 'नक़्शा देखिए', (1799, 1856, 'सत्रह सौ निन्यानवे में', 19.0), cam='out', amt=0.06)
def conquest_map(S):
    proj, clip = L.imapx(S, regs=['bengal', 'circars'], new=[('south', 'सत्रह सौ निन्यानवे में'), ('doab', 'अठारह सौ एक में अवध'), ('centre', 'अठारह सौ सत्रह से'), ('sindh', 'अठारह सौ तैंतालीस में'),
                                                              ('punjab', 'अठारह सौ उनचास में'), ('awadh', 'अठारह सौ छप्पन में')], lon0=79.5, lat0=21.5, k=40)
    for s, at, lo, la in [('1799 · मैसूर', 'सत्रह सौ निन्यानवे में', 76.6, 12.3), ('1801', 'अठारह सौ एक में अवध', 80.5, 25.2), ('1803 · दिल्ली', 'अठारह सौ तीन में दिल्ली', 77.2, 28.6),
                          ('1817–19 · मराठा', 'अठारह सौ सत्रह से', 75.5, 20.5), ('1843 · सिंध', 'अठारह सौ तैंतालीस में', 68.3, 25.8), ('1849 · पंजाब', 'अठारह सौ उनचास में', 73.2, 31.2),
                          ('1856 · अवध', 'अठारह सौ छप्पन में', 81.2, 27.2)]:
        c = S.new(0.56, at=at, fade=0.4); x, y = proj(lo, la); w = P.htext(c, s, 0, 0, 34, measure=True)[0]
        P.rrect(c, x - w / 2 - 14, y - 40, w + 28, 54, 8); P.col(c, P.INK, 0.9); c.fill(); P.htext(c, s, x, y, 34, P.GOLD, align='c', shadow=0)
    c = S.new(0, screen=True); P.htext(c, 'लाल: Company का क़ब्ज़ा या असर (नक़्शा अंदाज़न)', 96, 930, 26, P.PAPER, bold=False)


@sc(7, 'अठारह सौ छह में Company की', 1857, cam='right')
def parade(S):
    c = L.land(S, 'day', yh=560, gnd=((190, 170, 120), (130, 110, 76)), clouds=0.3)
    c = S.new(0.6); P.fort(c, 400, 640, 700, 110, (196, 170, 130), towers=4)
    c = S.new(0.7); P.army(c, -300, 2300, 660, 800, 5, 70, 70, (176, 50, 44), seed=1)
    c = S.new(0.85); P.prow(c, -100, 2100, 1050, 11, 330, 'sepoy', seed=2)
    S.drift('dust', 0.9, 600, 1000, (236, 214, 170), 0.2, v=(10, -1))
    P.counter(S, 'Company की फ़ौज', 150000, 350000, 'साढ़े तीन लाख', fmt=lambda v: P.inr(round(v, -3)), secs=2.2, src='1806: क़रीब 1.5 लाख → 1857: क़रीब 3.5 लाख')
    P.hlabel(S, '3 लाख से ज़्यादा भारतीय सिपाही', 'इनमें तीन लाख से ज़्यादा', hold=5, size=44)
    P.hlabel(S, 'भारत के पैसे से · भारत के लोगों से', 'भारत के ही पैसे से', hold=5, size=44, accent=P.RED)


@sc(7, 'और इतनी वसूली के बाद भी', 1859, cam='in')
def deficits(S):
    P.ipanel(S)
    P.big(S, 'आमदनी बनाम ख़र्च · 1814–1859', 960, 170, 52, P.PAPER)
    rd = random.Random(6); deficit = set(rd.sample(range(46), 33))
    c = S.new(0.6)
    for i in range(46):
        x = 230 + i * 32; inc = 220 + rd.uniform(-20, 30) + i * 2; ex = inc + (rd.uniform(14, 70) if i in deficit else -rd.uniform(10, 40))
        P.col(c, P.GREEN, 0.9); c.rectangle(x, 800 - inc, 12, inc); c.fill(); P.col(c, P.RED if i in deficit else (150, 160, 190), 0.95); c.rectangle(x + 13, 800 - ex, 12, ex); c.fill()
    P.htext(c, 'हरा: आमदनी · लाल: ख़र्च ज़्यादा (तस्वीर सांकेतिक है)', 960, 870, 28, (200, 196, 184), align='c', bold=False)
    P.counter(S, '46 में से घाटे के साल', 0, 33, 'तैंतीस साल ऐसे रहे', fmt=lambda v: '%d साल' % round(v), secs=1.8)
    P.hlabel(S, 'लड़ाइयाँ महँगी थीं', 'लड़ाइयाँ महँगी थीं', hold=4)


@sc(7, 'इसी पूरे इंतज़ाम को', 1901, cam='left')
def naoroji(S):
    P.desk(S, (60, 44, 40))
    c = S.new(0.6); P.col(c, (0, 0, 0), 0.35); P.rrect(c, 250, 210, 600, 720, 10); c.fill(); P.col(c, (40, 70, 60)); P.rrect(c, 230, 190, 600, 720, 10); c.fill()
    P.col(c, P.GOLD); c.set_line_width(4); P.rrect(c, 260, 220, 540, 660, 6); c.stroke()
    P.text(c, 'Poverty and', 530, 400, 56, P.GOLD, 1, align='c', bold=True); P.text(c, 'Un-British Rule', 530, 480, 56, P.GOLD, 1, align='c', bold=True); P.text(c, 'in India', 530, 560, 56, P.GOLD, 1, align='c', bold=True)
    P.htext(c, 'दादाभाई नौरोजी · 1901', 530, 780, 36, P.PAPER, align='c', bold=False)
    c = S.new(0.62); P.rrect(c, 1010, 250, 760, 560, 16); P.col(c, (30, 84, 128)); c.fill(); c.save(); P.rrect(c, 1010, 250, 760, 560, 16); c.clip()
    pr = lambda lo, la: (1500 + (lo - 80) * 22, 560 - (la - 21) * 24)
    P.blob(c, [pr(68, 24), pr(72, 34), pr(79, 31), pr(88, 27), pr(92, 23), pr(87, 20.5), pr(80, 8.5), pr(77, 8), pr(73, 17)], (228, 210, 172)); c.restore()
    route = [pr(74, 19), pr(68, 14), pr(62, 10), pr(56, 12)]
    c = S.new(0.63, at='भारत की दौलत का एक हिस्सा', fade=0.8); P.flow(c, [pr(76, 21), pr(70, 16), pr(64, 12), pr(58, 13)], P.RED, w=18, a=0.95, head=50)
    for i in range(8):
        c = S.new(0.64); P.coin(c, 0, 0, 13, 'gold', tilt=0.8)
        S.set(xform=lambda t, i=i: tuple([route[min(2, int(((t * 0.12 + i / 8) % 1.0) * 3))][k] + (route[min(3, int(((t * 0.12 + i / 8) % 1.0) * 3) + 1)][k] - route[min(2, int(((t * 0.12 + i / 8) % 1.0) * 3))][k]) * ((((t * 0.12 + i / 8) % 1.0) * 3) % 1.0) for k in (0, 1)] + [0, 0, 0]),
              alpha=lambda t: 1.0 if t > S.time('भारत की दौलत का एक हिस्सा') else 0.0)
    P.hlabel(S, 'दादाभाई नौरोजी · 1901', 'दादाभाई नौरोजी', hold=5)
    P.hlabel(S, 'Drain = धन की निकासी', 'इसे उन्होंने', sub='हर साल बाहर जाने वाली दौलत, जो लौटकर नहीं आती', hold=5, accent=P.RED)


@sc(7, 'नौरोजी ने इसके रास्ते', 1901, cam='in')
def drain_channels(S):
    P.ipanel(S)
    L.chain(S, [('विदेशी हुकूमत का ख़र्च', None, 'विदेशी हुकूमत का ख़र्च', L.ic_house, P.RED), ('Home Charges', 'फ़ौज और प्रशासन के लिए Britain को भुगतान', 'फ़ौज और प्रशासन के लिए', L.ic_sepoys, P.GOLD),
                ('अफ़सरों की कमाई', 'जो भारत से बाहर गई', 'और वो कमाई जो', L.ic_coat, P.GREEN)], title='नौरोजी के गिनाए रास्ते', h=440, y=560)
    P.counter(S, 'नौरोजी का अंदाज़ा', 20, 30, 'बीस से तीस करोड़ pound', fmt=lambda v: '£20–30 करोड़', est=True, secs=0.5, x=1300, y=60)
    P.hlabel(S, 'पहला बड़ा हिसाब · आख़िरी नहीं', 'ये drain का पहला बड़ा हिसाब', hold=6, size=44)


# ---------------- Chapter 8 ----------------
@sc(8, None, 1813, cam='in')
def map_1813(S):
    L.chmap(S, 8, 'करघे चुप हो गए', regs=ALL1813, dots=[L.DOT['calcutta'] + ('Calcutta',), (90.4, 23.8, 'ढाका'), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')])


@sc(8, 'कहा जाता था कि', 1750, cam='right')
def dhaka_muslin(S):
    P.room(S, (150, 120, 84), (110, 84, 56), yf=800, window=(1320, 140, 420, 460, (236, 226, 190)))
    c = S.new(0.45); P.fillp(c, [(1320, 600), (1740, 600), (2300, 1300), (700, 1300)], (255, 240, 200), 0.16)
    P.loom(S, 620, 940, 640, 600, depth=0.6, cloth=(244, 240, 230))
    c = S.new(0.65); P.pfig(c, 260, 950, 330, 'weaver')
    c = S.new(0.7, at='पूरा थान एक अँगूठी', fade=0.8)
    P.col(c, (255, 255, 255), 0.55); c.move_to(1150, 900); c.curve_to(1300, 700, 1420, 760, 1500, 640); c.line_to(1520, 660); c.curve_to(1440, 800, 1330, 760, 1200, 940); c.fill()
    P.col(c, P.GOLD); c.set_line_width(12); c.arc(1500, 650, 34, 0, 6.2832); c.stroke()
    P.col(c, (255, 255, 255), 0.5); c.move_to(1500, 640); c.curve_to(1600, 560, 1700, 620, 1800, 520); c.line_to(1810, 540); c.curve_to(1700, 650, 1600, 590, 1512, 664); c.fill()
    S.drift('dust', 0.9, 200, 900, (255, 244, 210), 0.14, v=(3, -2))
    P.hlabel(S, 'ढाका की मलमल', 0.0, sub='"शीशे जैसी पारदर्शी"', hold=6)
    P.hlabel(S, '10 गज़ कपड़ा = सिर्फ़ 110 gram', 'दस गज़ लंबा', hold=5, size=44)
    P.hlabel(S, 'आईन-ए-अकबरी में तारीफ़', 'अकबर के दरबारी', sub='अबुल फ़ज़ल · सोनारगाँव की मलमल', hold=6)


@sc(8, 'सत्रह सौ पचास के आसपास', (1750, 1900, 'उन्नीस सौ तक ये', 2.5), cam='in')
def industry_share(S):
    P.ipanel(S)
    L.hbars(S, [('1750', '≈ 25%', 25, 'क़रीब पच्चीस percent', P.GOLD), ('1900', '≈ 2%', 2, 'उन्नीस सौ तक ये', P.RED)], title='दुनिया के औद्योगिक उत्पादन में भारत का हिस्सा', y=380, h=110, gap=90, lab=200, x=420, w=1000)
    c = S.new(0.6); P.htext(c, 'Jeffrey Williamson का अनुमान', 960, 840, 30, (200, 196, 184), align='c', bold=False)
    c = S.new(0.6); cw = P.htext(c, 'अनुमान', 0, 0, 30, measure=True)[0]; P.rrect(c, 1290, 804, cw + 30, 50, 8); P.col(c, P.RED); c.fill(); P.htext(c, 'अनुमान', 1305, 840, 30, P.PAPER, shadow=0)
    P.hlabel(S, 'ये कैसे हुआ? तीन हिस्से', 'ये कैसे हुआ', hold=3.5)


def mill(S, c, x, base, w, h, rgb=(150, 90, 70), smoke=True):
    P.house(c, x, base, w, h, rgb, floors=4, bays=9, roof='flat', lit=0.5, seed=3, door=False)
    P.col(c, P.mix(rgb, (0, 0, 0), 0.2)); c.move_to(x + w * 0.38, base - h); c.line_to(x + w * 0.4, base - h * 2.1); c.line_to(x + w * 0.46, base - h * 2.1); c.line_to(x + w * 0.48, base - h); c.fill()
    if smoke:
        P.smoke(S, x + w * 0.43, base - h * 2.15, 0.5, n=7, rise=260, r=70, rgb=(90, 90, 96), a=0.5, rate=0.1, spread=160)


@sc(8, 'पहला हिस्सा England में', 1774, cam='left')
def english_mill(S):
    c = L.land(S, 'london', yh=620, far=(110, 120, 110), gnd=((110, 130, 100), (60, 76, 60)), clouds=0.45)
    c = S.new(0.55); mill(S, c, 1150, 720, 900, 300)
    c = S.new(0.6); P.col(c, (70, 50, 40)); c.set_line_width(14); c.arc(560, 660, 130, 0, 6.2832); c.stroke()
    c = S.new(0.6)
    for a in range(12):
        P.line(c, [(560, 660), (560 + 130 * math.cos(a * 0.5236), 660 + 130 * math.sin(a * 0.5236))], (70, 50, 40), 6)
    S.set(xform=lambda t: (0, 0, 14 * t, 560, 660))
    c = S.new(0.62); P.lgrad(c, 0, 740, 0, 860, [(0, (90, 130, 140)), (1, (50, 80, 90))]); c.rectangle(P.X0, 740, 2880, 120); c.fill()
    c = S.new(0.8); P.ground(c, 880, (96, 90, 76), (50, 46, 40))
    P.col(c, (70, 46, 30)); c.rectangle(250, 900, 560, 60); c.fill()
    for x in (330, 730):
        P.col(c, (40, 30, 24)); c.arc(x, 980, 70, 0, 6.2832); c.fill()
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(244, 240, 232)), 320, 900, 4, 3, 110, gap=6)
    P.hlabel(S, 'कच्ची रुई पर कोई रोक नहीं थी', 'कच्ची रुई पर कोई रोक', hold=5, size=44)
    P.hlabel(S, 'नई मशीनों वाली मिलें', 'नई मशीनों वाली मिलें', hold=4.5)
    P.hlabel(S, '1774 · Calico Acts हटे', 'सत्रह सौ चौहत्तर में', sub='England में रुई की माँग हर दशक में दुगुनी', hold=6)


@sc(8, 'दूसरा हिस्सा नियमों का', 1813, cam='in')
def customs_gates(S):
    L.coast(S, 'haze', ys=420, clouds=0.3)
    c = S.new(0.6); P.ground(c, 560, (176, 160, 130), (110, 96, 76))
    for i, (x, nm) in enumerate([(520, 'भारत का बंदरगाह'), (1400, 'England का बंदरगाह')]):
        P.col(c, (110, 90, 80)); c.rectangle(x - 300, 300, 70, 420); c.fill(); c.rectangle(x + 230, 300, 70, 420); c.fill(); c.rectangle(x - 300, 250, 600, 70); c.fill()
        P.htext(c, nm, x, 300, 36, P.PAPER, align='c')
    c = S.new(0.66, at='लगभग बिना duty के', fade=0.5)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(210, 214, 226)), 330, 860, 3, 2, 120, gap=6)
    P.col(c, P.GREEN); P.rrect(c, 330, 420, 380, 110, 12); c.fill(); P.htext(c, 'duty ≈ 0', 520, 496, 60, P.PAPER, align='c', shadow=0)
    P.htext(c, 'England का मिल का कपड़ा →', 520, 950, 36, P.PAPER, align='c')
    c = S.new(0.66, at='भारी duty लगती थी', fade=0.5)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(236, 200, 120)), 1210, 860, 3, 2, 120, gap=6)
    P.col(c, (70, 50, 40)); c.rectangle(1110, 560, 580, 26); c.fill()
    for x in range(1120, 1690, 60):
        P.fillp(c, [(x, 560), (x + 30, 500), (x + 60, 560)], P.RED)
    P.htext(c, 'भारतीय कपड़ा →', 1400, 950, 36, P.PAPER, align='c')
    c = S.new(0.68, at='सत्तर से अस्सी percent', fade=0.4); P.col(c, P.RED); P.rrect(c, 1170, 400, 460, 120, 12); c.fill(); P.htext(c, 'duty 70–80%', 1400, 482, 62, P.PAPER, align='c', shadow=0)
    P.hlabel(S, '1813 · Company का एकाधिकार ख़त्म', 'अठारह सौ तेरह में', hold=5.5, size=44)


@sc(8, 'तीसरा हिस्सा मशीन का', 1830, cam='right')
def machine_vs_loom(S):
    P.room(S, (70, 70, 80), (46, 46, 54), yf=780)
    c = S.new(0.5)
    for i in range(7):
        x = 980 + i * 150
        P.col(c, (40, 44, 56)); c.rectangle(x, 500, 120, 290); c.fill(); P.col(c, (214, 218, 230)); c.rectangle(x + 10, 560, 100, 150); c.fill()
    for i in range(7):
        c = S.new(0.52); x = 980 + i * 150; P.col(c, (120, 130, 160)); c.rectangle(x + 4, 540, 112, 14); c.fill()
        S.set(xform=lambda t, i=i: (0, 80 + 80 * math.sin(9 * t + i), 0, 0, 0))
    c = S.new(0.5); P.col(c, (30, 30, 40)); c.rectangle(940, 440, 1500, 30); c.fill()
    P.loom(S, 420, 940, 440, 440, depth=0.7, cloth=(236, 226, 200)); c = S.new(0.72); P.pfig(c, 150, 950, 300, 'weaver')
    c = S.new(0.75); P.col(c, P.PAPER); c.rectangle(P.X0, 0, 1, 1); c.fill()
    P.hlabel(S, 'मिल का कपड़ा: सस्ता, और सस्ता', 'मिल का कपड़ा सस्ता था', hold=4.5, size=44)
    P.hlabel(S, 'हाथ का करघा क़ीमत से नहीं लड़ सका', 'हाथ का करघा', hold=4.5, size=44, accent=P.RED)


@sc(8, 'आँकड़े देखिए', 1896, cam='in')
def textile_numbers(S):
    P.ipanel(S)
    L.hbars(S, [('आयात · 1850', '£52 लाख', 52, 'बावन लाख pound', P.GOLD), ('आयात · 1896', '£1.84 करोड़', 184, 'एक करोड़ चौरासी लाख', P.RED),
                ('हाथ का सूत · पहले', '42 करोड़ pound वज़न', 420 * 0.44, 'क़रीब बयालीस करोड़', P.GREEN), ('हाथ का सूत · बाद में', '24 करोड़ pound वज़न', 240 * 0.44, 'घटकर चौबीस करोड़', (120, 150, 130))],
            title='भारत में बाहर का कपड़ा बढ़ा, हाथ का सूत घटा', y=300, h=84, gap=58, lab=380, w=700)


@sc(8, 'जो देश दुनिया को', 1850, cam='left')
def cotton_out_cloth_in(S):
    L.coast(S, 'gold', ys=520, sun=(400, 280), far=(150, 130, 100))
    L.vessel(S, 500, 640, 520, depth=0.55, drift=(-6, 0)); L.vessel(S, 1500, 620, 460, depth=0.55, ph=2, drift=(5, 0), hull=(40, 40, 50))
    c = S.new(0.75); P.ground(c, 800, (150, 120, 84), (84, 64, 46))
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(244, 240, 232)), 160, 990, 4, 3, 150, gap=8)
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.62, rgb=(200, 206, 226)), 1260, 990, 4, 3, 150, gap=8)
    P.hlabel(S, 'बाहर: कच्ची रुई', 'वो कच्ची रुई बेचने लगा', hold=6, x=180, y=520, size=44)
    P.hlabel(S, 'अंदर: तैयार कपड़ा', 'तैयार कपड़ा ख़रीदने लगा', hold=5, x=1280, y=520, size=44, accent=P.RED)
    P.hlabel(S, 'पूर्वी बंगाल के बहुत से बुनकर चले गए', 'पूर्वी बंगाल के बहुत से', hold=4.5, size=42)


@sc(8, 'यहाँ एक मशहूर कहानी', 1772, cam='in')
def thumbs_story(S):
    P.desk(S, (70, 50, 40))
    c = S.new(0.6); P.paper(c, 700, 580, 700, 860, title='रिपोर्ट · 1772', lines=14, rot=-4, tsize=56); P.paper(c, 1150, 620, 620, 780, lines=16, rot=6)
    c = S.new(0.66); P.col(c, (40, 30, 26)); c.set_line_width(26); c.arc(1000, 520, 170, 0, 6.2832); c.stroke(); P.col(c, (255, 255, 255), 0.14); c.arc(1000, 520, 158, 0, 6.2832); c.fill(); P.line(c, [(1125, 645), (1330, 850)], (60, 40, 30), 34)
    S.set(xform=lambda t: (60 * math.sin(0.35 * t), 30 * math.sin(0.27 * t + 1), 0, 0, 0))
    c = S.new(0.6); P.candle(S, c, 1700, 300, 130, 0.6, r=440)
    P.hlabel(S, 'अँगूठे काटने की कहानी', 0.0, hold=5.5)
    P.hlabel(S, 'पक्का सबूत नहीं मिला', 'इसका पक्का सबूत नहीं', sub='माना जाता है: 1772 की रिपोर्ट को ग़लत पढ़ा गया', hold=7, accent=P.RED)
    P.hlabel(S, 'करघे duty, नियमों और मशीन से चुप हुए', 'करघे duty, नियमों', hold=4, size=42)


@sc(8, 'और यहाँ भी इतिहासकार', 1900, cam='right')
def two_explanations(S):
    P.ipanel(S)
    P.big(S, 'वजह क्या थी? इतिहासकार एकमत नहीं', 960, 180, 54, P.PAPER)
    P.card(S, 520, 560, 700, 440, 'औपनिवेशिक नीति का सीधा नतीजा', 'Bagchi जैसे अर्थशास्त्री', at='Bagchi जैसे अर्थशास्त्री', icon=L.ic_scroll, accent=P.RED, tsize=40)
    P.card(S, 1400, 560, 700, 440, 'मुग़ल सल्तनत का बिखरना + England की फ़ैक्टरियाँ', 'Williamson और Clingingsmith', at='Williamson और Clingingsmith', icon=L.ic_house, accent=P.GOLD, tsize=36)
    P.hlabel(S, 'नतीजे पर कोई बहस नहीं', 'लेकिन नतीजे पर', hold=4)
