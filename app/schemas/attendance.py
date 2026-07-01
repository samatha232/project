from pydantic import BaseModel

class AttendanceBase(BaseModel):
    student_id: int
    date: str
    status: str

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(AttendanceBase):
    pass

class AttendanceRead(AttendanceBase):
    id: int

    class Config:
        from_attributes = True
