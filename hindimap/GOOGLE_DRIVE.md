# Finished Shorts go to Google Drive
The Drive connector refuses files over about 7 MB, so videos go through the GPU server:
1. SSH machine "GPU": `copy_from_chat FILE... /mnt/data/video-test/claude-work/shorts_drive` (files under /mnt/user-data/outputs).
2. In that folder: `up_all.py "<channel folder>"` uploads and deletes the local copies. Edit its list of Short numbers and sizes first. Folder ids are in `folders.json`.
Drive: All Channel Shorts > one folder per channel > `NN - Short XX - name` (video, thumbnail, upload text) and a schedule sheet for the uploader.
The owner does not want browser automation on Meta. His uploader posts from Drive, at most 5 per session.
