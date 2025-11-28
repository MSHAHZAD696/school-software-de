from pydantic import BaseModel

# ------------------------
# Student Schemas
# ------------------------
class StudentRead(BaseModel):
    s_id: int
    name: str

    class Config:
        orm_mode = True


class StudentCreate(BaseModel):
    name: str

# ------------------------
# Teacher Schemas
# ------------------------
class TeacherRead(BaseModel):
    t_id: int
    t_name: str
    subject: str
    email: str
    phone: str

    class Config:
        orm_mode = True


class TeacherCreate(BaseModel):
    t_name: str
    subject: str
    email: str
    phone: str
