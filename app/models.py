from pydantic import BaseModel
from typing import List, Optional

class Student(BaseModel):
    id: int
    name: str
    email: str
    enrolled_modules: Optional[List[int]] = []

class Instructor(BaseModel):
    id: int
    name: str
    email: str
    assigned_modules: Optional[List[int]] = []

class Module(BaseModel):
    id: int
    title: str
    description: str

class Access(BaseModel):
    id: int
    student_id: int
    module_id: int
    instructor_id: int
    active: bool