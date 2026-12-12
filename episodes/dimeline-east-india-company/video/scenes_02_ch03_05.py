# Chapter 3 (Plassey), chapter 4 (Buxar and the diwani), chapter 5 (the 1770 famine).
import math, random
L = P.EIC; sc = L.sc
BENG = ((150, 176, 120), (96, 120, 80))


def river(S, kind='day', ys=560, far=(110, 150, 110), sun=None, clouds=0.3, wat=((110, 150, 160), (50, 84, 100)), bank=760, gnd=((150, 150, 96), (96, 100, 60))):
    """Bengal river view: sky, far bank with trees, water, near bank.  Returns the near-bank context."""
    P.bsky(S, kind, yh=ys + 40, sun=sun, clouds=clouds)
    c = S.new(0.42); P.ridge(c, ys - 6, 10, 5, far, freq=1 / 1300, bottom=ys + 8); P.woods(c, -400, 2400, lambda x: ys, 46, 50, 110, 'oak', P.mix(far, (0, 0, 0), 0.25), 6)
    c = S.new(0.55); P.water(S, c, ys, bank + 40, wat[0], wat[1], depth=0.55, n=70, amax=0.4)
    c = S.new(0.7); P.ground(c, bank, gnd[0], gnd[1])
    return c


@sc(3, None, 1756, cam='in')
def map_1756(S):
    L.chmap(S, 3, 'Plassey और बंगाल का ख़ज़ाना', dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['murshidabad'] + ('मुर्शिदाबाद',), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')],
            note='1756: Company के पास अब भी सिर्फ़ चौकियाँ')


@sc(3, 'उम्र बाईस-तेईस साल', 1756, cam='right')
def young_nawab(S):
    c = river(S, 'dawn', sun=(1500, 330))
    c = S.new(0.6)
    P.col(c, (236, 220, 190)); c.rectangle(200, 470, 760, 300); c.fill()
    for x in (260, 580, 900):
        P.col(c, (236, 220, 190)); c.arc(x, 470, 70, 3.1416, 6.2832); c.fill(); P.line(c, [(x, 400), (x, 360)], (226, 190, 110), 5)
    for x in range(250, 940, 115):
        P.col(c, (120, 80, 60)); c.move_to(x, 760); c.line_to(x, 600); c.curve_to(x, 540, x + 60, 540, x + 60, 600); c.line_to(x + 60, 760); c.fill()
    P.col(c, (214, 196, 160)); c.rectangle(160, 760, 860, 26); c.fill()
    P.pfig(c, 620, 472, 150, 'noble', rgb=(150, 60, 50), back=True)
    for i, x in enumerate((1250, 1600)):
        c = S.new(0.66); P.boat(c, x, 700 + i * 40, 230, (60, 40, 30)); P.bob(S, 4, 0.8, 1.2, i, (x, 700), drift=(-5, 0))
    P.hlabel(S, 'सिराज-उद-दौला', 0.0, sub='बंगाल के नए नवाब · अप्रैल 1756', hold=4.5)
    t = 'Company Calcutta में बिना इजाज़त'
    c = S.new(0.3, at=t, fade=1.0); P.sky(c, P.BSKY['haze'][0], P.BSKY['haze'][1], yh=700)
    c = S.new(0.55, at=t, fade=1.0); P.lgrad(c, 0, 760, 0, 1300, [(0, (110, 150, 160)), (1, (50, 84, 100))]); c.rectangle(P.X0, 760, 2880, 600); c.fill()
    P.ground(c, 700, (150, 150, 96), (110, 110, 70), bottom=770)
    P.fort(c, 960, 704, 1100, 150, (206, 180, 150), towers=5)
    for x in (560, 1360):       # scaffolding on new bastions
        for k in range(4):
            P.line(c, [(x - 90 + k * 60, 704), (x - 90 + k * 60, 470)], (110, 80, 50), 4); P.line(c, [(x - 90, 500 + k * 55), (x + 90, 500 + k * 55)], (110, 80, 50), 3)
    c = S.new(0.75, at='और नवाब की फ़ौज ने Calcutta', fade=1.0)
    P.army(c, -300, 2300, 900, 1050, 4, 50, 110, (40, 110, 90), seed=3)
    P.hlabel(S, 'Calcutta · बिना इजाज़त क़िलेबंदी', t, hold=6, size=42)
    P.hlabel(S, 'नवाब की फ़ौज ने Calcutta ले लिया', 'और नवाब की फ़ौज ने Calcutta', hold=4, size=42)


@sc(3, 'Madras से Robert Clive', 1757, cam='up')
def clive_sails(S):
    proj, clip = L.imapx(S, dots=[L.DOT['madras'] + ('Madras', 'r'), L.DOT['calcutta'] + ('Calcutta',)], lon0=85, lat0=18, k=62, size=44)
    route = [proj(80.6, 13.1), proj(83, 14.5), proj(86.5, 17.5), proj(88.4, 20.5), proj(88.3, 22.3)]
    P.curve(S, 0.6, route, P.RED, 0.5, 7.0, w=7)
    for i in range(5):
        c = S.new(0.62); P.ship(c, 0, 0, 90)
        def xf(t, i=i):
            u = min(0.999, max(0.0, (t - 0.5 - i * 0.35) / 7.5)) * (len(route) - 1); k = int(u); f = u - k
            p, q = route[k], route[min(k + 1, len(route) - 1)]
            return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f + 3 * math.sin(t * 1.3 + i), 0, 0, 0)
        S.set(xform=xf)
    P.hlabel(S, 'Robert Clive', 0.0, sub='Madras से बंगाल की तरफ़', hold=4)
    P.hlabel(S, '5 जहाज़ · क़रीब 1,500 सैनिक', 'पाँच जहाज़', hold=4.5)
    P.hlabel(S, 'जनवरी 1757 · Calcutta वापस', 'जनवरी सत्रह सौ सत्तावन', hold=5)


