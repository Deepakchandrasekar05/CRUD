from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database and table
def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age TEXT NOT NULL,
            dept TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def index():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    age = request.form["age"]
    dept = request.form["dept"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age, dept) VALUES (?, ?, ?)", (name, age, dept))
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/del", methods=["POST"])
def del_student():
    name = request.form["name"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("delete from students where name = ?", (name,))
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/del_all", methods=["POST"])
def del_all_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("delete from students")
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)