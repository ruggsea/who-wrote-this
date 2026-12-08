"""Search Wikimedia Commons for public-domain line art on this lecture's subjects.

Prints a table so a human (or the next step) can pick. Polite: one request per second,
a real User-Agent, and the licence is read from the file's own metadata, never assumed.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = "who-wrote-this-lecture/1.0 (educational slide deck; contact rmlazza@gmail.com)"

QUERIES = {
    "lavater": "Lavater Physiognomische Fragmente",
    "silhouette": "silhouette profile engraving 18th century",
    "lighthouse": "lighthouse engraving 19th century",
    "magnifier": "magnifying glass engraving",
    "hand": "hand writing pen engraving 19th century",
    "ossian": "Ossian Macpherson title page",
    "palimpsest": "palimpsest manuscript underwriting",
    "imprimerie": "Imprimerie Encyclopedie planche",
}


def get(params):
    params["format"] = "json"
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search(term, limit=8):
    data = get({
        "action": "query",
        "generator": "search",
        "gsrsearch": f"{term} filetype:bitmap",
        "gsrnamespace": "6",
        "gsrlimit": str(limit),
        "prop": "imageinfo",
        "iiprop": "url|size|extmetadata",
        "iiurlwidth": "1800",
    })
    pages = (data.get("query") or {}).get("pages") or {}
    out = []
    for p in pages.values():
        ii = (p.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata") or {}
        out.append({
            "title": p["title"],
            "w": ii.get("width"),
            "h": ii.get("height"),
            "licence": (md.get("LicenseShortName") or {}).get("value", "?"),
            "artist": (md.get("Artist") or {}).get("value", "")[:80],
            "thumb": ii.get("thumburl"),
            "page": ii.get("descriptionurl"),
        })
    return out


def main():
    keys = sys.argv[1:] or list(QUERIES)
    for key in keys:
        print(f"\n### {key}: {QUERIES[key]}")
        try:
            for c in search(QUERIES[key]):
                big = "Y" if (c["w"] or 0) >= 1200 else " "
                print(f"  [{c['licence'][:22]:22}] {big} {c['w']}x{c['h']}  {c['title'][:78]}")
                print(f"      {c['page']}")
        except Exception as e:
            print("  ERROR", e)
        time.sleep(1.2)


if __name__ == "__main__":
    main()
