import sqlite3

connection = sqlite3.connect("student.db")
cursor=connection.cursor()

cmd= """
    CREATE TABLE IF NOT EXISTS STUDENT(
    fullname text not null,
    usn varchar(10) not null,
    branch varchar(10) not null,
    sem integer not null,
    cgpa integer not null
    )
"""
cursor.execute(cmd)
connection.commit()
cmd= "INSERT INTO STUDENT(fullname,usn,branch,sem,cgpa) values(?,?,?,?,?)"
cursor.execute(cmd,("yashu","ad061","AI&DS","5","9.5"))
connection.commit()
f=cursor.execute("SELECT * FROM STUDENT").fetchall()
print(f)

connection.close()
 
 
