"""Drawing primitives (cairo) for the sleep-history scenes.  Design coords: the frame is
0..1920 x 0..1080; every layer should be painted out to X0..X1, Y0..Y1 for parallax."""
import math, random, json, os
import cairo, numpy as np, cv2

X0, X1, Y0, Y1 = -480, 2400, -270, 1350
HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = (190, 188, 172)


def col(c, rgb, a=1.0):
    c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def lgrad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for s in stops:
        o, rgb = s[0], s[1]
        a = s[2] if len(s) > 2 else 1.0
        g.add_color_stop_rgba(o, rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
    c.set_source(g)


def rgrad(c, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for s in stops:
        o, rgb = s[0], s[1]
        a = s[2] if len(s) > 2 else 1.0
        g.add_color_stop_rgba(o, rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
    c.set_source(g)


def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if close:
        c.close_path()


def fillp(c, pts, rgb, a=1.0):
    poly(c, pts); col(c, rgb, a); c.fill()


def line(c, pts, rgb, w=2, a=1.0, dash=None):
    poly(c, pts, False); col(c, rgb, a); c.set_line_width(w)
    if dash:
        c.set_dash(dash)
    c.stroke(); c.set_dash([])


def sky(c, top, bot, yh=760, mid=None):
    stops = [(0, top), (1, bot)] if mid is None else [(0, top), (0.55, mid), (1, bot)]
    lgrad(c, 0, Y0, 0, yh, stops)
    c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.fill()


def halo(c, x, y, r, rgb, a=0.5):
    rgrad(c, x, y, 0, r, [(0, rgb, a), (0.4, rgb, a * 0.35), (1, rgb, 0)])
    c.arc(x, y, r, 0, 6.2832); c.fill()


def moon(c, x, y, r, rgb=(176, 182, 170), crescent=0.0, dark=(20, 30, 42)):
    halo(c, x, y, r * 7, rgb, 0.16)
    halo(c, x, y, r * 2.4, rgb, 0.22)
    c.save(); c.arc(x, y, r, 0, 6.2832); c.clip()
    col(c, rgb); c.paint()
    col(c, mix(rgb, (120, 130, 130), 0.5), 0.35)
    for (dx, dy, rr) in [(-0.3, -0.2, 0.22), (0.25, 0.3, 0.3), (0.1, -0.45, 0.14), (-0.4, 0.4, 0.16)]:
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 6.2832); c.fill()
    if crescent:
        col(c, dark); c.arc(x + crescent * r * 2, y - r * 0.15, r * 1.05, 0, 6.2832); c.fill()
    c.restore()


def prof(seed, amp, freq=1 / 700.0, jag=0.0):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    jr = random.Random(seed + 1)
    jt = [jr.uniform(-1, 1) for _ in range(400)]

    def f(x):
        v = 0.0
        for k in range(5):
            v += (amp / (1.8 ** k)) * math.sin(x * freq * (1.93 ** k) + ph[k])
        if jag:
            i = (x - X0) / 14.0
            i0 = int(i) % 399
            v += jag * (jt[i0] + (jt[i0 + 1] - jt[i0]) * (i - int(i)))
        return v
    return f


def ridge(c, y, amp, seed, rgb, rgb2=None, freq=1 / 700.0, jag=0.0, bottom=Y1, step=14, a=1.0):
    """Mountain / hill silhouette filled down to `bottom`. Returns height function y(x)."""
    f = prof(seed, amp, freq, jag)
    pts = [(x, y + f(x)) for x in range(X0, X1 + step, step)]
    c.move_to(X0, bottom)
    for p in pts:
        c.line_to(*p)
    c.line_to(X1, bottom); c.close_path()
    if rgb2 is None:
        col(c, rgb, a)
    else:
        lgrad(c, 0, y - amp, 0, bottom, [(0, rgb, a), (1, rgb2, a)])
    c.fill()
    return lambda x: y + f(x)


def ground(c, y, rgb, rgb2=None, bottom=Y1):
    if rgb2 is None:
        col(c, rgb)
    else:
        lgrad(c, 0, y, 0, bottom, [(0, rgb), (1, rgb2)])
    c.rectangle(X0, y, X1 - X0, bottom - y); c.fill()


def speckle(c, x0, y0, x1, y1, n, rgb, a=0.15, rmax=2.0, seed=0):
    r = random.Random(seed)
    for _ in range(n):
        col(c, rgb, a * r.uniform(0.4, 1))
        c.arc(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0.6, rmax), 0, 6.2832); c.fill()


def pebbles(c, x0, y0, x1, y1, n, rgb, seed=0, smin=3, smax=10, a=1.0):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        k = (y - y0) / max(1, (y1 - y0))
        s = r.uniform(smin, smax) * (0.5 + 0.8 * k)
        c.save(); c.translate(x, y); c.scale(1, 0.55)
        col(c, mix(rgb, (0, 0, 0), r.uniform(0, 0.35)), a); c.arc(0, 0, s, 0, 6.2832); c.fill()
        col(c, mix(rgb, (150, 160, 160), 0.25), a * 0.5); c.arc(-s * 0.2, -s * 0.3, s * 0.5, 0, 6.2832); c.fill()
        c.restore()


def stone(c, pts, rgb, seed=0, lit=0.3, tex=True, edge=True, shade=0.35):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
    hi = mix(rgb, (168, 180, 178), lit)
    lo = mix(rgb, (4, 8, 12), shade)
    poly(c, pts)
    lgrad(c, bx0, by0, bx1 * 0.6 + bx0 * 0.4, by1, [(0, hi), (0.45, rgb), (1, lo)])
    c.fill()
    if tex:
        c.save(); poly(c, pts); c.clip()
        area = (bx1 - bx0) * (by1 - by0)
        n = int(min(260, area / 700))
        speckle(c, bx0, by0, bx1, by1, n, lo, 0.35, 2.4, seed)
        speckle(c, bx0, by0, bx1, by1, n // 2, hi, 0.25, 1.8, seed + 5)
        c.restore()
    if edge:
        ar = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
        sg = 1 if ar > 0 else -1
        c.set_line_width(1.6)
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dy) or 1
            nx, ny = sg * dy / l, -sg * dx / l
            d = nx * -0.55 + ny * -0.83
            if d > 0.1:
                col(c, mix(hi, (215, 225, 220), 0.35), 0.55 * d)
            else:
                col(c, (2, 4, 8), 0.5)
            c.move_to(*a); c.line_to(*b); c.stroke()


def block(c, x, y, w, h, rgb, seed=0, j=0.03, **kw):
    r = random.Random(seed)
    m = j * min(w, h)
    pts = [(x + r.uniform(-m, m), y + r.uniform(-m, m)), (x + w + r.uniform(-m, m), y + r.uniform(-m, m)),
           (x + w + r.uniform(-m, m), y + h + r.uniform(-m, m)), (x + r.uniform(-m, m), y + h + r.uniform(-m, m))]
    stone(c, pts, rgb, seed, **kw)
    return pts


def boulder(c, cx, cy, w, h, rgb, seed=0, n=9, **kw):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a = 6.2832 * i / n
        k = r.uniform(0.82, 1.08)
        pts.append((cx + math.cos(a) * w / 2 * k, cy + math.sin(a) * h / 2 * k))
    stone(c, pts, rgb, seed, **kw)
    return pts


def coursed(c, x, y, w, h, rowh, rgb, seed=0, lmin=1.4, lmax=3.0, gap=1.5, var=0.12):
    """Wall of squared blocks in level courses."""
    r = random.Random(seed)
    col(c, (4, 7, 10)); c.rectangle(x, y, w, h); c.fill()
    yy = y
    while yy < y + h - 1:
        rh = min(rowh * r.uniform(0.9, 1.1), y + h - yy)
        xx = x - r.uniform(0, rowh)
        while xx < x + w:
            bw = rh * r.uniform(lmin, lmax)
            a, b = max(xx, x), min(xx + bw, x + w)
            if b - a > 3:
                block(c, a + gap / 2, yy + gap / 2, b - a - gap, rh - gap, mix(rgb, (0, 0, 0), r.uniform(0, var)),
                      r.randint(0, 9999), j=0.0, lit=0.22)
            xx += bw
        yy += rh


def polywall(c, x, y, w, h, cell, rgb, seed=0, grow=0.9, gap=1.6, lit=0.28):
    """Wall of irregular, tightly fitted many-sided blocks (larger toward the base)."""
    r = random.Random(seed)
    m = int(400 + cell * 8)
    sub = cv2.Subdiv2D((int(x - m), int(y - m), int(w + 2 * m), int(h + 2 * m)))
    yy = y - cell
    row = 0
    while yy < y + h + cell * 2:
        k = 1 + grow * max(0, (yy - y)) / h
        cs = cell * k
        xx = x - cs * 2 + (cs / 2 if row % 2 else 0)
        while xx < x + w + cs * 2:
            px = xx + r.uniform(-0.3, 0.3) * cs
            py = yy + r.uniform(-0.28, 0.28) * cs
            if x - m + 2 < px < x + w + m - 2 and y - m + 2 < py < y + h + m - 2:
                sub.insert((float(px), float(py)))
            xx += cs * r.uniform(0.85, 1.5)
        yy += cs * 0.82
        row += 1
    facets, centers = sub.getVoronoiFacetList([])
    c.save(); c.rectangle(x, y, w, h); c.clip()
    col(c, (3, 6, 9)); c.paint()
    for f in facets:
        pts = [(float(p[0]), float(p[1])) for p in f]
        if len(pts) < 3:
            continue
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        if cx < x - cell * 7 or cx > x + w + cell * 7 or cy < y - cell * 7 or cy > y + h + cell * 7:
            continue
        ins = []
        for p in pts:
            d = math.hypot(p[0] - cx, p[1] - cy) or 1
            ins.append((p[0] - (p[0] - cx) / d * gap, p[1] - (p[1] - cy) / d * gap))
        stone(c, ins, mix(rgb, (0, 0, 0), r.uniform(0, 0.16)), r.randint(0, 99999), lit=lit, shade=0.45)
    c.restore()


def figure(c, x, base, h, rgb=(10, 14, 18), pose='stand', flip=False, a=1.0):
    """Tiny generic human silhouette (no identifiable features)."""
    c.save(); c.translate(x, base)
    if flip:
        c.scale(-1, 1)
    lean = {'pull': 0.38, 'push': -0.3, 'walk': 0.06, 'bend': 0.0, 'carry': 0.05}.get(pose, 0.0)
    c.transform(cairo.Matrix(1, 0, -lean, 1, 0, 0))
    col(c, rgb, a)
    c.set_line_width(max(1.2, h * 0.085)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # legs
    sp = 0.12 if pose in ('stand',) else 0.2
    c.move_to(-h * 0.03, -h * 0.47); c.line_to(-h * sp, 0); c.stroke()
    c.move_to(h * 0.03, -h * 0.47); c.line_to(h * sp, 0); c.stroke()
    if pose == 'bend':
        c.move_to(0, -h * 0.47); c.line_to(h * 0.3, -h * 0.62); c.set_line_width(h * 0.2); c.stroke()
        c.arc(h * 0.4, -h * 0.66, h * 0.085, 0, 6.2832); c.fill()
        c.set_line_width(max(1.2, h * 0.07)); c.move_to(h * 0.3, -h * 0.6); c.line_to(h * 0.36, -h * 0.2); c.stroke()
    else:
        c.move_to(0, -h * 0.45); c.line_to(0, -h * 0.76); c.set_line_width(h * 0.21); c.stroke()
        c.arc(0, -h * 0.9, h * 0.088, 0, 6.2832); c.fill()
        c.set_line_width(max(1.2, h * 0.07))
        if pose == 'pull':
            c.move_to(0, -h * 0.74); c.line_to(-h * 0.34, -h * 0.6); c.stroke()
        elif pose == 'push':
            c.move_to(0, -h * 0.74); c.line_to(h * 0.34, -h * 0.66); c.stroke()
        elif pose == 'carry':
            c.move_to(0, -h * 0.76); c.line_to(h * 0.14, -h * 0.98); c.stroke()
            c.rectangle(-h * 0.14, -h * 1.12, h * 0.34, h * 0.14); c.fill()
        else:
            c.move_to(0, -h * 0.74); c.line_to(h * 0.1, -h * 0.48); c.stroke()
    c.restore()


def crowd(c, pts, h, rgb=(10, 14, 18), pose='stand', seed=0, flip=False):
    r = random.Random(seed)
    for (x, y) in pts:
        figure(c, x, y, h * r.uniform(0.9, 1.08), rgb, pose, flip)


def fire(c, x, y, s=10):
    """Small ember heap (the moving glow is added with Scene.glow)."""
    col(c, (30, 20, 14)); c.save(); c.translate(x, y); c.scale(1, 0.45); c.arc(0, 0, s, 0, 6.2832); c.fill(); c.restore()
    for dx, hh, cl in [(-0.3, 0.9, (150, 80, 36)), (0.25, 0.7, (160, 96, 44)), (0, 1.25, (172, 112, 54))]:
        col(c, cl, 0.9)
        c.move_to(x + (dx - 0.28) * s, y); c.curve_to(x + (dx - 0.3) * s, y - hh * s * 0.6, x + dx * s, y - hh * s * 0.7, x + dx * s, y - hh * s)
        c.curve_to(x + dx * s, y - hh * s * 0.6, x + (dx + 0.32) * s, y - hh * s * 0.5, x + (dx + 0.28) * s, y); c.fill()


def campfire(S, c, x, y, depth, s=10, r=150, strength=0.42):
    fire(c, x, y, s)
    S.glow(x, y - s * 0.4, r, (190, 110, 50), depth, strength=strength, flicker=0.22)


def lamp(S, x, y, depth, r=110, strength=0.38, color=(190, 125, 60), flicker=0.14):
    S.glow(x, y, r, color, depth, strength=strength, flicker=flicker)


def hut(c, x, base, w, h, rgb, roof=None, door=True):
    roof = roof or mix(rgb, (0, 0, 0), 0.3)
    fillp(c, [(x - w / 2, base), (x - w / 2, base - h * 0.5), (x + w / 2, base - h * 0.5), (x + w / 2, base)], rgb)
    fillp(c, [(x - w * 0.62, base - h * 0.48), (x, base - h), (x + w * 0.62, base - h * 0.48)], roof)
    if door:
        col(c, (6, 8, 10)); c.rectangle(x - w * 0.08, base - h * 0.3, w * 0.16, h * 0.3); c.fill()


def tent(c, x, base, w, h, rgb):
    fillp(c, [(x - w / 2, base), (x, base - h), (x + w / 2, base)], rgb)
    fillp(c, [(x - w * 0.08, base), (x, base - h * 0.55), (x + w * 0.08, base)], (6, 8, 10))


def grass(c, x0, x1, y, n, rgb, hmax=16, seed=0, a=0.8, yj=10):
    r = random.Random(seed)
    c.set_line_width(1.3)
    for _ in range(n):
        x = r.uniform(x0, x1); yy = y + r.uniform(-yj, yj); hh = r.uniform(0.3, 1) * hmax
        col(c, mix(rgb, (0, 0, 0), r.uniform(0, 0.4)), a)
        c.move_to(x, yy); c.curve_to(x, yy - hh * 0.5, x + r.uniform(-4, 4), yy - hh * 0.8, x + r.uniform(-7, 7), yy - hh); c.stroke()


def tpillar(c, x, base, h, w, rgb, seed=0):
    block(c, x - w / 2, base - h * 0.82, w, h * 0.82, rgb, seed, j=0.02)
    block(c, x - w * 1.05, base - h, w * 2.1, h * 0.2, mix(rgb, (200, 205, 200), 0.06), seed + 1, j=0.04)


def trilithon(c, x, base, w, h, rgb, seed=0, t=None):
    t = t or w * 0.3
    block(c, x - w / 2, base - h, t, h, rgb, seed, j=0.05)
    block(c, x + w / 2 - t, base - h, t, h, rgb, seed + 1, j=0.05)
    block(c, x - w / 2 - t * 0.12, base - h - t * 0.62, w + t * 0.24, t * 0.62, mix(rgb, (200, 205, 200), 0.05), seed + 2, j=0.05)


def pyramid(c, cx, base, w, h, lit, dark, steps=0, off=0.2, seed=0):
    """Pyramid seen toward a corner: lit face on the left, shaded face on the right."""
    L, R = (cx - w / 2, base), (cx + w / 2, base)
    C = (cx + w * off, base + h * 0.035)
    A = (cx + w * off * 0.25, base - h)
    poly(c, [L, C, A]); lgrad(c, L[0], base, A[0], A[1], [(0, mix(lit, (0, 0, 0), 0.25)), (1, lit)]); c.fill()
    poly(c, [C, R, A]); lgrad(c, R[0], base, A[0], A[1], [(0, mix(dark, (0, 0, 0), 0.3)), (1, dark)]); c.fill()
    if steps:
        lp = lambda p, q, u: (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
        c.set_line_width(1.1)
        for i in range(1, steps):
            u = i / steps
            col(c, (0, 0, 0), 0.28); c.move_to(*lp(L, A, u)); c.line_to(*lp(C, A, u)); c.line_to(*lp(R, A, u)); c.stroke()
    line(c, [C, A], mix(lit, (220, 225, 215), 0.2), 1.4, 0.5)
    return L, C, R, A


def column(c, x, base, w, h, rgb, seed=0, cap=True):
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (200, 210, 205), 0.25)), (0.4, rgb), (1, mix(rgb, (0, 0, 0), 0.5))])
    c.rectangle(x - w / 2, base - h, w, h); c.fill()
    c.set_line_width(1); col(c, (0, 0, 0), 0.18)
    for i in range(1, 5):
        c.move_to(x - w / 2 + w * i / 5, base - h); c.line_to(x - w / 2 + w * i / 5, base); c.stroke()
    if cap:
        block(c, x - w * 0.72, base - h - w * 0.32, w * 1.44, w * 0.32, rgb, seed, j=0.0, tex=False)
        block(c, x - w * 0.66, base - w * 0.22, w * 1.32, w * 0.22, rgb, seed + 1, j=0.0, tex=False)


def moai(c, x, base, h, rgb, seed=0, pukao=False, eyes=False, lean=0.0, wide=1.0):
    """Stylised moai (ancestor statue): long head, heavy brow, torso."""
    c.save(); c.translate(x, base); c.rotate(math.radians(lean)); c.translate(-x, -base)
    w = h * 0.36 * wide
    body = [(x - w * 0.62, base), (x - w * 0.56, base - h * 0.5), (x - w * 0.42, base - h * 0.56), (x - w * 0.44, base - h * 0.93),
            (x - w * 0.3, base - h), (x + w * 0.3, base - h), (x + w * 0.44, base - h * 0.93), (x + w * 0.42, base - h * 0.56),
            (x + w * 0.56, base - h * 0.5), (x + w * 0.62, base)]
    stone(c, body, rgb, seed, lit=0.3)
    dk = mix(rgb, (0, 0, 0), 0.6)
    # brow, nose, mouth, ear lines
    fillp(c, [(x - w * 0.4, base - h * 0.86), (x + w * 0.4, base - h * 0.86), (x + w * 0.36, base - h * 0.81), (x - w * 0.36, base - h * 0.81)], dk, 0.75)
    fillp(c, [(x - w * 0.07, base - h * 0.84), (x + w * 0.07, base - h * 0.84), (x + w * 0.13, base - h * 0.66), (x - w * 0.13, base - h * 0.66)], mix(rgb, (200, 210, 205), 0.14))
    line(c, [(x - w * 0.2, base - h * 0.61), (x + w * 0.2, base - h * 0.61)], dk, max(1.5, h * 0.012), 0.8)
    line(c, [(x - w * 0.45, base - h * 0.84), (x - w * 0.47, base - h * 0.63)], dk, max(1.2, h * 0.01), 0.5)
    line(c, [(x + w * 0.45, base - h * 0.84), (x + w * 0.47, base - h * 0.63)], dk, max(1.2, h * 0.01), 0.5)
    line(c, [(x - w * 0.5, base - h * 0.2), (x - w * 0.1, base - h * 0.12)], dk, max(1.2, h * 0.008), 0.45)
    line(c, [(x + w * 0.5, base - h * 0.2), (x + w * 0.1, base - h * 0.12)], dk, max(1.2, h * 0.008), 0.45)
    if eyes:
        for sx in (-1, 1):
            col(c, (150, 150, 140)); c.save(); c.translate(x + sx * w * 0.2, base - h * 0.795); c.scale(1, 0.55); c.arc(0, 0, w * 0.1, 0, 6.2832); c.fill(); c.restore()
            col(c, (20, 16, 14)); c.arc(x + sx * w * 0.2, base - h * 0.795, w * 0.04, 0, 6.2832); c.fill()
    if pukao:
        block(c, x - w * 0.42, base - h * 1.16, w * 0.84, h * 0.16, (74, 42, 36), seed + 3, j=0.04)
    c.restore()


