from fastapi import FastAPI

from app.database.db import Base, engine
from app.routers.attendance import router as attendance_router
from app.routers.student import router as student_router
from app.routers.course import router as course_router
from app.routers.auth import router as auth_router

app = FastAPI()

app.include_router(attendance_router)
app.include_router(student_router)
app.include_router(course_router)
app.include_router(auth_router)

Base.metadata.create_all(bind=engine)

@app.get("/")
async def root():
    return {"message": "Student Management System API Running"}
