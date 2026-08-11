from flask import Flask, request, jsonify, render_template
from database import get_connection

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# CREATE
@app.route("/students", methods=["POST"])
def create_student():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    course = data.get("course")

    if not name or not email or not course:
        return jsonify({
            "message": "All fields are required"
        }), 400

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (name, email, course))

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Student added successfully"
    }), 201


# READ
@app.route("/students", methods=["GET"])
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(students)


# UPDATE
@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    data = request.json

    name = data.get("name")
    email = data.get("email")
    course = data.get("course")

    if not name or not email or not course:
        return jsonify({
            "message": "All fields are required"
        }), 400

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET name = %s, email = %s, course = %s
        WHERE id = %s
    """

    cursor.execute(query, (name, email, course, id))

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Student updated successfully"
    })


# DELETE
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Student deleted successfully"
    })


if __name__ == "__main__":
    app.run(debug=True)