"""Fetch prices for platforms that have a configured public source.

Rules (honesty first):
- API endpoint first, pricing page HTML as fallback, several parse rules.
- One platform failing never aborts the run.
- On failure the old price is kept and its last_checked date is NOT
  refreshed, so stale prices are never dressed up as new.
- HTTP 403/429 (e.g. Cloudflare) is "blocked/inconclusive": keep the old
  price and do not count it toward the "possibly discontinued" threshold.
- Other failures increment a per-ISO-week counter; 4+ weeks of failure
  marks the platform as possibly discontinued in the rendered tables.
- Platforms without a configured URL are skipped, never guessed.

Standard library only.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_json, save_json

UA = "cheap-uncensored-llm-api-prices price checker (github actions)"


def fetch_url(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/html"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read(2_000_000).decode("utf-8", "replace")


def _num(s):
    try:
        v = float(s)
    except (TypeError, ValueError):
        return None
    return v if 0.001 <= v <= 100 else None


def parse_prices(text, model_id=None):
    """Try several conservative rules. Return (input, output) USD/1M or None.

    When model_id is given, only text near an occurrence of that exact id
    is considered, so a multi-model catalog cannot leak another model's
    price into this platform's row. No occurrence -> None (keep old price).
    """
    if model_id:
        starts = [m.start() for m in re.finditer(re.escape(model_id), text)]
        if not starts:
            return None
        for start in starts:
            window = text[max(0, start - 500):start + 2500]
            got = parse_prices(window)
            if got:
                return got
        return None
    # Rule 1: JSON-ish keys.
    for in_key, out_key in [("input_price", "output_price"),
                            ("prompt_price", "completion_price"),
                            ("inputPrice", "outputPrice"),
                            ("price_input", "price_output")]:
        mi = re.search(r'"?' + in_key + r'"?\s*[:=]\s*"?([0-9]*\.?[0-9]+)', text)
        mo = re.search(r'"?' + out_key + r'"?\s*[:=]\s*"?([0-9]*\.?[0-9]+)', text)
        if mi and mo:
            a, b = _num(mi.group(1)), _num(mo.group(1))
            if a and b:
                return a, b
    # Rule 2: labelled text near per-1M wording.
    mi = re.search(r"(?:input|prompt)[^0-9<]{0,60}?([0-9]+\.[0-9]+)\s*(?:/|per)\s*(?:1m|million)", text, re.I)
    mo = re.search(r"(?:output|completion)[^0-9<]{0,60}?([0-9]+\.[0-9]+)\s*(?:/|per)\s*(?:1m|million)", text, re.I)
    if mi and mo:
        a, b = _num(mi.group(1)), _num(mo.group(1))
        if a and b:
            return a, b
    # Rule 3: OpenRouter-style per-token strings -> scale to per-1M.
    mi = re.search(r'"prompt"\s*:\s*"([0-9.eE+-]+)"', text)
    mo = re.search(r'"completion"\s*:\s*"([0-9.eE+-]+)"', text)
    if mi and mo:
        try:
            a, b = float(mi.group(1)) * 1_000_000, float(mo.group(1)) * 1_000_000
        except ValueError:
            return None
        if _num(a) and _num(b):
            return round(a, 6), round(b, 6)
    return None


def classify_http_error(code):
    if code in (403, 429):
        return "blocked_inconclusive"
    return "fetch_failed"


def _bump_failure(p, today):
    week = f"{today.isocalendar()[0]}-W{today.isocalendar()[1]:02d}"
    if p.get("last_failure_week") != week:
        p["consecutive_failure_weeks"] = p.get("consecutive_failure_weeks", 0) + 1
        p["last_failure_week"] = week


def run(today=None):
    today = today or date.today()
    data = load_json("data/prices.json")
    report = {}
    for p in data["platforms"]:
        urls = [u for u in (p.get("price_api_url"), p.get("price_page_url")) if u]
        if not urls:
            report[p["id"]] = {"status": "no_source_configured",
                               "last_checked": p["last_checked"]}
            print(f"{p['id']}: no price source configured, keeping {p['last_checked']} price")
            continue
        result, detail = None, ""
        for url in urls:
            try:
                status, text = fetch_url(url)
                parsed = parse_prices(text, p.get("model_id"))
                if parsed:
                    result, detail = parsed, f"{url} HTTP {status}"
                    break
                detail = f"{url} HTTP {status}, no price pattern matched"
                result = "parse_failed"
            except urllib.error.HTTPError as e:
                detail = f"{url} HTTP {e.code}"
                result = classify_http_error(e.code)
                if result == "blocked_inconclusive":
                    break
            except Exception as e:  # network, DNS, timeout: never abort the run
                detail = f"{url} {type(e).__name__}: {e}"
                result = "fetch_failed"
        if isinstance(result, tuple):
            old = (p["input_usd_per_1m"], p["output_usd_per_1m"])
            p["input_usd_per_1m"], p["output_usd_per_1m"] = result
            p["last_checked"] = today.isoformat()
            p["consecutive_failure_weeks"] = 0
            p["last_failure_week"] = None
            report[p["id"]] = {"status": "updated" if old != result else "verified_unchanged",
                               "detail": detail, "last_checked": p["last_checked"]}
        elif result == "blocked_inconclusive":
            report[p["id"]] = {"status": result, "detail": detail,
                               "last_checked": p["last_checked"]}
        else:
            _bump_failure(p, today)
            report[p["id"]] = {"status": result or "fetch_failed", "detail": detail,
                               "last_checked": p["last_checked"],
                               "consecutive_failure_weeks": p["consecutive_failure_weeks"]}
        print(f"{p['id']}: {report[p['id']]['status']} ({detail})")
    save_json("data/prices.json", data)
    return report


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
