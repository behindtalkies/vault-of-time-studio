"""Thumbnail: a frozen Ice Age plain at dusk, a huge mammoth, a tiny human figure, a faint streak in the sky.
   python3 episodes/younger-dryas/video/thumbnail.py out.jpg      (needs engine/fonts/Inter-ExtraBold.otf installed)"""
import sys, os, math, random, cairo, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'engine'))
import prims as P
W, H, K = 1280, 720, 2
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * K, H * K); c = cairo.Context(surf); c.scale(K, K)
c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
# sky: deep night blue falling to a band of cold light on the horizon
P.lgrad(c, 0, 0, 0, 470, [(0, (3, 8, 24)), (0.55, (10, 34, 70)), (0.86, (40, 110, 150)), (1, (150, 214, 226))]); c.rectangle(0, 0, W, 480); c.fill()
r = random.Random(11)
for i in range(240):
    y = r.uniform(0, 330); P.col(c, (220, 235, 245), r.uniform(0.25, 0.9) * (1 - y / 420)); c.new_path(); c.arc(r.uniform(0, W), y, r.uniform(0.4, 1.5), 0, 6.2832); c.fill()
P.halo(c, 900, 470, 520, (150, 220, 235), 0.35)
# the one warm thing in the picture: a faint streak, with a question mark
P.streak(c, 820, 40, 1150, 150, (255, 176, 96), w=5.5, a=0.95)
c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(64); P.col(c, (255, 190, 120), 0.92); c.move_to(1176, 150); c.show_text('?')
# far ice sheet and frozen plain
c.new_path(); c.move_to(0, 470)
for x in range(0, W + 16, 16):
    c.line_to(x, 418 + 16 * math.sin(x / 190.0) + 8 * math.sin(x / 47.0 + 1) - (26 if 300 < x < 700 else 0) * abs(math.sin(x / 63.0)))
c.line_to(W, 480); c.close_path(); P.lgrad(c, 0, 380, 0, 480, [(0, (190, 226, 236)), (1, (60, 120, 150))]); c.fill()
P.lgrad(c, 0, 470, 0, H, [(0, (120, 190, 212)), (0.35, (40, 96, 130)), (1, (6, 22, 40))]); c.rectangle(0, 470, W, H - 470); c.fill()
for i in range(90):                                                  # wind-packed snow and cracks in the ice
    y = 480 + (i / 90.0) ** 1.5 * 240; x = r.uniform(-50, W); w = r.uniform(60, 260) * (0.4 + (y - 470) / 250)
    P.fillp(c, [(x, y), (x + w, y - 3), (x + w * 0.9, y + 4 + (y - 470) / 40)], (210, 240, 248), 0.10 + 0.12 * r.random())
for i in range(9):
    x = r.uniform(0, W); P.line(c, [(x, 500), (x + r.uniform(-120, 120), 600), (x + r.uniform(-260, 260), 720)], (4, 20, 36), 1.6, 0.4)
