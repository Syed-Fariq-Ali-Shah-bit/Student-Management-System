from flask import Flask, render_template, request
import csv

app = Flask(__name__)

def get_students():

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


def save_students(students):

    with open("students.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["name", "age", "mark"]
        )

        writer.writeheader()
        writer.writerows(students)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_student():

    name = request.form["name"]
    age = request.form["age"]
    mark = request.form["mark"]

    # Read existing students
    students = []

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            students = list(reader)

    except FileNotFoundError:
        pass

    # Check if student already exists
    for student in students:

        if student["name"].lower() == name.lower():

            return f"""
                <h1>Student Already Exists!</h1>

                <p>{name} is already present in the system.</p>

                <a href="/">Go Back</a>
            """

    # Create new student
    student = {
        "name": name,
        "age": age,
        "mark": mark
    }

    # Save student
    with open("students.csv", "a", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["name", "age", "mark"]
        )

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(student)

    return f"""
        <h1>Student Added Successfully!</h1>

        <p>Name: {name}</p>
        <p>Age: {age}</p>
        <p>Marks: {mark}</p>

        <a href="/">Go Back</a>
    """

@app.route("/students")
def show_students():

    students = get_students()

    return render_template(
        "students.html",
        students=students
    )


@app.route("/search", methods=["GET", "POST"])
def search_student():

    student = None
    searched_name = ""

    if request.method == "POST":

        searched_name = request.form["name"]

        students = get_students()

        for row in students:

            if row["name"].lower() == searched_name.lower():

                student = row
                break

    return render_template(
        "search.html",
        student=student,
        searched_name=searched_name
    )


@app.route("/update", methods=["GET", "POST"])
def update_student():

    student = None
    searched_name = ""

    if request.method == "POST":

        searched_name = request.form["name"]

        students = get_students()

        for row in students:

            if row["name"].lower() == searched_name.lower():

                student = row
                break

        if student:

            age = request.form.get("age")
            mark = request.form.get("mark")

            if age and mark:

                student["age"] = age
                student["mark"] = mark

                save_students(students)

                return f"""
                    <h1>Student Updated Successfully!</h1>

                    <p>Name: {student["name"]}</p>
                    <p>New Age: {student["age"]}</p>
                    <p>New Marks: {student["mark"]}</p>

                    <a href="/">Back to Home</a>
                """

    return render_template(
        "update.html",
        student=student,
        searched_name=searched_name
    )


@app.route("/delete", methods=["GET", "POST"])
def delete_student():

    searched_name = ""
    deleted_student = None

    if request.method == "POST":

        searched_name = request.form["name"]

        students = get_students()

        for student in students:

            if student["name"].lower() == searched_name.lower():

                deleted_student = student
                students.remove(student)

                save_students(students)

                break

    return render_template(
        "delete.html",
        deleted_student=deleted_student,
        searched_name=searched_name
    )


@app.route("/analysis")
def analysis():

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            students = list(reader)

    except FileNotFoundError:
        students = []

    # No students
    if not students:
        return render_template(
            "analysis.html",
            has_students=False
        )

    # Convert marks to integers
    marks = []

    for student in students:
        marks.append(int(student["mark"]))

    # Total students
    total = len(students)

    # Average marks
    average = sum(marks) / len(marks)

    # Highest marks
    highest = max(marks)

    highest_student = None

    for student in students:
        if int(student["mark"]) == highest:
            highest_student = student
            break

    # Lowest marks
    lowest = min(marks)

    lowest_student = None

    for student in students:
        if int(student["mark"]) == lowest:
            lowest_student = student
            break

    # Above average
    above_average = []

    for student in students:

        if int(student["mark"]) > average:
            above_average.append(student)

    # Passing students
    passing = []

    for student in students:

        if int(student["mark"]) >= average:
            passing.append(student)

    # Failing students
    failing = []

    for student in students:

        if int(student["mark"]) < average:
            failing.append(student)

    return render_template(
        "analysis.html",
        has_students=True,
        total=total,
        average=average,
        highest_student=highest_student,
        lowest_student=lowest_student,
        above_average=above_average,
        passing=passing,
        failing=failing
    )

if __name__ == "__main__":
    app.run(debug=True)