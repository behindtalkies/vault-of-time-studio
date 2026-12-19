"""Saves the re-voicing kit (pictures, clips, plan, music) of an already finished video into its Drive folder."""
import os
import sys
import zipfile

import drive
from channels import CHANNELS

key, work, day = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
d = drive.Drive()
parent = d.ensure_tree()[CHANNELS[key]["drive_folder"]]
folders = [f for f in d.list_folders(parent) if f["name"].startswith(f"READY - {day}")]
if not folders or not os.path.isdir(os.path.join(work, "images")):
    raise SystemExit(f"nothing to save: folders={len(folders)} images={os.path.isdir(os.path.join(work, 'images'))}")
z = zipfile.ZipFile("dub_kit.zip", "w", zipfile.ZIP_STORED)
for sub in ("images", "clips", "cast"):
    for root, _, fs in os.walk(os.path.join(work, sub)):
        for fn in fs:
            z.write(os.path.join(root, fn), os.path.join(sub, fn))
for fn in os.listdir(work):
    if fn.endswith(".json") or fn == "music.mp3":
        z.write(os.path.join(work, fn), fn)
z.close()
d.upload("dub_kit.zip", folders[0]["id"], "dub_kit.zip", "application/zip")
print("kit saved to", folders[0]["name"], os.path.getsize("dub_kit.zip") // 1_000_000, "MB")
