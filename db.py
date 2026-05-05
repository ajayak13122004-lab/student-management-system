import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@ajay123",
    database="student_db"
)

cursor = db.cursor()