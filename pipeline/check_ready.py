"""Prints which channels have no READY folder for last night's date.
Uses India time minus 12 hours, so a rescue run that GitHub starts late (even mid-morning) still checks
last night's videos instead of jumping to the next day."""
import datetime
import os
import drive

now = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30) - datetime.timedelta(hours=12)
day = now.strftime("%Y-%m-%d")
# channels that do not make a video every day: weekday numbers (Mon=0) on which they do
DAYS = {"dimeline": {2, 5}, "kundli": {6, 1, 3}, "fullarc": set(), "vault": set()}  # paused: never rescued
d = drive.Drive()
tree = d.ensure_tree()
out = []
for key in drive.CHANNEL_FOLDERS:
    names = [f["name"] for f in d.list_folders(tree[key])]
    ready = any(n.startswith(f"READY - {day} - ") for n in names) or (key in DAYS and now.weekday() not in DAYS[key])
    print(key, day, "ready" if ready else "MISSING")
    out.append(f"{key}={'false' if ready else 'true'}")
# note every missing video in the status sheet so it is visible on a phone
names_by_key = {"dimeline": "Dimeline", "vault": "Vault of Time", "fullarc": "The Full Arc", "kundli": "Crore Story"}
for o in out:
    k, v = o.split("=")
    if v == "true":
        try:
            drive.status_log(d, {"Video date": day, "Channel": names_by_key.get(k, k), "Result": "MISSING at 3:30 am",
                                 "Notes": "no READY video found - rescue run started automatically",
                                 "Finished (IST)": (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).strftime("%d %b %H:%M")})
        except Exception as e:  # noqa: BLE001
            print("status sheet not updated:", e)
out.append(f"day={day}")
with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as f:
    f.write("\n".join(out) + "\n")
