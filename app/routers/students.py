from fastapi import APIRouter
from app.schemas import StudentCreate
from app.crud import create_student

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", summary="Create a new student")
def add_student(student: StudentCreate):
    return create_student(student)