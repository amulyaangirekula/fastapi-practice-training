from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2

app = FastAPI()

# DB connection
conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="amulya"
)
cursor = conn.cursor()


class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str


# ✅ GET ALL
@app.get("/students")
def get_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


# ✅ GET ONE
@app.get("/students/{id}")
def get_student(id: int):
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    data = cursor.fetchone()
    if data:
        return data
    return {"message": f"student not found with id {id}"}


@app.post("/students")
def create_student(student: Student):
    cursor.execute("SELECT * FROM students WHERE id=%s", (student.id,))
    
    if cursor.fetchone():
        return {"message": f"student with id {student.id} already exists"}

    cursor.execute(
        "INSERT INTO students (id, name, age, course) VALUES (%s, %s, %s, %s)",
        (student.id, student.name, student.age, student.course)
    )
    conn.commit()
    return {"message": "student created"}


# ✅ PUT
@app.put("/students/{id}")
def update_student(id: int, student: Student):
    cursor.execute(
        "UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s",
        (student.name, student.age, student.course, id)
    )
    conn.commit()
    return {"message": "student updated"}

@app.delete("/students/{id}")
def delete_student(id: int):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        return {"message": f"student not found with id {id}"}

    return {"message": f"student with id {id} deleted"}