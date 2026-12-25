from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
from database import get_connection, create_table
import secrets

app = FastAPI(title="Student Management API")

class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    course: str

API_KEY = "payal123"

api_key_header = APIKeyHeader(name="X-API-Key")


def verify_api_key(api_key: str = Depends(api_key_header)):
    if not secrets.compare_digest(api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )
    return api_key
# Create database table
create_table()


# Homepage
@app.get("/")
def home():
    return {"message": "Student Management API is running"}


# CREATE: Add student
@app.post("/students", dependencies=[Depends(verify_api_key)])
def add_student(student: Student):
    conn = get_connection()

    cursor = conn.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (student.name, student.age, student.course)
    )
    conn.commit()

    student_id = cursor.lastrowid
    conn.close()

    return {
        "message": "Student added successfully",
        "id": student_id
    }


# READ: Get all students
@app.get("/students", dependencies=[Depends(verify_api_key)])
def get_students():

    conn = get_connection()

    cursor = conn.execute("SELECT * FROM students")

    students = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return students


# READ: Get student by ID
@app.get("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def get_student(student_id: int):

    conn = get_connection()

    cursor = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    conn.close()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return dict(student)


# UPDATE: Update student
@app.put("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def update_student(student_id: int, updated_student: Student):

    conn = get_connection()

    cursor = conn.execute(
        "UPDATE students SET name = ?, age = ?, course = ? WHERE id = ?",
        (
            updated_student.name,
            updated_student.age,
            updated_student.course,
            student_id
        )
    )

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student updated successfully"}


# DELETE: Delete student
@app.delete("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def delete_student(student_id: int):

    conn = get_connection()

    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}