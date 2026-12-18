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
        delivery = self.state["active_deliveries"][0]
        self.assertIn(delivery["id"], board)
        self.assertIn(delivery["next_action"]["description"], board)
        self.assertIn(delivery["acceptance_gates"][0]["status"], board)

    def test_reprioritization_preserves_previous_delivery(self):
        transition = self.state["reprioritization"]
        self.assertEqual(transition["new_delivery"], self.state["active_deliveries"][0]["id"])
        self.assertTrue(transition["owner_approved"])
        self.assertNotEqual(transition["previous_delivery"], transition["new_delivery"])
        suspended = {item["id"]: item for item in self.state.get("suspended_deliveries", [])}
        if suspended:
            preserved = suspended[transition["previous_delivery"]]
            self.assertEqual(preserved["checkpoint"]["id"], preserved["id"])
            self.assertTrue(preserved["resume_condition"])
            self.assertEqual(preserved["status"], "SUSPENDED_NOT_ACTIVE")

if __name__ == "__main__":
    unittest.main()
