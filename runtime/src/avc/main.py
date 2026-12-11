import os
import secrets
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from .registry import get_project, list_projects
from .policy import evaluate_action
from .store import initialize_database, create_task, get_task, list_tasks, approve_task, audit_integrity, portfolio_summary
from .security import contains_secret_material

class TaskCreate(BaseModel):
    project_id: str = Field(min_length=2, max_length=20)
    action: str = Field(min_length=2, max_length=64)
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(default="", max_length=3000)
    resource: str = Field(default="*", max_length=300)
    risk_level: str = "low"
    expected_effects: list[str] = Field(default_factory=list, max_length=12)
    rollback_plan: str = Field(default="", max_length=2000)

class ApprovalRequest(BaseModel):
    expected_digest: str = Field(min_length=64, max_length=64)
    rationale: str = Field(min_length=5, max_length=1000)

@asynccontextmanager
async def lifespan(app):
    initialize_database()
    yield

app = FastAPI(title="AI Venture Coordinator",version="0.1.0",description="Local AVC foundation; no external connectors or executor enabled.",lifespan=lifespan)

def require_api_key(x_avc_api_key: str | None = Header(default=None)):
    configured = os.getenv("AVC_API_KEY","").strip()
    if not configured:
        raise HTTPException(503,"AVC_API_KEY not configured; API fails closed.")
    if not x_avc_api_key or not secrets.compare_digest(x_avc_api_key,configured):
        raise HTTPException(401,"Invalid API key.")

@app.get("/health")
def health():
    return {"status":"ok","service":"avc-runtime","version":"0.1.0"}

@app.get("/v1/projects",dependencies=[Depends(require_api_key)])
def projects():
    items = list_projects()
    return {"items":items,"count":len(items)}

@app.get("/v1/portfolio/summary",dependencies=[Depends(require_api_key)])
def summary():
    return portfolio_summary()

@app.get("/v1/tasks",dependencies=[Depends(require_api_key)])
def tasks(limit: int = 100):
    if limit < 1 or limit > 250:
        raise HTTPException(422,"limit must be between 1 and 250.")
    items = list_tasks(limit)
    return {"items":items,"count":len(items)}

@app.get("/v1/tasks/{task_id}",dependencies=[Depends(require_api_key)])
def task_detail(task_id: str):
    task = get_task(task_id)
    if task is None:
        raise HTTPException(404,"Task not found.")
    return task

@app.post("/v1/tasks",status_code=201,dependencies=[Depends(require_api_key)])
def submit_task(payload: TaskCreate):
    if contains_secret_material(payload.model_dump_json()):
        raise HTTPException(422,"Secret-like material detected; remove credentials.")
    if get_project(payload.project_id) is None:
        raise HTTPException(422,"Unknown project_id; cross-venture access is not implicit.")
    policy = evaluate_action(payload.project_id,payload.action,payload.risk_level,payload.resource)
    task = create_task(payload.model_dump(),policy)
    return {**task,"execution_status":"NOT_EXECUTED","notice":"Policy/approval recorded only. No external action was executed."}

@app.post("/v1/tasks/{task_id}/approve",dependencies=[Depends(require_api_key)])
def approve(task_id: str,payload: ApprovalRequest):
    if contains_secret_material(payload.model_dump_json()):
        raise HTTPException(422,"Secret-like material detected.")
    try:
        result = approve_task(task_id,payload.expected_digest,payload.rationale,os.getenv("AVC_FOUNDER_ID","founder"))
        return {**result,"notice":"Approval recorded against exact digest. No external action was executed."}
    except LookupError as exc:
        raise HTTPException(404,str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(409,str(exc)) from exc
    except TimeoutError as exc:
        raise HTTPException(410,str(exc)) from exc

@app.get("/v1/audit/verify",dependencies=[Depends(require_api_key)])
def verify_audit():
    return audit_integrity()
