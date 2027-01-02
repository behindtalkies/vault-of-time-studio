# Finished Shorts go to Google Drive (all channels)
The owner's uploader posts from Drive, at most 5 per session. No browser automation on Meta.
The Drive connector refuses files over about 7 MB, so videos go through the GPU server (SSH machine "GPU"):
1. Base folder B = /mnt/data/video-test/claude-work/shorts_drive. Channel names are the keys in B/folders.json.
2. For each Short: `mkdir -p "B/inbox/<channel>/NN - Short XX - name"`, then `copy_from_chat FILE... "<that folder>"` (video, thumbnail, upload text, all under /mnt/user-data/outputs).
3. `cd B && python3 send_to_drive.py "<channel>" "inbox/<channel>"`. It uploads, checks sizes and deletes the server copy.
4. Add or update the channel's "00 - Upload schedule" sheet with the Drive connector.
Drive: All Channel Shorts (id 1VFJFbLqZun-1jU4NuRVTdK_y132va7i7) > one folder per channel.
