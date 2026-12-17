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

    def test_board_renders_current_delivery_and_pending_state(self):
        board = MODULE.render_board(self.state)
        active_id = self.state["active_deliveries"][0]["id"]
        self.assertIn(active_id, board)
        self.assertIn("NOT_RUN", board)
        self.assertIn("PAUSED_NOT_ACTIVE", board)
        self.assertNotIn("### ICS-AFFILIATE-001 — ICS", board)

    def test_reprioritization_preserves_full_previous_delivery_history(self):
        transition = self.state["reprioritization"]
        self.assertEqual(transition["previous_delivery"], "ICS-AFFILIATE-001")
        self.assertEqual(transition["new_delivery"], "BIBLR-CORE-001")
        history = self.state.get("reprioritization_history", [])
        self.assertTrue(any(
            item.get("previous_delivery") == "ICS-OR-001-HOMOLOGATION"
            and item.get("new_delivery") == "ICS-AFFILIATE-001"
            for item in history
        ))


if __name__ == "__main__":
    unittest.main()
