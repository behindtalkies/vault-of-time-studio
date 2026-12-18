"""Small diagnostics run by the Probe workflow."""
import json
import sys
import urllib.parse

sys.argv = ["x", "vault", "/tmp/w"]
import lib  # noqa: E402

h = {"User-Agent": "VideoPipeline/1.0 (documentary research; hi@behindtalkies.com)"}
for q in ["Petra Treasury Al-Khazneh", "Petra Monastery Ad Deir", "Nabataean inscription", "Tophet Carthage stelae",
          "Banditaccia necropolis Cerveteri"]:
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
              "gsrsearch": f"{q} filetype:bitmap", "gsrlimit": 15, "prop": "imageinfo",
              "iiprop": "url|size|extmetadata", "iiurlwidth": 2400}
    try:
        r = lib.http("GET", "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params), h, timeout=60)
        pages = list((r.get("query") or {}).get("pages", {}).values())
        print("RAW", q, len(pages), [(p["imageinfo"][0].get("width"), p["imageinfo"][0].get("height"),
                                      p["imageinfo"][0].get("extmetadata", {}).get("LicenseShortName", {}).get("value"))
                                     for p in pages[:6]], flush=True)
    except Exception as e:  # noqa: BLE001
        print("RAW FAIL", q, str(e)[:300], flush=True)
    try:
        c = lib.commons_candidates(q, n=4)
        print("CAND", q, len(c), [x["title"][:50] for x in c], flush=True)
    except Exception as e:  # noqa: BLE001
        print("CAND FAIL", q, str(e)[:300], flush=True)
