from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.course import CourseCreate, CourseRead
from app.services.course_service import get_all, create

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)

@router.get("/", response_model=list[CourseRead])
def get_courses(db: Session = Depends(get_db)):
    return get_all(db)

@router.post("/", response_model=CourseRead)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    return create(db, course)
