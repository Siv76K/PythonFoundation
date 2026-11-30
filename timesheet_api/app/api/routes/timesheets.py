from fastapi import APIRouter

from app.schemas.timesheet import (
    TimesheetCreate, 
    TimesheetResponse
)
from app.services.timesheet_service import TimesheetService
from app.repositories.timesheet_repo import TimesheetRepository

router = APIRouter()

repository = TimesheetRepository()
service = TimesheetService(repository)

@router.post(
    "/timesheets", 
    response_model=TimesheetResponse, 
    status_code=201
)
def create_timesheet(data: TimesheetCreate):
    return service.create(data)

@router.get("/timesheets")
def get_timesheets():
    return service.get_all_timesheets()

