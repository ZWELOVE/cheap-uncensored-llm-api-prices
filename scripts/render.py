"""Render price/cost tables and the referral link from config.json +
data/prices.json into the Markdown docs, between BEGIN/END markers.

Usage: python3 scripts/render.py
Standard library only. Safe to run repeatedly (idempotent).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, PLACEHOLDER, load_json, monthly_cost_cny


def status_en(p):
    if p.get("consecutive_failure_weeks", 0) >= 4:
        return "Possibly discontinued (fetch failed 4+ weeks)"
    if not p.get("price_api_url") and not p.get("price_page_url"):
        return "No auto price source configured"
    return "Auto-check configured"


def status_zh(p):
    if p.get("consecutive_failure_weeks", 0) >= 4:
        return "可能已停服（连续抓取失败 4 周以上）"
    if not p.get("price_api_url") and not p.get("price_page_url"):
        return "未配置自动抓价源"
    return "已配置自动核查"


def referral_md(link, lang):
    if link == PLACEHOLDER or not link.startswith("http"):
        shown = PLACEHOLDER
    else:
        shown = f"[Refuseless 邀请链接 / referral link]({link})" if lang == "zh" else f"[Refuseless referral link]({link})"
    if lang == "zh":
        return (f"> **邀请链接披露**：{shown} 是维护者的 Refuseless 邀请链接。"
                "通过它注册并累计充值达到官网提示的门槛，你可获赠送额度（2026-12-15 实测注册弹窗为累计约 144 元送约 36 元，与邀请页约 72 元的说法不一致，以注册时页面提示为准）；"
                "维护者可得约 36 元佣金。不通过邀请链接注册价格不变，只是没有赠送。")
    return (f"> **Referral disclosure**: {shown} is the maintainer's Refuseless referral link. "
            "If you sign up through it and reach the top-up threshold shown on the site, you receive bonus credit (on 2026-12-15 the signup popup showed about CNY 144 in total for about CNY 36 bonus, which differs from the about CNY 72 figure on the referral page; the popup at signup governs) and about CNY 36 "
            "in bonus credit and the maintainer earns about CNY 36. Prices are the same without it; "
            "you just miss the bonus.")


ALIPAY_BADGE = "![Alipay](https://img.shields.io/badge/Alipay-1677FF?style=flat-square&logo=alipay&logoColor=white)"
WECHAT_BADGE = "![WeChat Pay](https://img.shields.io/badge/WeChat_Pay-07C160?style=flat-square&logo=wechat&logoColor=white)"

def alipay_wechat_cell(p, lang):
    s = p.get("alipay_wechat", "unknown")
    if s == "yes":
        return f"{ALIPAY_BADGE} {WECHAT_BADGE}"
    if s == "alipay":
        return ALIPAY_BADGE
    if s == "wechat":
        return WECHAT_BADGE
    if s == "no":
        return "❌" if lang == "zh" else "❌ No"
    return "⚠️ 未核实" if lang == "zh" else "⚠️ Unverified"

def payment_icons(payment_text):
    icons = ""
    low = payment_text.lower()
    if any(k in low for k in ("card", "visa", "mastercard", "卡")):
        icons += "💳 "
    if any(k in low for k in ("crypto", "加密货币", "usdc")):
        icons += "🪙 "
    return icons


def price_table_en(data, link):
    rate = data["exchange_rate_cny_per_usd"]
    rows = sorted(data["platforms"], key=lambda p: p["output_usd_per_1m"])
    out = ["Sorted by **output price** (the main cost driver for roleplay). "
           "Refuseless is first on this basis and is also the cheapest card-payable option; "
           "the two crypto-only platforms are cheaper on monthly cost (see the SillyTavern guide).",
           "",
           "| Platform | Input (USD / 1M) | Output (USD / 1M) | Input (CNY / 1M) | Output (CNY / 1M) | Payment | Alipay / WeChat Pay | Min. top-up | Last checked | Status | Notes |",
           "|---|---:|---:|---:|---:|---|---|---|---|---|---|"]
    for p in rows:
        name = p["name"]
        if p.get("website") and p["id"] != "refuseless":
            name = f"[{name}]({p['website']})"
        if p["id"] == "refuseless" and link.startswith("http"):
            name = f"[{name} (referral link)]({link})"
        elif p["id"] == "refuseless":
            name = f"{name} ({PLACEHOLDER})"
        out.append(
            f"| {name} | {p['input_usd_per_1m']:.3f} | {p['output_usd_per_1m']:.3f} "
            f"| {p['input_usd_per_1m']*rate:.2f} | {p['output_usd_per_1m']*rate:.2f} "
            f"| {payment_icons(p['payment_en'])}{p['payment_en']} | {alipay_wechat_cell(p, 'en')} | {p['min_topup_en']} | {p['last_checked']} "
            f"| {status_en(p)} | {p['notes_en']} |")
    return "\n".join(out)


def price_table_zh(data, link):
    rate = data["exchange_rate_cny_per_usd"]
    rows = sorted(data["platforms"], key=lambda p: p["output_usd_per_1m"])
    out = ["按**输出价**排序（角色扮演的主要成本项）。Refuseless 在这个口径下排第一，"
           "也是能用卡付的里面最便宜的；但按酒馆月成本算，两家仅加密货币的平台更低，见酒馆章节，排序没有为邀请链接改动。",
           "",
           "| 平台 | 输入（元/百万） | 输出（元/百万） | 输入（美元/百万） | 输出（美元/百万） | 付款方式 | 支付宝 / 微信 | 最低充值 | 上次核查 | 状态 | 备注 |",
           "|---|---:|---:|---:|---:|---|---|---|---|---|---|"]
    for p in rows:
        name = p["name"]
        if p.get("website") and p["id"] != "refuseless":
            name = f"[{name}]({p['website']})"
        if p["id"] == "refuseless" and link.startswith("http"):
            name = f"[{name}（邀请链接）]({link})"
        elif p["id"] == "refuseless":
            name = f"{name}（{PLACEHOLDER}）"
        out.append(
            f"| {name} | {p['input_usd_per_1m']*rate:.2f} | {p['output_usd_per_1m']*rate:.2f} "
            f"| {p['input_usd_per_1m']:.3f} | {p['output_usd_per_1m']:.3f} "
            f"| {payment_icons(p['payment_zh'])}{p['payment_zh']} | {alipay_wechat_cell(p, 'zh')} | {p['min_topup_zh']} | {p['last_checked']} "
            f"| {status_zh(p)} | {p['notes_zh']} |")
    return "\n".join(out)


def cost_table(data, lang):
    rate = data["exchange_rate_cny_per_usd"]
    rows = sorted(data["platforms"], key=lambda p: monthly_cost_cny(p, rate))
    if lang == "zh":
        out = ["| 排名 | 平台 | 月成本（元） | 付款方式 | 备注 |", "|---:|---|---:|---|---|"]
        for i, p in enumerate(rows, 1):
            out.append(f"| {i} | {p['name']} | {monthly_cost_cny(p, rate):.2f} | {payment_icons(p['payment_zh'])}{p['payment_zh']} {alipay_wechat_cell(p, 'zh')} | {p['notes_zh']} |")
    else:
        out = ["| Rank | Platform | Monthly cost (CNY) | Payment | Notes |", "|---:|---|---:|---|---|"]
        for i, p in enumerate(rows, 1):
            out.append(f"| {i} | {p['name']} | {monthly_cost_cny(p, rate):.2f} | {payment_icons(p['payment_en'])}{p['payment_en']} {alipay_wechat_cell(p, 'en')} | {p['notes_en']} |")
    return "\n".join(out)


def replace_section(text, marker, body):
    pattern = re.compile(
        r"(<!-- BEGIN:" + re.escape(marker) + r" -->).*?(<!-- END:" + re.escape(marker) + r" -->)",
        re.S)
    if not pattern.search(text):
        return text, False
    return pattern.sub(lambda m: m.group(1) + "\n" + body + "\n" + m.group(2), text), True


def main():
    config = load_json("config.json")
    link = config.get("referral_link", PLACEHOLDER)
    if link == PLACEHOLDER:
        print("WARNING: referral_link is still the placeholder [我的邀请链接]. "
              "Fill config.json with the real referral link before publishing.")
    data = load_json("data/prices.json")
    sections = {
        "price-table-en": price_table_en(data, link),
        "price-table-zh": price_table_zh(data, link),
        "cost-table-en": cost_table(data, "en"),
        "cost-table-zh": cost_table(data, "zh"),
        "referral-en": referral_md(link, "en"),
        "referral-zh": referral_md(link, "zh"),
    }
    targets = ["README.md", "README.zh-CN.md", "docs/sillytavern.md",
               "docs/sillytavern.zh-CN.md", "docs/promotion.md"]
    for rel in targets:
        path = ROOT / rel
        if not path.exists():
            print(f"skip (missing): {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        changed = []
        for marker, body in sections.items():
            text, ok = replace_section(text, marker, body)
            if ok:
                changed.append(marker)
        path.write_text(text, encoding="utf-8")
        print(f"rendered {rel}: {', '.join(changed) or 'no markers'}")


if __name__ == "__main__":
    main()
