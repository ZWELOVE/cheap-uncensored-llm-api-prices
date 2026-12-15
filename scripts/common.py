"""Shared helpers. Python standard library only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = "[我的邀请链接]"


def load_json(rel):
    with open(ROOT / rel, encoding="utf-8") as f:
        return json.load(f)


def save_json(rel, data):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def monthly_cost_cny(platform, rate):
    """SillyTavern scenario: 6000 input + 500 output tokens/turn,
    50 turns/day, 30 days -> 9M input + 0.75M output tokens/month."""
    usd = 9.0 * platform["input_usd_per_1m"] + 0.75 * platform["output_usd_per_1m"]
    return usd * rate
