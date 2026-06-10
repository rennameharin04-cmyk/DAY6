from flask import Flask, request, jsonify

app = Flask(__name__)

# Route 1 - Student Information
@app.route('/student', methods=['GET'])
def student():
    return jsonify({
        "id": 1,
        "name": "Renna Meharin",
        "course": "Mobile Application Development"
    })

# Route 2 - Course Information
@app.route('/course', methods=['GET'])
def course():
    return jsonify({
        "course_id": 101,
        "course_name": "Python Flask",
        "duration": "3 Months"
    })

# Route 3 - Trainer Information
@app.route('/trainer', methods=['GET'])
def trainer():
    return jsonify({
        "trainer_id": 1,
        "trainer_name": "John",
        "specialization": "Python & Flask"
    })

# Route 4 - Add Student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.json

    return jsonify({
        "message": "Student Added Successfully",
        "student": data
    })

if __name__ == "__main__":
    app.run(debug=True)