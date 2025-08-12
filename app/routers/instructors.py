from fastapi import APIRouter
from app.schemas import InstructorCreate
from app.crud import create_instructor

router = APIRouter(prefix="/instructors", tags=["instructors"])

@router.post("/", summary="Create a new instructor")
def add_instructor(instructor: InstructorCreate):
    return create_instructor(instructor)