# tiny human figure with a spear, far out on the plain
P.halo(c, 196, 520, 70, (190, 236, 246), 0.25)
P.figure(c, 196, 538, 36, (2, 8, 16)); P.line(c, [(204, 534), (210, 494)], (2, 8, 16), 1.6)
# the mammoth, close and huge, rim-lit from the horizon
def mammoth(x, base, h, rgb, tusk, rim=None):
    c.save(); c.translate(x, base); c.scale(h / 100.0, h / 100.0); c.new_path()
    def body():
        c.move_to(-70, -56); c.curve_to(-62, -70, -44, -76, -22, -79); c.curve_to(-10, -82, -2, -96, 10, -97); c.curve_to(18, -97, 20, -90, 25, -92)
        c.curve_to(28, -108, 46, -112, 54, -98); c.curve_to(60, -88, 60, -76, 61, -62); c.curve_to(63, -44, 64, -26, 58, -12); c.curve_to(56, -6, 60, -2, 66, -6)
        c.curve_to(66, 4, 52, 6, 49, -6); c.curve_to(52, -24, 50, -44, 45, -56); c.curve_to(42, -52, 38, -48, 35, -42); c.curve_to(36, -28, 35, -12, 36, 0); c.line_to(15, 0)
        c.curve_to(16, -10, 15, -26, 13, -38)
        for i in range(12):                                             # shaggy belly
            x0 = 13 - i * 3.6; c.line_to(x0 - 1.2, -29 - (i * 5) % 7); c.line_to(x0 - 3.6, -38)
        c.curve_to(-31, -26, -31, -10, -30, 0); c.line_to(-52, 0); c.curve_to(-52, -12, -56, -24, -62, -34); c.curve_to(-70, -40, -74, -48, -70, -56); c.close_path()
    def far_legs():
        for (x0, x1) in ((-44, -26), (22, 40)):
            c.move_to(x0, -44); c.curve_to(x0 + 1, -24, x0 + 2, -8, x0 + 3, 0); c.line_to(x1 + 2, 0); c.curve_to(x1 + 1, -10, x1, -26, x1 - 1, -44); c.close_path()
    if rim:
        c.save(); c.translate(-1.3, -1.1); body(); P.col(c, rim); c.fill(); c.restore()
    far_legs(); P.col(c, P.mix(rgb, (30, 70, 100), 0.35)); c.fill()
    body(); P.col(c, rgb); c.fill()
    c.set_line_width(1.1); P.col(c, rgb)
    for i in range(16):                                                 # coat hanging from flank and shoulder
        x0 = -60 + i * 6.2; y0 = -40 - 6 * math.sin(i * 0.9); c.move_to(x0, y0); c.line_to(x0 - 1.5, y0 + 9 + (i * 3) % 5); c.stroke()
    c.move_to(-70, -55); c.curve_to(-78, -50, -77, -36, -74, -28); c.set_line_width(1.6); c.stroke()
    if rim:
        P.col(c, rim, 0.7); c.set_line_width(0.9); c.arc(33, -82, 9, 1.9, 4.4); c.stroke()
    P.col(c, tusk); c.set_line_width(5.2); c.move_to(47, -60); c.curve_to(52, -30, 70, -12, 86, -24); c.stroke()
    c.set_line_width(4.0); c.move_to(86, -24); c.curve_to(96, -32, 96, -50, 86, -56); c.stroke()
    c.set_line_width(2.6); c.move_to(86, -56); c.curve_to(82, -58, 79, -56, 78, -53); c.stroke()
    c.restore()
mammoth(884, 682, 372, (3, 9, 18), (228, 238, 234), rim=(150, 214, 232))
P.lgrad(c, 0, 676, 0, 720, [(0, (2, 10, 20), 0), (1, (2, 10, 20), 0.85)]); c.rectangle(0, 676, W, 44); c.fill()
for i in range(160):                                                 # blowing snow
    x, y = r.uniform(0, W), r.uniform(120, H); l = r.uniform(6, 22)
    P.line(c, [(x, y), (x + l, y + l * 0.25)], (230, 244, 250), r.uniform(0.8, 2.2), r.uniform(0.15, 0.6))
# words
P.lgrad(c, 0, 0, 700, 0, [(0, (2, 8, 20), 0.72), (0.7, (2, 8, 20), 0.35), (1, (2, 8, 20), 0)]); c.rectangle(0, 0, 700, H); c.fill()
def word(s, x, y, size, rgb):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    for dx, dy, a in [(0, 9, 0.6), (0, 3, 0.6)]:
        P.col(c, (0, 6, 16), a); c.move_to(x + dx, y + dy); c.show_text(s)
    P.col(c, rgb); c.move_to(x, y); c.show_text(s)
word('THE', 44, 160, 118, (240, 248, 250)); word('WORLD', 44, 302, 158, (240, 248, 250)); word('FROZE', 44, 456, 170, (124, 218, 244))
surf.flush()
a = np.ndarray((H * K, W * K, 4), np.uint8, surf.get_data())[..., :3]
cv2.imwrite(sys.argv[1], cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 93])
