import json
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PORTAL_DIR = ROOT_DIR / "company" / "growth" / "portal"
SITEMAP_PATH = PORTAL_DIR / "sitemap.xml"
HOST = "itsolutions-global.vercel.app"


def find_indexnow_key() -> str:
    for p in PORTAL_DIR.glob("*.txt"):
        if re.fullmatch(r"[0-9a-f]{32}", p.stem):
            return p.read_text(encoding="utf-8").strip()
    raise FileNotFoundError("No 32-char hex IndexNow key .txt file found in portal dir.")


def collect_urls() -> list[str]:
    urls: list[str] = []
    tree = ET.parse(SITEMAP_PATH)
    for elem in tree.getroot().iter():
        if elem.tag.endswith("loc") and elem.text:
            u = elem.text.strip()
            if u.endswith(".html"):
                u = u[:-5]
            urls.append(u)
    urls.extend([
        f"https://{HOST}/",
        f"https://{HOST}/solutions",
    ])
    seen = set()
    deduped = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            deduped.append(u)
    return deduped


def main() -> int:
    key = find_indexnow_key()
    url_list = collect_urls()
    payload = json.dumps({
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": url_list,
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.getcode()
            body = resp.read().decode("utf-8", errors="replace")
            print(f"IndexNow HTTP {status} | URLs submitted: {len(url_list)} | Body: {body}")
            return 0 if status in (200, 202) else 1
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        print(f"IndexNow HTTP Error {e.code}: {err_body}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
