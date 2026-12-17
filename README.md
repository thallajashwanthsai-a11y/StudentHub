# 🎓 StudentHub – Student Management System

A modern and responsive Student Management System built using Python, Flask, SQLite, HTML, CSS, and JavaScript.

StudentHub provides a simple and user-friendly interface to manage student records efficiently.

## 📸 Screenshots

### Dashboard
![StudentHub Dashboard](screenshots/dashboard.png)

### Add Student
![Add Student](screenshots/add-student.png)

### Student Details
![Student Details](screenshots/student-details.png)

## ✨ Features

- Modern and responsive dashboard.
- Add new student records.
- View individual student profiles.
- Edit existing student information.
- Delete student records.
- Search students by name, email, department, or course.
- SQLite database integration.
- Export student records as CSV.
- Automatic database initialization.
- User-friendly interface with a modern purple theme.

## 🛠️ Technologies Used

- **Python** – Backend programming
- **Flask** – Web framework
- **SQLite** – Database management
- **HTML5** – Page structure
- **CSS3** – Styling and responsive layout
- **JavaScript** – Frontend interactions

## 📂 Project Structure

```text
StudentHub/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│
├── screenshots/
│   ├── dashboard.png
│   ├── add-student.png
│   └── student-details.png
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── add_student.html
    ├── edit_student.html
    └── student_details.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/thallajashwanthsai-a11y/StudentHub.git
```

### 2. Navigate to the project folder

```bash
cd StudentHub
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

The application will automatically open in Chrome when configured.

You can also access it at:

`http://127.0.0.1:5000`

## 🗄️ Database

StudentHub uses SQLite to store student information.

The database is automatically initialized when the application starts.

## 🎯 Project Objective

This project was developed as part of a Python Development Internship to demonstrate practical knowledge of backend development, database integration, frontend logic, and responsive user interface design.

## 👨‍💻 Author

**Jashwanth Sai**

GitHub: [thallajashwanthsai-a11y](https://github.com/thallajashwanthsai-a11y)

---

⭐ If you find this project useful, consider giving it a star!