@sc(3, 'यहाँ से लड़ाई मैदान', 1757, cam='in')
def secret_deal(S):
    P.room(S, (60, 44, 46), (40, 28, 26), yf=780, window=(1420, 180, 280, 360, (20, 28, 60)))
    c = S.new(0.55)
    for x in (160, 420):
        P.chest(c, x, 800, 230, fill='gold', seed=x)
    P.ledger(c, 300, 560, 220, 60)
    c = S.new(0.65); P.col(c, (80, 50, 34)); P.rrect(c, 560, 700, 900, 60, 12); c.fill(); c.rectangle(620, 760, 30, 220); c.fill(); c.rectangle(1370, 760, 30, 220); c.fill()
    P.paper(c, 1010, 690, 300, 70, lines=3, seal=P.RED, rot=3); P.candle(S, c, 760, 700, 120, 0.65, r=420, strength=0.6)
    c = S.new(0.8)
    P.pfig(c, 620, 1040, 420, 'noble', rgb=(150, 110, 40), back=True); P.pfig(c, 1010, 1060, 430, 'noble', rgb=(40, 90, 110), back=True); P.pfig(c, 1400, 1040, 420, 'coat', back=True)
    P.hlabel(S, 'जगत सेठ', 'जगत सेठ', sub='बंगाल का सबसे बड़ा साहूकार घराना', hold=5)
    P.hlabel(S, 'मीर जाफ़र', 'नवाब का सेनापति मीर जाफ़र', sub='नवाब का सेनापति', hold=5)
    P.hlabel(S, 'गुप्त समझौता', 'एक गुप्त समझौता', sub='मीर जाफ़र को गद्दी · Company को भारी रक़म', hold=7)


def plassey_field(S, kind='day', rain=False):
    c = river(S, kind, ys=470, bank=540, clouds=0.45 if kind == 'storm' else 0.3, gnd=((140, 150, 90), (90, 100, 60)), wat=((110, 140, 150), (70, 100, 110)))
    return c


@sc(3, 'तेईस जून सत्रह सौ सत्तावन', 1757, cam='right')
def plassey_wide(S):
    plassey_field(S)
    c = S.new(0.72)
    P.woods(c, -300, 500, lambda x: 640, 26, 90, 170, 'oak', (50, 80, 46), 2)
    P.army(c, 120, 620, 720, 800, 3, 22, 70, (176, 50, 44), seed=1)
    for x in (300, 420, 540):
        P.cannon(c, x, 830, 60)
    P.army(c, 900, 2300, 620, 860, 7, 60, 74, (40, 110, 96), seed=2)
    for x in (1050, 1400, 1750, 2050):
        P.beast(c, 'mastodon', x, 700, 90, rgb=(80, 80, 86), flip=True); P.col(c, (190, 60, 50)); c.rectangle(x - 26, 590, 52, 30); c.fill()
    for x in range(940, 2300, 150):
        P.cannon(c, x, 880, 70, flip=True)
    P.hlabel(S, 'पलासी · 23 जून 1757', 0.0, sub='भागीरथी नदी के किनारे', hold=6)
    P.counter(S, 'Clive की फ़ौज', 0, 3000, 'क़रीब तीन हज़ार सैनिक', fmt=lambda v: '≈ ' + P.inr(round(v, -2)), secs=1.2, w=440, x=1420)
    P.counter(S, 'नवाब की फ़ौज · 50+ तोपें', 0, 50000, 'क़रीब पचास हज़ार', fmt=lambda v: '≈ ' + P.inr(round(v, -3)), secs=1.5, w=440, x=1420)


@sc(3, 'लड़ाई के बीच तेज़ बारिश', 1757, cam='left')
def plassey_rain(S):
    plassey_field(S, 'storm')
    c = S.new(0.72)
    P.army(c, -200, 560, 740, 860, 3, 26, 90, (176, 50, 44), seed=1)
    for x in (140, 330, 520):
        P.cannon(c, x, 900, 90)
    c = S.new(0.74, at='अपना बारूद तिरपाल', fade=0.8)
    for x in (140, 330, 520):
        P.fillp(c, [(x - 80, 900), (x - 40, 820), (x + 90, 812), (x + 130, 900)], (120, 110, 84))
    c = S.new(0.72)
    P.army(c, 1050, 1700, 700, 860, 4, 26, 84, (40, 110, 96), seed=2)
    for x in (1100, 1300, 1500):
        P.cannon(c, x, 900, 90, flip=True)
    P.smoke(S, 1000, 830, 0.74, n=4, rise=90, r=60, rgb=(220, 220, 220), a=0.4, rate=0.25)
    c = S.new(0.72); P.army(c, 1820, 2350, 660, 860, 6, 22, 84, (70, 80, 110), seed=7)      # Mir Jafar's division, standing still
    P.rain(S, 30)
    c = S.new(0.76, at='और मीर जाफ़र की टुकड़ी', fade=0.5); P.col(c, P.GOLD); c.set_line_width(6); c.set_dash([18, 12]); P.rrect(c, 1560, 560, 420, 340, 20); c.stroke(); c.set_dash([])
    P.hlabel(S, 'Company: बारूद तिरपाल के नीचे', 'अपना बारूद तिरपाल', hold=4, size=42)
    P.hlabel(S, 'नवाब का बारूद भीग गया', 'नवाब की फ़ौज का बारूद', hold=3.5, size=42)
    P.hlabel(S, 'मीर मदन', 'सेनापति मीर मदन', sub='नवाब के वफ़ादार सेनापति · हमले में मारे गए', hold=4)
    P.hlabel(S, 'मीर जाफ़र की टुकड़ी: खड़ी रही', 'और मीर जाफ़र की टुकड़ी', hold=5, accent=P.RED)


