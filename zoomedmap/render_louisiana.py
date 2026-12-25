import json, math, sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, DUR = 1080, 1920, 30, 42.14
CY = H * 0.47
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
# ---------- sharp daylight basemap (NASA Blue Marble 500 m, prepared once in map_hi.jpg) ----------
LV = [cv2.imread("map_hi.jpg")]
for _ in range(3): LV.append(cv2.resize(LV[-1], None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
LON0, LAT0, PPD = -140.0, 85.0, 60.0
def topo(path, obj):
    t = json.load(open(path)); sc, tr = t["transform"]["scale"], t["transform"]["translate"]; arcs = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(r):
        out = []
        for i in r:
            p = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p[1:] if out else p
        return np.array(out, np.float64)
    res = {}
    for g in t["objects"][obj]["geometries"]:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]] if g["type"] == "Polygon" else []
        res[g.get("properties", {}).get("name", "x")] = [ring(p[0]) for p in polys]
    return res
ST = topo("x_us-atlas-3.0.1.tgz/package/states-10m.json", "states"); NAT = topo("x_us-atlas-3.0.1.tgz/package/nation-10m.json", "nation")
CO = topo("x_world-atlas-2.0.2.tgz/package/countries-50m.json", "countries")
rings = lambda names: [r for n in names for r in ST[n]]
EAST = rings("Maine,New Hampshire,Vermont,Massachusetts,Rhode Island,Connecticut,New York,New Jersey,Pennsylvania,Delaware,Maryland,District of Columbia,Virginia,West Virginia,North Carolina,South Carolina,Georgia,Kentucky,Tennessee,Ohio,Indiana,Illinois,Michigan,Wisconsin,Alabama,Mississippi".split(","))
SPAIN = rings(["Florida"]) + CO["Mexico"]
BRIT = [r for r in CO["Canada"] if r[:, 1].min() < 62]
NATION = [r for rs in NAT.values() for r in rs if r[:, 0].min() > -130 and r[:, 1].max() < 50]
FRANCE = [r for r in CO["France"] if r[:, 0].min() > -6 and r[:, 1].min() > 41]
RIVER = np.array([(-95.2, 47.2), (-93.3, 44.98), (-91.2, 43.3), (-90.3, 41.5), (-91.1, 40.2), (-90.2, 38.6), (-89.2, 37.0), (-90.05, 35.15), (-91.1, 33.3), (-91.4, 31.55), (-91.19, 30.45), (-90.07, 29.95), (-89.25, 29.15)])
# Louisiana Purchase, drawn from its historical limits: Mississippi, Gulf, Sabine, Red River, 100th meridian, Arkansas River, Continental Divide, 49th parallel
LOUI = [np.array(list(map(tuple, RIVER[:11])) + [(-90.4, 30.3), (-89.8, 30.15), (-89.5, 30.1), (-89.2, 29.9), (-88.9, 29.0), (-90.0, 28.9), (-91.3, 29.1), (-92.3, 29.4), (-93.84, 29.6),
        (-93.7, 30.5), (-93.6, 31.2), (-94.04, 32.0), (-94.04, 33.55), (-95.0, 33.9), (-96.5, 33.8), (-97.3, 33.9), (-98.5, 34.1), (-99.4, 34.4), (-100.0, 34.56), (-100.0, 37.74),
        (-102.0, 38.05), (-103.5, 38.1), (-104.6, 38.27), (-105.2, 38.45), (-106.0, 38.55), (-106.3, 39.25), (-106.3, 42.0), (-107.9, 42.0), (-108.9, 42.4), (-109.6, 43.2), (-110.0, 43.9),
        (-110.7, 44.4), (-111.4, 44.6), (-112.8, 44.45), (-113.45, 45.05), (-113.9, 45.65), (-113.2, 45.95), (-112.5, 46.0), (-112.35, 46.7), (-112.6, 47.2), (-113.0, 47.8), (-113.5, 48.4),
        (-114.0, 48.95), (-114.06, 49.0), (-95.15, 49.0)], np.float64)]
RLAT, RLON = RIVER[::-1, 1], RIVER[::-1, 0]


KEYS = [(0.0, -96, 39.5, 56), (3.0, -94, 39.5, 52), (4.9, -90.5, 38, 40), (6.4, -90, 36, 34), (8.5, -100, 40.5, 44), (10.9, -99, 41, 40), (13.3, -91.5, 31.5, 16), (15.0, -90.5, 30.5, 11),
        (15.95, -55, 40, 58), (16.9, 1.5, 47.5, 26), (19.4, 2.3, 47.2, 21), (21.0, 0.5, 46.2, 27), (21.9, -40, 32, 62), (22.9, -72.5, 19, 16), (24.5, -72.9, 19.2, 12.5), (25.3, -0.5, 50.6, 27),
        (27.5, 0.3, 50.2, 23), (28.4, -45, 42, 60), (29.4, -97, 40, 50), (31.0, -98, 40.5, 49), (33.0, -99.6, 41.0, 41), (35.3, -101.5, 41.8, 33), (37.1, -101, 41.6, 31), (37.6, -96, 40, 50), (38.4, -95, 39.6, 48), (41.0, -98.2, 41.0, 35), (42.4, -96, 39.5, 56)]
