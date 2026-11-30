from fastapi import FastAPI
from app.api.routes.timesheets import router

app = FastAPI(
    title="Timesheet API",
    version="1.0.0"
)

app.include_router(
    router,
    prefix = "/api/v1"
)


@app.get("/")
def root():
    return {"message": "Timesheet API is running"}