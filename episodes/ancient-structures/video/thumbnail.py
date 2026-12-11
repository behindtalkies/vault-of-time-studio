"""Thumbnail: moonlit wall of tightly fitted irregular blocks, a tiny figure for scale."""
import sys, os, math, random, cairo, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'render'))
import prims as P
W, H, K = 1280, 720, 2
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * K, H * K); c = cairo.Context(surf); c.scale(K, K)
P.lgrad(c, 0, 0, 0, H, [(0, (6, 20, 30)), (0.6, (20, 62, 72)), (1, (30, 84, 90))]); c.rectangle(0, 0, W, H); c.fill()
r = random.Random(3)
for i in range(170):
    P.col(c, (210, 230, 230), r.uniform(0.3, 0.9)); c.arc(r.uniform(0, W), r.uniform(0, 330), r.uniform(0.5, 1.6), 0, 6.2832); c.fill()
P.halo(c, 1050, 130, 330, (170, 220, 220), 0.3); P.halo(c, 1050, 130, 120, (200, 235, 232), 0.45)
c.save(); c.arc(1050, 130, 58, 0, 6.2832); c.clip(); P.col(c, (226, 236, 230)); c.paint()
for dx, dy, rr in [(-18, -10, 14), (16, 18, 18), (6, -26, 9), (-24, 22, 10)]:
    P.col(c, (176, 196, 196), 0.6); c.arc(1050 + dx, 130 + dy, rr, 0, 6.2832); c.fill()
c.restore()
# far ridge
c.move_to(0, 400)
for x in range(0, W + 20, 20):
    c.line_to(x, 380 + 30 * math.sin(x / 170.0) + 16 * math.sin(x / 60.0 + 1))
c.line_to(W, H); c.line_to(0, H); P.col(c, (12, 40, 48)); c.fill()
# the wall, rising to the right
c.save(); P.poly(c, [(-20, 470), (420, 330), (860, 250), (1300, 215), (1300, 660), (-20, 660)]); c.clip()
P.polywall(c, -40, 180, 1360, 500, 92, (112, 128, 130), 21, grow=0.9, gap=1.8, lit=0.42)
P.lgrad(c, 0, 0, W, 0, [(0, (4, 16, 22), 0.55), (0.45, (4, 16, 22), 0.0), (1, (160, 220, 215), 0.10)]); c.rectangle(0, 0, W, H); c.fill()
P.lgrad(c, 0, 420, 0, 660, [(0, (0, 0, 0), 0), (1, (2, 10, 14), 0.55)]); c.rectangle(0, 420, W, 240); c.fill()
c.restore()
# ground + tiny figure for scale
P.lgrad(c, 0, 650, 0, H, [(0, (10, 30, 34)), (1, (3, 10, 12))]); c.rectangle(0, 650, W, 80); c.fill()
P.halo(c, 978, 668, 60, (170, 220, 215), 0.14)
P.figure(c, 978, 672, 44, (3, 8, 10))
# title
def title(s, x, y, size, rgb):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    for dx, dy, a in [(0, 6, 0.55), (0, 2, 0.5)]:
        P.col(c, (0, 8, 12), a); c.move_to(x + dx, y + dy); c.show_text(s)
    P.col(c, rgb); c.move_to(x, y); c.show_text(s)
P.lgrad(c, 0, 0, 760, 0, [(0, (2, 12, 18), 0.78), (1, (2, 12, 18), 0)]); c.rectangle(0, 0, 760, 330); c.fill()
title('STILL', 54, 150, 132, (232, 242, 238)); title('UNEXPLAINED', 54, 276, 112, (150, 226, 216))
c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(30); P.col(c, (196, 214, 212)); c.move_to(58, 322); c.show_text('ANCIENT STRUCTURES  ·  SLEEP DOCUMENTARY')
surf.flush()
a = np.ndarray((H * K, W * K, 4), np.uint8, surf.get_data())[..., :3]
cv2.imwrite(sys.argv[1], cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 93])
