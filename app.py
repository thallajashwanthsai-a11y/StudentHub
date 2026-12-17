
import csv
import io
import os
import threading
import webbrowser

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    make_response
)

from database import (
    initialize_database,
    get_connection,
    get_all_students,
    get_student_by_id,
    update_student
)


app = Flask(__name__)
app.secret_key = "studenthub_secret_key"


# -------------------- DASHBOARD --------------------

@app.route("/")
def index():
    search = request.args.get("search", "").strip()

    connection = get_connection()

    if search:
        students = connection.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
               OR email LIKE ?
               OR department LIKE ?
               OR course LIKE ?
            ORDER BY id DESC
        """, (
            f"%{search}%",
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        )).fetchall()
    else:
        students = connection.execute("""
            SELECT * FROM students
            ORDER BY id DESC
        """).fetchall()

    total_students = connection.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    total_departments = connection.execute(
        "SELECT COUNT(DISTINCT department) FROM students"
    ).fetchone()[0]

    year_counts = connection.execute("""
        SELECT year, COUNT(*) AS total
        FROM students
        GROUP BY year
        ORDER BY year
    """).fetchall()

    connection.close()

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        total_departments=total_departments,
        year_counts=year_counts,
        search=search
    )


# -------------------- ADD STUDENT --------------------

@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        department = request.form.get("department", "").strip()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()

        if not all([name, email, department, course, year]):
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("add_student"))

        try:
            year = int(year)

            if year < 1 or year > 6:
                flash("Academic year must be between 1 and 6.", "error")
                return redirect(url_for("add_student"))

            connection = get_connection()

            connection.execute("""
                INSERT INTO students
                (name, email, phone, department, course, year)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name,
                email,
                phone,
                department,
                course,
                year
            ))

            connection.commit()
            connection.close()

            flash("Student added successfully!", "success")
            return redirect(url_for("index"))

        except ValueError:
            flash("Please select a valid academic year.", "error")
            return redirect(url_for("add_student"))

        except Exception as error:
            if "connection" in locals():
                connection.close()

            if "UNIQUE constraint failed" in str(error):
                flash("This email address is already registered.", "error")
            else:
                flash("Unable to add student. Please try again.", "error")

            return redirect(url_for("add_student"))

    return render_template("add_student.html")


# -------------------- EDIT STUDENT --------------------

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        department = request.form.get("department", "").strip()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()

        if not all([name, email, department, course, year]):
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("edit_student", student_id=student_id))

        try:
            year = int(year)

            if year < 1 or year > 6:
                flash("Academic year must be between 1 and 6.", "error")
                return redirect(url_for("edit_student", student_id=student_id))

            update_student(
                student_id,
                name,
                email,
                phone,
                department,
                course,
                year
            )

            flash("Student details updated successfully!", "success")
            return redirect(url_for("student_details", student_id=student_id))

        except ValueError:
            flash("Please select a valid academic year.", "error")
            return redirect(url_for("edit_student", student_id=student_id))

        except Exception as error:
            if "UNIQUE constraint failed" in str(error):
                flash("This email address is already registered.", "error")
            else:
                flash("Unable to update student. Please try again.", "error")

            return redirect(url_for("edit_student", student_id=student_id))

    return render_template("edit_student.html", student=student)


# -------------------- STUDENT DETAILS --------------------

@app.route("/student/<int:student_id>")
def student_details(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    return render_template(
        "student_details.html",
        student=student
    )


# -------------------- DELETE STUDENT --------------------

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    connection = get_connection()

    connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

    flash("Student deleted successfully!", "success")
    return redirect(url_for("index"))


# -------------------- EXPORT CSV --------------------

@app.route("/export")
def export_students():

    students = get_all_students()

    output = io.StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)

    writer.writerow([
        "Student ID",
        "Name",
        "Email",
        "Phone",
        "Department",
        "Course",
        "Academic Year",
        "Registration Date"
    ])

    for student in students:
        writer.writerow([
            student["id"],
            student["name"],
            student["email"],
            student["phone"],
            student["department"],
            student["course"],
            student["year"],
            student["created_at"]
        ])

    response = make_response(output.getvalue())

    response.headers["Content-Disposition"] = (
        "attachment; filename=StudentHub_Records.csv"
    )
    response.headers["Content-Type"] = "text/csv; charset=utf-8"

    return response


# -------------------- OPEN CHROME AUTOMATICALLY --------------------

def open_chrome():

    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(
            r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
        )
    ]

    for chrome_path in chrome_paths:
        if os.path.exists(chrome_path):
            browser = webbrowser.BackgroundBrowser(chrome_path)
            browser.open("http://127.0.0.1:5000")
            return

    webbrowser.open("http://127.0.0.1:5000")


# -------------------- RUN APPLICATION --------------------

if __name__ == "__main__":
    initialize_database()

    threading.Timer(1.5, open_chrome).start()

    app.run(debug=True, use_reloader=False)
