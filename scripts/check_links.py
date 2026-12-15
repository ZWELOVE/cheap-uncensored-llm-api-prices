"""Health-check configured platform URLs only. Unconfigured platforms are
reported as such; URLs are never invented. Standard library only."""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_json
from fetch_prices import UA, classify_http_error


def check(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            resp.read(4096)
            return {"status": "ok", "http": resp.status}
    except urllib.error.HTTPError as e:
        return {"status": classify_http_error(e.code), "http": e.code}
    except Exception as e:
        return {"status": "unreachable", "detail": f"{type(e).__name__}: {e}"}


def run():
    data = load_json("data/prices.json")
    report = {}
    for p in data["platforms"]:
        url = p.get("website") or p.get("price_page_url") or p.get("price_api_url")
        if not url:
            report[p["id"]] = {"status": "no_url_configured"}
        else:
            report[p["id"]] = {"url": url, **check(url)}
        print(f"{p['id']}: {report[p['id']]['status']}")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
