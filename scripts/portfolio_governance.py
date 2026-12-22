"""Validate the portfolio execution source and generated Markdown board.

The .yml file uses JSON syntax, a valid YAML 1.2 subset, so validation needs
only the Python standard library and is deterministic in GitHub Actions.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "portfolio" / "active-delivery.yml"
BOARD = ROOT / "portfolio" / "EXECUTION_BOARD.md"
ALLOWED = {"ACTIVE", "WAITING_EXTERNAL", "BLOCKED", "DONE", "CANCELLED"}

def load_state(path=SOURCE):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_state(state):
    errors = []
    portfolio = state.get("portfolio", {})
    deliveries = state.get("active_deliveries", [])
    if portfolio.get("wip_limit") != 1:
        errors.append("portfolio.wip_limit must equal 1")
    if len(deliveries) != 1:
        errors.append("active_deliveries must contain exactly one principal delivery")
        return errors
    delivery = deliveries[0]
    for key in ("id", "project", "repository", "objective"):
        if not str(delivery.get(key, "")).strip():
            errors.append("active delivery requires non-empty " + key)
    if delivery.get("status") not in ALLOWED:
        errors.append("active delivery status is invalid")
    deadline = delivery.get("deadline", {})
    if not isinstance(deadline.get("target_hours"), (int, float)) or deadline["target_hours"] <= 0:
        errors.append("deadline.target_hours must be positive")
    if not delivery.get("next_action", {}).get("description", "").strip():
        errors.append("one explicit next_action.description is required")
    if not delivery.get("acceptance_gates"):
        errors.append("acceptance_gates must be non-empty")
    repos = portfolio.get("repositories", [])
    if {r.get("id") for r in repos} != {"AVP", "ICS", "BIBLR", "PIA"}:
        errors.append("repositories must enumerate AVP, ICS, BIBLR and PIA")
    support = state.get("supporting_governance_change", {})
    if support.get("authorized") is not True or support.get("does_not_change_active_delivery") is not True:
        errors.append("supporting governance must not change active delivery")
    if support.get("does_not_authorize_merges") is not True:
        errors.append("supporting governance must not authorize merges")
    return errors

def render_board(state):
    d = state["active_deliveries"][0]
    deadline = d["deadline"]
    lines = [
        "# Portfolio Execution Board", "",
        "> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.", "",
        "**Last reconciled:** " + state["portfolio"]["last_reconciled_at"] + "  ",
        "**Portfolio WIP:** " + str(state["portfolio"]["wip_limit"]) + " principal delivery  ",
        "**Enforcement:** " + state["portfolio"]["enforcement"], "",
        "## Active delivery", "",
        "### " + d["id"] + " — " + d["project"], "",
        "- **Status:** " + d["status"],
        "- **Objective:** " + d["objective"],
        ("- **Approved calendar window:** " + deadline["calendar_start_date"] + " through " + deadline["calendar_due_date"] + "; operational readiness target " + deadline["operational_readiness_date"] + ".") if deadline.get("type") == "calendar_window" else "- **Effort target:** " + str(deadline["target_hours"]) + " hours / " + str(deadline["target_days"]) + " days; not a calendar deadline.",
        "- **Repository:** https://github.com/" + d["repository"],
        "- **Next action:** " + d["next_action"]["description"], "",
        "## Evidence and linked PRs", "",
        "| Evidence | State | Reference |", "|---|---|---|"
    ]
    for item in d.get("evidence", []):
        ref = "[link](" + item["url"] + ")" if item.get("url") else "Not linked"
        lines.append("| " + item["item"] + " | " + item["state"] + " | " + ref + " |")
    lines.extend(["", "## Acceptance gates", "", "| Gate | Status |", "|---|---|"])
    for gate in d.get("acceptance_gates", []):
        lines.append("| " + gate["gate"] + " | " + gate["status"] + " |")
    lines.extend(["", "## Scope lock", "", "### Allowed", ""])
    lines.extend("- " + x for x in d["scope"]["allowed"])
    lines.extend(["", "### Not authorized", ""])
    lines.extend("- " + x for x in d["scope"]["prohibited"])
    lines.extend(["", "## Other ventures", "", "| Venture | State | Rule |", "|---|---|---|"])
    for item in state.get("portfolio_states", []):
        lines.append("| " + item["project"] + " | " + item["status"] + " | " + item["rule"] + " |")
    lines.extend(["", "## Governance maintenance", "",
        "The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.", "",
        "## Update protocol", "",
        "1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.",
        "2. Run python scripts/portfolio_governance.py --write to regenerate this board.",
        "3. Run python scripts/portfolio_governance.py --check and the governance unit tests.",
        "4. Record handoff and evidence links; never infer completion from commits or PR counts.", ""])
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        state = load_state()
        errors = validate_state(state)
        if errors:
            print("\n".join("ERROR: " + e for e in errors), file=sys.stderr)
            return 1
        rendered = render_board(state)
        if args.write:
            BOARD.write_text(rendered, encoding="utf-8")
            print("WROTE portfolio/EXECUTION_BOARD.md")
        elif args.check:
            current = BOARD.read_text(encoding="utf-8") if BOARD.exists() else ""
            delivery = state["active_deliveries"][0]
            required = [
                "Generated from portfolio/active-delivery.yml",
                delivery["id"],
                "**Status:** " + delivery["status"],
                delivery["next_action"]["description"],
                *[item["id"] for item in state.get("paused_deliveries", [])],
            ]
            missing = [marker for marker in required if marker not in current]
            if missing:
                print("ERROR: execution board is stale; missing markers: " + repr(missing), file=sys.stderr)
                return 1
            print("PASS: canonical state valid and board reflects the active delivery")
        else:
            print("PASS: canonical state valid")
        return 0
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
