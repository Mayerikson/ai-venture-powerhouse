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
        self.assertIn("ICS-AFFILIATE-001", board)
        self.assertIn("NOT_STARTED", board)
        self.assertIn("2027-01-02", board)

    def test_reprioritization_preserves_previous_delivery(self):
        self.assertEqual(self.state["reprioritization"]["previous_delivery"], "ICS-OR-001-HOMOLOGATION")
        self.assertEqual(self.state["reprioritization"]["new_delivery"], "ICS-AFFILIATE-001")

    def test_board_validation_accepts_exact_canonical_render(self):
        board = MODULE.render_board(self.state)
        self.assertEqual(MODULE.validate_board(self.state, board), [])

    def test_board_validation_rejects_stale_board(self):
        board = MODULE.render_board(self.state).replace("ICS-AFFILIATE-001", "ICS-OR-001-HOMOLOGATION", 1)
        errors = MODULE.validate_board(self.state, board)
        self.assertTrue(any("differs from canonical render" in error for error in errors))

if __name__ == "__main__":
    unittest.main()
