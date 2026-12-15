"""Offline self-tests. Run: python3 tests/self_test.py
No network access is made."""
import copy
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_prices
import lifecycle
from common import monthly_cost_cny

failures = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


data = json.loads((ROOT / "data/prices.json").read_text(encoding="utf-8"))
rate = data["exchange_rate_cny_per_usd"]
by_id = {p["id"]: p for p in data["platforms"]}
check("9 platforms", len(data["platforms"]) == 9)
check("rate is labelled 7.2", rate == 7.2)

# Cost scenario: 9M input + 0.75M output tokens/month.
expected = {"dagon-inference": 8.55, "lutheos": 8.64, "refuseless": 9.18,
            "abliterator-openscale": 10.21, "commentllm": 12.85,
            "experiential-labs": 19.44, "openuncensored": 28.51,
            "venice-nanogpt": 28.51, "morse": 40.50}
for pid, want in expected.items():
    got = round(monthly_cost_cny(by_id[pid], rate), 2)
    check(f"monthly cost {pid} = {want} (got {got})", got == want)

by_output = sorted(data["platforms"], key=lambda p: p["output_usd_per_1m"])
check("output-price sort puts Refuseless first", by_output[0]["id"] == "refuseless")
check("Refuseless cheapest card-payable",
      min((p for p in data["platforms"] if p["card_accepted"]),
          key=lambda p: p["output_usd_per_1m"])["id"] == "refuseless")
by_cost = sorted(data["platforms"], key=lambda p: monthly_cost_cny(p, rate))
check("monthly-cost order Dagon < Lutheos < Refuseless",
      [p["id"] for p in by_cost[:3]] == ["dagon-inference", "lutheos", "refuseless"])
check("only Refuseless has a configured price source",
      all(not p.get("price_api_url") and not p.get("price_page_url")
          for p in data["platforms"] if p["id"] != "refuseless"))
check("websites only where verified against the platform's own pages",
      {p["id"] for p in data["platforms"] if p.get("website")} ==
      {"refuseless", "dagon-inference", "lutheos", "commentllm",
       "openuncensored", "morse"})

# Parser rules.
check("parse JSON keys", fetch_prices.parse_prices(
    '{"input_price": 0.11, "output_price": 0.38}') == (0.11, 0.38))
check("parse labelled text", fetch_prices.parse_prices(
    "Input 0.11 / 1M tokens, Output 0.38 / 1M tokens") == (0.11, 0.38))
check("parse per-token strings", fetch_prices.parse_prices(
    '{"prompt": "0.00000011", "completion": "0.00000038"}') == (0.11, 0.38))
check("parse rejects junk", fetch_prices.parse_prices('{"id":"model-x","context":1000000}') is None)
check("parse with model_id picks that model's price, not the first in the page",
      fetch_prices.parse_prices(
          '{"id":"other-model","input_price":9.9,"output_price":9.9}'
          + "x" * 3000
          + '{"id":"deepseek-v4.1-flash-abliterated","input_price":0.11,"output_price":0.38}',
          "deepseek-v4.1-flash-abliterated") == (0.11, 0.38))
check("parse with absent model_id returns None (old price kept)",
      fetch_prices.parse_prices('{"input_price": 0.11, "output_price": 0.38}',
                               "deepseek-v4.1-flash-abliterated") is None)
check("403 is blocked/inconclusive", fetch_prices.classify_http_error(403) == "blocked_inconclusive")
check("500 is a failure", fetch_prices.classify_http_error(500) == "fetch_failed")

# Lifecycle simulation.
d0 = date(2027, 1, 1)
st = {"mode": "trial", "trial_start": None, "run_log": []}
check("trial day 0 initialises and updates", lifecycle.decide(st, d0) == "run_update"
      and st["trial_start"] == d0.isoformat())
check("trial day 6 still updates", lifecycle.decide(st, d0 + timedelta(days=6)) == "run_update")
check("trial day 7 creates ask issue", lifecycle.decide(st, d0 + timedelta(days=7)) == "create_issue")
st["mode"], st["awaiting_since"] = "awaiting_reply", (d0 + timedelta(days=7)).isoformat()
check("awaiting day 6 waits", lifecycle.decide(st, d0 + timedelta(days=13)) == "skip_awaiting_reply")
check("awaiting day 7 times out", lifecycle.decide(st, d0 + timedelta(days=14)) == "timeout_disable")

st2 = copy.deepcopy(st)
check("non-owner reply ignored",
      lifecycle.handle_reply(st2, "继续", "someone-else", "owner", d0) is None
      and st2["mode"] == "awaiting_reply")
check("owner 继续 -> formal",
      lifecycle.handle_reply(st2, "继续", "owner", "owner", d0) == "formal")
st2["last_update"] = d0.isoformat()
check("formal waits 7 days", lifecycle.decide(st2, d0 + timedelta(days=6)) == "skip_formal_wait")
check("formal runs on day 7", lifecycle.decide(st2, d0 + timedelta(days=7)) == "run_update")
st3 = copy.deepcopy(st)
check("owner 停止 -> disabled",
      lifecycle.handle_reply(st3, "停止", "owner", "owner", d0) == "disabled")
check("disabled gate skips", lifecycle.decide(st3, d0) == "skip_disabled")
body = lifecycle.issue_body({"trial_start": "2027-01-01", "last_update": "2027-01-07",
                             "run_log": [{"action": "run_update"}]})
check("issue body explains 继续/停止 and timeout",
      "继续" in body and "停止" in body and "7 天内不回复" in body)

print()
if failures:
    print(f"{len(failures)} FAILURES: {failures}")
    sys.exit(1)
print("ALL SELF-TESTS PASSED")