_P = np.array([[k[1], k[2], math.log(k[3])] for k in KEYS]); _T = np.array([k[0] for k in KEYS]); _n = len(KEYS); _M = np.zeros_like(_P)
for i in range(1, _n - 1):          # monotone tangents: the camera arrives without overshooting
    d0 = (_P[i] - _P[i - 1]) / (_T[i] - _T[i - 1]); d1 = (_P[i + 1] - _P[i]) / (_T[i + 1] - _T[i])
    _M[i] = np.where(d0 * d1 > 0, 2 * d0 * d1 / np.where(d0 + d1 == 0, 1, d0 + d1), 0)
def cam(t):
    i = int(np.clip(np.searchsorted(_T, t, "right") - 1, 0, _n - 2)); h = _T[i + 1] - _T[i]; u = (t - _T[i]) / h
    p = (2 * u ** 3 - 3 * u ** 2 + 1) * _P[i] + (u ** 3 - 2 * u ** 2 + u) * h * _M[i] + (-2 * u ** 3 + 3 * u ** 2) * _P[i + 1] + (u ** 3 - u ** 2) * h * _M[i + 1]
    lon, lat, span = p[0], p[1], math.exp(p[2])
    while lat + 0.47 * (H / W) * span * math.cos(math.radians(lat)) > 83: span *= 0.97      # never show the top edge of the map
    return lon, lat, span
class View:
    def __init__(s, t):
        s.lon, s.lat, s.span = cam(t); s.kx = W / s.span; s.k = s.kx / math.cos(math.radians(s.lat))
    def xy(s, pts):
        p = np.asarray(pts, np.float64).reshape(-1, 2); return np.stack([(p[:, 0] - s.lon) * s.kx + W / 2, (s.lat - p[:, 1]) * s.k + CY], 1)
    def base(s):
        i = int(np.clip(math.floor(math.log2(PPD / s.kx)), 0, 3)); p = PPD / 2 ** i
        M = np.float32([[s.kx / p, 0, (LON0 - s.lon) * s.kx + W / 2], [0, s.k / p, (s.lat - LAT0) * s.k + CY]])
        return cv2.warpAffine(LV[i], M, (W, H), flags=cv2.INTER_CUBIC if s.kx > p else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def westdist(s):      # degrees west of the Mississippi for every pixel
        lon = s.lon + (np.arange(W) - W / 2) / s.kx; lat = s.lat - (np.arange(H) - CY) / s.k
        return (np.interp(lat, RLAT, RLON)[:, None] - lon[None, :]).astype(np.float32)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.06 - 0.38 * (((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H / 2) / (H * 0.66)) ** 2), 0.55, 1.0)[..., None]
def mask_of(v, rs):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(v.xy(r) * 8).astype(np.int32) for r in rs], 255, cv2.LINE_AA, 3); return m
def fill(img, m, col, a, border=0.75, bw=2):          # matte fill, thin white border, no bloom
    if a <= 0: return
    f = (m.astype(np.float32) / 255 * a * 0.80)[..., None]; img[:] = img * (1 - f) + (np.array(col, np.float32) * 0.86 + img * 0.14) * f
    if border > 0:
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); ov = np.zeros((H, W), np.uint8); cv2.drawContours(ov, cs, -1, 255, bw, cv2.LINE_AA)
        o = (ov.astype(np.float32) / 255 * a * border)[..., None]; img[:] = img * (1 - o) + 255 * o
