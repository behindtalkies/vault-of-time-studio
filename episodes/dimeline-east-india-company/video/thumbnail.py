import sys, math, cairo, numpy as np, cv2
sys.path.insert(0, 'engine'); import prims as P, engine as E
E.STYLE = 'bright'
class S_:  # tiny stand-in so scene helpers can draw straight onto one canvas
    pass
W, H = 1280, 720
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); c.scale(W / 1920, H / 1080)
# sky: stormy gold
P.lgrad(c, 0, 0, 0, 1080, [(0, (40, 20, 24)), (0.55, (150, 70, 40)), (1, (40, 24, 20))]); c.rectangle(0, 0, 1920, 1080); c.fill()
P.halo(c, 1350, 520, 700, (255, 170, 80), 0.55)
# sea
P.lgrad(c, 0, 640, 0, 1080, [(0, (90, 60, 50)), (1, (20, 14, 18))]); c.rectangle(0, 640, 1920, 440); c.fill()
for i in range(80):
    import random; r = random.Random(i); x = r.uniform(700, 1920); y = r.uniform(660, 1060); l = r.uniform(20, 70)
    P.line(c, [(x - l, y), (x + l, y)], (255, 190, 120), 2, 0.35)
# India map in red, upper left, glowing
cx, cy, k = 420, 470, 17
pr = lambda lo, la: (cx + (lo - 80) * k * 0.93, cy - (la - 22) * k)
for w_, a_ in ((40, 0.12), (22, 0.22), (10, 0.5)):
    P.blob(c, [pr(68, 24), pr(70.5, 29), pr(74, 34.5), pr(78, 35), pr(80, 30.5), pr(88, 27.5), pr(92, 27.5), pr(96, 28), pr(93, 23), pr(89, 21.6), pr(87, 20.5), pr(80.3, 15.5), pr(80, 9.5), pr(77.5, 8), pr(76, 10), pr(73, 17), pr(72.6, 21.2), pr(69.5, 22.5)], (255, 255, 255), a_, tension=0.4)
P.blob(c, [pr(68, 24), pr(70.5, 29), pr(74, 34.5), pr(78, 35), pr(80, 30.5), pr(88, 27.5), pr(92, 27.5), pr(96, 28), pr(93, 23), pr(89, 21.6), pr(87, 20.5), pr(80.3, 15.5), pr(80, 9.5), pr(77.5, 8), pr(76, 10), pr(73, 17), pr(72.6, 21.2), pr(69.5, 22.5)], P.RED, 1.0, tension=0.4)
# ship, big, right, loaded with treasure, silver spilling
P.ship(c, 1420, 830, 900, hull=(70, 36, 24), sail=(240, 222, 190))
P.chest(c, 1330, 790, 220, fill='gold', seed=1); P.chest(c, 1560, 790, 200, fill='silver', seed=2)
for i in range(40):
    r = random.Random(100 + i); P.coin(c, r.uniform(900, 1250), r.uniform(560, 900), r.uniform(10, 20), 'gold' if i % 3 else 'silver', tilt=r.uniform(0.3, 0.9))
# arrow India -> ship
P.flow(c, [pr(88, 21), (760, 650), (950, 720), (1080, 760)], P.GOLD, w=18, a=0.95, head=56)
# huge Hindi words
def big(s, x, y, size, rgb, box=None):
    w = P.htext(c, s, 0, 0, size, measure=True)[0]
    if box:
        P.rrect(c, x - 26, y - size * 1.02, w + 52, size * 1.3, 18); P.col(c, box); c.fill()
    P.htext(c, s, x, y, size, rgb, 1, shadow=0.7 if not box else 0)
big('एक कंपनी ने', 60, 830, 118, P.PAPER)
big('भारत लूटा', 60, 1010, 170, P.PAPER, box=P.RED)
P.htext(c, 'Dimeline', 1840, 80, 44, P.GOLD, align='r')
surf.flush(); a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()
cv2.imwrite('/home/claude/thumb/thumbnail.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 92])