def camel(c, x, base, h, rgb=(10, 13, 16), flip=False, load=True):
    c.save(); c.translate(x, base)
    if flip:
        c.scale(-1, 1)
    s = h / 100.0; c.scale(s, s); col(c, rgb)
    c.move_to(-50, -55); c.curve_to(-40, -80, -15, -70, -5, -92); c.curve_to(8, -105, 22, -75, 34, -62)
    c.curve_to(48, -70, 52, -95, 58, -108); c.line_to(74, -112); c.line_to(76, -102); c.line_to(66, -98)
    c.curve_to(62, -70, 56, -50, 40, -44); c.line_to(-44, -42); c.close_path(); c.fill()
    c.set_line_width(6)
    for lx, bx in [(-40, -44), (-28, -24), (28, 26), (40, 44)]:
        c.move_to(lx, -46); c.line_to(bx, 0); c.stroke()
    if load:
        c.rectangle(-22, -92, 34, 22); c.fill()
    c.restore()


def boat(c, x, y, w, rgb=(12, 16, 20), sail=True, cargo=None):
    h = w * 0.13
    c.move_to(x - w / 2, y - h); c.curve_to(x - w * 0.35, y + h * 0.6, x + w * 0.35, y + h * 0.6, x + w / 2, y - h * 1.3)
    c.line_to(x + w * 0.42, y - h * 0.5); c.line_to(x - w * 0.42, y - h * 0.4); c.close_path(); col(c, rgb); c.fill()
    if cargo:
        for i in range(cargo):
            block(c, x - w * 0.22 + i * w * 0.15, y - h * 1.5, w * 0.13, h * 1.0, (92, 98, 96), i, j=0.03)
    if sail:
        line(c, [(x - w * 0.05, y - h * 0.5), (x - w * 0.05, y - w * 0.52)], rgb, 3)
        fillp(c, [(x - w * 0.22, y - w * 0.5), (x + w * 0.14, y - w * 0.5), (x + w * 0.18, y - w * 0.16), (x - w * 0.26, y - w * 0.16)], (58, 60, 56), 0.9)


def palm(c, x, base, h, rgb=(9, 13, 15), seed=0):
    r = random.Random(seed)
    c.set_line_width(max(2, h * 0.035)); col(c, rgb)
    c.move_to(x, base); c.curve_to(x + h * 0.05, base - h * 0.4, x + h * 0.12, base - h * 0.7, x + h * 0.1, base - h); c.stroke()
    c.set_line_width(max(1.5, h * 0.02))
    for i in range(8):
        a = -math.pi * (0.05 + 0.9 * i / 7) + r.uniform(-0.1, 0.1)
        l = h * r.uniform(0.3, 0.42)
        tx, ty = x + h * 0.1, base - h
        c.move_to(tx, ty); c.curve_to(tx + math.cos(a) * l * 0.5, ty + math.sin(a) * l * 0.7, tx + math.cos(a) * l, ty + math.sin(a) * l * 0.5, tx + math.cos(a) * l * 1.1, ty + math.sin(a) * l * 0.2 + l * 0.3); c.stroke()


def jar(c, x, base, h, rgb, band=None):
    w = h * 0.7
    c.move_to(x - w * 0.18, base); c.curve_to(x - w * 0.7, base - h * 0.3, x - w * 0.6, base - h * 0.8, x - w * 0.2, base - h * 0.9)
    c.line_to(x - w * 0.24, base - h); c.line_to(x + w * 0.24, base - h); c.line_to(x + w * 0.2, base - h * 0.9)
    c.curve_to(x + w * 0.6, base - h * 0.8, x + w * 0.7, base - h * 0.3, x + w * 0.18, base - 0); c.close_path()
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (220, 210, 190), 0.2)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.55))]); c.fill()
    if band:
        line(c, [(x - w * 0.47, base - h * 0.55), (x + w * 0.47, base - h * 0.55)], band, h * 0.05, 0.7)


def rope(c, pts, rgb=(96, 84, 62), w=2.0, a=0.9, sag=0.0):
    if sag and len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * 0.33, y0 + (y1 - y0) * 0.33 + sag, x0 + (x1 - x0) * 0.66, y0 + (y1 - y0) * 0.66 + sag, x1, y1)
        col(c, rgb, a); c.set_line_width(w); c.stroke()
    else:
        line(c, pts, rgb, w, a)


def log(c, x0, y0, x1, y1, r, rgb=(54, 42, 30)):
    line(c, [(x0, y0), (x1, y1)], rgb, r * 2)
    line(c, [(x0, y0 - r * 0.4), (x1, y1 - r * 0.4)], mix(rgb, (190, 170, 140), 0.25), r * 0.5, 0.6)


def roller(c, x, y, r, rgb=(54, 42, 30)):
    col(c, rgb); c.arc(x, y, r, 0, 6.2832); c.fill()
    col(c, mix(rgb, (190, 170, 140), 0.3), 0.7); c.arc(x, y, r * 0.55, 0, 6.2832); c.set_line_width(1.2); c.stroke()


def text(c, s, x, y, size, rgb=TEXT, a=0.9, italic=False, spacing=0.0, align='l', bold=False):
    if _deva(s):                 # Hindi goes through Pango so conjuncts and matras are shaped properly
        return htext(c, s, x, y, size, rgb, a, align=align, bold=bold)[0]
    c.select_font_face('Lora', cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    if spacing:
        wtot = sum(c.text_extents(ch).x_advance + spacing for ch in s) - spacing
    else:
        wtot = c.text_extents(s).x_advance
    if align == 'c':
        x -= wtot / 2
    elif align == 'r':
        x -= wtot
    col(c, (0, 0, 0), a * 0.45)
    _show(c, s, x + 1.5, y + 2, spacing)
    col(c, rgb, a)
    _show(c, s, x, y, spacing)
    return wtot


def _show(c, s, x, y, spacing):
    if not spacing:
        c.move_to(x, y); c.show_text(s); return
    for ch in s:
        c.move_to(x, y); c.show_text(ch)
        x += c.text_extents(ch).x_advance + spacing


def arrow(c, x0, y0, x1, y1, rgb=TEXT, w=2.0, a=0.6, head=12, dash=None):
    line(c, [(x0, y0), (x1, y1)], rgb, w, a, dash)
    ang = math.atan2(y1 - y0, x1 - x0)
    fillp(c, [(x1, y1), (x1 - head * math.cos(ang - 0.4), y1 - head * math.sin(ang - 0.4)),
              (x1 - head * math.cos(ang + 0.4), y1 - head * math.sin(ang + 0.4))], rgb, a)


def label(S, s, at, sub=None, hold=7.5, x=130, y=950, size=34):
    """Key term in small calm text, screen space, fades in when first spoken."""
    t0 = S.time(at)
    if not hasattr(S, '_labels'):
        S._labels = []
    for _ in range(3):
        if any(py == y and t0 < p1 + 3.6 and p0 < t0 + hold + 3.6 for (p0, p1, py) in S._labels):
            y = y - 96 if y > 540 else y + 96
    S._labels.append((t0, t0 + hold, y))
    if t0 < -0.5 or t0 > S.dur:
        print('LABEL OUTSIDE SCENE', s, round(t0, 1), round(S.dur, 1), flush=True)
    c = S.new(0, at=t0, fade=1.8, until=t0 + hold, screen=True)
    text(c, s, x, y, size, TEXT, 0.82, italic=True)
    if sub:
        text(c, sub, x, y + 36, 23, (160, 164, 152), 0.75)


def note(c, s, x, y, size=24, a=0.75, align='l', italic=True, rgb=(170, 174, 160)):
    text(c, s, x, y, size, rgb, a, italic=italic, align=align)


# ---- maps -----------------------------------------------------------------
_LAND = None


def _land():
    global _LAND
    if _LAND is None:
        tp = json.load(open(os.path.join(HERE, 'data', 'land-50m.json')))
        sx, sy = tp['transform']['scale']; tx, ty = tp['transform']['translate']
        arcs = []
        for a in tp['arcs']:
            x = y = 0; pts = []
            for dx, dy in a:
                x += dx; y += dy
                pts.append((x * sx + tx, y * sy + ty))
            arcs.append(pts)
        polys = []
        for g in tp['objects']['land']['geometries']:
            mp = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
            for pg in mp:
                rings = []
                for ring in pg:
                    pts = []
                    for i in ring:
                        seg = arcs[i] if i >= 0 else arcs[~i][::-1]
                        pts.extend(seg if not pts else seg[1:])
                    rings.append(pts)
                polys.append(rings)
        _LAND = polys
    return _LAND


def chapter_map(S, lon0, lat0, k, site, site_name, num, title, where, when, y0, y1, places=(), extra=(), wrap=False, bp=False):
    """Opening map: dim ocean + land, site marker, chapter title and a small timeline marker."""
    cl = math.cos(math.radians(lat0))

    def P(lon, lat):
        d = lon - lon0
        if wrap:
            d = (d + 180) % 360 - 180
        return 960 + d * k * cl, 540 - (lat - lat0) * k
    c = S.new(0.3)
    sky(c, (9, 17, 28), (13, 25, 38), yh=1350)
    c.set_line_width(1.0)
    step = 10 if k < 60 else (5 if k < 160 else 1)
    lon = math.floor((lon0 - 2400 / (k * cl)) / step) * step
    while lon < lon0 + 2400 / (k * cl):
        x = P(lon, 0)[0]; line(c, [(x, Y0), (x, Y1)], (60, 90, 104), 1, 0.16); lon += step
    lat = math.floor((lat0 - 1400 / k) / step) * step
    while lat < lat0 + 1400 / k:
        y = P(0, lat)[1]; line(c, [(X0, y), (X1, y)], (60, 90, 104), 1, 0.16); lat += step
    c = S.new(0.55)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for rings in _land():
        pts0 = [P(*p) for p in rings[0]]
        xs = [p[0] for p in pts0]; ys = [p[1] for p in pts0]
        if max(xs) < X0 or min(xs) > X1 or max(ys) < Y0 or min(ys) > Y1:
            continue
        if wrap and (max(xs) - min(xs)) > 2600:
            continue
        for ring in rings:
            poly(c, [P(*p) for p in ring])
        lgrad(c, 0, 0, 0, 1080, [(0, (34, 52, 58)), (1, (26, 42, 48))]); c.fill_preserve()
        col(c, (74, 108, 112), 0.55); c.set_line_width(1.6); c.stroke()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for (lo, la, s, sz) in places:
        x, y = P(lo, la); text(c, s, x, y, sz, (120, 138, 136), 0.55, italic=True, align='c', spacing=2)
    c = S.new(0.8)
    marks = [(site[0], site[1], site_name)] + list(extra)
    for i, (lo, la, nm) in enumerate(marks):
        x, y = P(lo, la)
        col(c, (196, 150, 92), 0.9); c.arc(x, y, 6, 0, 6.2832); c.fill()
        col(c, (196, 150, 92), 0.45); c.set_line_width(1.5); c.arc(x, y, 15, 0, 6.2832); c.stroke()
        if nm:
            text(c, nm, x + 26, y + 9, 28, TEXT, 0.85)
        S.glow(x, y, 90, (200, 140, 70), 0.8, strength=0.34, flicker=0.3, rate=0.45)
    S.drift('mist', 0.95, -200, 1300, (90, 120, 130), 0.10, v=(5, 1.5), scale=420)
    # chapter card (screen space)
    c = S.new(0, at=0.8, fade=2.5, screen=True)
    lgrad(c, 0, 700, 0, 1080, [(0, (5, 9, 14), 0.0), (1, (5, 9, 14), 0.6)]); c.rectangle(0, 700, 1920, 380); c.fill()
    if num:
        text(c, num.upper(), 130, 806, 21, (150, 160, 150), 0.8, spacing=7)
    text(c, title, 128, 866, 54, TEXT, 0.9)
    text(c, where, 130, 906, 25, (160, 166, 152), 0.8, italic=True)
    (timeline_bp if bp else timeline)(c, 132, 968, 560, y0, y1, when)


def timeline(c, x, y, w, y0, y1, when):
    A, B = -10000, 2000
    fx = lambda yr: x + (yr - A) / (B - A) * w
    line(c, [(x, y), (x + w, y)], (130, 142, 136), 1.4, 0.7)
    for yr in range(A, B + 1, 2000):
        line(c, [(fx(yr), y - 5), (fx(yr), y + 5)], (130, 142, 136), 1.2, 0.7)
    text(c, '10,000 BCE', x, y + 30, 16, (130, 142, 136), 0.7)
    text(c, 'year 1', fx(1), y + 30, 16, (130, 142, 136), 0.7, align='c')
    text(c, 'today', x + w, y + 30, 16, (130, 142, 136), 0.7, align='r')
    a, b = fx(y0), fx(y1)
    if b - a < 6:
        m = (a + b) / 2; a, b = m - 3, m + 3
    line(c, [(a, y), (b, y)], (200, 150, 90), 7, 0.9)
    halo(c, (a + b) / 2, y, 26, (200, 150, 90), 0.35)
    text(c, when, min(max((a + b) / 2, x + 90), x + w + 150), y - 20, 21, (200, 170, 124), 0.9, align='c')


# ---- sky presets ------------------------------------------------------------
SKIES = {
    'night': ((7, 12, 24), (26, 42, 58)),
    'deep': ((4, 7, 14), (15, 26, 38)),
    'teal': ((5, 15, 21), (24, 54, 60)),
    'dusk': ((13, 17, 33), (96, 64, 58)),
    'dawn': ((15, 23, 40), (108, 88, 72)),
    'violet': ((12, 12, 28), (56, 46, 70)),
    'amber': ((16, 16, 26), (112, 80, 52)),
}


def night(S, kind='night', moonpos=None, r=34, crescent=0.0, stars=420, clouds=0.2, yh=760, ymax=None,
          pole=(1500, -900), sun=None):
    """Sky layer + turning stars + slow clouds. Returns the sky context."""
    top, bot = SKIES[kind]
    c = S.new(0.22)
    sky(c, top, bot, yh=yh)
    if sun:
        halo(c, sun[0], sun[1], 520, (170, 110, 60), 0.4)
        halo(c, sun[0], sun[1], 170, (190, 130, 70), 0.5)
        col(c, (190, 140, 84)); c.arc(sun[0], sun[1], 26, 0, 6.2832); c.fill()
    if moonpos:
        moon(c, moonpos[0], moonpos[1], r, crescent=crescent, dark=mix(top, bot, 0.3))
    if stars:
        S.stars(n=stars, pole=pole, ymax=ymax if ymax is not None else yh - 40,
                bright=1.0 if kind in ('night', 'deep', 'teal', 'violet') else 0.55)
    if clouds:
        S.drift('cloud', 0.3, -220, yh - 120, mix(bot, (120, 140, 150), 0.35), clouds, v=(5, 0), scale=300)
    return c


def ering(cx, cy, rx, ry, n, a0=0.0, a1=6.2832):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / (n - 1)), cy + ry * math.sin(a0 + (a1 - a0) * i / (n - 1))) for i in range(n)]


def shimmer(S, depth, pts, color=(120, 158, 168), n=70, seed=0, at=None, amax=0.5, lw=2.0):
    """Water shimmer: three sets of soft streaks inside a polygon that slowly trade places."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    t0 = S.time(at) if at is not None else None
    for k in range(3):
        r = random.Random(seed * 7 + k)
        c = S.new(depth); c.save(); poly(c, pts); c.clip()
        for _ in range(n):
            x = r.uniform(min(xs), max(xs)); y = r.uniform(min(ys), max(ys)); l = r.uniform(8, 46)
            line(c, [(x - l, y), (x + l, y)], color, lw * r.uniform(0.6, 1.2), amax * r.uniform(0.3, 1))
        c.restore()
        ph = k * 2.094

        def al(t, ph=ph, t0=t0):
            v = 0.5 + 0.5 * math.sin(t * 0.55 + ph)
            if t0 is not None:
                v *= min(1.0, max(0.0, (t - t0) / 4.0))
            return v
        S.set(alpha=al)


def henge(c, cx, cy, rx, ry, n, h, w, rgb, seed=0, a0=0.0, a1=6.2832, lintel=True, skip=()):
    """Ring of uprights with lintels (drawn back-to-front by the caller choosing the arc)."""
    pos = []
    for i in range(n):
        a = a0 + (a1 - a0) * (i + 0.5) / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        k = 0.82 + 0.3 * (y - (cy - ry)) / (2 * ry + 1e-6)
        pos.append((x, y, k, i))
    for (x, y, k, i) in sorted(pos, key=lambda p: p[1]):
        if i in skip:
            continue
        block(c, x - w * k / 2, y - h * k, w * k, h * k, mix(rgb, (0, 0, 0), 0.1 * ((i * 7) % 3)), seed + i, j=0.06)
    if lintel:
        ps = sorted(pos, key=lambda p: p[3])
        for (p, q) in zip(ps[:-1], ps[1:]):
            if p[3] in skip or q[3] in skip:
                continue
            k = (p[2] + q[2]) / 2
            x0, x1 = min(p[0], q[0]) - w * k * 0.5, max(p[0], q[0]) + w * k * 0.5
            y0 = (p[1] - h * p[2] + q[1] - h * q[2]) / 2
            stone(c, [(p[0] - w * k * 0.5 if p[0] < q[0] else p[0] + w * k * 0.5, p[1] - h * p[2] - h * k * 0.16),
                      (q[0] + w * k * 0.5 if p[0] < q[0] else q[0] - w * k * 0.5, q[1] - h * q[2] - h * k * 0.16),
                      (q[0] + w * k * 0.5 if p[0] < q[0] else q[0] - w * k * 0.5, q[1] - h * q[2]),
                      (p[0] - w * k * 0.5 if p[0] < q[0] else p[0] + w * k * 0.5, p[1] - h * p[2])],
                  mix(rgb, (190, 196, 190), 0.05), seed + 50 + p[3])


def step_no(c, n, x, y):
    col(c, (150, 160, 150), 0.5); c.set_line_width(1.4); c.arc(x, y - 8, 17, 0, 6.2832); c.stroke()
    text(c, str(n), x, y, 23, (170, 176, 162), 0.8, align='c')


def ring(c, cx, cy, rx, ry, n, h, w, a0, a1, colr, seed, wall=True, wallh=46):
    pts = ering(cx, cy, rx, ry, 60, a0, a1)
    if wall:
        top = [(x, y - wallh) for x, y in pts]
        poly(c, pts + top[::-1]); lgrad(c, 0, cy - ry - wallh, 0, cy + ry, [(0, (50, 56, 58)), (1, (24, 30, 34))]); c.fill()
        r = random.Random(seed)
        for (x, y) in pts[::1]:
            for k in range(3):
                col(c, (10, 14, 18), 0.35); c.arc(x + r.uniform(-8, 8), y - r.uniform(4, wallh - 4), r.uniform(3, 8), 0, 6.2832); c.stroke()
    for i in range(n):
        a = a0 + (a1 - a0) * (i + 0.5) / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        k = 0.8 + 0.25 * (y - (cy - ry)) / (2 * ry)
        tpillar(c, x, y + 4, h * k, w * k, colr, seed + i)


CLEAR = cairo.OPERATOR_CLEAR
OVER = cairo.OPERATOR_OVER


def cliff(c, pts, rgb, seed=0, strata=18, lit=0.2):
    """Rock face with soft horizontal strata."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    poly(c, pts); lgrad(c, min(xs), min(ys), max(xs), max(ys), [(0, mix(rgb, (170, 180, 176), lit)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.5))]); c.fill()
    c.save(); poly(c, pts); c.clip()
    r = random.Random(seed)
    for i in range(strata):
        y = min(ys) + (max(ys) - min(ys)) * (i + r.uniform(0, 0.8)) / strata
        c.move_to(min(xs), y)
        x = min(xs)
        while x < max(xs):
            x += r.uniform(60, 160); y += r.uniform(-9, 9); c.line_to(x, y)
        col(c, (0, 0, 0) if i % 2 else (170, 170, 160), 0.16 if i % 2 else 0.07); c.set_line_width(r.uniform(2, 9)); c.stroke()
    c.restore()


