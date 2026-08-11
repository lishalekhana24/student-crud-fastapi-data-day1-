import mysql.connector


def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="crud_user",
        password="crud123",
        database="student_crud",
        port=3306
    )