@sc(3, 'शाम तक सब ख़त्म', 1757, cam='in')
def plassey_dusk(S):
    c = river(S, 'dusk', ys=500, bank=620, sun=(1500, 470, 44), wat=((150, 110, 110), (60, 50, 80)), gnd=((96, 90, 70), (50, 46, 44)), far=(70, 70, 90))
    c = S.new(0.75)
    for x in (300, 520, 1500, 1720):
        P.tent(c, x, 800, 200, 130, (150, 140, 120))
    P.cannon(c, 900, 900, 110); P.cannon(c, 1200, 930, 110, flip=True)
    P.smoke(S, 700, 760, 0.76, n=4, rise=200, r=70, rgb=(150, 140, 140), a=0.3, rate=0.08)
    c = S.new(0.6); P.boat(c, 1100, 580, 160, (30, 26, 34)); P.bob(S, 3, 0.9, 1.0, 0, (1100, 580), drift=(-9, 0))
    P.counter(S, 'मारे गए · Company', 0, 22, 'Company के बाईस', fmt=lambda v: '%d' % round(v), secs=0.8, w=400, x=1460)
    P.counter(S, 'मारे गए · नवाब की तरफ़', 0, 500, 'क़रीब पाँच सौ', fmt=lambda v: '≈ %d' % round(v), secs=1.0, w=400, x=1460)
    P.hlabel(S, '2 जुलाई 1757', 'दो जुलाई को', sub='सिराज-उद-दौला की हत्या · मीरन के हुक्म पर', hold=6)


@sc(3, 'अब पैसे की बात', 1757, cam='right')
def treasury(S):
    P.room(S, (70, 60, 56), (50, 40, 36), yf=740)
    c = S.new(0.5)
    for x in range(-200, 2300, 420):
        P.col(c, (50, 42, 40)); c.move_to(x, 740); c.line_to(x, 330); c.curve_to(x, 150, x + 300, 150, x + 300, 330); c.line_to(x + 300, 740); c.fill()
    c = S.new(0.7)
    for i, x in enumerate((220, 620, 1020, 1420, 1800)):
        P.chest(c, x, 900 + (i % 2) * 40, 330, fill='silver' if i % 3 else 'gold', seed=i)
    P.coinpile(c, 820, 1010, 500, 110, n=160, r=13); P.coinpile(c, 1500, 1020, 380, 90, n=100, r=13, kind='gold')
    for x in (400, 1250):
        S.glow(x, 560, 420, (255, 190, 100), 0.6, strength=0.5, flicker=0.3, rate=1.8)
    P.coinfall(S, 560, 1100, 700, 980, n=10, depth=0.7, r=13, speed=140)
    P.counter(S, 'समझौते में वादा', 0, 22000000, 'दो करोड़ बीस लाख रुपये', fmt=lambda v: '₹%.1f करोड़' % (v / 1e7), secs=2.2)
    P.hlabel(S, 'मुर्शिदाबाद का ख़ज़ाना', 0.0, hold=4)
    P.hlabel(S, 'आधा फ़ौरन', 'आधा फ़ौरन दिया जाएगा', sub='⅔ सिक्कों में · ⅓ जवाहरात में', hold=7)


@sc(3, 'इतिहासकार William Dalrymple', 1757, cam='left')
def hundred_boats(S):
    P.bsky(S, 'gold', yh=520, sun=(400, 300), clouds=0.3)
    c = S.new(0.42); P.ridge(c, 470, 10, 5, (120, 130, 90), freq=1 / 1300, bottom=490); P.woods(c, -400, 2400, lambda x: 474, 40, 50, 100, 'oak', (80, 100, 60), 6)
    c = S.new(0.5); P.water(S, c, 480, 1350, (150, 150, 130), (60, 80, 90), depth=0.5, n=120, amax=0.4)
    rd = random.Random(4)
    for row, (y, w, dep) in enumerate([(560, 110, 0.52), (640, 160, 0.58), (740, 230, 0.66), (870, 320, 0.76), (1010, 420, 0.9)]):
        n = [12, 9, 7, 5, 4][row]
        for i in range(n):
            x = -300 + (2700 / n) * i + rd.uniform(-40, 40)
            c = S.new(dep); P.boat(c, x, y, w, (60, 40, 28), sail=row % 2 == 0)
            for k in range(3):
                P.crate(c, x - w * 0.2 + k * w * 0.2, y - w * 0.12, w * 0.17, rgb=(120, 80, 46))
            P.coinpile(c, x + w * 0.02, y - w * 0.27, w * 0.3, w * 0.07, n=14, r=max(2.5, w * 0.022))
            P.bob(S, w * 0.015, 0.8, 0.9, i + row, (x, y), drift=(-(4 + row * 2.2), 0))
    P.counter(S, 'Company के ख़ज़ाने में', 0, 25, 'क़रीब पच्चीस लाख pound', fmt=lambda v: '≈ £%d लाख' % round(v), secs=2.5, src='William Dalrymple के मुताबिक़')
    P.counter(S, 'Clive का अपना हिस्सा', 0, 2.34, 'क़रीब दो लाख चौंतीस हज़ार', fmt=lambda v: '≈ £%.2f लाख' % v, secs=2.0)
    P.hlabel(S, '100 नावें · गंगा के रास्ते', 'सौ नावों में लादकर', sub='मुर्शिदाबाद → Fort William, Calcutta', hold=7)


