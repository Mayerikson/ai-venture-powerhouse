from dataclasses import dataclass
from .registry import get_project

POLICY_VERSION = "avc-policy-0.1.1"
READ_ONLY_ACTIONS = {"read_status", "read_metadata", "draft_plan"}
APPROVAL_ACTIONS = {
    "create_branch", "create_issue", "open_pull_request", "merge_pull_request",
    "deploy", "publish", "send_message", "purchase", "spend", "delete",
    "change_secret", "change_permissions", "run_migration",
}
PROHIBITED_ACTIONS = {
    "self_modify_policy", "self_authorize", "grant_escalation",
    "read_secrets", "export_secrets", "cross_venture_bulk_read",
}

@dataclass(frozen=True)
class PolicyResult:
    decision: str
    reason: str
    policy_version: str = POLICY_VERSION

def evaluate_action(project_id, action, risk_level="low", resource="*"):
    project = get_project(project_id)
    action = action.strip().lower()
    risk_level = risk_level.strip().lower()

    if not project:
        return PolicyResult("DENY", "Unknown project; no project grant exists.")
    if resource not in {"*", project["repository"]}:
        return PolicyResult("DENY", "Resource is outside the selected project's repository scope.")
    if action in PROHIBITED_ACTIONS:
        return PolicyResult("DENY", "Prohibited privilege escalation or restricted data access.")
    if risk_level not in {"low", "medium", "high", "critical"}:
        return PolicyResult("DENY", "Unknown risk classification; fail closed.")
    if resource == "*" and (action in APPROVAL_ACTIONS or risk_level in {"high", "critical"}):
        return PolicyResult("DENY", "Approval must name the exact repository; a wildcard cannot be approved.")
    if action in APPROVAL_ACTIONS:
        return PolicyResult("REQUIRE_APPROVAL", "Explicit Founder approval required; no executor is enabled.")
    if risk_level in {"high", "critical"}:
        return PolicyResult("REQUIRE_APPROVAL", "High/critical risk requires human approval.")
    if action in READ_ONLY_ACTIONS and risk_level in {"low", "medium"}:
        return PolicyResult("ALLOW", "Local planning/metadata only; no external action is executed.")
    return PolicyResult("DENY", "Action is not in the Foundation 001 allowlist.")
