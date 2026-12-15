"""Daily gate + update orchestrator, called by GitHub Actions.

Usage:
  python3 scripts/update.py [--force] [--today YYYY-MM-DD]
                            [--issue-body-out PATH]
  python3 scripts/update.py --set-issue-number N
  python3 scripts/update.py --reply-body TEXT --actor LOGIN --owner LOGIN

Writes create_issue / disable_workflows / changed to $GITHUB_OUTPUT when
present. Every real update refreshes data/last_checked.json, so formal
mode always produces a genuine weekly commit (this also keeps GitHub
from auto-disabling the schedule after 60 days of inactivity).
"""
import argparse
import os
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_links
import fetch_prices
import lifecycle
import render
from common import load_json, save_json


def gh_output(**kv):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            for k, v in kv.items():
                f.write(f"{k}={str(v).lower() if isinstance(v, bool) else v}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="manual run: update now")
    ap.add_argument("--today", default=None)
    ap.add_argument("--issue-body-out", default=None)
    ap.add_argument("--set-issue-number", type=int, default=None)
    ap.add_argument("--reply-body", default=None)
    ap.add_argument("--actor", default=None)
    ap.add_argument("--owner", default=None)
    args = ap.parse_args()
    today = date.fromisoformat(args.today) if args.today else date.today()
    state = load_json("data/state.json")

    if args.set_issue_number is not None:
        state["issue_number"] = args.set_issue_number
        save_json("data/state.json", state)
        print(f"recorded issue #{args.set_issue_number}")
        return

    if args.reply_body is not None:
        new_mode = lifecycle.handle_reply(state, args.reply_body, args.actor, args.owner, today)
        if new_mode is None:
            print("reply ignored (not the owner, or no 继续/停止 keyword)")
            gh_output(handled=False)
            return
        state.setdefault("run_log", []).append(
            {"date": today.isoformat(), "action": f"owner_reply_{new_mode}"})
        save_json("data/state.json", state)
        print(f"owner reply applied: mode={new_mode}")
        gh_output(handled=True, mode=new_mode)
        return

    action = lifecycle.decide(state, today, force=args.force)
    print(f"gate decision: mode={state.get('mode')} action={action} today={today}")
    gh_output(create_issue=False, disable_workflows=False, action=action)

    if action.startswith("skip"):
        save_json("data/state.json", state)
        return

    if action == "timeout_disable":
        state["mode"] = "disabled"
        state["awaiting_since"] = None
        state.setdefault("run_log", []).append(
            {"date": today.isoformat(), "action": "timeout_disable"})
        save_json("data/state.json", state)
        gh_output(disable_workflows=True)
        print("no owner reply within 7 days: automation disabled")
        return

    if action == "create_issue":
        last = load_json("data/last_checked.json")
        body = lifecycle.issue_body(state, last.get("platforms"), last.get("links"))
        if args.issue_body_out:
            Path(args.issue_body_out).write_text(body, encoding="utf-8")
        state["mode"] = "awaiting_reply"
        state["awaiting_since"] = today.isoformat()
        state.setdefault("run_log", []).append(
            {"date": today.isoformat(), "action": "create_issue"})
        save_json("data/state.json", state)
        gh_output(create_issue=True, issue_title=lifecycle.ISSUE_TITLE)
        print("trial week finished: ask Issue requested")
        return

    # run_update
    price_report = fetch_prices.run(today)
    link_report = check_links.run()
    render.main()
    save_json("data/last_checked.json", {
        "last_run": today.isoformat(),
        "note": "Refreshed on every real run. Platforms without a configured "
                "source keep their original checked date in prices.json.",
        "platforms": price_report,
        "links": link_report,
    })
    state["last_update"] = today.isoformat()
    log = state.setdefault("run_log", [])
    log.append({"date": today.isoformat(), "action": "run_update",
                "platforms": {k: v.get("status") for k, v in price_report.items()}})
    state["run_log"] = log[-30:]
    save_json("data/state.json", state)
    print("update complete")


if __name__ == "__main__":
    main()
