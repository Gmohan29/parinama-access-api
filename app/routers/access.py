from fastapi import APIRouter
from app.schemas import AccessCreate
from app.crud import provision_access

router = APIRouter(prefix="/access", tags=["access"])

@router.post("/", summary="Provision access for student to module")
def add_access(access: AccessCreate):
    return provision_access(access)