"""FastAPI endpoints exposing the planning pipeline."""

from typing import Dict, Any, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from orchestrator import plan_project
from scaffold import scaffold_and_push


class PlanRequest(BaseModel):
    idea: str
    constraints: Optional[Dict[str, Any]] = None


class ScaffoldRequest(BaseModel):
    idea: str
    constraints: Optional[Dict[str, Any]] = None
    repo_name: Optional[str] = None
    branch: Optional[str] = "main"


app = FastAPI(title="Hackathon CTO API", version="0.1.0")

# CORS for local static page/testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/plan")
def plan(req: PlanRequest) -> Dict[str, Any]:
    if not req.idea:
        raise HTTPException(status_code=400, detail="idea is required")
    constraints = req.constraints or {}
    result = plan_project(req.idea, constraints)
    return result


@app.post("/scaffold")
def scaffold(req: ScaffoldRequest) -> Dict[str, Any]:
    if not req.idea:
        raise HTTPException(status_code=400, detail="idea is required")
    constraints = req.constraints or {}
    result = scaffold_and_push(
        idea=req.idea,
        constraints=constraints,
        repo_name=req.repo_name,
        branch=req.branch or "main",
    )
    return result