def glowline(img, m_line, col, core, a):
    if a <= 0: return
    g = cv2.resize(cv2.GaussianBlur(cv2.resize(m_line, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 2.6), (W, H)).astype(np.float32)[..., None] / 255
    img += g * np.array(col, np.float32) * 1.1 * a; c = (m_line.astype(np.float32) / 255 * a * core)[..., None]; img[:] = img * (1 - c) + 255 * c
_tc = {}

SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
_WO = [0.0, 2.75, 3.21, 6.19, 6.73, 7.74, 7.94, 9.71, 9.94, 10.89, 11.25, 13.2, 13.57, 14.65, 15.07, 16.37, 16.58, 18.83, 19.6, 20.79, 21.29, 24.04, 24.44, 25.89, 26.29, 27.5, 27.6, 29.2, 29.33, 29.92, 30.38, 30.76, 31.17, 32.75, 33.12, 35.22, 35.76, 36.81, 37.18, 38.02, 38.41, 41.01, 41.22, 42.02, 42.4]
_WN = [0.0, 2.75, 3.05, 6.03, 6.23, 7.24, 7.34, 9.11, 9.23, 10.18, 10.4, 12.35, 12.5, 13.58, 13.8, 15.1, 15.22, 17.47, 17.77, 19.14, 19.358, 21.976, 22.091, 23.711, 23.908, 25.408, 25.628, 28.438, 28.891, 29.298, 29.755, 30.368, 30.772, 32.072, 32.222, 34.562, 34.812, 35.912, 36.062, 36.972, 37.192, 39.982, 40.302, 41.842, 42.14]
fwd = lambda t: float(np.interp(t, _WO, _WN)); inv = lambda t: float(np.interp(t, _WN, _WO))
XB, MD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
WHITE, YEL = (255, 255, 255), (40, 225, 255)
def text(s, size, col=WHITE, font=XB, track=0):
    k = (s, size, col, font, track)
    if k not in _tc:
        f = ImageFont.truetype(font, size); p = 30; xs = [0]
        for ch in s: xs.append(xs[-1] + f.getlength(ch) + track)
        asc, desc = f.getmetrics(); w, h = int(xs[-1]) + 2 * p, asc + desc + 2 * p
        def draw(fillc, dy):
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            if track:
                for ch, x in zip(s, xs): d.text((p + x, p + dy), ch, font=f, fill=fillc)
            else: d.text((p, p + dy), s, font=f, fill=fillc)
            return np.array(im)
        sh = draw((0, 0, 0, 255), max(2, size // 22)); top = draw(tuple(col) + (255,), 0).astype(np.float32)
        sa = np.minimum(255, cv2.GaussianBlur(sh[..., 3], (0, 0), max(3, size / 10)).astype(np.float32) * 1.25); ta = top[..., 3]
        out = np.zeros((h, w, 4), np.float32); a = ta + sa * (1 - ta / 255); out[..., :3] = top[..., :3] * (ta / np.maximum(a, 1))[..., None]; out[..., 3] = a; _tc[k] = out
    return _tc[k]
def put(img, rgba, cx, cy, alpha=1.0, scale=1.0, rot=0.0, wipe=1.0):
    if alpha <= 0.01 or scale <= 0.02 or wipe <= 0: return
    if wipe < 1:
        w = rgba.shape[1]; m = np.clip((wipe * (w + 70) - np.arange(w)) / 70, 0, 1).astype(np.float32); rgba = rgba.copy(); rgba[..., 3] *= m[None, :]
    if abs(scale - 1) > 1e-3: rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    if abs(rot) > 0.05:
        h, w = rgba.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, 1.0); c, s_ = abs(M[0, 0]), abs(M[0, 1]); nw, nh = int(h * s_ + w * c), int(h * c + w * s_)
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2; rgba = cv2.warpAffine(rgba, M, (nw, nh), flags=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2)); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if a1 <= a0 or b1 <= b0: return
    r = rgba[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; al = r[..., 3:4] / 255 * alpha; img[b0:b1, a0:a1] = img[b0:b1, a0:a1] * (1 - al) + r[..., :3] * al
ease = lambda u: u * u * u * (u * (6 * u - 15) + 10)
ramp = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1))
def pop(t, t0, d=0.24):
    u = (t - t0) / d
    return 0.0 if u <= 0 else 1.0 if u >= 1 else 1 + 2.0 * (u - 1) ** 3 + 1.0 * (u - 1) ** 2
def mlabel(img, v, s, lon, lat, px, ref, t, t0, t1, col=WHITE, rot=0.0, track=0, font=XB, dy=0, wipe_d=0.32):
    """A label that lives on the map: it grows and shrinks with the zoom and is never pushed around by the screen edge."""
    if not (t0 < t < t1 + 0.3): return
    sc = px / 110 * float(np.clip(ref / v.span, 0.3, 3.2))
    if sc * 110 < 15: return
    x, y = v.xy([(lon, lat)])[0]
    put(img, text(s, 110, col, font, track), x, y + dy * sc, alpha=1 - ramp(t, t1, t1 + 0.3), scale=sc, rot=rot, wipe=ramp(t, t0, t0 + wipe_d))
def pin(img, v, lon, lat, t, t0, t1, col=(60, 60, 235)):
    if not (t0 < t < t1): return
    x, y = v.xy([(lon, lat)])[0]; s = pop(t, t0) * (1 - ramp(t, t1 - 0.25, t1)); r = 18 + 30 * ((t - t0) * 1.4 % 1)
    if s <= 0: return
    ov = np.zeros((H, W), np.uint8); cv2.circle(ov, (int(x), int(y)), int(r), 255, 3, cv2.LINE_AA); o = (ov.astype(np.float32) / 255 * s * (1 - ((t - t0) * 1.4 % 1)))[..., None]; img[:] = img * (1 - o) + 255 * o
    cv2.circle(img, (int(x), int(y)), int(13 * s), col, -1, cv2.LINE_AA); cv2.circle(img, (int(x), int(y)), int(13 * s), (255, 255, 255), 3, cv2.LINE_AA)

