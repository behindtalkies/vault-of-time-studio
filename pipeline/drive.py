"""Minimal Google Drive client (drive.file scope) using a stored refresh token."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = "YouTube Videos"
CHANNEL_FOLDERS = {"dimeline": "Dimeline (Hindi)", "vault": "Vault of Time (English)", "fullarc": "The Full Arc (English)",
                   "kundli": "Crore Story (Hindi)"}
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

    def list_folders(self, parent):
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode(
            {"q": f"trashed=false and mimeType='{FOLDER}' and '{parent}' in parents",
             "fields": "files(id,name)", "pageSize": 200, "spaces": "drive"})
        return self._req("GET", url).get("files", [])

    def rename(self, fid, name):
        return self._req("PATCH", f"https://www.googleapis.com/drive/v3/files/{fid}", {"name": name})

    def move(self, fid, new_parent, old_parent):
        url = (f"https://www.googleapis.com/drive/v3/files/{fid}?addParents={new_parent}"
               f"&removeParents={old_parent}")
        return self._req("PATCH", url, {})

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

    # ---- small state files and the owner's Topic Requests sheet ----
    def _root(self):
        return self.ensure_tree()["root"]

    def read_json(self, name):
        fid = self.find(name, self._root(), folder=False)
        if not fid:
            return None
        req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media",
                                     headers={"Authorization": f"Bearer {self.token()}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"null")

    def write_json(self, name, obj):
        path = f"/tmp/{name}"
        with open(path, "w") as f:
            json.dump(obj, f, ensure_ascii=False, indent=1)
        return self.upload(path, self._root(), name, "application/json")

    SHEET = "Topic Requests"

    def _sheet_id(self):
        root = self._root()
        q = ("trashed=false and name='Topic Requests' and mimeType='application/vnd.google-apps.spreadsheet' "
             f"and '{root}' in parents")
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode({"q": q, "fields": "files(id)"})
        files = self._req("GET", url).get("files", [])
        return files[0]["id"] if files else None

    def write_topic_sheet(self, rows):
        """Overwrite the Topic Requests sheet with these rows (dicts with Channel, Topic, Notes)."""
        import csv as _csv
        import io
        self.topic_requests()  # makes sure the sheet exists
        fid = self._sheet_id()
        buf = io.StringIO()
        w = _csv.DictWriter(buf, fieldnames=["Channel", "Topic", "Notes"], extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
        req = urllib.request.Request(f"https://www.googleapis.com/upload/drive/v3/files/{fid}?uploadType=media",
                                     data=buf.getvalue().encode(), method="PATCH",
                                     headers={"Authorization": f"Bearer {self.token()}", "Content-Type": "text/csv"})
        urllib.request.urlopen(req, timeout=60).read()

    def topic_requests(self):
        """Create the sheet on first use; return rows as dicts."""
        root = self._root()
        q = ("trashed=false and name='Topic Requests' and mimeType='application/vnd.google-apps.spreadsheet' "
             f"and '{root}' in parents")
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode({"q": q, "fields": "files(id)"})
        files = self._req("GET", url).get("files", [])
        if not files:
            csv = ("Channel,Topic,Notes\n"
                   "Hindi,(example) कैलाश मंदिर कैसे बना?,Delete this row. Add your own topics; one per row.\n"
                   "English,(example) Göbekli Tepe,Channel must be Hindi or English\n").encode()
            boundary = "xxBOUNDARYxx"
            meta = json.dumps({"name": "Topic Requests", "parents": [root],
                               "mimeType": "application/vnd.google-apps.spreadsheet"})
            body = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                    f"--{boundary}\r\nContent-Type: text/csv\r\n\r\n").encode() + csv + f"\r\n--{boundary}--".encode()
            req = urllib.request.Request("https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart",
                                         data=body, method="POST",
                                         headers={"Authorization": f"Bearer {self.token()}",
                                                  "Content-Type": f"multipart/related; boundary={boundary}"})
            urllib.request.urlopen(req, timeout=60).read()
            return []
        fid = files[0]["id"]
        req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}/export?mimeType=text/csv",
                                     headers={"Authorization": f"Bearer {self.token()}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode("utf-8", "replace")
        import csv as _csv
        import io
        rows = list(_csv.DictReader(io.StringIO(text)))
        return [r for r in rows if not (r.get("Topic") or "").startswith("(example)")]


STATUS_SHEET = "Pipeline Status"
STATUS_FIELDS = ["Video date", "Channel", "Result", "Title", "Minutes", "Voice", "Music", "Cost Rs", "Notes", "Finished (IST)"]


def _status_csv(rows):
    import csv as _csv
    import io
    buf = io.StringIO()
    w = _csv.DictWriter(buf, fieldnames=STATUS_FIELDS, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
    return buf.getvalue().encode()


def status_log(d, row):
    """Adds one line (newest first) to the 'Pipeline Status' sheet in the root folder, creating it if needed."""
    import csv as _csv
    import io
    root = d._root()
    q = (f"trashed=false and name='{STATUS_SHEET}' and mimeType='application/vnd.google-apps.spreadsheet' "
         f"and '{root}' in parents")
    url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode({"q": q, "fields": "files(id)"})
    files = d._req("GET", url).get("files", [])
    rows = []
    if files:
        fid = files[0]["id"]
        req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}/export?mimeType=text/csv",
                                     headers={"Authorization": f"Bearer {d.token()}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            rows = list(_csv.DictReader(io.StringIO(r.read().decode("utf-8"))))
    rows = [row] + rows[:499]
    data = _status_csv(rows)
    if files:
        req = urllib.request.Request(f"https://www.googleapis.com/upload/drive/v3/files/{files[0]['id']}?uploadType=media",
                                     data=data, method="PATCH",
                                     headers={"Authorization": f"Bearer {d.token()}", "Content-Type": "text/csv"})
    else:
        boundary = "xxBOUNDARYxx"
        meta = json.dumps({"name": STATUS_SHEET, "parents": [root],
                           "mimeType": "application/vnd.google-apps.spreadsheet"})
        body = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                f"--{boundary}\r\nContent-Type: text/csv\r\n\r\n").encode() + data + f"\r\n--{boundary}--".encode()
        req = urllib.request.Request("https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart",
                                     data=body, method="POST",
                                     headers={"Authorization": f"Bearer {d.token()}",
                                              "Content-Type": f"multipart/related; boundary={boundary}"})
    urllib.request.urlopen(req, timeout=60).read()
