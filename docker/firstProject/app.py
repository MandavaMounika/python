from flask import Flask, jsonify
app = Flask(__name__)

students = [
    {"id": 1, "name": "Mounika", "course": "Python"},
    {"id": 2, "name": "Rahul", "course": "Java"},
    {"id": 3, "name": "Priya", "course": "Docker"}
]

@app.route("/")
def home():
    return "Welcome to Student Management API!"

@app.route("/students")
def get_students():
    return jsonify(students)

@app.route("/students/<int:student_id>")
def get_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student:
        return jsonify(student)

    return jsonify({"error": "Student not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