def load_prop(f):
    im = cv2.imread(f); fl = im.astype(np.float32); key = np.clip((fl[..., 1] - np.maximum(fl[..., 0], fl[..., 2]) - 30) / 80, 0, 1); a = 1 - key
    bgm = (a < 0.5).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(bgm); edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    holes = np.zeros(a.shape, np.uint8)
    for j in range(1, n):
        if j not in edge and st[j, cv2.CC_STAT_AREA] < 3500: holes[lab == j] = 255
    if holes.any():
        holes = cv2.dilate(holes, np.ones((5, 5), np.uint8)); im = cv2.inpaint(im, holes, 4, cv2.INPAINT_TELEA); fl = im.astype(np.float32); a[holes > 0] = 1
    fl[..., 1] = np.minimum(fl[..., 1], np.maximum(fl[..., 0], fl[..., 2]) + 12)          # no green fringe
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 0.8)
    ys, xs = np.where(a > 0.05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; p = 40
    A = np.zeros((y1 - y0 + 2 * p, x1 - x0 + 2 * p), np.float32); A[p:-p, p:-p] = a[y0:y1, x0:x1]; C = np.zeros(A.shape + (3,), np.float32); C[p:-p, p:-p] = fl[y0:y1, x0:x1]
    sh = cv2.GaussianBlur(np.roll(A, 12, 0), (0, 0), 11) * 0.5; out = np.zeros(A.shape + (4,), np.float32); tot = A + sh * (1 - A)
    out[..., :3] = C * (A / np.maximum(tot, 1e-3))[..., None]; out[..., 3] = tot * 255; return out
PR = {n: load_prop(f"props/{n}.png") for n in ("cent", "ship", "coins", "hat", "chest")}
def _stamp():                       # the coin gets its value struck into it
    c = PR["cent"]; h, w = c.shape[:2]; f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 250)
    for dx, dy, col, al in ((5, 6, (150, 190, 235), 0.55), (0, 0, (38, 58, 105), 0.92)):
        im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im); l, t_, r, b = d.textbbox((0, 0), "3\u00a2", font=f); d.text(((w - (r - l)) / 2 - l + dx, (h - (b - t_)) / 2 - t_ + dy - 6), "3\u00a2", font=f, fill=255)
        m = (np.array(im).astype(np.float32) / 255 * al)[..., None]; c[..., :3] = c[..., :3] * (1 - m) + np.array(col, np.float32) * m
_stamp()
def prop(img, name, cx, cy, size, t, t0, t1, rot=0.0, flip=False):
    if not (t0 < t < t1): return
    r = np.ascontiguousarray(PR[name][:, ::-1]) if flip else PR[name]; s = size / max(r.shape[:2]) * pop(t, t0, 0.3) * (1 - 0.0 * t)
    put(img, r, cx, cy + 7 * math.sin((t - t0) * 3.6), alpha=1 - ramp(t, t1 - 0.22, t1), scale=s, rot=rot + 3.5 * math.sin((t - t0) * 2.3) + (1 - ramp(t, t0, t0 + 0.35)) * 22)
def mprop(img, v, name, lon, lat, size, ref, t, t0, t1, **k):
    x, y = v.xy([(lon, lat)])[0]; prop(img, name, x, y, size * float(np.clip(ref / v.span, 0.35, 2.6)), t, t0, t1, **k)
