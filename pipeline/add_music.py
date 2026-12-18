"""Add a music score to finished videos in Drive that were made without one. The picture is not touched:
the existing video is downloaded, a 3-track score is made for it, mixed under the voice, and the file is replaced.

usage: python3 add_music.py list|apply [channel_key|all]
"""
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request

MODE = sys.argv[1] if len(sys.argv) > 1 else "list"
WHICH = sys.argv[2] if len(sys.argv) > 2 else "all"
_argv, sys.argv = sys.argv, ["topic.py", "dimeline", "/tmp/am_work"]
import drive  # noqa: E402
import lib  # noqa: E402
from channels import CHANNELS  # noqa: E402
sys.argv = _argv
W = "/tmp/am_work"
os.makedirs(W, exist_ok=True)


def log(*a):
    print(*a, flush=True)


def files_in(d, fid):
    q = f"trashed=false and '{fid}' in parents"
    url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode(
        {"q": q, "fields": "files(id,name,size)", "pageSize": 100})
    return {f["name"]: f for f in d._req("GET", url).get("files", [])}


def download(d, fid, path):
    req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media",
                                 headers={"Authorization": f"Bearer {d.token()}"})
    with urllib.request.urlopen(req, timeout=1800) as r, open(path, "wb") as f:
        while True:
            b = r.read(8 * 1024 * 1024)
            if not b:
                break
            f.write(b)
    return path


def make_bed(title, language):
    try:
        ps = lib.gemini(f"""Write three one-sentence prompts for the instrumental underscore of the {language} documentary
"{title}". Same instrument family and world for all three so they feel like one score, fitted to the film's era and place,
in three moods: 1) opening - curious; 2) middle - tension and momentum; 3) closing - reflective, bittersweet. Each must
sit quietly under narration: no vocals, no lyrics, no sudden loud hits. Return JSON {{"prompts": ["...", "...", "..."]}}""",
                        model=lib.FAST_MODEL, json_out=True, temperature=1.0)["prompts"][:3]
    except Exception as e:  # noqa: BLE001
        log("  prompts failed, using default:", str(e)[:120])
        ps = ["Calm cinematic documentary underscore with soft strings and piano, curious mood.",
              "Tense, steady cinematic documentary underscore with low strings and a soft pulse.",
              "Reflective cinematic documentary underscore with piano and warm strings."]
    pre = ("Instrumental only, no vocals, no lyrics, no singing. A 3-minute documentary background score that stays "
           "calm under narration, steady with no sudden loud hits, and ends gently. ")
    parts = []
    for i, pr in enumerate(ps):
        for attempt in range(3):
            try:
                data = lib.lyria_music(pre + str(pr)[:450])
                fp = f"{W}/m{i}.mp3"
                open(fp, "wb").write(data)
                parts.append(fp)
                break
            except Exception as e:  # noqa: BLE001
                log(f"  track {i + 1} try {attempt + 1} failed:", str(e)[:150])
                time.sleep(15)
    if not parts:
        raise RuntimeError("no music track could be made")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for fp in parts:
        cmd += ["-i", fp]
    fc = "".join(f"[{i}:a]loudnorm=I=-18:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo[a{i}];"
                 for i in range(len(parts)))
    if len(parts) == 1:
        fc = fc.rstrip(";").replace("[a0]", "[out]")
    else:
        cur = "a0"
        for i in range(1, len(parts)):
            nxt = "out" if i == len(parts) - 1 else f"x{i}"
            fc += f"[{cur}][a{i}]acrossfade=d=4:c1=tri:c2=tri[{nxt}];"
            cur = nxt
        fc = fc.rstrip(";")
    subprocess.run(cmd + ["-filter_complex", fc, "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", f"{W}/bed.mp3"],
                   check=True)
    return len(parts)


def main():
    d = drive.Drive()
    tree = d.ensure_tree()
    todo = []
    for key in (CHANNELS if WHICH == "all" else [WHICH]):
        for f in d.list_folders(tree[CHANNELS[key]["drive_folder"]]):
            n = f["name"]
            if not n.startswith(("READY - ", "BACKUP - ")):
                continue
            fl = files_in(d, f["id"])
            if "video.mp4" not in fl:
                continue
            has = "music_added.txt" in fl
            if not has and "cost.txt" in fl:
                try:
                    has = "lyria" in open(download(d, fl["cost.txt"]["id"], f"{W}/cost.txt"), errors="replace").read().lower()
                except Exception as e:  # noqa: BLE001
                    log("  could not read cost.txt:", e)
            log(f"{'HAS MUSIC ' if has else 'NO MUSIC  '}| {key} | {n} | {int(fl['video.mp4'].get('size', 0)) // 1_000_000} MB")
            if not has:
                todo.append((key, f, fl))
    log(f"TOTAL without music: {len(todo)}")
    if MODE != "apply":
        return
    done = 0
    for key, f, fl in todo:
        n = f["name"]
        title = n.split(" - ", 2)[-1] if n.startswith("READY") else n[len("BACKUP - "):]
        try:
            log("adding music:", n)
            v = download(d, fl["video.mp4"]["id"], f"{W}/in.mp4")
            dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                                 "-of", "csv=p=0", v]).decode().strip())
            k = make_bed(title, CHANNELS[key]["language"])
            fc = (f"[1:a]aloop=loop=-1:size=2000000000,atrim=0:{dur},"
                  f"volume='if(lt(t,6),0.22,if(lt(t,9),0.22-(t-6)*0.036,0.112))':eval=frame,afade=t=in:d=2,"
                  f"afade=t=out:st={dur - 5}:d=5[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,"
                  f"alimiter=limit=0.89[a]")
            out = f"{W}/video.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", f"{W}/bed.mp3", "-filter_complex", fc,
                            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                            "-movflags", "+faststart", out], check=True)
            nd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                                "-of", "csv=p=0", out]).decode().strip())
            if abs(nd - dur) > 2 or os.path.getsize(out) < 0.8 * os.path.getsize(v):
                raise RuntimeError(f"new file looks wrong ({nd:.0f}s vs {dur:.0f}s) - original kept")
            d.upload(out, f["id"], "video.mp4", "video/mp4")
            open(f"{W}/music_added.txt", "w").write(f"Music score ({k} tracks, Google Lyria) added on "
                                                    f"{time.strftime('%d %b %Y')}. Picture and voice unchanged.\n")
            d.upload(f"{W}/music_added.txt", f["id"], "music_added.txt", "text/plain")
            done += 1
            log("  done:", n)
        except Exception as e:  # noqa: BLE001
            log("  FAILED (original left as it was):", n, "|", str(e)[:200])
        for x in ("in.mp4", "video.mp4", "bed.mp3"):
            if os.path.exists(f"{W}/{x}"):
                os.remove(f"{W}/{x}")
    log(f"music added to {done} of {len(todo)} videos")
    print(json.dumps({"done": done, "todo": len(todo)}))


main()
