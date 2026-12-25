from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app import models, schemas, crud
from app.database import engine, get_db
from app.auth import verify_api_key
from app.logging_config import logger


models.Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Student Management API",
    description="Advanced Python Capstone Project",
    version="2.0.0"
)


@app.get("/")
def home():
    logger.info("Homepage accessed")
    return {"message": "Student Management API is running"}


@app.post("/students", response_model=schemas.StudentResponse)
def add_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        new_student = crud.create_student(db, student)
        logger.info("Student created: ID %s", new_student.id)
        return new_student

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to create student")
        raise HTTPException(status_code=500, detail="Database error while creating student")


@app.get("/students", response_model=list[schemas.StudentResponse])
def get_students(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        students = crud.get_students(db)
        logger.info("Student list accessed")
        return students

    except SQLAlchemyError:
        logger.exception("Failed to retrieve students")
        raise HTTPException(status_code=500, detail="Database error while retrieving students")


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        student = crud.get_student(db, student_id)

        if student is None:
            raise HTTPException(status_code=404, detail="Student not found")

        logger.info("Student retrieved: ID %s", student_id)
        return student

    except SQLAlchemyError:
        logger.exception("Failed to retrieve student")
        raise HTTPException(status_code=500, detail="Database error while retrieving student")


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student: schemas.StudentUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        updated = crud.update_student(db, student_id, student)

        if updated is None:
            raise HTTPException(status_code=404, detail="Student not found")

        logger.info("Student updated: ID %s", student_id)
        return updated

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to update student")
        raise HTTPException(status_code=500, detail="Database error while updating student")


@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        deleted = crud.delete_student(db, student_id)

        if deleted is None:
            raise HTTPException(status_code=404, detail="Student not found")

        logger.info("Student deleted: ID %s", student_id)
        return {"message": "Student deleted successfully"}

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to delete student")
        raise HTTPException(status_code=500, detail="Database error while deleting student")