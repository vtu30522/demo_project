from flask import Flask, render_template, request, redirect, flash
import database as db

app = Flask(__name__)
app.secret_key = "student_secret_key"

# INIT DATABASE
with app.app_context():
    db.init_db()


# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")


# REGISTER PAGE
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        name = request.form.get("name")
        roll_number = request.form.get("roll_number")
        department = request.form.get("department")
        year = request.form.get("year")
        email = request.form.get("email")
        phone = request.form.get("phone")
        gender = request.form.get("gender")
        address = request.form.get("address")

        db.insert_student(name, roll_number, department, year, email, phone, gender, address)

        flash("Student Registered Successfully!")

        return redirect("/students")

    return render_template("register.html")


# STUDENTS PAGE
@app.route("/students")
def students_page():
    students = db.get_students()
    return render_template("students.html", students=students)

# ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)