import sqlite3

Stud = input("Enter Student Name: ")
Id = input("Enter Student ID: ")
Age = input("Enter Student Age: ")
con = sqlite3.connect('test.db')
cr = con.cursor()
cr.execute(''' INSERT INTO  students (Id, Name, Age) VALUES(?, ?, ?)''',(Id, Stud, Age))
con.commit()
con.close()

print(f"Student data (name: {Stud}, id: {Id}, age: {Age}) written to database!!")