DESK = cv2.imread("props/desk.png")
SIG = np.array([(880 + 210 * u + 16 * math.sin(u * 31) * (1 - 0.5 * u), 1392 - 22 * u + 24 * math.sin(u * 19 + 1.0) * (1 - 0.55 * u)) for u in np.linspace(0, 1, 160)], np.float32)
def cutaway(t, t0, t1):
    """The treaty on the desk: a slow push towards the place where the name is being signed."""
    u = ease(ramp(t, t0, t1)); d = DESK.copy(); n = int(len(SIG) * ramp(t, t0 + 0.35, t1 - 0.35))
    if n > 1: ov = np.zeros(d.shape[:2], np.uint8); [cv2.line(ov, tuple(np.round(SIG[q] * 8).astype(int)), tuple(np.round(SIG[q + 1] * 8).astype(int)), 255, 2 + int(2 * abs(math.sin(q * 0.23))), cv2.LINE_AA, 3) for q in range(n - 1)]; o = (cv2.GaussianBlur(ov, (0, 0), 0.7).astype(np.float32) / 255 * 0.85)[..., None]; d = (d * (1 - o) + np.array((34, 46, 66), np.float32) * o).astype(np.uint8)
    z = 1.45 + 0.75 * u; cx = 800 + (975 - 800) * u; cy = 1180 + (1375 - 1180) * u; k = W / 1152 * z
    cx = float(np.clip(cx, W / 2 / k, 1152 - W / 2 / k)); cy = float(np.clip(cy, H / 2 / k, 2062 - H / 2 / k))
    return cv2.warpAffine(d, np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
TEAL, BLUE, ORNG, REDM = (150, 150, 48), (168, 96, 58), (70, 138, 208), (62, 66, 172)
HAITI, UK = CO["Haiti"], [r for r in CO["United Kingdom"] if r[:, 1].min() > 49.5 and r[:, 0].min() > -9]
S15 = "Louisiana,Arkansas,Missouri,Iowa,Minnesota,North Dakota,South Dakota,Nebraska,Kansas,Oklahoma,Montana,Wyoming,Colorado,Texas,New Mexico".split(",")
PH = [(0.0, 2.75, "America doubled in size for about three cents an acre."), (3.21, 6.19, "In 1803, the United States ended at the Mississippi River."), (6.73, 7.74, "Everything west of it,"),
      (7.94, 9.71, "all the way to the Rocky Mountains,"), (9.94, 10.89, "belonged to France."), (11.25, 13.2, "President Jefferson wanted just one thing:"), (13.57, 14.65, "the port of New Orleans."),
      (15.07, 16.37, "He sent his men to Paris,"), (16.58, 18.83, "ready to pay up to ten million dollars for it."), (19.6, 20.79, "But Napoleon had a problem."),
      (21.29, 24.04, "His army in Haiti had been wrecked by revolt and yellow fever,"), (24.44, 25.89, "and war with Britain was coming."), (26.29, 27.5, "He needed money, and fast."),
      (27.6, 29.2, "So France made an offer nobody expected."), (29.33, 29.92, "Not the port."), (30.38, 30.76, "All of it."), (31.17, 32.75, "The price: fifteen million dollars,"),
      (33.12, 35.22, "for 828,000 square miles."), (35.76, 36.81, "With one signature,"), (37.18, 38.02, "the country doubled."), (38.41, 41.01, "Fifteen future states would be carved out of that land."),
      (41.22, 42.02, "All for about three cents an acre.")]
CAPS = []          # short chunks of two to four words, timed inside each spoken phrase
for a, b, s in PH:
    ws = s.split(); n = max(1, round(len(ws) / 3)); per = math.ceil(len(ws) / n); ch = [" ".join(ws[i:i + per]) for i in range(0, len(ws), per)]
    tot = sum(len(c) for c in ch); pos = 0
    for c in ch: CAPS.append((a + (b - a) * pos / tot, a + (b - a) * (pos + len(c)) / tot, c)); pos += len(c)
CAPS = [(a, (CAPS[i + 1][0] if i + 1 < len(CAPS) and CAPS[i + 1][0] - b < 0.6 else b + 0.25), c) for i, (a, b, c) in enumerate(CAPS)]
SEG = np.r_[0, np.cumsum(np.hypot(*np.diff(RIVER, axis=0).T))]
state = {}
def frame(T):
    img = frame_old(inv(T)); a = 40.302
    if T > a + 0.25:                 # the closing line gets its own picture: the price, and the coin
        f = img.astype(np.float32); put(f, text("3\u00a2 AN ACRE", 150, YEL), W / 2, 330, wipe=ramp(T, a + 0.3, a + 0.7)); prop(f, "cent", W / 2, 590, 300, T, a + 0.62, 99); img = np.clip(f, 0, 255).astype(np.uint8)
    return img
def frame_old(t):
    v = View(t); img = v.base().astype(np.float32); us = v.lon < -38; back = 1 - ramp(t, 41.2, 42.2)
    if us:
        me, ml = mask_of(v, EAST), cv2.bitwise_and(mask_of(v, LOUI), mask_of(v, NATION)); wd = v.westdist()
        ctx = ramp(t, 3.2, 3.8) * back
        sp = mask_of(v, SPAIN); ycut = int(np.clip(CY + (v.lat - 42.0) * v.k, 0, H)); west = ((wd > 0).astype(np.uint8) * 255); west[:ycut] = 0
        sp = cv2.bitwise_or(sp, cv2.bitwise_and(cv2.bitwise_and(mask_of(v, NATION), west), cv2.bitwise_not(ml)))
        fill(img, sp, ORNG, ctx * 0.85, 0.5); fill(img, mask_of(v, BRIT), REDM, ctx * 0.85, 0.5)
        cs, _ = cv2.findContours(ml, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        if t < 6.7 and cs:                       # hook: the outline draws itself and the land flashes
            c = max(cs, key=len); n = int(len(c) * ease(ramp(t, 0.25, 0.95)))
            if n > 2:
                ov = np.zeros((H, W), np.uint8); cv2.polylines(ov, [c[:n]], False, 255, 3, cv2.LINE_AA); o = (ov.astype(np.float32) / 255 * (0.95 - 0.55 * ramp(t, 2.8, 3.4)))[..., None]; img[:] = img * (1 - o) + 255 * o
            fill(img, ml, TEAL, math.sin(math.pi * ramp(t, 1.0, 2.6)) * 0.9, 0)
        if t >= 6.7:
            gb = ease(ramp(t, 6.7, 9.6)) * 27; mb = cv2.bitwise_and(ml, (wd < gb).astype(np.uint8) * 255)
            gt = ramp(t, 33.1, 35.2) ** 0.8 * 27 if t >= 33 else 0; mt = cv2.bitwise_and(ml, (wd < gt).astype(np.uint8) * 255)
            if gt < 27: fill(img, mb, BLUE, 1.0, 0.7)
            hot = max(0.0, 1 - abs(t - 30.55) / 0.45)                       # "All of it": the whole territory lights up
            if hot > 0: img += (ml.astype(np.float32) / 255 * hot * 60)[..., None]
            if t >= 33:
                fill(img, mt, TEAL, back, 0); state["frac"] = float(mt.sum()) / max(1.0, float(ml.sum()))
                if 0 < gt < 27:
                    e = cv2.bitwise_and(ml, ((wd > gt - 0.3) & (wd < gt)).astype(np.uint8) * 255); o = (e.astype(np.float32) / 255 * 0.55)[..., None]; img[:] = img * (1 - o) + 255 * o
        fill(img, me, TEAL, 1.0, 0.7)
        u = ramp(t, 4.9, 6.2); ra = 1 - ramp(t, 37.0, 37.25)          # river: a thin line that tapers to the north
        if u > 0 and ra > 0:
            d = ease(u) * SEG[-1]; i = min(int(np.searchsorted(SEG, d, "right") - 1), len(RIVER) - 2); head = RIVER[i] + (RIVER[i + 1] - RIVER[i]) * (d - SEG[i]) / (SEG[i + 1] - SEG[i])
            pts = np.round(v.xy(np.vstack([RIVER[:i + 1], head])) * 8).astype(np.int32); ov = np.zeros((H, W), np.uint8)
            for j in range(len(pts) - 1): cv2.line(ov, tuple(pts[j]), tuple(pts[j + 1]), 255, 2 if j < 3 else 3 if j < 7 else 4, cv2.LINE_AA, 3)
            o = (ov.astype(np.float32) / 255 * ra * (0.95 if u < 1 else 0.8))[..., None]; img[:] = img * (1 - o) + np.array((255, 225, 150), np.float32) * o
            if u < 1:
                hx, hy = v.xy(head)[0]; hm = np.zeros((H, W), np.uint8); cv2.circle(hm, (int(hx), int(hy)), 8, 255, -1, cv2.LINE_AA); glowline(img, hm, (255, 230, 160), 1.0, 0.8)
        if t >= 37.18:                         # the country becomes one
            fl = max(0.0, 1 - abs(t - 37.3) / 0.5); mu = cv2.bitwise_or(me, ml); c2, _ = cv2.findContours(mu, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); ov = np.zeros((H, W), np.uint8); cv2.drawContours(ov, c2, -1, 255, 4, cv2.LINE_AA)
            glowline(img, ov, (255, 255, 235), 0.9, (0.45 + 0.55 * fl) * back); img += fl * 24
        if t >= 38.4:                          # fifteen states are carved out, one line at a time
            ov = np.zeros((H, W), np.float32)
            for i, nm in enumerate(S15):
                a = ramp(t, 38.5 + i * 0.15, 38.62 + i * 0.15)
                if a <= 0: break
                m = cv2.bitwise_and(mask_of(v, ST[nm]), ml); c3, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o1 = np.zeros((H, W), np.uint8); cv2.drawContours(o1, c3, -1, 255, 2, cv2.LINE_AA)
                ov = np.maximum(ov, o1.astype(np.float32) / 255 * a); 
                if a < 1:              # each state drops in like a puzzle piece: a shadow that closes, a bright face that settles
                    off = int(16 * (1 - a)); sh = cv2.GaussianBlur(np.roll(np.roll(m, off, 0), off, 1), (0, 0), 6).astype(np.float32) / 255 * 0.45 * (1 - a); img *= (1 - sh[..., None]); img += (m.astype(np.float32) / 255 * (1 - a) * 85)[..., None]
            o = (ov * 0.9 * back)[..., None]; img[:] = img * (1 - o) + 255 * o
        if 21.4 < t < 25.2: fill(img, mask_of(v, HAITI), (50, 50, 215), ramp(t, 22.5, 22.9) * (0.75 + 0.25 * math.sin(t * 9)), 0.9)
        pin(img, v, -90.07, 29.95, t, 13.55, 15.5); pin(img, v, -90.07, 29.95, t, 29.3, 30.3)
    else:
        fill(img, mask_of(v, FRANCE), BLUE, ramp(t, 16.4, 16.9), 0.7)
        if t > 24: fill(img, mask_of(v, UK), (50, 50, 215), ramp(t, 24.9, 25.3) * (0.75 + 0.25 * math.sin(t * 9)), 0.9)
        pin(img, v, 2.35, 48.86, t, 16.85, 21.6); pin(img, v, 2.35, 48.86, t, 25.5, 28.2)
    img *= VIG
    L = lambda *a, **k: mlabel(img, v, *a, **k)
    if us:
        mprop(img, v, "ship", -87.2 - 1.2 * ramp(t, 13.9, 15.6), 27.3, 210, 12, t, 13.9, 15.6)
    else:
        mprop(img, v, "hat", 2.35, 51.4, 250, 24, t, 19.7, 21.5, rot=-8); mprop(img, v, "ship", -6.2, 49.0, 170, 24, t, 25.6, 27.9, flip=True); mprop(img, v, "coins", 8.3, 48.3, 170, 23, t, 26.4, 27.9)
    if us:
        L("UNITED STATES", -82.6, 36.3, 44, 56, t, -1, 36.9, track=2); L("UNITED STATES", -82.6, 36.3, 44, 56, t, 41.6, 99, track=2)
        L("SPAIN", -111, 33.5, 44, 52, t, 3.5, 11.8, track=6); L("BRITAIN", -100, 53.5, 44, 52, t, 6.7, 11.8, track=6)
        L("Mississippi River", -88.6, 33.5, 22, 37, t, 5.4, 7.6, col=(255, 235, 190), rot=-76, font=MD)
        L("LOUISIANA", -100.5, 42.6, 62, 42, t, 9.9, 11.7, track=10); L("FRANCE", -100.5, 42.6, 84, 42, t, 10.25, 11.7, col=YEL, dy=120)
        L("New Orleans", -90.07, 29.95, 34, 14, t, 13.65, 15.5, col=YEL, dy=-75)
        L("HAITI", -72.6, 20.6, 48, 14, t, 22.7, 24.8, col=YEL); L("army lost", -72.6, 17.3, 36, 14, t, 23.1, 24.8, font=SB)
        if 29.3 < t < 30.5:                  # "Not the port": the words are struck out
            x, y = v.xy([(-90.07, 29.95)])[0]; r = text("the port", 60); put(img, r, x + 40, y + 78, alpha=1 - ramp(t, 30.2, 30.5), wipe=ramp(t, 29.3, 29.5)); k = ease(ramp(t, 29.62, 29.85))
            if k > 0:
                ov = np.zeros((H, W), np.uint8); cv2.line(ov, (int(x + 40 - 135), int(y + 80)), (int(x + 40 - 135 + 270 * k), int(y + 76)), 255, 9, cv2.LINE_AA); o = (ov.astype(np.float32) / 255 * (1 - ramp(t, 30.2, 30.5)))[..., None]; img[:] = img * (1 - o) + np.array((60, 60, 240), np.float32) * o
        L("ALL OF IT", -100.2, 41.5, 96, 47, t, 30.38, 31.7, col=YEL, wipe_d=0.2)
        L("UNITED STATES", -94.5, 38.2, 62, 46, t, 37.75, 41.1, track=4, wipe_d=0.02)
    else:
        L("PARIS", 2.35, 48.86, 46, 24, t, 16.95, 21.5, dy=-85); L("FRANCE", 2.6, 45.9, 40, 24, t, 17.2, 21.5, track=8, col=(255, 235, 215))
        L("BRITAIN", -1.8, 53.2, 46, 24, t, 25.3, 27.9, col=YEL); L("war coming", -1.8, 53.2, 34, 24, t, 25.6, 27.9, dy=100, font=SB)
        L("PARIS", 2.35, 48.86, 40, 24, t, 25.6, 28.1, dy=-80); L("FRANCE", 2.6, 45.9, 40, 24, t, 25.7, 28.1, track=8, col=(255, 235, 215))
    bump = lambda a, b: math.sin(math.pi * ramp(t, a, b))
    p = 0.9 * bump(15.0, 16.9) + 0.9 * bump(21.0, 23.0) + 0.7 * bump(24.4, 25.4) + 0.9 * bump(27.5, 29.4) + 0.55 * ease(ramp(t, 37.2, 38.3)) * (1 - ease(ramp(t, 40.9, 42.3)))
    if p > 0.01:                      # the camera pitches forward: the far edge of the map narrows, the near edge spreads
        q = 0.15 * p * W; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, H], [0, H]]), np.float32([[q * 0.25, -0.03 * p * H], [W - q * 0.25, -0.03 * p * H], [W + q, H + 0.05 * p * H], [-q, H + 0.05 * p * H]]))
        img = cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # big screen words: one idea at a time, yellow only for the number that matters
    if 0.05 < t < 1.5: put(img, text("AMERICA DOUBLED", 90), W / 2, 330, alpha=1 - ramp(t, 1.3, 1.5), wipe=ramp(t, 0.05, 0.4))
    if 1.45 < t < 3.1: put(img, text("3\u00a2 AN ACRE", 150, YEL), W / 2, 330, alpha=1 - ramp(t, 2.8, 3.1), wipe=ramp(t, 1.5, 1.95))
    prop(img, "cent", W / 2, 590, 300, t, 1.6, 3.05); prop(img, "coins", W / 2, 610, 250, t, 17.6, 19.4); prop(img, "chest", 400, 1140, 260, t, 31.75, 35.4)
    if 3.2 < t < 6.6: put(img, text("1803", 120), W / 2, 300, alpha=1 - ramp(t, 6.3, 6.6), wipe=ramp(t, 3.25, 3.55))
    if 17.3 < t < 19.5: put(img, text("$10 MILLION", 120, YEL), W / 2, 310, alpha=1 - ramp(t, 19.2, 19.5), wipe=ramp(t, 17.35, 17.75)); 
    if 17.9 < t < 19.5: put(img, text("for one port", 50, font=MD), W / 2, 415, alpha=min(ramp(t, 17.9, 18.1), 1 - ramp(t, 19.2, 19.5)) * 0.9)
    if 31.6 < t < 37.0:
        fo = 1 - ramp(t, 35.3, 35.55); put(img, text("$15 MILLION", 132, YEL), W / 2, 300, alpha=fo, wipe=ramp(t, 31.65, 32.1))
        if t > 33.0: put(img, text(f"{int(round(828000 * state.get('frac', 0) / 1000) * 1000):,}", 96), W / 2 - 95, 425, alpha=fo * ramp(t, 33.0, 33.2)); put(img, text("sq mi", 60, font=MD), W / 2 + 215, 435, alpha=fo * ramp(t, 33.0, 33.2) * 0.9)
    if 37.18 < t < 38.45: put(img, text("DOUBLED", 160, YEL), W / 2, 320, alpha=1 - ramp(t, 38.2, 38.45), wipe=ramp(t, 37.2, 37.4))
    if 38.5 < t < 41.2:
        n = int(np.clip((t - 38.5) / 0.15 + 1, 1, 15)); fo = 1 - ramp(t, 40.9, 41.2); rn, rs = text(str(n), 170, YEL), text("STATES", 100); wn, ws = rn.shape[1] - 60, rs.shape[1] - 60; x0 = W / 2 - (wn + 24 + ws) / 2; put(img, rn, x0 + wn / 2, 310, alpha=fo); put(img, rs, x0 + wn + 24 + ws / 2, 328, alpha=fo)
    if 35.5 < t < 37.16:
        cu = cutaway(t, 35.5, 37.16); k = ramp(t, 35.5, 35.68); img[:] = img * (1 - k) + cu * VIG * k
    for a, b, c in CAPS:               # subtitles: one short line, the spoken word lights up
        if a <= t < b:
            ws = c.split(); tot = sum(len(w_) for w_ in ws); pos = 0; cur = len(ws) - 1
            for j, w_ in enumerate(ws):
                pos += len(w_)
                if t < a + (b - a) * pos / tot: cur = j; break
            rs = [text(w_, 58, YEL if j == cur else WHITE, SB) for j, w_ in enumerate(ws)]; wd_ = [r.shape[1] - 60 for r in rs]; x = W / 2 - (sum(wd_) + 17 * (len(ws) - 1)) / 2
            for j, r in enumerate(rs):
                put(img, r, x + wd_[j] / 2, 1368, alpha=0.97, scale=(0.92 + 0.08 * pop(t, a, 0.1)) * (1.06 if j == cur else 1.0)); x += wd_[j] + 17
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        ts = [0.6, 1.2, 2.2, 3.6, 5.9, 8.6, 10.6, 12.6, 14.2, 15.7, 17.3, 18.6, 20.4, 22.6, 23.6, 25.6, 27.0, 28.5, 29.8, 30.6, 32.3, 34.2, 35.3, 36.4, 37.35, 37.9, 39.4, 40.7, 41.6, 42.37]
        S = np.zeros((3 * 512, 10 * 288, 3), np.uint8)
        for i, x in enumerate(ts): S[(i // 10) * 512:(i // 10) * 512 + 512, (i % 10) * 288:(i % 10) * 288 + 288] = cv2.resize(frame_old(x), (288, 512), interpolation=cv2.INTER_AREA)
        cv2.imwrite("sheet9.jpg", S, [cv2.IMWRITE_JPEG_QUALITY, 86])
    else:
        f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        if inv(f0 / FPS) > 33: [frame_old(x) for x in (33.05, 35.3)]
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(f0, f1): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok")