@sc(3, 'Plassey के साथ बहाव', 1757, cam='in')
def flow_reverses(S):
    proj, clip = L.imapx(S, hatch=['bengal'], dots=[L.DOT['calcutta'] + ('Calcutta',)], lon0=84, lat0=19, k=56, size=44)
    cx, cy = proj(88.3, 22.2)
    c = S.new(0.6, until='अब वहाँ से दौलत', fade=0.8); P.flow(c, [proj(86, 5), proj(88.5, 12), proj(88.6, 20)], P.SILVER, w=16, a=0.9, head=46)
    c = S.new(0.6, at='अब वहाँ से दौलत', fade=0.8); P.flow(c, [proj(88.6, 20), proj(88.5, 12), proj(86, 5)], P.RED, w=16, a=0.95, head=46)
    P.coinfall(S, cx - 200, cx + 30, cy + 60, cy + 600, n=9, depth=0.62, r=13, speed=110, at='अब वहाँ से दौलत')
    P.hlabel(S, 'पहले: चाँदी बंगाल में आती थी', 'जिस बंगाल में अब तक', hold=3.8, size=44, accent=P.SILVER)
    P.hlabel(S, 'अब: दौलत बंगाल से बाहर', 'अब वहाँ से दौलत', hold=6, size=44, accent=P.RED)


# ---------------- Chapter 4 ----------------
@sc(4, None, 1764, cam='in')
def map_1764(S):
    L.chmap(S, 4, 'Buxar और दीवानी', hatch=['bengal'], dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['buxar'] + ('Buxar',), L.DOT['allahabad'] + ('इलाहाबाद', 'r'), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')],
            note='1764: बंगाल में Company का असर (धारीदार), अभी राज नहीं')


@sc(4, 'कुछ साल बाद बंगाल', 1764, cam='right')
def three_allies(S):
    c = L.land(S, 'haze', yh=600, gnd=((176, 166, 110), (110, 104, 70)), sun=(300, 260))
    for i, (x, colr) in enumerate([(360, (40, 110, 96)), (960, (150, 110, 40)), (1560, (120, 50, 60))]):
        c = S.new(0.6 + i * 0.02)
        for k in range(5):
            P.tent(c, x - 240 + k * 120, 700 + (k % 2) * 30, 130, 90, (226, 214, 190))
        P.army(c, x - 280, x + 280, 760, 860, 3, 16, 80, colr, seed=i)
        P.line(c, [(x, 700), (x, 380)], (70, 50, 40), 6); P.fillp(c, [(x, 380), (x + 150, 410), (x, 450)], colr)
    P.hlabel(S, 'मीर क़ासिम', 0.0, sub='बंगाल के नवाब', hold=5)
    P.hlabel(S, 'शुजा-उद-दौला', 'अवध के नवाब शुजा-उद-दौला', sub='अवध के नवाब', hold=5)
    P.hlabel(S, 'शाह आलम द्वितीय', 'मुग़ल बादशाह शाह आलम', sub='मुग़ल बादशाह', hold=5)


@sc(4, 'बाईस अक्टूबर सत्रह सौ चौंसठ', 1764, cam='left')
def buxar(S):
    c = river(S, 'day', ys=480, bank=560, gnd=((166, 156, 100), (100, 96, 60)))
    c = S.new(0.6); P.fort(c, 300, 600, 520, 110, (190, 160, 120), towers=3)
    c = S.new(0.72)
    P.army(c, 100, 800, 760, 900, 4, 30, 84, (176, 50, 44), seed=1); P.army(c, 1100, 2300, 700, 900, 6, 50, 84, (70, 110, 90), seed=2)
    for x in (300, 500, 700):
        P.cannon(c, x, 940, 90)
    for x in (1250, 1500, 1750):
        P.cannon(c, x, 940, 90, flip=True)
    for x in (860, 960, 1060):
        P.smoke(S, x, 860, 0.74, n=5, rise=130, r=80, rgb=(236, 232, 226), a=0.5, rate=0.2)
    P.hlabel(S, 'Buxar · 22 अक्टूबर 1764', 0.0, sub='बिहार · गंगा के किनारे', hold=6)
    P.hlabel(S, 'Hector Munro', 'Hector Munro', sub='Company की फ़ौज की कमान', hold=4)
    P.hlabel(S, 'Company जीत गई', 'और Company जीत गई', hold=6, accent=P.RED)