def facade(c, x, base, w, h, rgb, cols=4, seed=0):
    """Rock-cut tomb front: recess, columns, pediment, dark doorway."""
    col(c, mix(rgb, (0, 0, 0), 0.45)); c.rectangle(x - w / 2, base - h, w, h); c.fill()
    for i in range(cols):
        cx = x - w * 0.4 + w * 0.8 * i / (cols - 1)
        column(c, cx, base, w * 0.07, h * 0.62, rgb, seed + i, cap=False)
    block(c, x - w * 0.47, base - h * 0.7, w * 0.94, h * 0.08, rgb, seed + 9, j=0.0, tex=False)
    fillp(c, [(x - w * 0.47, base - h * 0.7), (x, base - h * 0.95), (x + w * 0.47, base - h * 0.7)], mix(rgb, (0, 0, 0), 0.15))
    col(c, (5, 5, 6)); c.rectangle(x - w * 0.08, base - h * 0.4, w * 0.16, h * 0.4); c.fill()


# ---- Ice Age helpers (added for the Younger Dryas episode) -------------------
ICE = (112, 140, 154)
ICED = (40, 60, 76)
SNOW = (84, 104, 116)


def timeline_bp(c, x, y, w, y0, y1, when):
    """Timeline in years before present (20,000 years ago -> today); y0, y1 are years ago."""
    A = 20000.0
    fx = lambda ya: x + (A - ya) / A * w
    line(c, [(x, y), (x + w, y)], (130, 142, 136), 1.4, 0.7)
    for ya in range(0, 20001, 5000):
        line(c, [(fx(ya), y - 5), (fx(ya), y + 5)], (130, 142, 136), 1.2, 0.7)
    text(c, '20,000 years ago', x, y + 30, 16, (130, 142, 136), 0.7)
    text(c, '10,000', fx(10000), y + 30, 16, (130, 142, 136), 0.7, align='c')
    text(c, 'today', x + w, y + 30, 16, (130, 142, 136), 0.7, align='r')
    a, b = fx(max(y0, y1)), fx(min(y0, y1))
    if b - a < 6:
        m = (a + b) / 2; a, b = m - 3, m + 3
    line(c, [(a, y), (b, y)], (200, 150, 90), 7, 0.9)
    halo(c, (a + b) / 2, y, 26, (200, 150, 90), 0.35)
    text(c, when, (a + b) / 2, y - 20, 21, (200, 170, 124), 0.9, align='c')


def geo_map(S, lon0, lat0, k, places=(), wrap=False, land=((34, 52, 58), (26, 42, 48)), sea=((9, 17, 28), (13, 25, 38)), mist=True):
    """Plain dim map (ocean, graticule, land).  Returns proj(lon, lat) -> design x, y so a scene can
    draw ice sheets, lakes, routes and markers on later layers."""
    cl = math.cos(math.radians(lat0))

    def proj(lon, lat):
        d = lon - lon0
        if wrap:
            d = (d + 180) % 360 - 180
        return 960 + d * k * cl, 540 - (lat - lat0) * k
    c = S.new(0.3)
    sky(c, sea[0], sea[1], yh=1350)
    step = 10 if k < 60 else (5 if k < 160 else 1)
    lon = math.floor((lon0 - 2400 / (k * cl)) / step) * step
    while lon < lon0 + 2400 / (k * cl):
        x = proj(lon, 0)[0]; line(c, [(x, Y0), (x, Y1)], (60, 90, 104), 1, 0.16); lon += step
    lat = math.floor((lat0 - 1400 / k) / step) * step
    while lat < lat0 + 1400 / k:
        y = proj(0, lat)[1]; line(c, [(X0, y), (X1, y)], (60, 90, 104), 1, 0.16); lat += step
    c = S.new(0.55)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for rings in _land():
        pts0 = [proj(*p) for p in rings[0]]
        xs = [p[0] for p in pts0]; ys = [p[1] for p in pts0]
        if max(xs) < X0 or min(xs) > X1 or max(ys) < Y0 or min(ys) > Y1:
            continue
        if wrap and (max(xs) - min(xs)) > 2600:
            continue
        for ring in rings:
            poly(c, [proj(*p) for p in ring])
        lgrad(c, 0, 0, 0, 1080, [(0, land[0]), (1, land[1])]); c.fill_preserve()
        col(c, (74, 108, 112), 0.55); c.set_line_width(1.6); c.stroke()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for (lo, la, s, sz) in places:
        x, y = proj(lo, la); text(c, s, x, y, sz, (120, 138, 136), 0.55, italic=True, align='c', spacing=2)
    if mist:
        S.drift('mist', 0.95, -200, 1300, (90, 120, 130), 0.08, v=(5, 1.5), scale=420)
    return proj


def blob(c, pts, rgb, a=1.0, edge=None, tension=0.5, lw=2.0):
    """Smooth closed shape through points (ice sheets and lakes on maps, pools, shadows)."""
    n = len(pts)
    c.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c.curve_to(p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3,
                   p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3, p2[0], p2[1])
    c.close_path(); col(c, rgb, a)
    if edge:
        c.fill_preserve(); col(c, edge, min(1.0, a + 0.2)); c.set_line_width(lw); c.stroke()
    else:
        c.fill()


def marker(S, c, x, y, name=None, depth=0.8, size=26, dx=24, dy=9, glow=True):
    c.new_path()
    col(c, (196, 150, 92), 0.9); c.arc(x, y, 6, 0, 6.2832); c.fill()
    col(c, (196, 150, 92), 0.45); c.set_line_width(1.5); c.arc(x, y, 15, 0, 6.2832); c.stroke()
    if name:
        text(c, name, x + dx, y + dy, size, TEXT, 0.85)
    if glow:
        S.glow(x, y, 90, (200, 140, 70), depth, strength=0.3, flicker=0.3, rate=0.45)


def flow(c, pts, rgb, w=5, a=0.7, head=20):
    """Smooth open arrow through points (currents, meltwater routes, winds)."""
    c.move_to(*pts[0])
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    col(c, rgb, a); c.set_line_width(w); c.stroke()
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    fillp(c, [(x1 + head * 0.5 * math.cos(ang), y1 + head * 0.5 * math.sin(ang)), (x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45)),
              (x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45))], rgb, a)


def vista(S, kind='night', yh=700, seed=1, far=(24, 38, 50), mid=(16, 26, 32), moonpos=None, sun=None, stars=300, clouds=0.2,
          amp=60, jag=0.0, mist=None, r=32, crescent=0.0, midamp=None):
    """Sky + far ridge + middle ground in one call.  Returns (middle-ground context, its height function)."""
    night(S, kind, moonpos=moonpos, r=r, crescent=crescent, yh=yh + 40, stars=stars, clouds=clouds, sun=sun)
    c = S.new(0.42); ridge(c, yh - 40, amp, seed, far, mix(far, (0, 0, 0), 0.35), freq=1 / 900, jag=jag)
    c2 = S.new(0.68); f = ridge(c2, yh + 40, amp * 0.4 if midamp is None else midamp, seed + 1, mid, mix(mid, (0, 0, 0), 0.5), freq=1 / 1100)
    if mist:
        S.drift('mist', 0.75, yh - 60, yh + 170, mist, 0.18, v=(5, 0))
    return c2, f


def fore(S, y=985, seed=2, rgb=(7, 11, 14), grass_rgb=None, n=500, h=30, amp=24):
    c = S.new(1.0); f = ridge(c, y, amp, seed, rgb, freq=1 / 700)
    if grass_rgb:
        grass(c, X0, X1, y - 4, n, grass_rgb, h, seed)
    return c, f


def snowfall(S, amount=0.2, v=(4, 20), depth=1.0, rgb=(176, 190, 198)):
    S.drift('dust', depth, -260, 1340, rgb, amount, v=v)


def icewall(c, x0, x1, top, base, seed=0, rgb=ICE, dark=ICED, jag=26, lit=0.0):
    """Front of an ice sheet or glacier: a tall pale cliff with a broken top and crevasse shadows."""
    r = random.Random(seed)
    f = top if callable(top) else (lambda x: top)
    pts, x = [], x0
    while x < x1:
        pts.append((x, f(x) + r.uniform(-jag, jag))); x += r.uniform(30, 90)
    pts.append((x1, f(x1)))
    poly(c, [(x0, base)] + pts + [(x1, base)])
    ymin = min(p[1] for p in pts)
    lgrad(c, 0, ymin, 0, base, [(0, mix(rgb, (190, 205, 210), lit)), (0.5, mix(rgb, dark, 0.5)), (1, dark)]); c.fill()
    c.save(); poly(c, [(x0, base)] + pts + [(x1, base)]); c.clip()
    for (px, py) in pts[1:-1]:
        w = r.uniform(4, 16)
        fillp(c, [(px - w, py), (px + w * 0.4, py), (px + r.uniform(-10, 10), py + (base - py) * r.uniform(0.3, 0.9))], (10, 22, 32), r.uniform(0.2, 0.5))
        line(c, [(px + w, py + 4), (px + w + r.uniform(-6, 6), py + (base - py) * r.uniform(0.2, 0.6))], (170, 195, 205), 1.6, 0.18)
    for i in range(7):
        y = ymin + (base - ymin) * (i + r.uniform(0.1, 0.9)) / 7
        line(c, [(x0, y), (x1, y + r.uniform(-20, 20))], (170, 195, 205), r.uniform(1, 3), 0.07)
    c.restore()
    line(c, pts, (170, 195, 205), 2.2, 0.35)
    return pts


def floe(c, x, y, w, h, seed=0, rgb=ICE):
    """Iceberg or ice floe sitting in water."""
    c.new_path()
    r = random.Random(seed)
    n = 6
    pts = [(x - w / 2, y)] + [(x - w / 2 + w * (i + r.uniform(0.2, 0.8)) / n, y - h * r.uniform(0.35, 1.0)) for i in range(n)] + [(x + w / 2, y)]
    poly(c, pts); lgrad(c, x - w / 2, y - h, x + w / 2, y, [(0, mix(rgb, (190, 205, 210), 0.25)), (1, ICED)]); c.fill()
    fillp(c, [(x - w / 2, y), (x + w / 2, y), (x + w * 0.4, y + h * 0.22), (x - w * 0.4, y + h * 0.22)], ICED, 0.35)


def tree(c, x, base, h, kind='spruce', rgb=(9, 15, 16), seed=0):
    """Small silhouette tree: 'spruce', 'pine', 'birch' (thin, open crown), 'oak' (round crown), 'bare', 'shrub'."""
    c.new_path()
    r = random.Random(seed * 131 + int(x))
    col(c, rgb)
    if kind in ('spruce', 'pine'):
        c.rectangle(x - h * 0.02, base - h * 0.2, h * 0.04, h * 0.2); c.fill()
        n = 6 if kind == 'spruce' else 4
        for i in range(n):
            y0 = base - h * (0.12 + 0.8 * i / n); w = h * (0.2 if kind == 'spruce' else 0.26) * (1 - i / (n + 0.6)); hh = h * (1.25 / n)
            fillp(c, [(x - w * r.uniform(0.85, 1.1), y0), (x + r.uniform(-1, 1), y0 - hh * 1.5), (x + w * r.uniform(0.85, 1.1), y0)], rgb)
    elif kind == 'shrub':
        for i in range(5):
            c.arc(x + r.uniform(-0.5, 0.5) * h, base - r.uniform(0.2, 0.6) * h, h * r.uniform(0.25, 0.45), 0, 6.2832); c.fill()
    else:
        c.set_line_width(max(1.5, h * (0.045 if kind == 'oak' else 0.025)))
        lean = r.uniform(-0.06, 0.06) * h
        c.move_to(x, base); c.curve_to(x, base - h * 0.4, x + lean, base - h * 0.6, x + lean, base - h * (0.62 if kind == 'oak' else 0.95)); c.stroke()
        c.set_line_width(max(1.0, h * 0.012))
        for i in range(9 if kind != 'oak' else 6):
            u = r.uniform(0.35, 0.9); a = r.choice((-1, 1)) * r.uniform(0.5, 1.1); l = h * r.uniform(0.12, 0.3)
            bx, by = x + lean * u, base - h * u
            c.move_to(bx, by); c.line_to(bx + math.sin(a) * l, by - math.cos(a) * l); c.stroke()
            if kind == 'birch':
                col(c, rgb, 0.55); c.arc(bx + math.sin(a) * l, by - math.cos(a) * l, h * r.uniform(0.05, 0.09), 0, 6.2832); c.fill(); col(c, rgb)
        if kind == 'oak':
            for i in range(9):
                c.arc(x + lean + r.uniform(-0.3, 0.3) * h, base - h * r.uniform(0.6, 0.95), h * r.uniform(0.14, 0.24), 0, 6.2832); c.fill()


def woods(c, x0, x1, f, n, hmin, hmax, kind='spruce', rgb=(9, 15, 16), seed=0, dy=4):
    r = random.Random(seed)
    xs = sorted(r.uniform(x0, x1) for _ in range(n))
    for i, x in enumerate(xs):
        k = kind if isinstance(kind, str) else r.choice(kind)
        tree(c, x, (f(x) if callable(f) else f) + dy, r.uniform(hmin, hmax), k, mix(rgb, (0, 0, 0), r.uniform(0, 0.3)), seed + i)


def beast(c, kind, x, base, h, rgb=(9, 13, 17), flip=False, a=1.0, tusk=(120, 124, 112)):
    """Ice Age animal silhouettes, facing right, standing on `base`, about `h` tall at the shoulder or head:
    mammoth, mastodon, bison, horse, reindeer, sloth, sabertooth, wolf, glyptodont, gazelle, sheep."""
    c.new_path()
    c.save(); c.translate(x, base)
    if flip:
        c.scale(-1, 1)
    s = h / 100.0; c.scale(s, s); col(c, rgb, a)

    def legs(xs, top, w=9, knee=0.0):
        for lx in xs:
            c.move_to(lx - w / 2, top); c.line_to(lx - w / 2 + knee, top * 0.45); c.line_to(lx - w / 2, 0); c.line_to(lx + w / 2, 0)
            c.line_to(lx + w / 2 + knee, top * 0.45); c.line_to(lx + w / 2, top); c.close_path(); c.fill()
    if kind in ('mammoth', 'mastodon'):
        if kind == 'mastodon':
            c.scale(1.18, 0.86)
        c.move_to(-66, -48); c.curve_to(-64, -70, -40, -80, -12, -90 if kind == 'mammoth' else -80)
        c.curve_to(0, -92 if kind == 'mammoth' else -80, 8, -84, 14, -86)
        c.curve_to(18, -106 if kind == 'mammoth' else -94, 40, -108 if kind == 'mammoth' else -94, 46, -84)
        c.curve_to(52, -66, 54, -40, 46, -16); c.curve_to(44, -8, 50, -4, 54, -8); c.curve_to(54, 2, 38, 4, 36, -12)
        c.curve_to(40, -34, 36, -48, 28, -52); c.curve_to(24, -44, 22, -40, 20, -36); c.line_to(-40, -34); c.curve_to(-56, -34, -62, -40, -66, -48); c.fill()
        legs([-50, -33, 7, 24], -42, w=15)
        c.set_line_width(1.6)
        for i in range(22):
            lx = -60 + i * 3.8; c.move_to(lx, -36); c.line_to(lx - 2, -24 - (i * 7) % 6); c.stroke()
        c.move_to(-66, -50); c.curve_to(-74, -44, -72, -30, -70, -24); c.stroke()
        col(c, tusk, a); c.set_line_width(4.6 if kind == 'mammoth' else 4.0)
        if kind == 'mammoth':
            c.move_to(34, -58); c.curve_to(40, -22, 62, -14, 74, -34); c.curve_to(78, -44, 72, -52, 66, -50); c.stroke()
        else:
            c.move_to(34, -56); c.curve_to(46, -40, 64, -36, 82, -44); c.stroke()
    elif kind == 'bison':
        c.move_to(-64, -62); c.curve_to(-40, -70, -16, -74, 0, -92); c.curve_to(10, -104, 26, -102, 34, -86)
        c.curve_to(44, -80, 56, -72, 62, -58); c.curve_to(70, -46, 68, -32, 60, -26); c.curve_to(54, -24, 50, -30, 46, -28)
        c.curve_to(44, -16, 38, -14, 34, -24); c.curve_to(26, -24, 20, -26, 14, -30); c.line_to(-50, -32); c.curve_to(-64, -36, -68, -50, -64, -62); c.fill()
        legs([-54, -42, 6, 18], -36, w=9)
        c.set_line_width(3.2); c.move_to(52, -68); c.curve_to(56, -80, 64, -84, 68, -76); c.stroke()
        c.set_line_width(2.2); c.move_to(-64, -60); c.curve_to(-74, -52, -72, -36, -76, -26); c.stroke()
    elif kind == 'horse':
        c.move_to(-50, -62); c.curve_to(-30, -72, 10, -70, 24, -66); c.curve_to(30, -84, 40, -98, 50, -104); c.line_to(56, -110); c.line_to(57, -100)
        c.curve_to(68, -92, 74, -84, 70, -78); c.line_to(60, -80); c.curve_to(54, -70, 48, -52, 34, -42); c.line_to(-40, -40); c.curve_to(-52, -44, -54, -54, -50, -62); c.fill()
        legs([-42, -30, 20, 30], -46, w=6)
        c.set_line_width(3.5); c.move_to(-50, -60); c.curve_to(-62, -52, -62, -30, -58, -18); c.stroke()
        c.set_line_width(4); c.move_to(26, -70); c.curve_to(32, -88, 40, -98, 48, -104); c.stroke()
    elif kind in ('reindeer', 'gazelle'):
        c.move_to(-44, -62); c.curve_to(-20, -70, 10, -68, 24, -62); c.curve_to(30, -74, 34, -84, 40, -92); c.line_to(54, -90); c.line_to(58, -82); c.line_to(44, -80)
        c.curve_to(40, -64, 36, -50, 26, -42); c.line_to(-36, -40); c.curve_to(-46, -44, -48, -54, -44, -62); c.fill()
        legs([-38, -28, 16, 24], -46, w=4.5)
        c.set_line_width(2.2)
        if kind == 'reindeer':
            for sx in (0, 6):
                c.move_to(40 + sx, -92); c.curve_to(30 + sx, -116, 14 + sx, -128, 6 + sx, -144); c.stroke()
                c.move_to(30 + sx, -116); c.line_to(40 + sx, -134); c.stroke(); c.move_to(20 + sx, -126); c.line_to(28 + sx, -146); c.stroke()
                c.move_to(42 + sx, -94); c.curve_to(52 + sx, -102, 60 + sx, -100, 64 + sx, -108); c.stroke()
        else:
            c.move_to(42, -92); c.curve_to(40, -108, 44, -116, 38, -126); c.stroke(); c.move_to(46, -92); c.curve_to(46, -108, 50, -116, 46, -126); c.stroke()
    elif kind == 'sloth':
        c.move_to(-34, 0); c.curve_to(-50, -30, -40, -70, -14, -96); c.curve_to(-8, -116, 12, -124, 22, -112); c.curve_to(34, -108, 36, -98, 26, -94)
        c.curve_to(22, -84, 24, -60, 20, -40); c.curve_to(18, -20, 22, -8, 24, 0); c.close_path(); c.fill()
        c.set_line_width(11); c.move_to(6, -84); c.curve_to(26, -92, 40, -104, 48, -122); c.stroke()
        c.set_line_width(9); c.move_to(-2, -76); c.curve_to(18, -74, 34, -80, 44, -92); c.stroke()
        c.set_line_width(12); c.move_to(-34, -6); c.curve_to(-60, -2, -76, 0, -90, -6); c.stroke()
    elif kind in ('sabertooth', 'wolf'):
        c.move_to(-50, -52); c.curve_to(-30, -62, 10, -62, 24, -64); c.curve_to(30, -72, 40, -78, 50, -76); c.line_to(52, -84); c.line_to(57, -76)
        c.curve_to(66, -72, 72, -66, 70, -60); c.line_to(56, -56); c.curve_to(48, -50, 40, -40, 30, -36); c.line_to(-40, -34); c.curve_to(-50, -38, -54, -44, -50, -52); c.fill()
        legs([-42, -32, 18, 28], -40, w=6 if kind == 'sabertooth' else 4.5)
        c.set_line_width(4 if kind == 'wolf' else 5)
        if kind == 'wolf':
            c.move_to(-50, -50); c.curve_to(-64, -46, -70, -34, -74, -24); c.stroke()
        else:
            c.move_to(-50, -50); c.curve_to(-58, -52, -60, -58, -58, -62); c.stroke()
            col(c, tusk, a); fillp(c, [(60, -58), (65, -58), (62, -42)], tusk, a)
    elif kind == 'glyptodont':
        c.save(); c.scale(1, 0.72); c.arc(0, -52, 52, 3.1416, 0); c.line_to(52, -30); c.line_to(-52, -30); c.close_path(); c.fill(); c.restore()
        c.move_to(44, -40); c.curve_to(60, -44, 70, -36, 68, -26); c.curve_to(60, -22, 50, -24, 44, -28); c.fill()
        c.set_line_width(9); c.move_to(-48, -30); c.curve_to(-66, -26, -78, -16, -86, -8); c.stroke()
        legs([-30, -14, 22, 36], -26, w=9)
    elif kind == 'sheep':
        c.save(); c.scale(1, 0.62); c.arc(0, -94, 40, 0, 6.2832); c.fill(); c.restore()
        c.move_to(30, -70); c.line_to(48, -84); c.line_to(58, -74); c.line_to(44, -62); c.fill()
        legs([-24, -14, 14, 24], -44, w=4.5)
    c.restore()


