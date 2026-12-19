"""Picks the channel whose queue of READY videos is furthest below one week of posts, if any.
Writes channel=<key> (or channel=none) to GITHUB_OUTPUT and logs each channel's queue in the status sheet."""
import datetime
import os

import drive

# one week of posts per channel
TARGET = {"kundli": 3, "dimeline": 2}  # Vault and The Full Arc long videos are paused
ORDER = ["dimeline", "kundli"]  # tie-break: higher-paying channels first
NAMES = {"dimeline": "Dimeline", "vault": "Vault of Time", "fullarc": "The Full Arc", "kundli": "Crore Story"}

d = drive.Drive()
tree = d.ensure_tree()
short = []
lines = []
for key in ORDER:
    n = sum(1 for f in d.list_folders(tree[key]) if f["name"].startswith("READY - "))
    lines.append(f"{NAMES[key]} {n}/{TARGET[key]}")
    print(key, "ready in queue:", n, "target:", TARGET[key])
    if n < TARGET[key]:
        short.append((n / TARGET[key], ORDER.index(key), key))
pick = sorted(short)[0][2] if short else "none"
print("make extra for:", pick)
now = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
try:
    drive.status_log(d, {"Video date": now.strftime("%Y-%m-%d"), "Channel": "All", "Result": "Buffer check",
                         "Notes": "READY videos waiting: " + ", ".join(lines) +
                                  (f". Making one extra for {NAMES[pick]}." if pick != "none" else ". All full."),
                         "Finished (IST)": now.strftime("%d %b %H:%M")})
except Exception as e:  # noqa: BLE001
    print("status sheet not updated:", e)
with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as f:
    f.write(f"channel={pick}\n")
