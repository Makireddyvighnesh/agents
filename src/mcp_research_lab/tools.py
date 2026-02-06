from __future__ import annotations

import json
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

PROJECT_DB = Path(".mcp_research_lab/projects.json")


@dataclass
class Artifact:
    kind: str
    content: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class ResearchProject:
    project_id: str
    name: str
    goal: str
    domain: str
    constraints: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    artifacts: List[Artifact] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _load_db() -> Dict[str, Any]:
    if not PROJECT_DB.exists():
        return {"projects": []}
    return json.loads(PROJECT_DB.read_text())


def _save_db(data: Dict[str, Any]) -> None:
    PROJECT_DB.parent.mkdir(parents=True, exist_ok=True)
    PROJECT_DB.write_text(json.dumps(data, indent=2))


def _find_project(data: Dict[str, Any], project_id: str) -> Dict[str, Any] | None:
    return next((p for p in data["projects"] if p["project_id"] == project_id), None)


def create_project(name: str, goal: str, domain: str, constraints: str) -> Dict[str, Any]:
    data = _load_db()
    project_id = str(uuid.uuid4())
    project = ResearchProject(
        project_id=project_id,
        name=name,
        goal=goal,
        domain=domain,
        constraints=constraints,
    )
    data["projects"].append(project.to_dict())
    _save_db(data)
    return {
        "project_id": project_id,
        "message": "Project created. Use this ID for follow-up tools.",
    }


def add_artifact(project_id: str, kind: str, content: str) -> Dict[str, Any]:
    data = _load_db()
    project = _find_project(data, project_id)
    if not project:
        return {"error": "Project not found."}
    artifact = Artifact(kind=kind, content=content)
    project["artifacts"].append(asdict(artifact))
    _save_db(data)
    return {"message": f"Added artifact ({kind})."}


def generate_research_brief(project_id: str) -> Dict[str, Any]:
    data = _load_db()
    project = _find_project(data, project_id)
    if not project:
        return {"error": "Project not found."}

    constraints = project["constraints"]
    brief = (
        f"Project '{project['name']}' targets the domain '{project['domain']}'. "
        f"Goal: {project['goal']}. Constraints: {constraints}. "
        "Key outputs should include: (1) a reproducible baseline, "
        "(2) clear evaluation metrics, and (3) a user-facing playbook for adoption."
    )
    return {"brief": brief}


def generate_reproduction_checklist(project_id: str) -> Dict[str, Any]:
    data = _load_db()
    project = _find_project(data, project_id)
    if not project:
        return {"error": "Project not found."}

    checklist = [
        "Pin environment: Python version + dependency lockfile.",
        "Document dataset sources and preprocessing steps.",
        "Record random seeds + hardware info.",
        "Define primary metric and baseline.",
        "Add 2-3 ablation experiments.",
        "Provide a one-command run script.",
    ]
    return {"checklist": checklist}


def propose_tooling_stack(project_id: str) -> Dict[str, Any]:
    data = _load_db()
    project = _find_project(data, project_id)
    if not project:
        return {"error": "Project not found."}

    stack = {
        "experiments": ["Weights & Biases", "MLflow"],
        "data": ["DuckDB", "Polars"],
        "serving": ["FastAPI", "Streamlit"],
        "evaluation": ["Ragas", "Great Expectations"],
    }
    return {"tooling_stack": stack}


def generate_debug_protocol(project_id: str) -> Dict[str, Any]:
    data = _load_db()
    project = _find_project(data, project_id)
    if not project:
        return {"error": "Project not found."}

    protocol = [
        "Start with a minimal failing example.",
        "Check data invariants and schema drift.",
        "Validate metric implementation with a toy dataset.",
        "Inspect model outputs for calibration issues.",
        "Track root causes + resolution in a runbook.",
    ]
    return {"debug_protocol": protocol}
