# Student Management API

An Advanced Python Capstone Project built using **FastAPI, SQLAlchemy and SQLite**.

## Project Overview

The Student Management API is a RESTful backend application that allows users to manage student records through API endpoints.

It supports CRUD operations, API-key authentication, data validation, database integration and application logging.

## Live Demo

- **Live API:** https://student-management-api-08vn.onrender.com
- **Swagger Documentation:** https://student-management-api-08vn.onrender.com/docs

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn
- Git and GitHub
- Render

## Features

- Create student records.
- Retrieve all student records.
- Retrieve individual students by ID.
- Update student information.
- Delete student records.
- API-key authentication.
- Request data validation.
- Application logging.
- RESTful API architecture.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/students` | Get all students |
| POST | `/students` | Add a student |
| GET | `/students/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |

## Project Structure

```text
Student_Management_API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── logging_config.py
│
├── logs/
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── students.db
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Payaljena-tech129/Student_management_API.git
```

2. Navigate to the project directory:

```bash
cd Student_Management_API
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure the `STUDENT_API_KEY` environment variable with your own secret key.

7. Run the application:

```bash
uvicorn app.main:app --reload
```

8. Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Testing

The API was tested using Swagger UI.

All five CRUD operations were successfully tested, returning HTTP 200 responses.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python backend development.
- REST API development using FastAPI.
- SQLite database integration.
- SQLAlchemy ORM.
- CRUD operations.
- API-key authentication.
- Pydantic data validation.
- Application logging.
- Git and GitHub.
- Cloud deployment using Render.

## Author

**Payal Jena**

GitHub: https://github.com/Payaljena-tech129

---

*Developed as an Advanced Python Capstone Project.*
