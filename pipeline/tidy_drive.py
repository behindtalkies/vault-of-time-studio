"""One-off: move every existing test/failed folder out of the channel folders."""
import drive
NOT_READY = "_Not ready - ignore"

d = drive.Drive()
tree = d.ensure_tree()
for key in drive.CHANNEL_FOLDERS:
    parent = tree[key]
    parked = d.folder(NOT_READY, parent)
    for f in d.list_folders(parent):
        if f["id"] == parked or f["name"].startswith("READY - "):
            continue
        d.move(f["id"], parked, parent)
        print("moved", key, f["name"])
