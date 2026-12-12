# Shared builders for the East India Company episode.  (scene, P, E are injected by video.py.)
# Other scene files reach these through P.EIC, because each scenes_*.py file is loaded on its own.
import math, random, types
L = types.SimpleNamespace(); P.EIC = L
DOT = {'surat': (72.8, 21.2), 'masuli': (81.1, 16.2), 'madras': (80.3, 13.1), 'bombay': (72.85, 19.0), 'calcutta': (88.36, 22.57),
       'murshidabad': (88.27, 24.18), 'plassey': (88.25, 23.8), 'buxar': (83.98, 25.57), 'allahabad': (81.85, 25.44), 'delhi': (77.2, 28.6),
       'meerut': (77.7, 29.0), 'kanpur': (80.35, 26.45), 'lucknow': (80.95, 26.85), 'jhansi': (78.57, 25.45), 'gwalior': (78.18, 26.22),
       'london': (-0.1, 51.5), 'canton': (113.3, 23.1), 'hongkong': (114.2, 22.3)}
L.DOT = DOT


def sc(ch, anchor, year, cam=None, amt=0.10):
    """Register a scene and add the Dimeline strip (brand + timeline year) on top of it."""
    def deco(f):
        def g(S):
            f(S); P.hud(S, year)
        scene(ch, anchor, cam=cam, amt=amt)(g)
        return f
    return deco
L.sc = sc


def land(S, kind='day', yh=640, far=(150, 170, 150), gnd=((176, 160, 110), (120, 104, 70)), sun=None, clouds=0.3, ridge=True, seed=1, stars=0):
    """Sky, far ridge and ground.  Returns the ground context."""
    P.bsky(S, kind, yh=yh + 60, sun=sun, clouds=clouds, stars=stars)
    if ridge:
        c = S.new(0.4); P.ridge(c, yh - 10, 30, seed, far, P.mix(far, (0, 0, 0), 0.2), freq=1 / 900)
    c = S.new(0.6); P.ground(c, yh + 30, gnd[0], gnd[1])
    return c
L.land = land


def coast(S, kind='day', ys=600, sun=None, clouds=0.3, sea=((40, 110, 150), (14, 50, 84)), far=None, seed=1, stars=0):
    """Sky and sea, with an optional far shore.  Draw ships on new layers afterwards."""
    P.bsky(S, kind, yh=ys + 40, sun=sun, clouds=clouds, stars=stars)
    if far:
        c = S.new(0.4); P.ridge(c, ys - 8, 14, seed, far, freq=1 / 1200, bottom=ys + 6)
    P.bsea(S, ys, sea[0], sea[1])
L.coast = coast


def vessel(S, x, y, w, depth=0.7, ph=0.0, drift=(0, 0), **kw):
    c = S.new(depth); P.ship(c, x, y, w, **kw); P.bob(S, amp=w * 0.012, rot=0.6, ph=ph, pivot=(x, y), drift=drift)
    return c
L.vessel = vessel


def imapx(S, regs=(), hatch=(), new=(), dots=(), lon0=80.5, lat0=22.0, k=40, crown=False, names=True, size=30):
    """India map with Company territory.  new = [(region, phrase)] regions that fill in when spoken."""
    proj, clip = P.imap(S, lon0, lat0, k)
    colr = (70, 96, 176) if crown else P.RED
    for r in regs:
        P.region(S, proj, clip, P.REGIONS[r], colr)
    for r in hatch:
        P.region(S, proj, clip, P.REGIONS[r], colr, hatch=True)
    for (r, at) in new:
        P.region(S, proj, clip, P.REGIONS[r], colr, at=at, fade=1.0)
    if dots:
        c = S.new(0.55)
        for d in dots:
            if isinstance(d, str):
                d = DOT[d] + (None,)
            P.mdot(c, proj, d[0], d[1], d[2] if names else None, size=size, align=d[3] if len(d) > 3 else 'l')
    return proj, clip
L.imapx = imapx


def chmap(S, num, title, regs=(), hatch=(), new=(), dots=(), note=None, lon0=69.0, lat0=22.0, k=40, crown=False, extra=None):
    """Chapter opening: map of Company territory for that year, chapter number and Hindi title."""
    proj, clip = imapx(S, regs, hatch, new, dots, lon0, lat0, k, crown)
    if extra:
        extra(S, proj, clip)
    c = S.new(0, at=-1.9, fade=0.8, screen=True)
    P.lgrad(c, 0, 0, 980, 0, [(0, (10, 14, 30), 0.9), (0.7, (10, 14, 30), 0.7), (1, (10, 14, 30), 0.0)]); c.rectangle(0, 0, 980, 1080); c.fill()
    P.col(c, P.RED); c.rectangle(96, 372, 120, 8); c.fill()
    P.htext(c, 'अध्याय %d' % num, 96, 440, 42, P.GOLD)
    P.htext(c, title, 96, 548, 80, P.PAPER, width=800)
    P.htext(c, note or 'लाल: Company का इलाक़ा (नक़्शा अंदाज़न)', 96, 900, 26, (214, 206, 188), bold=False)
    return proj, clip
