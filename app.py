from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from database import get_connection

app = FastAPI(title="Student CRUD API")


# Serve frontend files
app.mount("/static", StaticFiles(directory="static"), name="static")


# Student data model
class Student(BaseModel):
    name: str
    email: str
    course: str


# HOME PAGE
@app.get("/", response_class=HTMLResponse)
def home():

    with open("templates/index.html", "r", encoding="utf-8") as file:
        return file.read()


# CREATE
@app.post("/students")
def create_student(student: Student):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
    """

    cursor.execute(
        query,
        (student.name, student.email, student.course)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student added successfully"
    }


# READ
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students


# UPDATE
@app.put("/students/{id}")
def update_student(id: int, student: Student):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET name = %s,
            email = %s,
            course = %s
        WHERE id = %s
    """

    cursor.execute(
        query,
        (
            student.name,
            student.email,
            student.course,
            id
        )
    )

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    cursor.close()
    connection.close()

    return {
        "message": "Student updated successfully"
    }


# DELETE
@app.delete("/students/{id}")
def delete_student(id: int):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    cursor.close()
    connection.close()

    return {
        "message": "Student deleted successfully"
    }