from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.schemas.timesheet import (
    TimesheetCreate, 
    TimesheetResponse
)
from app.services.timesheet_service import TimesheetService

router = APIRouter()


service = TimesheetService()

@router.post(
    "/timesheets", 
    response_model=TimesheetResponse, 
    status_code=201
)
def create_timesheet(data: TimesheetCreate, db:Session = Depends(get_db)):
    return service.create(data, db)

@router.get("/timesheets")
def get_timesheets(db:Session = Depends(get_db)):
    return service.get_all(db)

@router.get("/timesheets/{timesheet_id}")
def get_timesheet(
    timesheet_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        timesheet_id
    )

