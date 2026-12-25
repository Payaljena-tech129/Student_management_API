from sqlalchemy.orm import Session

from app import models, schemas


# CREATE: Add a student
def create_student(db: Session, student: schemas.StudentCreate):

    db_student = models.Student(
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# READ: Get all students
def get_students(db: Session):

    return db.query(models.Student).all()


# READ: Get student by ID
def get_student(db: Session, student_id: int):

    return db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()


# UPDATE: Update student
def update_student(
    db: Session,
    student_id: int,
    student: schemas.StudentUpdate
):

    db_student = get_student(db, student_id)

    if db_student is None:
        return None

    db_student.name = student.name
    db_student.age = student.age
    db_student.course = student.course

    db.commit()
    db.refresh(db_student)

    return db_student


# DELETE: Delete student
def delete_student(db: Session, student_id: int):

    db_student = get_student(db, student_id)

    if db_student is None:
        return None

    db.delete(db_student)
    db.commit()

    return db_student