L.chmap = chmap


def chain(S, nodes, y=540, h=420, x0=100, x1=1820, gap=60, tsize=36, title=None, ty=170):
    """Flow diagram: cards left to right joined by arrows, each appearing when its phrase is spoken.
    nodes = [(title, sub, phrase, icon, accent)]"""
    n = len(nodes); w = ((x1 - x0) - (n - 1) * gap) / n
    if title:
        P.big(S, title, 960, ty, 56, P.PAPER)
    for i, nd in enumerate(nodes):
        t, sub, at, icon, acc = (list(nd) + [None] * 5)[:5]
        x = x0 + w / 2 + i * (w + gap)
        if i:
            P.harrow(S, x - w / 2 - gap + 6, y, x - w / 2 - 6, y, at=at, w=7)
        P.card(S, x, y, w, h, t, sub, at=at, icon=icon, accent=acc or P.RED, tsize=tsize)
L.chain = chain


def hbars(S, items, x=470, y=330, w=1050, h=84, gap=62, title=None, vmax=None, ty=190, lab=400):
    """Horizontal bars that appear when spoken.  items = [(label, value text, value, phrase, colour)]"""
    if title:
        P.big(S, title, 960, ty, 54, P.PAPER)
    vmax = vmax or max(it[2] for it in items)
    for i, (lb, vt, v, at, rgb) in enumerate(items):
        yy = y + i * (h + gap); rgb = rgb or P.RED
        c = S.new(0.6, at=at, fade=0.6)
        P.htext(c, lb, x - 30, yy + h * 0.68, 36, P.PAPER, align='r', width=lab)
        bw = max(10, w * v / vmax)
        P.rrect(c, x, yy, bw, h, 10); P.lgrad(c, x, 0, x + bw, 0, [(0, P.mix(rgb, (0, 0, 0), 0.25)), (1, rgb)]); c.fill()
        P.htext(c, vt, x + bw + 24, yy + h * 0.72, 46, P.GOLD)
L.hbars = hbars


def rows(S, items, y=300, step=170, x=960, size=64, title=None, ty=170):
    """Stacked statement lines on the ink panel.  items = [(text, sub, phrase, colour)]"""
    if title:
        P.big(S, title, 960, ty, 50, (214, 206, 188))
    for i, it in enumerate(items):
        t, sub, at, rgb = (list(it) + [None] * 4)[:4]
        c = S.new(0.6, at=at, fade=0.5)
        P.htext(c, t, x, y + i * step, size, rgb or P.PAPER, align='c', width=1600)
        if sub:
            P.htext(c, sub, x, y + i * step + size * 0.9, size * 0.5, (200, 196, 184), align='c', bold=False, width=1600)
L.rows = rows


# ---- small icons for cards: fn(c, x, y, s) ----
def ic_ship(c, x, y, s): P.ship(c, x, y + s * 0.42, s * 0.95)
def ic_fort(c, x, y, s): P.fort(c, x, y + s * 0.42, s * 1.3, s * 0.34)
def ic_sepoys(c, x, y, s): P.prow(c, x - s * 0.7, x + s * 0.7, y + s * 0.45, 5, s * 0.7, 'sepoy', jitter=0)
def ic_scroll(c, x, y, s): P.paper(c, x, y, s * 0.7, s * 0.9, lines=6, seal=P.RED)
def ic_silver(c, x, y, s): P.chest(c, x, y + s * 0.42, s * 0.9, fill='silver')
def ic_gold(c, x, y, s): P.chest(c, x, y + s * 0.42, s * 0.9, fill='gold')
def ic_cloth(c, x, y, s):
    for i, dx in enumerate((-0.42, 0.0, 0.42)):
        P.bale(c, x + dx * s, y + s * 0.42, s * 0.4, s * 0.3, rgb=[(226, 214, 190), (196, 80, 60), (70, 110, 150)][i])
    P.bale(c, x - s * 0.2, y + s * 0.1, s * 0.4, s * 0.3, rgb=(236, 200, 90)); P.bale(c, x + s * 0.22, y + s * 0.1, s * 0.4, s * 0.3)
