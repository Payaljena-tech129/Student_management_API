# Student Management API

A beginner-friendly REST API built using **Python, FastAPI, and SQLite** to manage student records.

## Features

- Create new student records.
- Retrieve student records.
- Update existing student information.
- Delete student records.
- API key authentication.
- SQLite database integration.
- Interactive API documentation using Swagger UI.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQL
- Postman
- Git and GitHub

## Project Structure

```text
Student_Management_API/
│
├── main.py
├── database.py
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Payaljena-tech129/Student_management_API.git
```

2. Navigate to the project directory:

```bash
cd Student_management_API
```

3. Install dependencies:

```bash
pip install fastapi uvicorn
```

4. Start the development server:

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, open:

http://127.0.0.1:8000/docs

You can explore and test the API endpoints using Swagger UI.

## API Operations

| Method | Operation |
|---|---|
| GET | Retrieve student records |
| POST | Add a new student |
| PUT | Update a student record |
| DELETE | Delete a student record |

## Authentication

The API uses API key authentication through the `X-API-Key` request header.

## Purpose

This project was developed to gain practical experience in:

- REST API development
- Backend development with Python
- Database integration
- API testing using Postman
- Git and GitHub version control

## Author

**Payal Jena**

GitHub: https://github.com/Payaljena-tech129
