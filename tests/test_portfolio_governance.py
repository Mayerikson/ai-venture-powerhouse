from datetime import date
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "portfolio_governance.py"
SPEC = importlib.util.spec_from_file_location("portfolio_governance", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class PortfolioGovernanceTests(unittest.TestCase):
    def setUp(self):
        self.state = MODULE.load_state()

    def test_canonical_state_has_one_active_delivery(self):
        self.assertEqual(MODULE.validate_state(self.state), [])
        self.assertEqual(len(self.state["active_deliveries"]), 1)
        self.assertEqual(self.state["portfolio"]["wip_limit"], 1)

    def test_rejects_multiple_deliveries(self):
        self.state["active_deliveries"].append(dict(self.state["active_deliveries"][0]))
        self.assertTrue(any("exactly one" in e for e in MODULE.validate_state(self.state)))

    def test_rejects_wip_drift(self):
        self.state["portfolio"]["wip_limit"] = 2
        self.assertTrue(any("wip_limit" in e for e in MODULE.validate_state(self.state)))

    def test_requires_next_action(self):
        self.state["active_deliveries"][0]["next_action"]["description"] = ""
        self.assertTrue(any("next_action" in e for e in MODULE.validate_state(self.state)))

    def test_board_renders_delivery_and_pending_state(self):
        board = MODULE.render_board(self.state)
        self.assertIn("BIBLR-MVP2-MOTION-001", board)
        self.assertIn("NOT_STARTED", board)
        self.assertIn("PAUSED_NOT_ACTIVE", board)

    def test_reprioritization_preserves_previous_delivery(self):
        last = self.state["reprioritization"]
        self.assertEqual(last["new_delivery"], self.state["active_deliveries"][0]["id"])
        self.assertEqual(self.state["reprioritization_history"][-1], last)
        previous = next(x for x in self.state["paused_deliveries"] if x["id"] == last["previous_delivery"])
        self.assertEqual(previous["status"], "PAUSED_BY_OWNER")
        for paused in self.state["paused_deliveries"]:
            self.assertEqual(paused["previous_active_snapshot"]["id"], paused["id"])
            self.assertTrue(paused["previous_active_snapshot"]["acceptance_gates"])

    def test_biblr_cinematic_scope_stays_paused_with_its_blocker(self):
        motion = next(x for x in self.state["paused_deliveries"] if x["id"] == "BIBLR-MVP2-MOTION-001")
        self.assertIn("M2-01B", motion["previous_active_snapshot"]["status_reason"])

    def assertRejected(self, text):
        self.assertTrue(any(text in e for e in MODULE.validate_state(self.state)), MODULE.validate_state(self.state))

    def test_rejects_second_project_marked_active(self):
        self.state["portfolio_states"][0]["status"] = "ACTIVE"
        self.assertRejected("must be paused, frozen or control plane")

    def test_rejects_active_project_also_listed_as_idle(self):
        active = self.state["active_deliveries"][0]["project"]
        self.state["portfolio_states"].append({"project": active, "status": "PAUSED_NOT_ACTIVE"})
        self.assertRejected("portfolio_states must list exactly")

    def test_rejects_switch_without_recorded_transition(self):
        self.state["active_deliveries"][0]["id"] = "OTHER-001"
        self.assertRejected("does not point to the active delivery")

    def test_rejects_transition_without_owner_approval(self):
        self.state["reprioritization_history"][-1]["owner_approved"] = False
        self.assertRejected("requires owner approval")

    def test_rejects_active_delivery_also_paused(self):
        self.state["paused_deliveries"][0]["id"] = self.state["active_deliveries"][0]["id"]
        self.assertRejected("also listed as paused")

    def test_rejects_history_out_of_order(self):
        self.state["reprioritization_history"].reverse()
        self.assertRejected("date order")

    def test_board_must_match_exactly(self):
        board = MODULE.render_board(self.state)
        self.assertEqual(MODULE.validate_board(self.state, board), [])
        self.assertTrue(MODULE.validate_board(self.state, board.replace("NOT_STARTED", "DONE", 1)))
        self.assertIn("## Paused deliveries", board)

    def test_overdue_window_warns_but_does_not_fail(self):
        self.assertTrue(any("passed its window" in n for n in MODULE.warnings_for(self.state, date(2100, 1, 1))))
        self.assertEqual(MODULE.validate_state(self.state), [])

    def test_activity_flags_only_work_outside_the_slot(self):
        control = {x["project"] for x in self.state["portfolio_states"] if x["status"] == "GOVERNANCE_CONTROL_PLANE"}
        allowed = control | {self.state["active_deliveries"][0]["project"]}
        for repo in self.state["portfolio"]["repositories"]:
            _, drift = MODULE.activity_report(self.state, lambda name, day: 5 if name == repo["repository"] else 0)
            self.assertEqual(drift, repo["id"] not in allowed, repo["id"])

    def test_decision_log_requires_source_and_unique_ids(self):
        self.state["portfolio_decisions"][0]["source"] = ""
        self.assertRejected("is missing source")
        self.state = MODULE.load_state()
        self.state["pending_founder_decisions"][0]["id"] = "FD-001"
        self.assertRejected("unique ids")

    def test_board_shows_decisions_and_open_questions(self):
        board = MODULE.render_board(self.state)
        for item in self.state["portfolio_decisions"] + self.state["pending_founder_decisions"]:
            self.assertIn(item["id"], board)

if __name__ == "__main__":
    unittest.main()
