from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from schema.student import StudentCreate
from service.student import add_student, all_student


router_student = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router_student.get("/")
def all_students(db: Session = Depends(get_db)):
    return all_student(db)


@router_student.post("/")
def get_add_students(
    add: StudentCreate,
    db: Session = Depends(get_db)
):
    return add_student(add, db)