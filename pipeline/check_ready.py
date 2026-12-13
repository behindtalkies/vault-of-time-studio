"""Prints which channels have no READY folder for tonight's date (India time minus 6 hours)."""
import datetime
import os
import drive

day = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30) - datetime.timedelta(hours=6)).strftime("%Y-%m-%d")
d = drive.Drive()
tree = d.ensure_tree()
out = []
for key in drive.CHANNEL_FOLDERS:
    names = [f["name"] for f in d.list_folders(tree[key])]
    ready = any(n.startswith(f"READY - {day}") for n in names)
    print(key, day, "ready" if ready else "MISSING")
    out.append(f"{key}={'false' if ready else 'true'}")
with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as f:
    f.write("\n".join(out) + "\n")
