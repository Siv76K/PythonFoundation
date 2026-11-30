class TimesheetRepository:

    def __init__(self):
        self.timesheets = []
        self.next_id = 1

    def create(self, data):

        timesheet = {
            "id": self.next_id,
            "project_id": data.project_id,
            "date": data.date,
            "hours": data.hours,
            "description": data.description,
            "status": "draft"
        }

        self.timesheets.append(timesheet)
        self.next_id += 1

        return timesheet

    def get_all_timesheets(self):
        return self.timesheets