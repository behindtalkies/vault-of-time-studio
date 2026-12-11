"""Thumbnail: a long row of giant ruined monuments from different civilizations fading into the distance, one tiny human figure.
   python3 episodes/how-many-civilizations/video/thumbnail.py out.jpg      (needs engine/fonts/Inter-ExtraBold.otf installed)"""
import sys, os, math, random, cairo, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'engine'))
import prims as P
W, H, K = 1280, 720, 2
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * K, H * K); c = cairo.Context(surf); c.scale(K, K)
c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
HZ, VX = 480, 150                                                    # horizon and the point the row runs toward
# sky: cold blue-black falling to one band of amber light where the row disappears
P.lgrad(c, 0, 0, 0, HZ, [(0, (3, 7, 16)), (0.5, (9, 22, 42)), (0.8, (34, 54, 80)), (1, (170, 128, 92))]); c.rectangle(0, 0, W, HZ + 4); c.fill()
r = random.Random(7)
for i in range(260):
    y = r.uniform(0, 340); P.col(c, (215, 228, 240), r.uniform(0.2, 0.9) * (1 - y / 400)); c.new_path(); c.arc(r.uniform(0, W), y, r.uniform(0.4, 1.4), 0, 6.2832); c.fill()
P.halo(c, VX, HZ, 620, (255, 160, 80), 0.55); P.halo(c, VX, HZ, 220, (255, 200, 130), 0.8)
# ground, with the light running along it toward us
P.lgrad(c, 0, HZ, 0, H, [(0, (150, 112, 80)), (0.1, (50, 54, 62)), (1, (5, 8, 14))]); c.rectangle(0, HZ, W, H - HZ); c.fill()
P.fillp(c, [(VX - 10, HZ), (VX + 10, HZ), (VX + 900, H), (VX + 200, H)], (255, 190, 120), 0.10)
# the row: far to near, each one larger, darker and sharper
ROW = ['zig', 'cols', 'pyr', 'moai', 'step', 'zig', 'cols', 'pyr', 'step', 'head']
N = len(ROW); Q = 0.75
hs = [480 * Q ** (N - 1 - i) for i in range(N)]
wid = {'zig': 1.35, 'pyr': 1.5, 'step': 0.95, 'moai': 0.5, 'head': 0.86, 'cols': 0.9}
xs = [0] * N; xs[N - 1] = 1085
for i in range(N - 2, -1, -1):
    xs[i] = xs[i + 1] - (hs[i + 1] * wid[ROW[i + 1]] + hs[i] * wid[ROW[i]]) * 0.5 * 0.6
for i in range(N):
    u = 1 - i / (N - 1.0); sc = hs[i] / 480.0; x = xs[i]; base = HZ + (716 - HZ) * sc; h = hs[i]
    haze = min(1.0, u * 1.2); rgb = P.mix((70, 82, 96), (160, 128, 100), haze * 0.8)
    k = ROW[i]
    if k == 'zig': P.ziggurat(c, x, base, h * 1.35, h * 0.9, rgb, tiers=3, seed=i, lit=0.4)
    elif k == 'pyr': P.pyramid(c, x, base, h * 1.5, h * 0.92, P.mix(rgb, (255, 214, 160), 0.35), P.mix(rgb, (0, 0, 0), 0.55), steps=9, off=0.2)
    elif k == 'step': P.ziggurat(c, x, base, h * 0.95, h * 1.02, rgb, tiers=8, taper=0.8, seed=i, lit=0.4)
    elif k == 'moai': P.moai(c, x, base, h * 0.9, rgb, seed=i)
    elif k == 'head': P.colossal_head(c, x, base + 10, h * 1.0, rgb, 3)
    else:
        for j in range(4):
            P.column(c, x - h * 0.36 + j * h * 0.24, base, h * 0.1, h * (0.95 if j in (0, 1) else (0.55 if j == 2 else 0.3)), rgb, i + j, cap=j < 2)
        P.block(c, x - h * 0.44, base - h * 1.07, h * 0.42, h * 0.1, rgb, 40 + i, j=0.03)
    if u > 0.02:                                                       # warm haze between the monuments
        P.lgrad(c, 0, HZ - 80, 0, base + 10, [(0, (160, 122, 92), 0.0), (1, (160, 122, 92), 0.13 * haze)]); c.rectangle(0, HZ - 200, W, base + 10 - HZ + 200); c.fill()
# rim light from the horizon on the nearest giant, and a dark foreground
P.lgrad(c, 0, 600, 0, H, [(0, (2, 4, 8), 0), (1, (2, 4, 8), 0.9)]); c.rectangle(0, 600, W, 120); c.fill()
# the one tiny human figure, lit from behind, with a long shadow toward us
P.halo(c, 430, 650, 100, (255, 200, 140), 0.25)
P.fillp(c, [(426, 676), (434, 676), (520, 720), (476, 720)], (0, 0, 0), 0.55)
P.figure(c, 430, 676, 44, (1, 3, 6))
for i in range(120):                                                   # dust in the light
    x, y = r.uniform(60, 900), r.uniform(400, 700); P.col(c, (255, 220, 170), r.uniform(0.05, 0.3)); c.new_path(); c.arc(x, y, r.uniform(0.6, 1.8), 0, 6.2832); c.fill()
# words
P.lgrad(c, 0, 0, 0, 330, [(0, (2, 5, 12), 0.6), (1, (2, 5, 12), 0)]); c.rectangle(0, 0, W, 330); c.fill()
def word(s, x, y, size, rgb):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    for dx, dy, a in [(0, 9, 0.6), (0, 3, 0.6)]:
        P.col(c, (0, 3, 10), a); c.move_to(x + dx, y + dy); c.show_text(s)
    P.col(c, rgb); c.move_to(x, y); c.show_text(s)
word('HOW MANY', 36, 140, 128, (240, 245, 250)); word('BEFORE US?', 36, 276, 128, (255, 176, 84))
surf.flush()
a = np.ndarray((H * K, W * K, 4), np.uint8, surf.get_data())[..., :3]
cv2.imwrite(sys.argv[1], cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 93])
