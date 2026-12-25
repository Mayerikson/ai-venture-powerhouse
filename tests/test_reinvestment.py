import copy
import unittest
from scripts.portfolio_governance import validate_reinvestment, load_state, validate_state

class ReinvestmentTests(unittest.TestCase):
    def setUp(self):
        self.old = load_state()
        self.new = copy.deepcopy(self.old)
        self.old_id = self.old["active_deliveries"][0]["id"]

    def transition(self):
        self.new["active_deliveries"][0]["id"] = "TEST-NEXT"
        self.new["reinvestment_review"] = dict(previous_delivery=self.old_id,
            next_delivery="TEST-NEXT", closure_evidence="fixture closure",
            comparison_evidence="fixture comparison", decision_id="TEST-FD",
            hard_gates="PASS", recommendation="INVEST",
            alternatives=["BIBLR","ICS","GOVERNANCE","NO_INVESTMENT"],
            date="2026-12-25")
        self.new["portfolio_decisions"].append(dict(id="TEST-FD", status="IN_FORCE",
            authorized_delivery="TEST-NEXT", date="2026-12-25", decision="fixture approval", source="fixture source"))
        transition = dict(self.new["reprioritization"], previous_delivery=self.old_id, new_delivery="TEST-NEXT")
        self.new["reprioritization"] = transition
        self.new["reprioritization_history"].append(copy.deepcopy(transition))

    def test_baseline(self):
        self.assertEqual(validate_state(self.old), [])
        self.assertEqual(validate_reinvestment(self.old,self.new), [])

    def test_closure(self):
        self.new["active_deliveries"][0]["status"]="DONE"
        self.assertEqual(validate_reinvestment(self.old,self.new), [])

    def test_missing_review(self):
        self.new["active_deliveries"][0]["id"]="TEST-NEXT"
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_valid_review(self):
        self.transition()
        self.assertEqual(validate_reinvestment(self.old,self.new), [])
        self.assertEqual(validate_state(self.new), [])

    def test_wrong_target(self):
        self.transition()
        self.new["reinvestment_review"]["next_delivery"]="OTHER"
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_failed_gate(self):
        self.transition()
        self.new["reinvestment_review"]["hard_gates"]="UNKNOWN"
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_missing_alternative(self):
        self.transition()
        self.new["reinvestment_review"]["alternatives"].remove("NO_INVESTMENT")
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_old_decision(self):
        self.transition()
        self.old["portfolio_decisions"].append(copy.deepcopy(self.new["portfolio_decisions"][-1]))
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_reactivation(self):
        self.old["active_deliveries"][0]["status"]="CANCELLED"
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_reused_review(self):
        self.transition()
        self.old["reinvestment_review"]=copy.deepcopy(self.new["reinvestment_review"])
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_hold(self):
        self.transition()
        self.new["reinvestment_review"]["recommendation"]="HOLD"
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_same_id_scope_change(self):
        self.new["active_deliveries"][0]["scope"]["allowed"].append("fixture new scope")
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_checkpoint_change(self):
        self.new["active_deliveries"][0]["next_action"]["description"]="fixture checkpoint"
        self.assertEqual(validate_reinvestment(self.old,self.new), [])

    def test_terminal_identity(self):
        self.new["active_deliveries"][0].update(id="OTHER",status="DONE")
        self.assertTrue(validate_reinvestment(self.old,self.new))

    def test_history_rewrite(self):
        self.transition()
        self.new["reprioritization_history"][0]["reason"]="rewritten"
        self.assertTrue(validate_reinvestment(self.old,self.new))
