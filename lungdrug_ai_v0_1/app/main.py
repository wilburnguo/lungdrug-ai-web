from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config import settings
from app.database import Base, engine, get_db
from app.schemas import ProjectCreate, ProjectRead, TaskRead
from app.models import ResearchTask
from app.services.project_service import create_project, list_projects, get_project
from app.workflows.target_discovery import target_discovery_graph

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name, "version": "0.1.0"}

@app.post("/api/projects", response_model=ProjectRead, status_code=201)
def create_project_endpoint(payload: ProjectCreate, db: Session = Depends(get_db)):
    return create_project(db, payload)

@app.get("/api/projects", response_model=list[ProjectRead])
def list_projects_endpoint(db: Session = Depends(get_db)):
    return list_projects(db)

@app.get("/api/projects/{project_id}", response_model=ProjectRead)
def get_project_endpoint(project_id: int, db: Session = Depends(get_db)):
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.post("/api/projects/{project_id}/run-target-discovery", response_model=TaskRead, status_code=202)
def run_target_discovery(project_id: int, db: Session = Depends(get_db)):
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    result = target_discovery_graph.invoke({
        "project_id": project.id,
        "disease": project.disease,
        "evidence": [],
        "limitations": [],
    })
    task = ResearchTask(
        project_id=project.id,
        task_type="target_discovery",
        status=result.get("final_status", "pending_data"),
        output=result,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@app.get("/api/projects/{project_id}/tasks", response_model=list[TaskRead])
def list_project_tasks(project_id: int, db: Session = Depends(get_db)):
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return db.query(ResearchTask).filter(
        ResearchTask.project_id == project_id
    ).order_by(ResearchTask.created_at.desc()).all()
