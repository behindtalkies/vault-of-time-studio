"""Render the episode: moving stills + Kling clips + chapter cards/stamps, narration and music.

usage: python3 render.py <channel> <work_dir>
"""
import hashlib
import json
import math
import multiprocessing as mp
import os
import subprocess
import sys

import cv2
import numpy as np

W, H, FPS = 1920, 1080, 30
FADE = 10  # frames of dissolve into each new shot


def P(work, *a):
    return os.path.join(work, *a)


# ---------------------------------------------------------------- text via Pango
_PG = None


def pango():
    global _PG
    if _PG is None:
        import gi
        gi.require_version("Pango", "1.0")
        gi.require_version("PangoCairo", "1.0")
        from gi.repository import Pango, PangoCairo
        import cairo
        _PG = (Pango, PangoCairo, cairo)
    return _PG


def text_rgba(text, font, size, color=(1, 1, 1), max_w=1700, outline=0, align="left", spacing=0, markup=False):
    """Return an RGBA numpy image of shaped text (works for Devanagari)."""
    Pango, PangoCairo, cairo = pango()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10)
    ctx = cairo.Context(surf)
    lay = PangoCairo.create_layout(ctx)
    lay.set_font_description(Pango.FontDescription(f"{font} {size}"))
    lay.set_width(max_w * Pango.SCALE)
    lay.set_wrap(Pango.WrapMode.WORD)
    lay.set_alignment({"left": Pango.Alignment.LEFT, "center": Pango.Alignment.CENTER}[align])
    if spacing:
        lay.set_spacing(spacing * Pango.SCALE)
    (lay.set_markup if markup else lay.set_text)(text, -1)
    ink, logical = lay.get_pixel_extents()
    pad = outline + 8
    w = max(1, logical.width + 2 * pad)
    h = max(1, logical.height + 2 * pad)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)
    ctx.translate(pad - logical.x, pad - logical.y)
    lay2 = PangoCairo.create_layout(ctx)
    lay2.set_font_description(Pango.FontDescription(f"{font} {size}"))
    lay2.set_width(max_w * Pango.SCALE)
    lay2.set_wrap(Pango.WrapMode.WORD)
    lay2.set_alignment(lay.get_alignment())
    if spacing:
        lay2.set_spacing(spacing * Pango.SCALE)
    (lay2.set_markup if markup else lay2.set_text)(text, -1)
    if outline:
        PangoCairo.layout_path(ctx, lay2)
        ctx.set_source_rgba(0, 0, 0, 1)
        ctx.set_line_width(outline * 2)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
        ctx.move_to(0, 0)
    ctx.set_source_rgb(*color)
    PangoCairo.show_layout(ctx, lay2)
    surf.flush()
    a = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w].copy()
    # cairo is premultiplied BGRA
    return a


def overlay(frame, rgba, x, y, alpha=1.0):
    h, w = rgba.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(frame.shape[1], x + w), min(frame.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (src[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (src[:, :, :3].astype(np.float32) * alpha + roi * (1 - a)).astype(np.uint8)


# ---------------------------------------------------------------- shots
def cover(img, w, h):
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    img = cv2.resize(img, (math.ceil(iw * s), math.ceil(ih * s)), interpolation=cv2.INTER_LANCZOS4)
    y = (img.shape[0] - h) // 2
    x = (img.shape[1] - w) // 2
    return img[y:y + h, x:x + w]


def ken_burns(base, n, seed):
    """Yield n frames of a slow camera move over base (already cover-cropped to 1.12x)."""
    r = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    kind = r % 5
    bh, bw = base.shape[:2]
    for j in range(n):
        t = j / max(1, n - 1)
        t = t * t * (3 - 2 * t)  # ease
        if kind == 0:   # push in
            s, dx, dy = 1.0 + 0.08 * t, 0, 0
        elif kind == 1:  # pull out
            s, dx, dy = 1.08 - 0.08 * t, 0, 0
        elif kind == 2:  # pan right
            s, dx, dy = 1.04, (t - 0.5) * 0.08, 0
        elif kind == 3:  # pan left
            s, dx, dy = 1.04, (0.5 - t) * 0.08, 0
        else:           # rise
            s, dx, dy = 1.05, 0, (0.5 - t) * 0.06
        # map output to base: center crop of size (W/s', H/s') where base covers 1.12x
        scale = (W / bw) * 1.12 * s
        cx = bw / 2 + dx * bw
        cy = bh / 2 + dy * bh
        M = np.float32([[scale, 0, W / 2 - cx * scale], [0, scale, H / 2 - cy * scale]])
        yield cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def clip_frames(path, n):
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(cover(f, W, H))
    cap.release()
    if not frames:
        return None
    m = len(frames)
    out = []
    for j in range(n):
        if n <= m * 2:
            out.append(frames[min(m - 1, int(j * m / n))])
        else:  # play slowed 2x, then hold the last frame with a gentle push
            k = j // 2
            if k < m:
                out.append(frames[k])
            else:
                extra = (j - 2 * m) / max(1, n - 2 * m)
                s = 1 + 0.05 * extra
                M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]])
                out.append(cv2.warpAffine(frames[-1], M, (W, H)))
    return out


