"""Contact sheets: every scene with its number, timestamp and the sentence it illustrates."""
import sys, os, textwrap, cairo, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video as V, prims as P
folder, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
TL = V.Timeline(folder)
COLS, ROWS, TW, TH, CAP = 4, 4, 480, 270, 96
os.makedirs(out, exist_ok=True)
for page in range((len(TL.sc) + COLS * ROWS - 1) // (COLS * ROWS)):
    W, H = COLS * (TW + 16) + 16, ROWS * (TH + CAP + 12) + 60
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    P.col(c, (12, 15, 20)); c.paint()
    P.text(c, '%s — scene contact sheet %d' % (os.path.basename(os.path.normpath(folder)).replace('-', ' ').title(), page + 1), 16, 36, 22, (200, 200, 190), 1)
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    for k, d in enumerate(TL.sc[page * COLS * ROWS:(page + 1) * COLS * ROWS]):
        x = 16 + (k % COLS) * (TW + 16); y = 56 + (k // COLS) * (TH + CAP + 12)
        im = cv2.resize(cv2.imread(os.path.join(src, 's%03d.jpg' % d['i'])), (TW, TH), interpolation=cv2.INTER_AREA)
        surf.flush(); arr[y:y + TH, x:x + TW, :3] = im; arr[y:y + TH, x:x + TW, 3] = 255; surf.mark_dirty()
        P.text(c, '#%d  ·  %s  ·  ch %d  ·  %ds  ·  %s' % (d['i'] + 1, V.tc(d['st']), d['ch'], round(d['dur']), d['cam']), x, y + TH + 20, 15, (210, 180, 130), 1)
        for j, ln in enumerate(textwrap.wrap(d['sentence'], 66)[:3]):
            P.text(c, ln, x, y + TH + 42 + j * 18, 14, (190, 192, 186), 1)
    surf.write_to_png(os.path.join(out, 'contact_%d.png' % (page + 1)))
print('pages', page + 1)
