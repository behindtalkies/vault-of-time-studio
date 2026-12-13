"""Minimal Google Drive client (drive.file scope) using a stored refresh token."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = "YouTube Videos"
CHANNEL_FOLDERS = {"dimeline": "Dimeline (Hindi)", "vault": "Vault of Time (English)"}
FOLDER = "application/vnd.google-apps.folder"


class Drive:
    def __init__(self):
        self._token = None
        self._exp = 0

    def token(self):
        if self._token and time.time() < self._exp - 60:
            return self._token
        body = urllib.parse.urlencode({
            "client_id": os.environ["GDRIVE_CLIENT_ID"],
            "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
            "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"],
            "grant_type": "refresh_token",
        }).encode()
        req = urllib.request.Request("https://oauth2.googleapis.com/token", data=body, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.loads(r.read())
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"token refresh failed: HTTP {e.code} {e.read()[:200]!r}") from None
        self._token, self._exp = d["access_token"], time.time() + int(d.get("expires_in", 3600))
        return self._token

    def _req(self, method, url, body=None, headers=None, timeout=120):
        h = {"Authorization": f"Bearer {self.token()}"}
        h.update(headers or {})
        data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
        if isinstance(body, (dict, list)):
            h["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    raw = r.read()
                    return json.loads(raw) if raw else {}
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503) and attempt < 3:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise RuntimeError(f"Drive {method} failed: HTTP {e.code} {e.read()[:300]!r}") from None

    def find(self, name, parent=None, folder=True):
        q = ["trashed=false", "name='" + name.replace("'", "\\'") + "'"]
        if folder:
            q.append(f"mimeType='{FOLDER}'")
        if parent:
            q.append(f"'{parent}' in parents")
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode(
            {"q": " and ".join(q), "fields": "files(id,name)", "spaces": "drive"})
        files = self._req("GET", url).get("files", [])
        return files[0]["id"] if files else None

    def folder(self, name, parent=None):
        fid = self.find(name, parent)
        if fid:
            return fid
        meta = {"name": name, "mimeType": FOLDER}
        if parent:
            meta["parents"] = [parent]
        return self._req("POST", "https://www.googleapis.com/drive/v3/files?fields=id", meta)["id"]

    def ensure_tree(self):
        root = self.folder(ROOT)
        ids = {"root": root}
        for key, name in CHANNEL_FOLDERS.items():
            ids[key] = self.folder(name, root)
        return ids

    def upload(self, path, parent, name=None, mime="application/octet-stream"):
        """Resumable upload; replaces a file of the same name in the folder."""
        name = name or os.path.basename(path)
        existing = self.find(name, parent, folder=False)
        size = os.path.getsize(path)
        if existing:
            url = f"https://www.googleapis.com/upload/drive/v3/files/{existing}?uploadType=resumable"
            meta, method = {}, "PATCH"
        else:
            url = "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable"
            meta, method = {"name": name, "parents": [parent]}, "POST"
        h = {"Authorization": f"Bearer {self.token()}", "Content-Type": "application/json",
             "X-Upload-Content-Type": mime, "X-Upload-Content-Length": str(size)}
        req = urllib.request.Request(url, data=json.dumps(meta).encode(), method=method, headers=h)
        with urllib.request.urlopen(req, timeout=60) as r:
            session = r.headers["Location"]
        chunk = 32 * 1024 * 1024
        with open(path, "rb") as f:
            pos = 0
            while pos < size:
                data = f.read(chunk)
                end = pos + len(data) - 1
                req = urllib.request.Request(session, data=data, method="PUT", headers={
                    "Content-Length": str(len(data)), "Content-Range": f"bytes {pos}-{end}/{size}"})
                try:
                    with urllib.request.urlopen(req, timeout=600) as r:
                        return json.loads(r.read())["id"]
                except urllib.error.HTTPError as e:
                    if e.code != 308:
                        raise RuntimeError(f"upload failed at {pos}: HTTP {e.code}") from None
                pos = end + 1
        raise RuntimeError("upload ended without a file id")
