from app.models import Student, Instructor, Module, Access

# Stubbed in-memory storage
db_students = []
db_instructors = []
db_modules = []
db_access = []

def create_student(student):
    db_students.append(student)
    return student

def create_instructor(instructor):
    db_instructors.append(instructor)
    return instructor

def create_module(module):
    db_modules.append(module)
    return module

def provision_access(access):
    db_access.append(access)
    return access