"""Fetch the lead image of a set of Wikipedia articles, then resolve licence on Commons."""
import json, sys, time, urllib.parse, urllib.request

UA = "who-wrote-this-lecture/1.0 (educational; rmlazza@gmail.com)"
WIKI = "https://en.wikipedia.org/w/api.php"
COMMONS = "https://commons.wikimedia.org/w/api.php"

ARTICLES = sys.argv[1:] or [
    "Ossian", "Thomas Chatterton", "Vortigern and Rowena", "Edmond Malone",
    "Samuel Johnson", "Bell Rock Lighthouse", "Physiognomy", "Johann Kaspar Lavater",
    "British Museum Reading Room", "Printing press", "Encyclopédie", "Palimpsest",
    "Literary forgery", "James Macpherson", "William Henry Ireland",
]

def api(base, params):
    params["format"] = "json"
    req = urllib.request.Request(base + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def lead_image(title):
    d = api(WIKI, {"action": "query", "titles": title, "prop": "pageimages",
                   "piprop": "original|name", "pithumbsize": "1600", "redirects": "1"})
    pages = (d.get("query") or {}).get("pages") or {}
    for p in pages.values():
        return p.get("pageimage"), p.get("original", {}).get("source")
    return None, None

def licence(file_title):
    d = api(COMMONS, {"action": "query", "titles": "File:" + file_title,
                      "prop": "imageinfo", "iiprop": "url|size|extmetadata"})
    pages = (d.get("query") or {}).get("pages") or {}
    for p in pages.values():
        ii = (p.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata") or {}
        return ((md.get("LicenseShortName") or {}).get("value", "?"),
                ii.get("width"), ii.get("height"), ii.get("url"), ii.get("descriptionurl"))
    return "?", None, None, None, None

for a in ARTICLES:
    try:
        name, url = lead_image(a)
        if not name:
            print(f"{a:32} (no lead image)"); time.sleep(0.8); continue
        lic, w, h, full, page = licence(name)
        print(f"{a:32} [{lic[:18]:18}] {str(w):>5}x{str(h):<5} {name[:60]}")
        time.sleep(0.8)
    except Exception as e:
        print(f"{a:32} ERROR {e}")