# ---------------------------------------------------------------- segment render
def fallback_image(work):
    d = P(work, "images")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".jpg"):
            im = cv2.imread(os.path.join(d, f))
            if im is not None:
                return im
    return np.full((H, W, 3), 40, np.uint8)


def render_segment(args):
    work, ch, items, out, lang = args
    font = "Noto Sans Devanagari Bold" if lang == "hi" else "Inter ExtraBold"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                             "-crf", "20", "-pix_fmt", "yuv420p", "-g", str(FPS * 2), out], stdin=subprocess.PIPE)
    prev = None
    vign = None
    last_img = None
    for it in items:
        n = it["frames"]
        img_path = P(work, "images", it["key"] + ".jpg")
        clip_path = P(work, "clips", it["key"] + ".mp4")
        frames = None
        fade_at = None
        mid = None
        if os.path.exists(clip_path):
            frames = clip_frames(clip_path, n)
            if frames is not None and len(frames) and (cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY) < 30).mean() > 0.8:
                print("very dark clip for", it["key"], "- using the still instead", flush=True)
                frames = None
        if frames is None:
            img = cv2.imread(img_path) if os.path.exists(img_path) else None
            if img is None:
                # never show black: reuse the nearest earlier picture (a different crop is taken below)
                img = last_img if last_img is not None else fallback_image(work)
                print("missing image for", it["key"], "- reused a neighbour", flush=True)
            elif img.mean() < 40 or (cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) < 30).mean() > 0.8:
                # very dark shot: lift the shadows so it never reads as a black screen
                lut = np.array([min(255, int(255 * (i / 255) ** 0.6)) for i in range(256)], np.uint8)
                img = cv2.LUT(img, lut)
                if (cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) < 30).mean() > 0.7:
                    # still mostly black (e.g. a glowing object on a black background): show a neighbour instead
                    print("too dark even after lifting:", it["key"], "- reused a neighbour", flush=True)
                    img = last_img if last_img is not None else fallback_image(work)
            last_img = img
            base = cover(img, int(W * 1.12), int(H * 1.12))
            if n > FPS * 9:  # long line: wide shot, then a closer crop of a different part
                n1 = n // 2
                r = int(hashlib.md5(it["key"].encode()).hexdigest(), 16)
                ih, iw = img.shape[:2]
                cw, chh = int(iw * 0.62), int(ih * 0.62)
                cx = [0, (iw - cw) // 2, iw - cw][r % 3]
                cy = [0, (ih - chh) // 2, ih - chh][(r // 3) % 3]
                close = cover(img[cy:cy + chh, cx:cx + cw], int(W * 1.12), int(H * 1.12))
                frames = list(ken_burns(base, n1, it["key"])) + list(ken_burns(close, n - n1, it["key"] + "c"))
                fade_at = n1
            else:
                frames = ken_burns(base, n, it["key"])
                fade_at = None
        if vign is None:
            yy, xx = np.mgrid[0:H, 0:W]
            d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
            vign = np.clip(1.05 - 0.28 * d ** 2, 0.7, 1.0).astype(np.float32)[:, :, None]
        card = stamp = None
        if it.get("card"):
            card = text_rgba(it["card"], font, 54, outline=3, max_w=1500, align="center", spacing=6)
        if it.get("stamp"):
            stamp = text_rgba(it["stamp"], font, 26, outline=2, max_w=900)
        for j, f in enumerate(frames):
            f = (f.astype(np.float32) * vign).astype(np.uint8)
            if card is not None and j < FPS * 4:
                a = min(1, j / 12, (FPS * 4 - j) / 12)
                dark = (f.astype(np.float32) * (1 - 0.45 * a)).astype(np.uint8)
                f = dark
                overlay(f, card, (W - card.shape[1]) // 2, (H - card.shape[0]) // 2, a)
            if stamp is not None and 6 < j < FPS * 4:
                a = min(1, (j - 6) / 10, (FPS * 4 - j) / 10)
                overlay(f, stamp, 70, H - 70 - stamp.shape[0], a)
            if prev is not None and j < FADE:
                a = (j + 1) / (FADE + 1)
                f = cv2.addWeighted(f, a, prev, 1 - a, 0)
            if fade_at and fade_at <= j < fade_at + FADE:
                a = (j - fade_at + 1) / (FADE + 1)
                f = cv2.addWeighted(f, a, mid, 1 - a, 0)
            if fade_at and j == fade_at - 1:
                mid = f
            proc.stdin.write(f.tobytes())
            last = f
        prev = last
    proc.stdin.close()
    proc.wait()
    return out


def main():
    ch, work = sys.argv[1], os.path.abspath(sys.argv[2])
    lang = "hi" if ch == "dimeline" else "en"
    plan = json.load(open(P(work, "plan.json")))
    timing = json.load(open(P(work, "timing.json")))
    tmap = {(t["s"], t["b"]): t for t in timing["beats"]}
    items = []
    for si, sec in enumerate(plan["sections"]):
        for bi, b in enumerate(sec["beats"]):
            t = tmap[(si, bi)]
            items.append({"key": f"{si:02d}_{bi:03d}", "start": t["start"], "end": t["end"],
                          "card": sec["title"] if (bi == 0 and si > 0) else "", "stamp": b.get("stamp", "")})
    items[0]["start"] = 0.0
    # frame counts that add up exactly to the narration length
    total = int(round(timing["duration"] * FPS)) + FPS  # one second of tail
    acc = 0
    for k, it in enumerate(items):
        end = total if k == len(items) - 1 else int(round(items[k + 1]["start"] * FPS))
        it["frames"] = max(1, end - acc)
        acc += it["frames"]
    jobs = max(1, min(os.cpu_count() or 2, 4))
    per = math.ceil(len(items) / jobs)
    segs = []
    for j in range(jobs):
        part = items[j * per:(j + 1) * per]
        if part:
            segs.append((work, ch, part, P(work, f"seg{j}.mp4"), lang))
    with mp.Pool(len(segs)) as pool:
        outs = pool.map(render_segment, segs)
    with open(P(work, "segs.txt"), "w") as f:
        for o in outs:
            f.write(f"file '{o}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", P(work, "segs.txt"),
                    "-c", "copy", P(work, "video_only.mp4")], check=True)
    # audio: narration + music bed (looped, quiet, faded)
    narr = P(work, "narration.mp3")
    music = P(work, "music.mp3")
    dur = total / FPS
    if os.path.exists(music):
        # the bed is already levelled to -18 LUFS; -19 dB puts it about 20 dB under the voice (-16 LUFS):
        # clearly present on a phone speaker or TV, never fighting the narration. It opens a little louder for the
        # first seconds, before the voice settles in, then sits back.
        fc = (f"[1:a]aloop=loop=-1:size=2000000000,atrim=0:{dur},"
              f"volume='if(lt(t,6),0.22,if(lt(t,9),0.22-(t-6)*0.036,0.112))':eval=frame,afade=t=in:d=2,"
              f"afade=t=out:st={dur - 5}:d=5[m];[0:a]apad=whole_dur={dur}[n];[n][m]amix=inputs=2:normalize=0,"
              f"alimiter=limit=0.89[a]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", narr, "-i", music, "-i", P(work, "video_only.mp4"),
               "-filter_complex", fc, "-map", "2:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
               "-shortest", P(work, "video.mp4")]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", P(work, "video_only.mp4"), "-i", narr, "-map", "0:v",
               "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", P(work, "video.mp4")]
    subprocess.run(cmd, check=True)
    # captions
    def ts(x):
        h, r = divmod(x, 3600)
        m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    with open(P(work, "captions.srt"), "w") as f:
        n = 1
        for si, sec in enumerate(plan["sections"]):
            for bi, b in enumerate(sec["beats"]):
                t = tmap[(si, bi)]
                words = b["text"].split()
                halves = [words] if len(words) <= 12 else [words[:len(words) // 2], words[len(words) // 2:]]
                span = (t["end"] - t["start"]) / len(halves)
                for k, hw in enumerate(halves):
                    a = t["start"] + k * span
                    f.write(f"{n}\n{ts(a)} --> {ts(a + span - 0.05)}\n{' '.join(hw)}\n\n")
                    n += 1
    print("rendered", P(work, "video.mp4"))


if __name__ == "__main__":
    main()
