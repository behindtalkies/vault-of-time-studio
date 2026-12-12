"""Timeline + command line for a sleep-history episode.

  python3 video.py <episode folder> list
  python3 video.py <episode folder> still <scene> <frac> out.png
  python3 video.py <episode folder> sheet <outdir>
  python3 video.py <episode folder> range <f0> <f1> out.mp4
  python3 video.py <episode folder> chunk <k> <n> <outdir>
"""
import sys, os, glob, math, subprocess, importlib.util, time
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
import prims as P

REG = []
CAMS = ['in', 'right', 'out', 'left', 'in', 'up', 'out', 'right', 'in', 'left', 'out', 'down']


def scene(ch, anchor=None, cam=None, amt=0.125):
    def deco(f):
        REG.append(dict(ch=ch, anchor=anchor, fn=f, cam=cam, amt=amt))
        return f
    return deco


class Timeline:
    LEAD = 0.6

    def __init__(self, folder):
        self.folder = folder
        st = os.path.join(folder, 'style.json')
        if os.path.exists(st):
            import json
            E.STYLE = json.load(open(st)).get('grade', 'sleep')
        self.N = E.Narration(folder)
        for f in sorted(glob.glob(os.path.join(folder, 'video', 'scenes_*.py'))):
            spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
            m = importlib.util.module_from_spec(spec); m.scene = scene; m.P = P; m.E = E
            spec.loader.exec_module(m)
        self.sc = []
        for r in REG:
            st = self.N.ch[r['ch']][0] if r['anchor'] is None else self.N.t(r['ch'], r['anchor'])
            d = dict(r); d['st'] = st
            d['sentence'] = (self.N.ch[r['ch']][3]['title'] + ' (chapter opening map)') if r['anchor'] is None else self.N.sentence(r['ch'], r['anchor'])
            self.sc.append(d)
        self.sc.sort(key=lambda d: d['st'])
        self.total = self.N.total
        self.nframes = int(round(self.total * E.FPS))
        n = len(self.sc)
        for i, d in enumerate(self.sc):
            d['i'] = i
            d['B'] = 0.0 if i == 0 else d['st'] - self.LEAD
            d['f'] = 0.0 if i == 0 else (3.0 if d['ch'] != self.sc[i - 1]['ch'] else 2.0)
            if d['cam'] is None:
                d['cam'] = CAMS[i % len(CAMS)]
            if i and d['cam'] == self.sc[i - 1]['cam']:      # always alternate the camera direction
                d['cam'] = {'in': 'out', 'out': 'in', 'left': 'right', 'right': 'left', 'up': 'down', 'down': 'up'}[d['cam']]
        for i, d in enumerate(self.sc):
            nb = self.sc[i + 1] if i + 1 < n else None
            d['w0'] = max(0.0, d['B'] - d['f'] / 2)
            d['w1'] = self.total if nb is None else nb['B'] + nb['f'] / 2
            d["dur"] = min(d["w1"] - d["w0"], 150.0) if os.environ.get("CAP") else d["w1"] - d["w0"]
        self.cache = {}

    def build(self, i):
        if i not in self.cache:
            d = self.sc[i]
            S = E.Scene(1000 + i * 7919, d['dur'], t_of=lambda ph, d=d: self.N.t(d['ch'], ph) - d['st'])
            S.pre = d['st'] - d['w0']
            S.cam(d['cam'], d['amt'])
            d['fn'](S)
            self.cache[i] = S.finish()
        return self.cache[i]

    def frame(self, T, bufs):
        act = [d for d in self.sc if d['w0'] <= T < d['w1']]
        for k in [k for k in self.cache if self.sc[k]['w1'] < T - 1]:
            del self.cache[k]
        a = act[0]
        out = self.build(a['i']).render(T - a['w0'], bufs[0])
        if len(act) > 1:
            b = act[1]
            w = E.smooth((T - b['w0']) / b['f'])
            fb = self.build(b['i']).render(T - b['w0'], bufs[1])
            out = cv2.addWeighted(out, 1 - w, fb, w, 0, dst=bufs[0])
        E.grade(out)
        k = min(1.0, T / 2.0, (self.total - T) / 4.0)
        if k < 1:
            cv2.convertScaleAbs(out, dst=out, alpha=max(0.0, E.smooth(k)))
        return out


def tc(t):
    t = int(t); return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60)


def encode_range(TL, f0, f1, out):
    tmp = out[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (E.W, E.H), '-r', str(E.FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'medium'), '-crf', os.environ.get('CRF', '23'), '-pix_fmt', 'yuv420p',
           '-g', str(2 * E.FPS), '-keyint_min', str(2 * E.FPS), '-sc_threshold', '0', '-bf', '2', '-aq-mode', '3', '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    bufs = [np.zeros((E.H, E.W, 3), np.uint8), np.zeros((E.H, E.W, 3), np.uint8)]
    t0 = time.time()
    for f in range(f0, f1):
        fr = TL.frame(f / E.FPS, bufs)
        p.stdin.write(fr.tobytes())
        if (f - f0) % 900 == 0:
            print('frame', f, 'of', f1, '%.1f fps' % ((f - f0 + 1) / (time.time() - t0)), flush=True)
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('ffmpeg failed')
    os.replace(tmp, out)


def main():
    folder, cmd = sys.argv[1], sys.argv[2]
    TL = Timeline(folder)
    bufs = [np.zeros((E.H, E.W, 3), np.uint8), np.zeros((E.H, E.W, 3), np.uint8)]
    if cmd == 'list':
        for d in TL.sc:
            print('%3d ch%02d %s %6.1fs %-5s %s' % (d['i'], d['ch'], tc(d['st']), d['dur'], d['cam'], d['sentence'][:90]))
        print(len(TL.sc), 'scenes', TL.nframes, 'frames')
    elif cmd == 'still':
        i, fr, out = int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
        d = TL.sc[i]
        cv2.imwrite(out, TL.frame(d['w0'] + d['dur'] * fr, bufs))
    elif cmd == 'sheet':
        od = sys.argv[3]; os.makedirs(od, exist_ok=True)
        only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
        fr = float(os.environ.get('FRAC', '0.8'))
        for d in TL.sc:
            if only and d['i'] not in only:
                continue
            img = TL.frame(d['w0'] + d['dur'] * fr, bufs)
            cv2.imwrite(os.path.join(od, 's%03d.jpg' % d['i']), cv2.resize(img, (640, 360), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
            TL.cache.clear()
    elif cmd == 'range':
        encode_range(TL, int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif cmd == 'chunk':
        k, n, od = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        os.makedirs(od, exist_ok=True)
        f0 = TL.nframes * k // n; f1 = TL.nframes * (k + 1) // n
        encode_range(TL, f0, f1, os.path.join(od, 'chunk_%03d.mp4' % k))


if __name__ == '__main__':
    main()
