#!/usr/bin/env python3
"""Build AeroRadio's redistributable aviation-audio library from Wikimedia Commons."""
import hashlib, html, json, os, re, sys, time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
AUDIO_DIR = ROOT / "audio" / "library"
CATALOG = ROOT / "audio" / "library.json"
API = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "AeroRadioAudioLibrary/1.0 (https://github.com/alexenvol/AeroRadio; educational reuse; contact via GitHub)"
SEARCHES = [
    '"air traffic control" filetype:audio',
    '"ATC radio" filetype:audio',
    'aviation radio communication filetype:audio',
    'pilot radio airport filetype:audio',
    'aircraft radio communication filetype:audio',
]
ALLOWED_EXT = {".ogg", ".oga", ".opus", ".mp3", ".flac", ".wav"}
ALLOWED_MIME = {"audio/ogg", "audio/opus", "audio/mpeg", "audio/flac", "audio/wav", "audio/x-wav"}
MAX_BYTES = 12 * 1024 * 1024
MAX_ITEMS = 35

def request_json(params):
    url = API + "?" + urlencode(params)
    for attempt in range(5):
        try:
            req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urlopen(req, timeout=35) as response:
                return json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError) as exc:
            wait = min(60, 3 * (2 ** attempt))
            print(f"Commons API temporary error: {exc}; retry in {wait}s", file=sys.stderr)
            if attempt == 4:
                raise
            time.sleep(wait)

def clean(value):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", value or ""))).strip()

def meta(info, key):
    return clean((info.get("extmetadata") or {}).get(key, {}).get("value", ""))

def allowed_license(name):
    n = re.sub(r"\s+", " ", (name or "").strip().lower())
    if any(x in n for x in ("noncommercial", "non-commercial", "no derivatives", "no-derivatives", "nc-", "nd-")):
        return False
    return n.startswith(("cc0", "cc zero", "public domain", "cc by ", "cc by-sa ", "cc by 3", "cc by-sa 3"))

def get_candidate(title):
    data = request_json({
        "action": "query", "format": "json", "formatversion": "2",
        "titles": title, "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "iiextmetadatafilter": "LicenseShortName|Artist|Credit|LicenseUrl|AttributionRequired|ImageDescription",
        "maxlag": "5",
    })
    pages = data.get("query", {}).get("pages", [])
    if not pages or pages[0].get("missing"):
        return None
    page = pages[0]
    infos = page.get("imageinfo") or []
    if not infos:
        return None
    info = infos[0]
    mime = (info.get("mime") or "").lower()
    ext = Path(title).suffix.lower()
    if mime not in ALLOWED_MIME or ext not in ALLOWED_EXT or mime == "audio/midi":
        return None
    size = int(info.get("size") or 0)
    if size <= 0 or size > MAX_BYTES:
        return None
    license_name = meta(info, "LicenseShortName")
    if not allowed_license(license_name):
        return None
    artist = meta(info, "Artist") or meta(info, "Credit") or "Auteur non indiqué dans les métadonnées"
    description = meta(info, "ImageDescription")
    text = (title + " " + description).lower()
    if not any(k in text for k in ("aviation", "aircraft", "air traffic", "atc", "pilot", "airport", "radio", "cockpit", "aerodrome", "tower", "vfr", "ifr")):
        return None
    return {
        "title": title.removeprefix("File:"),
        "description": description,
        "artist": artist,
        "license": license_name,
        "licenseUrl": meta(info, "LicenseUrl"),
        "mime": mime,
        "size": size,
        "sourcePage": info.get("descriptionurl") or ("https://commons.wikimedia.org/wiki/" + title.replace(" ", "_")),
        "downloadUrl": info.get("url"),
    }

def main():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    old = json.loads(CATALOG.read_text("utf-8")) if CATALOG.exists() else {"source": "Wikimedia Commons", "updated": None, "items": []}
    items = old.get("items", [])
    known = {x.get("sourcePage") for x in items}
    candidates = []
    for query in SEARCHES:
        data = request_json({
            "action": "query", "format": "json", "formatversion": "2",
            "generator": "search", "gsrsearch": query, "gsrnamespace": "6",
            "gsrlimit": "25", "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiextmetadatafilter": "LicenseShortName|Artist|Credit|LicenseUrl|AttributionRequired|ImageDescription",
            "maxlag": "5",
        })
        for page in data.get("query", {}).get("pages", []):
            title = page.get("title", "")
            if title and title not in {c.get("_title") for c in candidates}:
                page["title"] = title
                candidates.append({"_title": title})
        time.sleep(2)
    added = 0
    for candidate in candidates:
        if len(items) >= MAX_ITEMS:
            break
        title = candidate["_title"]
        try:
            item = get_candidate(title)
            if not item or item["sourcePage"] in known:
                continue
            ext = Path(item["title"]).suffix.lower()
            digest = hashlib.sha256(item["title"].encode("utf-8")).hexdigest()[:16]
            filename = f"commons-{digest}{ext}"
            target = AUDIO_DIR / filename
            req = Request(item["downloadUrl"], headers={"User-Agent": USER_AGENT})
            with urlopen(req, timeout=60) as response:
                content_type = response.headers.get_content_type().lower()
                payload = response.read(MAX_BYTES + 1)
            if len(payload) > MAX_BYTES or content_type not in ALLOWED_MIME:
                print(f"Skip unexpected/oversize media: {title}")
                continue
            target.write_bytes(payload)
            item.pop("downloadUrl", None)
            item.update({
                "id": "commons-" + digest,
                "file": "audio/library/" + filename,
                "attribution": f'{item["title"]} — {item["artist"]} — {item["license"]}. Source: {item["sourcePage"]}',
            })
            items.append(item)
            known.add(item["sourcePage"])
            added += 1
            print(f"Added {title} ({item['license']})")
            time.sleep(2)
        except Exception as exc:
            print(f"Skip {title}: {exc}", file=sys.stderr)
            time.sleep(3)
    result = {
        "source": "Wikimedia Commons",
        "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "policy": "Only audio files with a detected CC0, CC BY or CC BY-SA licence are mirrored. Verify each source page before reuse.",
        "items": items,
    }
    CATALOG.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"Library: {len(items)} item(s), {added} newly downloaded.")

if __name__ == "__main__":
    main()
