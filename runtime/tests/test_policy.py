from avc.policy import evaluate_action

def test_draft_plan_allowed_for_local_planning():
    assert evaluate_action("ICS","draft_plan","low").decision == "ALLOW"

def test_branch_creation_requires_approval():
    assert evaluate_action("BIBLR","create_branch","low","Mayerikson/Biblr").decision == "REQUIRE_APPROVAL"

def test_critical_risk_requires_approval():
    assert evaluate_action("PIA","read_status","critical","Mayerikson/Portfolio-Intelligence-Agent").decision == "REQUIRE_APPROVAL"

def test_wildcard_resource_cannot_be_approved():
    assert evaluate_action("BIBLR","create_branch","low").decision == "DENY"
    assert evaluate_action("PIA","read_status","critical","*").decision == "DENY"

def test_unknown_project_denied():
    assert evaluate_action("UNKNOWN","read_status","low").decision == "DENY"

def test_self_authorization_denied():
    assert evaluate_action("ICS","self_authorize","low").decision == "DENY"

def test_unknown_action_denied():
    assert evaluate_action("ICS","run_arbitrary_code","low").decision == "DENY"

def test_cross_project_resource_denied():
    assert evaluate_action("ICS","read_status","low","Mayerikson/Biblr").decision == "DENY"