def herd(c, kind, pts, h, rgb=(9, 13, 17), seed=0, flip=False, var=0.18, **kw):
    r = random.Random(seed)
    for (x, y) in sorted(pts, key=lambda p: p[1]):
        beast(c, kind, x, y, h * r.uniform(1 - var, 1 + var), mix(rgb, (0, 0, 0), r.uniform(0, 0.3)), flip=flip, **kw)


def dryas(c, x, y, s, a=1.0, leaves=True):
    """Dryas octopetala: a low flower with eight pale petals and small scalloped leaves."""
    c.new_path()
    if leaves:
        for i, (dx, rot) in enumerate([(-1.5, -0.9), (1.4, 0.8), (-0.7, -0.35), (0.8, 0.4)]):
            c.save(); c.translate(x + dx * s * 0.5, y + s * 1.25); c.rotate(rot); c.scale(0.42, 1)
            col(c, (36, 58, 44), a); c.arc(0, 0, s * 0.62, 0, 6.2832); c.fill()
            line(c, [(0, -s * 0.6), (0, s * 0.6)], (70, 96, 74), 1.2, 0.6 * a); c.restore()
        line(c, [(x, y), (x + s * 0.06, y + s * 1.4)], (44, 66, 48), max(1.5, s * 0.07), a)
    for i in range(8):
        c.save(); c.translate(x, y); c.rotate(i * 6.2832 / 8); c.scale(0.46, 1)
        rgrad(c, 0, -s * 0.52, 0, s * 0.56, [(0, (176, 180, 164), a), (1, (120, 130, 122), a)])
        c.arc(0, -s * 0.52, s * 0.48, 0, 6.2832); c.fill(); c.restore()
    halo(c, x, y, s * 0.42, (190, 160, 80), 0.5 * a)
    col(c, (170, 136, 62), a); c.arc(x, y, s * 0.2, 0, 6.2832); c.fill()


def strata(c, x, y, w, h, layers, seed=0, wav=6.0, texture=True):
    """Cross-section of layered ground.  layers = [(thickness fraction, rgb), ...] from the top down.
    Returns [(y_top, y_bottom)] for each layer."""
    r = random.Random(seed)
    tot = sum(l[0] for l in layers); yy = y; out = []
    ph = r.uniform(0, 6)
    wave = lambda xx, k: wav * math.sin(xx / 170.0 + ph + k * 1.7) + wav * 0.5 * math.sin(xx / 61.0 + k)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for k, l in enumerate(layers):
        hh = h * l[0] / tot
        top = [(xx, yy + (wave(xx, k) if k else 0)) for xx in range(int(x), int(x + w) + 12, 12)]
        poly(c, top + [(x + w, y + h), (x, y + h)]); lgrad(c, 0, yy, 0, yy + hh, [(0, mix(l[1], (200, 200, 190), 0.06)), (1, mix(l[1], (0, 0, 0), 0.25))]); c.fill()
        if texture:
            speckle(c, x, yy, x + w, yy + hh, int(w * hh / 900), mix(l[1], (0, 0, 0), 0.5), 0.4, 2.2, seed + k)
            speckle(c, x, yy, x + w, yy + hh, int(w * hh / 2400), mix(l[1], (200, 200, 190), 0.3), 0.3, 1.6, seed + k + 50)
        out.append((yy, yy + hh)); yy += hh
    c.restore()
    return out


def varves(c, x, y, w, h, n, pale=(92, 92, 78), dark=(34, 34, 32), seed=0, rough=0.0, vertical=False):
    """Yearly pairs of pale and dark layers (lake mud) or summer / winter bands (ice)."""
    r = random.Random(seed)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    L = w if vertical else h
    t = 0.0
    while t < L:
        d = L / n * r.uniform(0.7, 1.3)
        for k, rgb in enumerate((pale, dark)):
            col(c, mix(rgb, (0, 0, 0), r.uniform(0, 0.15 + rough)))
            if vertical:
                c.rectangle(x + t + k * d * 0.5, y, d * 0.5 + 0.6, h)
            else:
                c.rectangle(x, y + t + k * d * 0.5, w, d * 0.5 + 0.6)
            c.fill()
        t += d
    c.restore()


def icecore(c, x, y, w, h, n=26, seed=0, dust=0.0):
    """A length of ice core lying on its side, with faint yearly banding."""
    varves(c, x, y, w, h, n, pale=mix((96, 122, 136), (120, 110, 90), dust), dark=mix((58, 82, 98), (80, 72, 58), dust), seed=seed, vertical=True)
    lgrad(c, 0, y, 0, y + h, [(0, (200, 220, 226), 0.30), (0.3, (200, 220, 226), 0.04), (0.75, (0, 0, 0), 0.05), (1, (0, 0, 0), 0.5)]); c.rectangle(x, y, w, h); c.fill()
    for xx in (x, x + w):
        c.save(); c.translate(xx, y + h / 2); c.scale(0.18, 1); col(c, (70, 96, 110)); c.arc(0, 0, h / 2, 0, 6.2832); c.fill()
        col(c, (150, 176, 186), 0.4); c.set_line_width(4); c.arc(0, 0, h / 2, 0, 6.2832); c.stroke(); c.restore()
    speckle(c, x, y, x + w, y + h, int(w * h / 1500), (190, 210, 216), 0.35, 1.8, seed + 3)


def pollen(c, kind, x, y, r, a=1.0):
    """Pollen grain under the microscope: 'pine' (two air sacs), 'birch' (three pores), 'grass' (one pore), 'herb' (spiny)."""
    c.new_path()
    base = {'pine': (112, 104, 62), 'birch': (104, 108, 70), 'grass': (92, 104, 78), 'herb': (110, 92, 66)}[kind]
    if kind == 'pine':
        for sx in (-1, 1):
            rgrad(c, x + sx * r * 0.72, y + r * 0.3, 0, r * 0.62, [(0, mix(base, (190, 190, 150), 0.25), a), (1, mix(base, (0, 0, 0), 0.4), a)])
            c.arc(x + sx * r * 0.72, y + r * 0.3, r * 0.62, 0, 6.2832); c.fill()
    if kind == 'herb':
        col(c, mix(base, (0, 0, 0), 0.2), a); c.set_line_width(max(1.2, r * 0.07))
        for i in range(18):
            an = i * 6.2832 / 18; c.move_to(x + math.cos(an) * r * 0.8, y + math.sin(an) * r * 0.8); c.line_to(x + math.cos(an) * r * 1.16, y + math.sin(an) * r * 1.16); c.stroke()
    rgrad(c, x - r * 0.3, y - r * 0.3, 0, r * 1.3, [(0, mix(base, (200, 200, 160), 0.3), a), (1, mix(base, (0, 0, 0), 0.5), a)])
    c.save(); c.translate(x, y); c.scale(1, 0.86 if kind != 'birch' else 1.0); c.arc(0, 0, r * (0.8 if kind == 'pine' else 0.9), 0, 6.2832); c.fill(); c.restore()
    col(c, mix(base, (0, 0, 0), 0.6), 0.8 * a)
    if kind == 'birch':
        for i in range(3):
            an = -1.57 + i * 2.094; c.arc(x + math.cos(an) * r * 0.84, y + math.sin(an) * r * 0.84, r * 0.15, 0, 6.2832); c.fill()
    elif kind == 'grass':
        c.arc(x + r * 0.3, y - r * 0.2, r * 0.14, 0, 6.2832); c.fill()


def scope(c, cx, cy, r, rgb=(30, 36, 34)):
    """Round microscope field: lit disc with a dark surround (draw the specimen on a later layer)."""
    c.new_path()
    col(c, (4, 6, 8)); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.fill()
    rgrad(c, cx, cy, r * 0.2, r, [(0, mix(rgb, (120, 130, 110), 0.35)), (0.85, rgb), (1, mix(rgb, (0, 0, 0), 0.7))])
    c.arc(cx, cy, r, 0, 6.2832); c.fill()
    col(c, (90, 100, 96), 0.4); c.set_line_width(3); c.arc(cx, cy, r + 2, 0, 6.2832); c.stroke()


def axes(c, x, y, w, h, xl=None, yl=None, rgb=(130, 142, 136)):
    line(c, [(x, y), (x, y + h), (x + w, y + h)], rgb, 1.6, 0.7)
    if xl:
        text(c, xl, x + w, y + h + 34, 20, rgb, 0.75, align='r', italic=True)
    if yl:
        text(c, yl, x, y - 16, 20, rgb, 0.75, italic=True)


def curve(S, depth, pts, rgb, at0, at1, w=4.0, parts=14, a=0.9):
    """A chart line that draws itself between two scene times, in `parts` short pieces."""
    t0, t1 = S.time(at0), S.time(at1)
    n = len(pts)
    for k in range(parts):
        i0 = (n - 1) * k // parts; i1 = (n - 1) * (k + 1) // parts
        if i1 <= i0:
            continue
        c = S.new(depth, at=t0 + (t1 - t0) * k / parts, fade=max(0.6, (t1 - t0) / parts * 1.5))
        line(c, pts[i0:i1 + 1], rgb, w, a)


def streak(c, x0, y0, x1, y1, rgb=(190, 150, 96), w=5.0, a=0.6):
    """Faint tapering streak of light across the sky (head at x1, y1)."""
    n = 26
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        line(c, [(x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0), (x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1)], rgb, 0.6 + w * u1, a * u1 ** 1.6)
    halo(c, x1, y1, w * 9, rgb, a * 0.7)
    col(c, mix(rgb, (220, 210, 190), 0.5), min(1.0, a * 1.3)); c.arc(x1, y1, w * 0.8, 0, 6.2832); c.fill()


def point(c, x, y, h, kind='clovis', rgb=(86, 84, 78), seed=0, rot=0.0):
    """Flaked stone point, tip up, centred on x, y: 'clovis' (short flute), 'folsom' (long flute), 'stemmed', 'tanged' (small arrow tip)."""
    r = random.Random(seed)
    c.save(); c.translate(x, y); c.rotate(rot)
    w = h * {'clovis': 0.3, 'folsom': 0.34, 'stemmed': 0.3, 'tanged': 0.36}[kind]
    L = [(0, -h / 2), (w * 0.34, -h * 0.28), (w * 0.5, 0), (w * 0.47, h * 0.3)]
    if kind in ('clovis', 'folsom'):
        R = L + [(w * 0.42, h / 2), (0, h * 0.455), (-w * 0.42, h / 2)]
    elif kind == 'stemmed':
        R = L + [(w * 0.2, h * 0.34), (w * 0.17, h / 2), (-w * 0.17, h / 2), (-w * 0.2, h * 0.34)]
    else:
        R = [(0, -h / 2), (w * 0.5, h * 0.12), (w * 0.14, h * 0.2), (w * 0.1, h / 2), (-w * 0.1, h / 2), (-w * 0.14, h * 0.2), (-w * 0.5, h * 0.12)]
        L = []
    pts = R + [(-px, py) for (px, py) in reversed(L[1:])] if L else R
    poly(c, pts); lgrad(c, -w / 2, -h / 2, w / 2, h / 2, [(0, mix(rgb, (190, 195, 185), 0.35)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.45))]); c.fill()
    c.save(); poly(c, pts); c.clip()
    for i in range(int(16 + h / 14)):                      # flake scars running in from both edges
        yy = -h / 2 + h * (i + r.uniform(0, 1)) / (16 + h / 14); sx = r.choice((-1, 1))
        ex = sx * w * 0.5 * min(1.0, (yy + h / 2) / (h * 0.5) + 0.15)
        c.move_to(ex, yy); c.curve_to(ex * 0.6, yy + h * 0.01, ex * 0.3, yy + h * 0.03, sx * w * r.uniform(0.0, 0.1), yy + h * r.uniform(0.02, 0.06))
        col(c, (0, 0, 0) if i % 2 else (200, 205, 195), 0.28 if i % 2 else 0.16); c.set_line_width(max(1.0, h * 0.008)); c.stroke()
    if kind in ('clovis', 'folsom'):
        fl = h * (0.34 if kind == 'clovis' else 0.8)
        poly(c, [(-w * 0.15, h / 2), (-w * 0.13, h / 2 - fl * 0.8), (0, h / 2 - fl), (w * 0.13, h / 2 - fl * 0.8), (w * 0.15, h / 2)])
        lgrad(c, -w * 0.15, 0, w * 0.15, 0, [(0, (0, 0, 0), 0.4), (0.5, (190, 195, 185), 0.16), (1, (0, 0, 0), 0.25)]); c.fill()
    c.restore()
    poly(c, pts); col(c, (2, 4, 6), 0.6); c.set_line_width(1.4); c.stroke()
    c.restore()


def roundhut(c, x, base, w, h, rgb=(40, 36, 30), stone=(60, 62, 58), seed=0, door=True):
    """Small round dwelling: low ring of stones, brushwood and reed roof."""
    r = random.Random(seed)
    c.move_to(x - w / 2, base - h * 0.18); c.curve_to(x - w * 0.42, base - h * 1.05, x + w * 0.42, base - h * 1.05, x + w / 2, base - h * 0.18); c.close_path()
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (150, 130, 100), 0.18)), (1, mix(rgb, (0, 0, 0), 0.5))]); c.fill()
    c.set_line_width(1.2)
    for i in range(int(w / 5)):
        xx = x - w / 2 + w * (i + 0.5) / int(w / 5); col(c, (0, 0, 0), 0.25)
        c.move_to(xx, base - h * 0.2); c.line_to(x + (xx - x) * 0.25, base - h * (0.8 + r.uniform(0, 0.15))); c.stroke()
    n = max(5, int(w / 16))
    for i in range(n):
        boulder(c, x - w / 2 + w * (i + 0.5) / n, base - h * 0.1, w / n * 1.15, h * 0.26, mix(stone, (0, 0, 0), r.uniform(0, 0.3)), seed + i, tex=False)
    if door:
        col(c, (5, 6, 7)); c.move_to(x - w * 0.09, base - h * 0.04); c.curve_to(x - w * 0.09, base - h * 0.5, x + w * 0.09, base - h * 0.5, x + w * 0.09, base - h * 0.04); c.fill()


def cereal(c, x0, x1, y, n, hmin, hmax, rgb=(34, 34, 22), ear=(66, 58, 32), seed=0, yj=14):
    """Stand of wild or sown cereal: thin stalks with a leaning ear."""
    r = random.Random(seed); c.set_line_width(1.5)
    for i in range(n):
        x = r.uniform(x0, x1); yy = y + r.uniform(-yj, yj); h = r.uniform(hmin, hmax); l = r.uniform(4, 16)
        col(c, mix(rgb, (0, 0, 0), r.uniform(0, 0.4))); c.move_to(x, yy); c.curve_to(x, yy - h * 0.6, x + l * 0.6, yy - h * 0.9, x + l, yy - h); c.stroke()
        col(c, mix(ear, (0, 0, 0), r.uniform(0, 0.3)), 0.95); c.save(); c.translate(x + l, yy - h); c.rotate(0.5); c.scale(1, 3.4); c.arc(0, 0, max(1.6, h * 0.028), 0, 6.2832); c.fill(); c.restore()


def reeds(c, x0, x1, y, n, h, rgb=(12, 18, 16), seed=0):
    r = random.Random(seed); c.set_line_width(2.0)
    for i in range(n):
        x = r.uniform(x0, x1); hh = h * r.uniform(0.5, 1.0); l = r.uniform(-10, 10)
        col(c, mix(rgb, (0, 0, 0), r.uniform(0, 0.4))); c.move_to(x, y + r.uniform(0, 8)); c.curve_to(x, y - hh * 0.5, x + l * 0.5, y - hh * 0.8, x + l, y - hh); c.stroke()
        if i % 3 == 0:
            c.save(); c.translate(x + l, y - hh); c.scale(1, 4); c.arc(0, 0, 2.4, 0, 6.2832); c.fill(); c.restore()


def skinboat(c, x, y, w, rgb=(14, 16, 16), crew=2, bow=True):
    """Low skin boat with seated figures (one may hold a bow)."""
    h = w * 0.1
    c.move_to(x - w / 2, y - h); c.curve_to(x - w * 0.3, y + h * 0.9, x + w * 0.3, y + h * 0.9, x + w / 2, y - h); c.close_path(); col(c, rgb); c.fill()
    for i in range(crew):
        fx = x - w * 0.2 + i * w * 0.4 / max(1, crew - 1) if crew > 1 else x
        c.set_line_width(w * 0.05); c.move_to(fx, y - h * 0.6); c.line_to(fx + w * 0.01, y - h * 2.6); c.stroke(); c.arc(fx + w * 0.012, y - h * 3.1, w * 0.024, 0, 6.2832); c.fill()
        if bow and i == crew - 1:
            c.set_line_width(1.6); c.arc(fx + w * 0.07, y - h * 2.2, w * 0.085, -1.25, 1.25); c.stroke()
            c.move_to(fx + w * 0.1, y - h * 3.0); c.line_to(fx + w * 0.1, y - h * 1.4); c.stroke()
        else:
            c.set_line_width(1.8); c.move_to(fx, y - h * 2.2); c.line_to(fx - w * 0.07, y + h * 0.6); c.stroke()


