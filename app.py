from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            department TEXT NOT NULL,
            cgpa REAL NOT NULL,
            skills TEXT NOT NULL,
            communication INTEGER NOT NULL,
            placed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = get_db()
    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    total = len(students)
    placed = sum(s["placed"] for s in students)
    avg = sum(s["cgpa"] for s in students) / total if total else 0
    rate = (placed / total * 100) if total else 0

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total=total,
        placed=placed,
        avg=round(avg, 2),
        rate=round(rate, 1)
    )

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"].strip()
    email = request.form["email"].strip()
    department = request.form["department"]
    cgpa = float(request.form["cgpa"])
    skills = request.form["skills"].strip()
    communication = int(request.form["communication"])

    if not name or not email or not skills:
        return "Please fill all fields.", 400

    if not 0 <= cgpa <= 10 or not 1 <= communication <= 10:
        return "Invalid CGPA or communication score.", 400

    conn = get_db()
    conn.execute("""
        INSERT INTO students
        (name, email, department, cgpa, skills, communication)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, department, cgpa, skills, communication))

    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/update_status/<int:student_id>", methods=["POST"])
def update_status(student_id):
    conn = get_db()

    student = conn.execute(
        "SELECT placed FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if student:
        new_status = 0 if student["placed"] == 1 else 1

        conn.execute(
            "UPDATE students SET placed = ? WHERE id = ?",
            (new_status, student_id)
        )

        conn.commit()

    conn.close()
    return redirect("/")

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_db()

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        department = request.form["department"]
        cgpa = float(request.form["cgpa"])
        skills = request.form["skills"].strip()
        communication = int(request.form["communication"])

        if not name or not email or not skills:
            conn.close()
            return "Please fill all fields.", 400

        if not 0 <= cgpa <= 10 or not 1 <= communication <= 10:
            conn.close()
            return "Invalid CGPA or communication score.", 400

        conn.execute("""
            UPDATE students
            SET name=?, email=?, department=?, cgpa=?,
                skills=?, communication=?
            WHERE id=?
        """, (name, email, department, cgpa, skills,
              communication, student_id))

        conn.commit()
        conn.close()
        return redirect("/")

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        return "Student not found.", 404

    return render_template("edit.html", student=student)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = get_db()

    conn.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

create_table()

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/update_status/<int:student_id>", methods=["POST"])
def update_status(student_id):
    conn = get_db()

    student = conn.execute(
        "SELECT placed FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if student:
        new_status = 0 if student["placed"] == 1 else 1

        conn.execute(
            "UPDATE students SET placed = ? WHERE id = ?",
            (new_status, student_id)
        )

        conn.commit()

    conn.close()
    return redirect("/")
