import sqlite3

con = sqlite3.connect('test.db')
cr = con.cursor()

cr.execute('''SELECT * FROM students''')
all_stud = cr.fetchall()
print("DATA INSIDE DB")
for student in all_stud:
    print(student)