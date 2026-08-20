from fastapi import HTTPException

from model.student import Student
from model.classroom import ClassRoom


def all_student(db):
    students = db.query(Student).all()

    if not students:
        raise HTTPException(
            status_code=404,
            detail="Chưa có dữ liệu sinh viên"
        )

    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students,
        "error": None,
        "path": "/students"
    }


def add_student(add, db):
    classroom = db.query(ClassRoom).filter(
        ClassRoom.id == add.class_id
    ).first()

    if classroom is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy lớp học"
        )

    email_student = db.query(Student).filter(
        Student.email == add.email
    ).first()

    if email_student is not None:
        raise HTTPException(
            status_code=400,
            detail="Trùng email"
        )
    new_student = Student(
        student_code=add.student_code,
        full_name=add.full_name,
        email=add.email,
        class_id=add.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "statusCode": 200,
        "message": "Thêm sinh viên thành công",
        "data": new_student,
        "classroom": classroom,
        "error": None,
        "path": "/students"
    }