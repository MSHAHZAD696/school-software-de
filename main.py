from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from fastapi.middleware.cors import CORSMiddleware
from models import Student,Teacher
from schemas import StudentRead,StudentCreate
from schemas import TeacherRead,TeacherCreate

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB Session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/students", response_model=list[StudentRead])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@app.post("/students", response_model=StudentRead)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(name=student.name)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# GET all teachers
@app.get("/teachers", response_model=list[TeacherRead])
def get_teachers(db: Session = Depends(get_db)):
    return db.query(Teacher).all()


# POST create teacher
@app.post("/teachers", response_model=TeacherRead)
def create_teacher(teacher: TeacherCreate, db: Session = Depends(get_db)):
    new_teacher = teacher(
        t_name=teacher.t_name,
        subject=teacher.subject,
        email=teacher.email,
        phone=teacher.phone
    )
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher
