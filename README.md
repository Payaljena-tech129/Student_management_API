# Student Management API

An advanced Python application built using FastAPI and SQLAlchemy to manage student records through RESTful API endpoints.

## Project Overview

The Student Management API allows users to create, retrieve, update, and delete student records. It uses SQLite for data storage, SQLAlchemy ORM for database operations, and API-key authentication to protect endpoints.

## Features

- Create student records.
- Retrieve all students.
- Retrieve an individual student by ID.
- Update student information.
- Delete student records.
- API-key authentication.
- Input validation using Pydantic.
- Database integration using SQLAlchemy ORM.
- Exception handling for database errors.
- Application logging with rotating log files.
- Interactive API documentation using Swagger UI.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn
- Git and GitHub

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
│   └── app.log
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Student_Management_API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Windows Git Bash:

```bash
export STUDENT_API_KEY="your-secret-key"
```

Use your own secret key. Never publish your actual API key.

### 6. Start the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000