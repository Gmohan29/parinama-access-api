from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str

class InstructorCreate(BaseModel):
    name: str
    email: str

class ModuleCreate(BaseModel):
    title: str
    description: str

class AccessCreate(BaseModel):
    student_id: int
    module_id: int
    instructor_id: int