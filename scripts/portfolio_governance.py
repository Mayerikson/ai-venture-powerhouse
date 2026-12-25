"""Validate the portfolio execution source and generated Markdown board.

The .yml file uses JSON syntax, a valid YAML 1.2 subset, so validation needs
only the Python standard library and is deterministic in GitHub Actions.
"""
from __future__ import annotations
import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "portfolio" / "active-delivery.yml"
BOARD = ROOT / "portfolio" / "EXECUTION_BOARD.md"
ALLOWED = {"ACTIVE", "WAITING_EXTERNAL", "BLOCKED", "DONE", "CANCELLED"}
IDLE = {"PAUSED_NOT_ACTIVE", "FROZEN_NOT_ACTIVE", "GOVERNANCE_CONTROL_PLANE"}

def load_state(path=SOURCE):
    return json.loads(Path(path).read_text(encoding="utf-8"))

OCCUPIED = {"ACTIVE", "WAITING_EXTERNAL", "BLOCKED"}

def validate_reinvestment(previous, current):
    """Compare trusted base with proposed state; records are not authentication."""
    old, new = previous["active_deliveries"][0], current["active_deliveries"][0]
    if new["status"] not in OCCUPIED:
        if old["id"] != new["id"]:
            return ["terminal record must retain previous delivery identity"]
        return []
    protected = ("project", "repository", "objective", "scope", "deadline", "stop_rule", "priority")
    material_change = any(old.get(k) != new.get(k) for k in protected)
    if old["id"] == new["id"] and old["status"] in OCCUPIED and not material_change:
        return []
    if old["id"] != new["id"]:
        history = current.get("reprioritization_history", [])
        prior_history = previous.get("reprioritization_history", [])
        if len(history) != len(prior_history) + 1 or history[:-1] != prior_history or history[-1] != current.get("reprioritization") or history[-1].get("previous_delivery") != old["id"]:
            return ["transition must append a consistent reprioritization record"]
    review = current.get("reinvestment_review")
    if not isinstance(review, dict) or review == previous.get("reinvestment_review"):
        return ["new allocation requires a fresh reinvestment_review"]
    errors = []
    if (review.get("previous_delivery"), review.get("next_delivery")) != (old["id"], new["id"]):
        errors.append("review must bind previous and next delivery")
    for key in ("closure_evidence", "comparison_evidence", "decision_id"):
        if not isinstance(review.get(key), str) or not review[key].strip():
            errors.append("review requires " + key)
    if review.get("hard_gates") != "PASS":
        errors.append("review hard gates must PASS")
    if review.get("recommendation") not in {"INVEST", "EXPERIMENT", "CONTINUE", "PIVOT", "BUY", "REUSE", "INTEGRATE"}:
        errors.append("review requires an actionable recommendation")
    options = review.get("alternatives", [])
    if not isinstance(options, list) or not {"BIBLR", "ICS", "GOVERNANCE", "NO_INVESTMENT"}.issubset({v for v in options if isinstance(v, str)}):
        errors.append("review must compare BIBLR, ICS, GOVERNANCE and NO_INVESTMENT")
    prior_ids = {d.get("id") for d in previous.get("portfolio_decisions", [])}
    decision = next((d for d in current.get("portfolio_decisions", []) if d.get("id") == review.get("decision_id")), {})
    if not decision or decision.get("id") in prior_ids or decision.get("status") != "IN_FORCE" or decision.get("authorized_delivery") != new["id"]:
        errors.append("review requires a new in-force Founder decision bound to delivery")
    try:
        reviewed = date.fromisoformat(review["date"])
        decided = date.fromisoformat(decision["date"])
        transitioned = date.fromisoformat(current["reprioritization"]["date"])
        if not date.fromisoformat(previous["reprioritization"]["date"]) <= reviewed <= decided <= transitioned:
            errors.append("review, decision and transition dates out of order")
    except (KeyError, TypeError, ValueError):
        errors.append("review requires valid ISO dates")
    return errors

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
    return errors + validate_wip(state, delivery) + validate_decisions(state)

def validate_decisions(state):
    """One log of Founder decisions: unique ids, date order and a source for each."""
    errors = []
    log, pending = state.get("portfolio_decisions", []), state.get("pending_founder_decisions", [])
    ids = [x.get("id") for x in log + pending]
    if None in ids or len(ids) != len(set(ids)):
        errors.append("Founder decisions require unique ids")
    for item in log:
        missing = [k for k in ("date", "decision", "status", "source") if not str(item.get(k, "")).strip()]
        if missing:
            errors.append(f"{item.get('id')} is missing {', '.join(missing)}")
    dates = [str(x.get("date", "")) for x in log]
    if dates != sorted(dates):
        errors.append("portfolio_decisions must be in date order")
    if any(not str(x.get("question", "")).strip() for x in pending):
        errors.append("pending decisions require a question")
    return errors

