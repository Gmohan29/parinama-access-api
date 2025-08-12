from fastapi import APIRouter
from app.schemas import ModuleCreate
from app.crud import create_module

router = APIRouter(prefix="/modules", tags=["modules"])

@router.post("/", summary="Create a new module")
def add_module(module: ModuleCreate):
    return create_module(module)