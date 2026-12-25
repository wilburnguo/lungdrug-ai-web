from sqlalchemy.orm import Session
from app.models import Project

def create_project(db: Session, payload):
    project = Project(
        name=payload.name,
        disease=payload.disease,
        description=payload.description,
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def list_projects(db: Session):
    return db.query(Project).order_by(Project.created_at.desc()).all()

def get_project(db: Session, project_id: int):
    return db.query(Project).filter(Project.id == project_id).first()
