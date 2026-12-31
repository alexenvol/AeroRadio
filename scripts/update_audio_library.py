#!/usr/bin/env python3
"""Build AeroRadio's redistributable aviation-audio library from Wikimedia Commons."""
import hashlib, html, json, re, sys, time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
AUDIO_DIR = ROOT / "audio" / "library"
CATALOG = ROOT / "audio" / "library.json"
API = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "AeroRadioAudioLibrary/1.0 (https://github.com/alexenvol/AeroRadio; educational reuse; contact via GitHub)"
CATEGORIES = ["Category:Audio files about air traffic control"]
SEARCHES = ['ATIS filetype:audio', 'VOLMET filetype:audio',
            'aviation radio communication filetype:audio', 'air traffic control radio filetype:audio']
ALLOWED_EXT = {".ogg", ".oga", ".opus", ".mp3", ".flac", ".wav"}
ALLOWED_MIME = {"audio/ogg", "audio/opus", "audio/mpeg", "audio/flac", "audio/wav", "audio/x-wav", "application/ogg"}
MAX_BYTES, MAX_ITEMS = 12 * 1024 * 1024, 35
EXCLUDE = ("crash", "accident", "collision", "hijack", "september 11", "9/11",
           "terror", "attack", "disaster", "norad", "mayday")

def request_json(params):
    url = API + "?" + urlencode(params)
    for attempt in range(5):
        try:
            req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urlopen(req, timeout=40) as response:
                return json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError) as exc:
            if attempt == 4:
                raise
            wait = min(90, 5 * (2 ** attempt))
            print(f"Commons API error: {exc}; retry in {wait}s", file=sys.stderr)
            time.sleep(wait)

def clean(value):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", value or ""))).strip()

def meta(info, key):
    return clean((info.get("extmetadata") or {}).get(key, {}).get("value", ""))

def allowed_license(name):
    n = re.sub(r"\s+", " ", (name or "").strip().lower())
    if any(x in n for x in ("noncommercial", "non-commercial", "no derivatives", "no-derivatives", "nc-", "nd-")):
        return False
    return n.startswith(("cc0", "cc zero", "public domain", "cc by ", "cc by-sa "))

def candidate_from_page(page):
    title = page.get("title", "")
    infos = page.get("imageinfo") or []
    if not title or not infos:
        return None
    info = infos[0]
    mime, ext = (info.get("mime") or "").lower(), Path(title).suffix.lower()
    if mime not in ALLOWED_MIME or ext not in ALLOWED_EXT:
        return None
    size = int(info.get("size") or 0)
    if size <= 0 or size > MAX_BYTES:
        return None
    license_name = meta(info, "LicenseShortName")
    if not allowed_license(license_name):
        return None
    artist = meta(info, "Artist") or meta(info, "Credit") or "Auteur non indiqué dans les métadonnées"
    description = meta(info, "ImageDescription")
    searchable = (title + " " + description).lower()
    if any(term in searchable for term in EXCLUDE):
        return None
    if not any(k in searchable for k in ("aviation", "aircraft", "air traffic", "atc", "pilot",
                                         "airport", "radio", "cockpit", "aerodrome", "tower",
                                         "atis", "volmet", "vfr", "ifr")):
        return None
    return {
        "title": title.removeprefix("File:"), "description": description, "artist": artist,
        "license": license_name, "licenseUrl": meta(info, "LicenseUrl"), "mime": mime,
        "size": size, "sourcePage": info.get("descriptionurl") or
        ("https://commons.wikimedia.org/wiki/" + title.replace(" ", "_")),
        "downloadUrl": info.get("url"),
    }

def collect_pages(params):
    data = request_json(params)
    return data.get("query", {}).get("pages", [])

def main():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    old = json.loads(CATALOG.read_text("utf-8")) if CATALOG.exists() else {"items": []}
    items = old.get("items", [])
    known = {x.get("sourcePage") for x in items}
    candidates, seen_titles = [], set()
    common = {
        "action": "query", "format": "json", "formatversion": "2",
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "iiextmetadatafilter": "LicenseShortName|Artist|Credit|LicenseUrl|AttributionRequired|ImageDescription",
        "maxlag": "5",
    }
    for category in CATEGORIES:
        params = dict(common, generator="categorymembers", gcmtitle=category,
                      gcmnamespace="6", gcmlimit="50")
        for page in collect_pages(params):
            title = page.get("title")
            if title and title not in seen_titles:
                seen_titles.add(title)
                candidates.append(page)
        time.sleep(3)
    for query in SEARCHES:
        params = dict(common, generator="search", gsrsearch=query,
                      gsrnamespace="6", gsrlimit="25")
        for page in collect_pages(params):
            title = page.get("title")
            if title and title not in seen_titles:
                seen_titles.add(title)
                candidates.append(page)
        time.sleep(3)
    added = 0
    for page in candidates:
        if len(items) >= MAX_ITEMS:
            break
        item = candidate_from_page(page)
        if not item or item["sourcePage"] in known:
            continue
        try:
            ext = Path(item["title"]).suffix.lower()
            digest = hashlib.sha256(item["title"].encode("utf-8")).hexdigest()[:16]
            filename = f"commons-{digest}{ext}"
            target = AUDIO_DIR / filename
            req = Request(item["downloadUrl"], headers={"User-Agent": USER_AGENT})
            with urlopen(req, timeout=75) as response:
                content_type = response.headers.get_content_type().lower()
                payload = response.read(MAX_BYTES + 1)
            if len(payload) > MAX_BYTES or content_type not in ALLOWED_MIME:
                print(f"Skip unexpected/oversize media: {item['title']}")
                continue
            target.write_bytes(payload)
            item.pop("downloadUrl", None)
            item.update({
                "id": "commons-" + digest, "file": "audio/library/" + filename,
                "attribution": f'{item["title"]} — {item["artist"]} — {item["license"]}. Source: {item["sourcePage"]}',
            })
            items.append(item)
            known.add(item["sourcePage"])
            added += 1
            print(f'Added {item["title"]} ({item["license"]})')
            time.sleep(3)
        except Exception as exc:
            print(f'Skip {item["title"]}: {exc}', file=sys.stderr)
            time.sleep(5)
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
