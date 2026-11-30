# -*- coding: utf-8 -*-
"""alpha kanalındaki 139 sürümünün notlarını kısaltılmış metinle günceller."""
import sys
sys.path.insert(0, r"C:\Users\isitm\Desktop\Geliştirmeye çalıştığım mobile aplikasyonlar\CANLI-TV-APP\tools")
import importlib.util, os

spec = importlib.util.spec_from_file_location(
    "pu", r"C:\Users\isitm\Desktop\Geliştirmeye çalıştığım mobile aplikasyonlar\CANLI-TV-APP\tools\play-upload.py")
pu = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pu)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"C:\Users\isitm\Desktop\Geliştirmeye çalıştığım mobile aplikasyonlar\CANLI-TV-APP"
text = open(ROOT + r"\releases\v10.30\PLAY-NOTU.txt", encoding="utf-8").read().strip()
print("not uzunluğu:", len(text))
assert len(text) <= 500, "500 karakteri aşıyor"

svc = pu.service()
edit = svc.edits().insert(packageName=pu.PKG, body={}).execute()
eid = edit["id"]
try:
    res = svc.edits().tracks().list(packageName=pu.PKG, editId=eid).execute()
    for t in res.get("tracks", []):
        if t.get("track") == "alpha":
            codes = []
            for r in t.get("releases", []):
                codes += r.get("versionCodes", [])
            print("alpha sürümleri:", codes)
            rel = {"versionCodes": codes, "status": "completed",
                   "name": "UMAY Multi TV 10.30",
                   "releaseNotes": [{"language": "tr-TR", "text": text},
                                    {"language": "en-US", "text": text}]}
            svc.edits().tracks().update(packageName=pu.PKG, editId=eid,
                                        track="alpha", body={"track": "alpha",
                                                             "releases": [rel]}).execute()
            c = svc.edits().commit(packageName=pu.PKG, editId=eid).execute()
            print("notlar güncellendi, commit:", c.get("id"))
finally:
    try:
        svc.edits().delete(packageName=pu.PKG, editId=eid).execute()
    except Exception:
        pass