def bowman(c, x, base, h, rgb=(8, 10, 12), flip=False):
    figure(c, x, base, h, rgb, 'push', flip)
    s = -1 if flip else 1
    col(c, rgb); c.set_line_width(max(1.2, h * 0.03))
    c.arc(x + s * h * 0.3, base - h * 0.68, h * 0.3, -1.2 if s > 0 else 3.1416 - 1.2, 1.2 if s > 0 else 3.1416 + 1.2); c.stroke()
    line(c, [(x - s * h * 0.05, base - h * 0.68), (x + s * h * 0.62, base - h * 0.68)], rgb, max(1.0, h * 0.02))


def arrowshaft(c, x0, y, L, rgb=(96, 80, 56), tip=(96, 96, 90), joint=0.78):
    """Two-part arrow lying flat: main shaft, shorter foreshaft, small tanged flint tip (pointing right)."""
    w = max(3.0, L * 0.012)
    line(c, [(x0, y), (x0 + L * joint, y)], rgb, w)
    line(c, [(x0 + L * joint, y), (x0 + L * 0.95, y)], mix(rgb, (150, 140, 110), 0.25), w * 0.85)
    line(c, [(x0 + L * joint - 3, y - w), (x0 + L * joint - 3, y + w)], (30, 26, 20), 2.5, 0.8)
    for k in range(5):
        line(c, [(x0 + L * 0.93 + k * 3, y - w * 0.7), (x0 + L * 0.93 + k * 3, y + w * 0.7)], (40, 34, 26), 1.4, 0.8)
    fillp(c, [(x0 + L * 0.95, y - w * 1.6), (x0 + L, y), (x0 + L * 0.95, y + w * 1.6)], tip)
    for k in range(3):
        fillp(c, [(x0 + k * L * 0.02, y), (x0 + L * 0.05 + k * L * 0.02, y - w * 2.4), (x0 + L * 0.07 + k * L * 0.02, y)], (60, 62, 58), 0.6)


def drillcamp(c, x, base, h, rgb=(10, 14, 18)):
    """Drilling camp on an ice sheet: lattice tower, cable, hut and a dome tent."""
    w = h * 0.22
    line(c, [(x - w, base), (x - w * 0.25, base - h), (x + w * 0.25, base - h), (x + w, base)], rgb, max(2.0, h * 0.02))
    for i in range(1, 6):
        u = i / 6.0; ww = w * (1 - 0.75 * u)
        line(c, [(x - ww, base - h * u), (x + ww, base - h * u)], rgb, 1.5)
        line(c, [(x - ww, base - h * u), (x + w * (1 - 0.75 * (u - 1 / 6.0)), base - h * (u - 1 / 6.0))], rgb, 1.2)
    line(c, [(x, base - h), (x, base)], rgb, 1.6)
    col(c, rgb); c.rectangle(x + w * 1.8, base - h * 0.2, h * 0.34, h * 0.2); c.fill()
    c.arc(x - w * 3.2, base, h * 0.17, 3.1416, 0); c.fill()
    figure(c, x + w * 1.3, base, h * 0.14, rgb)


def imagined(S, s='an imagined scene', x=1790, y=1030):
    """Soft label for scenes that picture something no one recorded."""
    c = S.new(0, at=1.0, fade=2.5, screen=True)
    text(c, s, x, y, 21, (150, 156, 144), 0.6, italic=True, align='r')


def panel(S, top=(6, 10, 16), bot=(14, 22, 30), dust=0.10, glow=None):
    """Quiet dark backdrop for charts, sections and close-ups, with slow drifting motes."""
    c = S.new(0.25); sky(c, top, bot, yh=1350)
    if glow:
        halo(c, glow[0], glow[1], glow[2], glow[3] if len(glow) > 3 else (60, 90, 104), 0.35)
    if dust:
        S.drift('dust', 1.0, -260, 1340, (150, 160, 160), dust, v=(4, -1.5))
    return c


def water(S, c, y0, y1, rgb=(14, 34, 44), rgb2=(6, 14, 18), x0=X0, x1=X1, depth=0.7, shine=(110, 150, 160), n=90, seed=0, amax=0.4):
    """Flat body of water between y0 and y1 on context c, with slow shimmer above it."""
    lgrad(c, 0, y0, 0, y1, [(0, rgb), (1, rgb2)]); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    shimmer(S, depth, [(x0, y0 + 4), (x1, y0 + 4), (x1, y1), (x0, y1)], shine, n=n, seed=seed, amax=amax)


# ---- early cities and monuments (added for the How Many Civilizations episode) ------------
def ziggurat(c, cx, base, w, h, rgb, tiers=3, seed=0, shrine=True, stair=True, lit=0.22, taper=0.72):
    """Stepped platform seen from the front: temple tower, platform mound or stepped pyramid."""
    th = h / (tiers + (0.6 if shrine else 0.0))
    for i in range(tiers):
        ww = w * (1 - taper * i / tiers); y = base - th * (i + 1)
        lgrad(c, cx - ww / 2, 0, cx + ww / 2, 0, [(0, mix(rgb, (220, 214, 196), lit)), (0.45, rgb), (1, mix(rgb, (0, 0, 0), 0.55))])
        poly(c, [(cx - ww / 2 - th * 0.14, y + th), (cx - ww / 2, y), (cx + ww / 2, y), (cx + ww / 2 + th * 0.14, y + th)]); c.fill()
        line(c, [(cx - ww / 2, y), (cx + ww / 2, y)], mix(rgb, (230, 224, 206), 0.35), 1.4, 0.5)
    top = base - th * tiers
    if stair:
        sw = w * 0.085
        fillp(c, [(cx - sw, base), (cx - sw * 0.45, top), (cx + sw * 0.45, top), (cx + sw, base)], mix(rgb, (0, 0, 0), 0.32))
        n = tiers * 6
        for i in range(1, n):
            y = base - (base - top) * i / n; k = 1 - 0.55 * i / n
            line(c, [(cx - sw * k, y), (cx + sw * k, y)], (0, 0, 0), 1, 0.25)
    if shrine:
        ww = w * (1 - taper) * 0.62
        block(c, cx - ww / 2, top - th * 0.6, ww, th * 0.6, mix(rgb, (220, 214, 196), 0.1), seed, j=0.0, tex=False)
        col(c, (4, 6, 8)); c.rectangle(cx - ww * 0.1, top - th * 0.38, ww * 0.2, th * 0.38); c.fill()
    return top


def mound(c, cx, base, w, h, rgb, top=0.45, lit=0.18):
    """Flat-topped earthen mound."""
    c.move_to(cx - w / 2, base); c.curve_to(cx - w * 0.38, base - h * 0.2, cx - w * top * 0.62, base - h, cx - w * top / 2, base - h)
    c.line_to(cx + w * top / 2, base - h); c.curve_to(cx + w * top * 0.62, base - h, cx + w * 0.38, base - h * 0.2, cx + w / 2, base); c.close_path()
    lgrad(c, cx - w / 2, base - h, cx + w / 2, base, [(0, mix(rgb, (200, 196, 170), lit)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.55))]); c.fill()


def flatroofs(c, x0, x1, base, rows, rgb, seed=0, hw=(70, 130), hh=(40, 80), rise=34, ladders=True, hatch=True):
    """Honeycomb town of flat-roofed mudbrick houses with no streets, drawn back to front.
    Returns the roof centres [(x, y)] so figures, ladders and lamps can be placed."""
    r = random.Random(seed); roofs = []
    for row in range(rows - 1, -1, -1):
        y = base - row * rise; x = x0 - r.uniform(0, 60)
        while x < x1:
            w = r.uniform(*hw); h = r.uniform(*hh) * (1 - 0.06 * row); sh = mix(rgb, (0, 0, 0), r.uniform(0.0, 0.25))
            lgrad(c, 0, y - h, 0, y, [(0, mix(sh, (0, 0, 0), 0.25)), (1, mix(sh, (0, 0, 0), 0.6))]); c.rectangle(x, y - h, w - 2, h); c.fill()
            d = 16
            fillp(c, [(x, y - h), (x + d, y - h - d * 0.9), (x + w - 2 + d, y - h - d * 0.9), (x + w - 2, y - h)], mix(sh, (214, 200, 170), 0.16))
            fillp(c, [(x + w - 2, y - h), (x + w - 2 + d, y - h - d * 0.9), (x + w - 2 + d, y - d * 0.9), (x + w - 2, y)], mix(sh, (0, 0, 0), 0.72))
            cx, cy = x + w / 2 + d / 2, y - h - d * 0.45
            if hatch and r.random() < 0.7:
                fillp(c, [(cx - 9, cy + 3), (cx - 3, cy - 4), (cx + 9, cy - 4), (cx + 3, cy + 3)], (3, 4, 5))
                if ladders and r.random() < 0.6:
                    line(c, [(cx - 2, cy), (cx + 5, cy - 26)], (30, 24, 16), 1.6); line(c, [(cx + 4, cy), (cx + 11, cy - 26)], (30, 24, 16), 1.6)
            roofs.append((cx, cy)); x += w
    return roofs


def roundtower(c, x, base, w, h, rgb, seed=0, taper=0.78):
    """Round tower of rough stone, slightly narrower at the top."""
    r = random.Random(seed); wt = w * taper
    pts = [(x - w / 2, base), (x - wt / 2, base - h), (x + wt / 2, base - h), (x + w / 2, base)]
    poly(c, pts); lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (200, 196, 180), 0.22)), (0.4, rgb), (1, mix(rgb, (0, 0, 0), 0.6))]); c.fill()
    c.save(); poly(c, pts); c.clip(); c.set_line_width(1.1)
    n = max(6, int(h / 11))
    for i in range(1, n):
        y = base - h * i / n; col(c, (0, 0, 0), 0.3); c.move_to(x - w / 2, y); c.curve_to(x - w / 4, y + 5, x + w / 4, y + 5, x + w / 2, y); c.stroke()
        for k in range(int(w / 14)):
            xx = x - w / 2 + r.uniform(0, w); c.move_to(xx, y); c.line_to(xx + r.uniform(-2, 2), y + h / n); c.stroke()
    c.restore()
    c.save(); c.translate(x, base - h); c.scale(1, 0.22); c.arc(0, 0, wt / 2, 0, 6.2832); c.restore(); col(c, mix(rgb, (0, 0, 0), 0.45)); c.fill()


def citywall(c, x0, x1, base, h, rgb, seed=0, towers=5, crenel=True, gate=None):
    """Mudbrick or stone town wall with square towers; gate = x of a dark gateway."""
    lgrad(c, 0, base - h, 0, base, [(0, mix(rgb, (210, 200, 176), 0.12)), (1, mix(rgb, (0, 0, 0), 0.55))]); c.rectangle(x0, base - h, x1 - x0, h); c.fill()
    c.set_line_width(1)
    for i in range(1, int(h / 9)):
        line(c, [(x0, base - h + i * 9), (x1, base - h + i * 9)], (0, 0, 0), 1, 0.12)
    if crenel:
        n = int((x1 - x0) / 16)
        for i in range(n):
            if i % 2 == 0:
                col(c, mix(rgb, (0, 0, 0), 0.15)); c.rectangle(x0 + i * 16, base - h - 7, 16, 8); c.fill()
    for i in range(towers):
        tx = x0 + (x1 - x0) * (i + 0.5) / towers; tw = h * 0.55
        lgrad(c, tx - tw / 2, 0, tx + tw / 2, 0, [(0, mix(rgb, (210, 200, 176), 0.2)), (1, mix(rgb, (0, 0, 0), 0.6))]); c.rectangle(tx - tw / 2, base - h * 1.28, tw, h * 1.28); c.fill()
        if crenel:
            for k in range(3):
                col(c, mix(rgb, (0, 0, 0), 0.2)); c.rectangle(tx - tw / 2 + k * tw * 0.4, base - h * 1.28 - 7, tw * 0.22, 8); c.fill()
    if gate is not None:
        gw = h * 0.42; col(c, (3, 5, 7)); c.move_to(gate - gw / 2, base); c.line_to(gate - gw / 2, base - h * 0.45)
        c.curve_to(gate - gw / 2, base - h * 0.72, gate + gw / 2, base - h * 0.72, gate + gw / 2, base - h * 0.45); c.line_to(gate + gw / 2, base); c.fill()


def glyphs(c, x, y, cols, rows, s, seed=0, rgb=(20, 16, 12), a=0.8, kind='sign'):
    """Grid of invented abstract marks (never a real script): 'sign' strokes, 'num' dots and wedges, 'cut' scratches."""
    r = random.Random(seed); c.set_line_width(max(1.2, s * 0.11)); col(c, rgb, a)
    for j in range(rows):
        for i in range(cols):
            cx, cy = x + i * s * 1.25, y + j * s * 1.35; c.new_path()
            if kind == 'num':
                n = r.randint(1, 5)
                for k in range(n):
                    if r.random() < 0.5:
                        c.arc(cx + (k % 3) * s * 0.3, cy + (k // 3) * s * 0.34, s * 0.11, 0, 6.2832); c.fill()
                    else:
                        fillp(c, [(cx + (k % 3) * s * 0.3 - s * 0.1, cy + (k // 3) * s * 0.34 - s * 0.14), (cx + (k % 3) * s * 0.3 + s * 0.1, cy + (k // 3) * s * 0.34 - s * 0.14), (cx + (k % 3) * s * 0.3, cy + (k // 3) * s * 0.34 + s * 0.16)], rgb, a)
                continue
            for k in range(r.randint(2, 4)):
                t = r.randint(0, 4 if kind == 'sign' else 1)
                if t <= 1:
                    c.move_to(cx + r.uniform(0, s * 0.8), cy + r.uniform(0, s * 0.2)); c.line_to(cx + r.uniform(0, s * 0.8), cy + r.uniform(s * 0.5, s)); c.stroke()
                elif t == 2:
                    c.move_to(cx, cy + r.uniform(0.2, 0.8) * s); c.line_to(cx + s * 0.8, cy + r.uniform(0.2, 0.8) * s); c.stroke()
                elif t == 3:
                    c.arc(cx + s * 0.4, cy + s * 0.5, s * r.uniform(0.15, 0.36), r.uniform(0, 3), r.uniform(3.5, 6.2)); c.stroke()
                else:
                    c.rectangle(cx + s * 0.15, cy + s * 0.2, s * r.uniform(0.3, 0.55), s * r.uniform(0.3, 0.6)); c.stroke()


def tablet(c, x, y, w, h, rgb=(112, 94, 68), seed=0, cols=5, rows=3, kind='num', lines=True):
    """Small clay tablet (top-left x, y) with invented marks pressed into it."""
    r = random.Random(seed); rad = min(w, h) * 0.16
    c.new_path(); c.arc(x + rad, y + rad, rad, 3.1416, 4.7124); c.arc(x + w - rad, y + rad, rad, 4.7124, 6.2832)
    c.arc(x + w - rad, y + h - rad, rad, 0, 1.5708); c.arc(x + rad, y + h - rad, rad, 1.5708, 3.1416); c.close_path()
    lgrad(c, x, y, x + w, y + h, [(0, mix(rgb, (220, 200, 160), 0.22)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.45))]); c.fill_preserve()
    col(c, (0, 0, 0), 0.4); c.set_line_width(1.5); c.stroke()
    speckle(c, x + 4, y + 4, x + w - 4, y + h - 4, int(w * h / 500), mix(rgb, (0, 0, 0), 0.5), 0.3, 1.6, seed)
    if kind:
        s = min((w * 0.84) / (cols * 1.25), (h * 0.8) / (rows * 1.35))
        if lines:
            for j in range(1, rows):
                line(c, [(x + w * 0.06, y + h * 0.1 + j * s * 1.35 - s * 0.14), (x + w * 0.94, y + h * 0.1 + j * s * 1.35 - s * 0.14)], (30, 22, 14), 1.2, 0.45)
        glyphs(c, x + w * 0.09, y + h * 0.1, cols, rows, s, seed, mix(rgb, (0, 0, 0), 0.72), 0.85, kind)


def colossal_head(c, x, base, h, rgb, seed=0):
    """Stylised colossal stone head with a close-fitting cap (generic features, no portrait)."""
    w = h * 0.86
    c.new_path(); c.move_to(x - w * 0.46, base); c.curve_to(x - w * 0.58, base - h * 0.35, x - w * 0.52, base - h * 0.86, x - w * 0.22, base - h * 0.98)
    c.curve_to(x - w * 0.05, base - h * 1.03, x + w * 0.2, base - h * 1.02, x + w * 0.34, base - h * 0.9)
    c.curve_to(x + w * 0.56, base - h * 0.7, x + w * 0.56, base - h * 0.3, x + w * 0.44, base); c.close_path()
    lgrad(c, x - w / 2, base - h, x + w / 2, base, [(0, mix(rgb, (190, 196, 190), 0.3)), (0.45, rgb), (1, mix(rgb, (0, 0, 0), 0.6))]); c.fill_preserve()
    c.save(); c.clip(); speckle(c, x - w / 2, base - h, x + w / 2, base, int(h * 1.2), mix(rgb, (0, 0, 0), 0.5), 0.3, 2.4, seed)
    dk = mix(rgb, (0, 0, 0), 0.62)
    c.set_line_width(h * 0.035); col(c, dk, 0.8)                                    # cap band
    c.move_to(x - w * 0.52, base - h * 0.66); c.curve_to(x - w * 0.2, base - h * 0.72, x + w * 0.2, base - h * 0.72, x + w * 0.54, base - h * 0.66); c.stroke()
    c.set_line_width(h * 0.02); c.move_to(x - w * 0.38, base - h * 0.7); c.line_to(x - w * 0.36, base - h * 0.34); c.stroke()
    c.move_to(x + w * 0.4, base - h * 0.7); c.line_to(x + w * 0.38, base - h * 0.34); c.stroke()
    for sx in (-1, 1):                                                              # brows and eyes
        c.set_line_width(h * 0.03); c.move_to(x + sx * w * 0.06, base - h * 0.57); c.curve_to(x + sx * w * 0.14, base - h * 0.62, x + sx * w * 0.26, base - h * 0.61, x + sx * w * 0.31, base - h * 0.56); c.stroke()
        c.save(); c.translate(x + sx * w * 0.19, base - h * 0.5); c.scale(1, 0.42); c.arc(0, 0, w * 0.085, 0, 6.2832); c.restore(); col(c, dk, 0.7); c.fill()
    fillp(c, [(x - w * 0.035, base - h * 0.52), (x - w * 0.1, base - h * 0.33), (x + w * 0.1, base - h * 0.33), (x + w * 0.035, base - h * 0.52)], dk, 0.45)
    c.set_line_width(h * 0.034); col(c, dk, 0.8); c.move_to(x - w * 0.17, base - h * 0.215); c.curve_to(x - w * 0.06, base - h * 0.25, x + w * 0.06, base - h * 0.25, x + w * 0.17, base - h * 0.215); c.stroke()
    c.set_line_width(h * 0.02); c.move_to(x - w * 0.13, base - h * 0.165); c.curve_to(x - w * 0.04, base - h * 0.14, x + w * 0.04, base - h * 0.14, x + w * 0.13, base - h * 0.165); c.stroke()
    c.restore()


def ding(c, x, base, h, rgb=(54, 78, 66), legs=3):
    """Bronze ritual cauldron on legs with two upright handles."""
    w = h * 0.95; by = base - h * 0.38
    for i in range(legs):
        lx = x + (i - (legs - 1) / 2) * w * 0.34
        fillp(c, [(lx - w * 0.05, by - 4), (lx + w * 0.05, by - 4), (lx + w * 0.03, base), (lx - w * 0.03, base)], mix(rgb, (0, 0, 0), 0.45 if i != 0 else 0.3))
    c.new_path(); c.move_to(x - w / 2, by - h * 0.42); c.curve_to(x - w * 0.52, by - h * 0.05, x - w * 0.3, by + h * 0.04, x, by + h * 0.04)
    c.curve_to(x + w * 0.3, by + h * 0.04, x + w * 0.52, by - h * 0.05, x + w / 2, by - h * 0.42); c.close_path()
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (190, 220, 200), 0.3)), (0.4, rgb), (1, mix(rgb, (0, 0, 0), 0.6))]); c.fill()
    col(c, mix(rgb, (0, 0, 0), 0.3)); c.rectangle(x - w * 0.53, by - h * 0.47, w * 1.06, h * 0.07); c.fill()
    c.set_line_width(h * 0.045); col(c, mix(rgb, (0, 0, 0), 0.2))
    for sx in (-1, 1):
        c.move_to(x + sx * w * 0.36, by - h * 0.46); c.line_to(x + sx * w * 0.36, by - h * 0.62); c.line_to(x + sx * w * 0.24, by - h * 0.62); c.line_to(x + sx * w * 0.24, by - h * 0.46); c.stroke()
    c.set_line_width(1.4); col(c, (0, 0, 0), 0.35)
    for i in range(7):
        xx = x - w * 0.36 + i * w * 0.12; c.rectangle(xx, by - h * 0.34, w * 0.08, h * 0.12); c.stroke()


def jade_bi(c, x, y, r, rgb=(96, 132, 104)):
    """Jade disc with a round hole."""
    rgrad(c, x - r * 0.3, y - r * 0.3, 0, r * 1.5, [(0, mix(rgb, (220, 240, 220), 0.4)), (0.6, rgb), (1, mix(rgb, (0, 0, 0), 0.55))]); c.arc(x, y, r, 0, 6.2832); c.fill()
    col(c, (5, 8, 10)); c.arc(x, y, r * 0.2, 0, 6.2832); c.fill()
    col(c, mix(rgb, (230, 245, 230), 0.4), 0.4); c.set_line_width(1.4); c.arc(x, y, r * 0.97, 3.4, 5.2); c.stroke()


def jade_cong(c, x, base, w, h, rgb=(96, 132, 104), bands=4):
    """Jade tube, square outside and banded, with a round collar at each end."""
    col(c, mix(rgb, (0, 0, 0), 0.3)); c.rectangle(x - w * 0.36, base - h, w * 0.72, h); c.fill()
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (220, 240, 220), 0.35)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.55))]); c.rectangle(x - w / 2, base - h * 0.94, w, h * 0.88); c.fill()
    line(c, [(x, base - h * 0.94), (x, base - h * 0.06)], mix(rgb, (230, 245, 230), 0.4), 1.6, 0.6)
    for i in range(bands + 1):
        y = base - h * 0.94 + h * 0.88 * i / bands; line(c, [(x - w / 2, y), (x + w / 2, y)], (0, 0, 0), 1.6, 0.4)
        if i < bands:
            for sx in (-1, 1):
                col(c, (0, 0, 0), 0.4); c.arc(x + sx * w * 0.22, y + h * 0.88 / bands * 0.45, w * 0.06, 0, 6.2832); c.set_line_width(1.2); c.stroke()