@sc(4, 'अगस्त सत्रह सौ पैंसठ, इलाहाबाद', 1765, cam='in')
def allahabad_grant(S):
    P.bsky(S, 'gold', yh=700, clouds=0.2)
    c = S.new(0.4); P.fillp(c, [(-300, 760), (300, 140), (1620, 140), (2220, 760)], (150, 60, 50)); P.fillp(c, [(300, 140), (960, 20), (1620, 140)], (120, 44, 40))
    for x in range(380, 1600, 130):
        P.line(c, [(x, 150), (x - (960 - x) * 0.45, 760)], (226, 190, 110), 3, 0.5)
    c = S.new(0.5); P.ground(c, 760, (176, 60, 50), (90, 30, 30))
    P.col(c, (226, 190, 110)); P.rrect(c, 700, 560, 520, 210, 16); c.fill(); P.col(c, (120, 40, 40)); P.rrect(c, 730, 590, 460, 180, 12); c.fill()
    c = S.new(0.7)
    P.prow(c, 150, 640, 980, 3, 330, 'noble', seed=3); P.prow(c, 1300, 1800, 980, 3, 330, 'coat', seed=4)
    c = S.new(0.8)
    P.pfig(c, 760, 1060, 460, 'noble', rgb=(226, 190, 110), back=True); P.pfig(c, 1170, 1060, 460, 'coat', back=True)
    c = S.new(0.82, at='बादशाह Company को', fade=0.6); P.paper(c, 965, 640, 190, 250, title='दीवानी', lines=5, seal=P.RED, rot=-8, tsize=40)
    P.hlabel(S, 'इलाहाबाद · अगस्त 1765', 0.0, sub='Clive और शाह आलम के बीच समझौता', hold=6)
    P.hlabel(S, 'दीवानी: बंगाल · बिहार · उड़ीसा', 'बंगाल, बिहार और उड़ीसा की', hold=5)


@sc(4, 'दीवानी का मतलब', 1765, cam='right')
def diwani_meaning(S):
    P.desk(S, (84, 40, 36))
    c = S.new(0.6); P.paper(c, 620, 560, 760, 860, title='दीवानी', sub='लगान और tax वसूलने का हक़', lines=9, seal=P.RED, rot=-3, tsize=84)
    proj, clip = None, None
    c = S.new(0.62); P.rrect(c, 1120, 300, 640, 480, 16); P.col(c, (30, 84, 128)); c.fill()
    c.save(); P.rrect(c, 1120, 300, 640, 480, 16); c.clip()
    pr = lambda lo, la: (1440 + (lo - 87) * 46, 540 - (la - 23.5) * 50)
    P.blob(c, [pr(80, 30), pr(96, 29), pr(97, 20), pr(88, 21.5), pr(86, 19), pr(80, 13), pr(77, 20)], (228, 210, 172))
    P.blob(c, [pr(*p) for p in P.REGIONS['bengal']], P.RED, 0.9, tension=0.35); c.restore()
    for s, lo, la in [('बंगाल', 89.5, 23.6), ('बिहार', 85.3, 25.4), ('उड़ीसा', 86.2, 21.4)]:
        P.htext(c, s, pr(lo, la)[0], pr(lo, la)[1], 34, P.PAPER, align='c', shadow=0.8)
    P.counter(S, 'बादशाह को हर साल', 0, 26, 'छब्बीस लाख रुपये', fmt=lambda v: '₹%d लाख' % round(v), secs=1.5, w=480, x=1380, y=800)
    P.hlabel(S, 'अवध का हर्जाना: ₹50 लाख', 'पचास लाख रुपये हर्जाना', hold=4.5)


@sc(4, 'Dalrymple इस पल को', 1765, cam='left')
def clerks_swap(S):
    P.room(S, (150, 120, 90), (110, 80, 56), yf=760, window=(260, 200, 300, 360, (180, 200, 220)))
    c = S.new(0.6)
    for x in (700, 1100, 1500):
        P.col(c, (90, 60, 40)); c.rectangle(x - 130, 700, 260, 22); c.fill(); c.rectangle(x - 110, 722, 16, 120); c.fill(); c.rectangle(x + 94, 722, 16, 120); c.fill()
        P.ledger(c, x, 690, 170, 44)
    c = S.new(0.7, until='और उनकी जगह Clive', fade=0.9)
    for x in (700, 1100, 1500):
        P.pfig(c, x, 850, 250, 'clerk', rgb=(40, 110, 100))
    c = S.new(0.7, at='और उनकी जगह Clive', fade=0.9)
    for x in (700, 1100, 1500):
        P.pfig(c, x, 850, 250, 'clerk', rgb=(150, 50, 46))
    P.coinpile(c, 900, 700, 120, 40, n=30, r=8)
    P.hlabel(S, 'मुग़ल लगान अफ़सर हटे', 'अपने लगान अफ़सर हटा दिए', hold=4, size=44)
    P.hlabel(S, 'उनकी जगह: Company के व्यापारी', 'और उनकी जगह Clive', hold=5, size=44, accent=P.RED)


@sc(4, 'अब इसे पैसे की नज़र', 1765, cam='in')
def before_1765(S):
    P.ipanel(S)
    L.chain(S, [('England की चाँदी', 'जहाज़ से आती है', 0.2, L.ic_silver, P.SILVER), ('बंगाल का बुनकर', 'चाँदी लेकर कपड़ा देता है', 2.6, L.ic_weaver, P.GREEN),
                ('कपड़ा England जाता है', None, 5.0, L.ic_ship, P.GOLD)], title='1765 से पहले', h=440)


