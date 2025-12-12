from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# Add Student
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        class_ = request.form["class"]
        marks = request.form["marks"]

        conn = get_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO students(name, age, class, marks) VALUES (%s,%s,%s,%s)"
        cursor.execute(sql, (name, age, class_, marks))
        conn.commit()
        conn.close()
        return redirect("/view")

    return render_template("add.html")

# View Students
@app.route("/view")
def view_students():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return render_template("view.html", students=data)

# Update Student
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_student(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        class_ = request.form["class"]
        marks = request.form["marks"]

        sql = "UPDATE students SET name=%s, age=%s, class=%s, marks=%s WHERE id=%s"
        cursor.execute(sql, (name, age, class_, marks, id))
        conn.commit()
        conn.close()
        return redirect("/view")

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    conn.close()
    return render_template("update.html", student=student)

# Delete Student
@app.route("/delete/<int:id>")
def delete_student(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect("/view")

# Search Student
@app.route("/search", methods=["POST"])
def search():
    keyword = request.form["keyword"]

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = "SELECT * FROM students WHERE name LIKE %s OR id LIKE %s"
    cursor.execute(sql, (f"%{keyword}%", f"%{keyword}%"))
    result = cursor.fetchall()
    conn.close()

    return render_template("view.html", students=result)

if __name__ == "__main__":
    app.run(debug=True)
