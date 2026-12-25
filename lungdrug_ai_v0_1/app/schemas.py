from datetime import datetime
from pydantic import BaseModel, Field

class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    disease: str = "lung adenocarcinoma"
    description: str | None = None

class ProjectRead(BaseModel):
    id: int
    name: str
    disease: str
    description: str | None
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}

class TaskRead(BaseModel):
    id: int
    project_id: int
    task_type: str
    status: str
    output: dict
    created_at: datetime
    model_config = {"from_attributes": True}