@sc(4, 'सत्रह सौ पैंसठ के बाद: Company', 1765, cam='right')
def after_1765(S):
    P.ipanel(S)
    L.chain(S, [('किसान से लगान', 'बंगाल', 'किसानों से लगान', L.ic_farmer, P.RED), ('वही पैसा बुनकर को', 'कपड़े की क़ीमत', 'उसी पैसे से बंगाल के बुनकरों', L.ic_weaver, P.GREEN),
                ('कपड़ा England में बिका', None, 'England में वो माल बिकता है', L.ic_ship, P.GOLD), ('पूरी क़ीमत Company की', 'England से चाँदी: 0', 'पूरी क़ीमत Company की जेब', L.ic_goldcoins, P.RED)],
            title='1765 के बाद', y=600, h=420, tsize=32)
    P.counter(S, 'आमदनी का हिस्सा · माल ख़रीदने में', 0, 33, 'क़रीब एक-तिहाई हिस्सा', fmt=lambda v: '≈ ⅓' if v > 32 else '%d%%' % round(v), est=True, src='Utsa Patnaik के मुताबिक़', secs=1.5, w=520, x=1340, y=60)
    P.hlabel(S, 'माल भारत का · पैसा भी भारत का', 'यानी माल भारत का', hold=7, accent=P.RED)


@sc(4, 'इंतज़ाम भी अजीब था', 1765, cam='left')
def dual_rule(S):
    P.room(S, (96, 70, 66), (60, 40, 36), yf=780)
    c = S.new(0.6)
    P.col(c, (226, 190, 110)); P.rrect(c, 330, 380, 360, 420, 30); c.fill(); P.col(c, (120, 40, 50)); P.rrect(c, 370, 430, 280, 300, 20); c.fill(); P.col(c, (196, 160, 90)); c.rectangle(300, 780, 420, 60); c.fill()
    P.pfig(c, 510, 800, 330, 'noble', rgb=(40, 110, 100))
    P.col(c, (80, 50, 34)); c.rectangle(1150, 640, 520, 30); c.fill(); c.rectangle(1180, 670, 24, 220); c.fill(); c.rectangle(1620, 670, 24, 220); c.fill()
    P.chest(c, 1300, 640, 240, fill='gold'); P.ledger(c, 1540, 628, 180, 46); P.pfig(c, 1420, 900, 300, 'clerk', rgb=(150, 50, 46))
    P.coinfall(S, 1230, 1370, 360, 520, n=6, depth=0.6, r=11, speed=120, kind='gold')
    P.hlabel(S, 'नवाब: ज़िम्मेदारी', 'ज़िम्मेदारी उनकी', hold=8, x=300, y=200, size=46)
    P.hlabel(S, 'Company: पैसा', 'पैसा Company का', hold=7, x=1230, y=200, size=46, accent=P.RED)
    P.hlabel(S, 'दोहरी हुकूमत', 'इसे दोहरी हुकूमत', hold=5)


@sc(4, 'और Company ने वसूली', 1769, cam='in')
def tax_up(S):
    L.taxtable(S, 'लगान वसूली')
    P.counter(S, 'बंगाल का लगान · 1764 के बाद', 0, 30, 'क़रीब तीस percent', fmt=lambda v: '+%d%%' % round(v), secs=1.8)
    P.hlabel(S, 'पाँच साल बाद: बारिश नहीं हुई', 'पाँच साल बाद बारिश', hold=5, accent=P.RED)


# ---------------- Chapter 5 ----------------
@sc(5, None, 1770, cam='in')
def map_1770(S):
    L.chmap(S, 5, 'बंगाल का अकाल', regs=['bengal'], dots=[L.DOT['calcutta'] + ('Calcutta',), L.DOT['murshidabad'] + ('मुर्शिदाबाद',), L.DOT['madras'] + ('Madras',), L.DOT['bombay'] + ('Bombay', 'r')],
            note='1770: बंगाल, बिहार और उड़ीसा का लगान Company के हाथ')


def dryland(S, kind='dry'):
    c = L.land(S, kind, yh=560, far=(170, 150, 110), gnd=((196, 166, 110), (130, 100, 64)), clouds=0.0, sun=(1400, 220, 46))
    rd = random.Random(3)
    for i in range(120):
        x = rd.uniform(-400, 2300); y = rd.uniform(620, 1300); l = rd.uniform(40, 160) * (y / 900)
        P.line(c, [(x, y), (x + l * 0.6, y + rd.uniform(-12, 12)), (x + l, y + rd.uniform(-20, 20))], (90, 64, 40), 2.5, 0.6)
    S.drift('dust', 0.9, 500, 1100, (226, 200, 150), 0.25, v=(14, -1))
    return c


@sc(5, 'सत्रह सौ उनहत्तर में फ़सल', 1769, cam='right')
def failed_monsoon(S):
    c = dryland(S)
    c = S.new(0.7)
    P.col(c, (120, 96, 66)); c.save(); c.translate(600, 800); c.scale(1, 0.28); c.arc(0, 0, 330, 0, 6.2832); c.fill(); c.restore()
    for x in range(1000, 2200, 46):
        P.line(c, [(x, 900), (x + 10, 850)], (150, 130, 70), 3); P.line(c, [(x + 16, 905), (x + 4, 862)], (150, 130, 70), 3)
    P.tree(c, 1650, 720, 380, 'birch', (90, 70, 50), 5)
    P.hut(c, 260, 700, 220, 130, (150, 116, 80), roof=(170, 140, 90))
    P.hlabel(S, '1769 · फ़सल चौपट', 0.0, hold=4.5)
    P.hlabel(S, '1770 · बंगाल और बिहार में अकाल', 'बंगाल और बिहार में अकाल', hold=5, size=44)
    P.counter(S, 'अकाल की चपेट में', 3, 3, 'क़रीब तीन करोड़ लोग', fmt=lambda v: '≈ %d करोड़ लोग' % round(v), secs=1.5)