def validate_wip(state, delivery):
    """The WIP slot must read the same everywhere it is recorded in the file."""
    errors = []
    states = {x.get("project"): x.get("status") for x in state.get("portfolio_states", [])}
    others = {r.get("id") for r in state["portfolio"].get("repositories", [])} - {delivery.get("project")}
    if set(states) != others:
        errors.append("portfolio_states must list exactly the projects without the active delivery")
    for project, status in states.items():
        if status not in IDLE:
            errors.append(f"{project} must be paused, frozen or control plane while another delivery is active")
    if delivery.get("id") in {x.get("id") for x in state.get("paused_deliveries", [])}:
        errors.append("the active delivery is also listed as paused")
    history = state.get("reprioritization_history") or [{}]
    for name, entry in (("reprioritization", state.get("reprioritization", {})), ("reprioritization_history", history[-1])):
        if entry.get("new_delivery") != delivery.get("id"):
            errors.append(f"last {name} does not point to the active delivery")
        if entry.get("owner_approved") is not True:
            errors.append(f"last {name} requires owner approval")
    try:
        dates = [date.fromisoformat(x["date"]) for x in history]
        if dates != sorted(dates):
            errors.append("reprioritization_history must be in date order")
        if date.fromisoformat(state["portfolio"]["last_reconciled_at"]) < dates[-1]:
            errors.append("last_reconciled_at is older than the last reprioritization")
    except (KeyError, TypeError, ValueError):
        errors.append("reprioritization_history and last_reconciled_at require ISO dates")
    return errors

def warnings_for(state, today):
    """Date-dependent notices. Never fail CI on the calendar alone."""
    delivery, notes = state["active_deliveries"][0], []
    due = delivery.get("deadline", {}).get("calendar_due_date")
    if due and delivery["status"] != "DONE" and today > date.fromisoformat(due):
        notes.append(f"{delivery['id']} passed its window ({due}); the Founder must accept, extend or stop it")
    if not delivery.get("stop_rule"):
        notes.append(f"{delivery['id']} has no stop_rule")
    return notes

def merges_since(repository, day):
    """First-parent commits on main from the given day, from a throwaway history-only clone."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["git", "clone", "-q", "--bare", "--filter=tree:0", "--single-branch", "--branch", "main",
                        f"https://github.com/{repository}.git", tmp], check=True, timeout=300)
        out = subprocess.run(["git", "-C", tmp, "log", "--first-parent", "--format=%H",
                              f"--since={day}T00:00:00-03:00", "main"], check=True, capture_output=True, text=True)
    return len(out.stdout.split())

def activity_report(state, count=merges_since):
    """Compare the recorded WIP slot with real activity, from the day after the last transition."""
    day = date.fromisoformat(state["reprioritization"]["date"]) + timedelta(days=1)
    active = state["active_deliveries"][0]["project"]
    states = {x["project"]: x["status"] for x in state["portfolio_states"]}
    lines, drift = [f"Integrations on main since {day}:"], False
    for repo in state["portfolio"]["repositories"]:
        status = "ACTIVE" if repo["id"] == active else states[repo["id"]]
        total = count(repo["repository"], day)
        off = total > 0 and status in {"PAUSED_NOT_ACTIVE", "FROZEN_NOT_ACTIVE"}
        drift = drift or off
        lines.append(f"  {repo['id']:<6} {status:<25} {total:>4}{'  <- outside the WIP slot' if off else ''}")
    return lines, drift

def validate_board(state, current):
    if current.strip() != render_board(state).strip():
        return ["execution board differs from the canonical render; run --write"]
    return []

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
    if state.get("paused_deliveries"):
        lines.extend(["", "## Paused deliveries", "", "| Delivery | Project | Status | Reason |", "|---|---|---|---|"])
        for item in state["paused_deliveries"]:
            lines.append("| " + " | ".join(item[k] for k in ("id", "project", "status", "reason")) + " |")
    if state.get("pending_founder_decisions"):
        lines.extend(["", "## Waiting for the Founder", ""])
        lines.extend(f"- **{x['id']}:** {x['question']}" for x in state["pending_founder_decisions"])
    if state.get("portfolio_decisions"):
        lines.extend(["", "## Founder decisions", "", "| ID | Date | Decision | Status | Source |", "|---|---|---|---|---|"])
        for x in state["portfolio_decisions"]:
            source = f"[link]({x['source']})" if x["source"].startswith("https://") else x["source"]
            lines.append(f"| {x['id']} | {x['date']} | {x['decision']} | {x['status']} | {source} |")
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
    parser.add_argument("--base-ref", help="trusted Git base for reinvestment comparison")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--activity", action="store_true",
                        help="compare the WIP slot with merges in the four repositories (network, read-only)")
    args = parser.parse_args()
    try:
        state = load_state()
        errors = validate_state(state)
        if not errors and args.base_ref:
            previous = json.loads(subprocess.run(["git", "show", args.base_ref + ":portfolio/active-delivery.yml"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
            errors = validate_reinvestment(previous, state)
        if errors:
            print("\n".join("ERROR: " + e for e in errors), file=sys.stderr)
            return 1
        rendered = render_board(state)
        if args.write:
            BOARD.write_text(rendered, encoding="utf-8")
            print("WROTE portfolio/EXECUTION_BOARD.md")
        elif args.check:
            current = BOARD.read_text(encoding="utf-8") if BOARD.exists() else ""
            errors = validate_board(state, current)
            if errors:
                print("\n".join("ERROR: " + e for e in errors), file=sys.stderr)
                return 1
            print("PASS: canonical state valid and board matches the canonical render")
        elif args.activity:
            lines, drift = activity_report(state)
            print("\n".join(lines))
            if drift:
                print("DRIFT: record a Founder decision or stop the work outside the slot", file=sys.stderr)
                return 1
        else:
            print("PASS: canonical state valid")
        for note in warnings_for(state, date.today()):
            print("WARNING: " + note)
        return 0
    except (OSError, json.JSONDecodeError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
