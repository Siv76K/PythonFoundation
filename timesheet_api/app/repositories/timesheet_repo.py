from sqlalchemy.orm import Session
from app.models.timesheet import Timesheet


class TimesheetRepository:

    def create(self, db: Session, data):

        timesheet = Timesheet(
            project_id=data.project_id,
            date=data.date,
            hours=data.hours,
            description=data.description,
            status="draft"
        )

        db.add(timesheet)
        db.commit()
        db.refresh(timesheet)

        return timesheet

    def get_all(self, db: Session):

        return db.query(Timesheet).all()

    def get_by_id(self, db: Session, timesheet_id: int):

        return db.query(Timesheet).filter(
            Timesheet.id == timesheet_id
        ).first()