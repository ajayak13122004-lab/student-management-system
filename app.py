from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "secret123"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@ajay123",
    database="student_db"
)

cursor = db.cursor()

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'admin':
            session['user'] = 'admin'
            return redirect('/')
    return render_template('login.html')


# HOME + SEARCH
@app.route('/')
def index():
    if 'user' not in session:
        return redirect('/login')

    search = request.args.get('search')

    if search:
        cursor.execute("SELECT * FROM students WHERE name LIKE %s", ('%' + search + '%',))
    else:
        cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()
    return render_template('index.html', students=students)


# ADD
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    if name == "" or email == "" or course == "":
        return "All fields required!"

    cursor.execute(
        "INSERT INTO students (name, email, course) VALUES (%s,%s,%s)",
        (name, email, course)
    )
    db.commit()
    return redirect('/')


# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()
    return redirect('/')


# EDIT PAGE
@app.route('/edit/<int:id>')
def edit(id):
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    return render_template('edit.html', student=student)


# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    cursor.execute(
        "UPDATE students SET name=%s, email=%s, course=%s WHERE id=%s",
        (name, email, course, id)
    )
    db.commit()
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


app.run(debug=True)