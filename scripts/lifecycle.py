"""Trial / formal / disabled state machine.

The cron schedule itself never changes (daily). This gate decides what a
daily trigger actually does:
- trial (first 7 days): update every day
- trial day 7 reached: create the ask Issue once, switch to awaiting_reply
- awaiting_reply: only the timeout check runs; 7 days without an owner
  reply disables automation
- formal: update only if the last update was 7+ days ago
- disabled: do nothing
Only the repository owner's Issue comment can switch modes (enforced in
the workflow condition and re-checked in handle_reply).
"""
from datetime import date, timedelta

TRIAL_DAYS = 7
REPLY_WINDOW_DAYS = 7
FORMAL_INTERVAL_DAYS = 7
ISSUE_TITLE = "试运行一周结束，是否继续自动化"


def _d(s):
    return date.fromisoformat(s) if s else None


def decide(state, today, force=False):
    """Return an action string; may initialise trial_start in state."""
    mode = state.get("mode", "trial")
    if mode == "disabled":
        return "run_update" if force else "skip_disabled"
    if mode == "awaiting_reply":
        since = _d(state.get("awaiting_since"))
        if since and today - since >= timedelta(days=REPLY_WINDOW_DAYS):
            return "timeout_disable"
        return "run_update" if force else "skip_awaiting_reply"
    if mode == "formal":
        last = _d(state.get("last_update"))
        if force or last is None or today - last >= timedelta(days=FORMAL_INTERVAL_DAYS):
            return "run_update"
        return "skip_formal_wait"
    # trial
    if not state.get("trial_start"):
        state["trial_start"] = today.isoformat()
        return "run_update"
    start = _d(state["trial_start"])
    if today - start >= timedelta(days=TRIAL_DAYS):
        return "create_issue"
    return "run_update"


def handle_reply(state, body, actor, owner, today):
    """Apply an owner reply. Returns the new mode or None if ignored."""
    if not actor or not owner or actor != owner:
        return None
    text = (body or "").strip()
    if "继续" in text or text.lower() == "continue":
        state["mode"] = "formal"
        state["awaiting_since"] = None
        return "formal"
    if "停止" in text or text.lower() == "stop":
        state["mode"] = "disabled"
        state["awaiting_since"] = None
        return "disabled"
    return None


def issue_body(state, price_report=None, link_report=None):
    log = state.get("run_log", [])
    ok = sum(1 for r in log if r.get("action") == "run_update")
    lines = [
        "自动化已试运行一周（试运行期每天抓价更新）。",
        "",
        f"- 试运行起始：{state.get('trial_start')}",
        f"- 期间完成更新运行：{ok} 次",
        f"- 最近一次更新：{state.get('last_update')}",
    ]
    if price_report:
        lines.append("- 各平台抓价状态：" + "；".join(
            f"{k}={v.get('status')}" for k, v in price_report.items()))
    if link_report:
        lines.append("- 链接健康状态：" + "；".join(
            f"{k}={v.get('status')}" for k, v in link_report.items()))
    lines += [
        "",
        "（仓库访问量需要额外令牌才能读取，本项目不要求配置，故此处不汇总。）",
        "",
        "## 请回复两个字",
        "",
        "- 回复「继续」：切换为正式模式，每 7 天自动更新一次。",
        "- 回复「停止」：停用自动化，仓库内容保留、不再更新。",
        "- 7 天内不回复：自动停用，效果同「停止」。",
        "",
        "只有仓库所有者本人的评论有效，其他人的评论会被忽略。",
    ]
    return "\n".join(lines) + "\n"
