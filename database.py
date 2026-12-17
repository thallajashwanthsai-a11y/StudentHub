
import sqlite3
import os

DATABASE = os.path.join("database", "studenthub.db")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    os.makedirs("database", exist_ok=True)

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            department TEXT NOT NULL,
            course TEXT NOT NULL,
            year INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def get_all_students():
    connection = get_connection()

    students = connection.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    connection.close()
    return students


def get_student_by_id(student_id):
    connection = get_connection()

    student = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    connection.close()
    return student


def update_student(student_id, name, email, phone,
                   department, course, year):

    connection = get_connection()

    connection.execute("""
        UPDATE students
        SET name = ?,
            email = ?,
            phone = ?,
            department = ?,
            course = ?,
            year = ?
        WHERE id = ?
    """, (
        name, email, phone,
        department, course, year,
        student_id
    ))

    connection.commit()
    connection.close()
