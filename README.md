# FastAPI Practice Training

This project is a small FastAPI learning application that demonstrates basic CRUD operations for students using PostgreSQL.

## Project overview

The application exposes REST endpoints for managing student records:

- GET /students - retrieve all students
- GET /students/{id} - retrieve one student by id
- POST /students - create a new student
- PUT /students/{id} - update an existing student
- DELETE /students/{id} - delete a student

The project also includes a simple SQLAlchemy database setup file for future extension.

## Project files

- main.py - main FastAPI application with student CRUD endpoints
- database.py - SQLAlchemy database engine and session setup
- main1.py - small experimental FastAPI examples

## Requirements

Install the required Python packages in your environment:

```bash
pip install fastapi uvicorn psycopg2-binary sqlalchemy pydantic
```

## Setup instructions

1. Create and activate a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install the dependencies

```bash
pip install fastapi uvicorn psycopg2-binary sqlalchemy pydantic
```

3. Create a local environment file if needed

If you want to keep your own local database credentials, create a private .env file in your workspace and keep it out of version control.

4. Make sure PostgreSQL is running locally

Create a database and table if needed:

```sql
CREATE DATABASE postgres;

CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100)
);
```

5. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

- http://127.0.0.1:8000/docs for Swagger UI
- http://127.0.0.1:8000/redoc for ReDoc

## Environment variables

If you use a local .env file for secrets, keep it private and do not commit it.

## Security note

Do not commit your real .env file or any secret credentials.

## GitHub push guidance

Before pushing to GitHub:

```bash
git add .
git commit -m "Add FastAPI practice project"
git push origin main
```
