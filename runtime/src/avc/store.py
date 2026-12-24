import hashlib
import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from .registry import PROJECTS

def now():
    return datetime.now(timezone.utc)

def stamp(value=None):
    return (value or now()).isoformat(timespec="seconds")

def db_path():
    path = Path(os.getenv("AVC_DB_PATH", "data/avc.sqlite3")).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

@contextmanager
def db():
    conn = sqlite3.connect(db_path(), timeout=10, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 10000")
    try:
        yield conn
    finally:
        conn.close()

def canonical_hash(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

def initialize_database():
    with db() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS tasks (task_id TEXT PRIMARY KEY, project_id TEXT NOT NULL, action TEXT NOT NULL, title TEXT NOT NULL, description TEXT NOT NULL, resource TEXT NOT NULL, risk_level TEXT NOT NULL, expected_effects TEXT NOT NULL, rollback_plan TEXT NOT NULL, decision TEXT NOT NULL, reason TEXT NOT NULL, policy_version TEXT NOT NULL, digest TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL, approval_expires_at TEXT)")
        conn.execute("CREATE TABLE IF NOT EXISTS approvals (approval_id TEXT PRIMARY KEY, task_id TEXT NOT NULL UNIQUE REFERENCES tasks(task_id), approved_by TEXT NOT NULL, rationale TEXT NOT NULL, digest TEXT NOT NULL, approved_at TEXT NOT NULL, status TEXT NOT NULL)")
        conn.execute("CREATE TABLE IF NOT EXISTS audit_events (seq INTEGER PRIMARY KEY, event_id TEXT NOT NULL UNIQUE, event_type TEXT NOT NULL, entity_type TEXT NOT NULL, entity_id TEXT NOT NULL, created_at TEXT NOT NULL, payload TEXT NOT NULL, previous_hash TEXT NOT NULL, event_hash TEXT NOT NULL UNIQUE)")
        conn.execute("CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON audit_events BEGIN SELECT RAISE(ABORT, 'audit events are append-only'); END")
        conn.execute("CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON audit_events BEGIN SELECT RAISE(ABORT, 'audit events are append-only'); END")

def append_audit(conn, event_type, entity_type, entity_id, payload):
    previous = conn.execute("SELECT seq,event_hash FROM audit_events ORDER BY seq DESC LIMIT 1").fetchone()
    seq = previous["seq"] + 1 if previous else 1
    previous_hash = previous["event_hash"] if previous else "GENESIS"
    event_id, created_at = str(uuid.uuid4()), stamp()
    payload_json = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    core = {"seq":seq,"event_id":event_id,"event_type":event_type,"entity_type":entity_type,"entity_id":entity_id,"created_at":created_at,"payload":payload_json,"previous_hash":previous_hash}
    digest = canonical_hash(core)
    conn.execute("INSERT INTO audit_events VALUES (?,?,?,?,?,?,?,?,?)", (seq,event_id,event_type,entity_type,entity_id,created_at,payload_json,previous_hash,digest))

def task_digest(task):
    fields = ("task_id","project_id","action","title","description","resource","risk_level","expected_effects","rollback_plan","policy_version")
    return canonical_hash({key:task[key] for key in fields})

def create_task(data, policy):
    task_id, created_at = str(uuid.uuid4()), stamp()
    status = {"ALLOW":"AUTHORIZED_NOT_EXECUTED","REQUIRE_APPROVAL":"PENDING_APPROVAL","DENY":"DENIED"}[policy.decision]
    expires = stamp(now() + timedelta(hours=24)) if policy.decision == "REQUIRE_APPROVAL" else None
    task = {**data,"task_id":task_id,"decision":policy.decision,"reason":policy.reason,"policy_version":policy.policy_version,"status":status,"created_at":created_at,"approval_expires_at":expires}
    task["digest"] = task_digest(task)
    with db() as conn:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("INSERT INTO tasks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (task_id,task["project_id"],task["action"],task["title"],task["description"],task["resource"],task["risk_level"],json.dumps(task["expected_effects"],ensure_ascii=False),task["rollback_plan"],task["decision"],task["reason"],task["policy_version"],task["digest"],status,created_at,expires))
        append_audit(conn,"task.recorded","task",task_id,{"project_id":task["project_id"],"action":task["action"],"decision":task["decision"],"status":status,"digest":task["digest"]})
        conn.commit()
    return task

def row_task(row):
    item = dict(row)
    item["expected_effects"] = json.loads(item["expected_effects"])
    item["execution_status"] = "NOT_EXECUTED"
    return item

def get_task(task_id):
    with db() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE task_id=?",(task_id,)).fetchone()
    return row_task(row) if row else None

def list_tasks(limit=100):
    with db() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC LIMIT ?",(limit,)).fetchall()
    return [row_task(row) for row in rows]

def approve_task(task_id, expected_digest, rationale, approved_by):
    with db() as conn:
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute("SELECT * FROM tasks WHERE task_id=?",(task_id,)).fetchone()
        if row is None:
            conn.rollback()
            raise LookupError("Task not found.")
        task = row_task(row)
        if task["status"] != "PENDING_APPROVAL":
            conn.rollback()
            raise ValueError("Task is not pending approval.")
        if task["digest"] != expected_digest:
            conn.rollback()
            raise ValueError("Approval digest mismatch.")
        if task["approval_expires_at"] and now() > datetime.fromisoformat(task["approval_expires_at"]):
            conn.rollback()
            raise TimeoutError("Approval request expired.")
        approval_id, approved_at = str(uuid.uuid4()), stamp()
        conn.execute("INSERT INTO approvals VALUES (?,?,?,?,?,?,?)",(approval_id,task_id,approved_by,rationale,expected_digest,approved_at,"APPROVED_NOT_EXECUTED"))
        conn.execute("UPDATE tasks SET status=? WHERE task_id=?",("APPROVED_NOT_EXECUTED",task_id))
        append_audit(conn,"task.approved_not_executed","task",task_id,{"approval_id":approval_id,"approved_by":approved_by,"digest":expected_digest,"execution_status":"NOT_EXECUTED"})
        conn.commit()
    return {"approval_id":approval_id,"task_id":task_id,"approved_by":approved_by,"approved_at":approved_at,"status":"APPROVED_NOT_EXECUTED","execution_status":"NOT_EXECUTED"}

def audit_integrity():
    with db() as conn:
        rows = conn.execute("SELECT * FROM audit_events ORDER BY seq").fetchall()
    previous, expected_seq = "GENESIS", 1
    for row in rows:
        core = {"seq":row["seq"],"event_id":row["event_id"],"event_type":row["event_type"],"entity_type":row["entity_type"],"entity_id":row["entity_id"],"created_at":row["created_at"],"payload":row["payload"],"previous_hash":row["previous_hash"]}
        if row["seq"] != expected_seq or row["previous_hash"] != previous or canonical_hash(core) != row["event_hash"]:
            return {"verified":False,"events":len(rows),"failed_at_seq":row["seq"]}
        previous, expected_seq = row["event_hash"], expected_seq + 1
    return {"verified":True,"events":len(rows),"failed_at_seq":None}

def portfolio_summary():
    with db() as conn:
        total = conn.execute("SELECT COUNT(*) n FROM tasks").fetchone()["n"]
        pending = conn.execute("SELECT COUNT(*) n FROM tasks WHERE status='PENDING_APPROVAL'").fetchone()["n"]
        denied = conn.execute("SELECT COUNT(*) n FROM tasks WHERE status='DENIED'").fetchone()["n"]
        approved = conn.execute("SELECT COUNT(*) n FROM tasks WHERE status='APPROVED_NOT_EXECUTED'").fetchone()["n"]
    return {"projects_registered":len(PROJECTS),"tasks_total":total,"tasks_pending_approval":pending,"tasks_denied":denied,"tasks_approved_not_executed":approved,"external_actions_executed":0}
