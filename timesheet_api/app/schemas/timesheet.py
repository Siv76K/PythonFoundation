from pydantic import BaseModel, Field
from datetime import date

class TimesheetCreate(BaseModel):
    project_id: int
    date: date
    hours: float = Field(gt=0, le=10)
    description: str

class TimesheetResponse(BaseModel):
    id: int
    project_id: int
    date: date
    hours: float
    description: str
    status: str