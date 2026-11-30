from app.repositories.timesheet_repo import TimesheetRepository


class TimesheetService:

    def __init__(self, repository: TimesheetRepository):
        self.repository = repository

    def create(self, data):
        return self.repository.create(data)

    def get_all_timesheets(self):
        return self.repository.get_all_timesheets()