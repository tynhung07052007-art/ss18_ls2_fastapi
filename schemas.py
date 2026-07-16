from pydantic import BaseModel
from datetime import datetime

class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    email: str

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    status: str
    class Config: orm_mode = True

class WorkshopCreate(BaseModel):
    title: str
    description: str
    maximum_participants: int
    start_time: datetime

class WorkshopResponse(BaseModel):
    id: int
    title: str
    description: str
    maximum_participants: int
    status: str
    start_time: datetime
    class Config: orm_mode = True

class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int

class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: str
    class Config: orm_mode = True
