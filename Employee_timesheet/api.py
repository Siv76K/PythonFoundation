import requests

# GET timesheets
response = requests.get("api/v1/timesheets")

# Create a timesheet
response = requests.post("api/v1/timesheet")

# GET one timesheet
response = requests.get("api/v1/timesheets/{id}")

# Filter by status
response = requests.get("api/v1/timesheets?status=pending")