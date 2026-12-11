import pytest
from avc.policy import evaluate_action
from avc.store import initialize_database, create_task, approve_task, audit_integrity

@pytest.fixture()
def isolated_db(tmp_path,monkeypatch):
    monkeypatch.setenv("AVC_DB_PATH",str(tmp_path / "avc-test.sqlite3"))
    initialize_database()

def payload():
    return {
        "project_id":"ICS","action":"create_branch","title":"Prepare test branch",
        "description":"Record a proposed operation for review.",
        "resource":"Mayerikson/intelligence-commerce-studio","risk_level":"low",
        "expected_effects":["A branch operation would be proposed; nothing is executed."],
        "rollback_plan":"No external operation is executed in Foundation 001.",
    }

def test_task_is_pending_approval(isolated_db):
    policy = evaluate_action("ICS","create_branch","low","Mayerikson/intelligence-commerce-studio")
    task = create_task(payload(),policy)
    assert task["status"] == "PENDING_APPROVAL"
    assert task["decision"] == "REQUIRE_APPROVAL"
    assert audit_integrity()["verified"] is True

def test_approval_requires_exact_digest(isolated_db):
    policy = evaluate_action("ICS","create_branch","low","Mayerikson/intelligence-commerce-studio")
    task = create_task(payload(),policy)
    with pytest.raises(ValueError,match="digest mismatch"):
        approve_task(task["task_id"],"0"*64,"Approval rationale is sufficiently long.","Mayerikson")

def test_approval_is_recorded_without_execution(isolated_db):
    policy = evaluate_action("ICS","create_branch","low","Mayerikson/intelligence-commerce-studio")
    task = create_task(payload(),policy)
    approval = approve_task(task["task_id"],task["digest"],"Approved for future executor, not execution.","Mayerikson")
    assert approval["status"] == "APPROVED_NOT_EXECUTED"
    assert approval["execution_status"] == "NOT_EXECUTED"
    assert audit_integrity()["verified"] is True