def lampfield(S, n_out_frac=0.34, at=None):
    P.bsky(S, 'night', yh=1300, clouds=0.0, stars=260)
    rd = random.Random(8); pts = []
    for r in range(7):
        y = 520 + r * 82; k = 9 + r * 2
        for i in range(k):
            pts.append((-200 + 2320 * (i + 0.5) / k + rd.uniform(-20, 20), y + rd.uniform(-8, 8), 0.5 + r * 0.07))
    c = S.new(0.6); P.ground(c, 470, (20, 22, 40), (8, 8, 16))
    out = set(rd.sample(range(len(pts)), int(len(pts) * n_out_frac)))
    t0 = S.time(at) if at else 0
    for j, (x, y, sc_) in enumerate(pts):
        c = S.new(0.6); P.col(c, (120, 70, 40)); c.save(); c.translate(x, y); c.scale(1, 0.45); c.arc(0, 0, 16 * sc_ * 1.6, 0, 6.2832); c.fill(); c.restore()
        g = S.glow(x, y - 12, 70 * sc_ * 1.5, (255, 170, 80), 0.6, strength=0.8, flicker=0.35, rate=2.0)
        if j in out:
            d = rd.uniform(0, 6); base = g.alpha
            g.alpha = lambda t, d=d, base=base: base(t) * (1 - P.smooth_((t - t0 - d) / 2.5))


@sc(5, 'कितने लोग मरे', 1770, cam='in')
def lamps_going_out(S):
    lampfield(S, 0.34, at='आबादी का क़रीब एक-तिहाई')
    P.hlabel(S, 'मई 1770 · Company के Directors का अंदाज़ा', 'मई सत्रह सौ सत्तर', hold=6, size=40)
    P.counter(S, 'आबादी का क़रीब ⅓', 0, 1, 'यानी लगभग एक करोड़', fmt=lambda v: '≈ %d करोड़ लोग' % round(v) if v > 0.5 else '…', est=True, src='उस वक़्त का अंदाज़ा · आज इस पर बहस है', secs=1.0)


@sc(5, 'आज के कुछ इतिहासकार', 1770, cam='left')
def estimates_range(S):
    P.ipanel(S)
    L.hbars(S, [('पुराना आँकड़ा', '70 लाख – 1 करोड़', 100, 0.0, P.RED), ('Rajat Datta', '≈ 12 लाख', 12, 'Rajat Datta का अनुमान', P.GOLD),
                ('लगभग सब सहमत', 'कम से कम 10 लाख', 10, 'कम से कम दस लाख', P.GREEN)], title='कितनी मौतें? हर आँकड़ा एक अनुमान है', y=360, lab=380, w=760)
    P.hlabel(S, 'Tim Dyson: 1 करोड़ भरोसे लायक़ नहीं', 'Tim Dyson भी', hold=5, size=40)


@sc(5, 'बारिश का न होना', 1770, cam='right')
def tax_during_famine(S):
    P.desk(S, (70, 46, 36))
    c = S.new(0.6, until='दस दिन बाद', fade=0.5); P.paper(c, 620, 560, 640, 760, title='लगान में 7% छूट', sub='जनवरी 1770 · सुझाव', lines=7, rot=-4, tsize=66)
    c = S.new(0.6, at='दस दिन बाद', fade=0.5); P.paper(c, 620, 560, 640, 760, title='लगान में 7% छूट', sub='जनवरी 1770 · सुझाव', lines=7, rot=-4, tsize=66, stamp='वापस')
    c = S.new(0.64, at='Council ने लगान दस percent', fade=0.5); P.paper(c, 1300, 600, 640, 760, title='लगान +10%', sub='1770 · वसूली का target', lines=7, rot=5, tsize=84, seal=P.RED)
    c = S.new(0.6); P.candle(S, c, 1780, 300, 130, 0.6, r=460)
    P.hlabel(S, 'सवाल: उसके बाद क्या किया गया?', 'सवाल ये है', hold=4.5, size=44)
    P.counter(S, 'अकाल के साल में लगान', 0, 10, 'Council ने लगान दस percent', fmt=lambda v: '+%d%%' % round(v), secs=1.2)


