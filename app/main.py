from fastapi import FastAPI
from app.routers import students, instructors, modules, access

app = FastAPI(title="Parinama Access Provisioning API")

app.include_router(students.router)
app.include_router(instructors.router)
app.include_router(modules.router)
app.include_router(access.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}