"""Layered scene engine for sleep-history videos.

Each scene is a stack of layers drawn once with cairo on a canvas 1.5x the frame
(2880x1620).  Per frame the layers are placed with a sub-pixel affine warp:
a slow camera move, parallax by depth, optional drift / fade / motion per layer,
slowly turning stars and soft light.  Nothing is drawn with whole-pixel steps.
"""
import os, json, math, random
import numpy as np, cv2, cairo

W, H = 1920, 1080
CW, CH = 2880, 1620
OX, OY = 480, 270            # design frame (0..1920, 0..1080) sits here on the canvas
FPS = int(os.environ.get('FPS', '30'))
HERE = os.path.dirname(os.path.abspath(__file__))


def ease(u):
    u = min(1.0, max(0.0, u))
    return 0.7 * u + 0.3 * (u * u * (3 - 2 * u))


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def fbm(h, w, base, octaves, rs):
    """Soft fractal noise in 0..1."""
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        s = max(2, int(base / (2 ** o)))
        g = rs.rand(h // s + 3, w // s + 3).astype(np.float32)
        out += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += amp
        amp *= 0.5
    out /= tot
    return np.clip((out - 0.25) / 0.5, 0, 1)


class Layer:
    def __init__(self, img, ox, oy, depth, add=False):
        self.img = img            # premultiplied BGRA uint8
        self.ox, self.oy = ox, oy  # canvas position of img[0,0]
        self.depth = depth
        self.add = add
        self.alpha = None         # f(t) -> 0..1
        self.xform = None         # f(t) -> (dx, dy, rot_deg, pivot_x, pivot_y) in canvas px
        self.vel = (0.0, 0.0)     # drift px/s
        self.screen = False       # screen-space overlay (not moved by the camera)
        self.light = None         # (strength, speed) soft light band over this layer
        self.imgf = None          # f(t) -> premultiplied BGRA image or None: redrawn per frame (counters)


class Scene:
    def __init__(self, seed, dur, t_of=None):
        self.rnd = random.Random(seed)
        self.rs = np.random.RandomState(seed)
        self.dur = dur            # full on-screen time including fades
        self.pre = 0.0            # seconds on screen before the anchor sentence
        self.items = []           # z-ordered: Layer or ('stars', dict)
        self._open = []           # (surface, depth, kwargs) being drawn
        self.camera = ('in', 0.12, 0.0, 0.0)
        self.t_of = t_of or (lambda phrase: 0.0)

    # ---- drawing surfaces -------------------------------------------------
    def new(self, depth, at=None, fade=3.0, until=None, add=False, screen=False):
        """Start a new layer; returns a cairo context in design coordinates."""
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW if not screen else W, CH if not screen else H)
        c = cairo.Context(surf)
        if not screen:
            c.translate(OX, OY)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        slot = {'surf': surf, 'depth': depth, 'add': add, 'screen': screen, 'layer': None,
                'at': at, 'fade': fade, 'until': until}
        self.items.append(slot)
        self._last = slot
        return c

    def time(self, at):
        """Scene-local seconds for a phrase (looked up in the narration) or a number."""
        if at is None:
            return None
        if isinstance(at, (int, float)):
            return float(at)
        return self.t_of(at)

    def dyn(self, fn, x, y, alpha=None):
        """Screen-space overlay whose picture is made per frame: fn(t) -> premultiplied BGRA array or None."""
        L = Layer(np.zeros((2, 2, 4), np.uint8), x, y, 0)
        L.screen = True; L.imgf = fn; L.alpha = alpha
        self.items.append(L)
        return L

    def last(self):
        return self._last

    def set(self, slot=None, **kw):
        (slot or self._last).update(kw)

    # ---- ambient helpers --------------------------------------------------
    def stars(self, n=420, pole=(1500, -900), speed=0.12, bright=1.0, ymax=1000):
        self.items.append(('stars', dict(n=n, pole=pole, speed=speed, bright=bright, ymax=ymax,
                                         seed=self.rnd.randint(0, 1 << 30))))

    def drift(self, kind, depth, y0, y1, color, alpha, v=(6, 0), scale=260, add=False):
        """Soft drifting texture: 'cloud', 'mist', 'sand', 'dust'."""
        vx, vy = v
        tw = int(CW + abs(vx) * self.dur + 40)
        th = int((y1 - y0) + abs(vy) * self.dur + 40)
        if kind == 'dust':
            a = np.zeros((th, tw), np.float32)
            n = int(tw * th / 52000)
            for _ in range(n):
                x, y = self.rs.randint(4, tw - 4), self.rs.randint(4, th - 4)
                r = self.rs.uniform(1.2, 3.2)
                cv2.circle(a, (x, y), int(math.ceil(r)), float(self.rs.uniform(0.25, 1.0)), -1, cv2.LINE_AA)
            a = cv2.GaussianBlur(a, (0, 0), 1.6)
        elif kind == 'sand':
            g = fbm(th // 6 + 2, tw // 40 + 2, 6, 3, self.rs)
            a = cv2.resize(g, (tw, th), interpolation=cv2.INTER_CUBIC)
            a = np.clip((a - 0.45) * 2.2, 0, 1)
        else:
            a = fbm(th, tw, scale, 4, self.rs)
            a = np.clip((a - (0.35 if kind == 'cloud' else 0.2)) * 1.7, 0, 1)
        # vertical soft edges
        yy = np.linspace(0, 1, th, dtype=np.float32)[:, None]
        edge = np.clip(np.minimum(yy, 1 - yy) * 5.0, 0, 1)
        a = a * edge * alpha
        img = np.zeros((th, tw, 4), np.uint8)
        b, g_, r = color[2], color[1], color[0]
        img[..., 0] = (a * b).astype(np.uint8)
        img[..., 1] = (a * g_).astype(np.uint8)
        img[..., 2] = (a * r).astype(np.uint8)
        img[..., 3] = (a * 255).astype(np.uint8)
        ox = OX - 480 - (abs(vx) * self.dur + 20 if vx > 0 else 0) + 0
        oy = OY + y0 - (abs(vy) * self.dur + 20 if vy > 0 else 0)
        L = Layer(img, ox, oy, depth, add=add)
        L.vel = (vx, vy)
        self.items.append(L)
        return L

    def glow(self, x, y, r, color, depth, strength=0.5, flicker=0.14, rate=1.0, move=None):
        """Soft additive light (fire, lamp, marker) with slow gentle flicker."""
        r = int(r)
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
        d = np.sqrt(xx * xx + yy * yy) / r
        g = np.clip(1 - d, 0, 1) ** 2.2 * strength
        img = np.zeros((2 * r + 1, 2 * r + 1, 4), np.uint8)
        img[..., 0] = (g * color[2]).astype(np.uint8)
        img[..., 1] = (g * color[1]).astype(np.uint8)
        img[..., 2] = (g * color[0]).astype(np.uint8)
        L = Layer(img, OX + x - r, OY + y - r, depth, add=True)
        ph = self.rnd.uniform(0, 30)
        if flicker:
            L.alpha = lambda t, ph=ph, f=flicker, k=rate: 1 - f + f * (
                0.5 + 0.28 * math.sin(1.9 * k * (t + ph)) + 0.22 * math.sin(3.1 * k * (t + ph) + 1.3))
        if move:
            (dx, dy) = move
            L.xform = lambda t, dx=dx, dy=dy: (dx * smooth(t / max(1.0, self.dur)), dy * smooth(t / max(1.0, self.dur)), 0, 0, 0)
        self.items.append(L)
        return L

    def walker(self, path, depth, h=26, speed=9.0, color=(10, 14, 18), start=0.0, load=False):
        """A tiny generic figure walking slowly along a polyline (design coords)."""
        import prims as P
        s = int(h * 1.6)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, s * 2, s * 2)
        c = cairo.Context(surf)
        P.figure(c, s, s * 1.7, h, color, pose='carry' if load else 'walk')
        img = np.ndarray((s * 2, s * 2, 4), np.uint8, surf.get_data()).copy()
        segs, tot = [], 0.0
        for a, b in zip(path[:-1], path[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            segs.append((a, b, d)); tot += d
        L = Layer(img, OX - s, OY - s * 1.7, depth)

        def xf(t, segs=segs, tot=tot, speed=speed, start=start):
            d = (start * tot + speed * max(0.0, t)) % tot
            for a, b, l in segs:
                if d <= l:
                    u = d / l
                    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 0.6 * math.sin(t * 2.2 + start * 9), 0, 0, 0)
                d -= l
            return (path[-1][0], path[-1][1], 0, 0, 0)
        L.xform = xf
        self.items.append(L)
        return L

    def cam(self, kind, amt=0.12, fx=0.0, fy=0.0):
        self.camera = (kind, amt, fx, fy)

    # ---- finishing ----------------------------------------------------------
    def finish(self):
        out = []
        for it in self.items:
            if isinstance(it, dict):
                surf = it['surf']; surf.flush()
                w, h = surf.get_width(), surf.get_height()
                arr = np.ndarray((h, w, 4), np.uint8, surf.get_data())
                a = arr[..., 3]
                ys = np.where(a.max(axis=1) > 0)[0]
                if len(ys) == 0:
                    continue
                xs = np.where(a.max(axis=0) > 0)[0]
                y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
                L = Layer(arr[y0:y1, x0:x1].copy(), x0, y0, it['depth'], add=it['add'])
                L.screen = it['screen']
                t0 = self.time(it['at']); t1 = self.time(it['until']); fd = it['fade']
                if it.get('alpha'):
                    L.alpha = it['alpha']
                elif t0 is not None or t1 is not None:
                    def al(t, t0=t0, t1=t1, fd=fd):
                        v = 1.0
                        if t0 is not None:
                            v *= smooth((t - t0) / fd)
                        if t1 is not None:
                            v *= 1 - smooth((t - t1) / fd)
                        return v
                    L.alpha = al
                L.xform = it.get('xform')
                L.light = it.get('light')
                L.vel = it.get('vel', (0.0, 0.0))
                it['surf'] = None
                out.append(L)
            else:
                out.append(it)
        self.items = out
        # stars
        for i, it in enumerate(self.items):
            if isinstance(it, tuple):
                d = it[1]
                rs = np.random.RandomState(d['seed'])
                px, py = d['pole']
                R = 2600
                ang = rs.uniform(0, 2 * math.pi, d['n'] * 6)
                rad = np.sqrt(rs.uniform(0, 1, d['n'] * 6)) * R
                d['ang'], d['rad'] = ang, rad
                d['mag'] = rs.uniform(0.25, 1.0, d['n'] * 6) ** 2.2
                d['tw'] = rs.uniform(0, 6.28, d['n'] * 6)
                d['tp'] = rs.uniform(5, 14, d['n'] * 6)
        return self

    def cam_at(self, u):
        kind, amt, fx, fy = self.camera
        e = ease(u)
        cx, cy, s = OX + 960 + fx, OY + 540 + fy, 1.0
        lo = 1.0 - amt
        if kind == 'in':
            s = lo + (1 - lo) * e
        elif kind == 'out':
            s = 1.0 - (1 - lo) * e
        else:
            s = 0.95
            span = amt * (1920 if kind in ('left', 'right') else 1080)
            off = (e - 0.5) * span
            if kind == 'right': cx += off
            elif kind == 'left': cx -= off
            elif kind == 'down': cy += off
            elif kind == 'up': cy -= off
        return cx, cy, s

    def render(self, t, out=None):
        """t = seconds since the scene came on screen (start of its fade-in)."""
        if out is None:
            out = np.zeros((H, W, 3), np.uint8)
        else:
            out[:] = 0
        u = t / self.dur
        cx, cy, s = self.cam_at(u)
        tl = t - self.pre          # time relative to the anchor sentence
        c0x, c0y = OX + 960, OY + 540
        for it in self.items:
            if isinstance(it, tuple):
                self._stars(out, it[1], t, cx, cy, s)
                continue
            L = it
            a = 1.0 if L.alpha is None else L.alpha(tl)
            if a <= 0.004:
                continue
            if L.imgf is not None:
                im = L.imgf(tl)
                if im is None:
                    continue
                L.img = im
            ih, iw = L.img.shape[:2]
            if L.screen:
                sl, tx, ty = 1.0, L.ox, L.oy
                M = np.array([[1, 0, tx], [0, 1, ty]], np.float64)
            else:
                p = L.depth
                sl = 1 + (s - 1) * p
                lcx = c0x + (cx - c0x) * p
                lcy = c0y + (cy - c0y) * p
                dx = L.vel[0] * t; dy = L.vel[1] * t
                rot = 0.0; pvx = pvy = 0.0
                if L.xform is not None:
                    xdx, xdy, rot, pvx, pvy = L.xform(tl)
                    dx += xdx; dy += xdy
                # canvas point X -> output: sl*(X + d - lc) + (W/2, H/2); X = img px + origin
                if rot:
                    th = math.radians(rot)
                    ca, sa = math.cos(th), math.sin(th)
                    px, py = OX + pvx, OY + pvy
                    # rotate about pivot (canvas coords)
                    a11, a12, a21, a22 = ca, -sa, sa, ca
                    bx = px - ca * px + sa * py
                    by = py - sa * px - ca * py
                else:
                    a11, a12, a21, a22, bx, by = 1, 0, 0, 1, 0, 0
                M = np.array([
                    [sl * a11, sl * a12, sl * (a11 * L.ox + a12 * L.oy + bx + dx - lcx) + W / 2],
                    [sl * a21, sl * a22, sl * (a21 * L.ox + a22 * L.oy + by + dy - lcy) + H / 2]], np.float64)
            # output bounding box
            cs = np.array([[0, 0, 1], [iw, 0, 1], [0, ih, 1], [iw, ih, 1]], np.float64) @ M.T
            x0 = max(0, int(math.floor(cs[:, 0].min()))); x1 = min(W, int(math.ceil(cs[:, 0].max())) + 1)
            y0 = max(0, int(math.floor(cs[:, 1].min()))); y1 = min(H, int(math.ceil(cs[:, 1].max())) + 1)
            if x1 <= x0 or y1 <= y0:
                continue
            M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
            src = cv2.warpAffine(L.img, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
            if a < 0.999:
                src = cv2.convertScaleAbs(src, alpha=a)
            roi = out[y0:y1, x0:x1]
            bgr = src[..., :3]
            if L.add:
                cv2.add(roi, bgr, dst=roi)
            else:
                inv = cv2.cvtColor(255 - src[..., 3], cv2.COLOR_GRAY2BGR)
                cv2.multiply(roi, inv, dst=roi, scale=1 / 255.0)
                cv2.add(roi, bgr, dst=roi)
                if L.light:
                    self._light(roi, src[..., 3], L.light, t, x0, y0)
        return out

    _band = None

    def _light(self, roi, alpha, spec, t, x0, y0):
        """Soft band of moonlight sliding slowly across this layer only."""
        strength, speed = spec[0], spec[1]
        col = spec[2] if len(spec) > 2 else (150, 175, 190)
        if Scene._band is None:
            xx = np.arange(W * 3, dtype=np.float32)
            g = np.exp(-((xx - W * 1.5) / 420.0) ** 2)
            Scene._band = np.tile(g[None, :], (8, 1))
        h, w = alpha.shape
        # diagonal band: position depends on x + 0.35*y
        pos = W * 1.5 - (-600 + speed * t)
        M = np.array([[1, 0.35, pos + x0 + 0.35 * y0], [0, 0, 4]], np.float64)
        band = cv2.warpAffine(Scene._band, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                              borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        m = band * (alpha.astype(np.float32) * (strength / 255.0))
        add = cv2.merge([(m * col[2]).astype(np.uint8), (m * col[1]).astype(np.uint8), (m * col[0]).astype(np.uint8)])
        cv2.add(roi, add, dst=roi)

    def _stars(self, out, d, t, cx, cy, s):
        p = 0.22
        sl = 1 + (s - 1) * p
        lcx = OX + 960 + (cx - OX - 960) * p
        lcy = OY + 540 + (cy - OY - 540) * p
        ang = d['ang'] + math.radians(d['speed'] * t)
        X = OX + d['pole'][0] + d['rad'] * np.cos(ang)
        Y = OY + d['pole'][1] + d['rad'] * np.sin(ang)
        x = sl * (X - lcx) + W / 2
        y = sl * (Y - lcy) + H / 2
        ylim = sl * (OY + d['ymax'] - lcy) + H / 2
        ok = (x > -4) & (x < W + 4) & (y > -4) & (y < min(H + 4, ylim))
        tw = 0.82 + 0.18 * np.sin(d['tw'] + 6.283 * t / d['tp'])
        for i in np.where(ok)[0]:
            m = d['mag'][i]
            b = d['bright'] * tw[i] * (0.30 + 0.70 * m)
            fade = min(1.0, max(0.0, (ylim - y[i]) / 260.0))
            v = 150 * b * fade
            col = (v * 1.0, v * 0.97, v * 0.90)
            r = 0.75 + 1.25 * m
            cv2.circle(out, (int(round(x[i] * 16)), int(round(y[i] * 16))), int(round(r * 16)), col, -1, cv2.LINE_AA, 4)


# ---- final grade ----------------------------------------------------------
_vig = None
_dith = None
_lut = None
STYLE = 'sleep'              # 'sleep' (dim, capped highlights) or 'bright' (daytime documentary); set from <episode>/style.json


def grade(frame):
    """Vignette, soft highlight ceiling (no bright white), fixed dither against banding."""
    global _vig, _dith, _lut
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        v = np.clip(1.0 - (0.42 if STYLE == 'sleep' else 0.22) * np.clip(d - 0.35, 0, 1) ** 1.6, 0, 1)
        _vig = cv2.cvtColor((v * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
        rs = np.random.RandomState(7)
        amp = int(os.environ.get('DITHER', '0'))
        n = rs.randint(0, 2 * amp + 1, (H, W, 1)).astype(np.int16) - amp
        _dith = (np.repeat(np.clip(n, 0, amp).astype(np.uint8), 3, 2),
                 np.repeat(np.clip(-n, 0, amp).astype(np.uint8), 3, 2))
        x = np.arange(256, dtype=np.float32)
        knee = 150.0
        y = np.where(x < knee, x, knee + (x - knee) * 0.5)
        _lut = np.clip(y, 0, 205).astype(np.uint8)
        if STYLE == 'bright':
            _lut = np.clip(np.where(x < 225, x, 225 + (x - 225) * 0.7), 0, 246).astype(np.uint8)
    cv2.multiply(frame, _vig, dst=frame, scale=1 / 255.0)
    cv2.LUT(frame, _lut, dst=frame)
    cv2.add(frame, _dith[0], dst=frame)
    cv2.subtract(frame, _dith[1], dst=frame)
    return frame


# ---- timeline -------------------------------------------------------------
class Narration:
    def __init__(self, folder):
        self.folder = folder
        meta = json.load(open(os.path.join(folder, 'chapters.json'), encoding='utf8'))
        self.total = meta['total_seconds']
        self.ch = {}
        for m in meta['chapters']:
            d = json.load(open(os.path.join(folder, 'timestamps', 'ch%02d.json' % m['chapter']), encoding='utf8'))
            self.ch[m['chapter']] = (m['start_seconds'], d['text'], d['alignment']['character_start_times_seconds'], m)

    def t(self, ch, phrase):
        off, text, st, _ = self.ch[ch]
        i = text.find(phrase)
        if i < 0:
            raise KeyError('phrase not in chapter %d: %r' % (ch, phrase))
        return off + st[i]

    def sentence(self, ch, phrase):
        off, text, st, _ = self.ch[ch]
        i = text.find(phrase)
        j = i
        while j < len(text) and text[j] not in '.\n\u0964?':
            j += 1
        return text[i:j + 1].strip()
