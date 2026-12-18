"""Diagnostics: do the photo sources answer from GitHub's runners?"""
import sys
import time

sys.argv = ["x", "vault", "/tmp/w"]
import lib  # noqa: E402

for q in ["Etruscan bronze mirror", "Hittite relief", "Nabataean pottery", "Carthage Punic stele", "Olmec jade mask"]:
    for name, fn in (("met", lib.met_candidates), ("cleveland", lib.cleveland_candidates), ("aic", lib.aic_candidates),
                     ("commons", lambda x: lib.commons_candidates(x, n=4))):
        t = time.time()
        try:
            c = fn(q)
            print(f"SRC|{name}|{q}|{len(c)}|{time.time() - t:.1f}s|{[x['credit'][:45] for x in c]}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"SRC|{name}|{q}|FAIL {str(e)[:200]}", flush=True)
for q in ["Petra Treasury", "Hattusa Lion Gate", "Banditaccia necropolis", "Carthage Antonine Baths", "La Venta Olmec"]:
    for name, fn in (("commons", lambda x: lib.commons_candidates(x, n=5)), ("wiki", lib.wiki_candidates)):
        t = time.time()
        try:
            c = fn(q)
            print(f"SRC|{name}|{q}|{len(c)}|{time.time() - t:.1f}s|{[x['title'][:40] for x in c]}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"SRC|{name}|{q}|FAIL {str(e)[:200]}", flush=True)
