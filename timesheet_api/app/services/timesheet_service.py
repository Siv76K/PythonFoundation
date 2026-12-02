from app.repositories.timesheet_repo import TimesheetRepository


class TimesheetService:

    def __init__(self):
        self.repository = TimesheetRepository()

    def create(self, db,  data):
        return self.repository.create(db, data)

    def get_all(self, db):
        return self.repository.get_all(db)

    def get_by_id(self, db, timesheet_id):
        return self.repository.get_by_id(
            db,
            timesheet_id
        )   