"""Download the chosen Commons files at full resolution and record provenance.

Never assumes a licence: reads LicenseShortName from the file's own metadata and fails
loudly if the file is not public domain or CC0.
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = "who-wrote-this-lecture/1.0 (educational; rmlazza@gmail.com)"
API = "https://commons.wikimedia.org/w/api.php"
ROOT = Path(__file__).parent
ORIG = ROOT / "orig"
ORIG.mkdir(exist_ok=True)

WANTED = {
    "silhouette": "Silhouetportret van A. Voorduin, RP-P-1907-2657.jpg",
    "johnson": "Samuel Johnson by Joshua Reynolds.jpg",
    "malone": "Portrait of Edmond Malone.webp",
    "imprimerie": "Planche de l’Encyclopédie de Diderot et d’Alembert. Pl. 1. Imprimerie en Lettres, L’Opération de la casse, G.33153.jpg",
    "micrographia": "Micrographia Schem 6.png",
    "lighthouse": "56 L'ancien phare d'Eckmühl gravure début XIXe.JPG",
    "chatterton": "Henry Wallis - Chatterton - Google Art Project.jpg",
    "ossian": "Ossian. Den gamle blinde skotske barde synger til harpen sin - Google Art Project.jpg",
}

OK_LICENCES = ("public domain", "cc0", "pd")


def api(params):
    params["format"] = "json"
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params),
                                 headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def info(title):
    d = api({"action": "query", "titles": "File:" + title, "prop": "imageinfo",
             "iiprop": "url|size|extmetadata"})
    for p in (d.get("query") or {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata") or {}
        return {
            "url": ii.get("url"),
            "w": ii.get("width"), "h": ii.get("height"),
            "licence": (md.get("LicenseShortName") or {}).get("value", "?"),
            "artist": (md.get("Artist") or {}).get("value", ""),
            "page": ii.get("descriptionurl"),
            "title": title,
        }
    return None


prov = json.loads((ROOT / "provenance.json").read_text()) if (ROOT / "provenance.json").exists() else {}

for key, title in WANTED.items():
    if key in prov and (ORIG / prov[key]["file"]).exists():
        print(f"{key:14} cached")
        continue
    try:
        m = info(title)
        if not m or not m["url"]:
            print(f"{key:14} NOT FOUND: {title}")
            continue
        if not any(k in m["licence"].lower() for k in OK_LICENCES):
            print(f"{key:14} REFUSED, licence is {m['licence']}")
            continue
        ext = "." + m["url"].rsplit(".", 1)[-1].lower()
        name = key + ext
        req = urllib.request.Request(m["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            (ORIG / name).write_bytes(r.read())
        m["file"] = name
        prov[key] = m
        print(f"{key:14} {m['licence'][:14]:14} {m['w']}x{m['h']} -> {name} "
              f"({(ORIG / name).stat().st_size // 1024} KB)")
    except Exception as e:
        print(f"{key:14} ERROR {e}")
    time.sleep(1.0)

(ROOT / "provenance.json").write_text(json.dumps(prov, indent=2, ensure_ascii=False))
print(f"\n{len(prov)} files in provenance.json")
