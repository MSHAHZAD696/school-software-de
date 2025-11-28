from sqlalchemy import Column, Integer, String, Boolean
from database import Base

# Student model
class Student(Base):
    __tablename__ = "students"

    s_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

# Teacher model
class Teacher(Base):
    __tablename__ = "teachers"

    t_id = Column(Integer, primary_key=True, index=True)
    t_name = Column(String)
    subject = Column(String)
    email = Column(String, unique=True, index=True)
    phone = Column(String)  # use String to store phone numbers
