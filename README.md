🎓 Student Management System

A simple and responsive Student Management System built using Python Flask and MySQL. This project allows users to manage student records with full CRUD functionality, search, and authentication.

---

🚀 Features

- 🔐 User Login & Logout (Session-based authentication)
- ➕ Add new students
- 📋 View all students
- ✏️ Edit student details
- ❌ Delete student records
- 🔍 Search students by name
- 🎨 Responsive UI using Bootstrap

---

🛠️ Technologies Used

- Python
- Flask
- MySQL
- HTML / CSS
- Bootstrap

---

📂 Project Structure

student-management-system/
│
├── app.py
├── db.py
├── templates/
│   ├── index.html
│   ├── edit.html
│   └── login.html

---

⚙️ Setup Instructions

1. Clone the repository:

git clone https://github.com/YOUR_USERNAME/student-management-system.git

2. Install dependencies:

pip install flask mysql-connector-python

3. Create MySQL database:

CREATE DATABASE student_db;

4. Create tables:

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    course VARCHAR(100)
);

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
);

5. Insert default user:

INSERT INTO users (username, password)
VALUES ('admin', 'admin123');

6. Run the application:

python app.py

7. Open in browser:

http://127.0.0.1:5000

---

🔑 Login Credentials

Username: admin
Password: admin123

---

📌 Future Improvements

- Password hashing for security
- User registration system
- Pagination
- Deployment to cloud (Render / Railway)

---

💼 Author

Ajay Kumar

---

⭐ If you like this project

Give it a star ⭐ on GitHub!