def ic_farmer(c, x, y, s): P.pfig(c, x, y + s * 0.45, s * 0.9, 'farmer')
def ic_weaver(c, x, y, s): P.pfig(c, x, y + s * 0.45, s * 1.0, 'weaver')
def ic_coat(c, x, y, s): P.pfig(c, x, y + s * 0.45, s * 0.9, 'coat')
def ic_coins(c, x, y, s): P.coinpile(c, x, y + s * 0.4, s * 1.0, s * 0.6, n=46, r=s * 0.08, kind='silver')
def ic_goldcoins(c, x, y, s): P.coinpile(c, x, y + s * 0.4, s * 1.0, s * 0.6, n=46, r=s * 0.08, kind='gold')
def ic_house(c, x, y, s): P.house(c, x, y + s * 0.45, s * 1.0, s * 0.8, floors=3, bays=5, roof='hip')
def ic_tea(c, x, y, s): P.stack(c, P.crate, x - s * 0.42, y + s * 0.45, 3, 2, s * 0.4, rgb=(60, 110, 80))
def ic_poppy(c, x, y, s): poppy(c, x - s * 0.3, y + s * 0.45, s * 0.8); poppy(c, x + s * 0.05, y + s * 0.45, s * 0.95); poppy(c, x + s * 0.38, y + s * 0.45, s * 0.7)
def ic_chestbox(c, x, y, s): P.stack(c, P.crate, x - s * 0.42, y + s * 0.45, 3, 2, s * 0.4, rgb=(120, 84, 50))
def ic_q(c, x, y, s): P.htext(c, '?', x, y + s * 0.35, s * 0.9, P.RED, align='c', shadow=0)
for _n, _f in list(globals().items()):
    if _n.startswith('ic_'):
        setattr(L, _n, _f)


def poppy(c, x, base, h, pod=False):
    P.line(c, [(x, base), (x + h * 0.04, base - h * 0.8)], (60, 110, 60), max(2, h * 0.04))
    if pod:
        P.col(c, (120, 150, 100)); c.arc(x + h * 0.04, base - h * 0.86, h * 0.1, 0, 6.2832); c.fill()
    else:
        for a in range(5):
            P.col(c, (214, 60, 70) if a % 2 else (236, 90, 100), 0.95); c.save(); c.translate(x + h * 0.04, base - h * 0.84); c.rotate(a * 1.2566); c.scale(1, 0.62)
            c.arc(h * 0.1, 0, h * 0.12, 0, 6.2832); c.fill(); c.restore()
        P.col(c, (40, 30, 30)); c.arc(x + h * 0.04, base - h * 0.84, h * 0.04, 0, 6.2832); c.fill()
L.poppy = poppy


def scale(S, x, y, w, depth=0.6, tilt=0.0, sway=1.6):
    """Balance scale: returns (left pan xy, right pan xy).  The beam sways slowly."""
    c = S.new(depth); P.line(c, [(x, y + w * 0.75), (x, y - w * 0.05)], (150, 120, 60), w * 0.03)
    P.fillp(c, [(x - w * 0.22, y + w * 0.8), (x + w * 0.22, y + w * 0.8), (x + w * 0.12, y + w * 0.72), (x - w * 0.12, y + w * 0.72)], (150, 120, 60))
    c = S.new(depth)
    P.line(c, [(x - w / 2, y), (x + w / 2, y)], P.GOLD, w * 0.025)
    for sx in (-1, 1):
        px = x + sx * w / 2
        P.line(c, [(px, y), (px - w * 0.14, y + w * 0.36)], (200, 190, 160), 2); P.line(c, [(px, y), (px + w * 0.14, y + w * 0.36)], (200, 190, 160), 2)
        c.move_to(px - w * 0.17, y + w * 0.36); c.curve_to(px - w * 0.1, y + w * 0.46, px + w * 0.1, y + w * 0.46, px + w * 0.17, y + w * 0.36); c.close_path(); P.col(c, P.GOLD); c.fill()
    S.set(xform=lambda t: (0, 0, tilt + sway * math.sin(0.5 * t), x, y))
    return (x - w / 2, y + w * 0.34), (x + w / 2, y + w * 0.34)
L.scale = scale


def taxtable(S, sign, kind='dry'):
    """Village tax day: collector's table under a tree, a queue of farmers with grain and coins."""
    c = land(S, kind, yh=600, gnd=((190, 170, 112), (128, 108, 70)), clouds=0.2)
    P.tree(c, 1480, 700, 520, 'oak', (50, 70, 40), 3)
    for i, x in enumerate((250, 520)):
        P.hut(c, x, 690, 190, 120, (150, 110, 70), roof=(120, 90, 50))
    c = S.new(0.8)
    P.col(c, (90, 60, 40)); c.rectangle(1230, 790, 330, 22); c.fill(); c.rectangle(1250, 810, 16, 90); c.fill(); c.rectangle(1524, 810, 16, 90); c.fill()
    P.ledger(c, 1330, 778, 150, 46); P.coinpile(c, 1480, 790, 110, 50, n=40, r=9)
    P.pfig(c, 1420, 900, 240, 'coat', flip=True)
    P.prow(c, 420, 1150, 905, 6, 215, 'farmer', seed=4)
    for x in (470, 700, 950):
        P.bale(c, x, 912, 70, 46, rgb=(206, 180, 120))
    c = S.new(0.8); P.rrect(c, 1250, 560, 290, 70, 8); P.col(c, P.INK, 0.9); c.fill(); P.htext(c, sign, 1395, 608, 34, P.PAPER, align='c', shadow=0)
    P.coinfall(S, 1440, 1520, 640, 780, n=5, depth=0.8, r=8, speed=120)
L.taxtable = taxtable
