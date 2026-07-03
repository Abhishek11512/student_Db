import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
@app.route('/')
def main():
    return render_template('index.html')

@app.route('/api/students', methods=['GET'])
def get_students():
    con = sqlite3.connect('test.db')
    cr = con.cursor()
    cr.execute('''SELECT id, name, age FROM students''')
    all_studs = cr.fetchall()
    con.close()
    students_list = [{"id": student[0], "name": student[1], "age": student[2]} for student in all_studs]
    return jsonify(students_list)

@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.get_json()
    typed_name = data.get("name")
    typed_age = data.get("age")

    if typed_name and typed_age:
        con = sqlite3.connect('test.db')
        cr = con.cursor()
        cr.execute('''INSERT INTO students (name, age) VALUES(?,?)''',(typed_name, typed_age))
        con.commit()
        con.close()

        return jsonify({"message": "student record saved!"}), 201

if __name__ == '__main__':
    app.run(debug=True)