def oracle_bone(c, x, y, w, h, kind='scapula', rgb=(150, 140, 116), seed=0, marks=True):
    """Ox shoulder blade or turtle shell (centre x, y) with rows of invented scratched marks."""
    c.new_path()
    if kind == 'scapula':
        c.move_to(x - w * 0.1, y - h / 2); c.curve_to(x + w * 0.12, y - h * 0.52, x + w * 0.14, y - h * 0.3, x + w * 0.2, y - h * 0.1)
        c.curve_to(x + w * 0.4, y + h * 0.2, x + w * 0.52, y + h * 0.4, x + w * 0.44, y + h / 2); c.line_to(x - w * 0.46, y + h / 2)
        c.curve_to(x - w * 0.52, y + h * 0.3, x - w * 0.3, y + h * 0.1, x - w * 0.2, y - h * 0.12); c.curve_to(x - w * 0.14, y - h * 0.3, x - w * 0.2, y - h * 0.46, x - w * 0.1, y - h / 2)
    else:
        c.save(); c.translate(x, y); c.scale(w / 2, h / 2); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    c.close_path(); lgrad(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, [(0, mix(rgb, (230, 224, 200), 0.3)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.5))]); c.fill_preserve()
    c.save(); c.clip()
    if kind != 'scapula':
        for i in range(1, 4):
            line(c, [(x - w / 2, y - h / 2 + h * i / 4), (x + w / 2, y - h / 2 + h * i / 4)], (0, 0, 0), 1.2, 0.25)
        line(c, [(x, y - h / 2), (x, y + h / 2)], (0, 0, 0), 1.2, 0.25)
    if marks:
        s = w * 0.055
        glyphs(c, x - w * 0.26, y - h * 0.02 if kind == 'scapula' else y - h * 0.3, 7, 4 if kind == 'scapula' else 5, s, seed, (30, 22, 14), 0.75, 'cut')
    r = random.Random(seed)
    for i in range(3):
        x0, y0 = x + r.uniform(-w * 0.2, w * 0.2), y + r.uniform(-h * 0.1, h * 0.4)
        line(c, [(x0, y0), (x0 + r.uniform(-30, 30), y0 + r.uniform(-40, 40)), (x0 + r.uniform(-60, 60), y0 + r.uniform(-70, 70))], (20, 14, 10), 1.1, 0.5)
    c.restore()


def quipu(c, x, y, w, h, n=18, seed=0, rgb=(150, 128, 92)):
    """Knotted-cord record: a main cord with hanging cords and knots."""
    r = random.Random(seed)
    c.new_path(); c.move_to(x, y); c.curve_to(x + w * 0.3, y + h * 0.08, x + w * 0.7, y + h * 0.08, x + w, y); col(c, rgb); c.set_line_width(5); c.stroke()
    for i in range(n):
        u = (i + 0.5) / n; xx = x + w * u; y0 = y + h * 0.24 * u * (1 - u) + 2; L = h * r.uniform(0.45, 0.95); sw = r.uniform(-10, 10)
        cc = mix(rgb, r.choice([(120, 70, 50), (180, 170, 140), (80, 70, 54)]), r.uniform(0, 0.6))
        c.new_path(); c.move_to(xx, y0); c.curve_to(xx + sw * 0.3, y0 + L * 0.4, xx + sw, y0 + L * 0.7, xx + sw * 0.8, y0 + L); col(c, cc); c.set_line_width(2.4); c.stroke()
        for k in range(r.randint(1, 4)):
            v = r.uniform(0.25, 0.92); col(c, mix(cc, (0, 0, 0), 0.3)); c.arc(xx + sw * v * 0.85, y0 + L * v, 3.6, 0, 6.2832); c.fill()


def book(c, x, base, w, h, rgb=(60, 44, 36), label=None, lean=0.0):
    """Upright book spine."""
    c.save(); c.translate(x, base); c.rotate(math.radians(lean))
    lgrad(c, -w / 2, 0, w / 2, 0, [(0, mix(rgb, (200, 190, 170), 0.2)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.5))]); c.rectangle(-w / 2, -h, w, h); c.fill()
    for yy in (0.12, 0.2, 0.8, 0.88):
        line(c, [(-w / 2, -h * yy), (w / 2, -h * yy)], (150, 126, 80), 1.4, 0.5)
    if label:
        c.save(); c.translate(w * 0.16, -h * 0.5); c.rotate(-1.5708); text(c, label, 0, 0, w * 0.42, (170, 150, 104), 0.8, align='c'); c.restore()
    c.restore()


def skyline(c, x0, x1, base, hmax, rgb=(8, 12, 16), seed=0, lights=0.0, lightcol=(200, 160, 90)):
    """Row of modern tower blocks as a plain silhouette, with optional lit windows."""
    r = random.Random(seed); x = x0
    while x < x1:
        w = r.uniform(26, 70); h = hmax * r.uniform(0.25, 1.0) ** 1.4
        col(c, rgb); c.rectangle(x, base - h, w - 3, h); c.fill()
        if lights:
            for yy in range(int(base - h + 8), int(base - 6), 11):
                for xx in range(int(x + 5), int(x + w - 8), 9):
                    if r.random() < lights:
                        col(c, lightcol, r.uniform(0.3, 0.8)); c.rectangle(xx, yy, 3.5, 4.5); c.fill()
        x += w


def prang(c, x, base, w, h, rgb, tiers=6):
    """Temple tower shaped like a closed bud, in diminishing tiers."""
    for i in range(tiers):
        u0, u1 = i / tiers, (i + 1) / tiers
        w0 = w * (1 - u0 ** 1.5) + w * 0.06; w1 = w * (1 - u1 ** 1.5) + w * 0.04; y0 = base - h * u0; y1 = base - h * u1
        lgrad(c, x - w0 / 2, 0, x + w0 / 2, 0, [(0, mix(rgb, (220, 214, 196), 0.2)), (0.45, rgb), (1, mix(rgb, (0, 0, 0), 0.6))])
        poly(c, [(x - w0 / 2, y0), (x - w1 / 2 - w * 0.02, y1), (x + w1 / 2 + w * 0.02, y1), (x + w0 / 2, y0)]); c.fill()
        line(c, [(x - w0 / 2, y0), (x + w0 / 2, y0)], (0, 0, 0), 1.2, 0.3)


def bars(c, x, base, items, w=90, gap=60, hmax=400, rgb=(120, 150, 150), size=22, vmax=None):
    """Simple bar chart.  items = [(label, value, caption or None, rgb or None)]."""
    vmax = vmax or max(v for _, v, _, _ in items)
    for i, (lab, v, cap, cc) in enumerate(items):
        xx = x + i * (w + gap); h = max(3, hmax * v / vmax); cc = cc or rgb
        lgrad(c, 0, base - h, 0, base, [(0, cc), (1, mix(cc, (0, 0, 0), 0.5))]); c.rectangle(xx, base - h, w, h); c.fill()
        text(c, lab, xx + w / 2, base + 34, size, (170, 174, 160), 0.85, align='c', italic=True)
        if cap:
            text(c, cap, xx + w / 2, base - h - 14, size, TEXT, 0.9, align='c')


def tick(c, x, y, s=16, ok=True, rgb=None):
    """Small check mark or cross for comparison lists."""
    rgb = rgb or ((150, 190, 150) if ok else (190, 130, 110))
    if ok:
        line(c, [(x - s * 0.5, y), (x - s * 0.1, y + s * 0.45), (x + s * 0.6, y - s * 0.5)], rgb, 3, 0.9)
    else:
        line(c, [(x - s * 0.45, y - s * 0.45), (x + s * 0.45, y + s * 0.45)], rgb, 3, 0.9); line(c, [(x + s * 0.45, y - s * 0.45), (x - s * 0.45, y + s * 0.45)], rgb, 3, 0.9)


def globe(c, x, y, r, sea=(10, 26, 44), land=(26, 46, 44), seed=0, lights=0, lightcol=(214, 170, 96)):
    """Plain dim planet: shaded disc with a few soft land shapes and optional points of light."""
    rnd = random.Random(seed)
    halo(c, x, y, r * 1.5, (60, 110, 150), 0.22)
    c.save(); c.arc(x, y, r, 0, 6.2832); c.clip()
    rgrad(c, x - r * 0.35, y - r * 0.35, 0, r * 1.7, [(0, mix(sea, (90, 140, 170), 0.35)), (0.55, sea), (1, (2, 5, 10))]); c.paint()
    cen = []
    for i in range(7):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0, 0.75) * r; cx, cy = x + d * math.cos(a), y + d * math.sin(a); cen.append((cx, cy))
        blob(c, [(cx + rnd.uniform(0.12, 0.34) * r * math.cos(t * 1.05), cy + rnd.uniform(0.1, 0.26) * r * math.sin(t * 1.05)) for t in range(6)], land, 0.85)
    for i in range(lights):
        cx, cy = rnd.choice(cen); px, py = cx + rnd.gauss(0, r * 0.11), cy + rnd.gauss(0, r * 0.08)
        col(c, lightcol, rnd.uniform(0.4, 0.95)); c.arc(px, py, rnd.uniform(0.8, 2.2), 0, 6.2832); c.fill()
    rgrad(c, x + r * 0.5, y + r * 0.45, r * 0.2, r * 1.5, [(0, (0, 0, 0), 0.0), (1, (0, 0, 0), 0.75)]); c.paint()
    c.restore()
    return cen


# ---- Hindi text, money counters, bright maps and period props (added for the Dimeline East India Company episode) ----
INK = (27, 36, 64); PAPER = (244, 237, 224); RED = (224, 56, 43); GOLD = (242, 182, 50); GREEN = (31, 138, 91); SILVER = (206, 212, 218)
_PG = None


def _pango():
    global _PG
    if _PG is None:
        import gi
        gi.require_version('Pango', '1.0'); gi.require_version('PangoCairo', '1.0')
        from gi.repository import Pango, PangoCairo
        _PG = (Pango, PangoCairo)
    return _PG


def _deva(s):
    return any('ऀ' <= ch <= 'ॿ' for ch in s)


def htext(c, s, x, y, size, rgb=PAPER, a=1.0, align='l', bold=True, shadow=0.45, width=None, measure=False):
    """Text shaped with Pango in Noto Sans Devanagari (Hindi, or Hindi mixed with English).
    y is the first baseline; width wraps and aligns inside that width.  Returns (width, height)."""
    Pango, PC = _pango()
    lay = PC.create_layout(c)
    fd = Pango.FontDescription('Noto Sans Devanagari' + (' Bold' if bold else ''))
    fd.set_absolute_size(size * Pango.SCALE); lay.set_font_description(fd)
    if width:
        lay.set_width(int(width * Pango.SCALE)); lay.set_wrap(Pango.WrapMode.WORD)
        lay.set_alignment({'l': Pango.Alignment.LEFT, 'c': Pango.Alignment.CENTER, 'r': Pango.Alignment.RIGHT}[align])
    lay.set_text(s, -1)
    w, h = lay.get_pixel_size(); base = lay.get_baseline() / Pango.SCALE
    if measure:
        return w, h
    ww = width or w
    x0 = x - (ww / 2 if align == 'c' else ww if align == 'r' else 0)
    if shadow:
        col(c, (0, 0, 0), a * shadow); c.move_to(x0 + 2, y - base + 2.5); PC.show_layout(c, lay)
    col(c, rgb, a); c.move_to(x0, y - base); PC.show_layout(c, lay)
    return w, h


def inr(n):
    """Indian digit grouping: 260000 -> 2,60,000."""
    s = str(int(round(abs(n))))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]; parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ','.join(parts + [tail])
    return ('-' if n < 0 else '') + s


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -1.5708, 0); c.arc(x + w - r, y + h - r, r, 0, 1.5708)
    c.arc(x + r, y + h - r, r, 1.5708, 3.1416); c.arc(x + r, y + r, r, 3.1416, 4.7124); c.close_path()


def hlabel(S, s, at, sub=None, hold=6.5, x=96, y=806, size=50, accent=GOLD):
    """Name, place or year in Hindi at lower left; it appears at the moment the phrase `at` is spoken."""
    t0 = S.time(at)
    if not hasattr(S, '_hl'):
        S._hl = []
    for _ in range(5):
        if any(py == y and t0 < p1 + 0.4 and p0 < t0 + hold + 0.4 for (p0, p1, py) in S._hl):
            y -= 124
    S._hl.append((t0, t0 + hold, y))
    if t0 < -0.5 or t0 > S.dur:
        print('LABEL OUTSIDE SCENE', s, round(t0, 1), round(S.dur, 1), flush=True)
    c = S.new(0, at=t0, fade=0.45, until=t0 + hold, screen=True)
    w = htext(c, s, 0, 0, size, measure=True)[0]
    w2 = htext(c, sub, 0, 0, size * 0.52, measure=True, bold=False)[0] if sub else 0
    bw = max(w, w2) + 58; bh = size * 1.5 + (size * 0.74 if sub else 0)
    rrect(c, x, y, bw, bh, 10); col(c, INK, 0.88); c.fill()
    col(c, accent); c.rectangle(x, y + 8, 8, bh - 16); c.fill()
    htext(c, s, x + 30, y + size * 1.08, size, PAPER, 1, shadow=0)
    if sub:
        htext(c, sub, x + 30, y + size * 1.08 + size * 0.68, size * 0.52, (214, 206, 188), 1, bold=False, shadow=0)


def hud(S, year, brand='Dimeline', y0=1600, y1=1950):
    """Screen strip for money-history episodes: brand at top left and a timeline bar with the story year at
    bottom right.  year = a number, or (from, to, phrase or seconds, seconds) to run the marker inside the scene."""
    c = S.new(0, screen=True)
    lgrad(c, 0, 950, 0, 1080, [(0, (8, 10, 20), 0.0), (1, (8, 10, 20), 0.66)]); c.rectangle(0, 950, 1920, 130); c.fill()
    htext(c, brand, 60, 70, 30, PAPER, 0.85)
    X, Wd, Y = 1290, 560, 1036
    fx = lambda yr: X + (yr - y0) / (y1 - y0) * Wd
    line(c, [(X, Y), (X + Wd, Y)], PAPER, 2, 0.6)
    for yr in range(y0, y1 + 1, 50):
        big = yr % 100 == 0
        line(c, [(fx(yr), Y - (8 if big else 4)), (fx(yr), Y + (8 if big else 4))], PAPER, 1.6, 0.65)
        if big:
            htext(c, str(yr), fx(yr), Y + 32, 17, PAPER, 0.65, align='c', bold=False, shadow=0)
    if isinstance(year, (int, float)):
        ya = yb = year; t0 = 0.0; d = 1.0
    else:
        ya, yb, at, d = year; t0 = S.time(at)
    cache = {}

    def fn(t):
        yr = int(round(ya + (yb - ya) * smooth_((t - t0) / d)))
        if yr not in cache:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 700, 110); k = cairo.Context(surf)
            xx = fx(yr) - X + 70
            fillp(k, [(xx, 88), (xx - 11, 66), (xx + 11, 66)], RED)
            col(k, RED); k.arc(xx, 90, 6, 0, 6.2832); k.fill()
            htext(k, str(yr), min(max(xx, 60), 640), 54, 46, GOLD, 1, align='c')
            surf.flush(); cache[yr] = np.ndarray((110, 700, 4), np.uint8, surf.get_data()).copy()
        return cache[yr]
    S.dyn(fn, X - 70, Y - 90)


def smooth_(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def counter(S, label, v0, v1, at, fmt=None, secs=2.5, est=False, src=None, x=1300, y=96, w=560, hold=None):
    """Running money counter card at top right.  The figure rolls from v0 to v1 when `at` is spoken;
    fmt(value) -> text (default Indian digit grouping); est=True shows the word for 'estimate' beside it."""
    t0 = S.time(at); fmt = fmt or inr; cache = {}
    if not hasattr(S, '_cn'):
        S._cn = 0
    y = y + S._cn
    H_ = 152 + (30 if src else 0); S._cn += H_ + 14

    def mk(s):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, H_); k = cairo.Context(surf)
        rrect(k, 0, 0, w, H_, 14); col(k, INK, 0.92); k.fill()
        col(k, GOLD); k.rectangle(14, 0, w - 28, 6); k.fill()
        htext(k, label, 24, 46, 25, (214, 206, 188), 1, bold=False, shadow=0)
        size = 62; room = w - 48 - (150 if est else 0)
        while htext(k, s, 0, 0, size, measure=True)[0] > room and size > 26:
            size -= 4
        htext(k, s, 24, 120, size, GOLD, 1, shadow=0)
        if est:
            cw = htext(k, 'अनुमान', 0, 0, 24, measure=True)[0] + 28
            rrect(k, w - cw - 18, 80, cw, 44, 8); col(k, RED); k.fill()
            htext(k, 'अनुमान', w - cw - 4, 111, 24, PAPER, 1, shadow=0)
        if src:
            htext(k, src, 24, H_ - 14, 19, (170, 174, 186), 1, bold=False, shadow=0)
        surf.flush(); return np.ndarray((H_, w, 4), np.uint8, surf.get_data()).copy()

    def fn(t):
        if t < t0 - 0.05:
            return None
        s = fmt(v0 + (v1 - v0) * smooth_((t - t0) / secs))
        if s not in cache:
            cache[s] = mk(s)
        return cache[s]
    end = None if hold is None else t0 + hold
    S.dyn(fn, x, y, alpha=lambda t: smooth_((t - t0) / 0.4) * (1 if end is None else 1 - smooth_((t - end) / 0.6)))


