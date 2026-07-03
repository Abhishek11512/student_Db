import sqlite3

con = sqlite3.connect('test.db')
cr = con.cursor()

cr.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL)''')
con.commit()
con.close()
print("DB CREATED SUCCESSFULLY")