@sc(5, 'Company ने अपनी फ़ौज', 1770, cam='in')
def granary(S):
    c = dryland(S, 'dusk')
    c = S.new(0.7)
    P.col(c, (120, 100, 84)); c.rectangle(900, 420, 900, 460); c.fill(); P.fillp(c, [(860, 420), (1350, 280), (1840, 420)], (90, 60, 50))
    P.col(c, (40, 30, 26)); c.rectangle(1150, 560, 400, 320); c.fill()
    P.stack(c, lambda c, x, b, s: P.bale(c, x, b, s, s * 0.7, rgb=(214, 196, 150)), 1190, 872, 4, 3, 86, gap=4)
    for x in range(1150, 1560, 36):
        P.line(c, [(x, 560), (x, 880)], (30, 26, 26), 7)
    P.pfig(c, 1060, 885, 250, 'sepoy'); P.pfig(c, 1650, 885, 250, 'sepoy', flip=True)
    P.col(c, (110, 80, 54)); c.rectangle(180, 720, 420, 16); c.fill(); c.rectangle(200, 736, 14, 150); c.fill(); c.rectangle(566, 736, 14, 150); c.fill(); P.fillp(c, [(150, 620), (390, 540), (630, 620)], (150, 110, 70))
    P.hlabel(S, 'फ़ौज के लिए चावल का भंडार', 0.0, hold=5, size=44)
    P.hlabel(S, 'अनाज पर क़ब्ज़े के इल्ज़ाम', 'अनाज पर अपना क़ब्ज़ा', sub='Company के कुछ अफ़सर और उनके गुमाश्ते', hold=5, size=44)
    P.hlabel(S, 'राहत: ज़रूरत के सामने बहुत कम', 'राहत बाँटी गई', hold=4, size=44)


@sc(5, 'सबसे ज़्यादा मार उन पर', 1770, cam='left')
def silent_loom(S):
    P.room(S, (110, 90, 70), (84, 64, 46), yf=800, window=(1380, 240, 260, 300, (226, 200, 150)))
    P.loom(S, 760, 930, 520, 520, depth=0.6, cloth=(226, 214, 190), still=True)
    c = S.new(0.65)
    P.col(c, (96, 64, 40)); c.set_line_width(10); c.arc(1500, 820, 110, 0, 6.2832); c.stroke()
    for a in range(8):
        P.line(c, [(1500, 820), (1500 + 110 * math.cos(a * 0.785), 820 + 110 * math.sin(a * 0.785))], (96, 64, 40), 4)
    P.line(c, [(1380, 940), (1640, 940)], (96, 64, 40), 12)
    P.col(c, (150, 110, 70)); c.save(); c.translate(330, 880); c.scale(1, 0.5); c.arc(0, 0, 40, 0, 6.2832); c.fill(); c.restore()
    S.glow(330, 860, 260, (255, 170, 80), 0.65, strength=0.5, flicker=0.4, rate=2.2)
    S.drift('dust', 0.9, 200, 900, (236, 220, 180), 0.12, v=(3, -2))
    for s, at in [('कातने वाले', 'कातने वाले'), ('बुनकर', 'बुनकर, रेशम'), ('रेशम के कीड़े पालने वाले', 'रेशम के कीड़े'), ('नाव चलाने वाले', 'नाव चलाने वाले')]:
        P.hlabel(S, s, at, hold=3.0, size=44)
    P.hlabel(S, 'कुछ ज़िलों में मरने वालों में ⅓ से ½ कारीगर', 'कुछ ज़िलों में मरने वालों', hold=5, size=40, accent=P.RED)


@sc(5, 'सत्रह सौ इकहत्तर में हाल', 1771, cam='in')
def empty_village(S):
    c = L.land(S, 'haze', yh=560, far=(120, 140, 110), gnd=((150, 150, 96), (90, 96, 60)), clouds=0.25)
    c = S.new(0.6)
    for x in (300, 700, 1500):
        P.hut(c, x, 700, 230, 130, (130, 104, 76), roof=(150, 130, 84), door=True)
    c = S.new(0.66, at='कई जगह खेतों पर जंगल', fade=3.0)
    P.woods(c, -300, 2300, lambda x: 720 + 30 * math.sin(x / 200), 40, 160, 330, 'oak', (40, 76, 44), 9); P.grass(c, -400, 2400, 900, 900, (60, 100, 50), 60, 3)
    c = S.new(0.8); P.line(c, [(900, 960), (1180, 900)], (90, 60, 40), 10); P.line(c, [(1180, 900), (1240, 960)], (120, 120, 120), 9); P.line(c, [(900, 960), (860, 900)], (90, 60, 40), 8)
    P.grass(c, -400, 2400, 1000, 700, (120, 130, 70), 40, 5)
    P.hlabel(S, '1771 · खेत जोतने वाला कोई नहीं', 0.0, hold=5, size=44)
    t = 'क़रीब सौ साल बाद'
    c = S.new(0.3, at=t, fade=1.0); P.lgrad(c, 0, P.Y0, 0, P.Y1, [(0, (50, 34, 28)), (1, (90, 60, 40))]); c.rectangle(P.X0, P.Y0, 2880, 1620); c.fill()
    c = S.new(0.6, at=t, fade=1.0)
    P.col(c, (0, 0, 0), 0.35); P.rrect(c, 720, 250, 520, 660, 10); c.fill(); P.col(c, (120, 40, 36)); P.rrect(c, 700, 230, 520, 660, 10); c.fill()
    P.col(c, P.GOLD); c.set_line_width(4); P.rrect(c, 730, 260, 460, 600, 6); c.stroke(); P.htext(c, 'आनंदमठ', 960, 520, 92, P.GOLD, align='c'); P.htext(c, 'बंकिम चंद्र चट्टोपाध्याय', 960, 640, 34, P.PAPER, align='c', bold=False)
    c = S.new(0.6, at=t, fade=1.0); P.candle(S, c, 1500, 800, 150, 0.6, r=460)
    P.hlabel(S, 'अकाल ने Company का हिसाब भी हिला दिया', 'ख़ुद Company का हिसाब-किताब', hold=4, size=42, accent=P.RED)