BSKY = {'day': ((84, 150, 210), (214, 230, 236)), 'haze': ((150, 170, 190), (236, 222, 190)), 'dusk': ((52, 48, 96), (240, 150, 96)),
        'dawn': ((70, 90, 150), (248, 196, 150)), 'night': ((8, 12, 34), (38, 56, 96)), 'storm': ((44, 52, 66), (120, 128, 136)),
        'london': ((84, 92, 110), (176, 170, 160)), 'gold': ((120, 110, 90), (250, 210, 130)), 'dry': ((176, 166, 136), (240, 224, 180))}


def bsky(S, kind='day', yh=700, sun=None, clouds=0.3, stars=0, cloudcol=None):
    """Daylight-range sky (day, haze, dusk, dawn, night, storm, london, gold, dry) with drifting clouds."""
    top, bot = BSKY[kind]; c = S.new(0.2); sky(c, top, bot, yh=yh)
    if sun:
        halo(c, sun[0], sun[1], 480, (255, 236, 190), 0.5)
        col(c, (255, 244, 214)); c.arc(sun[0], sun[1], sun[2] if len(sun) > 2 else 34, 0, 6.2832); c.fill()
    if stars:
        S.stars(n=stars, ymax=yh - 40)
    if clouds:
        S.drift('cloud', 0.3, -220, yh - 80, cloudcol or mix(bot, (255, 255, 255), 0.6), clouds, v=(7, 0), scale=320)
    return c


def bsea(S, y0, rgb=(40, 110, 150), rgb2=(14, 50, 84), depth=0.6, y1=Y1, shine=(214, 236, 240), n=120, seed=0):
    c = S.new(depth); water(S, c, y0, y1, rgb, rgb2, depth=depth, shine=shine, n=n, seed=seed, amax=0.5)
    return c


def bob(S, amp=5, rate=0.7, rot=0.7, ph=0.0, pivot=(960, 700), drift=(0, 0)):
    """Make the last layer bob like a boat (and drift slowly if asked)."""
    S.set(xform=lambda t: (drift[0] * t, drift[1] * t + amp * math.sin(rate * t + ph), rot * math.sin(rate * 0.8 * t + ph + 1), pivot[0], pivot[1]))


def ship(c, x, y, w, hull=(74, 46, 30), sail=(238, 228, 204), masts=3, clipper=False, a=1.0):
    """Sailing ship from the side, waterline at y, bow to the right.  Plain: no flags or emblems."""
    h = w * (0.10 if clipper else 0.14)
    c.new_path(); c.move_to(x - w * 0.5, y - h * 1.25); c.line_to(x - w * 0.46, y)
    c.curve_to(x - w * 0.2, y + h * 0.25, x + w * 0.3, y + h * 0.25, x + w * 0.44, y - h * 0.2)
    c.line_to(x + w * 0.6, y - h * 1.15); c.line_to(x + w * 0.36, y - h * 0.95); c.line_to(x - w * 0.3, y - h * 0.9)
    c.line_to(x - w * 0.34, y - h * 1.5); c.line_to(x - w * 0.5, y - h * 1.6); c.close_path()
    lgrad(c, 0, y - h * 1.6, 0, y + h * 0.2, [(0, mix(hull, (255, 240, 210), 0.25), a), (1, mix(hull, (0, 0, 0), 0.45), a)]); c.fill()
    line(c, [(x - w * 0.48, y - h * 0.75), (x + w * 0.5, y - h * 0.7)], mix(hull, (255, 230, 170), 0.5), max(1.5, h * 0.09), 0.8 * a)
    line(c, [(x + w * 0.5, y - h * 1.0), (x + w * 0.76, y - h * 1.9)], mix(hull, (0, 0, 0), 0.3), max(1.5, w * 0.008), a)
    mh = w * (0.7 if clipper else 0.62); ns = 4 if clipper else 3
    for i in range(masts):
        mx = x - w * 0.28 + i * w * 0.56 / max(1, masts - 1) if masts > 1 else x
        hh = mh * (1.0 if i == masts // 2 else 0.82)
        line(c, [(mx, y - h * 0.9), (mx, y - h * 0.9 - hh)], mix(hull, (0, 0, 0), 0.3), max(2, w * 0.01), a)
        for k in range(ns):
            ya = y - h * 1.1 - hh * (k / ns) - hh * 0.04; yb = y - h * 1.1 - hh * ((k + 1) / ns) + hh * 0.02
            sw = w * (0.2 - 0.035 * k)
            c.move_to(mx - sw / 2, ya); c.curve_to(mx - sw * 0.3, (ya + yb) / 2, mx - sw * 0.36, (ya + yb) / 2, mx - sw * 0.42, yb)
            c.line_to(mx + sw * 0.42, yb); c.curve_to(mx + sw * 0.56, (ya + yb) / 2, mx + sw * 0.6, (ya + yb) / 2, mx + sw / 2, ya); c.close_path()
            lgrad(c, mx - sw / 2, 0, mx + sw / 2, 0, [(0, mix(sail, (0, 0, 0), 0.22), a), (0.6, sail, a), (1, mix(sail, (255, 255, 255), 0.3), a)]); c.fill()
    fillp(c, [(x + w * 0.26, y - h * 1.2), (x + w * 0.72, y - h * 1.8), (x + w * 0.27, y - h * 1.1 - mh * 0.7)], mix(sail, (0, 0, 0), 0.1), 0.95 * a)


def fort(c, x, base, w, h, rgb=(196, 176, 140), towers=4, pennant=RED):
    citywall(c, x - w / 2, x + w / 2, base, h, rgb, seed=3, towers=towers, gate=x)
    if pennant:
        line(c, [(x, base - h * 1.28), (x, base - h * 2.05)], (60, 50, 40), 3)
        fillp(c, [(x, base - h * 2.05), (x + h * 0.42, base - h * 1.94), (x, base - h * 1.83)], pennant)


def coin(c, x, y, r, kind='silver', a=1.0, tilt=0.45):
    rgb = SILVER if kind == 'silver' else GOLD
    c.save(); c.translate(x, y); c.scale(1, tilt)
    col(c, mix(rgb, (0, 0, 0), 0.45), a); c.arc(0, r * 0.35, r, 0, 6.2832); c.fill()
    rgrad(c, -r * 0.3, -r * 0.3, 0, r * 1.3, [(0, mix(rgb, (255, 255, 255), 0.5), a), (1, mix(rgb, (0, 0, 0), 0.15), a)]); c.arc(0, 0, r, 0, 6.2832); c.fill()
    c.restore()


def coinpile(c, x, base, w, h, n=60, r=11, kind='silver', seed=0):
    rd = random.Random(seed); pts = []
    for i in range(n):
        u = rd.uniform(-1, 1); v = rd.uniform(0, 1) * (1 - abs(u) ** 1.5)
        pts.append((x + u * w / 2, base - v * h))
    for (px, py) in sorted(pts, key=lambda p: p[1]):
        coin(c, px, py, r, kind)


def coinfall(S, x0, x1, y0, y1, n=14, depth=0.8, at=None, kind='silver', r=11, speed=260, until=None):
    """Coins dropping from y0 to y1 somewhere between x0 and x1, looping, from the moment `at` is spoken."""
    t0 = S.time(at) if at is not None else -99.0; t1 = S.time(until) if until is not None else 1e9
    span = float(y1 - y0)
    for i in range(n):
        c = S.new(depth); coin(c, S.rnd.uniform(x0, x1), y0, r, kind, tilt=S.rnd.uniform(0.35, 0.9))
        ph = S.rnd.uniform(0, 1); sp = speed * S.rnd.uniform(0.8, 1.25)
        S.set(xform=lambda t, ph=ph, sp=sp: (0, (((t - t0) * sp / span + ph) % 1.0) ** 1.6 * span, 0, 0, 0),
              alpha=lambda t, ph=ph, sp=sp: 0.0 if (t < t0 or t > t1) else min(1.0, 6 * (1 - (((t - t0) * sp / span + ph) % 1.0))))


def chest(c, x, base, w, rgb=(110, 70, 40), open_=True, fill='silver', seed=0):
    h = w * 0.5
    if open_:
        fillp(c, [(x - w / 2, base - h), (x - w * 0.46, base - h * 1.75), (x + w * 0.46, base - h * 1.75), (x + w / 2, base - h)], mix(rgb, (0, 0, 0), 0.4))
        if fill:
            coinpile(c, x, base - h + 6, w * 0.84, h * 0.5, n=int(w / 4), r=max(5, w * 0.045), kind=fill, seed=seed)
    lgrad(c, 0, base - h, 0, base, [(0, mix(rgb, (255, 230, 180), 0.2)), (1, mix(rgb, (0, 0, 0), 0.5))]); c.rectangle(x - w / 2, base - h, w, h); c.fill()
    for u in (0.12, 0.5, 0.88):
        col(c, (60, 50, 40)); c.rectangle(x - w / 2 + w * u - w * 0.03, base - h, w * 0.06, h); c.fill()
    col(c, GOLD); c.rectangle(x - w * 0.05, base - h * 0.75, w * 0.1, h * 0.22); c.fill()
    if not open_:
        c.move_to(x - w / 2, base - h); c.curve_to(x - w / 2, base - h * 1.55, x + w / 2, base - h * 1.55, x + w / 2, base - h)
        col(c, mix(rgb, (255, 230, 180), 0.1)); c.fill()


def paper(c, x, y, w, h, title=None, lines=8, seal=None, rot=0.0, rgb=(238, 226, 196), tsize=None, sub=None, stamp=None):
    """Sheet of parchment centred at x, y: scribbled lines, optional Hindi title and sub-title, wax seal colour, stamped word."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot))
    col(c, (0, 0, 0), 0.3); c.rectangle(-w / 2 + 8, -h / 2 + 10, w, h); c.fill()
    lgrad(c, 0, -h / 2, 0, h / 2, [(0, mix(rgb, (255, 255, 255), 0.25)), (1, mix(rgb, (150, 120, 80), 0.25))]); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    yy = -h / 2 + h * 0.1
    if title:
        ts = tsize or h * 0.085
        th = htext(c, title, 0, yy + ts, ts, (60, 36, 24), 1, align='c', shadow=0, width=w * 0.88)[1]; yy += th + ts * 0.5
        if sub:
            th = htext(c, sub, 0, yy + ts * 0.6, ts * 0.6, (96, 64, 44), 1, align='c', shadow=0, bold=False, width=w * 0.88)[1]; yy += th + ts * 0.4
    rd = random.Random(int(abs(x) + abs(y) + w))
    step = (h / 2 - h * 0.08 - yy) / max(1, lines)
    for i in range(lines):
        ly = yy + step * (i + 0.5); x0 = -w * 0.38
        while x0 < w * 0.36:
            l = rd.uniform(w * 0.04, w * 0.13)
            line(c, [(x0, ly), (min(x0 + l, w * 0.38), ly + rd.uniform(-1, 1))], (70, 50, 36), max(1.2, h * 0.006), 0.5); x0 += l + w * 0.025
    if seal:
        col(c, mix(seal, (0, 0, 0), 0.3)); c.arc(w * 0.3, h * 0.36, h * 0.085, 0, 6.2832); c.fill()
        col(c, seal); c.arc(w * 0.3 - 2, h * 0.36 - 2, h * 0.07, 0, 6.2832); c.fill()
    if stamp:
        c.save(); c.rotate(-0.16); ss = h * 0.11; sw = htext(c, stamp, 0, 0, ss, measure=True)[0]
        col(c, RED, 0.9); c.set_line_width(5); rrect(c, -sw / 2 - 18, -ss * 0.95, sw + 36, ss * 1.75, 8); c.stroke()
        htext(c, stamp, 0, ss * 0.42, ss, RED, 0.92, align='c', shadow=0); c.restore()
    c.restore()


def ledger(c, x, y, w, h, rot=0, red=False):
    """Open account book centred at x, y; red=True writes many of the figures in red ink."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot))
    col(c, (0, 0, 0), 0.3); c.rectangle(-w / 2 + 8, -h / 2 + 12, w + 16, h + 12); c.fill()
    col(c, (70, 40, 30)); c.rectangle(-w / 2 - 10, -h / 2 - 8, w + 20, h + 16); c.fill()
    lgrad(c, -w / 2, 0, 0, 0, [(0, (244, 234, 206)), (1, (214, 200, 170))]); c.rectangle(-w / 2, -h / 2, w / 2, h); c.fill()
    lgrad(c, 0, 0, w / 2, 0, [(0, (214, 200, 170)), (1, (244, 234, 206))]); c.rectangle(0, -h / 2, w / 2, h); c.fill()
    rd = random.Random(int(w + h))
    for i in range(12):
        ly = -h / 2 + h * (0.1 + 0.07 * i)
        for s in (-1, 1):
            x0 = (-w / 2 + w * 0.04) if s < 0 else w * 0.04
            line(c, [(x0, ly), (x0 + w * rd.uniform(0.18, 0.28), ly)], (70, 50, 36), 1.8, 0.5)
            line(c, [(x0 + w * 0.33, ly), (x0 + w * rd.uniform(0.38, 0.42), ly)], RED if red and rd.random() < 0.6 else (70, 50, 36), 2.4, 0.75)
    c.restore()


def candle(S, c, x, base, h=90, depth=0.7, r=260, strength=0.5):
    col(c, (232, 222, 196)); c.rectangle(x - h * 0.09, base - h, h * 0.18, h); c.fill()
    col(c, (150, 120, 60)); c.rectangle(x - h * 0.2, base - 4, h * 0.4, 8); c.fill()
    col(c, (255, 214, 120)); c.move_to(x, base - h - h * 0.34); c.curve_to(x + h * 0.1, base - h - h * 0.1, x + h * 0.07, base - h, x, base - h)
    c.curve_to(x - h * 0.07, base - h, x - h * 0.1, base - h - h * 0.1, x, base - h - h * 0.34); c.fill()
    S.glow(x, base - h - h * 0.15, r, (255, 180, 90), depth, strength=strength, flicker=0.3, rate=2.2)


def room(S, wall=(96, 78, 64), floor=(70, 50, 38), yf=780, window=None, depth=0.3):
    """Interior backdrop: back wall and floor.  window = (x, y, w, h, sky colour) adds a paned window."""
    c = S.new(depth); lgrad(c, 0, Y0, 0, yf, [(0, mix(wall, (0, 0, 0), 0.45)), (1, wall)]); c.rectangle(X0, Y0, X1 - X0, yf - Y0); c.fill()
    lgrad(c, 0, yf, 0, Y1, [(0, floor), (1, mix(floor, (0, 0, 0), 0.6))]); c.rectangle(X0, yf, X1 - X0, Y1 - yf); c.fill()
    col(c, mix(wall, (0, 0, 0), 0.5)); c.rectangle(X0, yf - 14, X1 - X0, 14); c.fill()
    if window:
        x, y, w, h, sk = window; fr = mix(wall, (0, 0, 0), 0.55)
        col(c, fr); c.rectangle(x - 12, y - 12, w + 24, h + 24); c.fill()
        lgrad(c, 0, y, 0, y + h, [(0, sk), (1, mix(sk, (255, 255, 255), 0.35))]); c.rectangle(x, y, w, h); c.fill()
        for i in range(1, 3):
            line(c, [(x + w * i / 3, y), (x + w * i / 3, y + h)], fr, 6)
        line(c, [(x, y + h / 2), (x + w, y + h / 2)], fr, 6)
    return c


def desk(S, rgb=(92, 60, 40), depth=0.35):
    """Table top seen from above, filling the frame; papers and objects go on later layers."""
    c = S.new(depth); lgrad(c, 0, Y0, 0, Y1, [(0, mix(rgb, (0, 0, 0), 0.35)), (0.5, rgb), (1, mix(rgb, (0, 0, 0), 0.5))]); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.fill()
    rd = random.Random(5)
    for i in range(90):
        y = rd.uniform(Y0, Y1); line(c, [(X0, y), (X1, y + rd.uniform(-20, 20))], (0, 0, 0), rd.uniform(1, 3), 0.06)
    return c


def pfig(c, x, base, h, kind='coat', rgb=None, flip=False, a=1.0, back=False):
    """Anonymous period figure with no face.  kinds: coat (European, tricorn hat), sepoy (soldier with musket),
    farmer (dhoti and turban), noble (long robe and turban), weaver and clerk (seated), official (Qing robe and cap)."""
    cols = {'coat': (120, 40, 40), 'sepoy': (170, 44, 40), 'farmer': (226, 214, 190), 'noble': (40, 110, 100), 'weaver': (214, 190, 150),
            'clerk': (60, 60, 80), 'official': (40, 60, 110)}
    rgb = rgb or cols[kind]; skin = (214, 176, 150) if kind in ('coat', 'clerk') else (120, 84, 60)
    c.save(); c.translate(x, base)
    if flip:
        c.scale(-1, 1)
    seated = kind in ('weaver', 'clerk')
    if not seated:
        if kind in ('noble', 'official'):
            fillp(c, [(-h * 0.14, -h * 0.5), (-h * 0.19, 0), (h * 0.19, 0), (h * 0.14, -h * 0.5)], mix(rgb, (0, 0, 0), 0.12), a)
        else:
            for s in (-1, 1):
                col(c, (236, 230, 214), a); c.rectangle(s * h * 0.07 - h * 0.045, -h * 0.48, h * 0.09, h * 0.44); c.fill()
                col(c, (30, 24, 20), a); c.rectangle(s * h * 0.07 - h * 0.05, -h * 0.05, h * 0.12, h * 0.05); c.fill()
        ty = -h * 0.48; top = ty - h * 0.34
    else:
        fillp(c, [(-h * 0.2, -h * 0.1), (-h * 0.24, 0), (h * 0.26, 0), (h * 0.2, -h * 0.12)], mix(rgb, (0, 0, 0), 0.25), a)
        ty = -h * 0.1; top = ty - h * 0.3
    c.move_to(-h * 0.13, ty); c.line_to(-h * 0.15, top + h * 0.03); c.curve_to(-h * 0.1, top - h * 0.02, h * 0.1, top - h * 0.02, h * 0.15, top + h * 0.03)
    c.line_to(h * 0.13, ty); c.close_path()
    lgrad(c, -h * 0.15, 0, h * 0.15, 0, [(0, mix(rgb, (255, 255, 255), 0.12), a), (1, mix(rgb, (0, 0, 0), 0.35), a)]); c.fill()
    if kind == 'coat':
        fillp(c, [(-h * 0.13, ty), (-h * 0.16, ty + h * 0.16), (h * 0.16, ty + h * 0.16), (h * 0.13, ty)], mix(rgb, (0, 0, 0), 0.2), a)
    if kind == 'sepoy':
        line(c, [(-h * 0.12, top + h * 0.05), (h * 0.12, ty)], (240, 236, 220), h * 0.03, a)
        line(c, [(h * 0.12, top + h * 0.05), (-h * 0.12, ty)], (240, 236, 220), h * 0.03, a)
    line(c, [(h * 0.12, top + h * 0.06), (h * 0.17, ty + h * 0.02)], mix(rgb, (0, 0, 0), 0.2), h * 0.07, a)
    hy = top - h * 0.09
    col(c, skin, a); c.arc(0, hy, h * 0.075, 0, 6.2832); c.fill()
    if kind == 'coat':
        if back:
            col(c, (220, 214, 200), a); c.arc(0, hy, h * 0.077, 0, 6.2832); c.fill()
        fillp(c, [(-h * 0.15, hy - h * 0.05), (0, hy - h * 0.15), (h * 0.15, hy - h * 0.05), (0, hy - h * 0.07)], (30, 26, 30), a)
    elif kind == 'sepoy':
        col(c, (30, 30, 40), a); c.rectangle(-h * 0.07, hy - h * 0.17, h * 0.14, h * 0.11); c.fill()
        line(c, [(h * 0.2, -h * 0.2), (h * 0.2, -h * 1.18)], (60, 44, 30), h * 0.028, a)
        line(c, [(h * 0.2, -h * 1.18), (h * 0.2, -h * 1.3)], (190, 190, 190), h * 0.014, a)
    elif kind in ('farmer', 'noble', 'weaver'):
        tc = (214, 60, 50) if kind == 'farmer' else ((236, 200, 90) if kind == 'noble' else (236, 230, 214))
        col(c, tc, a); c.save(); c.translate(0, hy - h * 0.06); c.scale(1, 0.62); c.arc(0, 0, h * 0.1, 0, 6.2832); c.fill(); c.restore()
    elif kind == 'official':
        fillp(c, [(-h * 0.1, hy - h * 0.05), (0, hy - h * 0.14), (h * 0.1, hy - h * 0.05)], (20, 20, 26), a)
    elif kind == 'clerk':
        col(c, (60, 50, 40), a); c.arc(0, hy - h * 0.02, h * 0.078, 3.1416, 6.2832); c.fill()
    c.restore()


def prow(c, x0, x1, base, n, h, kind='sepoy', seed=0, jitter=0.06, **kw):
    """Row of period figures between x0 and x1."""
    rd = random.Random(seed)
    for i in range(n):
        pfig(c, x0 + (x1 - x0) * (i + 0.5) / n + rd.uniform(-1, 1) * h * jitter, base + rd.uniform(-2, 2), h * rd.uniform(0.95, 1.05), kind, **kw)


def army(c, x0, x1, y0, y1, rows, n, h, rgb=(150, 40, 36), seed=0):
    """Distant block of tiny soldiers in rows (far rows smaller)."""
    rd = random.Random(seed)
    for r in range(rows):
        u = r / max(1, rows - 1); y = y0 + (y1 - y0) * u; hh = h * (0.6 + 0.4 * u)
        for i in range(n):
            figure(c, x0 + (x1 - x0) * (i + rd.uniform(0.2, 0.8)) / n, y, hh, mix(rgb, (0, 0, 0), 0.25 * (1 - u)))


def cannon(c, x, base, s, flip=False, rgb=(40, 40, 46)):
    c.save(); c.translate(x, base)
    if flip:
        c.scale(-1, 1)
    c.save(); c.rotate(-0.14); col(c, rgb); c.rectangle(-s * 0.2, -s * 0.62, s * 1.3, s * 0.22); c.fill(); c.restore()
    line(c, [(-s * 0.1, -s * 0.3), (-s * 0.9, 0)], (70, 48, 30), s * 0.1)
    col(c, (70, 48, 30)); c.arc(0, -s * 0.3, s * 0.3, 0, 6.2832); c.fill(); col(c, (30, 22, 16)); c.arc(0, -s * 0.3, s * 0.08, 0, 6.2832); c.fill()
    c.restore()


def loom(S, x, base, w, h, depth=0.7, cloth=(236, 228, 210), wood=(96, 64, 40), still=False):
    """Handloom: frame, warp threads and woven cloth, with a shuttle that keeps crossing (unless still)."""
    c = S.new(depth)
    for sx in (-1, 1):
        line(c, [(x + sx * w / 2, base), (x + sx * w / 2, base - h)], wood, w * 0.035)
    line(c, [(x - w / 2, base - h), (x + w / 2, base - h)], wood, w * 0.035); line(c, [(x - w / 2, base - h * 0.45), (x + w / 2, base - h * 0.45)], wood, w * 0.03)
    n = max(8, int(w / 7))
    for i in range(n):
        xx = x - w * 0.44 + w * 0.88 * i / (n - 1); line(c, [(xx, base - h * 0.96), (xx, base - h * 0.47)], cloth, 1.3, 0.75)
    lgrad(c, 0, base - h * 0.45, 0, base - h * 0.12, [(0, cloth), (1, mix(cloth, (0, 0, 0), 0.25))]); c.rectangle(x - w * 0.44, base - h * 0.44, w * 0.88, h * (0.3 if not still else 0.1)); c.fill()
    for i in range(5 if not still else 2):
        line(c, [(x - w * 0.44, base - h * (0.4 - 0.05 * i)), (x + w * 0.44, base - h * (0.4 - 0.05 * i))], mix(cloth, (190, 60, 50), 0.5), 2, 0.5)
    c = S.new(depth); col(c, (190, 60, 50)); rrect(c, x - w * 0.06, base - h * 0.5, w * 0.12, max(5, h * 0.03), 3); c.fill()
    if not still:
        ph = S.rnd.uniform(0, 6)
        S.set(xform=lambda t, ph=ph: (w * 0.36 * math.sin(2.4 * t + ph), 0, 0, 0, 0))


def bale(c, x, base, w, h=None, rgb=(226, 214, 190)):
    h = h or w * 0.62
    rrect(c, x - w / 2, base - h, w, h, h * 0.18); lgrad(c, 0, base - h, 0, base, [(0, mix(rgb, (255, 255, 255), 0.3)), (1, mix(rgb, (0, 0, 0), 0.3))]); c.fill()
    for u in (0.3, 0.7):
        line(c, [(x - w / 2 + w * u, base - h), (x - w / 2 + w * u, base)], (120, 90, 60), max(2, w * 0.03), 0.8)


def crate(c, x, base, s, rgb=(150, 110, 70), label=None):
    lgrad(c, 0, base - s, 0, base, [(0, mix(rgb, (255, 240, 200), 0.2)), (1, mix(rgb, (0, 0, 0), 0.4))]); c.rectangle(x - s / 2, base - s * 0.8, s, s * 0.8); c.fill()
    col(c, mix(rgb, (0, 0, 0), 0.5)); c.set_line_width(max(1.5, s * 0.04)); c.rectangle(x - s / 2, base - s * 0.8, s, s * 0.8); c.stroke()
    line(c, [(x - s / 2, base - s * 0.8), (x + s / 2, base)], mix(rgb, (0, 0, 0), 0.4), max(1, s * 0.025), 0.6)
    if label:
        htext(c, label, x, base - s * 0.3, s * 0.2, (50, 30, 20), 0.9, align='c', shadow=0)


def stack(c, fn, x0, base, cols, rows, s, gap=4, **kw):
    """Pyramid stack of crates or bales: fn(c, x, base, s, **kw)."""
    for r in range(rows):
        for i in range(max(1, cols - r)):
            fn(c, x0 + (i + r * 0.5) * (s + gap), base - r * s * 0.8, s, **kw)


def house(c, x, base, w, h, rgb=(150, 120, 100), floors=3, bays=3, roof='flat', lit=0.0, door=True, seed=0, win=(40, 50, 70)):
    """Georgian house or warehouse front with a grid of windows; lit = share of windows glowing."""
    rd = random.Random(seed)
    lgrad(c, x - w / 2, 0, x + w / 2, 0, [(0, mix(rgb, (255, 240, 220), 0.12)), (1, mix(rgb, (0, 0, 0), 0.3))]); c.rectangle(x - w / 2, base - h, w, h); c.fill()
    if roof == 'gable':
        fillp(c, [(x - w / 2 - 6, base - h), (x, base - h - w * 0.3), (x + w / 2 + 6, base - h)], mix(rgb, (0, 0, 0), 0.5))
    elif roof == 'hip':
        fillp(c, [(x - w / 2 - 6, base - h), (x - w * 0.3, base - h - h * 0.14), (x + w * 0.3, base - h - h * 0.14), (x + w / 2 + 6, base - h)], mix(rgb, (0, 0, 0), 0.5))
    else:
        col(c, mix(rgb, (0, 0, 0), 0.35)); c.rectangle(x - w / 2 - 5, base - h - 8, w + 10, 10); c.fill()
    fh = h / (floors + 0.35); bw = w / bays
    for f in range(floors):
        for b in range(bays):
            wx = x - w / 2 + bw * (b + 0.5); wy = base - h + fh * (f + 0.25); ww = bw * 0.42; wh = fh * 0.55
            if door and f == floors - 1 and b == bays // 2:
                col(c, (40, 28, 22)); c.rectangle(wx - ww * 0.6, base - fh * 0.85, ww * 1.2, fh * 0.85); c.fill(); continue
            col(c, (255, 206, 120) if rd.random() < lit else win); c.rectangle(wx - ww / 2, wy, ww, wh); c.fill()
            line(c, [(wx, wy), (wx, wy + wh)], mix(rgb, (0, 0, 0), 0.3), 1.5); line(c, [(wx - ww / 2, wy + wh / 2), (wx + ww / 2, wy + wh / 2)], mix(rgb, (0, 0, 0), 0.3), 1.5)


def smoke(S, x, y, depth=0.5, n=5, rise=160, r=46, rgb=(200, 200, 200), a=0.35, rate=0.12, spread=60, at=None):
    """Puffs that rise, drift and fade in a loop (chimneys, guns, fires, steam)."""
    t0 = S.time(at) if at is not None else -99.0
    for i in range(n):
        c = S.new(depth); rgrad(c, x, y, 0, r, [(0, rgb, a), (1, rgb, 0)]); c.arc(x, y, r, 0, 6.2832); c.fill()
        ph = i / n; dx = S.rnd.uniform(-1, 1) * spread
        S.set(xform=lambda t, ph=ph, dx=dx: (dx * ((t * rate + ph) % 1.0), -rise * ((t * rate + ph) % 1.0), 0, 0, 0),
              alpha=lambda t, ph=ph: 0.0 if t < t0 else max(0.0, math.sin(math.pi * ((t * rate + ph) % 1.0))) ** 0.8)


def rain(S, amount=26, depth=1.0, at=None, until=None, rgb=(206, 218, 230)):
    """Steady rain in two layers, optionally only between two spoken phrases."""
    t0 = S.time(at) if at is not None else None; t1 = S.time(until) if until is not None else None
    for k in range(2):
        c = S.new(depth, at=t0, fade=2.0, until=t1); rd = random.Random(k + 3)
        tile = [(rd.uniform(0, 300), rd.uniform(0, 250), rd.uniform(22, 50), rd.uniform(1.2, 2.2), rd.uniform(0.2, 0.5)) for _ in range(amount)]
        for ty in range(Y0, Y1, 250):
            for tx in range(X0, X1, 300):
                for (x, y, l, w, a) in tile:
                    line(c, [(tx + x, ty + y), (tx + x - l * 0.15, ty + y + l)], rgb, w, a)
        sp = 820 + k * 260
        S.set(xform=lambda t, sp=sp: (0, (t * sp) % 250 - 250, 0, 0, 0))


# approximate outlines (lon, lat) used to show the spread of East India Company rule; drawn clipped to the coast
REGIONS = {
    'bengal': [(83.3, 27.3), (84.5, 27.4), (86, 26.6), (88.2, 26.7), (89.8, 26.2), (92.3, 25), (92.6, 22.5), (92.3, 20.5), (91, 21.5), (89, 21.0), (87.5, 20.8),
               (87, 20.0), (85.5, 21), (84, 22), (83.3, 24), (83.3, 25.5)],
    'circars': [(85.2, 19.6), (84, 18.2), (82.3, 16.5), (80.5, 15.4), (79.9, 16.3), (81.5, 17.6), (83.5, 19.4)],
    'south': [(80.6, 15.6), (80.6, 13), (80.1, 10.3), (79.2, 9.0), (77.6, 7.9), (76.8, 8.4), (76.1, 10.5), (74.9, 12.5), (74.6, 14), (76, 15.2), (78, 15.8)],
    'doab': [(77, 30.3), (78.5, 30.5), (80.2, 29), (79.6, 27.4), (80.5, 26.2), (82.5, 26), (83.3, 27.3), (83.3, 24.2), (81, 24.5), (79, 25.3), (77.5, 26.8), (76.8, 28.5)],
    'centre': [(68.3, 23.2), (70.3, 27.8), (73.8, 30), (76.8, 28.5), (77.5, 26.8), (79, 25.3), (83.3, 24.2), (84, 22), (85.5, 21), (85.2, 19.6), (83.5, 19.4),
               (81.5, 17.6), (79.9, 16.3), (78, 15.8), (76, 15.2), (74.6, 14), (72.9, 16), (72.6, 19.5), (72.4, 21.5), (70, 20.5), (68.7, 22.2)],
    'assam': [(89.8, 26.2), (92.3, 25), (94, 25.5), (95.9, 27.4), (94.5, 27.9), (92, 26.9)],
    'sindh': [(66.5, 25), (67.4, 23.7), (68.5, 23.4), (70.3, 26), (70.3, 28), (69.5, 28.5), (67.4, 28.3), (66.8, 26.5)],
    'punjab': [(70.3, 28), (69.8, 30), (70.3, 32.5), (71.5, 34), (73.5, 34.3), (75.5, 33), (76.8, 31), (77, 30.3), (76.8, 28.5), (73.8, 30), (71.5, 28.2)],
    'awadh': [(80.2, 29), (81.2, 28.2), (83.3, 27.3), (82.5, 26), (80.5, 26.2), (79.6, 27.4)],
}


def imap(S, lon0=80.5, lat0=22.3, k=38, sea=((30, 84, 128), (18, 58, 96)), land=((228, 210, 172), (204, 182, 140)), depth=0.5, grid=True, mist=0.07):
    """Bright map for daytime documentaries.  Returns (proj, clip): proj(lon, lat) -> design x, y and
    clip(context) which clips later drawing to the land (for territories)."""
    cl = math.cos(math.radians(lat0))

    def proj(lon, lat):
        return 960 + (lon - lon0) * k * cl, 540 - (lat - lat0) * k
    c = S.new(depth - 0.15); sky(c, sea[0], sea[1], yh=1350)
    if grid:
        step = 10 if k < 60 else 5
        lon = math.floor((lon0 - 2400 / (k * cl)) / step) * step
        while lon < lon0 + 2400 / (k * cl):
            x = proj(lon, 0)[0]; line(c, [(x, Y0), (x, Y1)], (255, 255, 255), 1, 0.08); lon += step
        lat = math.floor((lat0 - 1400 / k) / step) * step
        while lat < lat0 + 1400 / k:
            y = proj(0, lat)[1]; line(c, [(X0, y), (X1, y)], (255, 255, 255), 1, 0.08); lat += step
    polys = []
    for rings in _land():
        pts0 = [proj(*p) for p in rings[0]]
        xs = [p[0] for p in pts0]; ys = [p[1] for p in pts0]
        if max(xs) < X0 or min(xs) > X1 or max(ys) < Y0 or min(ys) > Y1:
            continue
        polys.append([[(min(max(px, -9000), 9000), min(max(py, -9000), 9000)) for (px, py) in (proj(*p) for p in ring)] for ring in rings])

    def path(c):
        c.new_path()
        for rings in polys:
            for ring in rings:
                poly(c, ring)

    def clip(c):
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); path(c); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c = S.new(depth); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    path(c); col(c, (255, 255, 255), 0.16); c.set_line_width(16); c.stroke()
    path(c); lgrad(c, 0, 0, 0, 1080, [(0, land[0]), (1, land[1])]); c.fill_preserve()
    col(c, (120, 96, 60), 0.75); c.set_line_width(1.8); c.stroke()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    if mist:
        S.drift('cloud', depth + 0.3, -200, 1300, (255, 255, 255), mist, v=(6, 2), scale=420)
    return proj, clip


def region(S, proj, clip, pts, rgb=RED, a=0.8, at=None, fade=1.2, depth=0.5, hatch=False):
    """Fill an approximate territory on an imap, clipped to the coast; hatch=True for influence rather than rule."""
    c = S.new(depth, at=at, fade=fade); c.save(); clip(c)
    q = [proj(*p) for p in pts]
    if hatch:
        blob(c, q, rgb, 0.18, tension=0.35)
        c.new_path(); poly(c, q); c.clip()
        xs = [p[0] for p in q]; ys = [p[1] for p in q]; hh = max(ys) - min(ys); x = min(xs) - hh
        while x < max(xs):
            line(c, [(x, max(ys)), (x + hh, min(ys))], rgb, 5, a); x += 20
    else:
        blob(c, q, rgb, a, edge=mix(rgb, (255, 255, 255), 0.55), tension=0.35, lw=3)
    c.restore()
    return c


def mdot(c, proj, lon, lat, name=None, size=30, dx=16, dy=10, rgb=GOLD, r=8, align='l'):
    """City dot with a Hindi or English name on a map layer."""
    x, y = proj(lon, lat)
    c.new_path(); col(c, INK, 0.9); c.arc(x, y, r + 3, 0, 6.2832); c.fill(); col(c, rgb); c.arc(x, y, r, 0, 6.2832); c.fill()
    if name:
        htext(c, name, x + (dx if align == 'l' else -dx), y + dy, size, PAPER, 1, align=align, shadow=0.8)
    return x, y


def ipanel(S, top=(16, 22, 44), bot=(30, 40, 72), dust=0.08):
    """Ink-blue backdrop for diagrams and number scenes, with slow motes."""
    c = S.new(0.25); sky(c, top, bot, yh=1350)
    for x in range(X0, X1, 96):
        line(c, [(x, Y0), (x, Y1)], (255, 255, 255), 1, 0.03)
    for y in range(Y0, Y1, 96):
        line(c, [(X0, y), (X1, y)], (255, 255, 255), 1, 0.03)
    if dust:
        S.drift('dust', 1.0, -260, 1340, (210, 210, 230), dust, v=(4, -1.5))
    return c


def card(S, x, y, w, h, title, sub=None, at=None, depth=0.6, rgb=PAPER, accent=RED, icon=None, fade=0.6, tsize=40, big=None):
    """Paper card centred at x, y that appears when `at` is spoken.  icon(c, x, y, s) draws in the upper part;
    big = a large figure above the title."""
    c = S.new(depth, at=at, fade=fade)
    col(c, (0, 0, 0), 0.3); rrect(c, x - w / 2 + 8, y - h / 2 + 10, w, h, 16); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 16); col(c, rgb); c.fill()
    col(c, accent); c.rectangle(x - w / 2 + 18, y - h / 2, w - 36, 8); c.fill()
    yy = y - h / 2 + 30
    if icon:
        icon(c, x, y - h / 2 + h * 0.36, h * 0.5); yy = y + h * 0.1
    if big:
        bs = tsize * 1.9
        while htext(c, big, 0, 0, bs, measure=True)[0] > w - 40 and bs > 24:
            bs -= 4
        htext(c, big, x, yy + bs, bs, accent, 1, align='c', shadow=0); yy += bs * 1.25
    th = htext(c, title, x, yy + tsize, tsize, INK, 1, align='c', shadow=0, width=w - 40)[1]
    if sub:
        htext(c, sub, x, yy + th + tsize * 0.85, tsize * 0.62, (80, 80, 100), 1, align='c', shadow=0, bold=False, width=w - 40)
    return c


def harrow(S, x0, y0, x1, y1, at=None, rgb=GOLD, w=8, depth=0.6, fade=0.6):
    """Bold arrow that appears when `at` is spoken."""
    c = S.new(depth, at=at, fade=fade); arrow(c, x0, y0, x1, y1, rgb, w, 0.95, head=28)
    return c


def big(S, s, x, y, size, rgb=PAPER, at=None, depth=0.6, align='c', fade=0.6, until=None, width=None, bold=True):
    """Large Hindi text on its own layer, timed to a phrase."""
    c = S.new(depth, at=at, fade=fade, until=until); htext(c, s, x, y, size, rgb, 1, align=align, width=width, bold=bold)
    return c
